# Pre-registered hypotheses

Specs live in `nhlpipe/hypotheses.py` and were written before any game they are judged on. Edge = actual home win rate minus the pick-time fair price, in points; CI = 95% bootstrap.

## H1: away team on a back-to-back (registered 2026-11-05)

Home side vs fair price when only the away team played yesterday. Interim look 2026-12-31; a verdict needs ~400 games.

| Group | Games | Home win | Fair | Edge, pts | 95% CI | Close move, pts (n) | Kalshi ROI (n) |
|---|--:|--:|--:|--:|--:|--:|--:|
| Only away on b2b (H1) | 30 | 63.3% | 60.9% | +2.4 | -14.6 to +18.1 | +0.5 (28) | +0.7% (30) |
| Neither on b2b (control) | 197 | 46.2% | 53.2% | -7.0 | -13.6 to +0.1 | -0.2 (195) | -17.0% (197) |

Games with a fair moneyline since 2026-11-05: 255; dates 2026-11-05 – 2026-12-13.
