# Week 17, 2026 notes

- Published Dec 29, 2026, before Week 17 kickoff. The board is the
  saved board from the Tue Dec 29, 2026 refresh: gate passed,
  scoring audit 30 of 30, validator 0 hard failures, archived as
  week17-immutable-tuesday-refresh-corrected.
- `forecasts.csv` is the Week 17 board: 336 players across DL, LB, DB,
  QB, RB, WR, TE (50 per position except QB, 36). Players ruled Out or
  on injured reserve are not ranked; Questionable designations are
  shown in the `designation` column (31 Questionable, 0 Doubtful).
- Scoring systems in this file: IDP projections use the model's LOG
  IDP preset and offense projections use log_offense, the same systems
  as the Week 14, Week 15, and Week 16 forecast files. The public
  Substack tables present the IDP board under tackle-heavy scoring
  and the offense board under half-PPR scoring, so numbers differ
  between the two surfaces by design.
- Grades will be added after the week completes and summarized in
  `../scorecard.md`.

## Correction, Dec 29, 2026 (before kickoff)

The forecasts above were corrected on Dec 29, 2026, before any Week 17
game, after Aaron handed over a Week 17 confirmed-injury-absences file
and directed that everyone in it come off the rankings. The board was
rebuilt through the same pipeline and re-gated (scoring audit 30 of
30, validator 0 hard failures; archived as
week17-immutable-injury-correction-dec29-final).

- Removed from the rankings under Sections 1 and 2 of Aaron's file:
  Jeremiah Trotter Jr. (PHI LB, torn ACL), who stood at LB20 in this
  file and is now out, with Bryce Boettcher (IND) entering at LB50.
  Maliek Collins (CLE DL, Achilles) and Romello Height (SF DL, MCL)
  were also removed; both were in the model's eligible pool below the
  DL Top 50, so they did not appear in this file. Every other name in
  Sections 1 and 2 was checked against the board and was not in it.
- Removed per Aaron's direct instruction on Dec 29, 2026 (Section 3 of
  his file): Luke Schoonmaker (DAL TE), Alex Singleton (DEN LB),
  Drake Maye (NE QB), and Kenneth Gainwell (TB RB). None of the four
  appeared in this file. Mason Rudolph (PIT QB, also Section 3) was
  already off the board from the morning refresh and stays off.
- Knock-on changes inside this file: with Collins and Height out, the
  model's defensive-line next-man-up adjustment raised Mason Graham
  (CLE) from 9.47 to 10.60 and DeForest Buckner (SF) from 9.85 to
  11.04. Schoonmaker's removal from the tight-end pool moved nine TE
  projections up 0.01 each and swapped TE34 and TE35 (Charlie Kolar
  ahead of Mitchell Evans). A few DL and LB projections moved 0.01 on
  the shrinkage pool mean. Questionable designations in this file now
  total 30, with 0 Doubtful.

## LB form-weight adoption, Dec 29, 2026 (before kickoff)

Aaron decided on Dec 29, 2026 to adopt the LB form weight into
production for Week 17, ahead of the LB form-weight shadow's formal
read. The shadow was frozen the same day (season 0.80 / form 0.20 /
opportunity 0.00, form window 4) with its first formal read set at
10+ graded weeks; Aaron overrode that wait and adopted it now. The
model's LB weights in model.json are now season 0.80 / form 0.20 /
opportunity 0.00. The board was rebuilt through the same pipeline
and re-gated (scoring audit 30 of 30, validator 0 hard failures;
archived as week17-immutable-lb-form-adoption-dec29).

- Only the LB rows in this file changed. Danny Stutsman (NO) enters
  the Top 50 at LB50 and Drake Thomas (SEA) drops out. Bryce
  Boettcher (IND) rises from LB50 at 8.96 to LB36 at 10.23, and
  Blake Cashman (MIN) stays LB1, moving from 18.74 to 18.94.
- Every other position is unchanged from the injury-corrected board
  above. The LB form-weight shadow stays registered and keeps
  logging prospectively; adoption does not deregister it.

## Public board files added, Dec 29, 2026

Added Dec 29, 2026 (before kickoff), at the request of a prepublication
audit: the two public board files for Week 17, copied byte-for-byte from
the archived board of record
(week17-immutable-lb-form-adoption-dec29). These are the public board of
record: half-PPR offense and tackle-heavy IDP, 336 players total,
archived Dec 29, 2026. `forecasts.csv` above remains the LOG-scored
board and is unchanged.

- `week17-public-offense.csv` — 186 players (36 QB; 50 each RB, WR, TE).
  SHA-256: 8ff081937814216e7d6bae65295ba08e54895c5232f404b98fc143ba1c93c048
- `week17-public-idp-tackle-heavy.csv` — 150 players (50 each DL, LB, DB).
  SHA-256: c586386967e6de02d3adc899f6179068dbf6b491ff3f929b9f8e36002ce01c34

## Offense half-PPR correction, Dec 29, 2026

Applied Dec 29, 2026, before kickoff, with Aaron's approval.
Verification on Dec 29 proved the public offense board published up
to that point (including the `week17-public-offense.csv` added above,
SHA-256 8ff081937814216e7d6bae65295ba08e54895c5232f404b98fc143ba1c93c048)
carried `log_offense` values — Aaron's LOG league preset (half-PPR
plus 0.2 points per carry plus tiered yardage bonuses) — under a
half-PPR label: all 186 offensive values matched the LOG file, and
Chuba Hubbard's cited last-4 average of 28.62 reproduces exactly
under `log_offense`, while the same window under the public preset
is 22.73 (Weeks 13–16: 11.20, 38.50, 24.50, 16.70).

The correction: every offensive player's scoring inputs were
recomputed from nflverse under `offense_benchmark_half_ppr` (the
frozen public preset: 0.5 per reception, no per-carry points, no
yardage bonuses) and the unchanged pipeline was re-run with the
model's weights, factors, eligibility rules, injury overrides and
next-man-up settings exactly as they produced the prior board (new
builder `build_public_offense.py`; a control run under `log_offense`
first reproduced the prior board's 185 pipeline rows cell-for-cell).
The only change is the offense scoring preset. Archived as
week17-immutable-halfppr-correction-dec29. `week17-public-offense.csv`
was replaced with the corrected file (186 players: 36 QB; 50 each
RB, WR, TE); its SHA-256 at the time was
62b6ad3978922729f003352a13250edea0743f34829fce854eded294ff65c4b5.
The public IDP file was unchanged.

- Will Howard's inserted first-time-starter row was also
  LOG-derived; recomputed with half-PPR inputs under the same
  Dec 23 per-snap method he moved from 13.01 to 12.03 (QB26).
- Corrected leaders: QB Josh Allen 26.88, RB Jahmyr Gibbs 26.73
  (Q, hip), WR Jaxon Smith-Njigba 21.05, TE Brock Bowers 14.02;
  Hubbard stays RB2 at 23.77 (last-4 22.73).
- Top-50 membership changes vs the LOG board: RB Chris Brooks in,
  Jawhar Jordan out; WR Romeo Doubs in, DeMario Douglas out. QB and
  TE membership unchanged.
- Designations: 30 Questionable, 0 Doubtful across the full board,
  unchanged. Gate: scoring audit 30 of 30, validator 0 hard
  failures. The IDP board was byte-identical to the LB
  form-adoption archive; no injury override changed. The WR
  reversion deflations (Tee Higgins, Marvin Harrison Jr.) were left
  untouched as a separate pending decision, as were the QB starter
  questions addressed in the next section.

## QB starter correction, Dec 29, 2026

Applied Dec 29, 2026, before kickoff, with Aaron's approval, against
the Dec 27-28 team announcements. `week17-public-offense.csv` is
replaced with the QB-corrected file (189 players: 39 QB; 50 each RB,
WR, TE), archived as week17-immutable-qb-correction-dec29. It
supersedes the Dec 29 half-PPR corrected file (SHA-256:
62b6ad3978922729f003352a13250edea0743f34829fce854eded294ff65c4b5).
New SHA-256:
422d3ec5cd3954a51036ac7f6d0d0ec854d2821eccc1328b4ae6ffdd0f341cca
The public IDP file is unchanged (SHA-256 c5863869... as above).
Board total is now 339 players; designations 31 Questionable,
0 Doubtful. Gate: scoring audit 30 of 30, validator 0 hard failures.

- Drew Allar (PIT) added as the named Week 17 starter, QB12 at
  17.44. Derivation (Aaron's Dec 23 per-snap first-time-starter
  method, half-PPR inputs): league QB prior re-derived and confirmed
  at 7,795.80 points on 31,233 snaps = 0.249601 per snap over
  player-weeks with a QB stats row, Weeks 1-16; Allar's only sample
  is his Week 16 relief appearance (10 snaps, 6.78 points); shrunk
  rate (6.78 + 200 x 0.249601) / 210 = 0.270001; Pittsburgh QB volume
  969 snaps / 15 games = 64.60; 0.270001 x 64.60 = 17.44.
- Daniel Jones (ATL) added as the named Week 17 starter, QB32 at
  9.78. Same machinery on his own 2026 data: 12 appearances (Weeks
  1-11 Indianapolis, Week 16 Atlanta), 738 snaps, 96.60 points;
  shrunk rate (96.60 + 200 x 0.249601) / 938 = 0.156205; Atlanta QB
  volume 939 / 15 = 62.60; 0.156205 x 62.60 = 9.78.
- Will Howard (PIT, QB28, 12.03) and Andy Dalton (ATL, QB16, 16.30)
  reclassified as the named backups; values unchanged, board notes
  say so.
- Geno Smith (NYJ) restored as Questionable (knee) at QB27, 12.10 —
  his own pipeline row under half-PPR with his Out override replaced
  by "Questionable, knee (Starts if healthy — coach, Dec 28)".
- Cade Klubnik (NYJ, QB5, 20.29) marked conditional ("Starts only
  if Smith is out — coach, Dec 28"); value unchanged. The two Jets
  rows are if-starting values for mutually exclusive starters.
- Nobody fell out of the QB table (36 -> 39, cap 50). Full
  derivations and the audit trail are in the archive's
  correction-note.md.

## WR reversion correction, Dec 29, 2026

Applied Dec 29, 2026, before kickoff, with Aaron's approval and his
condition that every wide receiver the reversion rule touched be
audited, not only the two names already noticed.
`week17-public-offense.csv` is replaced with the WR-corrected file
(189 players: 39 QB; 50 each RB, WR, TE), archived as
week17-immutable-wr-correction-dec29. It supersedes the QB-corrected
file (SHA-256:
422d3ec5cd3954a51036ac7f6d0d0ec854d2821eccc1328b4ae6ffdd0f341cca).
New SHA-256:
45e6b628dc690618060af8d60b3827e07d24d727bf01e47d2641b8ec122c6aeb
The public IDP file is unchanged (SHA-256 c5863869... as above).
Board total stays 339 players; designations 31 Questionable,
0 Doubtful. Gate: scoring audit 30 of 30, validator 0 hard failures.

The audit scanned all 159 eligible WRs in the pool; 18 carried a
reversion deflation. Restored — the reversion factor set to 1.0 in
the unchanged pipeline, model frozen, every other input untouched:

- Tee Higgins (CIN) 6.43 -> 12.86, WR47 -> WR11. Deflated 0.50 by
  Colbie Young (7 catches on 10 targets all season, 0.301 snap
  share) against Higgins' own 0.792 season / 0.757 recent snap
  share. The 13.2 figure cited at approval was the verification's
  estimate from the earlier LOG-scored board; the exact factor-1.0
  pipeline value on this half-PPR board is 12.86 (base 13.56).
- Marvin Harrison Jr. (HOU) 4.10 -> 8.20, enters the Top 50 at
  WR36. Deflated 0.50 by Kayshon Boutte, whose own last-4 snap
  share is 0.310 after missing Weeks 12-15, against Harrison's
  0.633 recent share. The 8.65 cited at approval is his
  pre-shrinkage base; the exact pipeline projection is 8.20.
- Jordan Addison (MIN) 4.02 -> 8.03, enters at WR39. Deflated 0.50
  by Myles Price (0.239 season snap share; expected share on this
  board 0.1575) against Addison's 0.850 season share. Found by the
  full audit — not one of the two names Aaron started with.
- Adonai Mitchell and Romeo Doubs fall out of the WR Top 50;
  Devaughn Vele is the new WR50 at 6.41.

Reviewed and kept — the deflation stands (15):

- Stefon Diggs (0.846, by Antonio Williams): mild ratio cut, not
  the floor; the reverter is a genuine producer (50 catches).
- Ted Hurst III (0.511, by Chris Godwin Jr.): the reverter is a
  genuine established starter (0.748 season snap share, 44
  catches) reclaiming his role — the guard working as designed.
- Xavier Restrepo (0.50, by Chimere Dike): his own role is a
  mid-season fill-in's (0.428 season share); his undeflated value
  is also below the Top-50 cutoff.
- Calvin Ridley (0.616, by Dike): not the floor; his own role is
  part-time (0.474 season share, 19 catches).
- Josh Cameron (0.50, by Parker Washington): the reverter is
  Jacksonville's top-volume starter (96 targets, 0.741 share)
  returning; Cameron is the fill-in.
- Brian Thomas Jr. (0.746, by Washington): mild cut; his own
  production collapsed (17 catches, base 2.84).
- Cody White (0.50, by Myles Price): fringe himself (0.277 season
  share, 13 catches).
- Jalen McMillan (0.50, by Godwin): fringe role (0.255 share,
  5 catches); reverter a genuine starter.
- Andrei Iosivas (0.50, by Tee Higgins): deflated by the genuine
  returning starter — the designed case.
- Colbie Young (0.642, by Higgins): same designed case.
- Dyami Brown (0.50, by Antonio Williams): fringe own role (0.414
  share, 10 catches); reverter genuine.
- Chris Blair (0.50, by Jahan Dotson): fringe (0.314 share,
  8 catches); Dotson a genuine starter (0.759 share).
- Deion Burks (0.50, by Alec Pierce): flagged — Pierce has played
  only 2 games all season, but Burks is fringe himself (0.339
  share, 10 catches; undeflated about 1.1), so the deflation
  stands.
- Elijah Moore (0.50, by Dontayvion Wicks): fringe own role
  (0.281 share, 9 catches).
- Dareke Young (0.50, by Jack Bech): deep fringe (4 targets,
  2 catches all season).

Also with this correction, the QB chart (bP4KN) was republished at
version /4/ so the backup and conditional designations from the QB
correction above are visible in the public table itself: Will
Howard and Andy Dalton show as Backup, Cade Klubnik as Conditional
(starts only if Smith is out), Geno Smith as Questionable. The WR
chart (VGJ0S) is at version /3/ with the corrected table and the RB
chart (UcpsX) at version /4/ with its unchanged table. Full audit
detail is in the archive's correction-note.md.

## Chase Brown correction, Dec 29, 2026 (Aaron's direction)

Open correction note. The Week 17 board carried Chase Brown (CIN)
as Out and off the rankings, on a manual override sourced to
Sleeper's Dec 29 cross-check and his Week 16 DNP. Aaron checked
the Bengals' official Week 17 injury report himself and directed
the correction.

Findings, from the page itself (bengals.com, "Bengals Ravens
Injury Report Week 17", last updated Monday, Dec. 28, 2026;
Monday was a walkthrough, so the report is an estimation): Brown
(ankle) is listed as a FULL participant and Perine (knee) as
LIMITED; neither carries a game designation (the column is blank
for both, and for every player).

Provenance of the Out: Sleeper's record carries no week or game
context for the status. In the cached player file fetched
Dec 29, 2026, Brown's injury_status is "Out" with body part
Ankle, notes "Sprain", injury_start_date null and
practice_participation null; player status is Active, not IR,
and Sleeper publishes no per-player timestamp for injury_status
(the only timestamp, news_updated, is a Dec 28 news item).
Sleeper's Week 16 cross-check (Dec 22) had Brown merely
Questionable; he practiced fully, was a late scratch and did not
play in Week 16. Nothing in Sleeper's data ties the Out to
Week 17; it is a Week 16 carryover, and the Bengals' official
report supersedes it.

Correction: Brown's override was replaced, not deleted — now
Questionable with the note "full practice Dec 28 (Bengals Week
17 report), no game designation yet; late scratch in Week 16
after full practices". Restored through the unchanged pipeline
under the public half-PPR preset at RB25, 10.38 (base 10.37,
season 10.94 PPG, last-4 12.47, expected snap share 0.5425,
opponent Baltimore). He displaces AJ Dillon from the RB Top 50;
Austin Ekeler is the new RB50 at 4.86. D'Andre Swift moved
15.06 to 15.05 on the position shrinkage mean; no other value
changed. Board stays 339 players; designations are now
32 Questionable, 0 Doubtful.

Perine, both scenarios: his board value stays the Brown-active
number, 8.71 at RB29 (base 9.076, unchanged with Brown in the
pool; RB next-man-up is disabled in the model). A Brown-out
scenario, computed with the model's own next-man-up machinery
(top1, starter threshold 0.35, strength 0.25, cap 1.5) in a
separate scenario run — Brown vacates his 0.5425 role share to
Perine as the top beneficiary, expected share 0.96, factor
1.3249 — prices Perine at 11.53. The scenario figure sits in
Perine's board-row note ("If Brown is out: ~11.53"); it is a
presentation scenario, not a model change and not his board
value.

The board is frozen pending Wednesday's final injury report,
which settles how the Substack draft presents the Cincinnati
backfield. Archive of record:
board-archive/week17-immutable-brown-correction-dec29. The RB
chart (UcpsX) was republished in place at version /5/ and
verified cell for cell; no other chart changed. The corrected
public offense file's SHA-256 is
7a778986baa13205606c441e4f21fbb14d3a9e601254f22384a563b0ad2c0784.

## Full-pool reversion audit, Dec 29, 2026 (Aaron's approval)

Open correction note. After the WR correction above, Aaron
approved extending the same standard to the full eligible pool at
every position: audit every role-reversion deflation (board and
pool rows), restore only documented defects, model frozen,
document each correction. The audit reviewed 73 cases; 22 were
defects and were restored with the reversion factor forced to
1.0 in the unchanged pipeline (an unavailable or non-comparable
returner, or a deflation contradicting the player's own snap
share). The other 51 were reviewed and kept, including all 15
WR-round keeps. These 22 restorations are in addition to, and do
not overlap, the three WR restorations in the WR correction
above (Higgins, Harrison Jr., Addison): the 22 are at TE, DL
and DB.

Restorations on the published board: Tyler Warren (IND TE)
4.09 -> 8.17 (TE28 -> TE8; returner Mo Alie-Cox on IR since
Nov 14, 4 catches all season); Tyler Higbee (LA TE) 2.50 ->
4.62 (TE39 -> TE26; Terrance Ferguson on season-ending IR);
Nnamdi Madubuike (BAL DL) 7.15 -> 9.93 (DL33 -> DL5; Trey
Hendrickson, an edge, out for the season); Bryan Cook (CIN DB)
9.62 -> 10.52 (DB20 -> DB14; Jalen Davis waived to the practice
squad, no elevation); Derwin James (LAC DB) restored from
outside the Top 50 to DB8 at 11.06 (an overlapping-spells
artifact from his own return); Ethan Burke, DJ Wonnum and
Zion Young entered the DL Top 50; Brandon Jones and Talanoa
Hufanga entered the DB Top 50; 13 further restorations were
pool-only. The complete case table — every deflated player,
returner, roster evidence, verdict, old and final values — is
the correction ledger: board-archive/
week17-immutable-reversion-audit-dec29/reversion-audit.md.

Same step, on dated Week 17 reporting: Bijan Robinson (ATL RB)
and Drake London (ATL WR) were restored as Questionable — their
Outs were Week 16 carryovers in the injury feed, and Atlanta's
coach said on Dec 28 both are day-to-day and play if healthy
(Robinson RB10 at 15.18; London WR20 at 11.23). J.J. McCarthy
(NYG QB) was removed after fracturing his right thumb on
Dec 28 (out for Week 17 and likely beyond); Jameis Winston is
the verified Week 17 starter and the pipeline's own next-man-up
machinery repriced him to 7.29. QB chart labels were added for
the remaining backups (Murray, Mariota, Flacco) and starters
(Winston, McKee). Dallas Goedert (PHI TE) stays off the board
under the eligibility rule (1 game in Philadelphia's last four;
TE returner admission is off) — the same designed outcome as
Cole Loveland, not a stale exclusion.

The board of record after this correction is the 338-player
board archived as board-archive/
week17-immutable-reversion-audit-dec29: 338 players (38
quarterbacks across 32 teams; Top 50 at RB, WR, TE, DL, LB,
DB), 33 Questionable, 0 Doubtful. Gate clean (scoring audit
0 synthetic failures, validator 0 hard failures). The public
files were replaced with that board: `week17-public-offense.csv`
SHA-256 93884a8c5d4067c0cde09dbe0b135c8121c5ce78efc5b1cb51c184bda13ae913
and `week17-public-idp-tackle-heavy.csv` SHA-256
3091cbb7516cc4edc1b915c1c136c3c3dec1c8531ac6db5a3af5ad9267cba8a7.
Charts republished in place and verified cell for cell:
QB bP4KN /5/, RB UcpsX /6/, WR VGJ0S /4/, TE 5mnQ6 /4/,
DL XiNpK /3/, DB ZacNm /2/; LB unchanged at giXnU /3/.

The two pinned public files for the Week 17 article are:
- https://raw.githubusercontent.com/ajknoll23-code/receipts-before-kickoff/d950aa3702e820be17ee481e0b1a18109ec75b60/week17/week17-public-offense.csv
- https://raw.githubusercontent.com/ajknoll23-code/receipts-before-kickoff/d950aa3702e820be17ee481e0b1a18109ec75b60/week17/week17-public-idp-tackle-heavy.csv

Grade the public article against those two files only.
`forecasts.csv` in this folder is the legacy LOG-scored board
(336 players, log_offense and LOG IDP presets); it must not be
used to grade the public article.

## Opportunity audit, Dec 29, 2026 (Aaron's direction)

Open correction note. ChatGPT's final review verified all 338
published rows against the public files above and asked for the
mirror-image check on the next-man-up rule that grants extra
snaps to replacements. Every player with a next-man-up
multiplier above 1.05 (15 players: 12 on the boards, 3 in the
pool) was reviewed for role comparability (position and
alignment) and share evidence. Twelve boosts are valid
like-for-like replacement gains and stand, including Jameis
Winston's repricing to a full share as the designated starter
and Cade Klubnik's if-starting number, which Aaron had already
approved as a manual carry. Three were documented input defects
and were corrected by voiding the multiplier inside the
unchanged pipeline (factor forced to 1.0; model frozen; a
control run first reproduced the reversion-audit board exactly,
and the patched run changed exactly three values across all
surfaces, with no Top 50 membership changes):

- Kyle McCord (MIA QB) 17.47 -> 13.98 (QB11 -> QB24). The 1.25
  boost from Malik Willis double-counted a full game: his base
  is a per-game-played rate built on five appearances, every one
  a 100%-snap start (nflverse snap counts, Weeks 10-14), and the
  factor's denominator (team-game role share 0.5) only dipped
  because Willis played the other two team games. No volume
  increase exists above a 100% share.
- Laiatu Latu (IND DE) 8.94 -> 8.35 tackle-heavy (DL14 ->
  DL22); 10.86 -> 10.13 LOG. The vacated share was Grover
  Stewart's — an interior nose tackle placed on injured reserve
  (calf). His interior snaps went to Tim Smith (first career
  start, Week 16), Kevin Givens and Adetomiwa Adebawore; Latu
  stayed at right defensive end (Colts Week 17 depth chart).
- DeForest Buckner (SF DT) 9.21 -> 8.21 tackle-heavy (DL11 ->
  DL23); 11.04 -> 9.85 LOG. The vacated share was Romello
  Height's — an edge rusher out with an MCL sprain. San
  Francisco's named next men up at the edge are Khalid Kareem
  and Ogbo Okoronkwo (49ers.com, Dec 28); Buckner is the
  starting right defensive tackle, and the distribution handed
  the edge's share to the largest interior role.

Derwin James's and Nnamdi Madubuike's expected-share metadata
was checked and is not stale: expected_snap_share is the
team-game role share (missed games count as zero — James
0.635 x 2/4 = 0.3175, Madubuike 0.693 x 3/4 = 0.52), it never
enters their points values, and both restored values were
recomputed by a full pipeline re-run in the reversion audit.
A starter coverage report (Dallas Goedert, the Philadelphia
running backs, Easton Mascarenas-Arnold, Smael Mondon Jr.,
Justin Strnad, Akeem Davis-Gaither) found no further input
defects: each exclusion or below-cutoff finish traces to the
frozen eligibility rule or the adopted linebacker blend on
current inputs. The full multiplier table, evidence and
coverage report are in the archive's opportunity-audit.md.

The board of record is now the 338-player board archived as
board-archive/week17-immutable-opportunity-audit-dec29: 338
players (38 quarterbacks, 32 teams), 33 Questionable,
0 Doubtful — counts unchanged. Gate clean (scoring audit
0 synthetic failures, validator 0 hard failures, same 4 benign
flags). `week17-public-offense.csv` is replaced; its SHA-256 is
c56a543479e665471403bd35ce6a6680cf5b4681a10a824e41fe2fe1c71693b9.
`week17-public-idp-tackle-heavy.csv` is replaced; its SHA-256
is e2cfd02419d2c4157cb345e71582b16761b6b5bde1b702aa8dcd5aae092633d6.
Charts: QB republished at bP4KN /6/ and DL at XiNpK /4/, both
verified cell for cell from their public data.csv; all other
charts unchanged (RB UcpsX /6/, WR VGJ0S /4/, TE 5mnQ6 /4/,
LB giXnU /3/, DB ZacNm /2/). The pinned-file links and the
legacy forecasts.csv warning in the reversion-audit section
above apply unchanged.

Gradeable board (Aaron's QB grading policy, Dec 29, 2026):
confirmed backups are separated from the gradeable rankings
before kickoff. Their full-game projections remain visible as
conditional values, but they do not count toward projection
accuracy unless the player is designated the starter and that
forecast is archived before his game. Conditional-only rows on
this frozen board: Andy Dalton (ATL, QB15, 16.30 — backup,
Daniel Jones starts), Cade Klubnik (NYJ, QB5, 20.29 —
conditional, starts only if Geno Smith is out), Will Howard
(PIT, QB28, 12.03 — backup, Drew Allar starts), Marcus Mariota
(WAS, QB36, 5.60 — backup, Jayden Daniels starts), Kyler
Murray (MIN, QB37, 4.91 — backup, Kirk Cousins starts) and
Joe Flacco (CIN, QB38, 0.49 — backup, Joe Burrow starts).
The gradeable Jets row is Geno Smith (QB27, 12.10,
Questionable). Every other ranked player at every position is
gradeable under the existing rules, including the two-signal
pre-game inactive removal. If Wednesday or Thursday news
designates a conditional-only player as the starter before his
game, that designation and his forecast will be archived at
that time and he joins the gradeable board. A designated
starter who plays poorly, is hurt midgame, or loses his job
midgame is an owned miss — no exclusions.

## Injury tag fixes, Dec 30, 2026 (Aaron's approval)

Two stale injury tags found by the Wednesday Dec 30, 2026 NFL
news search (nfl-news-weekly/week17-news-report.md) and fixed
the same day with Aaron's approval. Label corrections only,
under the living-document rules: no projection number, rank or
Top 50 membership changed anywhere, and no other player was
touched. Counts are unchanged: 338 players (38 quarterbacks,
32 teams), 33 Questionable, 0 Doubtful, 332 gradeable (the six
conditional-only QB rows are untouched).

- CeeDee Lamb (DAL, WR5, 14.50): was "Questionable, shoulder
  (Sleeper Dec 29, 2026 cross-check)"; now "Questionable,
  concussion". Basis: Lamb is in the concussion protocol after
  leaving Week 16 vs Jacksonville. Schottenheimer said the
  shoulder seems OK, Jerry Jones said he passed initial
  postgame tests, and the Cowboys' site says he is on track to
  play, but he cannot play until cleared and no Wednesday
  participation had been reported (dallascowboys.com, Dec 29-30
  reporting).
- Frankie Luvu (WAS, LB20 LOG / LB19 tackle-heavy, 11.97 /
  10.52): was "Ankle"; now "Questionable, hand". Basis:
  Washington's official injury report lists a hand injury, not
  ankle, and he was a full participant Tuesday (estimated). No
  game designation has been issued yet for the Saturday WAS at
  JAX game, so the Q stands.

The board of record is now the 338-player board archived as
board-archive/week17-immutable-tagfix-dec30, superseding
board-archive/week17-immutable-opportunity-audit-dec29 (left
unchanged). A diff of the two archives changes only the Lamb
and Luvu status strings across the five board CSVs, the Lamb
entry in injuries_override.json, and the two players' flag
strings in p0-validation-week17.md. The public files were
replaced with the tag-fixed board: `week17-public-offense.csv`
SHA-256 5662e36b920b16e1a6aac1507cac1aa96bf0cf72e81f23143d5a692124f6bfa7
and `week17-public-idp-tackle-heavy.csv` SHA-256
f76453df2a0390e2578341731d8bb5a5141a2572b31df5b3ba146676c7e8e158.

Charts: only the two affected charts were republished in
place. WR VGJ0S is now at version /5/ with Lamb's Status
reading "Q (Questionable, concussion)", and LB giXnU is now
at version /4/ with Luvu's Status reading
"Q (Questionable, hand)". Both public data.csv files were
verified cell for cell against the previously published
versions: exactly one cell differs in each, the player's
Status. Every other chart is unchanged (QB bP4KN /6/,
RB UcpsX /6/, TE 5mnQ6 /4/, DL XiNpK /4/, DB ZacNm /2/).

The two pinned public files for the Week 17 article are now:
- https://raw.githubusercontent.com/ajknoll23-code/receipts-before-kickoff/4bc576df4398c8988c95e21980639f1125a1c8aa/week17/week17-public-offense.csv
- https://raw.githubusercontent.com/ajknoll23-code/receipts-before-kickoff/4bc576df4398c8988c95e21980639f1125a1c8aa/week17/week17-public-idp-tackle-heavy.csv

Both pinned URLs were verified live (HTTP 200) and their
contents hash-match the tag-fixed board files above. Grade
the public article against these two pinned files. The
gradeable-board declaration in the opportunity-audit section
above applies unchanged.

## Travis Hunter restoration, Dec 30, 2026 (Aaron's direction)

Travis Hunter (JAX, CB) was removed from the Week 17 board as
Out (thumb) after missing Week 16. On Tuesday Dec 29, 2026 he
was a limited participant (estimated) on Jacksonville's
official injury report, trending toward playing Saturday vs
Washington (Dec 30 NFL news search; jacksonville.com, NBC
Sports). Aaron directed on Dec 30, 2026 that he be added back.

He was priced through the unchanged pipeline, never
hand-priced: a control run with Hunter still Out reproduced
the tagfix board exactly on every board row of both IDP
surfaces, and the patched run changed only his override.
Hunter is IDP DB only, as in Weeks 15-16; he has never been
carried on the offense board or pool.

- Tackle-heavy: DB30 at 9.23 (base 9.67, season 9.00, form
  12.33, recent snap share 0.99). Davison Igbinosun (BUF,
  8.13) is displaced from DB50 to pool DB51; Nick Emmanwori
  (SEA, 8.14) is the new DB50.
- LOG: DB28 at 10.73 (base 11.40, season 10.50, form 15.00).
  Malaki Starks (BAL, 9.33) is displaced from LOG DB50 to
  LOG pool DB51; AJ Haulcy (9.43) is the new LOG DB50.
- Status (both surfaces): "Questionable, thumb — limited
  practice Tue Dec 29 (estimated), no game designation yet".

Board counts: 338 players (unchanged, one in and one out at
DB), 332 gradeable (unchanged). Questionable flags go
33 → 34 across the public tables. The tackle-heavy full pool
grows 685 → 686 rows (DB 267 → 268). Offense files are
unchanged.

Pipeline consequences inside DB, all from the unchanged
model: on Hunter's return the role-reversion rule deflates
the three Jacksonville pool DBs whose Week 16 fill-in form it
prices back (reverted_by Travis Hunter; pool only) — Caleb
Ransaw 3.49 → 1.32 (factor 0.379), Jourdan Lewis 5.26 → 3.66
(0.697), Keith Taylor 3.25 → 1.06 (0.324) — and the DB pool
shrinkage mean shifts +0.01 onto 60 other DB pool rows,
including 7 on the tackle-heavy board and 14 on the LOG
board. On the LOG board the +0.01 moves also reorder the cut
line (Renardo Green 43 → 42, Davison Igbinosun 41 → 43,
Julian Blackmon 42 → 44, Julian Love 47 → 49). One
deliberate non-change: Brandon Stephens' pool row keeps its
archive value (6.38); the control run already repriced him
at 6.47 with Hunter still Out because his per-game stat
inputs drifted in the source parquets after the archive pool
was built — unrelated to Hunter, so this correction does not
rewrite it (same drift in three DL/LB pool rows, also left
as archived).

The board of record is now the 338-player board archived as
board-archive/week17-immutable-hunter-dec30, superseding
board-archive/week17-immutable-tagfix-dec30 (left unchanged).
The public IDP file was replaced with the Hunter board:
`week17-public-idp-tackle-heavy.csv` SHA-256
e975e80cfc1e9ba6f33da7870376f9fcf0d8815e451281805d5deb0b5c6ac04f.
`week17-public-offense.csv` is unchanged at SHA-256
5662e36b920b16e1a6aac1507cac1aa96bf0cf72e81f23143d5a692124f6bfa7.

Charts: only the DB chart was republished in place. DB
ZacNm is now at version /3/ with Hunter at DB30 (9.23, Snap %
99, Tackle Rate % 8.6) and his Status reading "Q
(Questionable, thumb — limited practice Tue Dec 29
(estimated), no game designation yet)"; its public data.csv
was verified cell for cell against the new board's DB table.
Every other chart is unchanged (QB bP4KN /6/, RB UcpsX /6/,
WR VGJ0S /5/, TE 5mnQ6 /4/, DL XiNpK /4/, LB giXnU /4/).

The two pinned public files for the Week 17 article are now:
- https://raw.githubusercontent.com/ajknoll23-code/receipts-before-kickoff/5715736feedcfb51088f2859d1cb28f5f578b65b/week17/week17-public-offense.csv
- https://raw.githubusercontent.com/ajknoll23-code/receipts-before-kickoff/5715736feedcfb51088f2859d1cb28f5f578b65b/week17/week17-public-idp-tackle-heavy.csv

Both pinned URLs were verified live (HTTP 200) and their
contents hash-match the board files above. Grade the public
article against these two pinned files. The gradeable-board
declaration in the opportunity-audit section above applies
unchanged.

## Final injury refresh, Dec 30, 2026 (Wednesday)

The official final Week 17 injury report for Thursday's game
(bengals.com, last updated Wednesday, Dec. 30, 2026; Wednesday
was an estimated walkthrough report) settled the three named
questions, and Wednesday first reports for the other teams
triggered no other predeclared mechanism:

- Chase Brown (CIN, RB26, 10.39): Full Participation Mon, Tue
  and Wed, no game designation — ACTIVE. The predeclared
  Brown-out scenario does not trigger; Samaje Perine (RB30)
  stays at 8.71 (he was Limited Mon/Tue, Full Wed, no
  designation). The board stands for the Cincinnati backfield;
  a replacement prose paragraph for the published post was
  prepared for Aaron and not applied.
- Kyle Hamilton (BAL, DB): DNP Mon, Tue and Wed (groin), ruled
  OUT on the final report (also baltimoreravens.com, Dec 30).
  He is removed through the unchanged pipeline (control run
  reproduced the prior board on every IDP board row; assembly
  takes only the DB group, as in the Hunter correction).
  Tackle-heavy: Hamilton (DB5, 11.55) out, Davison Igbinosun
  (BUF, 8.13) backfills at DB50, and seven board DBs move -0.01
  on the pool shrinkage mean. LOG: Hamilton (DB8, 12.91) out,
  Malaki Starks (9.33) backfills at DB50, thirteen DBs -0.01.
- Calais Campbell (BAL, DL): DNP Mon, Full Tue, DNP Wed
  (rest/ribs), no game designation — cleared, and already
  carried healthy on the board. No change.
- No conditional-only quarterback (Dalton, Howard, Mariota,
  Murray, Flacco, Klubnik) was designated his team's starter:
  Geno Smith was Limited Wednesday and coach Aaron Glenn
  reiterated Smith starts if healthy, otherwise Klubnik — no
  designation made. No gradeable starter was ruled out at any
  other position on Wednesday's first reports (Saturday/Sunday
  final designations are still due Thu/Fri).

The board of record is now the 338-player board archived as
board-archive/week17-immutable-final-injury-dec30, superseding
board-archive/week17-immutable-hunter-dec30 (left unchanged).
338 ranked, 332 gradeable (unchanged); public-table
Questionable flags 34 -> 33. The public IDP file was replaced
with the final-injury board: `week17-public-idp-tackle-heavy.csv`
SHA-256 b494589bad3c2f16a81e8cf9c94ba3f7cfefe104e9d1879d4e33200640cf6866.
`week17-public-offense.csv` is unchanged at SHA-256
5662e36b920b16e1a6aac1507cac1aa96bf0cf72e81f23143d5a692124f6bfa7.

Charts: only the DB chart was republished in place. DB ZacNm
is now at version /4/ with Igbinosun at DB50 (8.13) and no
Hamilton row; its public data.csv was verified cell for cell
against the new board's DB table, and the live Substack post
was verified to serve the new version. Every other chart is
unchanged (QB bP4KN /6/, RB UcpsX /6/, WR VGJ0S /5/,
TE 5mnQ6 /4/, DL XiNpK /4/, LB giXnU /4/).

## Dec 31, 2026 — LB role revision (Aaron directed)

Aaron directed a whole new Week 17 board incorporating the LB
role-change audit, before any Week 17 game had been played (the
rankings post is a living document). One board, not two: this is
now the board of record, archived locally as
board-archive/week17-lb-role-revision-dec31, superseding
week17-immutable-final-injury-dec30 (left unchanged).

Method: every LB in the full pool was screened (129 of 129). A
sustained-promotion gate (at least 2 of the team's last 3 games at
75%+ defensive snap share and last-3 mean share at least 20 points
above the earlier baseline), plus a documented injury-replacement
cohort, repriced 9 qualifiers as expected defensive snaps x shrunk
per-snap component rates (k = 150 snaps, last-4 appearance window),
replacing the 80/20 blend for those players only. Changed:
Devin White 10.68 -> 14.82, Easton Mascarenas-Arnold 6.03 -> 14.65,
Cedric Gray 9.72 -> 11.91, Micah McFadden 9.09 -> 11.48,
Kendal Daniels 9.99 -> 11.13, Bryce Boettcher 9.03 -> 10.83,
Wade Woodaz 4.58 -> 10.48, D'Marco Jackson 4.38 -> 9.47,
Smael Mondon Jr. 7.60 -> 8.55. New LB cutoff 8.59 (was 8.34);
Mascarenas-Arnold, Woodaz and Jackson enter the Top 50;
Okereke, Dorian Williams and Drake Thomas drop out. Mondon lands
at pool LB51 (8.55) and was not hand-adjusted in. DL, DB and
offense are unchanged. The calculation is the registered item-14
challenger applied once, live, at Aaron's direction; it is
unvalidated, model.json is unchanged, and the shadow continues.

The public IDP file was replaced with the revised board:
week17-public-idp-tackle-heavy.csv (SHA-256 in the commit).
Charts: only the LB chart was republished in place. LB giXnU is
now at version /5/ and its public data.csv was verified cell for
cell against the revised board. Every other chart is unchanged
(QB bP4KN /6/, RB UcpsX /6/, WR VGJ0S /5/, TE 5mnQ6 /4/,
DL XiNpK /4/, DB ZacNm /4/).

## LB role revision, identity correction (Dec 31, 2026)

Rowdy's round-4 audit found four linebackers (Anthony Hill Jr.,
Ernest Jones, Eric Wilson, Derrick Barnes) linked to wrong GSIS IDs
in the revision scripts' name map (duplicate normalized names in the
local player file), which silently excluded their 3,494 defensive
snaps from the pooled prior. Corrected rerun: prior denominator
51,006 snaps; all nine workload values drop by 0.01 to 0.02 (White
14.80, Mascarenas-Arnold 14.63, Gray 11.89, McFadden 11.47, Daniels
11.11, Boettcher 10.81, Woodaz 10.46, Jackson 9.45, Mondon 8.54).
No rank or Top 50 membership changes; Mondon remains LB51, 0.05
below the 8.59 cutoff. Rowdy independently reproduced the corrected
values and signed off; Aaron approved the corrected board Dec 31.
Board of record: week17-lb-role-revision-corrected-dec31. The LB
chart giXnU is now at version /6/ with the corrected values, verified
cell for cell. The four repaired players all fail the share gate;
their values are unchanged.

## Friday injury ingest, Jan 1, 2027 (before kickoff)

Rowdy packet c678bc1e (friday-noon) was verified against its manifest
(SHA-256 and row counts matched: injuries.csv 869 rows, games.csv 16
rows). Designation-driven changes were applied only for clubs marked
final in the packet: Washington, Jacksonville, Kansas City, the
Chargers, Atlanta, and Minnesota. All other games were still pending
and changed nothing; the Thursday Baltimore at Cincinnati game was
already played and stayed locked as archived.

Status text only; no projection, rank, or Top 50 membership changed:
Bijan Robinson (RB10, 15.18) and Drake London (WR20, 11.23) cleared
from Questionable; Frankie Luvu (LB, 10.52 tackle-heavy) and David
Njoku (TE30, 3.97) cleared from Questionable; Stefon Diggs (WR37,
8.17) is now Questionable, illness; Ventrell Miller (LB, 8.91
tackle-heavy) is now Questionable, knee; Jessie Bates (DB, 9.84
tackle-heavy) stays Questionable with the injury label corrected to
concussion; Travis Hunter (DB, 9.23 tackle-heavy) stays Questionable,
thumb, now on the official final designation. Board: 338 ranked, 332
gradeable, 31 Questionable. Board of record:
week17-immutable-friday-injury-jan01. Charts republished in place:
RB UcpsX /7/, WR VGJ0S /6/, TE 5mnQ6 /5/, LB giXnU /7/, DB ZacNm /5/,
each verified cell for cell against its public dataset.csv.

## Friday-afternoon injury ingest, Jan 1, 2027 (before kickoff)

Rowdy packet f35856c7 (friday-afternoon) was verified against its
manifest (SHA-256 and row counts matched: injuries.csv 1,056 rows,
games.csv 16 rows; previous packet c678bc1e, chain verified).
Designation-driven changes were applied for clubs marked final in the
packet; the Thursday Baltimore at Cincinnati game was already played
and stayed locked as archived. Aaron approved applying the packet.

Officially OUT and removed, with Top 50 backfills by pool order (no
projection values changed): DJ Moore (WR14, 12.40, knee) and DeVonta
Smith (WR17, 12.06, calf) come off, with Devaughn Vele (6.41) and
Adonai Mitchell (6.36) entering at WR49 and WR50; Dawson Knox (TE45,
2.05, ankle/knee) comes off, with Max Klare (1.63) entering at TE50;
Jacob Parrish (DB37 tackle-heavy, 8.65, concussion) comes off, with
Marques Sigle (8.12) entering at DB50. Doubtful: CeeDee Lamb (WR5,
concussion), Jalen Carter (DL tackle-heavy, hand/neck), Michael
Taaffe (DB tackle-heavy, elbow). Cleared from Questionable: Amon-Ra
St. Brown, Dillon Thieneman, Jacob Rodriguez, Colby Parkinson, Denzel
Boston. DJ Wonnum is now Questionable (back). Jahmyr Gibbs stays
Questionable; his injury label is corrected to ankle. Myles Garrett is
officially OUT (knee) but pool-only, below the DL50 cutoff, so he has
no board impact. Board: 338 ranked, 332 gradeable, 23 Questionable, 3
Doubtful. Board of record: week17-immutable-friday-pm-injury-jan01.
Charts republished in place and verified cell for cell against their
public dataset.csv files: WR VGJ0S /7/, TE 5mnQ6 /6/, DL XiNpK /5/,
LB giXnU /8/, DB ZacNm /6/, RB UcpsX /8/ (Gibbs label only); QB
bP4KN /6/ unchanged. The DB chart was rebuilt from the board of
record: the Friday-noon /5/ publish had regressed it to a stale
version still carrying Kyle Hamilton (removed Dec 30) at DB5; /6/
matches the board.
