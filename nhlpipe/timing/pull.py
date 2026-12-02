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
