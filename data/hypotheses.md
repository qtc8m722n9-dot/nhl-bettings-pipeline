# Pre-registered hypotheses

Specs live in `nhlpipe/hypotheses.py` and were written before any game they are judged on. Edge = actual home win rate minus the pick-time fair price, in points; CI = 95% bootstrap.

## H1: away team on a back-to-back (registered 2026-11-05)

Home side vs fair price when only the away team played yesterday. Interim look 2026-12-31; a verdict needs ~400 games.

| Group | Games | Home win | Fair | Edge, pts | 95% CI | Close move, pts (n) | Kalshi ROI (n) |
|---|--:|--:|--:|--:|--:|--:|--:|
| Only away on b2b (H1) | 20 | 50.0% | 59.7% | -9.7 | -32.2 to +12.2 | +0.3 (20) | -16.4% (20) |
| Neither on b2b (control) | 157 | 43.9% | 53.3% | -9.4 | -16.8 to -1.6 | -0.2 (157) | -20.7% (157) |

Games with a fair moneyline since 2026-11-05: 199; dates 2026-11-05 – 2026-12-03.
