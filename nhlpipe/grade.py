"""Grade locked paper picks from final NHL results.

Usage: python -m nhlpipe.grade [YYYY-MM-DD ...] [--no-backfill]
  no dates: grade every past date in data/picks/ that isn't fully graded yet
Reads:  data/picks/<date>.csv (+ _candidates.csv.gz for parlay / entry legs)
        data/closing/<date>.csv, data/results/<date>.json (fetched if missing)
Writes: data/graded/<date>.csv, then rebuilds data/scoreboard.md / .csv

Settlement rules (paper, flat 1 unit per pick / parlay / entry):
  game markets   final score as the NHL records it: OT counts, a shootout
                 adds 1 goal for the winner (same as Kalshi's rules)
  1st period     1st-period goals only
  player props   boxscore goals / points / shots (regulation + OT, never
                 shootout); a player who doesn't dress or logs no ice time
                 -> void
  singles        win pays 1/cost - 1 (cost includes Kalshi fees; for pick'em
                 legs it is the per-pick breakeven), loss -1, void 0
  3-leg parlays  void legs drop out and the parlay is repriced on the rest;
                 all legs void -> void
  2-pick entries both hit -> +2 (3x payout); any miss -> -1; any void leg ->
                 whole entry refunded (both apps refund a 2-pick that loses a leg)
  postponed / cancelled game -> void
  game already in play at the lock's odds snapshot -> void, no CLV (in-play price; since 2026-12-07)
  Kalshi exception (since 2026-11-03): Kalshi never voids; a DNP / postponed bet settles at the
                 last fair price, graded as result 'fair' at the Kalshi mid at listed start
CLV per pick:
  fair CLV   = close_fair - cost   (parlays/entries: product of leg closes - cost)
  Kalshi CLV = close_mid  - price  (Kalshi only; parlays only if every leg is Kalshi)
  beat close = fair CLV > 0 where a fair close exists, else Kalshi CLV > 0
"""
import json
import math
import re
import sys
from datetime import date, datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import pandas as pd

from . import closing, results, scoreboard
from .methods import PICKEM_2_PAYOUT, split_legs
from .names import first_key, norm

ET = ZoneInfo("America/New_York")
DATA = Path(__file__).resolve().parent.parent / "data"
VOID_STATES = {"PPD", "CNCL", "SUSP"}
CLV_EPS = 1e-9
STAT = {"player_goals": "goals", "player_points": "points", "player_sog": "sog"}

GRADED_COLS = [
    "date", "method", "pick_no", "bucket", "venue", "game_key", "market", "selection",
    "price", "cost", "stake", "result", "profit", "legs_result",
    "close_fair", "fair_clv", "close_mid", "kalshi_clv", "beat_close", "detail", "cand_id",
]

_rosters: dict[str, set[str]] = {}

# Pick'em price fix (2026-11-03). Picks locked before then priced every Underdog pick at -137
# (old 3x 2-pick); Underdog has paid 3.5x for a standard 2-pick since 2026-02-20 and the API's
# multipliers weren't requested, so those were standard picks. Re-price them at what Underdog
# actually paid; the selections themselves are unchanged. PrizePicks (3x Power) is unaffected.
PRICE_FIX_BEFORE = date(2026, 11, 3)
UD_STD_COST = 1 / 3.5 ** 0.5


def _fixed_cost(venue, cost, day: date):
    if day < PRICE_FIX_BEFORE and venue == "underdog" and cost is not None:
        if abs(cost - 137 / 237) < 1e-3:
            return UD_STD_COST
        if abs(cost - 1 / 3) < 1e-3:  # 2-pick entry at 3x
            return 1 / 3.5
    return cost


def _num(x):
    try:
        x = float(x)
    except (TypeError, ValueError):
        return None
    return None if math.isnan(x) else x


AMBIGUOUS = {"ambiguous": True}


def _find_player(name: str, g: dict) -> dict | None:
    """Boxscore line for `name`; None if absent; AMBIGUOUS if two dressed skaters share the name."""
    players = g["players"]
    m = re.search(r"\(#(\d+)\)", name)
    num = int(m.group(1)) if m else None
    n = norm(re.sub(r"\(#\d+\)", "", name))
    same = [p for k, p in players.items() if k == n or (k.startswith(n + " ") and k[len(n) + 1:].isdigit())]
    if num is not None:
        same = [p for p in same if p.get("num") in (None, num)]
    if len(same) == 1:
        return same[0]
    if len(same) > 1:
        return AMBIGUOUS
    parts = n.split(" ")
    if len(parts) < 2:
        return None
    first, last = parts[0], " ".join(parts[1:])
    hits = [p for k, p in players.items() if k.endswith(" " + last)
            and (k[:1] == first[:1] or first_key(k.split(" ")[0]) == first_key(first))]
    return hits[0] if len(hits) == 1 else None


def _pkey(n: str) -> str:
    """'yegor chinakhov' and 'egor chinakhov' -> the same key (first-name variants, see names)."""
    parts = n.split(" ")
    return " ".join([first_key(parts[0])] + parts[1:])


_recent: dict[tuple[str, str], set[str]] = {}
RECENT_DAYS = 45


def _recent_names(team: str, day: str | None) -> set[str]:
    """Skaters who dressed for `team` in cached results from the RECENT_DAYS before `day`.
    Catches a player who was recalled/sent down or traded since (the current roster no longer has him)."""
    if not day:
        return set()
    if (team, day) not in _recent:
        out = set()
        try:
            d0 = date.fromisoformat(day)
        except ValueError:
            d0 = None
        for f in sorted((DATA / "results").glob("*.json")) if d0 else []:
            try:
                fd = date.fromisoformat(f.stem)
            except ValueError:
                continue
            if not (0 < (d0 - fd).days <= RECENT_DAYS):
                continue
            try:
                games = json.loads(f.read_text()).get("games", {})
            except (OSError, ValueError):
                continue
            for gm in games.values():
                for k, p in (gm.get("players") or {}).items():
                    if p.get("team") == team:
                        out.add(_pkey(norm(p.get("name") or k)))
        _recent[(team, day)] = out
    return _recent[(team, day)]


def _on_roster(name: str, g: dict, day: str | None = None) -> bool:
    """True if `name` belongs to either team (current roster or dressed for it recently) -> a scratch, not a
    name mismatch. First-name variants count as the same player (Yegor/Egor)."""
    n = _pkey(norm(re.sub(r"\(#\d+\)", "", name)))
    for t in (g["home"], g["away"]):
        if t not in _rosters:
            _rosters[t] = {_pkey(x) for x in results.roster_names(t)}
        if n in _rosters[t] or n in _recent_names(t, day):
            return True
    return False


def grade_leg(c: dict, res: dict) -> tuple[str, str]:
    """One bet -> ('win' | 'loss' | 'void' | 'pending' | 'error', detail)."""
    g = res["games"].get(c["game_key"])
    if g is None:
        return "error", "game not found in NHL results"
    if g["state"] in VOID_STATES:
        return "void", f"game {g['state']}"
    if not g["final"]:
        return "pending", f"game state {g['state']}"
    m, line = c["market"], _num(c.get("line"))
    team = c.get("team") if isinstance(c.get("team"), str) else None
    score = {g["home"]: g["home_score"], g["away"]: g["away_score"]}
    p1 = {g["home"]: g["p1_home"], g["away"]: g["p1_away"]}
    opp = {g["home"]: g["away"], g["away"]: g["home"]}
    fs = f"{g['away']} {g['away_score']}-{g['home_score']} {g['home']}" + (f" ({g['last_period']})" if g["last_period"] != "REG" else "")
    if m == "ml":
        val, detail = score[team] > score[opp[team]], fs
    elif m == "spread":
        val, detail = score[team] - score[opp[team]], fs
    elif m == "total":
        val, detail = score[g["home"]] + score[g["away"]], fs
    elif m == "team_total":
        val, detail = score[team], fs
    elif m == "p1_result":
        detail = f"1P {g['away']} {g['p1_away']}-{g['p1_home']} {g['home']}"
        val = p1[g["home"]] == p1[g["away"]] if team == "TIE" else p1[team] > p1[opp[team]]
    elif m == "p1_total":
        val, detail = g["p1_home"] + g["p1_away"], f"1P {g['p1_away']}-{g['p1_home']}"
    elif m in STAT:
        name = c.get("player")
        p = _find_player(str(name), g)
        if p is AMBIGUOUS:
            return "error", f"{name} is ambiguous (two skaters with this name dressed)"
        if p is None:
            if _on_roster(str(name), g, res.get("date")):
                return "void", f"{name} did not dress"
            return "error", f"{name} not matched to boxscore"
        if p["toi_sec"] == 0:
            return "void", f"{name} no ice time"
        val, detail = p[STAT[m]], f"{p['name']} {p[STAT[m]]} {STAT[m]}"
    else:
        return "error", f"unknown market {m}"
    if isinstance(val, bool):
        happened = val
    else:
        if line is None:
            return "error", "no line"
        if val == line:
            return "void", detail + " (push)"
        happened = val > line
    won = happened if c["side"] == "yes" else not happened
    return ("win" if won else "loss"), detail


GOBLIN_DETAIL = "PrizePicks goblin (alternate, Over-only line) mispriced as a standard 3x pick; not bettable at that price"


def pp_goblins(cands: pd.DataFrame) -> set[str]:
    """PrizePicks candidates from the *_alternate markets (goblins at -137, demons at +100).

    Standard PrizePicks projections are offered Over and Under; goblins/demons are Over only.
    Before the 2026-11-09 fix, alternate-market goblins slipped into the candidates priced as
    standard 3x picks (their real payout is lower). Graded as void so they don't count.
    """
    c = cands.reset_index() if "cand_id" not in cands.columns else cands
    pp = c[c["venue"] == "prizepicks"]
    if pp.empty:
        return set()
    sides = pp.groupby(["game_key", "market", "player", "line"])["side"].transform("nunique")
    return set(pp.loc[sides < 2, "cand_id"])


INPLAY_DETAIL = "locked after puck drop (in-play price); void"


def inplay_games(day: date, picks: pd.DataFrame) -> set[str]:
    """Games already in play at the pick-lock odds snapshot (commence time <= snapshot time).

    Picks on them were priced off live in-game lines: not a pre-game bet, graded void with no CLV.
    Happens when GitHub runs the lock hours late (12-04 SJS@NYI, 12-06 NSH@STL); the lock now drops
    those games (run_picks.pregame_odds), this catches picks locked before that fix (2026-12-07).
    """
    if picks.empty or "odds_snapshot" not in picks:
        return set()
    snap = str(picks["odds_snapshot"].dropna().iloc[0]).split(".")[0].zfill(4) if picks["odds_snapshot"].notna().any() else ""
    f = DATA / "odds" / day.isoformat() / snap / "odds_long.csv"
    if not snap or not f.exists():
        return set()
    o = pd.read_csv(f, usecols=["snapshot_et", "commence_utc", "home", "away"])
    live = pd.to_datetime(o["commence_utc"], utc=True) <= pd.to_datetime(o["snapshot_et"], utc=True)
    return set((o["away"] + "@" + o["home"])[live])


def _prod(xs):
    out = 1.0
    for x in xs:
        if x is None:
            return None
        out *= x
    return out


def grade_day(day: date, backfill: bool = True) -> pd.DataFrame | None:
    pp = DATA / "picks" / f"{day.isoformat()}.csv"
    if not pp.exists():
        return None
    picks = pd.read_csv(pp)
    cands = pd.read_csv(DATA / "picks" / f"{day.isoformat()}_candidates.csv.gz").set_index("cand_id")
    res = results.fetch(day)
    if backfill and res.get("all_final"):
        try:
            closing.backfill(day)
        except Exception as e:  # noqa: BLE001
            print(f"Kalshi backfill failed: {e}")
    cp = DATA / "closing" / f"{day.isoformat()}.csv"
    close = pd.read_csv(cp).set_index("cand_id") if cp.exists() else pd.DataFrame()
    goblins = pp_goblins(cands)
    inplay = inplay_games(day, picks)

    def gl(c: dict) -> tuple[str, str]:
        if c.get("game_key") in inplay:
            return "void", INPLAY_DETAIL
        return ("void", GOBLIN_DETAIL) if c.get("cand_id") in goblins else grade_leg(c, res)

    def cl(cid: str, col: str):
        return _num(close.at[cid, col]) if (len(close) and cid in close.index and col in close) else None

    def leg(cid: str) -> dict:
        if cid in cands.index:
            d = {"cand_id": cid, **cands.loc[cid].to_dict()}
            d["cost"] = _fixed_cost(d.get("venue"), _num(d.get("cost")), day)
            return d
        return {"cand_id": cid, "market": "?"}

    out = []
    for r in picks.to_dict("records"):
        cid = r["cand_id"]
        stake = _num(r.get("stake")) or 1.0
        cost, price = _fixed_cost(r.get("venue"), _num(r["cost"]), day), _num(r["price"])
        rec = {k: r.get(k) for k in ("date", "method", "pick_no", "venue", "game_key", "market", "selection", "cand_id")}
        rec.update(price=price, cost=cost, stake=stake)
        if cid.startswith(("parlay|", "entry|")):
            legs = [leg(x) for x in split_legs(r["legs"])]
            graded = [gl(lg) for lg in legs]
            res_list = [x[0] for x in graded]
            rec["bucket"] = "parlay"
            rec["legs_result"] = ",".join({"win": "W", "loss": "L", "void": "V", "pending": "P", "error": "E"}[x] for x in res_list)
            rec["detail"] = " | ".join(d for _, d in graded)
            entry = cid.startswith("entry|")
            if "error" in res_list:
                result = "error"
            elif "pending" in res_list:
                result = "pending"
            elif entry and "void" in res_list:
                result = "void"
            elif "loss" in res_list:
                result = "loss"
            elif all(x == "void" for x in res_list):
                result = "void"
            else:
                result = "win"
            if result == "win":
                if entry:
                    profit = stake * (1 / cost - 1)
                else:
                    eff = _prod([_num(lg.get("cost")) for lg, x in zip(legs, res_list) if x == "win"])
                    profit = stake * (1 / eff - 1) if eff else None
            else:
                profit = {"loss": -stake, "void": 0.0}.get(result)
            fair_close = _prod([cl(lg["cand_id"], "close_fair") for lg in legs])
            rec["close_fair"] = fair_close
            rec["fair_clv"] = None if fair_close is None or cost is None else fair_close - cost
            if all(lg.get("venue") == "kalshi" for lg in legs):
                mid = _prod([cl(lg["cand_id"], "close_mid") for lg in legs])
                px = _prod([_num(lg.get("price")) for lg in legs])
                rec["close_mid"] = mid
                rec["kalshi_clv"] = None if mid is None or px is None else mid - px
        else:
            rec["bucket"] = "single"
            result, rec["detail"] = gl(r)
            profit = {"win": stake * (1 / cost - 1) if cost else None, "loss": -stake, "void": 0.0}.get(result)
            rec["close_fair"] = cl(cid, "close_fair")
            rec["fair_clv"] = None if rec["close_fair"] is None or cost is None else rec["close_fair"] - cost
            if r["venue"] == "kalshi":
                rec["close_mid"] = cl(cid, "close_mid")
                rec["kalshi_clv"] = None if rec["close_mid"] is None or price is None else rec["close_mid"] - price
                # Kalshi never voids: a player who doesn't play, or a game cancelled/postponed >48h,
                # settles at Kalshi's "last fair price". Proxy: the Kalshi mid at listed start.
                if result == "void" and rec["close_mid"] is not None and cost and rec["detail"] != INPLAY_DETAIL:
                    result = "fair"
                    profit = stake * (rec["close_mid"] / cost - 1)
                    rec["detail"] = f"{rec['detail']}; Kalshi settles at last fair price ~{rec['close_mid']:.2f}"
        rec["result"], rec["profit"] = result, profit
        if GOBLIN_DETAIL in str(rec.get("detail")) or (rec["bucket"] == "single" and rec["detail"] == INPLAY_DETAIL):
            rec["fair_clv"] = rec["kalshi_clv"] = None  # the price paid was never real: no CLV
        fc, kc = rec.get("fair_clv"), rec.get("kalshi_clv")
        # tolerance: a Kalshi mid equal to the price can come out as +3e-17 and count as beating the close
        rec["beat_close"] = (fc > CLV_EPS) if fc is not None else ((kc > CLV_EPS) if kc is not None else None)
        out.append(rec)

    df = pd.DataFrame(out)
    for col in GRADED_COLS:
        if col not in df:
            df[col] = None
    df = df[GRADED_COLS]
    path = DATA / "graded" / f"{day.isoformat()}.csv"
    path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(path, index=False)
    n = df["result"].value_counts().to_dict()
    print(f"{day}: graded {len(df)} picks {n}  units {df['profit'].sum():+.2f}")
    return df


def _needs_grading(day: date) -> bool:
    path = DATA / "graded" / f"{day.isoformat()}.csv"
    if not path.exists():
        return True
    g = pd.read_csv(path)
    if g["result"].isin(["pending", "error"]).any():
        return True
    # one-off: slates graded before the 2026-11-09 goblin fix still count goblin picks
    cp = DATA / "picks" / f"{day.isoformat()}_candidates.csv.gz"
    if (g["venue"] == "prizepicks").any() and cp.exists():
        gob = pp_goblins(pd.read_csv(cp))
        legs = g["cand_id"].astype(str).str.replace(r"^(parlay|entry)\|", "", regex=True).str.split(r"\|\|")
        hit = legs.map(lambda xs: any(x in gob for x in xs))
        return bool((hit & (g["detail"].astype(str).str.find("goblin") < 0)).any())
    return False


def pick_dates() -> list[date]:
    out = []
    for p in (DATA / "picks").glob("*.csv"):
        if re.fullmatch(r"\d{4}-\d{2}-\d{2}\.csv", p.name):
            out.append(date.fromisoformat(p.stem))
    return sorted(out)


def main(argv: list[str]) -> None:
    today = datetime.now(ET).date()
    days = [date.fromisoformat(a) for a in argv if re.fullmatch(r"\d{4}-\d{2}-\d{2}", a)]
    if not days:
        days = [d for d in pick_dates() if d < today and _needs_grading(d)]
    if not days:
        print("Nothing new to grade.")
    for d in days:
        grade_day(d, backfill="--no-backfill" not in argv)
    scoreboard.build()


if __name__ == "__main__":
    main(sys.argv[1:])
