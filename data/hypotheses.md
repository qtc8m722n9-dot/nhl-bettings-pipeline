# Pre-registered hypotheses

Specs live in `nhlpipe/hypotheses.py` and were written before any game they are judged on. Edge = actual home win rate minus the pick-time fair price, in points; CI = 95% bootstrap.

## H1: away team on a back-to-back (registered 2026-11-05)

Home side vs fair price when only the away team played yesterday. Interim look 2026-12-31; a verdict needs ~400 games.

| Group | Games | Home win | Fair | Edge, pts | 95% CI | Close move, pts (n) | Kalshi ROI (n) |
|---|--:|--:|--:|--:|--:|--:|--:|
| Only away on b2b (H1) | 24 | 54.2% | 59.4% | -5.2 | -24.5 to +14.1 | +0.4 (24) | -11.5% (24) |
| Neither on b2b (control) | 165 | 45.5% | 53.3% | -7.8 | -15.1 to -0.8 | -0.2 (165) | -18.1% (165) |

Games with a fair moneyline since 2026-11-05: 213; dates 2026-11-05 – 2026-12-06.
