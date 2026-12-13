# Pre-registered hypotheses

Specs live in `nhlpipe/hypotheses.py` and were written before any game they are judged on. Edge = actual home win rate minus the pick-time fair price, in points; CI = 95% bootstrap.

## H1: away team on a back-to-back (registered 2026-11-05)

Home side vs fair price when only the away team played yesterday. Interim look 2026-12-31; a verdict needs ~400 games.

| Group | Games | Home win | Fair | Edge, pts | 95% CI | Close move, pts (n) | Kalshi ROI (n) |
|---|--:|--:|--:|--:|--:|--:|--:|
| Only away on b2b (H1) | 28 | 60.7% | 60.5% | +0.3 | -17.3 to +17.9 | +0.6 (26) | -2.6% (28) |
| Neither on b2b (control) | 197 | 46.2% | 53.2% | -7.0 | -13.6 to +0.1 | -0.2 (195) | -17.0% (197) |

Games with a fair moneyline since 2026-11-05: 251; dates 2026-11-05 – 2026-12-12.
