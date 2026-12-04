# Diagnostics: where the methods miss

Trial period 2026-10-31 – 2026-12-03. Singles only. CLV = closing fair (or Kalshi mid) minus price paid, in percentage points; it measures the price, independent of luck. Rule of thumb: bad results with good CLV = variance; bad results with bad CLV = a real flaw. Kalshi CLV is against the mid, so buying at the ask starts about half a spread behind.

## Flags to investigate

- B0_random: market = player_points: 99 bets, CLV -3.9 pp, units +8.39
- B0_random: market = player_sog: 46 bets, CLV -5.7 pp, units -8.28
- B0_random: venue = underdog: 69 bets, CLV -5.1 pp, units -8.33
- B0_random: side_label = over: 103 bets, CLV -3.4 pp, units -6.01
- B0_random: side_label = under: 105 bets, CLV -3.2 pp, units +0.72
- B0_random: price_band = 35-45%: 22 bets, CLV -3.1 pp, units -2.60
- B0_random: price_band = 45-55%: 57 bets, CLV -3.7 pp, units -7.70
- B0_random: price_band = 55-65%: 48 bets, CLV -4.9 pp, units +0.51
- B0_random: price_band = 65-75%: 35 bets, CLV -3.2 pp, units -6.36
- M2_goalie_news: predicted 74% in (0.7, 0.8] but hit 61% (18 bets)
- M6_shots_v2_pickem: predicted 55% in (0.5, 0.6] but hit 33% (33 bets)
- M7_shots_under_early: predicted 65% in (0.6, 0.7] but hit 53% (15 bets)
- M7_shots_under_early: market = player_sog: 50 bets, CLV -2.6 pp, units +2.05
- M7_shots_under_early: venue = draftkings: 20 bets, CLV -2.9 pp, units -2.46
- M7_shots_under_early: side_label = under: 50 bets, CLV -2.6 pp, units +2.05
- M7_shots_under_early: price_band = 45-55%: 23 bets, CLV -2.8 pp, units +3.49
- M7_shots_under_early: price_band = 55-65%: 15 bets, CLV -2.5 pp, units -0.17
- M7_shots_under_early: edge_band = 3-5%: 19 bets, CLV -3.2 pp, units +6.88
- M9_scorer_blind: predicted 29% in (0.0, 0.4] but hit 12% (48 bets)

## B0_random

By market:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| ml | 7 | 28.6% | 51.4% | -2.89 | -1.5 |
| p1_result | 3 | 33.3% | 58.3% | -1.48 | -2.5 |
| p1_total | 5 | 60.0% | 46.6% | +1.75 | -1.3 |
| player_goals | 39 | 46.2% | 52.2% | -0.64 | -0.9 |
| player_points | 99 | 55.6% | 52.4% | +8.39 | -3.9 |
| player_sog | 46 | 47.8% | 57.4% | -8.28 | -5.7 |
| spread | 4 | 25.0% | 53.7% | -2.64 | -1.9 |
| team_total | 17 | 29.4% | 46.7% | -6.14 | -0.6 |
| total | 2 | 50.0% | 60.2% | -0.38 | +0.0 |

By venue:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| kalshi | 139 | 48.2% | 51.4% | -3.81 | -1.8 |
| prizepicks | 14 | 57.1% | 57.7% | -0.14 | -7.8 |
| underdog | 69 | 47.8% | 55.2% | -8.33 | -5.1 |

By side:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| no / dog side | 10 | 40.0% | 59.4% | -3.00 | -2.0 |
| over | 103 | 39.8% | 45.0% | -6.01 | -3.4 |
| under | 105 | 60.0% | 60.7% | +0.72 | -3.2 |
| yes / favourite side | 4 | 0.0% | 38.9% | -4.00 | -1.3 |

By price paid:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| <35% | 39 | 33.3% | 25.9% | +8.82 | -2.0 |
| 35-45% | 22 | 36.4% | 40.6% | -2.60 | -3.1 |
| 45-55% | 57 | 43.9% | 50.0% | -7.70 | -3.7 |
| 55-65% | 48 | 60.4% | 59.8% | +0.51 | -4.9 |
| 65-75% | 35 | 57.1% | 69.6% | -6.36 | -3.2 |
| >75% | 21 | 61.9% | 80.8% | -4.95 | -0.4 |

By stated edge:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| nan | 222 | 48.6% | 53.0% | -12.29 | -3.2 |

## C1_chalk

By market:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| p1_total | 20 | 95.0% | 84.9% | +2.37 | -1.1 |
| player_goals | 75 | 78.7% | 84.9% | -5.51 | -0.4 |
| player_points | 59 | 91.5% | 84.8% | +4.68 | +0.7 |
| spread | 20 | 85.0% | 84.8% | +0.05 | -0.8 |
| team_total | 28 | 85.7% | 84.8% | +0.29 | -1.1 |
| total | 27 | 88.9% | 84.8% | +1.29 | -0.3 |

By venue:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| kalshi | 229 | 86.0% | 84.8% | +3.18 | -0.3 |

By side:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| no / dog side | 20 | 85.0% | 84.8% | +0.05 | -0.8 |
| over | 42 | 90.5% | 84.9% | +2.78 | -0.8 |
| under | 167 | 85.0% | 84.8% | +0.35 | -0.1 |

By price paid:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| >75% | 229 | 86.0% | 84.8% | +3.18 | -0.3 |

By stated edge:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| nan | 229 | 86.0% | 84.8% | +3.18 | -0.3 |

## M1_sharp_price

## M2_goalie_news

Calibration (does the stated probability come true?):

| Predicted | n | Avg predicted | Actual |
|---|--:|--:|--:|
| (0.0, 0.4] | 2 | 36.7% | 50.0% |
| (0.4, 0.5] | 5 | 45.0% | 0.0% |
| (0.5, 0.6] | 1 | 56.3% | 100.0% |
| (0.6, 0.7] | 3 | 66.7% | 66.7% |
| (0.7, 0.8] | 18 | 73.8% | 61.1% |
| (0.8, 1.0] | 3 | 88.0% | 66.7% |

By market:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| ml | 6 | 16.7% | 37.9% | -3.11 | -1.9 |
| spread | 23 | 60.9% | 71.3% | -3.40 | -1.0 |
| team_total | 3 | 66.7% | 49.1% | +0.76 | -1.3 |

By venue:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| kalshi | 32 | 53.1% | 62.9% | -5.74 | -1.2 |

By side:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| no / dog side | 25 | 56.0% | 69.1% | -5.40 | -1.1 |
| under | 3 | 66.7% | 49.1% | +0.76 | -1.3 |
| yes / favourite side | 4 | 25.0% | 35.1% | -1.11 | -1.4 |

By price paid:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| <35% | 2 | 50.0% | 33.0% | +0.89 | -1.1 |
| 35-45% | 5 | 0.0% | 40.5% | -5.00 | -2.1 |
| 45-55% | 1 | 100.0% | 50.7% | +0.97 | -1.0 |
| 55-65% | 2 | 50.0% | 60.2% | -0.21 | -2.0 |
| 65-75% | 19 | 63.2% | 70.0% | -1.86 | -1.0 |
| >75% | 3 | 66.7% | 81.4% | -0.53 | -0.2 |

By stated edge:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| <3% | 8 | 75.0% | 68.3% | +0.18 | -0.5 |
| 3-5% | 18 | 38.9% | 60.8% | -6.44 | -1.6 |
| 5-8% | 5 | 60.0% | 59.6% | +0.20 | -0.9 |
| >8% | 1 | 100.0% | 75.3% | +0.33 | -0.5 |

Most confident misses:

| Date | Pick | Stated P | Price | Detail |
|---|---|--:|--:|---|
| 2026-10-31 | EDM not to win by 3+ | 88.9% | 81.1% | EDM 4-0 NYI |
| 2026-11-23 | WPG not to win by 2+ | 75.7% | 72.4% | UTA 2-4 WPG |
| 2026-11-27 | LAK not to win by 2+ | 75.2% | 71.5% | LAK 5-3 ANA |
| 2026-11-12 | TBL not to win by 2+ | 74.1% | 71.5% | TBL 3-1 CBJ |
| 2026-11-25 | CAR not to win by 2+ | 73.8% | 70.5% | CAR 3-1 TBL |

## M3_xg_model

Calibration (does the stated probability come true?):

| Predicted | n | Avg predicted | Actual |
|---|--:|--:|--:|
| (0.0, 0.4] | 8 | 33.1% | 37.5% |
| (0.4, 0.5] | 8 | 45.0% | 12.5% |
| (0.5, 0.6] | 2 | 54.2% | 50.0% |
| (0.6, 0.7] | 9 | 67.6% | 44.4% |
| (0.7, 0.8] | 40 | 73.3% | 65.0% |
| (0.8, 1.0] | 12 | 87.5% | 91.7% |

By market:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| ml | 13 | 23.1% | 37.4% | -3.74 | -1.9 |
| spread | 57 | 68.4% | 71.8% | -3.33 | -1.1 |
| team_total | 7 | 42.9% | 48.9% | -1.84 | -1.1 |
| total | 2 | 50.0% | 37.1% | +0.19 | -0.3 |

By venue:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| kalshi | 79 | 58.2% | 63.3% | -8.73 | -1.2 |

By side:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| no / dog side | 59 | 66.1% | 70.9% | -5.33 | -1.2 |
| over | 5 | 40.0% | 41.5% | -1.41 | -0.7 |
| under | 4 | 50.0% | 52.2% | -0.24 | -1.3 |
| yes / favourite side | 11 | 27.3% | 36.3% | -1.74 | -1.8 |

By price paid:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| <35% | 7 | 42.9% | 28.2% | +2.26 | -1.2 |
| 35-45% | 9 | 0.0% | 39.8% | -9.00 | -2.0 |
| 45-55% | 2 | 100.0% | 48.2% | +2.16 | -1.0 |
| 55-65% | 5 | 20.0% | 60.3% | -3.21 | -2.0 |
| 65-75% | 45 | 66.7% | 69.5% | -1.97 | -1.2 |
| >75% | 11 | 90.9% | 83.2% | +1.03 | -0.5 |

By stated edge:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| <3% | 26 | 61.5% | 66.0% | -2.22 | -1.0 |
| 3-5% | 36 | 58.3% | 63.6% | -4.43 | -1.4 |
| 5-8% | 11 | 63.6% | 55.9% | +1.21 | -1.1 |
| >8% | 6 | 33.3% | 62.6% | -3.27 | -1.6 |

Most confident misses:

| Date | Pick | Stated P | Price | Detail |
|---|---|--:|--:|---|
| 2026-10-31 | EDM not to win by 3+ | 88.9% | 81.1% | EDM 4-0 NYI |
| 2026-11-23 | WPG not to win by 2+ | 75.7% | 72.4% | UTA 2-4 WPG |
| 2026-11-27 | LAK not to win by 2+ | 75.2% | 71.5% | LAK 5-3 ANA |
| 2026-10-31 | OTT not to win by 2+ | 74.7% | 66.6% | OTT 5-1 SJS |
| 2026-11-25 | FLA not to win by 2+ | 74.1% | 71.5% | OTT 3-5 FLA |

## M4_shots_model

Calibration (does the stated probability come true?):

| Predicted | n | Avg predicted | Actual |
|---|--:|--:|--:|
| (0.6, 0.7] | 10 | 64.4% | 50.0% |
| (0.8, 1.0] | 1 | 82.5% | 100.0% |

By market:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| player_sog | 11 | 54.5% | 57.1% | -0.73 | -5.8 |

By venue:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| prizepicks | 6 | 66.7% | 57.8% | +0.92 | -8.9 |
| underdog | 5 | 40.0% | 56.3% | -1.65 | -2.8 |

By side:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| over | 1 | 100.0% | 57.8% | +0.73 | -7.0 |
| under | 10 | 50.0% | 57.0% | -1.46 | -5.7 |

By price paid:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| 45-55% | 4 | 25.0% | 53.5% | -2.13 | -3.1 |
| 55-65% | 6 | 66.7% | 57.8% | +0.92 | -8.9 |
| 65-75% | 1 | 100.0% | 67.7% | +0.48 | -1.5 |

By stated edge:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| 3-5% | 2 | 100.0% | 57.8% | +1.46 | -10.9 |
| 5-8% | 6 | 16.7% | 55.6% | -4.27 | -6.1 |
| >8% | 3 | 100.0% | 59.6% | +2.08 | -3.6 |

Most confident misses:

| Date | Pick | Stated P | Price | Detail |
|---|---|--:|--:|---|
| 2026-11-01 | Cutter Gauthier Under 3.5 shots | 64.0% | 57.8% | Cutter Gauthier 5 sog |
| 2026-11-01 | Adam Fox Under 1.5 shots | 63.9% | 57.8% | Adam Fox 2 sog |
| 2026-10-31 | David Pastrnak Under 3.5 shots | 63.8% | 53.5% | David Pastrnak 4 sog |
| 2026-10-31 | Dylan Cozens Under 2.5 shots | 63.8% | 53.5% | Dylan Cozens 5 sog |
| 2026-11-02 | Sam Malinski Under 1.5 shots | 63.3% | 53.5% | Sam Malinski 2 sog |

## M6_shots_v2

Calibration (does the stated probability come true?):

| Predicted | n | Avg predicted | Actual |
|---|--:|--:|--:|
| (0.4, 0.5] | 48 | 46.4% | 39.6% |
| (0.5, 0.6] | 105 | 55.3% | 47.6% |
| (0.6, 0.7] | 78 | 64.5% | 65.4% |
| (0.7, 0.8] | 3 | 71.7% | 66.7% |

By market:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| player_sog | 234 | 52.1% | 52.5% | -4.26 | -0.3 |

By venue:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| betmgm | 59 | 49.2% | 52.3% | -6.15 | -0.2 |
| betrivers | 9 | 55.6% | 50.5% | +0.84 | +0.3 |
| draftkings | 77 | 55.8% | 53.1% | +3.14 | -0.4 |
| espnbet | 64 | 50.0% | 52.7% | -2.34 | +0.1 |
| fanduel | 23 | 52.2% | 52.0% | -0.08 | -0.7 |
| williamhill_us | 2 | 50.0% | 44.0% | +0.34 | -2.8 |

By side:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| over | 83 | 55.4% | 50.0% | +6.18 | +0.2 |
| under | 151 | 50.3% | 53.9% | -10.44 | -0.5 |

By price paid:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| 35-45% | 39 | 35.9% | 41.5% | -5.78 | -0.4 |
| 45-55% | 105 | 48.6% | 50.3% | -3.32 | -0.1 |
| 55-65% | 84 | 64.3% | 59.5% | +6.27 | -0.4 |
| 65-75% | 6 | 50.0% | 65.6% | -1.43 | -0.8 |

By stated edge:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| 3-5% | 181 | 53.0% | 52.5% | -0.14 | -0.3 |
| 5-8% | 49 | 49.0% | 52.3% | -3.45 | -0.1 |
| >8% | 4 | 50.0% | 55.0% | -0.67 | -1.5 |

Most confident misses:

| Date | Pick | Stated P | Price | Detail |
|---|---|--:|--:|---|
| 2026-11-07 | Taylor Hall Under 2.5 shots | 72.2% | 65.5% | Taylor Hall 3 sog |
| 2026-11-14 | John Carlson Under 2.5 shots | 69.6% | 65.5% | John Carlson 4 sog |
| 2026-11-10 | Noah Dobson Under 2.5 shots | 69.5% | 65.5% | Noah Dobson 3 sog |
| 2026-11-12 | Kent Johnson Under 2.5 shots | 68.3% | 64.3% | Kent Johnson 4 sog |
| 2026-11-22 | Alexis Lafrenière Under 2.5 shots | 68.3% | 64.3% | Alexis Lafrenière 3 sog |

## M6_shots_v2_pickem

Calibration (does the stated probability come true?):

| Predicted | n | Avg predicted | Actual |
|---|--:|--:|--:|
| (0.5, 0.6] | 33 | 55.2% | 33.3% |
| (0.6, 0.7] | 8 | 63.1% | 62.5% |
| (0.7, 0.8] | 4 | 71.6% | 75.0% |

By market:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| player_sog | 45 | 42.2% | 54.0% | -10.41 | -1.2 |

By venue:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| underdog | 45 | 42.2% | 54.0% | -10.41 | -1.2 |

By side:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| over | 14 | 50.0% | 53.5% | -1.11 | -0.9 |
| under | 31 | 38.7% | 54.2% | -9.30 | -1.4 |

By price paid:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| 45-55% | 33 | 33.3% | 51.1% | -11.54 | -1.0 |
| 55-65% | 8 | 62.5% | 59.4% | +0.59 | -1.9 |
| 65-75% | 4 | 75.0% | 66.4% | +0.55 | -1.4 |

By stated edge:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| 3-5% | 36 | 41.7% | 53.4% | -8.20 | -1.2 |
| 5-8% | 9 | 44.4% | 56.1% | -2.21 | -1.1 |

Most confident misses:

| Date | Pick | Stated P | Price | Detail |
|---|---|--:|--:|---|
| 2026-11-07 | Taylor Hall Under 2.5 shots | 72.2% | 67.7% | Taylor Hall 3 sog |
| 2026-11-15 | Mavrik Bourque Under 2.5 shots | 68.1% | 62.9% | Mavrik Bourque 3 sog |
| 2026-12-03 | Cole Hutson Under 2.5 shots | 66.3% | 61.4% | Cole Hutson 3 sog |
| 2026-11-10 | Blake Coleman Over 1.5 shots | 62.7% | 59.4% | Blake Coleman 1 sog |
| 2026-12-03 | Ryan Leonard Under 2.5 shots | 59.3% | 53.5% | Ryan Leonard 5 sog |

## M7_shots_under_early

Calibration (does the stated probability come true?):

| Predicted | n | Avg predicted | Actual |
|---|--:|--:|--:|
| (0.4, 0.5] | 14 | 47.3% | 42.9% |
| (0.5, 0.6] | 20 | 54.2% | 60.0% |
| (0.6, 0.7] | 15 | 64.9% | 53.3% |
| (0.7, 0.8] | 1 | 74.5% | 100.0% |

By market:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| player_sog | 50 | 54.0% | 51.3% | +2.05 | -2.6 |

By venue:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| betmgm | 14 | 64.3% | 54.2% | +2.43 | -2.6 |
| draftkings | 20 | 45.0% | 49.6% | -2.46 | -2.9 |
| espnbet | 13 | 53.8% | 51.1% | +1.22 | -1.8 |
| fanduel | 3 | 66.7% | 49.7% | +0.85 | -3.3 |

By side:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| under | 50 | 54.0% | 51.3% | +2.05 | -2.6 |

By price paid:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| 35-45% | 11 | 36.4% | 42.8% | -1.80 | -2.2 |
| 45-55% | 23 | 56.5% | 49.0% | +3.49 | -2.8 |
| 55-65% | 15 | 60.0% | 60.1% | -0.17 | -2.5 |
| 65-75% | 1 | 100.0% | 65.5% | +0.53 | -2.4 |

By stated edge:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| <3% | 12 | 58.3% | 51.3% | +1.12 | -3.3 |
| 3-5% | 19 | 68.4% | 50.6% | +6.88 | -3.2 |
| 5-8% | 16 | 37.5% | 51.7% | -4.60 | -1.3 |
| >8% | 3 | 33.3% | 53.2% | -1.35 | -1.9 |

Most confident misses:

| Date | Pick | Stated P | Price | Detail |
|---|---|--:|--:|---|
| 2026-11-19 | Colton Dach Under 1.5 shots | 65.6% | 60.0% | Colton Dach 3 sog |
| 2026-11-19 | Ryan Leonard Under 2.5 shots | 65.4% | 57.4% | Ryan Leonard 4 sog |
| 2026-12-03 | Jiri Kulich Under 2.5 shots | 65.3% | 62.3% | Jiri Kulich 3 sog |
| 2026-11-25 | Seth Jarvis Under 2.5 shots | 65.3% | 63.6% | Seth Jarvis 4 sog |
| 2026-11-21 | Rasmus Dahlin Under 2.5 shots | 61.7% | 55.6% | Rasmus Dahlin 3 sog |

## M8_scorer_price

Calibration (does the stated probability come true?):

| Predicted | n | Avg predicted | Actual |
|---|--:|--:|--:|
| (0.0, 0.4] | 160 | 17.6% | 15.6% |

By market:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| player_goals | 160 | 15.6% | 13.2% | +18.49 | -1.1 |

By venue:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| kalshi | 160 | 15.6% | 13.2% | +18.49 | -1.1 |

By side:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| over | 160 | 15.6% | 13.2% | +18.49 | -1.1 |

By price paid:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| <35% | 160 | 15.6% | 13.2% | +18.49 | -1.1 |

By stated edge:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| 3-5% | 116 | 15.5% | 12.8% | +16.77 | -1.2 |
| 5-8% | 44 | 15.9% | 14.4% | +1.72 | -0.7 |

Most confident misses:

| Date | Pick | Stated P | Price | Detail |
|---|---|--:|--:|---|
| 2026-11-28 | William Nylander Over 0.5 goals | 34.8% | 30.4% | William Nylander 0 goals |
| 2026-11-27 | William Nylander Over 0.5 goals | 33.8% | 28.4% | William Nylander 0 goals |
| 2026-11-27 | Trevor Connelly Over 0.5 goals | 30.0% | 25.3% | Trevor Connelly 0 goals |
| 2026-11-21 | Mason Marchment Over 0.5 goals | 29.9% | 25.3% | Mason Marchment 0 goals |
| 2026-11-27 | Brad Marchand Over 0.5 goals | 29.4% | 23.2% | Brad Marchand 0 goals |

## M9_scorer_blind

Calibration (does the stated probability come true?):

| Predicted | n | Avg predicted | Actual |
|---|--:|--:|--:|
| (0.0, 0.4] | 48 | 29.0% | 12.5% |
| (0.4, 0.5] | 21 | 44.3% | 38.1% |
| (0.5, 0.6] | 5 | 52.3% | 100.0% |

By market:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| player_goals | 74 | 25.7% | 30.5% | -14.01 | -0.4 |

By venue:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| kalshi | 74 | 25.7% | 30.5% | -14.01 | -0.4 |

By side:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| over | 74 | 25.7% | 30.5% | -14.01 | -0.4 |

By price paid:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| <35% | 45 | 11.1% | 24.0% | -18.53 | -0.7 |
| 35-45% | 26 | 42.3% | 39.8% | +1.33 | +0.1 |
| 45-55% | 3 | 100.0% | 48.4% | +3.20 | -0.2 |

By stated edge:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| 3-5% | 60 | 25.0% | 29.8% | -9.40 | -0.4 |
| 5-8% | 13 | 23.1% | 33.2% | -6.00 | -0.2 |
| >8% | 1 | 100.0% | 41.7% | +1.40 | -0.5 |

Most confident misses:

| Date | Pick | Stated P | Price | Detail |
|---|---|--:|--:|---|
| 2026-11-25 | Macklin Celebrini Over 0.5 goals | 48.5% | 43.7% | Macklin Celebrini 0 goals |
| 2026-11-29 | Matt Boldy Over 0.5 goals | 48.1% | 43.7% | Matt Boldy 0 goals |
| 2026-11-23 | Matt Boldy Over 0.5 goals | 47.8% | 41.7% | Matt Boldy 0 goals |
| 2026-11-23 | Macklin Celebrini Over 0.5 goals | 44.1% | 40.7% | Macklin Celebrini 0 goals |
| 2026-11-22 | Wyatt Johnston Over 0.5 goals | 44.0% | 40.7% | Wyatt Johnston 0 goals |

## Toward one model

Goal: one final model that uses what every method has learned. The combined model takes each method's signal (game model, shots model, goalie news, sharp price, pick'em prices) plus the fair price as inputs, trained on the shadow board (every priced line, data/shadow/). It replaces the strongest single method only if it beats it out of sample on CLV and log loss. Review point: 2026-12-31, or once each live method has 300 settled singles. Single methods whose CLV interval is entirely below 0 add no value as bets, but their signals can still help the combined model.

| Method | Bets | Avg CLV pp (95% CI) | ROI (95% CI) | Status |
|---|--:|--:|--:|---|
| C1_chalk | 229 | -0.29 (-0.5, -0.0) | 1.4% (-4.1%, 6.3%) | losing to the close |
| M6_shots_v2 | 234 | -0.27 (-0.6, +0.0) | -1.8% (-10.7%, 7.4%) | undecided |
| M9_scorer_blind | 74 | -0.40 (-0.7, -0.1) | -18.9% (-57.3%, 20.3%) | losing to the close |
| M8_scorer_price | 160 | -1.06 (-1.4, -0.8) | 11.6% (-38.9%, 70.7%) | losing to the close |
| M3_xg_model | 79 | -1.23 (-1.5, -1.0) | -11.0% (-30.9%, 10.3%) | losing to the close |
| M2_goalie_news | 32 | -1.17 (-1.6, -0.6) | -17.9% (-47.4%, 14.4%) | losing to the close |
| M6_shots_v2_pickem | 45 | -1.22 (-2.0, -0.6) | -23.1% (-48.3%, 4.2%) | losing to the close |
| M7_shots_under_early | 50 | -2.56 (-3.0, -2.2) | 4.1% (-21.7%, 27.6%) | losing to the close |
| B0_random | 222 | -3.20 (-3.6, -2.8) | -5.5% (-17.7%, 8.0%) | losing to the close |
| M4_shots_model | 11 | -5.82 (-8.4, -3.1) | -6.7% (-58.1%, 38.5%) | losing to the close |
| M1_sharp_price | 0 | – (–, –) | – (–, –) | undecided |
