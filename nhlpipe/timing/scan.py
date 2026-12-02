"""New-pattern scan on the timing data: moneyline, puck line, totals (exploratory, no credits).

Every candidate is scored on 2025-26 DISCOVERY (Oct 15 - Jan 31), then 2025-26 HOLDOUT (Feb 1 - Apr 16),
then 2024-25 (fresh; it has OPEN/MORN/PICK only, so the late anchor there is PICK instead of CLOSE).
A candidate is only interesting if all three agree in sign and the holdout/2024-25 evidence is not noise.

Market series (Pinnacle no-vig, power):
  ML  p  = P(home wins)
  PL  q  = P(home -1.5 covers) if home is -1.5, else P(away -1.5 covers); "fav21" = that side
  TOT lam = implied mean total goals (Poisson, pushes handled); outcome = over at that snapshot's line

python -m nhlpipe.timing.scan -> data/timing/scan.md, data/timing/scan.csv
"""
import math
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats
from scipy.stats import poisson

from .analyze import logit, logit_offset_cluster, mean_cluster, ols_cluster
from .table import build, finals

ROOT = Path(__file__).resolve().parents[2] / "data"
OUT = ROOT / "timing"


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


def frame(season: str) -> pd.DataFrame:
    """One row per game: prices at first / skate / pick / pre / close for the three markets + outcomes."""
    px = build(season)
    px = px[px["pin_ml_home"].notna()].copy()
    ok = px["pin_tot_point"].notna() & px["pin_tot_over"].notna()
    px.loc[ok, "lam"] = [_lam(p, o) for p, o in zip(px.loc[ok, "pin_tot_point"], px.loc[ok, "pin_tot_over"])]
    first = px[px["slot"].isin(["open", "morn"])].sort_values("hours_before", ascending=False).drop_duplicates("game_id")
    first = first.assign(slot="first")
    px = pd.concat([px, first])
    cols = {"pin_ml_home": "p", "pin_pl_home": "q", "pin_pl_home_point": "qpt", "lam": "lam",
            "pin_tot_point": "pt", "pin_tot_over": "ov", "kal_home_ask": "kh", "kal_away_ask": "ka"}
    w = None
    for src, dst in cols.items():
        t = px.pivot_table(index="game_id", columns="slot", values=src, aggfunc="first")
        t.columns = [f"{dst}_{c}" for c in t.columns]
        w = t if w is None else w.join(t, how="outer")
    w = w.reset_index()
    w = w.merge(_sched(season), on="game_id")
    w = w.merge(finals(season), on="game_id")  # official finals: shootout winner +1, as books settle
    w["home_win"] = (w["hs"] > w["as_"]).astype(float)
    w["margin"] = w["hs"] - w["as_"]
    w["total"] = w["hs"] + w["as_"]
    return w


def _sched(season: str) -> pd.DataFrame:
    """game_id, date, home, away, home_b2b, away_b2b (team played the calendar day before), from the schedule."""
    from .pull import schedule
    g = pd.DataFrame(schedule(season))[["game_id", "date", "home", "away"]]
    played = set()
    for r in g.itertuples():
        played.add((r.home, r.date))
        played.add((r.away, r.date))
    prev = (pd.to_datetime(g["date"]) - pd.Timedelta(days=1)).dt.strftime("%Y-%m-%d")
    g["home_b2b"] = [int((h, d) in played) for h, d in zip(g["home"], prev)]
    g["away_b2b"] = [int((a, d) in played) for a, d in zip(g["away"], prev)]
    return g


def _late(w: pd.DataFrame) -> str:
    return "close" if "p_close" in w and w["p_close"].notna().mean() > 0.5 else "pick"


def candidates(w: pd.DataFrame) -> list[dict]:
    """Each candidate returns (estimate, se) on the given games. Sign convention noted per row."""
    late = _late(w)
    out = []

    def add(name, market, est_se):
        est, se = est_se[0], est_se[1]
        out.append({"candidate": name, "market": market, "est": est, "se": se, "n": est_se[2] if len(est_se) > 2 else None})

    # ---------- MONEYLINE ----------
    t = w.dropna(subset=["p_first", "p_skate", f"p_{late}"]) if "p_skate" in w else w.iloc[0:0]
    if len(t) > 30 and late == "close":
        e = logit(t["p_skate"]) - logit(t["p_first"])
        l_ = logit(t["p_close"]) - logit(t["p_skate"])
        b, se = ols_cluster(l_, e, t["date"].to_numpy())
        add("S1 momentum: early move (first->11am) predicts later move (11am->close), slope", "ML", (b, se, len(t)))
    t = w.dropna(subset=["p_first", f"p_{late}", "home_win"])
    mv = logit(t[f"p_{late}"]) - logit(t["p_first"])
    b, se = logit_offset_cluster(t["home_win"].to_numpy(float), logit(t[f"p_{late}"]), mv, t["date"].to_numpy())
    add(f"S2 move first->{late} predicts result beyond the {late} price (+ = market under-reacts)", "ML", (b, se, len(t)))
    big = t[np.abs(t[f"p_{late}"] - t["p_first"]) >= 0.03]
    sg = np.sign(big[f"p_{late}"] - big["p_first"])
    res = sg * (big["home_win"] - big[f"p_{late}"]) * 100
    m, s = mean_cluster(res, big["date"])
    add(f"S3 big movers (3+ pts): result minus {late} price in the move's direction, pts (+ = under-react)", "ML", (m, s, len(big)))
    # favourite / dog at the late price
    fav = np.where(t[f"p_{late}"] >= 0.5, 1, -1)
    pf = np.where(fav == 1, t[f"p_{late}"], 1 - t[f"p_{late}"])
    yf = np.where(fav == 1, t["home_win"], 1 - t["home_win"])
    m, s = mean_cluster((yf - pf) * 100, t["date"])
    add(f"S4 favourite wins minus {late} price, pts (favourite-longshot bias)", "ML", (m, s, len(t)))
    strong = pf >= 0.62
    m, s = mean_cluster((yf[strong] - pf[strong]) * 100, t["date"][strong])
    add(f"S4b strong favourite (62%+) wins minus {late} price, pts", "ML", (m, s, int(strong.sum())))
    m, s = mean_cluster((t["home_win"] - t[f"p_{late}"]) * 100, t["date"])
    add(f"S5 home wins minus {late} price, pts", "ML", (m, s, len(t)))

    # ---------- PUCK LINE ----------
    if f"q_{late}" not in w or f"qpt_{late}" not in w:  # 2024-25 pick snapshots were bought without spreads
        w = w.assign(**{f"q_{late}": np.nan, f"qpt_{late}": np.nan})
    t = w.dropna(subset=[f"q_{late}", f"qpt_{late}", "margin"])
    home_fav = t[f"qpt_{late}"] < 0
    cover = np.where(home_fav, t["margin"] >= 2, t["margin"] <= -2).astype(float)
    qq = np.where(home_fav, t[f"q_{late}"], 1 - t[f"q_{late}"])
    m, s = mean_cluster((cover - qq) * 100, t["date"])
    add(f"P1 favourite -1.5 covers minus {late} price, pts", "PL", (m, s, len(t)))
    pfav = np.where(home_fav, t[f"p_{late}"], 1 - t[f"p_{late}"])
    hi = pfav >= 0.62
    m, s = mean_cluster((cover[hi] - qq[hi]) * 100, t["date"][hi])
    add(f"P2 strong favourite (62%+) -1.5 covers minus {late} price, pts", "PL", (m, s, int(hi.sum())))
    t2 = t.dropna(subset=["q_first", "qpt_first"])
    same = np.sign(t2["qpt_first"]) == np.sign(t2[f"qpt_{late}"])
    t2 = t2[same]
    if len(t) < 30:
        t2 = t2.iloc[0:0]
    hf = t2[f"qpt_{late}"] < 0
    q0 = np.where(hf, t2["q_first"], 1 - t2["q_first"])
    q1 = np.where(hf, t2[f"q_{late}"], 1 - t2[f"q_{late}"])
    m, s = mean_cluster((q1 - q0) * 100, t2["date"])
    add(f"P3 favourite -1.5 drift first->{late}, pts", "PL", (m, s, len(t2)))
    cv = np.where(hf, t2["margin"] >= 2, t2["margin"] <= -2).astype(float)
    b, se = logit_offset_cluster(cv, logit(q1), logit(q1) - logit(q0), t2["date"].to_numpy())
    add(f"P4 -1.5 move first->{late} predicts cover beyond the {late} price (+ = under-react)", "PL", (b, se, len(t2)))

    # ---------- TOTALS ----------
    t = w.dropna(subset=["lam_first", f"lam_{late}", f"pt_{late}", f"ov_{late}", "total"])
    t = t[t["total"] != t[f"pt_{late}"]]
    over = (t["total"] > t[f"pt_{late}"]).astype(float)
    m, s = mean_cluster((over - t[f"ov_{late}"]) * 100, t["date"])
    add(f"T-a over hits minus {late} price, pts", "TOT", (m, s, len(t)))
    mvt = t[f"lam_{late}"] - t["lam_first"]
    b, se = logit_offset_cluster(over.to_numpy(), logit(t[f"ov_{late}"]), mvt.to_numpy(), t["date"].to_numpy())
    add(f"T-b total move first->{late} (goals) predicts over beyond the {late} price (+ = under-react)", "TOT", (b, se, len(t)))
    if "lam_skate" in t and late == "close":
        tt = t.dropna(subset=["lam_skate"])
        b, se = ols_cluster((tt["lam_close"] - tt["lam_skate"]).to_numpy(), (tt["lam_skate"] - tt["lam_first"]).to_numpy(),
                            tt["date"].to_numpy())
        add("T-c momentum: early total move predicts later total move, slope", "TOT", (b, se, len(tt)))
    lo = t[f"pt_{late}"] <= 5.5
    m, s = mean_cluster((over[lo] - t.loc[lo, f"ov_{late}"]) * 100, t.loc[lo, "date"])
    add(f"T-d low totals (5.5 or less): over minus {late} price, pts", "TOT", (m, s, int(lo.sum())))
    hi = t[f"pt_{late}"] >= 6.5
    m, s = mean_cluster((over[hi] - t.loc[hi, f"ov_{late}"]) * 100, t.loc[hi, "date"])
    add(f"T-e high totals (6.5 or more): over minus {late} price, pts", "TOT", (m, s, int(hi.sum())))
    b2b = (t["home_b2b"] == 1) | (t["away_b2b"] == 1)
    m, s = mean_cluster((over[b2b] - t.loc[b2b, f"ov_{late}"]) * 100, t.loc[b2b, "date"])
    add(f"T-f a team on a back-to-back: over minus {late} price, pts", "TOT", (m, s, int(b2b.sum())))
    return out


def run() -> str:
    a = frame("20252026")
    a = a[a["date"] >= "2025-10-15"]
    parts = {"disc": a[a["date"] <= "2026-01-31"], "hold": a[a["date"] > "2026-01-31"]}
    try:
        b = frame("20242025")
        parts["2425"] = b[b["date"] >= "2024-10-15"]
    except Exception as e:  # noqa: BLE001
        print("2024-25 not available:", e)
    res = {k: pd.DataFrame(candidates(v)) for k, v in parts.items()}
    base = res["disc"][["candidate", "market"]].copy()
    key = lambda s: s.str.replace(r"(close|pick)", "LATE", regex=True)  # noqa: E731
    base["k"] = key(base["candidate"])
    for k, r in res.items():
        r = r.assign(k=key(r["candidate"]))
        base = base.merge(r[["k", "est", "se", "n"]].rename(columns={"est": f"{k}_est", "se": f"{k}_se", "n": f"{k}_n"}),
                          on="k", how="left")
    for k in res:
        base[f"{k}_z"] = base[f"{k}_est"] / base[f"{k}_se"]
    # consistent = same sign in all available samples, holdout one-sided p < 0.05 in the discovery direction
    sgn = np.sign(base["disc_z"])
    base["hold_p"] = stats.norm.sf(base["hold_z"] * sgn)
    if "2425_z" in base:
        base["2425_p"] = stats.norm.sf(base["2425_z"] * sgn)
    base.to_csv(OUT / "scan.csv", index=False)
    L = ["# New-pattern scan: moneyline, puck line, totals (exploratory)", "",
         "Discovery = 2025-26 Oct 15 - Jan 31; holdout = 2025-26 Feb 1 - Apr 16; fresh = 2024-25 (late anchor = 13:50 ET pick, "
         "because 2024-25 has no closing snapshots). Prices are Pinnacle no-vig. 'pts' = probability points. "
         "z-scores are clustered by date. p = one-sided in the discovery direction.", "",
         "| # | Market | Candidate | Disc est (z, n) | Holdout est (z) | p | 2024-25 est (z) | p | Holds up? |", "|---|---|---|--:|--:|--:|--:|--:|---|"]
    for i, r in base.iterrows():
        f = lambda k: "–" if pd.isna(r.get(f"{k}_est")) else f"{r[f'{k}_est']:+.3f} ({r[f'{k}_z']:+.1f})"  # noqa: E731
        p25 = r.get("2425_p", np.nan)
        holds = (abs(r["disc_z"]) >= 2) and r["hold_p"] < 0.05 and (pd.isna(p25) or p25 < 0.05)
        n = "" if pd.isna(r["disc_n"]) else f", {int(r['disc_n'])}"
        L.append(f"| {i+1} | {r['market']} | {r['candidate']} | {r['disc_est']:+.3f} ({r['disc_z']:+.1f}{n}) | {f('hold')} | "
                 f"{r['hold_p']:.3f} | {f('2425')} | {'–' if pd.isna(p25) else f'{p25:.3f}'} | {'**yes**' if holds else 'no'} |")
    txt = "\n".join(L) + "\n"
    (OUT / "scan.md").write_text(txt)
    return txt


if __name__ == "__main__":
    print(run())
