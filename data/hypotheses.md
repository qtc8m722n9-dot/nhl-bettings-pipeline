# Pre-registered hypotheses

Specs live in `nhlpipe/hypotheses.py` and were written before any game they are judged on. Edge = actual home win rate minus the pick-time fair price, in points; CI = 95% bootstrap.

## H1: away team on a back-to-back (registered 2026-11-05)

Home side vs fair price when only the away team played yesterday. Interim look 2026-12-31; a verdict needs ~400 games.

| Group | Games | Home win | Fair | Edge, pts | 95% CI | Close move, pts (n) | Kalshi ROI (n) |
|---|--:|--:|--:|--:|--:|--:|--:|
| Only away on b2b (H1) | 19 | 47.4% | 59.6% | -12.2 | -34.5 to +10.6 | +0.3 (19) | -20.3% (19) |
| Neither on b2b (control) | 146 | 44.5% | 53.5% | -9.0 | -17.0 to -1.2 | -0.2 (146) | -20.0% (146) |

Games with a fair moneyline since 2026-11-05: 187; dates 2026-11-05 – 2026-12-02.
