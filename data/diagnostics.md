# Diagnostics: where the methods miss

Trial period 2026-10-31 – 2026-11-29. Singles only. CLV = closing fair (or Kalshi mid) minus price paid, in percentage points; it measures the price, independent of luck. Rule of thumb: bad results with good CLV = variance; bad results with bad CLV = a real flaw. Kalshi CLV is against the mid, so buying at the ask starts about half a spread behind.

## Flags to investigate

- B0_random: market = player_points: 93 bets, CLV -3.8 pp, units +12.00
- B0_random: market = player_sog: 41 bets, CLV -5.6 pp, units -8.16
- B0_random: venue = underdog: 64 bets, CLV -5.1 pp, units -8.21
- B0_random: side_label = over: 95 bets, CLV -3.5 pp, units -2.28
- B0_random: side_label = under: 95 bets, CLV -3.1 pp, units +5.19
- B0_random: price_band = <35%: 37 bets, CLV -2.0 pp, units +10.82
- B0_random: price_band = 35-45%: 20 bets, CLV -3.0 pp, units -3.00
- B0_random: price_band = 45-55%: 53 bets, CLV -3.6 pp, units -5.57
- B0_random: price_band = 55-65%: 43 bets, CLV -5.0 pp, units +5.51
- B0_random: price_band = 65-75%: 30 bets, CLV -3.3 pp, units -5.72
- M2_goalie_news: predicted 74% in (0.7, 0.8] but hit 62% (16 bets)
- M6_shots_v2_pickem: predicted 55% in (0.5, 0.6] but hit 35% (31 bets)
- M7_shots_under_early: predicted 54% in (0.5, 0.6] but hit 67% (18 bets)
- M7_shots_under_early: market = player_sog: 45 bets, CLV -2.5 pp, units +5.47
- M7_shots_under_early: venue = draftkings: 16 bets, CLV -3.0 pp, units -0.03
- M7_shots_under_early: side_label = under: 45 bets, CLV -2.5 pp, units +5.47
- M7_shots_under_early: price_band = 45-55%: 21 bets, CLV -2.8 pp, units +5.49
- M7_shots_under_early: edge_band = 3-5%: 16 bets, CLV -3.2 pp, units +8.31
- M9_scorer_blind: predicted 28% in (0.0, 0.4] but hit 12% (40 bets)

## B0_random

By market:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| ml | 5 | 40.0% | 50.5% | -0.89 | -1.8 |
| p1_result | 3 | 33.3% | 58.3% | -1.48 | -2.5 |
| p1_total | 5 | 60.0% | 46.6% | +1.75 | -1.3 |
| player_goals | 35 | 48.6% | 52.7% | +2.01 | -0.9 |
| player_points | 93 | 58.1% | 52.4% | +12.00 | -3.8 |
| player_sog | 41 | 46.3% | 57.1% | -8.16 | -5.6 |
| spread | 4 | 25.0% | 53.7% | -2.64 | -1.9 |
| team_total | 15 | 26.7% | 42.6% | -5.32 | -0.6 |
| total | 1 | 100.0% | 61.7% | +0.62 | -1.5 |

By venue:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| kalshi | 126 | 50.8% | 51.1% | +4.26 | -1.9 |
| prizepicks | 12 | 66.7% | 57.7% | +1.86 | -7.6 |
| underdog | 64 | 46.9% | 54.8% | -8.21 | -5.1 |

By side:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| no / dog side | 9 | 44.4% | 59.4% | -2.00 | -2.0 |
| over | 95 | 41.1% | 44.7% | -2.28 | -3.5 |
| under | 95 | 62.1% | 60.5% | +5.19 | -3.1 |
| yes / favourite side | 3 | 0.0% | 35.9% | -3.00 | -1.8 |

By price paid:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| <35% | 37 | 35.1% | 26.2% | +10.82 | -2.0 |
| 35-45% | 20 | 35.0% | 40.4% | -3.00 | -3.0 |
| 45-55% | 53 | 45.3% | 50.1% | -5.57 | -3.6 |
| 55-65% | 43 | 67.4% | 59.9% | +5.51 | -5.0 |
| 65-75% | 30 | 56.7% | 69.8% | -5.72 | -3.3 |
| >75% | 19 | 63.2% | 80.9% | -4.13 | -0.4 |

By stated edge:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| nan | 202 | 50.5% | 52.6% | -2.09 | -3.2 |

## C1_chalk

By market:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| p1_total | 17 | 100.0% | 84.9% | +3.01 | -1.0 |
| player_goals | 73 | 79.5% | 84.9% | -4.69 | -0.4 |
| player_points | 54 | 90.7% | 84.8% | +3.79 | +0.6 |
| spread | 20 | 85.0% | 84.8% | +0.05 | -0.8 |
| team_total | 25 | 84.0% | 84.8% | -0.24 | -1.1 |
| total | 21 | 85.7% | 84.8% | +0.23 | -0.3 |

By venue:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| kalshi | 210 | 85.7% | 84.8% | +2.17 | -0.3 |

By side:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| no / dog side | 20 | 85.0% | 84.8% | +0.05 | -0.8 |
| over | 38 | 92.1% | 84.9% | +3.24 | -0.7 |
| under | 152 | 84.2% | 84.8% | -1.13 | -0.1 |

By price paid:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| >75% | 210 | 85.7% | 84.8% | +2.17 | -0.3 |

By stated edge:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| nan | 210 | 85.7% | 84.8% | +2.17 | -0.3 |

## M1_sharp_price

## M2_goalie_news

Calibration (does the stated probability come true?):

| Predicted | n | Avg predicted | Actual |
|---|--:|--:|--:|
| (0.0, 0.4] | 2 | 36.7% | 50.0% |
| (0.4, 0.5] | 4 | 45.8% | 0.0% |
| (0.5, 0.6] | 1 | 56.3% | 100.0% |
| (0.6, 0.7] | 3 | 66.7% | 66.7% |
| (0.7, 0.8] | 16 | 73.8% | 62.5% |
| (0.8, 1.0] | 3 | 88.0% | 66.7% |

By market:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| ml | 5 | 20.0% | 38.2% | -2.11 | -2.2 |
| spread | 21 | 61.9% | 71.4% | -2.76 | -1.1 |
| team_total | 3 | 66.7% | 49.1% | +0.76 | -1.3 |

By venue:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| kalshi | 29 | 55.2% | 63.3% | -4.10 | -1.3 |

By side:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| no / dog side | 23 | 56.5% | 69.0% | -4.76 | -1.2 |
| under | 3 | 66.7% | 49.1% | +0.76 | -1.3 |
| yes / favourite side | 3 | 33.3% | 34.5% | -0.11 | -1.8 |

By price paid:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| <35% | 2 | 50.0% | 33.0% | +0.89 | -1.1 |
| 35-45% | 4 | 0.0% | 41.4% | -4.00 | -2.5 |
| 45-55% | 1 | 100.0% | 50.7% | +0.97 | -1.0 |
| 55-65% | 2 | 50.0% | 60.2% | -0.21 | -2.0 |
| 65-75% | 17 | 64.7% | 70.0% | -1.23 | -1.1 |
| >75% | 3 | 66.7% | 81.4% | -0.53 | -0.2 |

By stated edge:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| <3% | 7 | 71.4% | 67.5% | -0.19 | -0.7 |
| 3-5% | 16 | 43.8% | 61.9% | -4.44 | -1.7 |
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
| (0.0, 0.4] | 7 | 33.1% | 28.6% |
| (0.4, 0.5] | 7 | 45.5% | 14.3% |
| (0.5, 0.6] | 2 | 54.2% | 50.0% |
| (0.6, 0.7] | 8 | 67.5% | 50.0% |
| (0.7, 0.8] | 36 | 73.4% | 63.9% |
| (0.8, 1.0] | 12 | 87.5% | 91.7% |

By market:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| ml | 11 | 18.2% | 38.1% | -5.03 | -2.0 |
| spread | 52 | 69.2% | 72.2% | -2.68 | -1.1 |
| team_total | 7 | 42.9% | 48.9% | -1.84 | -1.1 |
| total | 2 | 50.0% | 37.1% | +0.19 | -0.3 |

By venue:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| kalshi | 72 | 58.3% | 63.7% | -9.35 | -1.2 |

By side:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| no / dog side | 54 | 66.7% | 71.1% | -4.68 | -1.2 |
| over | 5 | 40.0% | 41.5% | -1.41 | -0.7 |
| under | 4 | 50.0% | 52.2% | -0.24 | -1.2 |
| yes / favourite side | 9 | 22.2% | 36.9% | -3.03 | -1.8 |

By price paid:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| <35% | 6 | 33.3% | 27.8% | -0.03 | -0.8 |
| 35-45% | 8 | 0.0% | 40.2% | -8.00 | -2.2 |
| 45-55% | 2 | 100.0% | 48.2% | +2.16 | -1.0 |
| 55-65% | 5 | 20.0% | 60.3% | -3.21 | -2.0 |
| 65-75% | 40 | 67.5% | 69.7% | -1.31 | -1.2 |
| >75% | 11 | 90.9% | 83.2% | +1.03 | -0.5 |

By stated edge:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| <3% | 23 | 56.5% | 67.2% | -5.35 | -0.9 |
| 3-5% | 32 | 62.5% | 64.2% | -1.94 | -1.4 |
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
| (0.4, 0.5] | 41 | 46.2% | 41.5% |
| (0.5, 0.6] | 97 | 55.3% | 49.5% |
| (0.6, 0.7] | 73 | 64.4% | 65.8% |
| (0.7, 0.8] | 3 | 71.7% | 66.7% |

By market:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| player_sog | 214 | 53.7% | 52.7% | +2.32 | -0.2 |

By venue:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| betmgm | 52 | 50.0% | 52.6% | -4.67 | -0.2 |
| betrivers | 9 | 55.6% | 50.5% | +0.84 | +0.3 |
| draftkings | 69 | 59.4% | 53.0% | +7.28 | -0.3 |
| espnbet | 63 | 49.2% | 52.6% | -3.06 | +0.1 |
| fanduel | 21 | 57.1% | 52.7% | +1.92 | -0.7 |

By side:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| over | 80 | 55.0% | 50.0% | +5.27 | +0.2 |
| under | 134 | 53.0% | 54.2% | -2.96 | -0.4 |

By price paid:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| 35-45% | 34 | 35.3% | 41.4% | -5.42 | -0.3 |
| 45-55% | 96 | 51.0% | 50.4% | +1.77 | +0.0 |
| 55-65% | 78 | 65.4% | 59.5% | +7.40 | -0.3 |
| 65-75% | 6 | 50.0% | 65.6% | -1.43 | -0.8 |

By stated edge:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| 3-5% | 166 | 55.4% | 52.7% | +7.64 | -0.2 |
| 5-8% | 44 | 47.7% | 52.4% | -4.66 | +0.0 |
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
| (0.5, 0.6] | 31 | 55.1% | 35.5% |
| (0.6, 0.7] | 7 | 62.7% | 71.4% |
| (0.7, 0.8] | 4 | 71.6% | 75.0% |

By market:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| player_sog | 42 | 45.2% | 53.9% | -7.41 | -1.2 |

By venue:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| underdog | 42 | 45.2% | 53.9% | -7.41 | -1.2 |

By side:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| over | 14 | 50.0% | 53.5% | -1.11 | -0.9 |
| under | 28 | 42.9% | 54.1% | -6.30 | -1.3 |

By price paid:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| 45-55% | 31 | 35.5% | 51.1% | -9.54 | -1.0 |
| 55-65% | 7 | 71.4% | 59.1% | +1.59 | -1.7 |
| 65-75% | 4 | 75.0% | 66.4% | +0.55 | -1.4 |

By stated edge:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| 3-5% | 34 | 44.1% | 53.3% | -6.20 | -1.2 |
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
| (0.5, 0.6] | 18 | 54.2% | 66.7% |
| (0.6, 0.7] | 12 | 65.0% | 58.3% |
| (0.7, 0.8] | 1 | 74.5% | 100.0% |

By market:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| player_sog | 45 | 57.8% | 50.8% | +5.47 | -2.5 |

By venue:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| betmgm | 13 | 69.2% | 53.5% | +3.43 | -2.6 |
| draftkings | 16 | 50.0% | 48.5% | -0.03 | -3.0 |
| espnbet | 13 | 53.8% | 51.1% | +1.22 | -1.8 |
| fanduel | 3 | 66.7% | 49.7% | +0.85 | -3.3 |

By side:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| under | 45 | 57.8% | 50.8% | +5.47 | -2.5 |

By price paid:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| 35-45% | 11 | 36.4% | 42.8% | -1.80 | -2.2 |
| 45-55% | 21 | 61.9% | 49.0% | +5.49 | -2.8 |
| 55-65% | 12 | 66.7% | 60.0% | +1.26 | -2.3 |
| 65-75% | 1 | 100.0% | 65.5% | +0.53 | -2.4 |

By stated edge:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| <3% | 12 | 58.3% | 51.3% | +1.12 | -3.3 |
| 3-5% | 16 | 75.0% | 49.2% | +8.31 | -3.2 |
| 5-8% | 14 | 42.9% | 51.5% | -2.60 | -1.3 |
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
| (0.0, 0.4] | 130 | 17.5% | 13.1% |

By market:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| player_goals | 130 | 13.1% | 13.0% | -0.41 | -1.1 |

By venue:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| kalshi | 130 | 13.1% | 13.0% | -0.41 | -1.1 |

By side:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| over | 130 | 13.1% | 13.0% | -0.41 | -1.1 |

By price paid:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| <35% | 130 | 13.1% | 13.0% | -0.41 | -1.1 |

By stated edge:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| 3-5% | 94 | 13.8% | 12.6% | +5.43 | -1.3 |
| 5-8% | 36 | 11.1% | 14.1% | -5.84 | -0.7 |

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
| (0.0, 0.4] | 40 | 28.4% | 12.5% |
| (0.4, 0.5] | 18 | 44.7% | 38.9% |
| (0.5, 0.6] | 3 | 51.7% | 100.0% |

By market:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| player_goals | 61 | 24.6% | 30.0% | -12.56 | -0.4 |

By venue:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| kalshi | 61 | 24.6% | 30.0% | -12.56 | -0.4 |

By side:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| over | 61 | 24.6% | 30.0% | -12.56 | -0.4 |

By price paid:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| <35% | 37 | 10.8% | 23.1% | -15.04 | -0.7 |
| 35-45% | 22 | 40.9% | 39.9% | +0.34 | +0.1 |
| 45-55% | 2 | 100.0% | 48.2% | +2.15 | +0.0 |

By stated edge:

| Slice | Bets | Win % | Breakeven | Units | Avg CLV pp |
|---|--:|--:|--:|--:|--:|
| 3-5% | 50 | 26.0% | 29.5% | -6.51 | -0.4 |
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
| M6_shots_v2 | 214 | -0.19 (-0.5, +0.1) | 1.1% (-8.4%, 11.2%) | undecided |
| C1_chalk | 210 | -0.29 (-0.6, -0.0) | 1.0% (-4.1%, 6.1%) | losing to the close |
| M9_scorer_blind | 61 | -0.38 (-0.7, +0.0) | -20.6% (-60.8%, 23.4%) | undecided |
| M3_xg_model | 72 | -1.23 (-1.5, -1.0) | -13.0% (-34.8%, 8.2%) | losing to the close |
| M8_scorer_price | 130 | -1.12 (-1.5, -0.9) | -0.3% (-63.7%, 72.5%) | losing to the close |
| M2_goalie_news | 29 | -1.28 (-1.8, -0.7) | -14.1% (-47.7%, 21.2%) | losing to the close |
| M6_shots_v2_pickem | 42 | -1.15 (-1.9, -0.5) | -17.6% (-43.8%, 11.8%) | losing to the close |
| M7_shots_under_early | 45 | -2.54 (-3.0, -2.2) | 12.2% (-11.4%, 35.3%) | losing to the close |
| B0_random | 202 | -3.21 (-3.6, -2.8) | -1.0% (-15.9%, 13.7%) | losing to the close |
| M4_shots_model | 11 | -5.82 (-8.4, -3.1) | -6.7% (-58.1%, 38.5%) | losing to the close |
| M1_sharp_price | 0 | – (–, –) | – (–, –) | undecided |
