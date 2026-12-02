"""G1-G4 (docs/hypotheses_2026-12-02_seasons.md): outcome vs Pinnacle pick-time price over 2022-25. No credits.

python -m nhlpipe.timing.gtests -> data/timing/g_tests.md
"""
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

from . import scan
from .analyze import mean_cluster

ROOT = Path(__file__).resolve().parents[2] / "data"
OUT = ROOT / "timing"
SEASONS = ["20222023", "20232024", "20242025"]


def rows(season: str) -> dict[str, pd.DataFrame]:
    w = scan.frame(season)
    lo = {"20222023": "2022-10-15", "20232024": "2023-10-15", "20242025": "2024-10-15", "20252026": "2025-10-15"}[season]
    w = w[w["date"] >= lo]
    out = {}
    t = w.dropna(subset=["p_pick"])
    fav = t["p_pick"] >= 0.5
    pf = np.where(fav, t["p_pick"], 1 - t["p_pick"])
    yf = np.where(fav, t["home_win"], 1 - t["home_win"])
    out["G1"] = pd.DataFrame({"r": (yf - pf) * 100, "date": t["date"], "strong": pf >= 0.62})
    if "q_pick" in w:
        t = w.dropna(subset=["q_pick", "qpt_pick"])
        hf = t["qpt_pick"] < 0
        cov = np.where(hf, t["margin"] >= 2, t["margin"] <= -2).astype(float)
        q = np.where(hf, t["q_pick"], 1 - t["q_pick"])
        pfav = np.where(hf, t["p_pick"], 1 - t["p_pick"])
        out["G2"] = pd.DataFrame({"r": (cov - q) * 100, "date": t["date"], "strong": pfav >= 0.62})
    t = w.dropna(subset=["pt_pick", "ov_pick"])
    t = t[t["total"] != t["pt_pick"]]
    ov = (t["total"] > t["pt_pick"]).astype(float)
    r = (ov - t["ov_pick"]) * 100
    hi = t["pt_pick"] >= 6.5
    out["G3"] = pd.DataFrame({"r": r[hi], "date": t["date"][hi], "strong": False})
    b2b = (t["home_b2b"] == 1) | (t["away_b2b"] == 1)
    out["G4"] = pd.DataFrame({"r": r[b2b], "date": t["date"][b2b], "strong": False})
    out["all overs"] = pd.DataFrame({"r": r, "date": t["date"], "strong": False})
    return out


def run() -> str:
    per = {s: rows(s) for s in SEASONS + ["20252026"]}
    pred = {"G1": -1, "G2": -1, "G3": 0, "G4": -1, "all overs": 0}
    names = {"G1": "favourite wins minus price", "G2": "favourite -1.5 covers minus price",
             "G3": "over on totals 6.5+, minus price", "G4": "over with a team on a back-to-back, minus price",
             "all overs": "(secondary) every over, minus price"}
    L = ["# G1-G4: outcomes vs Pinnacle's 13:50 ET price, three fresh seasons", "",
         "Registered in `docs/hypotheses_2026-12-02_seasons.md` before the data was pulled. Official finals (shootout goal counts). "
         "Cells: points (z, n). Pooled = 2022-23 + 2023-24 + 2024-25 (2025-26 is shown for reference, it generated the leads).", "",
         "| Test | 2022-23 | 2023-24 | 2024-25 | Pooled | p | 2025-26 (ref) |", "|---|--:|--:|--:|--:|--:|--:|"]
    res = []
    for k in pred:
        cells, pool = [], []
        for s in SEASONS + ["20252026"]:
            d = per[s].get(k)
            if d is None or len(d) < 30:
                cells.append("–")
                continue
            m, se = mean_cluster(d["r"], d["date"])
            cells.append(f"{m:+.2f} ({m/se:+.1f}, {len(d)})")
            if s in SEASONS:
                pool.append(d)
        pdf = pd.concat(pool)
        m, se = mean_cluster(pdf["r"], pdf["date"])
        z = m / se
        p = stats.norm.cdf(z) if pred[k] < 0 else 2 * stats.norm.sf(abs(z))
        signs = [c for c in cells[:3] if c != "–"]
        same = sum(1 for c in signs if (c.startswith("-") if m < 0 else c.startswith("+")))
        res.append({"k": k, "m": m, "z": z, "p": p, "same": same, "nseas": len(signs)})
        L.append(f"| {k} {names[k]} | " + " | ".join(cells[:3]) + f" | {m:+.2f} ({z:+.1f}, {len(pdf)}) | {p:.3f} | {cells[3]} |")
    r = pd.DataFrame(res)
    prim = r[r["k"].isin(["G1", "G2", "G3", "G4"])].sort_values("p").reset_index(drop=True)
    crit = 0.10 * (prim.index + 1) / len(prim)
    ok = prim["p"] <= crit
    kmax = ok[ok].index.max() + 1 if ok.any() else 0
    L += ["", "| Test | Pooled p | BH (q 0.10) | Same sign in >= 2 seasons | Passes |", "|---|--:|---|---|---|"]
    for i, x in prim.iterrows():
        bh = i < kmax
        passes = x["p"] < 0.05 and bh and x["same"] >= 2
        L.append(f"| {x['k']} | {x['p']:.3f} | {'survives' if bh else 'no'} | {x['same']} of {x['nseas']} | {'**yes**' if passes else 'no'} |")
    # strong favourites secondary
    L += ["", "Secondary, strong favourites (62%+ at pick):", ""]
    for k in ("G1", "G2"):
        pool = [per[s][k][per[s][k]["strong"]] for s in SEASONS if k in per[s]]
        if pool:
            pdf = pd.concat(pool)
            m, se = mean_cluster(pdf["r"], pdf["date"])
            L.append(f"- {k} strong favourites: {m:+.2f} pts (z {m/se:+.1f}, n {len(pdf)})")
    txt = "\n".join(L) + "\n"
    (OUT / "g_tests.md").write_text(txt)
    return txt


if __name__ == "__main__":
    print(run())
