# Pre-registered hypotheses

Specs live in `nhlpipe/hypotheses.py` and were written before any game they are judged on. Edge = actual home win rate minus the pick-time fair price, in points; CI = 95% bootstrap.

## H1: away team on a back-to-back (registered 2026-11-05)

Home side vs fair price when only the away team played yesterday. Interim look 2026-12-31; a verdict needs ~400 games.

| Group | Games | Home win | Fair | Edge, pts | 95% CI | Close move, pts (n) | Kalshi ROI (n) |
|---|--:|--:|--:|--:|--:|--:|--:|
| Only away on b2b (H1) | 45 | 66.7% | 58.7% | +7.9 | -5.5 to +20.8 | +0.4 (41) | +9.0% (45) |
| Neither on b2b (control) | 257 | 50.2% | 53.4% | -3.2 | -9.2 to +2.6 | -0.2 (253) | -8.5% (257) |

Games with a fair moneyline since 2026-11-05: 342; dates 2026-11-05 – 2026-12-30.
