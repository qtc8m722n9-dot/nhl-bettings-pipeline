# Pre-registered hypotheses

Specs live in `nhlpipe/hypotheses.py` and were written before any game they are judged on. Edge = actual home win rate minus the pick-time fair price, in points; CI = 95% bootstrap.

## H1: away team on a back-to-back (registered 2026-11-05)

Home side vs fair price when only the away team played yesterday. Interim look 2026-12-31; a verdict needs ~400 games.

| Group | Games | Home win | Fair | Edge, pts | 95% CI | Close move, pts (n) | Kalshi ROI (n) |
|---|--:|--:|--:|--:|--:|--:|--:|
| Only away on b2b (H1) | 39 | 66.7% | 60.3% | +6.4 | -8.2 to +20.3 | +0.3 (37) | +7.7% (39) |
| Neither on b2b (control) | 234 | 47.9% | 53.4% | -5.6 | -11.9 to +1.1 | -0.2 (232) | -12.9% (234) |

Games with a fair moneyline since 2026-11-05: 308; dates 2026-11-05 – 2026-12-22.
