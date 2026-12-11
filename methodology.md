# Methodology

Our rankings are built from public data only. Play-by-play, weekly box scores, schedules, player IDs, and injury reports come from nflverse releases (CC BY 4.0); snap counts are Pro Football Reference data distributed through nflverse and credited as such. No other analyst's rankings, projections, charts, or role judgments are inputs at any stage.

Defensive tackles are counted from play-by-play credits on non-special-teams plays; special-teams tackles are tracked in separate fields and never inflate a player's defensive tackle rate. Each scoring preset states explicitly whether special-teams tackles count toward points and toward any tackle bonus, so the convention is visible rather than buried in a data field. Snap share is the player's share of his team's defensive snaps in that game. Role-change flags compare a player's current snap share with his prior games — they measure observed workload, not alignment or play-calling assignments, which we do not publish without a directly sourced charting feed.

Projections start from a simple, verifiable baseline (season scoring average under your league's preset). Historical replays covering Weeks 5 and later were used to make model decisions, so they describe how the tested versions performed on those weeks; ideas that failed in replay — including opponent matchup adjustments — are documented and left out. Starting in Week 15, forecasts are archived before kickoff and graded against the season-points-per-game baseline under predeclared scoring and lineup formats, including the weeks we lose. Top-24/Top-31 points are rankings benchmarks, not legal lineup points, unless both methods chose from the same rosters under the actual slot rules.

Offensive projections at running back, wide receiver, and tight end separate touchdown points from the rest of scoring; touchdown production is shrunk toward the position average, more strongly for players with fewer games, for the same reason. At quarterback the same change made historical replay worse, so it is not used there.

Defensive projections separate tackle points from splash plays (sacks, interceptions, forced fumbles, touchdowns). Splash production is shrunk toward the position average, more strongly for players with fewer games, because a few big plays early in a season are weak evidence about the next game; tackle production is not shrunk this way. This change was tested in historical replay before adoption and is documented with the other model decisions, including the ideas that failed.

Data: nflverse (CC BY 4.0), modified. Snap counts: Pro Football Reference via nflverse. License: <https://creativecommons.org/licenses/by/4.0/>

Role-change alerts flag observed snap-share swings (for example, a
jump of 20+ percentage points to a majority share) with the old
share, new share, and snap count shown. They describe workload
that already happened; they do not by themselves move a
projection, and we track whether each change persists into the
next game.

Returning players are shown according to what is known at publication. A player in his first game back with unclear availability or workload appears as a watchlist row ("If active") with a workload-based estimate; that conditional estimate is graded on games he was active, with his inactive rate reported alongside. A player who has returned and shown starter-level work is ranked normally with a "Recently returned" flag and his observed workload shown; he stays in the main grade, including a zero if he is a late inactive, and returners are also reported as their own cohort. A confirmed inactive is out of start/sit consideration. Published boards are archived with timestamps, including any board revised under the returner exception.

Defensive backs are presented in tiers rather than bare ranks.
In historical replay our DB Top-12 hit rate is about 11% (about
4.6% for a random Top 12, about 8.3% for the season-PPG
baseline), and DB projections typically compress into one or two
tiers — exact ranks would imply precision the evidence does not
support. Each DB shows expected points, a 25th–75th percentile
range from historical projection errors (roughly half of actual
scores landed inside it in out-of-sample checks), the share of
his points coming from tackles, and a flag when his production
depends heavily on splash plays (interceptions, passes defended,
sacks, turnovers, defensive TDs). The deterministic ordinal
ranking is kept in the archived forecast and used for grading.

Early-season rankings (Weeks 1–4) use a preseason prior: the
previous two seasons' production, shrunk toward a position
average, blended with current-season production as games
accumulate. In historical replay of 2025–2026 Weeks 1–4 that
prior outscored both prior-season points per game and
current-season points per game on rankings-benchmark points at
IDP positions; it is frozen for a live test next September, and
rookie forecasts under it run high on average, which we state
rather than hide.
