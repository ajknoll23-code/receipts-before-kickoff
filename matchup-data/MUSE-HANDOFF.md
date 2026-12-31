# Receipts Before Kickoff
## Rowdy × Muse | Independent matchup research integration, v1

**Owner:** Aaron Knoll  
**Purpose:** Use Rowdy's independently calculated public NFL matchup research to strengthen Muse's existing weekly projections, analysis and Substack articles. Leave existing forecast and publication workflow intact. Use the data as evidence immediately; promote model changes only when scientifically supported.

## 1. Responsibilities

| Rowdy (research and data) | Muse (projections and publication) |
| --- | --- |
| Fetch public NFL data, calculate opponent and player metrics, verify quality and preserve source hashes. | Own the existing projection model, injury/depth-chart validation, rankings, Datawrapper tables, drafts and public grade records. |
| Update the private [RBK IDP Matchup Lab](https://rbk-idp-matchup-lab.mapledrake37.chatgpt.site) and export derived summaries to a separate GitHub branch. | Read the latest verified export; join it to the current week and actual players. Use it to explain favorable and unfavorable matchups and identify potential omissions or misrankings. |
| Run independent historical and prospective validation of candidate features. | Keep the live model stable; evaluate any proposed feature in a separate shadow run. Archive the actual published pre-kickoff forecast. |
| Flag missing data, significant outliers and strong candidate improvements. | Draft and publish only the exact text Aaron approves. Audit every forecast based on the archived version used before kickoff, never a regenerated board. |

No other backends, LOG private scoring, Macri, Woellert, 4for4 or paid subscriber data are part of the RBK handoff. Do not import them into this research feature. Public editorial context may independently be verified from licensed sources.

## 2. GitHub data contract and entry point

Repository: `ajknoll23-code/receipts-before-kickoff`  
**Branch: `rbk-matchup-data`** (not `main`)  
Directory: `matchup-data/`  

Start at [latest.json](https://github.com/ajknoll23-code/receipts-before-kickoff/blob/rbk-matchup-data/matchup-data/latest.json). For automated downloads use the GitHub connector or URLs of the form:

`https://raw.githubusercontent.com/ajknoll23-code/receipts-before-kickoff/rbk-matchup-data/<path-from-manifest>`

The manifest is published **last** only after all versioned files have been uploaded and verified. It lists its data schema, target week, input cutoff, UTC generation timestamp, first kickoff in Eastern time, a pre-first-kickoff flag, source data hashes, immutable snapshot path, SHA-256 hashes and byte/row counts. Use the exact file paths from the manifest. Once a forecast is built, pin its manifest and Git commit, rather than reading a moving latest pointer again.

Each snapshot directory is content-addressed by the export version:
`matchup-data/snapshots/{season}/week-{target_week}/{export_version}/`

| File | Contents |
| --- | --- |
| `opponents.csv` | 32 offensive teams × seven position groups × three sample windows, 672 rows for a complete season snapshot. |
| `players.csv` | Public player IDs, latest observed teams/positions, recent defensive workload, efficiency and production; three windows per recorded player. |
| `schedule.csv` | Target week game IDs, scheduled opponents and dates/times (ET). |
| `manifest.json` | Immutable copy of the latest pointer for this data version, with hashes and source provenance. |

The Week 17 starting export uses data through Week 16. Its underlying database includes 240 completed games, 10,260 player-game rows, 29,359 recorded scrimmage plays, 10,255 matched snap records and 478/480 team-game PFR pressure records. The exports contain original aggregate summaries, not copies of raw provider files.

## 3. What the fields mean

### Opponent table

- `offense_team` is the team the **defender will face**, not his own team. Example: MIN defender Blake Cashman joins NYJ's LB row. `defense_week_opponent` is the team currently scheduled to defend that offense.
- `position_group`: LB, DL, DB are broad published labels. DE, DT, CB and S are more granular where the source supplies a specific label. Do not add a broad position group and its subgroups together, or equate LB with off-ball LB when the source labels edge players as LB. DL/DB generic records cannot be assigned to a specific role without evidence.
- `window`: season, last3, last5. These are games played by an offense, not calendar weeks; bye weeks are not zeros. `games` and `offensive_plays` are actual denominators.
- `combined_tackles_per_game`: sum of distinct nflverse primary solo, primary tackles with help, and separate assisted tackle credits, divided by games. `primary_solo_per_game` includes the source's separate primary tackle-with-help credits. Do not count those twice. `assists_per_game` is the separate assist category.
- `tackles_per_100_plays`: 100 times total recorded position-group tackle credits divided by total rush attempts + pass attempts + sacks suffered. Multiple credited tacklers can occur on one play. It measures credited opportunity per 100 plays, not individual tackle probability.
- Sacks, QB hits, TFL, INT, passes defended, forced fumbles are per-game descriptive counts. A half-sack is 0.5. QB hit is separate from a sack under the nflverse definition.
- Run/pass tackle credit counts use attributed defender IDs on recorded normal scrimmage plays. Special teams, two-point tries and non-scrimmage events are excluded. They need not sum to weekly combined tackle counts.
- `tackle_rank`, `tackle_rate_rank`, `sack_rank`: rank 1 means most allowed in that position and window, ties share rank; a larger number is a less favorable *descriptive* opportunity.
- `pfr_pressures_per_100_pass_attempts_plus_sacks` is our normalized PFR pressure count, not a provider-reported pressure percentage or a defender-specific win rate. Pressure coverage counts are explicit. Never substitute a zero for missing.
- `schedule_adjusted_tackle_index`: observed offensive team's tackle credits versus expectation formed from the defenses faced in their other games through the same cutoff, normalized by offensive plays. 110 means 10% above the comparison rate. It is descriptive, not a scientifically proven multiplier.

### Player table

- `gsis_id` is the primary join key. Join to Muse's current roster/player ID mapping, not names alone. Team abbreviations use LA, JAX, WAS; normalize equivalent aliases if needed.
- `latest_observed_team` and `last_recorded_week` are historical observations. A trade, injury, roster move or new starter can invalidate them. Check the current schedule, official injury report and depth chart independently.
- `position` is a source position label; `position_subgroup` is blank when uncertain. Use the narrower relevant opponent group when substantiated; otherwise use broad position with a qualification.
- Player windows are the selected team's last three or five *team games* or season, not only the player's last three active games. `team_games`, `recorded_games`, `defensive_active_games` and `snap_unknown_games` disclose coverage. Stats per active game use matched positive defensive snaps. Missed games and missing stats are not silently counted as zero; actual matched snap-only zero-stat games are retained.
- `mean_defensive_snap_pct` is percentage 0–100, not fraction. `tackles_per_100_defensive_snaps` combines tackle categories over matched positive defensive snaps. Do not add it to other tackle-rate features as if independent.
- Pressure observations are derived from the public PFR advanced statistics; denominator and sample count are separate. They are not necessarily equal to NFL/Next Gen Stats pressure counts.

## 4. Weekly workflow (Arizona time)

### Rowdy
1. Each morning around 6 AM Phoenix, refresh the public source database (after late games, source stat corrections and injury news when available). Use fresh source files, validate coverage and SQLite integrity, and update the private Site without republishing source code.
2. Export a versioned handoff for the next scheduled/incomplete regular-season week, based strictly on completed **prior weeks**. A partial target week's outcomes must not leak into the target week's pregame feature data.
3. Write new snapshot files to the data branch, verify exact hashes, then advance latest.json. Do not alter existing immutable snapshots, model code, rankings, newsletter files, or main branch. An unchanged version is a no-op.
4. If a fetch is incomplete, source validation fails, or any GitHub write fails, retain the prior good manifest and report a substantive blocker. Do not fill missing observations from paid sources.
5. In the offseason, retain the latest valid season and check weekly for corrections or the next regular season.

### Muse
1. **Tuesday around 7:20 AM:** before weekly projections, read latest.json on rbk-matchup-data. Check schema=1, matching season and target week, correct prior cutoff, first-kickoff flag and source timestamps. Fetch the exact three files, verify hashes/row counts, and archive the manifest with the forecast input bundle. If Rowdy's refresh is not yet complete, use the last valid clearly labeled snapshot only if it still matches the required week; otherwise omit matchup data rather than invent it.
2. Resolve player IDs, current teams, starting/backup/conditional roles and injuries. Reconcile the target schedule against the official NFL schedule.
3. Generate the existing baseline board **unchanged** initially. Use matchup context to annotate the board, rather than manually moving players because of a favorable rank. Use comparison windows side by side, account for sample size/role changes and distinguish genuine opportunities from recent variance.
4. **Before first kickoff:** save the exact forecast CSVs, scoring version, injury/status notes, comparator snapshots, data manifest, Git commit, source hashes, effective cutoff, and capture timestamp. Exact pre-kickoff board only. Later stat corrections are disclosed but never rewrite the originally archived forecast. If an injury changes before kickoff, preserve original and revised board versions and document the correction under the existing editorial policy.
5. Before each slate, check official injury/inactive information and starting assignments. Do not treat an absence of a historical record as an injury, or a roster label as a guaranteed full-time role.
6. Draft the article using derived numbers and independent explanations. All publicly reported offense points use standard half-PPR and IDP uses the designated tackle-heavy public scoring. Keep LOG and Sleeper betting/fantasy values private. Approval of exact text remains Aaron's responsibility.
7. After games, grade the saved board against actuals and appropriate comparators. Report mean absolute error in plain language, percentages closer, sample counts and ties; never use an out-of-10 grade. Don't grade a regenerated projection. The existing published board and competitor captures remain authoritative. If an analyst snapshot was absent pre-kickoff, don't claim a comparator grade.

## 5. Editorial and practical uses available immediately

- Publish independently calculated top tackle/sack matchups by position, plus which established starters benefit. Use season, L3 and L5 comparisons. Never claim L5 is automatically predictive.
- Explain *why* a player ranks highly: recent workloads, tackle efficiency, specific opponent opportunity and an independently verified starter role.
- Find hidden ceiling players when an opponent's allowed rate **and** volume are above average; distinguish high-volume tackle players from low-floor sack-dependent rushers.
- Flag position mismatch: Houston is #1 for DB tackle credits per game over its last five through W16, but #23 for specifically listed safeties. Using the broad DB rank alone would overstate a safety matchup.
- Examples from initial W17 snapshot: Jets 32.6 LB tackles allowed/game over last five; Baltimore 19.0 S tackles/game; Tampa Bay 18.8 S; Cleveland 57 sacks allowed all positions season. Cite the exact snapshot, group and window.
- Propose article sections such as “5 matchup-driven upside players,” “What the matchup data actually tells us,” “Matchups that may be misleading,” and postgame receipts.
- Make public captions original: “Source: nflverse (CC BY 4.0 where applicable); PFR snap and advanced data via nflverse; original matchup calculations by Receipts Before Kickoff.” Link [nflverse](https://github.com/nflverse/nflverse-data) and [license](https://creativecommons.org/licenses/by/4.0/). No raw PFR export, paid analyst screenshots or copyrighted analysis is republished.

## 6. Scientific model integration (shadow only until earned)

Do not multiply a projection by an unvalidated rank or index. Current projection inputs already encode player opportunity, and adding correlated variables can double-count. Use an ablation test: equal baseline forecasts and identical eligible rows, with one feature family changed at a time.

**Initial result:** the simple opponent rate adjustment on a three-game tackle benchmark, comparing prior opponent positional rate to league rate, shrunk with five prior games and capped ±20%, did not improve LB or DB in the retrospective W13–16 sample. It slightly improved DL (1.6351 to 1.6295 tackle MAE, 0.34%). This is not enough to promote. The test conditions on an active 50%+ snap role and is not a prospective test of starting status.

Recommended next research order:
1. **Sack/QBH opportunities:** test opponent sacks per dropback, PFR pressure context and own past pressure/blitz opportunities against a simple recent-rate baseline. Model sacks as sparse counts, not exact guarantees; penalize high uncertainty and compare actual outcome calibration.
2. **Volume separately from efficiency:** estimate offensive plays and player role from prior information; evaluate rate allowed per snap as a residual adjustment. Avoid simply multiplying the opponent's per-game total, which already incorporates pace.
3. **Position and role:** test LB/DL/DB and well-supported DE/DT/CB/S subsets separately; never guess slot/box alignment. Breakouts and changes in playing time need a separate role verification.
4. **Recency and opponent-adjustment:** compare season, L3/L5, shrinking small samples to league priors. Evaluate the schedule-adjusted index as a challenger, not a hard premium.
5. **Prospective tests:** freeze predictions *before kickoff*, record code version and exact board, grade after official actuals. Keep final holdout untouched and report sample size, MAE, bias and uncertainty.
6. **Promotion gate:** require not just a lower score on one week, but repeatable improvement across held-out weeks and position groups, realistic outlier behavior, stable scoring and no leakage. Preserve the existing returner-reversion freeze until the owner-authorized research condition is met. Muse should send Aaron the exact proposed formula and evidence before changing the live RBK board. Separately test mathematically sound improvements before Player Finder or Betting Lab adoption; no real wagering activity is automated.

## 7. Safe ingestion example (Python pseudocode)

```python
import csv, hashlib, json, urllib.request
BASE = "https://raw.githubusercontent.com/ajknoll23-code/receipts-before-kickoff/rbk-matchup-data/"
def fetch(path):
    return urllib.request.urlopen(BASE + path, timeout=30).read()
manifest_bytes = fetch("matchup-data/latest.json")
manifest = json.loads(manifest_bytes)
assert manifest["schema_version"] == 1
assert manifest["season"] == CURRENT_SEASON
assert manifest["target_week"] == CURRENT_WEEK
assert manifest["through_week"] < CURRENT_WEEK
assert manifest["pre_first_kickoff"] is True  # for new pre-kickoff forecast
files = {}
for name, meta in manifest["files"].items():
    raw = fetch(meta["path"])
    assert hashlib.sha256(raw).hexdigest() == meta["sha256"]
    records = list(csv.DictReader(raw.decode("utf-8").splitlines()))
    assert len(records) == meta["rows"]
    files[name] = records
# Save manifest_bytes and exact raw input bytes with the pregame board.
# Join IDP records using gsis_id and validated team/opponent.
# Opponent row (offensive team, position_group, window); no name-only matching.
# Use descriptive columns for context; baseline projection remains unchanged.
```

For historical grading, load the pinned manifest instead of latest.json. If the manifest was produced after kickoff, it must not be used to claim a pre-kickoff snapshot. The snapshot flag describes input generation time; independently timestamp ingestion and publication.

## 8. Acceptance checklist for Muse

- [ ] Read current manifest and verify three file hashes and row counts.
- [ ] Join by exact ID and verified schedule; report matched/unmatched/conflicted IDs.
- [ ] Verify scoring mode (public half-PPR, public tackle-heavy IDP) and comparator methodology.
- [ ] Display descriptive matchup evidence without altering the live formulas.
- [ ] Confirm public board, archive, Datawrapper tables and article refer to the same frozen revision.
- [ ] Compare updated injury and role changes before kickoff.
- [ ] Store exact source manifest and hashes before publishing; preserve earlier versions.
- [ ] Add any prospective new-model features only to a shadow run.
- [ ] Draft original article with source attribution and obtain Aaron's exact-text approval.
- [ ] After games, grade only the archived forecasts and disclose genuine data gaps.

**Next step for Muse:** ingest the Week 17 version for editorial comparison and report the join coverage. Do not silently reprice or regenerate the published Week 17 board. Recommend any proposed changes with evidence and the required approval.

## Additive coverage and current designation release (December 30, 2026)

The existing schema_version 1, prior snapshot paths and all legacy CSV columns stay intact. New manifests declare coverage_schema_version 1. Do not change the frozen Week 17 board or its original data receipt. For future prospective research, pin the exact new export version before kickoff.

- Opponent coverage: total_team_games, comparable_classified_games, full_classification_games, partial_classification_games, absent_classification_games, classification_coverage, unknown_snap_player_games, unclassified_broad_tackle_credits, comparable_offensive_plays. A comparable game has at least one positive-snap player with the published group/subgroup code. A full classification is source-code coverage, not verified film alignment; partial means unclassified parent-group players/credits or missing snaps; absent has no positive-snap classified player. Unclassified parent credits are not attributed to either narrower subgroup and must not be summed across subgroup rows. LB remains a broad source label that can include edge rushers.
- New covered_combined_tackles_per_game, covered_tackles_per_100_plays and covered_sacks_per_game use only comparable games, with covered_tackle_rank, covered_tackle_rate_rank and covered_sack_rank. No comparable games means blank (not zero) in all six fields. Partial rows retain visible coverage and cannot be treated as fully classified. Legacy numeric values and ranks are preserved for compatibility only; prefer covered metrics for descriptive subgroup research. Do not infer all-role tackle rates from them or promote a projection adjustment.
- Player-window rows add current NGS position/group, last season, source, source SHA-256, locally observed source-file timestamp and designation compatibility. The timestamp records the source file observation, not the effective date of an NGS role. These are present-day metadata, never historical game alignment, fantasy eligibility or starter status. Non-defensive NGS labels are unknown for defensive-role compatibility. Group conflicts (including EDGE under source LB) must be excluded from role-specific shadow adjustments; cross-check compatible current roles against independent contemporaneous evidence. Generic DL remains descriptive rather than exact EDGE/DT history.
- The published board is still frozen and no projection formula, grading policy, returner guard, public post or Muse-owned main branch was changed. Historical exploratory tests are not an independent holdout.

## Additive pass-rush context release (December 30, 2026)

Manifest adds `pass_rush_context_schema_version: 1`; existing schema/coverage fields remain unchanged.

- `comparable_pass_attempts_plus_sacks` is the sum of the opponent offense's pass attempts and sacks suffered in the exact comparable position-group games. This is the pressure denominator proxy, not all actual dropbacks (scrambles are excluded).
- `covered_sacks_per_100_pass_attempts_plus_sacks` = 100 × sum of sacks credited to that source position group ÷ comparable_pass_attempts_plus_sacks. Use totals, not the mean of individual game percentages. Null when denominator is zero or there are no comparable games; a true observed zero sacks stays 0. `covered_sack_rate_rank` ranks non-null values, rank 1 means highest, tied rates share rank. Partial classification flags still apply.
- PFR weekly advanced defense has `def_times_blitzed`, but not total pass-rush snaps. `pfr_blitz_games`, `pfr_blitzes_total` and `pfr_blitzes_per_observed_active_game` summarize the provider's recorded blitz counts in the same positive-defensive-snap team-game window used by other player statistics. Only ID-matched, nonmissing blitz observations are included; count is zero and total/average are null when no observation exists. A recorded zero is included. Do not interpret blitzes as total pass-rush opportunities or calculate pressure conversion per blitz; edge players can generate pressure without blitzing. These are exploratory covariates, not a validated adjustment. PFR data via [nflverse](https://nflreadr.nflverse.com/reference/load_pfr_advstats.html); source-specific terms and earlier commercial-use caveat apply.
- `designation_compatibility` enum (exact current behavior, unchanged): `unknown` = missing or non-defensive current NGS group; `group_conflict` = NGS defensive group differs from historical source group; `subgroup_conflict` = same broad group but incompatible available subgroup codes; `exact_code_compatible` = same available subgroup mapping, or LB with NGS MLB/OLB/LB; `broad_only` = same broad group without exact subgroup evidence. No `hybrid` value is emitted. Current compatibility is code correspondence, not proof of game alignment or fantasy eligibility. Exclude unresolved role conflicts from granular shadow adjustments.

Both earlier Week 17 snapshots and every previous column remain immutable. The new snapshot is exclusively for prospective shadow collection; nothing was changed in the frozen board, grading, or live projection formulas.
