"""T1-T7 market-timing tests (docs/hypotheses_2026-12-02_timing.md). No credits.

python -m nhlpipe.timing.analyze [season]   -> data/timing/report_<season>.md + games_<season>.csv
"""
import glob
import gzip
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

from .table import build, finals

ROOT = Path(__file__).resolve().parents[2] / "data"
OUT = ROOT / "timing"
ORDER = ["open", "morn", "skate", "pick", "pre", "close"]
POPULAR = {"TOR", "MTL", "EDM", "NYR", "BOS"}
SPLITS = {"20252026": ("2025-10-15", "2026-01-31", "2026-04-16"),
          "20242025": ("2024-10-15", "2025-01-31", "2025-04-17")}


def logit(p):
    p = np.clip(np.asarray(p, float), 1e-6, 1 - 1e-6)
    return np.log(p / (1 - p))


def ols_cluster(y, x, g):
    """y = a + b x; returns b, cluster-robust se (by g)."""
    y, x, g = np.asarray(y, float), np.asarray(x, float), np.asarray(g)
    if len(y) < 10:
        return np.nan, np.nan
    X = np.column_stack([np.ones(len(x)), x])
    XtX = np.linalg.inv(X.T @ X)
    beta = XtX @ X.T @ y
    e = y - X @ beta
    meat = np.zeros((2, 2))
    for k in np.unique(g):
        m = g == k
        s = X[m].T @ e[m]
        meat += np.outer(s, s)
    G = len(np.unique(g))
    V = XtX @ meat @ XtX * G / max(G - 1, 1)
    return beta[1], float(np.sqrt(V[1, 1]))


def logit_offset_cluster(y, off, x, g):
    """y ~ Bernoulli(sigmoid(off + a + b x)); Newton; cluster-robust se for b."""
    y, off, x, g = np.asarray(y, float), np.asarray(off, float), np.asarray(x, float), np.asarray(g)
    if len(y) < 10:
        return np.nan, np.nan
    X = np.column_stack([np.ones(len(x)), x])
    beta = np.zeros(2)
    for _ in range(50):
        p = 1 / (1 + np.exp(-(off + X @ beta)))
        W = p * (1 - p)
        H = X.T @ (X * W[:, None])
        step = np.linalg.solve(H, X.T @ (y - p))
        beta += step
        if np.abs(step).max() < 1e-10:
            break
    p = 1 / (1 + np.exp(-(off + X @ beta)))
    Hinv = np.linalg.inv(X.T @ (X * (p * (1 - p))[:, None]))
    e = y - p
    meat = np.zeros((2, 2))
    for k in np.unique(g):
        m = g == k
        s = X[m].T @ e[m]
        meat += np.outer(s, s)
    G = len(np.unique(g))
    V = Hinv @ meat @ Hinv * G / max(G - 1, 1)
    return beta[1], float(np.sqrt(V[1, 1]))


def mean_cluster(v, g):
    """Mean of v and its cluster-robust se."""
    v = np.asarray(v, float)
    if len(v) < 5:
        return np.nan, np.nan
    m = v.mean()
    sums = pd.Series(v - m).groupby(np.asarray(g)).sum().to_numpy()
    G = len(sums)
    se = np.sqrt((sums ** 2).sum() * G / max(G - 1, 1)) / len(v)
    return float(m), float(se)


def ll(y, p):
    p = np.clip(p, 1e-6, 1 - 1e-6)
    return -(y * np.log(p) + (1 - y) * np.log(1 - p))


def _backups(season: str) -> pd.DataFrame:
    """Per game: home/away starter is a backup (not the team's season-to-date starts leader)."""
    days = sorted(glob.glob(str(ROOT / "backtest" / "nhl" / "days" / "*.json.gz"))) if season == "20252026" else \
        sorted(glob.glob(str(ROOT / "timing" / "nhl" / season / "????-??-??.json.gz")))
    starts: dict[str, dict[str, int]] = {}
    rows = []
    for f in days:
        d = json.loads(gzip.decompress(Path(f).read_bytes()))
        today = []
        for g in d.get("games", []):
            if not str(g["game_id"]).startswith(season[:4] + "02"):
                continue
            rec = {"game_id": g["game_id"]}
            for side in ("home", "away"):
                team = g[side]
                st = [x for x in g.get("goalies", []) if x["team"] == team and x.get("starter")]
                hist = starts.get(team, {})
                n = sum(hist.values())
                if not st or n < 5:
                    rec[f"{side}_backup"] = np.nan
                else:
                    top = max(hist.values())
                    leaders = {k for k, v in hist.items() if v == top}
                    rec[f"{side}_backup"] = float(st[0]["pid"] not in leaders)
                if st:
                    today.append((team, st[0]["pid"]))
            rows.append(rec)
        for team, pid in today:  # update after the whole day
            starts.setdefault(team, {}).setdefault(pid, 0)
            starts[team][pid] += 1
    return pd.DataFrame(rows)


def games(season: str) -> pd.DataFrame:
    px = build(season)
    wide = px.pivot_table(index="game_id", columns="slot", values="pin_ml_home")
    lam = px.pivot_table(index="game_id", columns="slot", values="pin_lam")
    hrs = px.pivot_table(index="game_id", columns="slot", values="hours_before")
    g = pd.DataFrame(index=wide.index)
    for s in ORDER:
        g[f"p_{s}"] = wide.get(s)
        g[f"lam_{s}"] = lam.get(s)
        g[f"h_{s}"] = hrs.get(s)
    g["open_is_morn"] = g["p_open"].isna() & g["p_morn"].notna()
    g["p_first"] = g["p_open"].fillna(g["p_morn"])
    g["lam_first"] = g["lam_open"].fillna(g["lam_morn"])
    g = g.reset_index()
    gm = pd.read_csv(ROOT / "bullseye" / f"games_{season}.csv")
    g = g.merge(gm[["game_id", "date", "home", "away", "home_b2b", "away_b2b"]], on="game_id", how="left")
    fn = finals(season)  # official finals incl. the shootout goal (bullseye's hg/ag leave it out)
    g = g.merge(fn, on="game_id", how="left")
    g["home_win"] = np.where(g["hs"].notna(), (g["hs"] > g["as_"]).astype(float), np.nan)
    g["hg"], g["ag"] = g["hs"], g["as_"]
    tf = ROOT / "bullseye" / ("test_2025.csv" if season == "20252026" else f"test_{season}.csv")
    if tf.exists():
        t = pd.read_csv(tf)
        g = g.merge(t[["game_id", "bull_ng", "bull"]], on="game_id", how="left")
    tg = ROOT / "backtest" / "m3eng" / "totals_games.csv"
    if tg.exists() and season == "20252026":
        t = pd.read_csv(tg)
        t["m3_tot0"] = t["lh0"] + t["la0"]
        g = g.merge(t[["game_id", "m3_tot0"]], on="game_id", how="left")
    g = g.merge(_backups(season), on="game_id", how="left")
    g["total_goals"] = g["hg"] + g["ag"]
    OUT.mkdir(parents=True, exist_ok=True)
    g.to_csv(OUT / f"games_{season}.csv", index=False)
    return g


def _fmt_p(p):
    return "<0.001" if p < 0.001 else f"{p:.3f}"


def run(season: str = "20252026") -> str:
    g = games(season)
    d0, d1, d2 = SPLITS[season]
    g = g[(g["date"] >= d0) & (g["date"] <= d2) & g["home_win"].notna()].copy()
    g["part"] = np.where(g["date"] <= d1, "discovery", "holdout")
    L = [f"# Market timing T1-T7, {season}", "",
         "Pre-registration: `docs/hypotheses_2026-12-02_timing.md`. Prices = Pinnacle no-vig (power). "
         "OPEN = D-1 18:00 ET if Pinnacle had posted, else D 08:00 ET. Moves in probability points (pts).", ""]

    # coverage
    L += ["## Coverage", "", "| Snapshot | Games with Pinnacle | Median hours before start |", "|---|--:|--:|"]
    for s in ORDER:
        L.append(f"| {s} | {g[f'p_{s}'].notna().sum()} | {g[f'h_{s}'].median():.1f} |")
    L.append(f"| first price (open, else morn) | {g['p_first'].notna().sum()} | |")
    L.append("")

    # T1
    L += ["## T1 Accuracy and movement by time of day", "",
          "Common sample: games with a Pinnacle price at morn, skate, pick, pre and close.", "",
          "| Snapshot | Log loss (home win) | Mean abs move to close, pts | Share of first->close move done |", "|---|--:|--:|--:|"]
    cs = g.dropna(subset=["p_morn", "p_skate", "p_pick", "p_pre", "p_close"]).copy()
    y = cs["home_win"].to_numpy(float)
    tot = (cs["p_close"] - cs["p_first"]).to_numpy()
    for s in ["first"] + ORDER:
        if cs[f"p_{s}"].notna().sum() < len(cs) * 0.5:
            continue
        sub = cs[cs[f"p_{s}"].notna()]
        lls = ll(sub["home_win"].to_numpy(float), sub[f"p_{s}"].to_numpy())
        mv = (sub["p_close"] - sub[f"p_{s}"]).abs().mean() * 100
        done = np.nan
        if s != "first":
            a = (sub[f"p_{s}"] - sub["p_first"]).to_numpy()
            b = (sub["p_close"] - sub["p_first"]).to_numpy()
            done = (a * b).sum() / (b * b).sum() if (b * b).sum() > 0 else np.nan
        L.append(f"| {s} (n={len(sub)}) | {lls.mean():.4f} | {mv:.2f} | {'' if np.isnan(done) else f'{100*done:.0f}%'} |")
    b = ll(y, cs["p_first"].to_numpy()) - ll(y, cs["p_close"].to_numpy())
    m, se = mean_cluster(b, cs["date"])
    L += ["", f"First-price log loss minus close log loss: {m:+.4f} (se {se:.4f}, z {m/se:+.2f}).", ""]

    res = []  # (id, part, estimate, se, one-sided p in predicted dir or two-sided)

    def add(tid, part, est, se, sign):
        z = est / se if se > 0 else np.nan
        p = stats.norm.sf(z * sign) if sign else 2 * stats.norm.sf(abs(z))
        res.append({"test": tid, "part": part, "est": est, "se": se, "z": z, "p": p})

    for part in ("discovery", "holdout"):
        s = g[g["part"] == part]
        # T2 / T3
        if "bull_ng" in s:
            t = s.dropna(subset=["p_first", "p_close", "bull_ng"])
            mv = logit(t["p_close"]) - logit(t["p_first"])
            gap = logit(t["bull_ng"]) - logit(t["p_first"])
            b2, se2 = ols_cluster(mv, gap, t["date"].to_numpy())
            add("T2 model gap -> move (slope)", part, b2, se2, +1)
            b3, se3 = logit_offset_cluster(t["home_win"].to_numpy(float), logit(t["p_first"]), gap, t["date"].to_numpy())
            add("T3 model gap -> result vs open (coef)", part, b3, se3, +1)
        # T4
        t = s.dropna(subset=["p_first", "p_close"])
        a = t[t["away_b2b"] == 1]
        m4, se4 = mean_cluster((a["p_close"] - a["p_first"]) * 100, a["date"])
        add(f"T4 away b2b: home move first->close, pts (n={len(a)})", part, m4, se4, +1)
        # T5: team starting a backup, its own fair move
        rows = []
        for side, sg in (("home", 1), ("away", -1)):
            bb = t[t[f"{side}_backup"] == 1]
            rows.append(pd.DataFrame({"mv": sg * (bb["p_close"] - bb["p_first"]) * 100, "date": bb["date"]}))
        bb = pd.concat(rows)
        m5, se5 = mean_cluster(bb["mv"], bb["date"])
        add(f"T5 backup starter: own move first->close, pts (n={len(bb)})", part, m5, se5, -1)
        # T6
        fav = np.where(t["p_first"] >= 0.5, 1, -1)
        m6, se6 = mean_cluster(fav * (t["p_close"] - t["p_first"]) * 100, t["date"])
        add("T6a favourite at open: move, pts", part, m6, se6, 0)
        m6, se6 = mean_cluster((t["p_close"] - t["p_first"]) * 100, t["date"])
        add("T6b home team: move, pts", part, m6, se6, 0)
        hp, ap = t["home"].isin(POPULAR), t["away"].isin(POPULAR)
        one = hp ^ ap
        pp = t[one]
        sg = np.where(pp["home"].isin(POPULAR), 1, -1)
        m6, se6 = mean_cluster(sg * (pp["p_close"] - pp["p_first"]) * 100, pp["date"])
        add(f"T6c popular team: move, pts (n={len(pp)})", part, m6, se6, 0)
        tt = s.dropna(subset=["lam_first", "lam_close"])
        m6, se6 = mean_cluster(tt["lam_close"] - tt["lam_first"], tt["date"])
        add("T6d implied total: move, goals", part, m6, se6, 0)
        # T7 (secondary)
        if "m3_tot0" in s:
            t7 = s.dropna(subset=["lam_first", "lam_close", "m3_tot0"])
            b7, se7 = ols_cluster((t7["lam_close"] - t7["lam_first"]).to_numpy(), (t7["m3_tot0"] - t7["lam_first"]).to_numpy(),
                                  t7["date"].to_numpy())
            add("T7 (secondary) M3 totals gap -> total move", part, b7, se7, +1)
    r = pd.DataFrame(res)
    # BH on holdout p-values of the primaries
    prim = r[(r["part"] == "holdout") & ~r["test"].str.startswith("T7")].copy()
    prim = prim.sort_values("p")
    m_ = len(prim)
    prim["bh_crit"] = [0.10 * (i + 1) / m_ for i in range(m_)]
    ok = prim["p"] <= prim["bh_crit"]
    kmax = np.where(ok.to_numpy())[0].max() + 1 if ok.any() else 0
    survive = set(prim["test"].iloc[:kmax])
    L += ["## T2-T7 tests", "",
          "One-sided p in the predicted direction (T6: two-sided). Passes = discovery sign right AND holdout p < 0.05 AND survives BH (q 0.10) "
          "over the holdout p-values of T2-T6.", "",
          "| Test | Discovery est (se) | z | Holdout est (se) | z | p | Passes |", "|---|--:|--:|--:|--:|--:|---|"]
    for tid in r["test"].str.replace(r" \(n=\d+\)", "", regex=True).unique():
        rr = r[r["test"].str.replace(r" \(n=\d+\)", "", regex=True) == tid]
        dsc = rr[rr["part"] == "discovery"].iloc[0]
        hol = rr[rr["part"] == "holdout"].iloc[0]
        pred = {"T2": 1, "T3": 1, "T4": 1, "T5": -1, "T7": 1}.get(tid[:2], 0)
        sign_ok = True if pred == 0 else np.sign(dsc["est"]) == pred
        if pred == 0:
            sign_ok = np.sign(dsc["est"]) == np.sign(hol["est"])
        passes = (not tid.startswith("T7")) and sign_ok and hol["p"] < 0.05 and hol["test"] in survive
        L.append(f"| {dsc['test']} / {hol['test'].split('(')[-1].rstrip(')') if '(n=' in hol['test'] else ''} | {dsc['est']:+.3f} ({dsc['se']:.3f}) | {dsc['z']:+.2f} | "
                 f"{hol['est']:+.3f} ({hol['se']:.3f}) | {hol['z']:+.2f} | {_fmt_p(hol['p'])} | {'YES' if passes else 'no'} |")
    r.to_csv(OUT / f"tests_{season}.csv", index=False)
    txt = "\n".join(L) + "\n"
    (OUT / f"report_{season}.md").write_text(txt)
    return txt


if __name__ == "__main__":
    print(run(*(sys.argv[1:] or ["20252026"])))


def confirm_2425() -> str:
    """T5c / T6b-c on 2024-25 (docs/hypotheses_2026-12-02_timing_confirm.md): first -> PICK moves."""
    season = "20242025"
    g = games(season)
    g = g[(g["date"] >= "2024-10-15") & (g["date"] <= "2025-04-17")]
    t = g.dropna(subset=["p_first", "p_pick"])
    m6, se6 = mean_cluster((t["p_pick"] - t["p_first"]) * 100, t["date"])
    rows = []
    for side, sg in (("home", 1), ("away", -1)):
        bb = t[t[f"{side}_backup"] == 1]
        rows.append(pd.DataFrame({"mv": sg * (bb["p_pick"] - bb["p_first"]) * 100, "date": bb["date"]}))
    bb = pd.concat(rows)
    m5, se5 = mean_cluster(bb["mv"], bb["date"])
    L = ["# Timing confirmation, 2024-25 (first price -> 13:50 ET pick)", "",
         "Registered in `docs/hypotheses_2026-12-02_timing_confirm.md`. One-sided tests in the 2025-26 direction.", "",
         f"Games with a first price and a pick price: {len(t)} (first = D-1 18:00 ET if posted, else D 08:00 ET).", "",
         "| Test | n | Mean move, pts (se) | z | one-sided p | Confirms |", "|---|--:|--:|--:|--:|---|"]
    for name, n, m, se in (("T6b-c home team drifts down", len(t), m6, se6),
                           ("T5c backup starter's team drifts down", len(bb), m5, se5)):
        z = m / se
        p = stats.norm.cdf(z)
        L.append(f"| {name} | {n} | {m:+.2f} ({se:.2f}) | {z:+.2f} | {_fmt_p(p)} | {'yes' if p < 0.05 else 'no'} |")
    txt = "\n".join(L) + "\n"
    (OUT / "confirm_20242025.md").write_text(txt)
    return txt
