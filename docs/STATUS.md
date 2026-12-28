# Status and next steps (read this first in a new session)

Last updated: 2026-12-28. Paper bets only. Owner: Evan (Montreal, Quebec).

## 2026-12-09: old models retired (Evan's decision) - READ FIRST
- **No method makes picks any more** (B0, C1, M1-M9, T1-T2): `methods.ALL_RETIRED = True`. None showed an edge. Set it to False to resume.
- **All collected data is kept.** Nothing in `data/` was deleted. The timing / four-season study lives on branch `research/timing` (do not delete it: its `data/timing/` and odds cache are not on main).
- Still running, for future pattern checks: daily data pull, odds snapshot + candidate lines, results, shadow board, H1 (`data/hypotheses.md`).
  The separate sportsbook SOG candidates built by M6 are no longer added; raw odds in `data/odds/` still hold those prices.
- Stopped: method picks, pre-game closing snapshots (`closing.yml` schedule), `diagnostics`, `maker`. The weekly flaw review scheduled task is still ON (Evan to decide): nothing left for it to review.
- Sections below this one describe the old methods and are history.

### Next idea (planned, not built; paper only): three-winner favourite parlays
Rules: (1) favourite with >= 58% no-vig win chance; (2) skip if it played last night and the opponent did not; (3) skip if it starts a backup against a starter;
(4) pay no more than ~2 points above fair. Close calls: better penalty edge (draws minus takes, vs the opponent's). Rank by win chance.
6+ qualify: two exclusive 3-leg parlays (ranks 1,4,6 and 2,3,5). 3-5: one parlay of the top three. Fewer: no bet.
Evidence (2022-26, Pinnacle 13:50 ET price + 1.67 pts Kalshi cost): every leg costs ~2.5%, so two 3-leg parlays have about -7.5% expected return;
at least one hits ~46% of nights (403 nights with 6+ games). Skip rules: favourites they remove won 59% vs 65% priced (n 356, >= 58%), found in the same data
(goalies only 2024-26), NOT confirmed on fresh games. Streaks, head-to-head, injuries, PP vs PK, shots: nothing beyond the odds (18 factors, none passes
a multiple-testing correction; penalty edge is closest, p 0.009).

## What runs by itself (GitHub Actions)
| Workflow | When (ET) | Does |
|---|---|---|
| Daily data pull | 9:30 AM, 12:30 PM | schedule, standings, MoneyPuck, DailyFaceoff goalies, ESPN injuries |
| Pick lock | weekdays 12:50 PM, weekends 10:30 AM | odds snapshot + every method's picks -> `data/picks/<date>.csv` |
| Closing prices | ~28 min before each start slot | live closes (often late/skipped by GitHub; backfilled next morning) |
| Grade & scoreboard | 7:17 AM (+ 11:17 AM retry) | exact closes (Kalshi candles + Odds API archive), grades, `data/scoreboard.md`, `data/shadow/`, `data/diagnostics.md`, `data/hypotheses.md` |
| Backtest (manual) | on demand | `nhlpipe/backtest/cli.py` tasks; every pull cached in `data/backtest/` |
| Weekly flaw review | Mondays 3:37 PM (Claude scheduled task) | reads diagnostics, tests suspected flaws, fixes bugs, reports to Evan |

## Methods (live)
- B0 random, C1 chalk: baselines.
- M1 sharp price: venue price vs power-de-vigged Pinnacle/consensus. Multi-snapshot test (Dec 2025 pilot): no extra bets; not worth more credits.
- M2 goalie news: games with a backup starter, using M3 v2. "Back the backup" tested on all of 2025-26: +0.8 pts vs close (95% -1.8, +3.4) = no edge; rule unchanged.
- M3 v2 xG game model: goalie-pull/empty-net phase (fit 2023-24, better on 2024-25 out of sample) + blend with fair price per market (`data/backtest/m3eng/blend.json`): moneyline and +/-1.5 only; no totals (model weight negative).
- M4: retired 2026-11-04 (replaced by M6).
- M5 pick'em entries: Underdog only, picks from different games, payout = product of pick payouts.
- Bullseye (research component, not a betting method; `nhlpipe/bullseye.py`, `data/bullseye/report.md`): game-winner model on 12 factors (xG strength, finishing, goalie, home, rest/b2b/3-in-4, travel, lineup). Public-model quality (log loss 0.660 on 2024-25 OOS) but no edge on Pinnacle alone in 2025-26 (blend weight 0.20, CI includes 0). Leads: away back-to-back under-priced (home 60.6% vs Pinnacle 56.3%, n=254), market leans on goals over xG.
- M6 shots model v2 (`nhlpipe/shots2/`): NB GLM on role/usage/opponent/schedule features, frozen params `data/shots2/model_v2.json`, blended with Pinnacle; edge 3-12%, up to 3 players/game. `M6_shots_v2` = sportsbook prices (paper benchmark only, not usable from Quebec), `M6_shots_v2_pickem` = Underdog.

## Pricing facts (verified)
- Underdog: 3.5x standard 2-pick since 2026-02-20 -> 1.871 per standard pick x the API's per-pick `multiplier` (Evan confirmed 1.87x in the app, 2026-11-03). Alternate markets pulled for non-standard picks.
- PrizePicks: left Canada 2026-04-03; paper only, 3x 2-pick; demons/goblins skipped. Goblins = The Odds API `*_alternate` markets at -137 (Over only, line below the standard projection). Until 2026-11-09 they slipped into candidates as standard 3x picks: every M1 bet to date (and some B0/M4/M6-pickem picks) was a goblin, so M1's +8 pt CLV was a pricing artifact. Fixed in `candidates.pickem`; past goblin picks graded void (`grade.pp_goblins`).
- Kalshi: taker fee 0.07*C*p*(1-p) rounded up per order (maker 0.0175); never voids (DNP/postponed settle at fair price). Evan says Kalshi works for him from Quebec.
- Odds API: 100,000 credits/month (reset ~1 month after the 2026-10-31 upgrade). ~82k left on 2026-11-03. Live use ~4k/month + shadow closes ~15-20k/month.

## Key results so far
- 2025-26 backtest (`data/backtest/report.md`): no original method beat Pinnacle's close; M1 8 bets all +CLV.
- Shots v2 backtest (`data/shots2/report.md`): beats old M4 and slightly beats Pinnacle on log loss; encompassing weight on model 0.65 (0.50-0.80); bets +3% ROI, CI includes 0.
- Live grades independently verified vs ESPN box scores and Kalshi settlements (10-30, 10-31).

## Weekly flaw review 2026-11-09
- Bug: PrizePicks goblins priced as standard picks (above). All graded slates + shadow board regraded.
- Bug: 'Yegor' vs NHL 'Egor' Chinakhov not matched (first-name variants in `names.first_key`).
- Bug: two skaters with the same name in one game (VAN's Elias Petterssons; CAR/NYI Sebastian Aho) overwrote each other in `results`; now keyed by sweater number, bare-name bets on them graded 'error' (ambiguous). Results for 10-31, 11-03, 11-05, 11-07 refetched.

## Weekly flaw review 2026-11-16
- Bug: M6 paired a prop on a same-name skater (VAN's Elias Petterssons) with BOTH projections and kept the bigger edge (the 11-13 "Pettersson Under 1.5", edge 11.8%). `shots2/live.picks` now skips same-name skaters in a game; replaying 11-13 removes only that pick.
- No other grading/pricing bugs found. Live M6 projections are identical to a full-history rebuild (max diff 0.4%), so no live leak or pipeline drift. H1 control (home teams 39% vs 54% fair) checked against box scores: real (away teams went 12-2 on 11-14).
- Finding: for every method, closing drift (close minus pick-time fair) is ~0, so CLV = pick-time fair minus price paid: it measures price shopping, not the model. For SOG props the Pinnacle close is no sharper than the pick-time price (live LL 0.6863 vs 0.6860; backtest 0.6823 vs 0.6820), so CLV can't judge M6.
- Finding: on 1,168 live Pinnacle SOG lines (11-03..11-15) the M6 blend is slightly worse than Pinnacle (LL 0.6874 vs 0.6860); raw model worse on 11 of 13 days; outcome slope on (blend - Pinnacle) 0.05 (95% -0.45, 0.69; 1.0 = blend right). Model under-projects shots for lined players (2.18 vs 2.27). Backtest Oct 2025 was also the model's weakest month. Proposed (not adopted): judge M6 on blend-vs-Pinnacle log loss on the shadow board, not CLV.

## Pattern scan 2026-11-17 (`nhlpipe/patterns/`, report `data/patterns/report.md`)
- Observed vs expected (Pinnacle no-vig at pick time) on 1,326 games, 17k SOG lines, 20k points lines; discovery Oct-Jan 2025-26, untouched holdout Feb-Apr 2026, live 2026-27. 712 discovery tests, 0 survive BH (q 0.10); z-scores look like noise overall (KS p 0.84). No API credits used; leak spot checks passed.
- Evan's under rule (both D top third + both goalies GSAx >= 0, pre-specified): 67 games 2025-26, under 50.7% vs 50.1% priced, close didn't move -> no edge. Game totals: nothing.
- Held up out of sample: the shots model's disagreement with Pinnacle (trend z +3.6 discovery, +5.2 holdout) but only from December on (Oct/Nov z 0.7/1.5; live Nov 0.2). M6's flat November fits this.
- Consistent but too small to beat the margin: defencemen points Over 0.5 hit 2.6-4.7 pts above Pinnacle in all three samples; best US book still -2% ROI. Candidate for Kalshi resting (maker) orders.

## Hypotheses H2-H5 (pre-registered 2026-11-17, `docs/hypotheses_2026-11-17.md`; results `data/patterns/hypotheses_h2_h5.md`)
- H2 rink scorer effect on SOG props: does not pass (holdout z 0.01); rink-adjusting M6 doesn't help. Factors range ~0.94 (CHI) to ~1.05 (COL).
- H3 morning line promotions: DailyFaceoff line combos now saved every pull (`nhlpipe/lines.py` -> `data/raw/<date>/df_lines.csv`, verified 32 teams 2026-11-17). First look at 150 promoted lines.
- H4 fav -1.5 + over: does not pass (holdout +0.9 pts, p 0.32). Lead only (not pre-registered): strong favourites (60%+) +2.7 to +4.0 pts. Kalshi pair costs ~1.6 pts above fair -> -9% ROI.
- H5 Kalshi popular-team premium (interim, 38 markets): none; Kalshi mid sits within ~0.1 pt of Pinnacle for every team. The cost of Kalshi is the ~2 pt spread + fee, not bias.

## Follow-ups 2026-11-17 (research report `reports/NHL market inefficiencies for props.md`)
- Raw shot-volume versions of the rink idea (arenas/teams with most shots, opponent shots allowed): nothing (`data/patterns/rink_volume.md`).
- Strong-favourite -1.5 + over lead: dropped (`data/patterns/lead_fav_over.md`). Fixed-line correlation is a lurking variable (scoring environment) that moving totals remove; Kalshi pair ROI -5% to -13%.
- H7 (dog coach pull aggressiveness -> fav -1.5): fails (discovery wrong sign; holdout z +1.9). H8 (PP role change -> points overs): fails (SOG secondary holdout z +2.4). H9 (shooting-luck regression, points): passes narrowly (holdout z -1.74, p 0.041; discovery -0.81; live +0.66) -> watch, not a bet. Results `data/patterns/hypotheses_h7_h9.md`.

## H10-H18 on a fresh season (2026-11-18; `data/patterns/hypotheses_h10_h18.md`)
- Bought 2024-25 Pinnacle SOG props + game lines at pick time: 16,050 credits (57,603 left after). Cached in data/backtest/odds.
- None of the 9 pass (BH q 0.10). Closest: stars on heavy favourites -> SOG under (z -1.42 fresh, -0.64, -0.98).
- Shots model on 2024-25 (refit on 2022-24 only): alone slightly worse than Pinnacle (LL 0.6818 vs 0.6814) but adds information on top of it (trend z +5.3). No "December" effect in 2024-25 (Dec z 0.0, Oct/Nov ~2) -> the season-phase story from 2025-26 was noise.
- Exploratory lead (cut chosen after registration): model says UNDER by 5+ pts on players with < 20 games: +8.2 pts (z 5.3) 2024-25, +5.3 (z 2.5) 2025-26, -0.5 live (n 184).

## Weekly flaw review 2026-11-23
- Bug (ops): weekday pick lock runs ~1:35-1:45 PM ET (cron 12:50 + GitHub delay), so weekday 1 PM games are already live and drop out (Fri 11-27: 3 of 15 games; Mon 11-30: OTT@NSH). Fix: extra weekday lock at 10:30 AM EST that only goes ahead when a game starts before 2:30 PM ET (`nhlpipe/lock_gate.py`, `picks.yml`); a later run on an already-locked day stops before pulling odds. Betting rules unchanged.
- Grading re-checked for every graded slate: all 495 settled player props and 135 game-market singles agree with the box-score detail; win payouts = stake x (1/cost - 1). No pricing or settlement bugs found. 11-20 had no NHL games (not a data gap).
- H20 (Kalshi resting orders): 1,480 fills > 300, so the verdict is due. By its registered rule it passes (fills' CLV +0.32 pts, 95% +0.23/+0.40; ROI -7.5% vs -12.8% buying the same sides at the ask) but fills still lose money (ROI 95% -12.3%/-1.3%): filled sides hit 4.2 pts below Pinnacle's close (n 1,480), unfilled sides +1.2. Adverse selection that the Pinnacle close doesn't see; CLV is the wrong yardstick here.
- M6 blend vs Pinnacle on the shadow board (1,818 SOG lines, 11-03..11-22): LL 0.6871 vs 0.6861; outcome slope on (blend - Pinnacle) 0.21 (95% -0.51, 0.94). Still no evidence the model adds to Pinnacle live. M6 pick'em 26% hit in the 50-60% band (23 bets) checked: sides/lines/settlement correct, CLV ~-1, looks like variance.
- M7 (H19) will almost stop firing: most regulars pass 20 games this season by late November (2 picks on 11-23); 300 picks is out of reach this season.
- M1 has had 0 bets since the goblin fix (11-09): no Kalshi/Underdog price is 4+ pts under Pinnacle fair (best 1.3-5.6 pts, almost all sportsbook SOG rows M1 doesn't bet).

## Weekly flaw review 2026-11-30
- Bug (grading): a player missing from the box score was graded 'error' instead of void/'fair' when the roster check missed him: (a) `_on_roster` ignored first-name variants (Odds API 'Yegor' vs NHL 'Egor' Chinakhov); (b) a player sent down or traded after the game is not on the current roster (Ben Jones, CGY). Fix: `grade._on_roster` matches with `first_key` and also accepts anyone who dressed for either team in cached results from the 45 days before. Regraded 11-25 (T2 ticket now a win, +8.33 u) and 11-27 (M8 Ben Jones -> Kalshi fair, -0.13 u); 34 shadow rows on 11 dates changed error -> void/graded.
- Bug (scoreboard): beat_close counted a Kalshi CLV of +3e-17 (mid = price) as beating the close (7 rows: M8 2, M9 3, C1 2). Tolerance `CLV_EPS` added; rows fixed in place.
- All 877 player-prop legs graded 11-23..11-29 (singles + parlay/ticket legs) re-checked against their box-score detail: 0 mismatches. Early weekday lock worked (11-27 all 15 games; 11-30 OTT@NSH included).
- M6 on the shadow board (3,004 Pinnacle/consensus SOG overs, 10-30..11-29): blend LL 0.6896 vs fair 0.6816; weight on (blend - fair) +0.05 (95% -0.23, +0.33), so the blend (model weight 0.65) over-trusts the model; live says ~0. The blend also sits 2.3 pts under fair on overs while overs hit only 0.5 under fair (model under-projects shots; backtest Feb-Apr showed the same). Removing the bias with a rolling offset (prior days only) does not help (LL 0.6880 vs 0.6807). Proposal for Evan: cut M6's blend weight on the model or retire M6 as a bet and keep it only as an input to the combined model.
- M3 on the shadow board (per game, home row): ML LL 0.6684 vs fair 0.6663 (n 215), puck line 0.6181 vs 0.6150 (n 140, weight on model -2.1, 95% -5.9/+1.7). No evidence M3 adds to Pinnacle live.
- M8/M9 (H21) still short of 300 legs (130 / 61). M8 hits at its price (13.1% vs 13.0% breakeven) while stating 17.5%: selection on edge, no real edge so far. Odds API: ~37.8k credits left; none used.

## Weekly flaw review 2026-12-07
- Ops: GitHub's scheduled runs fell 5-8 h behind from 12-01 (weekday lock at 7:16 PM on 12-04, weekend locks at 5:28 PM on 12-05/12-06; no lock at all on 12-01 (9 games); nothing at all by 3:40 PM ET on 12-07). Games lost to late locks: 12-01 all 9, 12-05 5 of 12, 12-06 1 of 6. Needs an external trigger (Evan's decision); the review's own workflow dispatch was blocked.
- Bug (leak): with a late lock, pick'em props (B0/M5/tickets) and M6/M7 SOG props were priced off live in-game lines for games already started (only Kalshi game markets were filtered by the slate; `shots2.live` got an already-filtered slate, so its "started" set was always empty). Hit 12-04 SJS@NYI (B0 1, M6 1, M7 3) and 12-06 NSH@STL (B0 1). Fix: `run_picks.pregame_odds` drops odds rows whose game started (commence <= snapshot) or isn't on the pre-game slate; `shots2.live` keeps only FUT/PRE games; `grade.inplay_games` voids legs on games in play at the lock (no CLV) and `shadow` drops them. 12-04 regraded (5 singles -> void), shadow 12-04 lost 202 in-play rows. Replaying 12-04 M6/M7 changes nothing else.
- Settlement re-check 11-30..12-05: 149 player props + 34 game singles agree with the box scores; payouts correct. No pricing bugs.
- M3 blend (proposal, not adopted): the spread blend (a 0.97 on fair + b 0.27 on model, sum 1.24) pushes every -1.5 price below fair. Live shadow board (258 -1.5 lines, 10-30..12-05): fair 36.2%, raw M3 36.4%, blend 33.0%, hit 36.8%. It learned 2025-26's "favourites under-cover" (-3.0 pts), which reversed in 2022-25 (G2 pooled +1.2, research/timing). 61 of 81 M3 bets and 27 of 34 M2 bets are the dog side; CLV -1.3. Weight on (model - fair) live: spread -1.9 (95% -4.4/+0.6), ML -0.03.
- M6 blend vs Pinnacle (2,914 Pinnacle SOG overs): LL 0.6814 vs 0.6808; since 11-30 0.6778 vs 0.6782 (n 424). Still no evidence it adds.
- M6 pick'em 50-60% band: 11 of 34 vs Pinnacle close 50.2% (z ~ -2.1, a post-hoc slice); CLV -1.0, no pricing fault found -> variance plus Underdog's margin.
- Odds API: 50,364 credits left (12-06); research/timing used ~47k on 12-02. None used this review.

## Weekly flaw review 2026-12-14
- No picks since 12-08 (all methods retired 12-09), so nothing to grade or slice; scoreboard/diagnostics frozen at 12-08 by design. No Odds API credits used (48,104 left on 12-14).
- Ops (getting worse): GitHub creates scheduled runs 14-17 h late (data pull cron 14:30 UTC created ~05:00-09:00 UTC next day). Pulls and odds snapshots now land ~0:15-3:45 AM ET on game day. Effects: 12-09 never pulled (no slate, odds, results, shadow); 12-07 slate pulled during games, no odds; Pinnacle props mostly not posted overnight, so shadow-board rows with a fair price fell from ~56% (12-05) to 8-14% (12-08..12-13); Underdog/PrizePicks points have none, Underdog SOG 18-35% (was ~95%). H1 unaffected except lost days (Kalshi ML fair still 100%).
- A manual `workflow_dispatch` of pull.yml (12-14 20:39 UTC) started at once, so an external trigger that dispatches pull/picks at the intended times would fix this. Evan's decision.

## Weekly flaw review 2026-12-21
- Still no picks (all methods retired); scoreboard/diagnostics frozen at 12-08. Nothing to slice; no method beats the close (season avg fair CLV negative for every single-bet method).
- Bug (data, fixed): on 12-15 Kalshi returned 0 open markets with no error and the status file just said `kalshi_markets: 0`, so the shadow board had no game markets that day and H1 lost all 11 games. `pull_odds` now retries once after 60 s when Kalshi is empty on a game day and writes `kalshi: EMPTY ...` (or the error) in status.json. Kalshi isn't reachable from the review sandbox, so 12-15 was not backfilled.
- Ops: GitHub schedule lag eased from 14-17 h to ~4-5 h (pulls ~1:45-2:15 PM ET, locks 2:15-4:30 PM ET; 12-16 still ran at 3 AM). Games already started at the snapshot and lost: 12-18 1, 12-19 2, 12-20 2. Shadow SOG fair coverage back to 84-93% from 12-17 (8-21% the week before). An external dispatch trigger would still fix it (Evan's decision).
- H1 (interim): 34 away-b2b games, home +4.0 pts vs fair (95% -11 to +19); control -6.1. Far from the ~400 needed. Odds API 45,615 credits left (12-20); none used this review.

## Weekly flaw review 2026-12-28
- Still no picks (all methods retired); scoreboard/diagnostics frozen at 12-08. Season avg CLV is negative for every single-bet method, so no method beats the close; nothing new to slice.
- Bug (ops, fixed): on no-game days (12-23..12-25 holiday break; standings GP confirm no games) `pull_daily` writes no slate and the later pick lock crashed reading it (3 red "Pick lock" runs). `run_picks` now exits cleanly when there is no slate. No data lost.
- Ops: GitHub lag ~4-5 h but no games lost 12-22..12-27 (every snapshot before first puck; Kalshi ok). 12-28 had no runs by 3:40 PM ET. Shadow board and H1 normal (H1 39 games, +6.4 pts, CI -8 to +20; far from ~400).
- Favourite-parlay idea (not built), skip rules on fresh 2026-27 games (shadow board, 10-31..12-26, no credits): favourites >= 58%: 176, won 61.4% vs 64.6% priced. Kept 147: -3.7 pts; skipped 29: -0.9 pts (b2b 6: -28.6; backup goalie 24: +7.7). The skip rules are not confirmed on fresh games (small n, backup rule points the wrong way). Script logic: hypotheses.build + run_picks.backup_games definition.
- Odds API 43,335 credits left (12-27); none used this review.

## Next steps (in order)
1. Let the shadow board accumulate (every priced line graded nightly from 2026-11-04).
2. Build the combined model: inputs = fair price, M3 raw/blend, M6 mu/probability, sog_prob, backup-goalie flag, venue, market, line moves; train on shadow board + 2025-26 backtest tables (`data/shots2/lines.csv`, `data/backtest/m3eng/blend_rows.csv`); judge strictly out of sample vs the strongest single method on CLV and log loss. Add Bullseye inputs (prob, a_b2b, ev_xgd, fin; rebuildable from cached data via `bullseye_bt`). Away-b2b hypothesis H1 pre-registered 2026-11-05 (Evan approved; spec in `nhlpipe/hypotheses.py`, graded nightly into `data/hypotheses.md`, games from the 2026-11-05 slate on). 2026-12-31 is an interim look; a verdict needs ~400 games. Review 2026-12-31.
3. M3 totals bias - DONE 2026-11-03 (`data/backtest/m3eng/totals_report.md`): gap 0.27 goals/game = pull scale ~0.13 (PULL_SCALE 0.93 does not preserve the mean as intended) + goalie term ~0.06 + 2025-26 scoring above to-date average ~0.09. Fixing it gives no totals edge (blend weight on M3 still negative) -> no-totals rule stays. Mean-preserving scale adopted 2026-11-05 (Evan approved), live from the 2026-11-06 slate: `models.simulate` now solves the scale per game (`models.mean_scale`); `PULL_SCALE` kept only to reproduce older backtests (`simulate(..., scale=PULL_SCALE)`). Blend weights in `blend.json` were fit on the old scale; the report shows puck line/OT log loss moves < 0.001, so they were not refit.
4. Kalshi: paper-test resting limit orders at fair value (fill rate + CLV on filled orders only).
5. Keep weekly flaw reviews; never change pre-registered rules without Evan's approval.
