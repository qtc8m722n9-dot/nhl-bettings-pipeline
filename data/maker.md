# Kalshi resting-order paper test (H20)

Updated 2026-12-06 20:34 UTC. Bid = Pinnacle fair at the lock minus 1 cent; filled only if the market traded or was offered strictly through the bid before the start. ROI on 1 unit per bet.

| Market | Market sides | Fill rate | Fills: ROI at maker cost | Fills: avg CLV vs close, pts | Fills: fair drift lock->close, pts | Not filled: fair drift, pts | All sides bought at the ask (taker): ROI |
|---|--:|--:|--:|--:|--:|--:|--:|
| All | 10,344 | 20% | -7.1% | +0.3 | -0.7 | +0.2 | -5.4% |
| ml | 972 | 18% | -20.0% | -0.9 | -1.9 | +0.4 | -5.1% |
| p1_total | 486 | 36% | -9.0% | +0.6 | -0.5 | +0.3 | -5.3% |
| player_points | 7,876 | 20% | -5.4% | +0.5 | -0.6 | +0.1 | -5.7% |
| spread | 524 | 17% | -6.4% | -0.2 | -1.1 | +0.2 | -4.4% |
| total | 486 | 21% | -7.3% | -0.4 | -1.4 | +0.4 | -3.8% |

Reading it: a negative 'fills: fair drift' means our bids mostly fill when the price is about to move against us (adverse selection). The test works if fills' CLV stays positive after that. Verdict at 300 fills (H20).
