# New-pattern scan: moneyline, puck line, totals (exploratory)

Discovery = 2025-26 Oct 15 - Jan 31; holdout = 2025-26 Feb 1 - Apr 16; fresh = 2024-25 (late anchor = 13:50 ET pick, because 2024-25 has no closing snapshots). Prices are Pinnacle no-vig. 'pts' = probability points. z-scores are clustered by date. p = one-sided in the discovery direction.

| # | Market | Candidate | Disc est (z, n) | Holdout est (z) | p | 2024-25 est (z) | p | Holds up? |
|---|---|---|--:|--:|--:|--:|--:|---|
| 1 | ML | S1 momentum: early move (first->11am) predicts later move (11am->close), slope | +0.030 (+0.5, 796) | -0.005 (-0.1) | 0.521 | – | – | no |
| 2 | ML | S2 move first->close predicts result beyond the close price (+ = market under-reacts) | -0.416 (-0.5, 797) | -1.168 (-0.9) | 0.189 | +0.109 (+0.2) | 0.565 | no |
| 3 | ML | S3 big movers (3+ pts): result minus close price in the move's direction, pts (+ = under-react) | -3.457 (-0.7, 118) | -6.378 (-0.8) | 0.211 | +0.729 (+0.2) | 0.577 | no |
| 4 | ML | S4 favourite wins minus close price, pts (favourite-longshot bias) | -4.073 (-2.3, 797) | -0.803 (-0.3) | 0.363 | +0.586 (+0.4) | 0.667 | no |
| 5 | ML | S4b strong favourite (62%+) wins minus close price, pts | -5.976 (-1.7, 175) | +1.025 (+0.2) | 0.596 | +0.594 (+0.3) | 0.599 | no |
| 6 | ML | S5 home wins minus close price, pts | -1.310 (-0.8, 797) | -1.369 (-0.6) | 0.274 | +2.654 (+1.9) | 0.970 | no |
| 7 | PL | P1 favourite -1.5 covers minus close price, pts | -5.418 (-3.5, 808) | -0.183 (-0.1) | 0.475 | +2.343 (+1.7) | 0.952 | no |
| 8 | PL | P2 strong favourite (62%+) -1.5 covers minus close price, pts | -5.737 (-1.5, 175) | +1.987 (+0.4) | 0.673 | -1.212 (-0.5) | 0.313 | no |
| 9 | PL | P3 favourite -1.5 drift first->close, pts | +0.152 (+2.4, 763) | +0.367 (+3.9) | 0.000 | +0.634 (+11.4) | 0.000 | **yes** |
| 10 | PL | P4 -1.5 move first->close predicts cover beyond the close price (+ = under-react) | -0.400 (-0.3, 763) | +2.140 (+1.6) | 0.944 | -0.298 (-0.4) | 0.359 | no |
| 11 | TOT | T-a over hits minus close price, pts | +1.521 (+0.8, 762) | -1.422 (-0.7) | 0.748 | -1.753 (-1.2) | 0.887 | no |
| 12 | TOT | T-b total move first->close (goals) predicts over beyond the close price (+ = under-react) | +0.364 (+1.0, 762) | -0.053 (-0.1) | 0.548 | -0.365 (-1.1) | 0.865 | no |
| 13 | TOT | T-c momentum: early total move predicts later total move, slope | -0.077 (-1.5, 761) | -0.011 (-0.4) | 0.351 | – | – | no |
| 14 | TOT | T-d low totals (5.5 or less): over minus close price, pts | +2.333 (+0.6, 178) | +0.010 (+0.0) | 0.499 | +1.142 (+0.5) | 0.319 | no |
| 15 | TOT | T-e high totals (6.5 or more): over minus close price, pts | +2.803 (+1.0, 255) | -0.744 (-0.2) | 0.580 | -5.975 (-2.2) | 0.985 | no |
| 16 | TOT | T-f a team on a back-to-back: over minus close price, pts | -2.412 (-0.7, 200) | -1.773 (-0.4) | 0.331 | -3.196 (-1.0) | 0.167 | no |
