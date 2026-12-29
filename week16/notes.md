# Week 16, 2026 notes

- Published Dec 23, 2026, before the first Week 16 kickoff (Thu Dec 24,
  2026). The board was built Tue Dec 22, 2026 and held at the gate
  pending a full injury audit; Aaron released it Wed Dec 23, 2026 with
  the 4 verified-out players below removed. Week 16 will be graded
  against this released board.
- `forecasts.csv` is the released Week 16 board: 335 players across
  DL, LB, DB, QB, RB, WR, TE (50 per position except QB, 37, and LB,
  48). Players ruled Out or on injured reserve are not ranked;
  Questionable and Doubtful designations are shown in the
  `designation` column.
- Removed at release (verified out, two or more independent signals
  each, per the Dec 22, 2026 injury audit): Mason Rudolph (QB, PIT,
  Grade 3 hamstring strain, out multiple weeks; Will Howard starts),
  Joe Milton III (QB, PHI, high ankle sprain; Tanner McKee starts),
  Alex Singleton (LB, DEN, aggravated ankle injury, injured reserve
  reported), and CJ Allen (LB, IND, hamstring, placed on injured
  reserve Dec 22, season over). Nobody else was removed, nobody was
  added, and no projection changed; ranks were renumbered inside each
  position group.
- Scoring systems in this file: IDP projections use the model's LOG
  IDP preset and offense projections use log_offense, the same systems
  as the Week 14 and Week 15 forecast files. The public Substack
  tables present the IDP board under tackle-heavy scoring, so IDP
  numbers differ between the two surfaces by design.
- Grades will be added after the week completes and summarized in
  `../scorecard.md`.

## Correction — Dec 29, 2026

- The `forecasts.csv` committed on Dec 23, 2026 held the Tuesday
  board in the model's LOG scoring systems (LOG IDP and log_offense,
  335 players). That file has been replaced. The scoring description
  in the bullet above applied to that superseded file only.
- The board of record for Week 16 is the final public board behind
  the published Substack rankings charts, including the Dec 25, 2026
  injury-report updates: 332 players (32 QB, 50 each at RB, WR, TE,
  DL, LB and DB), with offense projections under the public half-PPR
  preset and IDP projections under the public tackle-heavy preset.
  `forecasts.csv` now carries that board, and every projection in it
  was verified row by row against the projections the Week 16 grades
  were computed from.
- The Week 16 results grades in `grades.csv` (326 players) were
  computed against this final public board, not against the Tuesday
  LOG board.
- Six players on the board never took the field and were removed
  from grading under Aaron's rules, each verified two ways — on his
  team's official inactive list and with zero snaps in the final
  snap counts: Chase Brown (RB, CIN), Darren Waller (TE, CAR),
  Pat Freiermuth (TE, PIT), Michael Mayer (TE, LV), Jeremy Chinn
  (DB, LV) and Travis Hunter (DB, JAX). They remain in
  `forecasts.csv` because they were on the published board; they are
  simply not graded.
