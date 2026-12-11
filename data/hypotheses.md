# Pre-registered hypotheses

Specs live in `nhlpipe/hypotheses.py` and were written before any game they are judged on. Edge = actual home win rate minus the pick-time fair price, in points; CI = 95% bootstrap.

## H1: away team on a back-to-back (registered 2026-11-05)

Home side vs fair price when only the away team played yesterday. Interim look 2026-12-31; a verdict needs ~400 games.

| Group | Games | Home win | Fair | Edge, pts | 95% CI | Close move, pts (n) | Kalshi ROI (n) |
|---|--:|--:|--:|--:|--:|--:|--:|
| Only away on b2b (H1) | 26 | 57.7% | 59.6% | -1.9 | -20.3 to +16.6 | +0.6 (26) | -5.8% (26) |
| Neither on b2b (control) | 184 | 46.7% | 53.4% | -6.6 | -13.5 to +0.3 | -0.1 (184) | -16.1% (184) |

Games with a fair moneyline since 2026-11-05: 234; dates 2026-11-05 – 2026-12-10.
