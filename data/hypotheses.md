# Pre-registered hypotheses

Specs live in `nhlpipe/hypotheses.py` and were written before any game they are judged on. Edge = actual home win rate minus the pick-time fair price, in points; CI = 95% bootstrap.

## H1: away team on a back-to-back (registered 2026-11-05)

Home side vs fair price when only the away team played yesterday. Interim look 2026-12-31; a verdict needs ~400 games.

| Group | Games | Home win | Fair | Edge, pts | 95% CI | Close move, pts (n) | Kalshi ROI (n) |
|---|--:|--:|--:|--:|--:|--:|--:|
| Only away on b2b (H1) | 34 | 64.7% | 60.7% | +4.0 | -11.1 to +18.8 | +0.3 (32) | +2.4% (34) |
| Neither on b2b (control) | 222 | 47.3% | 53.4% | -6.1 | -12.6 to +0.5 | -0.2 (220) | -14.8% (222) |

Games with a fair moneyline since 2026-11-05: 286; dates 2026-11-05 – 2026-12-19.
