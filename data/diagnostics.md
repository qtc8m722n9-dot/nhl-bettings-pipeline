# Diagnostics: where the methods miss

Trial period 2026-10-31 – 2026-11-30. Singles only. CLV = closing fair (or Kalshi mid) minus price paid, in percentage points; it measures the price, independent of luck. Rule of thumb: bad results with good CLV = variance; bad results with bad CLV = a real flaw. Kalshi CLV is against the mid, so buying at the ask starts about half a spread behind.

## Flags to investigate

- B0_random: market = player_points: 95 bets, CLV -3.8 pp, units +10.00
- B0_random: market = player_sog: 41 bets, CLV -5.6 pp, units -8.16
- B0_random: venue = underdog: 64 bets, CLV -5.1 pp, units -8.21
- B0_random: side_label = over: 98 bets, CLV -3.4 pp, units -5.28
- B0_random: side_label = under: 97 bets, CLV -3.0 pp, units +4.53
- B0_random: price_band = 35-45%: 21 bets, CLV -3.1 pp, units -4.00
- B0_random: price_band = 45-55%: 53 bets, CLV -3.6 pp, units -5.57
- B0_random: price_band = 55-65%: 44 bets, CLV -4.9 pp, units +4.51
- B0_random: price_band = 65-75%: 31 bets, CLV -3.2 pp, units -5.37
- M2_goalie_news: predicted 74% in (0.7, 0.8] but hit 62% (16 bets)
- M6_shots_v2_pickem: predicted 55% in (0.5, 0.6] but hit 34% (32 bets)
- M7_shots_under_early: market = player_sog: 46 bets, CLV -2.5 pp, units +4.47
- M7_shots_under_early: venue = draftkings: 17 bets, CLV -2.8 pp, units -1.03
- M7_shots_under_early: side_label = under: 46 bets, CLV -2.5 pp, units +4.47
- M7_shots_under_early: price_band = 45-55%: 22 bets, CLV -2.7 pp, units +4.49
- M7_shots_under_early: edge_band = 3-5%: 16 bets, CLV -3.2 pp, units +8.31
- M9_scorer_blind: predicted 29% in (0.0, 0.4] but hit 11% (45 bets)

## B0_random

By market:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| ml | 5 | 40.0% | 50.5% | -0.89 | -1.8 |
| p1_result | 3 | 33.3% | 58.3% | -1.48 | -2.5 |
| p1_total | 5 | 60.0% | 46.6% | +1.75 | -1.3 |
| player_goals | 38 | 47.4% | 51.6% | +0.36 | -0.9 |
| player_points | 95 | 56.8% | 52.4% | +10.00 | -3.8 |
| player_sog | 41 | 46.3% | 57.1% | -8.16 | -5.6 |
| spread | 4 | 25.0% | 53.7% | -2.64 | -1.9 |
| team_total | 15 | 26.7% | 42.6% | -5.32 | -0.6 |
| total | 1 | 100.0% | 61.7% | +0.62 | -1.5 |

By venue:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| kalshi | 131 | 49.6% | 50.8% | +0.61 | -1.9 |
| prizepicks | 12 | 66.7% | 57.7% | +1.86 | -7.6 |
| underdog | 64 | 46.9% | 54.8% | -8.21 | -5.1 |

By side:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| no / dog side | 9 | 44.4% | 59.4% | -2.00 | -2.0 |
| over | 98 | 39.8% | 44.4% | -5.28 | -3.4 |
| under | 97 | 61.9% | 60.4% | +4.53 | -3.0 |
| yes / favourite side | 3 | 0.0% | 35.9% | -3.00 | -1.8 |

By price paid:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| <35% | 39 | 33.3% | 25.9% | +8.82 | -2.0 |
| 35-45% | 21 | 33.3% | 40.5% | -4.00 | -3.1 |
| 45-55% | 53 | 45.3% | 50.1% | -5.57 | -3.6 |
| 55-65% | 44 | 65.9% | 59.9% | +4.51 | -4.9 |
| 65-75% | 31 | 58.1% | 69.9% | -5.37 | -3.2 |
| >75% | 19 | 63.2% | 80.9% | -4.13 | -0.4 |

By stated edge:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| nan | 207 | 49.8% | 52.4% | -5.75 | -3.2 |

## C1_chalk

By market:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| p1_total | 18 | 100.0% | 84.9% | +3.19 | -1.0 |
| player_goals | 73 | 79.5% | 84.9% | -4.69 | -0.3 |
| player_points | 56 | 91.1% | 84.8% | +4.15 | +0.6 |
| spread | 20 | 85.0% | 84.8% | +0.05 | -0.8 |
| team_total | 26 | 84.6% | 84.8% | -0.06 | -1.1 |
| total | 22 | 86.4% | 84.8% | +0.41 | -0.3 |

By venue:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| kalshi | 215 | 86.0% | 84.8% | +3.05 | -0.3 |

By side:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| no / dog side | 20 | 85.0% | 84.8% | +0.05 | -0.8 |
| over | 40 | 92.5% | 84.9% | +3.60 | -0.7 |
| under | 155 | 84.5% | 84.8% | -0.60 | -0.1 |

By price paid:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| >75% | 215 | 86.0% | 84.8% | +3.05 | -0.3 |

By stated edge:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| nan | 215 | 86.0% | 84.8% | +3.05 | -0.3 |

## M1_sharp_price

## M2_goalie_news

Calibration (does the stated probability come true?):

| Predicted | n | Avg predicted | Actual |
|---|--:|--:|--:|
| (0.0, 0.4] | 2 | 36.7% | 50.0% |
| (0.4, 0.5] | 5 | 45.0% | 0.0% |
| (0.5, 0.6] | 1 | 56.3% | 100.0% |
| (0.6, 0.7] | 3 | 66.7% | 66.7% |
| (0.7, 0.8] | 16 | 73.8% | 62.5% |
| (0.8, 1.0] | 3 | 88.0% | 66.7% |

By market:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| ml | 6 | 16.7% | 37.9% | -3.11 | -1.9 |
| spread | 21 | 61.9% | 71.4% | -2.76 | -1.1 |
| team_total | 3 | 66.7% | 49.1% | +0.76 | -1.3 |

By venue:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| kalshi | 30 | 53.3% | 62.4% | -5.10 | -1.2 |

By side:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| no / dog side | 23 | 56.5% | 69.0% | -4.76 | -1.2 |
| under | 3 | 66.7% | 49.1% | +0.76 | -1.3 |
| yes / favourite side | 4 | 25.0% | 35.1% | -1.11 | -1.4 |

By price paid:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| <35% | 2 | 50.0% | 33.0% | +0.89 | -1.1 |
| 35-45% | 5 | 0.0% | 40.5% | -5.00 | -2.1 |
| 45-55% | 1 | 100.0% | 50.7% | +0.97 | -1.0 |
| 55-65% | 2 | 50.0% | 60.2% | -0.21 | -2.0 |
| 65-75% | 17 | 64.7% | 70.0% | -1.23 | -1.1 |
| >75% | 3 | 66.7% | 81.4% | -0.53 | -0.2 |

By stated edge:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| <3% | 7 | 71.4% | 67.5% | -0.19 | -0.7 |
| 3-5% | 17 | 41.2% | 60.4% | -5.44 | -1.6 |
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
| (0.6, 0.7] | 8 | 67.5% | 50.0% |
| (0.7, 0.8] | 37 | 73.4% | 64.9% |
| (0.8, 1.0] | 12 | 87.5% | 91.7% |

By market:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| ml | 13 | 23.1% | 37.4% | -3.74 | -1.9 |
| spread | 53 | 69.8% | 72.1% | -2.18 | -1.1 |
| team_total | 7 | 42.9% | 48.9% | -1.84 | -1.1 |
| total | 2 | 50.0% | 37.1% | +0.19 | -0.3 |

By venue:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| kalshi | 75 | 58.7% | 63.0% | -7.57 | -1.3 |

By side:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| no / dog side | 55 | 67.3% | 71.0% | -4.18 | -1.2 |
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
| 65-75% | 41 | 68.3% | 69.6% | -0.81 | -1.2 |
| >75% | 11 | 90.9% | 83.2% | +1.03 | -0.5 |

By stated edge:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| <3% | 24 | 58.3% | 65.6% | -3.07 | -1.0 |
| 3-5% | 34 | 61.8% | 63.5% | -2.43 | -1.4 |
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
| (0.4, 0.5] | 43 | 46.3% | 41.9% |
| (0.5, 0.6] | 99 | 55.3% | 48.5% |
| (0.6, 0.7] | 73 | 64.4% | 65.8% |
| (0.7, 0.8] | 3 | 71.7% | 66.7% |

By market:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| player_sog | 218 | 53.2% | 52.5% | +0.62 | -0.2 |

By venue:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| betmgm | 54 | 48.1% | 52.3% | -6.67 | -0.2 |
| betrivers | 9 | 55.6% | 50.5% | +0.84 | +0.3 |
| draftkings | 71 | 59.2% | 52.8% | +7.58 | -0.3 |
| espnbet | 63 | 49.2% | 52.6% | -3.06 | +0.1 |
| fanduel | 21 | 57.1% | 52.7% | +1.92 | -0.7 |

By side:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| over | 80 | 55.0% | 50.0% | +5.27 | +0.2 |
| under | 138 | 52.2% | 54.0% | -4.66 | -0.4 |

By price paid:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| 35-45% | 36 | 36.1% | 41.4% | -5.12 | -0.3 |
| 45-55% | 98 | 50.0% | 50.3% | -0.23 | +0.0 |
| 55-65% | 78 | 65.4% | 59.5% | +7.40 | -0.3 |
| 65-75% | 6 | 50.0% | 65.6% | -1.43 | -0.8 |

By stated edge:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| 3-5% | 169 | 54.4% | 52.6% | +4.64 | -0.2 |
| 5-8% | 45 | 48.9% | 52.2% | -3.36 | -0.0 |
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
| (0.5, 0.6] | 32 | 55.1% | 34.4% |
| (0.6, 0.7] | 7 | 62.7% | 71.4% |
| (0.7, 0.8] | 4 | 71.6% | 75.0% |

By market:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| player_sog | 43 | 44.2% | 53.8% | -8.41 | -1.1 |

By venue:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| underdog | 43 | 44.2% | 53.8% | -8.41 | -1.1 |

By side:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| over | 14 | 50.0% | 53.5% | -1.11 | -0.9 |
| under | 29 | 41.4% | 53.9% | -7.30 | -1.3 |

By price paid:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| 45-55% | 32 | 34.4% | 51.1% | -10.54 | -1.0 |
| 55-65% | 7 | 71.4% | 59.1% | +1.59 | -1.7 |
| 65-75% | 4 | 75.0% | 66.4% | +0.55 | -1.4 |

By stated edge:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| 3-5% | 35 | 42.9% | 53.2% | -7.20 | -1.2 |
| 5-8% | 8 | 50.0% | 56.4% | -1.21 | -0.9 |

Most confident misses:

| Date | Pick | Stated P | Price | Detail |
|---|---|--:|--:|---|
| 2026-11-07 | Taylor Hall Under 2.5 shots | 72.2% | 67.7% | Taylor Hall 3 sog |
| 2026-11-15 | Mavrik Bourque Under 2.5 shots | 68.1% | 62.9% | Mavrik Bourque 3 sog |
| 2026-11-10 | Blake Coleman Over 1.5 shots | 62.7% | 59.4% | Blake Coleman 1 sog |
| 2026-11-28 | Ryan Leonard Under 2.5 shots | 59.2% | 53.5% | Ryan Leonard 3 sog |
| 2026-11-17 | Jack Roslovic Under 2.5 shots | 58.1% | 53.5% | Jack Roslovic 3 sog |

## M7_shots_under_early

Calibration (does the stated probability come true?):

| Predicted | n | Avg predicted | Actual |
|---|--:|--:|--:|
| (0.4, 0.5] | 14 | 47.3% | 42.9% |
| (0.5, 0.6] | 19 | 54.3% | 63.2% |
| (0.6, 0.7] | 12 | 65.0% | 58.3% |
| (0.7, 0.8] | 1 | 74.5% | 100.0% |

By market:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| player_sog | 46 | 56.5% | 50.8% | +4.47 | -2.5 |

By venue:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| betmgm | 13 | 69.2% | 53.5% | +3.43 | -2.6 |
| draftkings | 17 | 47.1% | 48.6% | -1.03 | -2.8 |
| espnbet | 13 | 53.8% | 51.1% | +1.22 | -1.8 |
| fanduel | 3 | 66.7% | 49.7% | +0.85 | -3.3 |

By side:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| under | 46 | 56.5% | 50.8% | +4.47 | -2.5 |

By price paid:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| 35-45% | 11 | 36.4% | 42.8% | -1.80 | -2.2 |
| 45-55% | 22 | 59.1% | 49.0% | +4.49 | -2.7 |
| 55-65% | 12 | 66.7% | 60.0% | +1.26 | -2.3 |
| 65-75% | 1 | 100.0% | 65.5% | +0.53 | -2.4 |

By stated edge:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| <3% | 12 | 58.3% | 51.3% | +1.12 | -3.3 |
| 3-5% | 16 | 75.0% | 49.2% | +8.31 | -3.2 |
| 5-8% | 15 | 40.0% | 51.4% | -3.60 | -1.2 |
| >8% | 3 | 33.3% | 53.2% | -1.35 | -1.9 |

Most confident misses:

| Date | Pick | Stated P | Price | Detail |
|---|---|--:|--:|---|
| 2026-11-19 | Colton Dach Under 1.5 shots | 65.6% | 60.0% | Colton Dach 3 sog |
| 2026-11-19 | Ryan Leonard Under 2.5 shots | 65.4% | 57.4% | Ryan Leonard 4 sog |
| 2026-11-25 | Seth Jarvis Under 2.5 shots | 65.3% | 63.6% | Seth Jarvis 4 sog |
| 2026-11-21 | Rasmus Dahlin Under 2.5 shots | 61.7% | 55.6% | Rasmus Dahlin 3 sog |
| 2026-11-28 | Nicolas Roy Under 1.5 shots | 61.0% | 50.0% | Nicolas Roy 2 sog |

## M8_scorer_price

Calibration (does the stated probability come true?):

| Predicted | n | Avg predicted | Actual |
|---|--:|--:|--:|
| (0.0, 0.4] | 140 | 17.5% | 13.6% |

By market:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| player_goals | 140 | 13.6% | 13.1% | +2.27 | -1.1 |

By venue:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| kalshi | 140 | 13.6% | 13.1% | +2.27 | -1.1 |

By side:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| over | 140 | 13.6% | 13.1% | +2.27 | -1.1 |

By price paid:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| <35% | 140 | 13.6% | 13.1% | +2.27 | -1.1 |

By stated edge:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| 3-5% | 102 | 14.7% | 12.7% | +10.11 | -1.2 |
| 5-8% | 38 | 10.5% | 14.2% | -7.84 | -0.7 |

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
| (0.0, 0.4] | 45 | 28.9% | 11.1% |
| (0.4, 0.5] | 19 | 44.5% | 36.8% |
| (0.5, 0.6] | 3 | 51.7% | 100.0% |

By market:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| player_goals | 67 | 22.4% | 30.0% | -18.56 | -0.4 |

By venue:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| kalshi | 67 | 22.4% | 30.0% | -18.56 | -0.4 |

By side:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| over | 67 | 22.4% | 30.0% | -18.56 | -0.4 |

By price paid:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| <35% | 42 | 9.5% | 23.8% | -20.04 | -0.7 |
| 35-45% | 23 | 39.1% | 39.8% | -0.66 | +0.1 |
| 45-55% | 2 | 100.0% | 48.2% | +2.15 | +0.0 |

By stated edge:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| 3-5% | 56 | 23.2% | 29.6% | -12.51 | -0.5 |
| 5-8% | 11 | 18.2% | 32.4% | -6.05 | -0.1 |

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
| M6_shots_v2 | 218 | -0.19 (-0.5, +0.1) | 0.3% (-9.1%, 9.5%) | undecided |
| C1_chalk | 215 | -0.27 (-0.5, -0.0) | 1.4% (-3.9%, 6.4%) | losing to the close |
| M9_scorer_blind | 67 | -0.40 (-0.7, -0.1) | -27.7% (-67.7%, 10.3%) | losing to the close |
| M8_scorer_price | 140 | -1.08 (-1.5, -0.8) | 1.6% (-55.9%, 68.6%) | losing to the close |
| M3_xg_model | 75 | -1.26 (-1.6, -1.0) | -10.1% (-33.1%, 12.2%) | losing to the close |
| M2_goalie_news | 30 | -1.25 (-1.7, -0.7) | -17.0% (-48.4%, 18.7%) | losing to the close |
| M6_shots_v2_pickem | 43 | -1.13 (-1.8, -0.5) | -19.6% (-45.6%, 7.4%) | losing to the close |
| M7_shots_under_early | 46 | -2.49 (-2.9, -2.1) | 9.7% (-15.3%, 31.1%) | losing to the close |
| B0_random | 207 | -3.15 (-3.6, -2.7) | -2.8% (-17.1%, 10.8%) | losing to the close |
| M4_shots_model | 11 | -5.82 (-8.4, -3.1) | -6.7% (-58.1%, 38.5%) | losing to the close |
| M1_sharp_price | 0 | – (–, –) | – (–, –) | undecided |
