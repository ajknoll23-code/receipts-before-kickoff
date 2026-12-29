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
