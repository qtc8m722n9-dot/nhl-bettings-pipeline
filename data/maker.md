# Kalshi resting-order paper test (H20)

Updated 2026-12-02 13:55 UTC. Bid = Pinnacle fair at the lock minus 1 cent; filled only if the market traded or was offered strictly through the bid before the start. ROI on 1 unit per bet.

| Market | Market sides | Fill rate | Fills: ROI at maker cost | Fills: avg CLV vs close, pts | Fills: fair drift lock->close, pts | Not filled: fair drift, pts | All sides bought at the ask (taker): ROI |
|---|--:|--:|--:|--:|--:|--:|--:|
| All | 9,280 | 21% | -7.5% | +0.3 | -0.7 | +0.2 | -5.6% |
| ml | 872 | 18% | -19.4% | -1.0 | -1.9 | +0.4 | -4.5% |
| p1_total | 436 | 36% | -7.6% | +0.5 | -0.5 | +0.3 | -5.3% |
| player_points | 7,066 | 20% | -6.3% | +0.5 | -0.6 | +0.1 | -5.9% |
| spread | 470 | 18% | -2.6% | -0.2 | -1.1 | +0.2 | -5.0% |
| total | 436 | 20% | -10.3% | -0.5 | -1.5 | +0.4 | -3.8% |

Reading it: a negative 'fills: fair drift' means our bids mostly fill when the price is about to move against us (adverse selection). The test works if fills' CLV stays positive after that. Verdict at 300 fills (H20).
