# Timing confirmation on 2024-25 (registered 2026-12-02, after the 2025-26 results, before any 2024-25 timing data)

2025-26 results: `data/timing/report_20252026.md`. Two primaries passed: T5 (a team starting its backup goalie
drifts down from the first price to the close) and T6b (home teams drift down from the first price to the close).
Both are re-tested once on 2024-25, a season none of the new snapshots have touched.

- Data bought: OPEN (D-1 18:00 ET) and MORN (D 08:00 ET) Pinnacle featured snapshots for every 2024-25 game date
  (~10.7k credits). No 2024-25 closing snapshots exist, so the end point is PICK (D 13:50 ET, already cached).
  In 2025-26 about two thirds of the first->close move had happened by PICK, so effects are expected ~1/3 smaller.
- Starters: NHL box scores; backup = not the team's season-to-date starts leader (same rule as T5).
- T5c: mean (PICK - first) fair of the team starting a backup < 0, one-sided p < 0.05.
- T6b-c: mean (PICK - first) home fair < 0, one-sided p < 0.05.
- Same games window as 2025-26: 2024-10-15 .. 2025-04-17, whole season (no split).
- Passing confirms a pattern in how Pinnacle moves; it is NOT a betting method (2025-26 showed the home drift is
  ~0.4-0.6 pts, far below Kalshi's fee + spread of ~2.5 pts).

# U1 Underdog picks priced below Pinnacle (registered 2026-12-02, before the 2024-25 check below was run)

Lead from the 2025-26 exploratory follow-up (`data/timing/explore_20252026.md`, not pre-registered): about 2% of
Underdog SOG/points picks sit below Pinnacle's no-vig fair price at the same line; pooled they hit 56.4% (n 296)
vs a 53.5% breakeven at 1.871x per pick.

- Fresh sample: 2024-25 Underdog + Pinnacle SOG props at pick time (already cached, no credits), outcomes from
  `data/patterns/sog2425.csv.gz`.
- Rule: Underdog SOG pick (half-point line, same line as Pinnacle) where Pinnacle power no-vig fair for that side
  > 1/1.871 = 53.45%. Payout uses today's 1.871x per standard pick times the pick's multiplier.
- Primary: hits vs breakeven (sum of 1/payout), one-sided p < 0.05 (normal approximation, clustered by game).
- Secondary: hits vs Pinnacle fair; ROI per pick; picks per night.
- Passing would justify asking Evan for a paper method (Underdog-only, edge > 0); it is not one yet.
