# Market timing hypotheses T1-T7 (registered 2026-12-02, Evan asked for this direction)

Written and committed BEFORE any of the new snapshots below were pulled. Do not edit a registered spec;
add a new dated version instead. Research only: nothing here is a betting method until it passes and
Evan approves a paper method.

## Why this direction
Every model so far (M3, Bullseye, M6) fails to beat Pinnacle at the 13:50 ET pick time, and Pinnacle
barely moves from 13:50 to the close (closing drift ~0, see STATUS 2026-11-16). So by 13:50 the market
has already absorbed the information. The untested question is what happens BEFORE that: how much the
line moves from the night before to the close, and whether the move can be predicted from information
available early. Professional bettors mostly win by beating early lines, not closing ones.

## Data (new purchase, Odds API historical featured odds, 30 credits per snapshot)
Pinnacle + 9 US books / exchanges, markets h2h, spreads, totals, at fixed ET times for every game date:
- OPEN  = D-1 18:00 ET (first price, if posted; otherwise MORN is the first price)
- MORN  = D 08:00 ET
- SKATE = D 11:00 ET (before most morning-skate goalie news)
- PICK  = D 13:50 ET (already cached)
- PRE   = D 17:00 ET (games not started yet)
- CLOSE = ~2 min before each game's start (already cached for 2025-26)

Price = Pinnacle no-vig fair (power method, `fair.power_fair`). Home moneyline fair is the main series.
Totals: implied mean total goals from the main line and its over fair (Poisson), so line changes
(6.5 -> 6) are comparable.

Splits (same as before): 2025-26 DISCOVERY 2025-10-15..2026-01-31, HOLDOUT 2026-02-01..2026-04-16.
A hypothesis passes if discovery has the predicted sign AND holdout one-sided p < 0.05, AND it survives
Benjamini-Hochberg at q = 0.10 across the primary tests T2-T6. Anything that passes is re-tested on
2024-25 (a fresh season, bought only if needed) before Evan is asked about a paper method.

Model inputs use only data from before the game date. Bullseye without the goalie term (`bull_ng` in
`data/bullseye/test_2025.csv`) is the model, because projected starters are not known at OPEN.

## T1 (descriptive) Early lines are less accurate
Log loss of home-win outcome under OPEN, MORN, SKATE, PICK, CLOSE fair. Prediction: decreasing.
Also reported: mean |move| in probability points between consecutive snapshots, and the share of the
total OPEN->CLOSE move that has happened by each snapshot.

## T2 The model predicts where the line goes
move = logit(CLOSE) - logit(OPEN) (home ML). gap = logit(bull_ng) - logit(OPEN).
Primary: OLS slope of move on gap (clustered by date). Prediction: > 0.

## T3 The model beats the open price
Logistic y(home win) ~ offset(logit OPEN) + b * gap. Prediction: b > 0. (This is what betting at the
open needs; T2 is the low-noise version.)

## T4 Away back-to-back is priced late
Games where the away team played the day before. Primary: mean (CLOSE - OPEN) home fair, in points.
Prediction: > 0 (the market adds the fatigue adjustment late). Secondary: home outcome vs OPEN.

## T5 Backup goalie starts move the line, and the move is complete by the close
Backup start = the starting goalie is not the team's season-to-date leader in starts (before D).
Primary: mean (CLOSE - OPEN) fair of the team starting the backup. Prediction: < 0.
Secondary (descriptive): share of that move made by MORN / SKATE / PICK / PRE; outcome residual vs
CLOSE and vs PICK for those teams (is the close fully adjusted?).

## T6 Public-side drift (two-sided, each its own test)
Mean (CLOSE - OPEN) fair for (a) the favourite at OPEN, (b) the home team, (c) popular teams
TOR, MTL, EDM, NYR, BOS, (d) the over (implied total change, goals). No predicted sign: a two-sided
p-value enters BH.

## T7 (secondary) Totals model and the move
gap = M3 totals mean (data before D) - OPEN implied total; slope of implied-total move on gap.

## Not tested here
Player props (Pinnacle posts most of them late morning; one more snapshot of SOG props for 2025-26 would
cost ~13k credits): considered only if T2-T5 show the early market is beatable.
