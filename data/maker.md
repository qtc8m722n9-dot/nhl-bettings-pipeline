# Kalshi resting-order paper test (H20)

Updated 2026-12-05 22:42 UTC. Bid = Pinnacle fair at the lock minus 1 cent; filled only if the market traded or was offered strictly through the bid before the start. ROI on 1 unit per bet.

| Market | Market sides | Fill rate | Fills: ROI at maker cost | Fills: avg CLV vs close, pts | Fills: fair drift lock->close, pts | Not filled: fair drift, pts | All sides bought at the ask (taker): ROI |
|---|--:|--:|--:|--:|--:|--:|--:|
| All | 10,034 | 20% | -7.0% | +0.3 | -0.7 | +0.2 | -5.4% |
| ml | 944 | 18% | -19.0% | -0.9 | -1.9 | +0.4 | -4.6% |
| p1_total | 472 | 36% | -7.7% | +0.6 | -0.5 | +0.3 | -5.3% |
| player_points | 7,638 | 20% | -5.7% | +0.5 | -0.6 | +0.1 | -5.7% |
| spread | 508 | 18% | -5.3% | -0.2 | -1.1 | +0.2 | -4.6% |
| total | 472 | 21% | -6.7% | -0.4 | -1.4 | +0.4 | -3.9% |

Reading it: a negative 'fills: fair drift' means our bids mostly fill when the price is about to move against us (adverse selection). The test works if fills' CLV stays positive after that. Verdict at 300 fills (H20).
