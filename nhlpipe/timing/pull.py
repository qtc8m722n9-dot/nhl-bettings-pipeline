"""Market-timing snapshots (T1-T7, docs/hypotheses_2026-12-02_timing.md).

For every regular-season game date D: one featured snapshot (h2h, spreads,
totals; Pinnacle + US books, 30 credits) at each of
  OPEN  D-1 18:00 ET, MORN D 08:00 ET, SKATE D 11:00 ET, PRE D 17:00 ET.
PICK (13:50 ET) and per-slot CLOSE snapshots are already cached for 2025-26.
Every response is cached by oddshist and never bought twice.

python -m nhlpipe.backtest.cli timing_pull SEASON [START END] [slots]
"""
import gzip
import json
from datetime import date, datetime, time, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

from ..backtest import oddshist

ET = ZoneInfo("America/New_York")
ROOT = Path(__file__).resolve().parents[2] / "data"
SLOTS = {  # name -> (day offset, ET clock time)
    "open": (-1, time(18, 0)),
    "morn": (0, time(8, 0)),
    "skate": (0, time(11, 0)),
    "pick": (0, time(13, 50)),
    "pre": (0, time(17, 0)),
}
BUY = ("open", "morn", "skate", "pre")


def snap_iso(d: date, slot: str) -> str:
    off, t = SLOTS[slot]
    dt = datetime.combine(d + timedelta(days=off), t, tzinfo=ET)
    return dt.astimezone(ZoneInfo("UTC")).strftime("%Y-%m-%dT%H:%M:%SZ")


def schedule(season: str) -> list[dict]:
    d = json.loads(gzip.decompress((ROOT / "shots2" / "schedule" / f"{season}.json.gz").read_bytes()))
    return [g for g in d["games"] if str(g["game_id"])[4:6] == "02"]


def dates(season: str, start: str | None = None, end: str | None = None) -> list[date]:
    ds = sorted({g["date"] for g in schedule(season)})
    if start:
        ds = [x for x in ds if x >= start]
    if end:
        ds = [x for x in ds if x <= end]
    return [date.fromisoformat(x) for x in ds]


def pull(season: str, start: str | None = None, end: str | None = None, slots: str = ",".join(BUY)) -> None:
    print("usage before:", oddshist.usage(), flush=True)
    want = slots.split(",")
    n = 0
    for d in dates(season, start, end):
        for s in want:
            iso = snap_iso(d, s)
            try:
                r = oddshist.featured(iso)
            except oddshist.BudgetExceeded as e:
                print(e, flush=True)
                print("done", n, oddshist.SPENT, oddshist.LAST_HEADERS)
                return
            n += 1
            if n % 40 == 0:
                print(d, s, len(r.get("data", []) or []), "events", oddshist.SPENT, oddshist.LAST_HEADERS, flush=True)
    print("done", n, "snapshots", oddshist.SPENT, oddshist.LAST_HEADERS)


def probe_niche(n: str = "4") -> None:
    """Archive coverage of niche props (saves, blocks, assists, PP points) on a few 2025-26 games."""
    import glob
    print("usage before:", oddshist.usage(), flush=True)
    mk = ["player_total_saves", "player_blocked_shots", "player_assists", "player_power_play_points"]
    files = sorted(glob.glob(str(ROOT / "backtest" / "odds" / "featured" / "2026-03-1*" / "*T1[78]5000Z*")))[:2]
    done = 0
    for f in files:
        snap = json.loads(gzip.decompress(Path(f).read_bytes()))
        iso = Path(f).name[:16]
        iso = f"{iso[:4]}-{iso[4:6]}-{iso[6:8]}T{iso[9:11]}:{iso[11:13]}:{iso[13:15]}Z"
        for ev in (snap.get("data") or [])[: int(n) // 2]:
            d = oddshist.event_odds(ev["id"], iso, mk)
            e = d.get("data") or {}
            if "error" in d:
                print("  error", d)
            print(ev["away_team"], "@", ev["home_team"], iso)
            for b in e.get("bookmakers", []):
                print("  ", b["key"], {m["key"]: len(m["outcomes"]) for m in b["markets"]})
            done += 1
    print("done", done, oddshist.SPENT, oddshist.LAST_HEADERS)


def pull_goalies(season: str) -> None:
    """Starting goalies per game from NHL box scores (free) -> data/timing/nhl/<season>/<date>.json.gz."""
    from ..http import get_json
    out = ROOT / "timing" / "nhl" / season
    by_date: dict[str, list] = {}
    for g in schedule(season):
        if g.get("state") in ("OFF", "FINAL"):
            by_date.setdefault(g["date"], []).append(g)
    n = 0
    for d, gs in sorted(by_date.items()):
        path = out / f"{d}.json.gz"
        if path.exists():
            continue
        recs = []
        for g in gs:
            try:
                box = get_json(f"https://api-web.nhle.com/v1/gamecenter/{g['game_id']}/boxscore")
            except Exception as e:  # noqa: BLE001
                print("box failed", g["game_id"], str(e)[:80], flush=True)
                continue
            gl = []
            for side, team in (("homeTeam", g["home"]), ("awayTeam", g["away"])):
                for p in box.get("playerByGameStats", {}).get(side, {}).get("goalies", []):
                    gl.append({"pid": str(p["playerId"]), "team": team, "starter": bool(p.get("starter")),
                               "saves": p.get("saves"), "toi": p.get("toi")})
            recs.append({"game_id": g["game_id"], "home": g["home"], "away": g["away"], "goalies": gl})
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(gzip.compress(json.dumps({"date": d, "games": recs}).encode()))
        n += 1
        if n % 20 == 0:
            print("goalies", d, flush=True)
    print("goalie days written", n)


def season_2425() -> None:
    """2024-25 confirmation (T5/T6b): OPEN + MORN snapshots; PICK is already cached. Then starters."""
    pull("20242025", None, None, "open,morn")
    pull_goalies("20242025")


def pull_scores(*seasons: str) -> None:
    """Official finals (shootout winner +1, as books settle) from the NHL score endpoint (free).
    -> data/timing/nhl/<season>/scores.json.gz"""
    from ..http import get_json
    for season in seasons:
        out = ROOT / "timing" / "nhl" / season / "scores.json.gz"
        if out.exists():
            continue
        recs = []
        for d in dates(season):
            sc = get_json(f"https://api-web.nhle.com/v1/score/{d.isoformat()}")
            for g in sc.get("games", []):
                if g.get("gameType") != 2:
                    continue
                recs.append({"game_id": g["id"], "date": d.isoformat(), "home": g["homeTeam"]["abbrev"],
                             "away": g["awayTeam"]["abbrev"], "home_score": g["homeTeam"].get("score"),
                             "away_score": g["awayTeam"].get("score"),
                             "last_period": (g.get("gameOutcome") or {}).get("lastPeriodType")})
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_bytes(gzip.compress(json.dumps(recs).encode()))
        print(season, len(recs), "games", flush=True)


def pick_featured(*seasons: str) -> None:
    """One featured snapshot (h2h, spreads, totals) at 13:50 ET per game date (G1-G4)."""
    print("usage before:", oddshist.usage(), flush=True)
    for season in seasons:
        n = 0
        for d in dates(season):
            try:
                oddshist.featured(snap_iso(d, "pick"))
            except oddshist.BudgetExceeded as e:
                print(e, flush=True)
                return
            n += 1
        print(season, n, "snapshots", oddshist.SPENT, oddshist.LAST_HEADERS, flush=True)
