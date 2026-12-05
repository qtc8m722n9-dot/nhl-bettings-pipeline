# Diagnostics: where the methods miss

Trial period 2026-10-31 – 2026-12-04. Singles only. CLV = closing fair (or Kalshi mid) minus price paid, in percentage points; it measures the price, independent of luck. Rule of thumb: bad results with good CLV = variance; bad results with bad CLV = a real flaw. Kalshi CLV is against the mid, so buying at the ask starts about half a spread behind.

## Flags to investigate

- B0_random: market = player_points: 101 bets, CLV -3.9 pp, units +6.39
- B0_random: market = player_sog: 47 bets, CLV -5.5 pp, units -9.28
- B0_random: venue = prizepicks: 15 bets, CLV -7.7 pp, units -1.14
- B0_random: venue = underdog: 71 bets, CLV -5.1 pp, units -10.33
- B0_random: side_label = over: 105 bets, CLV -3.4 pp, units -8.01
- B0_random: side_label = under: 106 bets, CLV -3.2 pp, units -0.28
- B0_random: price_band = 35-45%: 22 bets, CLV -3.1 pp, units -2.60
- B0_random: price_band = 45-55%: 58 bets, CLV -3.7 pp, units -8.70
- B0_random: price_band = 55-65%: 49 bets, CLV -4.9 pp, units -0.49
- B0_random: price_band = 65-75%: 36 bets, CLV -3.2 pp, units -7.36
- M2_goalie_news: predicted 74% in (0.7, 0.8] but hit 61% (18 bets)
- M6_shots_v2_pickem: predicted 55% in (0.5, 0.6] but hit 33% (33 bets)
- M7_shots_under_early: market = player_sog: 54 bets, CLV -2.6 pp, units +3.37
- M7_shots_under_early: venue = betmgm: 16 bets, CLV -2.5 pp, units +4.11
- M7_shots_under_early: venue = draftkings: 22 bets, CLV -3.0 pp, units -2.81
- M7_shots_under_early: side_label = under: 54 bets, CLV -2.6 pp, units +3.37
- M7_shots_under_early: price_band = 45-55%: 24 bets, CLV -2.8 pp, units +4.40
- M7_shots_under_early: price_band = 55-65%: 18 bets, CLV -2.6 pp, units +0.25
- M7_shots_under_early: edge_band = 3-5%: 20 bets, CLV -3.1 pp, units +7.52
- M9_scorer_blind: predicted 29% in (0.0, 0.4] but hit 14% (49 bets)

## B0_random

By market:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| ml | 7 | 28.6% | 51.4% | -2.89 | -1.5 |
| p1_result | 3 | 33.3% | 58.3% | -1.48 | -2.5 |
| p1_total | 5 | 60.0% | 46.6% | +1.75 | -1.3 |
| player_goals | 39 | 46.2% | 52.2% | -0.64 | -0.9 |
| player_points | 101 | 54.5% | 52.6% | +6.39 | -3.9 |
| player_sog | 47 | 46.8% | 57.3% | -9.28 | -5.5 |
| spread | 5 | 20.0% | 47.0% | -3.64 | -1.6 |
| team_total | 17 | 29.4% | 46.7% | -6.14 | -0.6 |
| total | 2 | 50.0% | 60.2% | -0.38 | +0.0 |

By venue:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| kalshi | 140 | 47.9% | 51.1% | -4.81 | -1.8 |
| prizepicks | 15 | 53.3% | 57.7% | -1.14 | -7.7 |
| underdog | 71 | 46.5% | 55.3% | -10.33 | -5.1 |

By side:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| no / dog side | 10 | 40.0% | 59.4% | -3.00 | -2.0 |
| over | 105 | 39.0% | 45.1% | -8.01 | -3.4 |
| under | 106 | 59.4% | 60.8% | -0.28 | -3.2 |
| yes / favourite side | 5 | 0.0% | 35.1% | -5.00 | -1.1 |

By price paid:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| <35% | 40 | 32.5% | 25.8% | +7.82 | -2.0 |
| 35-45% | 22 | 36.4% | 40.6% | -2.60 | -3.1 |
| 45-55% | 58 | 43.1% | 50.0% | -8.70 | -3.7 |
| 55-65% | 49 | 59.2% | 59.8% | -0.49 | -4.9 |
| 65-75% | 36 | 55.6% | 69.6% | -7.36 | -3.2 |
| >75% | 21 | 61.9% | 80.8% | -4.95 | -0.4 |

By stated edge:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| nan | 226 | 47.8% | 52.9% | -16.29 | -3.2 |

## C1_chalk

By market:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| p1_total | 20 | 95.0% | 84.9% | +2.37 | -1.1 |
| player_goals | 75 | 78.7% | 84.9% | -5.51 | -0.4 |
| player_points | 60 | 91.7% | 84.8% | +4.86 | +0.7 |
| spread | 20 | 85.0% | 84.8% | +0.05 | -0.8 |
| team_total | 30 | 83.3% | 84.8% | -0.53 | -1.1 |
| total | 27 | 88.9% | 84.8% | +1.29 | -0.3 |

By venue:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| kalshi | 232 | 85.8% | 84.8% | +2.53 | -0.3 |

By side:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| no / dog side | 20 | 85.0% | 84.8% | +0.05 | -0.8 |
| over | 42 | 90.5% | 84.9% | +2.78 | -0.8 |
| under | 170 | 84.7% | 84.8% | -0.30 | -0.1 |

By price paid:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| >75% | 232 | 85.8% | 84.8% | +2.53 | -0.3 |

By stated edge:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| nan | 232 | 85.8% | 84.8% | +2.53 | -0.3 |

## M1_sharp_price

## M2_goalie_news

Calibration (does the stated probability come true?):

| Predicted | n | Avg predicted | Actual |
|---|--:|--:|--:|
| (0.0, 0.4] | 3 | 37.7% | 33.3% |
| (0.4, 0.5] | 5 | 45.0% | 0.0% |
| (0.5, 0.6] | 1 | 56.3% | 100.0% |
| (0.6, 0.7] | 3 | 66.7% | 66.7% |
| (0.7, 0.8] | 18 | 73.8% | 61.1% |
| (0.8, 1.0] | 3 | 88.0% | 66.7% |

By market:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| ml | 7 | 14.3% | 37.7% | -4.11 | -1.9 |
| spread | 23 | 60.9% | 71.3% | -3.40 | -1.0 |
| team_total | 3 | 66.7% | 49.1% | +0.76 | -1.3 |

By venue:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| kalshi | 33 | 51.5% | 62.2% | -6.74 | -1.2 |

By side:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| no / dog side | 26 | 53.8% | 67.8% | -6.40 | -1.2 |
| under | 3 | 66.7% | 49.1% | +0.76 | -1.3 |
| yes / favourite side | 4 | 25.0% | 35.1% | -1.11 | -1.4 |

By price paid:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| <35% | 2 | 50.0% | 33.0% | +0.89 | -1.1 |
| 35-45% | 6 | 0.0% | 39.8% | -6.00 | -2.1 |
| 45-55% | 1 | 100.0% | 50.7% | +0.97 | -1.0 |
| 55-65% | 2 | 50.0% | 60.2% | -0.21 | -2.0 |
| 65-75% | 19 | 63.2% | 70.0% | -1.86 | -1.0 |
| >75% | 3 | 66.7% | 81.4% | -0.53 | -0.2 |

By stated edge:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| <3% | 8 | 75.0% | 68.3% | +0.18 | -0.5 |
| 3-5% | 19 | 36.8% | 59.6% | -7.44 | -1.6 |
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
| (0.4, 0.5] | 8 | 45.0% | 12.5% |
| (0.5, 0.6] | 2 | 54.2% | 50.0% |
| (0.6, 0.7] | 9 | 67.6% | 44.4% |
| (0.7, 0.8] | 40 | 73.3% | 65.0% |
| (0.8, 1.0] | 12 | 87.5% | 91.7% |

By market:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| ml | 14 | 21.4% | 37.3% | -4.74 | -2.0 |
| spread | 57 | 68.4% | 71.8% | -3.33 | -1.1 |
| team_total | 7 | 42.9% | 48.9% | -1.84 | -1.1 |
| total | 2 | 50.0% | 37.1% | +0.19 | -0.3 |

By venue:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| kalshi | 80 | 57.5% | 62.9% | -9.73 | -1.2 |

By side:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| no / dog side | 60 | 65.0% | 70.3% | -6.33 | -1.2 |
| over | 5 | 40.0% | 41.5% | -1.41 | -0.7 |
| under | 4 | 50.0% | 52.2% | -0.24 | -1.3 |
| yes / favourite side | 11 | 27.3% | 36.3% | -1.74 | -1.8 |

By price paid:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| <35% | 7 | 42.9% | 28.2% | +2.26 | -1.2 |
| 35-45% | 10 | 0.0% | 39.4% | -10.00 | -2.1 |
| 45-55% | 2 | 100.0% | 48.2% | +2.16 | -1.0 |
| 55-65% | 5 | 20.0% | 60.3% | -3.21 | -2.0 |
| 65-75% | 45 | 66.7% | 69.5% | -1.97 | -1.2 |
| >75% | 11 | 90.9% | 83.2% | +1.03 | -0.5 |

By stated edge:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| <3% | 26 | 61.5% | 66.0% | -2.22 | -1.0 |
| 3-5% | 37 | 56.8% | 62.9% | -5.43 | -1.4 |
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
| (0.5, 0.6] | 107 | 55.3% | 47.7% |
| (0.6, 0.7] | 81 | 64.5% | 66.7% |
| (0.7, 0.8] | 3 | 71.7% | 66.7% |

By market:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| player_sog | 241 | 52.7% | 52.5% | -1.96 | -0.3 |

By venue:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| betmgm | 62 | 51.6% | 52.6% | -3.97 | -0.2 |
| betrivers | 9 | 55.6% | 50.5% | +0.84 | +0.3 |
| draftkings | 79 | 55.7% | 53.1% | +2.78 | -0.5 |
| espnbet | 64 | 50.0% | 52.7% | -2.34 | +0.1 |
| fanduel | 25 | 52.0% | 51.2% | +0.40 | -0.8 |
| williamhill_us | 2 | 50.0% | 44.0% | +0.34 | -2.8 |

By side:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| over | 85 | 56.5% | 50.2% | +7.57 | +0.2 |
| under | 156 | 50.6% | 53.8% | -9.53 | -0.6 |

By price paid:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| 35-45% | 41 | 36.6% | 41.5% | -5.30 | -0.4 |
| 45-55% | 106 | 48.1% | 50.2% | -4.32 | -0.1 |
| 55-65% | 88 | 65.9% | 59.5% | +9.09 | -0.4 |
| 65-75% | 6 | 50.0% | 65.6% | -1.43 | -0.8 |

By stated edge:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| 3-5% | 186 | 53.8% | 52.5% | +2.42 | -0.3 |
| 5-8% | 51 | 49.0% | 52.3% | -3.71 | -0.1 |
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
| (0.5, 0.6] | 21 | 54.3% | 61.9% |
| (0.6, 0.7] | 18 | 64.9% | 55.6% |
| (0.7, 0.8] | 1 | 74.5% | 100.0% |

By market:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| player_sog | 54 | 55.6% | 51.8% | +3.37 | -2.6 |

By venue:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| betmgm | 16 | 68.8% | 54.2% | +4.11 | -2.5 |
| draftkings | 22 | 45.5% | 50.8% | -2.81 | -3.0 |
| espnbet | 13 | 53.8% | 51.1% | +1.22 | -1.8 |
| fanduel | 3 | 66.7% | 49.7% | +0.85 | -3.3 |

By side:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| under | 54 | 55.6% | 51.8% | +3.37 | -2.6 |

By price paid:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| 35-45% | 11 | 36.4% | 42.8% | -1.80 | -2.2 |
| 45-55% | 24 | 58.3% | 49.1% | +4.40 | -2.8 |
| 55-65% | 18 | 61.1% | 60.2% | +0.25 | -2.6 |
| 65-75% | 1 | 100.0% | 65.5% | +0.53 | -2.4 |

By stated edge:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| <3% | 13 | 53.8% | 52.4% | +0.12 | -3.6 |
| 3-5% | 20 | 70.0% | 51.1% | +7.52 | -3.1 |
| 5-8% | 18 | 44.4% | 52.0% | -2.92 | -1.4 |
| >8% | 3 | 33.3% | 53.2% | -1.35 | -1.9 |

Most confident misses:

| Date | Pick | Stated P | Price | Detail |
|---|---|--:|--:|---|
| 2026-12-04 | Calum Ritchie Under 1.5 shots | 67.1% | 64.9% | Calum Ritchie 2 sog |
| 2026-11-19 | Colton Dach Under 1.5 shots | 65.6% | 60.0% | Colton Dach 3 sog |
| 2026-11-19 | Ryan Leonard Under 2.5 shots | 65.4% | 57.4% | Ryan Leonard 4 sog |
| 2026-12-03 | Jiri Kulich Under 2.5 shots | 65.3% | 62.3% | Jiri Kulich 3 sog |
| 2026-11-25 | Seth Jarvis Under 2.5 shots | 65.3% | 63.6% | Seth Jarvis 4 sog |

## M8_scorer_price

Calibration (does the stated probability come true?):

| Predicted | n | Avg predicted | Actual |
|---|--:|--:|--:|
| (0.0, 0.4] | 164 | 17.7% | 15.2% |

By market:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| player_goals | 164 | 15.2% | 13.2% | +14.49 | -1.1 |

By venue:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| kalshi | 164 | 15.2% | 13.2% | +14.49 | -1.1 |

By side:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| over | 164 | 15.2% | 13.2% | +14.49 | -1.1 |

By price paid:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| <35% | 164 | 15.2% | 13.2% | +14.49 | -1.1 |

By stated edge:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| 3-5% | 120 | 15.0% | 12.8% | +12.77 | -1.2 |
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
| (0.0, 0.4] | 49 | 29.1% | 14.3% |
| (0.4, 0.5] | 21 | 44.3% | 38.1% |
| (0.5, 0.6] | 5 | 52.3% | 100.0% |

By market:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| player_goals | 75 | 26.7% | 30.5% | -11.61 | -0.4 |

By venue:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| kalshi | 75 | 26.7% | 30.5% | -11.61 | -0.4 |

By side:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| over | 75 | 26.7% | 30.5% | -11.61 | -0.4 |

By price paid:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| <35% | 46 | 13.0% | 24.1% | -16.13 | -0.7 |
| 35-45% | 26 | 42.3% | 39.8% | +1.33 | +0.1 |
| 45-55% | 3 | 100.0% | 48.4% | +3.20 | -0.2 |

By stated edge:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| 3-5% | 60 | 25.0% | 29.8% | -9.40 | -0.4 |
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
| C1_chalk | 232 | -0.28 (-0.5, -0.0) | 1.1% (-4.4%, 5.8%) | losing to the close |
| M6_shots_v2 | 241 | -0.29 (-0.6, -0.0) | -0.8% (-9.5%, 8.3%) | losing to the close |
| M9_scorer_blind | 75 | -0.39 (-0.7, -0.1) | -15.5% (-54.1%, 24.1%) | losing to the close |
| M8_scorer_price | 164 | -1.07 (-1.4, -0.8) | 8.8% (-45.4%, 65.8%) | losing to the close |
| M3_xg_model | 80 | -1.25 (-1.5, -1.0) | -12.2% (-33.6%, 8.8%) | losing to the close |
| M2_goalie_news | 33 | -1.21 (-1.6, -0.8) | -20.4% (-49.8%, 11.3%) | losing to the close |
| M6_shots_v2_pickem | 45 | -1.22 (-2.0, -0.6) | -23.1% (-48.3%, 4.2%) | losing to the close |
| M7_shots_under_early | 54 | -2.58 (-3.0, -2.2) | 6.2% (-18.9%, 27.4%) | losing to the close |
| B0_random | 226 | -3.19 (-3.6, -2.8) | -7.2% (-20.8%, 6.1%) | losing to the close |
| M4_shots_model | 11 | -5.82 (-8.4, -3.1) | -6.7% (-58.1%, 38.5%) | losing to the close |
| M1_sharp_price | 0 | – (–, –) | – (–, –) | undecided |
