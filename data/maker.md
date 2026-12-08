# Kalshi resting-order paper test (H20)

Updated 2026-12-08 02:00 UTC. Bid = Pinnacle fair at the lock minus 1 cent; filled only if the market traded or was offered strictly through the bid before the start. ROI on 1 unit per bet.

| Market | Market sides | Fill rate | Fills: ROI at maker cost | Fills: avg CLV vs close, pts | Fills: fair drift lock->close, pts | Not filled: fair drift, pts | All sides bought at the ask (taker): ROI |
|---|--:|--:|--:|--:|--:|--:|--:|
| All | 10,502 | 20% | -7.1% | +0.3 | -0.7 | +0.2 | -5.4% |
| ml | 988 | 18% | -20.0% | -0.9 | -1.9 | +0.4 | -5.1% |
| p1_total | 494 | 36% | -8.9% | +0.6 | -0.4 | +0.2 | -5.4% |
| player_points | 7,994 | 20% | -5.6% | +0.5 | -0.6 | +0.1 | -5.6% |
| spread | 532 | 17% | -4.9% | -0.1 | -1.1 | +0.2 | -4.6% |
| total | 494 | 21% | -7.2% | -0.4 | -1.4 | +0.4 | -3.9% |

Reading it: a negative 'fills: fair drift' means our bids mostly fill when the price is about to move against us (adverse selection). The test works if fills' CLV stays positive after that. Verdict at 300 fills (H20).
