# Kalshi resting-order paper test (H20)

Updated 2026-12-03 18:11 UTC. Bid = Pinnacle fair at the lock minus 1 cent; filled only if the market traded or was offered strictly through the bid before the start. ROI on 1 unit per bet.

| Market | Market sides | Fill rate | Fills: ROI at maker cost | Fills: avg CLV vs close, pts | Fills: fair drift lock->close, pts | Not filled: fair drift, pts | All sides bought at the ask (taker): ROI |
|---|--:|--:|--:|--:|--:|--:|--:|
| All | 9,372 | 21% | -7.2% | +0.3 | -0.7 | +0.2 | -5.6% |
| ml | 884 | 18% | -18.0% | -1.0 | -2.0 | +0.4 | -4.4% |
| p1_total | 442 | 36% | -8.8% | +0.5 | -0.5 | +0.3 | -5.3% |
| player_points | 7,128 | 21% | -6.2% | +0.5 | -0.6 | +0.1 | -5.8% |
| spread | 476 | 18% | -2.0% | -0.2 | -1.1 | +0.2 | -5.3% |
| total | 442 | 20% | -7.3% | -0.4 | -1.5 | +0.4 | -3.8% |

Reading it: a negative 'fills: fair drift' means our bids mostly fill when the price is about to move against us (adverse selection). The test works if fills' CLV stays positive after that. Verdict at 300 fills (H20).
