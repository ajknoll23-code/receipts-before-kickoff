# Receipts Before Kickoff — forecasts and grades

Weekly IDP and offensive fantasy football forecasts, published before kickoff
and graded after the games — including the weeks the model loses.

This repository is the public archive behind the publication at
<https://aaronknoll.substack.com>. Each week's forecast file is committed
before that week's games, so the commit history is the receipt: anyone can
verify what was projected, and when, before checking how it scored.

**What is here:** forecasts, grades, notes, and methodology.
**What is not here:** model code, fitted parameters, or raw source data.

## How to read the files

- `weekNN/forecasts.csv` — that week's published board. Columns:
  - `position` — DL, LB, DB, QB, RB, WR, or TE
  - `rank` — rank within the position (1 is highest projected)
  - `player`, `team` — player name and team abbreviation
  - `projection` — expected fantasy points under the scoring below
  - `designation` — injury designation at publication (`Q` = Questionable,
    `D` = Doubtful; blank = no designation). Players ruled Out or on injured
    reserve are not ranked.
  - Boards list up to 50 players per position; a position may have fewer
    when players are removed for injury or eligibility.
- `weekNN/grades.csv` — added after the week's games: actual points and
  error per player, in the same format.
- `weekNN/notes.md` — publication date, revisions, and a link to the post.
- `scorecard.md` — running summary by week and position, including the
  comparison against the season-points-per-game baseline.
- `methodology.md` — how the rankings are built and evaluated, in plain
  language.

Revisions are never silent: if a published board changes, the change is
committed as its own commit and explained in that week's `notes.md`.

## Scoring summary

Projections use the LOG league scoring preset.

**IDP (DL/LB/DB):** solo tackle 1.5, assisted tackle 0.75, tackle for loss 2,
QB hit 2, sack 3, pass defended 3, forced fumble 3, fumble recovery 4,
interception 6, safety 3, blocked kick 6, defensive/fumble-recovery
touchdown 6. Bonuses of +2 for 10+ total tackles, 2+ sacks, or 3+ passes
defended. (A solo sack stacks tackle + TFL + QB hit + sack = 8.5.)

**Offense (QB/RB/WR/TE):** passing yard 0.04, passing TD 4, interception
thrown −2; rushing attempt 0.2, rushing/receiving yard 0.1, reception 0.5,
rushing/receiving TD 6, two-point conversion 2, fumble lost −2,
fumble-recovery TD 6. Yardage bonuses pay one tier per category:
passing 300+ yards +2 (400+ +3), rushing or receiving 100+ yards +2
(200+ +3).

## Independence

Independent publication. Not affiliated with, endorsed by, or sponsored by
the NFL, any team, or any fantasy platform. No other analyst's rankings,
projections, charts, or role judgments are inputs at any stage. Player and
team names are used for factual identification in rankings.

## Data attribution

Data: nflverse (CC BY 4.0), modified. Snap counts: Pro Football Reference
via nflverse. License: <https://creativecommons.org/licenses/by/4.0/>
