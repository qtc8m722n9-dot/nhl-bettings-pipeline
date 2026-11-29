# Kalshi resting-order paper test (H20)

Updated 2026-11-29 17:01 UTC. Bid = Pinnacle fair at the lock minus 1 cent; filled only if the market traded or was offered strictly through the bid before the start. ROI on 1 unit per bet.

| Market | Market sides | Fill rate | Fills: ROI at maker cost | Fills: avg CLV vs close, pts | Fills: fair drift lock->close, pts | Not filled: fair drift, pts | All sides bought at the ask (taker): ROI |
|---|--:|--:|--:|--:|--:|--:|--:|
| All | 8,996 | 21% | -8.0% | +0.3 | -0.7 | +0.2 | -5.6% |
| ml | 840 | 18% | -21.3% | -0.9 | -1.9 | +0.4 | -4.8% |
| p1_total | 420 | 36% | -11.2% | +0.5 | -0.5 | +0.3 | -5.4% |
| player_points | 6,864 | 20% | -6.3% | +0.5 | -0.6 | +0.1 | -5.9% |
| spread | 452 | 18% | -4.5% | -0.1 | -1.1 | +0.2 | -4.6% |
| total | 420 | 19% | -9.9% | -0.5 | -1.5 | +0.3 | -3.8% |

Reading it: a negative 'fills: fair drift' means our bids mostly fill when the price is about to move against us (adverse selection). The test works if fills' CLV stays positive after that. Verdict at 300 fills (H20).
