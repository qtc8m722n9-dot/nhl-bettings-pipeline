"""U1 check on 2024-25 (docs/hypotheses_2026-12-02_timing_confirm.md). No credits.

python -m nhlpipe.timing.u1 -> data/timing/u1_20242025.md
"""
import glob
import gzip
import json
import re
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

from ..candidates import pickem_decimal
from ..fair import power_fair
from ..names import norm
from .table import abbr, prob

ROOT = Path(__file__).resolve().parents[2] / "data"
BE = 1 / pickem_decimal("underdog", -137, None)


def run() -> str:
    y = pd.read_csv(ROOT / "patterns" / "sog2425.csv.gz")
    y = y.drop_duplicates(["date", "game_key", "key", "line"]).set_index(["date", "game_key", "key", "line"])["y"]
    rows = []
    files = sorted(glob.glob(str(ROOT / "backtest" / "odds" / "event" / "2024-1*" / "*")) +
                   glob.glob(str(ROOT / "backtest" / "odds" / "event" / "2025-0[1-4]*" / "*")))
    for f in files:
        d = json.loads(gzip.decompress(Path(f).read_bytes()))
        e = d.get("data")
        if not isinstance(e, dict) or "bookmakers" not in e:
            continue
        st = pd.Timestamp(e["commence_time"])
        date = st.tz_convert("America/New_York").strftime("%Y-%m-%d")
        gk = f"{abbr(e['away_team'])}@{abbr(e['home_team'])}"
        pin, ud = {}, []
        for b in e["bookmakers"]:
            for m in b["markets"]:
                if m["key"] != "player_shots_on_goal":
                    continue
                for o in m["outcomes"]:
                    k = (norm(o.get("description", "")), o.get("point"))
                    if b["key"] == "pinnacle":
                        pin.setdefault(k, {})[o["name"]] = prob(o["price"])
                    elif b["key"] == "underdog":
                        ud.append((k, o["name"], o["price"], o.get("multiplier")))
        for k, side, price, mult in ud:
            if k[1] is None or float(k[1]).is_integer():
                continue
            pp = pin.get(k)
            if not pp or len(pp) < 2:
                continue
            fair = power_fair(pd.Series([pp["Over"], pp["Under"]]))
            fs = float(fair.iloc[0] if side == "Over" else fair.iloc[1])
            dec = pickem_decimal("underdog", price, mult)
            yo = y.get((date, gk, k[0], k[1]), np.nan)
            hit = np.nan if pd.isna(yo) else (yo if side == "Over" else 1 - yo)
            rows.append({"date": date, "game": gk, "player": k[0], "line": k[1], "side": side, "fair": fs, "be": 1 / dec,
                         "edge": fs - 1 / dec, "hit": hit, "dec": dec})
    df = pd.DataFrame(rows)
    pos = df[(df["edge"] > 0) & df["hit"].notna()]
    resid = pos["hit"] - pos["be"]
    sums = resid.groupby(pos["date"] + pos["game"]).sum()
    se = np.sqrt((sums ** 2).sum())
    z = resid.sum() / se if se > 0 else np.nan
    p = stats.norm.sf(z)
    roi = (pos["hit"] * pos["dec"] - 1).mean()
    L = ["# U1 on 2024-25: Underdog SOG picks priced below Pinnacle", "",
         "Registered in `docs/hypotheses_2026-12-02_timing_confirm.md` before this was run.", "",
         f"- Underdog SOG picks matched to Pinnacle at the same line: {len(df)} ({df['hit'].notna().sum()} graded)",
         f"- Picks with Pinnacle fair > breakeven: {(df['edge'] > 0).sum()} ({100*(df['edge'] > 0).mean():.1f}%), "
         f"on {pos['date'].nunique()} of {df['date'].nunique()} dates; graded {len(pos)}",
         f"- Average edge of those: {100*pos['edge'].mean():+.2f} pts (Pinnacle fair {100*pos['fair'].mean():.1f}%, breakeven {100*pos['be'].mean():.1f}%)",
         f"- Hit rate: {100*pos['hit'].mean():.1f}%",
         f"- Primary: hits minus breakeven = {resid.sum():+.1f} picks, z {z:+.2f}, one-sided p {p:.3f} -> "
         f"{'PASSES' if p < 0.05 else 'does not pass'}",
         f"- ROI per pick at today's payout (as if each were a single at 1.871x x multiplier): {100*roi:+.1f}%",
         f"- Hits vs Pinnacle fair: {100*(pos['hit'] - pos['fair']).mean():+.2f} pts", ""]
    txt = "\n".join(L) + "\n"
    (ROOT / "timing" / "u1_20242025.md").write_text(txt)
    return txt


if __name__ == "__main__":
    print(run())
