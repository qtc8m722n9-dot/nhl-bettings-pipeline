"""Game x snapshot price table from cached archive snapshots (no credits).

One row per game and snapshot: Pinnacle no-vig home ML fair, main total line,
over fair, implied mean total (Poisson), -1.5 favourite fair, plus the
consensus of US books where Pinnacle is missing.
"""
import gzip
import json
import os
import math
from datetime import datetime, timedelta, timezone
from pathlib import Path

import numpy as np
import pandas as pd

from ..fair import power_fair
from .pull import SLOTS, dates, schedule, snap_iso

ROOT = Path(__file__).resolve().parents[2] / "data"
FEAT = ROOT / "backtest" / "odds" / "featured"
OUT = ROOT / "timing"
NICK = {
    "ducks": "ANA", "coyotes": "ARI", "bruins": "BOS", "sabres": "BUF", "hurricanes": "CAR", "blue jackets": "CBJ",
    "flames": "CGY", "blackhawks": "CHI", "avalanche": "COL", "stars": "DAL", "red wings": "DET", "oilers": "EDM",
    "panthers": "FLA", "kings": "LAK", "wild": "MIN", "canadiens": "MTL", "devils": "NJD", "predators": "NSH",
    "islanders": "NYI", "rangers": "NYR", "senators": "OTT", "flyers": "PHI", "penguins": "PIT", "kraken": "SEA",
    "sharks": "SJS", "blues": "STL", "lightning": "TBL", "maple leafs": "TOR", "utah": "UTA", "mammoth": "UTA",
    "canucks": "VAN", "golden knights": "VGK", "jets": "WPG", "capitals": "WSH",
}
BOOKS_US = ("draftkings", "fanduel", "betmgm", "williamhill_us", "betrivers", "espnbet")


def abbr(name: str) -> str | None:
    n = name.lower()
    for k in sorted(NICK, key=len, reverse=True):
        if k in n:
            return NICK[k]
    return None


def prob(a) -> float:
    a = float(a)
    return 100 / (a + 100) if a > 0 else -a / (-a + 100)


def _file(iso: str) -> Path | None:
    safe = iso.replace(":", "").replace("-", "")
    d = FEAT / iso[:10]
    if not d.exists():
        return None
    hits = sorted(d.glob(f"{safe}_*.json.gz"))
    # several cached variants (different market lists) can exist: prefer the one with spreads
    for h in hits:
        return h
    return None


def _load(iso: str) -> list[dict] | None:
    out = []
    safe = iso.replace(":", "").replace("-", "")
    d = FEAT / iso[:10]
    if not d.exists():
        return None
    files = sorted(d.glob(f"{safe}_*.json.gz"))
    if not files:
        return None
    best: dict[str, dict] = {}
    for f in files:
        r = json.loads(gzip.decompress(f.read_bytes()))
        data = r.get("data") or []
        if isinstance(data, list):
            for ev in data:
                nm = sum(len(b.get("markets", [])) for b in ev.get("bookmakers", []))
                if ev["id"] not in best or nm > best[ev["id"]][0]:
                    best[ev["id"]] = (nm, dict(ev, _ts=r.get("timestamp")))
    # several cached variants of one snapshot (different market lists): keep the richest copy of each event
    out.extend(v[1] for v in best.values())
    return out


def poisson_mean(point: float, over: float) -> float:
    """Mean total goals lam with P(T > point) = over (T ~ Poisson; half-point lines)."""
    k = math.floor(point)
    lo, hi = 0.5, 15.0
    for _ in range(60):
        lam = (lo + hi) / 2
        cdf = sum(math.exp(-lam) * lam ** i / math.factorial(i) for i in range(k + 1))
        if 1 - cdf < over:
            lo = lam
        else:
            hi = lam
    return (lo + hi) / 2


def _fair(p: pd.Series) -> pd.Series:
    """Power de-vig by default; DEVIG=mult switches to multiplicative (robustness check)."""
    if os.environ.get("DEVIG") == "mult":
        return p / p.sum()
    return power_fair(p)


def _book_prices(ev: dict, home: str, away: str) -> dict:
    """book -> {ml_home, tot_point, tot_over, pl_fav...} de-vigged."""
    out = {}
    hn, an = ev["home_team"], ev["away_team"]
    for b in ev.get("bookmakers", []):
        rec = {}
        for m in b.get("markets", []):
            oc = m.get("outcomes", [])
            if m["key"] == "h2h" and len(oc) == 2:
                ph = [prob(o["price"]) for o in oc if o["name"] == hn]
                pa = [prob(o["price"]) for o in oc if o["name"] == an]
                if ph and pa:
                    f = _fair(pd.Series([ph[0], pa[0]]))
                    rec["ml_home"] = float(f.iloc[0])
                    rec["ml_vig"] = ph[0] + pa[0] - 1
                    rec["ml_home_raw"], rec["ml_away_raw"] = ph[0], pa[0]
            elif m["key"] == "totals" and len(oc) == 2:
                ov = [o for o in oc if o["name"] == "Over"]
                un = [o for o in oc if o["name"] == "Under"]
                if ov and un and ov[0].get("point") == un[0].get("point"):
                    f = _fair(pd.Series([prob(ov[0]["price"]), prob(un[0]["price"])]))
                    rec["tot_point"] = float(ov[0]["point"])
                    rec["tot_over"] = float(f.iloc[0])
            elif m["key"] == "spreads" and len(oc) == 2:
                h = [o for o in oc if o["name"] == hn]
                a = [o for o in oc if o["name"] == an]
                if h and a and abs(abs(h[0].get("point", 0)) - 1.5) < 1e-9:
                    f = _fair(pd.Series([prob(h[0]["price"]), prob(a[0]["price"])]))
                    rec["pl_home_point"] = float(h[0]["point"])
                    rec["pl_home"] = float(f.iloc[0])
        if rec:
            out[b["key"]] = rec
    return out


def build(season: str) -> pd.DataFrame:
    games = schedule(season)
    rows = []
    cache: dict[str, list | None] = {}

    def snap(iso):
        if iso not in cache:
            cache[iso] = _load(iso)
        return cache[iso]

    for g in games:
        if g.get("state") not in ("OFF", "FINAL"):
            continue
        st = datetime.fromisoformat(g["start_utc"].replace("Z", "+00:00"))
        d = datetime.fromisoformat(g["date"]).date()
        isos = {s: snap_iso(d, s) for s in SLOTS}
        isos["close"] = (st - timedelta(minutes=2)).strftime("%Y-%m-%dT%H:%M:%SZ")
        for s, iso in isos.items():
            t = datetime.fromisoformat(iso.replace("Z", "+00:00"))
            if t >= st:
                continue
            evs = snap(iso)
            if not evs:
                continue
            m = [e for e in evs if abbr(e["home_team"]) == g["home"] and abbr(e["away_team"]) == g["away"]
                 and abs((datetime.fromisoformat(e["commence_time"].replace("Z", "+00:00")) - st).total_seconds()) < 36 * 3600]
            if not m:
                continue
            bp = _book_prices(m[0], g["home"], g["away"])
            pin = bp.get("pinnacle", {})
            us = [v for k, v in bp.items() if k in BOOKS_US]
            row = {"game_id": g["game_id"], "date": g["date"], "start_utc": g["start_utc"], "home": g["home"],
                   "away": g["away"], "slot": s, "snap": iso, "snap_ts": m[0].get("_ts"),
                   "hours_before": (st - t).total_seconds() / 3600, "n_books": len(bp)}
            for k in ("ml_home", "ml_vig", "tot_point", "tot_over", "pl_home_point", "pl_home"):
                row[f"pin_{k}"] = pin.get(k)
                vals = [u[k] for u in us if u.get(k) is not None]
                row[f"us_{k}"] = float(np.mean(vals)) if vals and k not in ("tot_point", "pl_home_point") else (
                    float(pd.Series(vals).mode().iloc[0]) if vals else None)
            kal = bp.get("kalshi", {})
            row["kal_home_ask"], row["kal_away_ask"] = kal.get("ml_home_raw"), kal.get("ml_away_raw")
            if row["pin_tot_point"] is not None and row["pin_tot_over"] is not None:
                row["pin_lam"] = poisson_mean(row["pin_tot_point"], row["pin_tot_over"])
            rows.append(row)
    df = pd.DataFrame(rows)
    OUT.mkdir(parents=True, exist_ok=True)
    tag = "_mult" if os.environ.get("DEVIG") == "mult" else ""
    df.to_csv(OUT / f"prices_{season}{tag}.csv.gz", index=False)
    return df


def finals(season: str) -> pd.DataFrame:
    """Official finals as books settle them (shootout winner +1): game_id, hs, as_, so (shootout), ot."""
    import glob
    if season == "20252026":
        recs = []
        for f in glob.glob(str(ROOT / "backtest" / "nhl" / "days" / "*.json.gz")):
            d = json.loads(gzip.decompress(Path(f).read_bytes()))
            recs += [{"game_id": g["game_id"], "home_score": g.get("home_score"), "away_score": g.get("away_score"),
                      "last_period": g.get("last_period")} for g in d["games"]]
    else:
        recs = json.loads(gzip.decompress((ROOT / "timing" / "nhl" / season / "scores.json.gz").read_bytes()))
    f = pd.DataFrame(recs).dropna(subset=["home_score", "away_score"]).drop_duplicates("game_id")
    f = f[f["last_period"].isin(["REG", "OT", "SO"])]
    return pd.DataFrame({"game_id": f["game_id"], "hs": f["home_score"].astype(float), "as_": f["away_score"].astype(float),
                         "so": (f["last_period"] == "SO").astype(int), "ot": (f["last_period"] != "REG").astype(int)})
