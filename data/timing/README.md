# Market timing study (2026-12-02)

Question: Pinnacle is already efficient by the 13:50 ET pick lock and barely moves after it. Is the market beatable
**earlier** (the night before, 8 AM, 11 AM), or at any time of day on the venues Evan can use (Kalshi, Underdog)?
And do moneyline, puck line or totals show any outcome-vs-price pattern that holds across seasons?

Answer: **no bettable edge anywhere we looked.** Two real patterns in how Pinnacle moves, both far too small to bet.

## What was bought (Odds API, 47,470 credits; 52,142 left on 2026-12-02)
| Data | Credits |
|---|--:|
| 2025-26: OPEN (D-1 18:00 ET), MORN (08:00), SKATE (11:00), PRE (17:00) featured snapshots, every game date | 20,460 (incl. a lost 840-credit pilot) |
| 2024-25: OPEN + MORN | 10,680 |
| 2022-23, 2023-24, 2024-25: 13:50 ET snapshot with h2h + spreads + totals | 16,170 |
| niche-prop coverage probe (saves, blocks, assists, PP points) | 160 |
| NHL official finals 2022-25 and 2024-25 starters (NHL API) | free |

The first pilot run's files were lost because the new workflow's `git add` failed on a missing folder (fixed).

## Pre-registered results
Specs: `docs/hypotheses_2026-12-02_timing.md`, `..._timing_confirm.md`, `..._seasons.md`.

| Test | Result | Detail |
|---|---|---|
| T1 early lines less accurate | **no** | log loss at the first price = log loss at the close (0.6820 vs 0.6822). Lines move ~1.65 pts on average but the moves don't make them more accurate |
| T2 Bullseye (no goalie) predicts the move | no | discovery z +3.3, holdout +0.8 |
| T3 Bullseye beats the open price | no | z +0.3 / -0.05 |
| T4 away back-to-back priced late | no | wrong sign |
| T5 backup-goalie team drifts down | **passes, confirmed on 2024-25** | -0.36 pts (2025-26), -0.30 (2024-25, z -4.9). The close is fully adjusted (result vs close z ~ -0.4) |
| T6b home team drifts down | **passes, confirmed on 2024-25** | -0.53 pts (2025-26, z -8.2), -0.22 to pick (2024-25, z -3.1) |
| T6a/c/d favourite, popular teams, totals drift | no | favourite drift flips sign between seasons |
| T7 (secondary) market total moves toward M3 totals | yes (move), no (money) | slope z +9.4 / +5.2, but the CLV is +0.4 to +1.1 pts and the result vs the first line shows nothing |
| U1 Underdog picks priced below Pinnacle | **no (fresh season)** | 2024-25: 214 picks hit 50.5% vs 53.5% breakeven |
| G1 favourites win less than priced | no | 2025-26 -3.7 pts, but 2022-25 pooled +0.5 |
| G2 favourite -1.5 covers less than priced | no | 2025-26 -3.0, 2022-25 pooled +1.2 |
| G3 overs on 6.5+ totals | no | pooled -2.2 (p 0.07), 2025-26 opposite sign |
| G4 overs with a team on a back-to-back | no | pooled -2.4 (p 0.08) |

## Exploratory (not pre-registered, `explore_20252026.md`, `scan.md`)
- **Kalshi** (archive has it from March 2026): at OPEN/MORN/SKATE/PICK/PRE, only 3 of ~2,500 Kalshi moneyline sides were
  below Pinnacle's fair after the fee (best +1 pt). Every Kalshi side averages -2.5 to -2.8 pts vs Pinnacle's close.
  Kalshi tracks Pinnacle at every time of day.
- **Underdog** lists the same line as Pinnacle every time; ~2% of picks are slightly +EV vs Pinnacle (U1 above: no).
- **Niche props** (goalie saves, blocks, assists, PP points): the archive has them for US books and Pinnacle, but not
  Underdog (assists only, rarely), so Evan's venue can't be back-tested there.
- New-pattern scan (16 candidates x 3 samples): only P3 (favourite -1.5 price drifts up first -> close) holds up; it is a
  price drift of 0.2-0.6 pts, not a result edge.

## Re-analysis (`robust.md`)
Rebuilt from the raw snapshots with multiplicative de-vig, first price = 8 AM only, first price = night before only, and
skipping the first three weeks: the two drifts (home, backup goalie) hold in every variant and both seasons; nothing else
changes conclusion.

**Mistake found and fixed during the re-analysis:** my first scan read `hg`/`ag` from `data/bullseye/games_*.csv`, which
come from MoneyPuck and leave out the shootout goal by design (Bullseye marks shootouts `home_win` = NaN; `lead_fav.py`
already adds the goal back). So shootout games had no moneyline result and totals were one goal short. That produced an
"unders beat the price" pattern that vanished once official finals (shootout goal counted, as books settle) were used.
All results in this folder use the official finals.

## Code
`nhlpipe/timing/`: `pull.py` (snapshots, finals, starters), `table.py` (game x snapshot prices), `analyze.py` (T1-T7,
2024-25 confirmation), `explore.py`, `u1.py`, `scan.py`, `robust.py`, `gtests.py`. Workflow: `.github/workflows/research.yml`
runs the task in `jobs/research.json` on a push to a `research/**` branch.
