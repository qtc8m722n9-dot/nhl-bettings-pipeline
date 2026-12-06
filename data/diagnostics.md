# Diagnostics: where the methods miss

Trial period 2026-10-31 – 2026-12-05. Singles only. CLV = closing fair (or Kalshi mid) minus price paid, in percentage points; it measures the price, independent of luck. Rule of thumb: bad results with good CLV = variance; bad results with bad CLV = a real flaw. Kalshi CLV is against the mid, so buying at the ask starts about half a spread behind.

## Flags to investigate

- B0_random: market = player_points: 105 bets, CLV -3.8 pp, units +4.27
- B0_random: market = player_sog: 48 bets, CLV -5.6 pp, units -8.41
- B0_random: venue = prizepicks: 15 bets, CLV -7.7 pp, units -1.14
- B0_random: venue = underdog: 73 bets, CLV -5.1 pp, units -8.59
- B0_random: side_label = over: 106 bets, CLV -3.4 pp, units -9.01
- B0_random: side_label = under: 110 bets, CLV -3.2 pp, units -0.53
- B0_random: price_band = 35-45%: 23 bets, CLV -3.1 pp, units -3.60
- B0_random: price_band = 45-55%: 61 bets, CLV -3.7 pp, units -7.96
- B0_random: price_band = 55-65%: 49 bets, CLV -4.9 pp, units -0.49
- B0_random: price_band = 65-75%: 36 bets, CLV -3.2 pp, units -7.36
- M2_goalie_news: predicted 74% in (0.7, 0.8] but hit 61% (18 bets)
- M3_xg_model: market = ml: 15 bets, CLV -2.2 pp, units -5.74
- M6_shots_v2_pickem: predicted 55% in (0.5, 0.6] but hit 32% (34 bets)
- M7_shots_under_early: predicted 65% in (0.6, 0.7] but hit 50% (20 bets)
- M7_shots_under_early: market = player_sog: 57 bets, CLV -2.6 pp, units +0.37
- M7_shots_under_early: venue = betmgm: 17 bets, CLV -2.5 pp, units +3.11
- M7_shots_under_early: venue = draftkings: 23 bets, CLV -2.9 pp, units -3.81
- M7_shots_under_early: side_label = under: 57 bets, CLV -2.6 pp, units +0.37
- M7_shots_under_early: price_band = 45-55%: 24 bets, CLV -2.8 pp, units +4.40
- M7_shots_under_early: price_band = 55-65%: 20 bets, CLV -2.4 pp, units -1.75
- M7_shots_under_early: edge_band = 3-5%: 22 bets, CLV -3.2 pp, units +5.52
- M9_scorer_blind: predicted 29% in (0.0, 0.4] but hit 14% (50 bets)

## B0_random

By market:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| ml | 7 | 28.6% | 51.4% | -2.89 | -1.5 |
| p1_result | 3 | 33.3% | 58.3% | -1.48 | -2.5 |
| p1_total | 5 | 60.0% | 46.6% | +1.75 | -1.3 |
| player_goals | 39 | 46.2% | 52.2% | -0.64 | -0.9 |
| player_points | 105 | 53.3% | 52.3% | +4.27 | -3.8 |
| player_sog | 48 | 47.9% | 57.2% | -8.41 | -5.6 |
| spread | 5 | 20.0% | 47.0% | -3.64 | -1.6 |
| team_total | 17 | 29.4% | 46.7% | -6.14 | -0.6 |
| total | 2 | 50.0% | 60.2% | -0.38 | +0.0 |

By venue:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| kalshi | 143 | 46.9% | 50.9% | -7.81 | -1.8 |
| prizepicks | 15 | 53.3% | 57.7% | -1.14 | -7.7 |
| underdog | 73 | 47.9% | 55.3% | -8.59 | -5.1 |

By side:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| no / dog side | 10 | 40.0% | 59.4% | -3.00 | -2.0 |
| over | 106 | 38.7% | 45.2% | -9.01 | -3.4 |
| under | 110 | 59.1% | 60.2% | -0.53 | -3.2 |
| yes / favourite side | 5 | 0.0% | 35.1% | -5.00 | -1.1 |

By price paid:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| <35% | 41 | 31.7% | 25.9% | +6.82 | -1.9 |
| 35-45% | 23 | 34.8% | 40.6% | -3.60 | -3.1 |
| 45-55% | 61 | 44.3% | 50.2% | -7.96 | -3.7 |
| 55-65% | 49 | 59.2% | 59.8% | -0.49 | -4.9 |
| 65-75% | 36 | 55.6% | 69.6% | -7.36 | -3.2 |
| >75% | 21 | 61.9% | 80.8% | -4.95 | -0.4 |

By stated edge:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| nan | 231 | 47.6% | 52.8% | -17.55 | -3.2 |

## C1_chalk

By market:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| p1_total | 20 | 95.0% | 84.9% | +2.37 | -1.1 |
| player_goals | 81 | 79.0% | 84.9% | -5.61 | -0.3 |
| player_points | 61 | 91.8% | 84.8% | +5.04 | +0.7 |
| spread | 20 | 85.0% | 84.8% | +0.05 | -0.8 |
| team_total | 30 | 83.3% | 84.8% | -0.53 | -1.1 |
| total | 27 | 88.9% | 84.8% | +1.29 | -0.3 |

By venue:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| kalshi | 239 | 85.8% | 84.8% | +2.61 | -0.3 |

By side:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| no / dog side | 20 | 85.0% | 84.8% | +0.05 | -0.8 |
| over | 42 | 90.5% | 84.9% | +2.78 | -0.8 |
| under | 177 | 84.7% | 84.8% | -0.22 | -0.1 |

By price paid:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| >75% | 239 | 85.8% | 84.8% | +2.61 | -0.3 |

By stated edge:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| nan | 239 | 85.8% | 84.8% | +2.61 | -0.3 |

## M1_sharp_price

## M2_goalie_news

Calibration (does the stated probability come true?):

| Predicted | n | Avg predicted | Actual |
|---|--:|--:|--:|
| (0.0, 0.4] | 3 | 37.7% | 33.3% |
| (0.4, 0.5] | 6 | 45.5% | 0.0% |
| (0.5, 0.6] | 1 | 56.3% | 100.0% |
| (0.6, 0.7] | 3 | 66.7% | 66.7% |
| (0.7, 0.8] | 18 | 73.8% | 61.1% |
| (0.8, 1.0] | 3 | 88.0% | 66.7% |

By market:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| ml | 8 | 12.5% | 38.5% | -5.11 | -2.4 |
| spread | 23 | 60.9% | 71.3% | -3.40 | -1.0 |
| team_total | 3 | 66.7% | 49.1% | +0.76 | -1.3 |

By venue:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| kalshi | 34 | 50.0% | 61.6% | -7.74 | -1.3 |

By side:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| no / dog side | 27 | 51.9% | 66.9% | -7.40 | -1.3 |
| under | 3 | 66.7% | 49.1% | +0.76 | -1.3 |
| yes / favourite side | 4 | 25.0% | 35.1% | -1.11 | -1.4 |

By price paid:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| <35% | 2 | 50.0% | 33.0% | +0.89 | -1.1 |
| 35-45% | 7 | 0.0% | 40.4% | -7.00 | -2.6 |
| 45-55% | 1 | 100.0% | 50.7% | +0.97 | -1.0 |
| 55-65% | 2 | 50.0% | 60.2% | -0.21 | -2.0 |
| 65-75% | 19 | 63.2% | 70.0% | -1.86 | -1.0 |
| >75% | 3 | 66.7% | 81.4% | -0.53 | -0.2 |

By stated edge:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| <3% | 8 | 75.0% | 68.3% | +0.18 | -0.5 |
| 3-5% | 20 | 35.0% | 58.8% | -8.44 | -1.8 |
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
| (0.0, 0.4] | 9 | 33.9% | 33.3% |
| (0.4, 0.5] | 9 | 45.4% | 11.1% |
| (0.5, 0.6] | 2 | 54.2% | 50.0% |
| (0.6, 0.7] | 9 | 67.6% | 44.4% |
| (0.7, 0.8] | 40 | 73.3% | 65.0% |
| (0.8, 1.0] | 12 | 87.5% | 91.7% |

By market:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| ml | 15 | 20.0% | 37.8% | -5.74 | -2.2 |
| spread | 57 | 68.4% | 71.8% | -3.33 | -1.1 |
| team_total | 7 | 42.9% | 48.9% | -1.84 | -1.1 |
| total | 2 | 50.0% | 37.1% | +0.19 | -0.3 |

By venue:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| kalshi | 81 | 56.8% | 62.7% | -10.73 | -1.3 |

By side:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| no / dog side | 61 | 63.9% | 69.9% | -7.33 | -1.3 |
| over | 5 | 40.0% | 41.5% | -1.41 | -0.7 |
| under | 4 | 50.0% | 52.2% | -0.24 | -1.3 |
| yes / favourite side | 11 | 27.3% | 36.3% | -1.74 | -1.8 |

By price paid:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| <35% | 7 | 42.9% | 28.2% | +2.26 | -1.2 |
| 35-45% | 11 | 0.0% | 39.8% | -11.00 | -2.4 |
| 45-55% | 2 | 100.0% | 48.2% | +2.16 | -1.0 |
| 55-65% | 5 | 20.0% | 60.3% | -3.21 | -2.0 |
| 65-75% | 45 | 66.7% | 69.5% | -1.97 | -1.2 |
| >75% | 11 | 90.9% | 83.2% | +1.03 | -0.5 |

By stated edge:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| <3% | 26 | 61.5% | 66.0% | -2.22 | -1.0 |
| 3-5% | 38 | 55.3% | 62.4% | -6.43 | -1.5 |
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
| (0.4, 0.5] | 50 | 46.4% | 40.0% |
| (0.5, 0.6] | 109 | 55.3% | 47.7% |
| (0.6, 0.7] | 87 | 64.4% | 65.5% |
| (0.7, 0.8] | 3 | 71.7% | 66.7% |

By market:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| player_sog | 249 | 52.6% | 52.6% | -2.46 | -0.3 |

By venue:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| betmgm | 66 | 50.0% | 52.9% | -6.21 | -0.2 |
| betrivers | 9 | 55.6% | 50.5% | +0.84 | +0.3 |
| draftkings | 83 | 56.6% | 53.1% | +4.51 | -0.4 |
| espnbet | 64 | 50.0% | 52.7% | -2.34 | +0.1 |
| fanduel | 25 | 52.0% | 51.2% | +0.40 | -0.8 |
| williamhill_us | 2 | 50.0% | 44.0% | +0.34 | -2.8 |

By side:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| over | 89 | 56.2% | 50.3% | +7.56 | +0.3 |
| under | 160 | 50.6% | 53.9% | -10.02 | -0.5 |

By price paid:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| 35-45% | 42 | 38.1% | 41.6% | -4.00 | -0.3 |
| 45-55% | 107 | 47.7% | 50.3% | -5.32 | -0.1 |
| 55-65% | 94 | 64.9% | 59.4% | +8.29 | -0.4 |
| 65-75% | 6 | 50.0% | 65.6% | -1.43 | -0.8 |

By stated edge:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| 3-5% | 191 | 52.9% | 52.6% | -0.89 | -0.3 |
| 5-8% | 53 | 50.9% | 52.5% | -2.20 | -0.0 |
| >8% | 5 | 60.0% | 52.7% | +0.63 | -0.5 |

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
| (0.5, 0.6] | 34 | 55.3% | 32.4% |
| (0.6, 0.7] | 9 | 63.2% | 66.7% |
| (0.7, 0.8] | 4 | 71.6% | 75.0% |

By market:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| player_sog | 47 | 42.6% | 54.1% | -10.74 | -1.2 |

By venue:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| underdog | 47 | 42.6% | 54.1% | -10.74 | -1.2 |

By side:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| over | 15 | 46.7% | 53.5% | -2.11 | -0.8 |
| under | 32 | 40.6% | 54.3% | -8.63 | -1.4 |

By price paid:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| 45-55% | 34 | 32.4% | 51.2% | -12.54 | -1.0 |
| 55-65% | 9 | 66.7% | 59.4% | +1.25 | -1.9 |
| 65-75% | 4 | 75.0% | 66.4% | +0.55 | -1.4 |

By stated edge:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| 3-5% | 38 | 42.1% | 53.6% | -8.53 | -1.2 |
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
| (0.4, 0.5] | 15 | 47.3% | 40.0% |
| (0.5, 0.6] | 21 | 54.3% | 61.9% |
| (0.6, 0.7] | 20 | 65.0% | 50.0% |
| (0.7, 0.8] | 1 | 74.5% | 100.0% |

By market:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| player_sog | 57 | 52.6% | 52.0% | +0.37 | -2.6 |

By venue:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| betmgm | 17 | 64.7% | 54.4% | +3.11 | -2.5 |
| draftkings | 23 | 43.5% | 51.3% | -3.81 | -2.9 |
| espnbet | 13 | 53.8% | 51.1% | +1.22 | -1.8 |
| fanduel | 4 | 50.0% | 48.2% | -0.15 | -3.7 |

By side:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| under | 57 | 52.6% | 52.0% | +0.37 | -2.6 |

By price paid:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| 35-45% | 12 | 33.3% | 42.8% | -2.80 | -2.5 |
| 45-55% | 24 | 58.3% | 49.1% | +4.40 | -2.8 |
| 55-65% | 20 | 55.0% | 60.2% | -1.75 | -2.4 |
| 65-75% | 1 | 100.0% | 65.5% | +0.53 | -2.4 |

By stated edge:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| <3% | 13 | 53.8% | 52.4% | +0.12 | -3.6 |
| 3-5% | 22 | 63.6% | 51.3% | +5.52 | -3.2 |
| 5-8% | 18 | 44.4% | 52.0% | -2.92 | -1.4 |
| >8% | 4 | 25.0% | 54.3% | -2.35 | -1.7 |

Most confident misses:

| Date | Pick | Stated P | Price | Detail |
|---|---|--:|--:|---|
| 2026-12-04 | Calum Ritchie Under 1.5 shots | 67.1% | 64.9% | Calum Ritchie 2 sog |
| 2026-12-05 | Victor Olofsson Under 2.5 shots | 67.0% | 63.0% | Victor Olofsson 4 sog |
| 2026-12-05 | Taylor Hall Under 2.5 shots | 65.6% | 57.4% | Taylor Hall 4 sog |
| 2026-11-19 | Colton Dach Under 1.5 shots | 65.6% | 60.0% | Colton Dach 3 sog |
| 2026-11-19 | Ryan Leonard Under 2.5 shots | 65.4% | 57.4% | Ryan Leonard 4 sog |

## M8_scorer_price

Calibration (does the stated probability come true?):

| Predicted | n | Avg predicted | Actual |
|---|--:|--:|--:|
| (0.0, 0.4] | 174 | 17.6% | 14.9% |

By market:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| player_goals | 174 | 14.9% | 13.2% | +13.89 | -1.1 |

By venue:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| kalshi | 174 | 14.9% | 13.2% | +13.89 | -1.1 |

By side:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| over | 174 | 14.9% | 13.2% | +13.89 | -1.1 |

By price paid:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| <35% | 174 | 14.9% | 13.2% | +13.89 | -1.1 |

By stated edge:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| 3-5% | 128 | 14.8% | 12.8% | +14.17 | -1.2 |
| 5-8% | 46 | 15.2% | 14.3% | -0.28 | -0.7 |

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
| (0.0, 0.4] | 50 | 28.8% | 14.0% |
| (0.4, 0.5] | 21 | 44.3% | 38.1% |
| (0.5, 0.6] | 5 | 52.3% | 100.0% |

By market:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| player_goals | 76 | 26.3% | 30.3% | -12.61 | -0.4 |

By venue:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| kalshi | 76 | 26.3% | 30.3% | -12.61 | -0.4 |

By side:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| over | 76 | 26.3% | 30.3% | -12.61 | -0.4 |

By price paid:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| <35% | 47 | 12.8% | 23.9% | -17.13 | -0.7 |
| 35-45% | 26 | 42.3% | 39.8% | +1.33 | +0.1 |
| 45-55% | 3 | 100.0% | 48.4% | +3.20 | -0.2 |

By stated edge:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| 3-5% | 61 | 24.6% | 29.5% | -10.40 | -0.5 |
| 5-8% | 14 | 28.6% | 33.0% | -3.60 | -0.2 |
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
| C1_chalk | 239 | -0.26 (-0.5, -0.0) | 1.1% (-4.0%, 5.9%) | losing to the close |
| M6_shots_v2 | 249 | -0.26 (-0.6, +0.0) | -1.0% (-10.1%, 8.1%) | undecided |
| M9_scorer_blind | 76 | -0.41 (-0.7, -0.1) | -16.6% (-55.9%, 24.2%) | losing to the close |
| M8_scorer_price | 174 | -1.07 (-1.4, -0.8) | 8.0% (-43.3%, 65.2%) | losing to the close |
| M3_xg_model | 81 | -1.30 (-1.6, -1.0) | -13.2% (-32.5%, 7.1%) | losing to the close |
| M2_goalie_news | 34 | -1.34 (-1.8, -0.9) | -22.8% (-53.1%, 6.5%) | losing to the close |
| M6_shots_v2_pickem | 47 | -1.21 (-1.9, -0.6) | -22.9% (-47.3%, 3.8%) | losing to the close |
| M7_shots_under_early | 57 | -2.58 (-3.0, -2.2) | 0.6% (-27.4%, 23.1%) | losing to the close |
| B0_random | 231 | -3.19 (-3.6, -2.8) | -7.6% (-21.6%, 6.1%) | losing to the close |
| M4_shots_model | 11 | -5.82 (-8.4, -3.1) | -6.7% (-58.1%, 38.5%) | losing to the close |
| M1_sharp_price | 0 | – (–, –) | – (–, –) | undecided |
