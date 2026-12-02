# Game-market price tests across three more seasons (registered 2026-12-02, before the data below is pulled)

Context: the new-pattern scan (`data/timing/scan.md`) and the re-analysis (`data/timing/robust.md`), with official finals
(shootout goal counted, as books settle), left four outcome-vs-price leads on 2025-26 (whole season, vs Pinnacle close):
favourites win less than priced, favourite -1.5 covers less than priced (= +1.5 dogs underpriced), and two totals
leads that were weak after the shootout fix. None of them is confirmed; 2024-25 had no puck-line prices.

Data to buy: one Pinnacle + books featured snapshot (h2h, spreads, totals; 30 credits) at 13:50 ET (pick time) for
every game date of 2022-23, 2023-24 and 2024-25 (~16k credits). Outcomes: NHL official finals
(`data/timing/nhl/<season>/scores.json.gz`).

Primary tests (pooled over the three seasons, clustered by date; one-sided in the 2025-26 direction):
- G1 favourite (Pinnacle no-vig >= 50% at pick) wins minus price < 0
- G2 favourite -1.5 covers minus price < 0 (the +1.5 underdog is underpriced)
- G3 over on main totals of 6.5 or more, minus price  (2025-26 sign after the fix: + in discovery, - in holdout;
  two-sided)
- G4 over when a team is on a back-to-back, minus price < 0
Passes: pooled p < 0.05 AND survives Benjamini-Hochberg q 0.10 over G1-G4 AND the same sign in at least 2 of 3 seasons.
Secondary: G2 restricted to Kalshi-priceable sides; strong favourites (62%+) for G1/G2.
A pass is a lead for a paper method on Kalshi (spreads / game winner), not a bet; Kalshi's fee and spread
(~2.5 pts) have to be beaten too.
