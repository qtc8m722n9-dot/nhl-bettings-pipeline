"""Re-analysis from scratch with changed assumptions (Evan asked 2026-12-02). No credits.

Rebuilds the price tables from the raw cached snapshots under each variant and recomputes the headline numbers:
  base        power de-vig, first price = D-1 18:00 ET if posted else D 08:00 ET
  mult        multiplicative de-vig
  morn_only   first price = D 08:00 ET for every game
  open_only   only games Pinnacle had posted by D-1 18:00 ET
  no_ot       outcome tests without games that went to overtime / shootout

python -m nhlpipe.timing.robust -> data/timing/robust.md
"""
import os
from pathlib import Path

import numpy as np
import pandas as pd

from . import scan
from .analyze import _backups, logit, mean_cluster, ols_cluster

ROOT = Path(__file__).resolve().parents[2] / "data"
OUT = ROOT / "timing"


def _first(w: pd.DataFrame, how: str) -> pd.DataFrame:
    w = w.copy()
    if how == "morn_only":
        for c in ("p", "q", "qpt", "lam"):
            w[f"{c}_first"] = w.get(f"{c}_morn")
    elif how == "open_only":
        w = w[w["p_open"].notna()].copy()
        for c in ("p", "q", "qpt", "lam"):
            w[f"{c}_first"] = w.get(f"{c}_open")
    return w


def headline(w: pd.DataFrame, season: str, no_ot: bool = False) -> dict:
    late = "close" if season == "20252026" else "pick"
    gm = pd.read_csv(ROOT / "bullseye" / f"games_{season}.csv")[["game_id", "hr", "ar"]]
    w = w.merge(gm, on="game_id", how="left").merge(_backups(season), on="game_id", how="left")
    out = {}
    t = w.dropna(subset=["p_first", f"p_{late}"])
    m, s = mean_cluster((t[f"p_{late}"] - t["p_first"]) * 100, t["date"])
    out["home drift, pts (z)"] = (m, m / s, len(t))
    rows = []
    for side, sg in (("home", 1), ("away", -1)):
        b = t[t[f"{side}_backup"] == 1]
        rows.append(pd.DataFrame({"mv": sg * (b[f"p_{late}"] - b["p_first"]) * 100, "date": b["date"]}))
    b = pd.concat(rows)
    m, s = mean_cluster(b["mv"], b["date"])
    out["backup-goalie team drift, pts (z)"] = (m, m / s, len(b))
    fav = np.where(t["p_first"] >= 0.5, 1, -1)
    m, s = mean_cluster(fav * (t[f"p_{late}"] - t["p_first"]) * 100, t["date"])
    out["favourite drift, pts (z)"] = (m, m / s, len(t))
    tt = w.dropna(subset=["lam_first", f"lam_{late}"])
    m, s = mean_cluster(tt[f"lam_{late}"] - tt["lam_first"], tt["date"])
    out["total drift, goals (z)"] = (m, m / s, len(tt))
    # outcome tests
    for c in (f"q_{late}", f"qpt_{late}"):
        if c not in w:
            w[c] = np.nan
    o = w.dropna(subset=[f"p_{late}", "home_win", "margin"])
    if no_ot:
        o = o[o["hr"] != o["ar"]]
    fv = np.where(o[f"p_{late}"] >= 0.5, 1, -1)
    pf = np.where(fv == 1, o[f"p_{late}"], 1 - o[f"p_{late}"])
    yf = np.where(fv == 1, o["home_win"], 1 - o["home_win"])
    m, s = mean_cluster((yf - pf) * 100, o["date"])
    out[f"favourite wins minus {late} price, pts (z)"] = (m, m / s, len(o))
    o = w.dropna(subset=[f"q_{late}", f"qpt_{late}", "margin", f"p_{late}", "home_win"])
    if len(o) < 30:
        out[f"fav -1.5 covers minus {late} price, pts (z)"] = (np.nan, np.nan, 0)
        return out
    if no_ot:
        o = o[o["hr"] != o["ar"]]
    hf = o[f"qpt_{late}"] < 0
    cover = np.where(hf, o["margin"] >= 2, o["margin"] <= -2).astype(float)
    qq = np.where(hf, o[f"q_{late}"], 1 - o[f"q_{late}"])
    m, s = mean_cluster((cover - qq) * 100, o["date"])
    out[f"fav -1.5 covers minus {late} price, pts (z)"] = (m, m / s, len(o))
    return out


def run() -> str:
    L = ["# Re-analysis with changed assumptions", "",
         "Each row rebuilt from the raw cached snapshots. 2025-26 end point = close; 2024-25 end point = 13:50 ET pick "
         "(no 2024-25 closes). Cells: estimate (z, n).", ""]
    variants = [("base", {}, "base", False), ("mult de-vig", {"DEVIG": "mult"}, "base", False),
                ("first = 8 AM only", {}, "morn_only", False), ("first = night-before only", {}, "open_only", False),
                ("no OT/shootout games (outcome rows only)", {}, "base", True)]
    for season in ("20252026", "20242025"):
        tab = {}
        for name, env, how, no_ot in variants:
            old = os.environ.get("DEVIG")
            os.environ.pop("DEVIG", None)
            os.environ.update(env)
            try:
                w = scan.frame(season)
            finally:
                os.environ.pop("DEVIG", None)
                if old:
                    os.environ["DEVIG"] = old
            lo = "2025-10-15" if season == "20252026" else "2024-10-15"
            w = _first(w[w["date"] >= lo], how)
            tab[name] = headline(w, season, no_ot)
        rows = list(next(iter(tab.values())).keys())
        L += [f"## {season[:4]}-{season[6:]}", "", "| Quantity | " + " | ".join(tab) + " |", "|---|" + "--:|" * len(tab)]
        for r in rows:
            L.append(f"| {r} | " + " | ".join(f"{tab[v][r][0]:+.2f} ({tab[v][r][1]:+.1f}, {tab[v][r][2]})" for v in tab) + " |")
        L.append("")
    txt = "\n".join(L) + "\n"
    (OUT / "robust.md").write_text(txt)
    return txt


if __name__ == "__main__":
    print(run())
