# Pre-registered hypotheses

Specs live in `nhlpipe/hypotheses.py` and were written before any game they are judged on. Edge = actual home win rate minus the pick-time fair price, in points; CI = 95% bootstrap.

## H1: away team on a back-to-back (registered 2026-11-05)

Home side vs fair price when only the away team played yesterday. Interim look 2026-12-31; a verdict needs ~400 games.

| Group | Games | Home win | Fair | Edge, pts | 95% CI | Close move, pts (n) | Kalshi ROI (n) |
|---|--:|--:|--:|--:|--:|--:|--:|
| Only away on b2b (H1) | 36 | 66.7% | 60.4% | +6.3 | -9.1 to +20.8 | +0.3 (34) | +6.6% (36) |
| Neither on b2b (control) | 224 | 47.8% | 53.5% | -5.8 | -12.3 to +0.5 | -0.2 (222) | -14.2% (224) |

Games with a fair moneyline since 2026-11-05: 293; dates 2026-11-05 – 2026-12-20.
