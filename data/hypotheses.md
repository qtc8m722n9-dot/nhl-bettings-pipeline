# Pre-registered hypotheses

Specs live in `nhlpipe/hypotheses.py` and were written before any game they are judged on. Edge = actual home win rate minus the pick-time fair price, in points; CI = 95% bootstrap.

## H1: away team on a back-to-back (registered 2026-11-05)

Home side vs fair price when only the away team played yesterday. Interim look 2026-12-31; a verdict needs ~400 games.

| Group | Games | Home win | Fair | Edge, pts | 95% CI | Close move, pts (n) | Kalshi ROI (n) |
|---|--:|--:|--:|--:|--:|--:|--:|
| Only away on b2b (H1) | 43 | 65.1% | 59.0% | +6.1 | -7.7 to +19.5 | +0.4 (41) | +5.6% (43) |
| Neither on b2b (control) | 255 | 50.2% | 53.4% | -3.2 | -9.4 to +2.8 | -0.2 (253) | -8.4% (255) |

Games with a fair moneyline since 2026-11-05: 338; dates 2026-11-05 – 2026-12-29.
