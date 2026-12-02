"""Exploratory follow-ups to T1-T7 on 2025-26 (NOT pre-registered; no credits).

1. Kalshi vs Pinnacle at every snapshot: can Evan buy a Kalshi moneyline below Pinnacle's fair price
   (after the taker fee) at any time of day, and what is the CLV of every Kalshi side vs Pinnacle's close?
2. Underdog vs Pinnacle on SOG / points props at pick time and at the close: how often does an Underdog pick
   (1.871x per pick) price below Pinnacle's no-vig fair?
3. Totals: how much CLV does the M3 totals direction get from the first price (the T7 effect, sized)?

python -m nhlpipe.timing.explore  -> data/timing/explore_20252026.md
"""
import glob
import gzip
import json
import math
import re
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import poisson

from ..candidates import pickem_decimal
from ..fair import power_fair
from ..names import norm
from .analyze import ols_cluster
from .table import abbr, prob

ROOT = Path(__file__).resolve().parents[2] / "data"
OUT = ROOT / "timing"
SLOTS = ["open", "morn", "skate", "pick", "pre"]


def kalshi_fee(p):
    return np.ceil(0.07 * p * (1 - p) * 100) / 100


def kalshi(px: pd.DataFrame) -> list[str]:
    close = px[px["slot"] == "close"].set_index("game_id")["pin_ml_home"]
    rows = []
    for slot in SLOTS:
        s = px[px["slot"] == slot].dropna(subset=["kal_home_ask", "kal_away_ask", "pin_ml_home"]).copy()
        s["close"] = s["game_id"].map(close)
        s = s.dropna(subset=["close"])
        for side in ("home", "away"):
            ask = s[f"kal_{side}_ask"]
            fair = s["pin_ml_home"] if side == "home" else 1 - s["pin_ml_home"]
            cf = s["close"] if side == "home" else 1 - s["close"]
            cost = ask + kalshi_fee(ask)
            rows.append(pd.DataFrame({"slot": slot, "gid": s["game_id"], "edge": fair - cost, "clv": cf - cost,
                                      "over": s["kal_home_ask"] + s["kal_away_ask"] - 1}))
    r = pd.concat(rows)
    L = ["## 1. Kalshi moneyline vs Pinnacle, by time of day (Mar-Apr 2026; the archive has Kalshi only from March)", "",
         "| Snapshot | Games | Kalshi overround (median) | Sides priced below Pinnacle fair after fee | Best edge, pts | Avg CLV of a Kalshi side vs Pinnacle close, pts |",
         "|---|--:|--:|--:|--:|--:|"]
    for slot in SLOTS:
        t = r[r["slot"] == slot]
        if t.empty:
            continue
        L.append(f"| {slot} | {t['gid'].nunique()} | {100*t['over'].median():.1f} pts | {(t['edge'] > 0).sum()} of {len(t)} | "
                 f"{100*t['edge'].max():+.1f} | {100*t['clv'].mean():+.2f} |")
    return L + [""]


def _res() -> dict:
    res = {}
    for f in glob.glob(str(ROOT / "backtest" / "nhl" / "days" / "*.json.gz")):
        d = json.loads(gzip.decompress(Path(f).read_bytes()))
        for g in d["games"]:
            for s in g.get("skaters", []):
                res[(g["home"], g["away"], d["date"], norm(s["name"]))] = (s.get("points"), s.get("sog"))
    return res


def underdog() -> list[str]:
    res = _res()
    rows = []
    files = sorted(glob.glob(str(ROOT / "backtest" / "odds" / "event" / "2025-*" / "*")) +
                   glob.glob(str(ROOT / "backtest" / "odds" / "event" / "2026-0*" / "*")))
    for f in files:
        d = json.loads(gzip.decompress(Path(f).read_bytes()))
        e = d.get("data")
        if not isinstance(e, dict) or "bookmakers" not in e:
            continue
        t = re.search(r"(\d{8}T\d{6}Z)", f).group(1)
        slot = "pick (13:50 ET)" if t[9:13] in ("1750", "1850") else "close (~2 min before)"
        st = pd.Timestamp(e["commence_time"])
        date = st.tz_convert("America/New_York").strftime("%Y-%m-%d")
        h, a = abbr(e["home_team"]), abbr(e["away_team"])
        pin, ud = {}, []
        for b in e["bookmakers"]:
            for m in b["markets"]:
                if m["key"] not in ("player_points", "player_shots_on_goal"):
                    continue
                for o in m["outcomes"]:
                    k = (m["key"], norm(o.get("description", "")), o.get("point"))
                    if b["key"] == "pinnacle":
                        pin.setdefault(k, {})[o["name"]] = prob(o["price"])
                    elif b["key"] == "underdog":
                        ud.append((k, o["name"], o["price"], o.get("multiplier")))
        for k, side, price, mult in ud:
            if k[2] is None or float(k[2]).is_integer():
                continue
            pp = pin.get(k)
            if not pp or len(pp) < 2:
                continue
            fair = power_fair(pd.Series([pp["Over"], pp["Under"]]))
            fs = float(fair.iloc[0] if side == "Over" else fair.iloc[1])
            dec = pickem_decimal("underdog", price, mult)
            r = res.get((h, a, date, k[1]))
            y = np.nan
            if r:
                v = r[0] if k[0] == "player_points" else r[1]
                if v is not None:
                    y = float((v > k[2]) if side == "Over" else (v < k[2]))
            rows.append({"slot": slot, "market": k[0], "edge": fs - 1 / dec, "fair": fs, "be": 1 / dec, "y": y})
    df = pd.DataFrame(rows)
    L = ["## 2. Underdog props vs Pinnacle (2025-26, same player and line; 1.871x per pick = 53.4% breakeven)", "",
         "Underdog's line matched Pinnacle's main line every time it was listed.", "",
         "| Snapshot | Market | Underdog picks | Share with Pinnacle fair above breakeven | Avg edge of those, pts | Graded | Hit rate |",
         "|---|---|--:|--:|--:|--:|--:|"]
    for (slot, mk), t in df.groupby(["slot", "market"]):
        pos = t[t["edge"] > 0]
        L.append(f"| {slot} | {mk} | {len(t)} | {100*len(pos)/len(t):.1f}% | {100*pos['edge'].mean():+.1f} | "
                 f"{pos['y'].notna().sum()} | {100*pos['y'].mean():.1f}% |")
    pos = df[df["edge"] > 0]
    L += ["", f"All positive-edge picks pooled: {pos['y'].notna().sum()} graded, hit {100*pos['y'].mean():.1f}% vs "
              f"{100*pos['fair'].mean():.1f}% Pinnacle fair and {100*pos['be'].mean():.1f}% breakeven.", ""]
    return L


def _pov(lam, pt):
    if float(pt).is_integer():
        po = 1 - poisson.cdf(pt, lam)
        pu = poisson.cdf(pt - 1, lam)
        return po / (po + pu)
    return 1 - poisson.cdf(math.floor(pt), lam)


def _lam(pt, ov):
    lo, hi = 1.0, 15.0
    for _ in range(50):
        m = (lo + hi) / 2
        if _pov(m, pt) < ov:
            lo = m
        else:
            hi = m
    return (lo + hi) / 2


def totals(px: pd.DataFrame, g: pd.DataFrame) -> list[str]:
    px = px.dropna(subset=["pin_tot_point", "pin_tot_over"]).copy()
    px["lam"] = [_lam(p, o) for p, o in zip(px["pin_tot_point"], px["pin_tot_over"])]
    first = px[px["slot"].isin(["open", "morn"])].sort_values("hours_before", ascending=False).drop_duplicates("game_id").set_index("game_id")
    close = px[px["slot"] == "close"].set_index("game_id")
    s = g.set_index("game_id")[["date", "m3_tot0", "total_goals"]].copy()
    s["part"] = np.where(s["date"] <= "2026-01-31", "discovery", "holdout")
    s["pt0"], s["ov0"], s["l0"], s["lc"] = first["pin_tot_point"], first["pin_tot_over"], first["lam"], close["lam"]
    s = s.dropna(subset=["pt0", "l0", "lc", "m3_tot0"])
    s = s[s["date"] >= "2025-10-15"]
    s["gap"] = s["m3_tot0"] - s["l0"]
    mu = s.loc[s["part"] == "discovery", "gap"].mean()
    s["dg"] = s["gap"] - mu
    s["dir"] = np.sign(s["dg"])
    s["clv"] = [d * (_pov(lc, p) - _pov(l0, p)) * 100 for d, lc, l0, p in zip(s["dir"], s["lc"], s["l0"], s["pt0"])]
    L = ["## 3. Totals: the M3 direction from the first price (sizing T7)", "",
         "Implied mean goals from Pinnacle's main line (Poisson, pushes handled). M3's level bias removed with the discovery mean.", "",
         "| Part | Games | Slope of implied-total move on M3 gap (z) | CLV, all games, pts | CLV, top quarter of gap, pts |", "|---|--:|--:|--:|--:|"]
    for part in ("discovery", "holdout"):
        t = s[s["part"] == part]
        b, se = ols_cluster((t["lc"] - t["l0"]).to_numpy(), t["gap"].to_numpy(), t["date"].to_numpy())
        top = t[t["dg"].abs() >= t["dg"].abs().quantile(0.75)]
        L.append(f"| {part} | {len(t)} | {b:.3f} ({b/se:+.1f}) | {t['clv'].mean():+.2f} | {top['clv'].mean():+.2f} |")
    return L + [""]


def run() -> str:
    px = pd.read_csv(OUT / "prices_20252026.csv.gz")
    px = px[px["date"] >= "2025-10-15"]
    g = pd.read_csv(OUT / "games_20252026.csv")
    L = ["# Market timing: exploratory follow-ups, 2025-26 (not pre-registered)", "",
         "Question behind all three: is there any time of day when a price Evan can actually take (Kalshi, Underdog) "
         "is better than Pinnacle's fair price by more than the cost of taking it?", ""]
    L += kalshi(px) + underdog() + totals(px, g)
    txt = "\n".join(L) + "\n"
    (OUT / "explore_20252026.md").write_text(txt)
    return txt


if __name__ == "__main__":
    print(run())
