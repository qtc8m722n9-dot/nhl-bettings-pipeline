# Pre-registered hypotheses

Specs live in `nhlpipe/hypotheses.py` and were written before any game they are judged on. Edge = actual home win rate minus the pick-time fair price, in points; CI = 95% bootstrap.

## H1: away team on a back-to-back (registered 2026-11-05)

Home side vs fair price when only the away team played yesterday. Interim look 2026-12-31; a verdict needs ~400 games.

| Group | Games | Home win | Fair | Edge, pts | 95% CI | Close move, pts (n) | Kalshi ROI (n) |
|---|--:|--:|--:|--:|--:|--:|--:|
| Only away on b2b (H1) | 23 | 52.2% | 59.5% | -7.3 | -27.1 to +12.5 | +0.3 (23) | -15.0% (23) |
| Neither on b2b (control) | 163 | 45.4% | 53.5% | -8.1 | -15.2 to -0.4 | -0.2 (163) | -18.6% (163) |

Games with a fair moneyline since 2026-11-05: 209; dates 2026-11-05 – 2026-12-05.
