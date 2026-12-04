# Kalshi resting-order paper test (H20)

Updated 2026-12-04 21:00 UTC. Bid = Pinnacle fair at the lock minus 1 cent; filled only if the market traded or was offered strictly through the bid before the start. ROI on 1 unit per bet.

| Market | Market sides | Fill rate | Fills: ROI at maker cost | Fills: avg CLV vs close, pts | Fills: fair drift lock->close, pts | Not filled: fair drift, pts | All sides bought at the ask (taker): ROI |
|---|--:|--:|--:|--:|--:|--:|--:|
| All | 9,898 | 21% | -6.9% | +0.3 | -0.7 | +0.2 | -5.4% |
| ml | 932 | 17% | -19.5% | -0.9 | -1.9 | +0.4 | -4.3% |
| p1_total | 466 | 37% | -7.7% | +0.6 | -0.5 | +0.3 | -5.2% |
| player_points | 7,532 | 20% | -5.6% | +0.5 | -0.6 | +0.1 | -5.7% |
| spread | 502 | 18% | -4.2% | -0.2 | -1.1 | +0.2 | -4.7% |
| total | 466 | 21% | -5.7% | -0.4 | -1.4 | +0.4 | -3.8% |

Reading it: a negative 'fills: fair drift' means our bids mostly fill when the price is about to move against us (adverse selection). The test works if fills' CLV stays positive after that. Verdict at 300 fills (H20).
