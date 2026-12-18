# Pre-registered hypotheses

Specs live in `nhlpipe/hypotheses.py` and were written before any game they are judged on. Edge = actual home win rate minus the pick-time fair price, in points; CI = 95% bootstrap.

## H1: away team on a back-to-back (registered 2026-11-05)

Home side vs fair price when only the away team played yesterday. Interim look 2026-12-31; a verdict needs ~400 games.

| Group | Games | Home win | Fair | Edge, pts | 95% CI | Close move, pts (n) | Kalshi ROI (n) |
|---|--:|--:|--:|--:|--:|--:|--:|
| Only away on b2b (H1) | 32 | 65.6% | 61.2% | +4.4 | -12.4 to +19.3 | +0.5 (30) | +3.8% (32) |
| Neither on b2b (control) | 212 | 47.2% | 53.6% | -6.4 | -12.9 to +0.2 | -0.2 (210) | -15.4% (212) |

Games with a fair moneyline since 2026-11-05: 272; dates 2026-11-05 – 2026-12-17.
