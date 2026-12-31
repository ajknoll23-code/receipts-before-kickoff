# Receipts Before Kickoff: injury data handoff

Rowdy owns public-source NFL injury reports; Sparky owns projection updates, charts, draft writing, public grading and publication. This separates research from the live model. Aaron approved automatic GitHub delivery; Substack/X publication stays subject to Aaron's exact-text approval until he explicitly changes that rule.

## Schedule (America/Phoenix)

- Wednesday 12:00 PM: week-opening report, latest practice, reserve and confirmed availability. If Wednesday practice reports have not arrived, say pending; do not invent them.
- Friday 12:00 PM: compare with Wednesday; capture final designations and role changes as available, marking Friday practices/finals still pending. Include already played Thursday data as historical, not prospective.
- Sunday: start 90 minutes before the first Sunday kickoff (normally 9:30 AM Arizona in standard time, 8:30 AM during daylight time; international and flexible schedules may differ). Friday's task verifies the official Sunday kickoff and adjusts Sunday's scheduled run if necessary. Official inactives for later games are pending until announced. Never infer final active status.
- Only during a live NFL regular-season week for which RBK is preparing forecasts. Week 17 also has authorized extra Thursday/Saturday championship checks. Preserve them. Offseason checks stay quiet; no fictional games or preseason projections.

## Read and pin the packet

Public data only, separate branch `rbk-matchup-data` in `ajknoll23-code/receipts-before-kickoff`. Read:
https://github.com/ajknoll23-code/receipts-before-kickoff/blob/rbk-matchup-data/injury-data/latest.json

Use the immutable path referenced by latest.json. Verify SHA-256 of PDF, CSV and games CSV before processing. Do not assume the latest packet covers every game, or that the source's absence implies a player is healthy.

Each packet contains:
- `report.pdf`: full public-source NFL report, with sources and dates and no private LOG lineup advice, subscription data or personal info.
- `injuries.csv`: one row per player/status observation. Header: season,week,game_id,team,opponent,player_name,gsis_id,position,record_type,status,injury,practice,observed_at_utc,certainty,source_url,notes. Valid record_type: game_status, gameday_status, practice, transaction, reported_status, role_note. Certainty: official, reported, unresolved. Status vocabulary for game_status: OUT, DOUBTFUL, QUESTIONABLE, NO_DESIGNATION; gameday_status: INACTIVE, ACTIVE; practice: DNP, LP, FP; transaction: IR, PUP, NFI, ACTIVATED, SUSPENDED, OTHER; reported_status: REPORTED_OUT, REPORTED_DOUBTFUL, REPORTED_QUESTIONABLE, REPORTED_ACTIVE, OTHER; role_note: PROJECTED_REPLACEMENT, CONFIRMED_STARTER, CONDITIONAL, OTHER. A missing observation is not an active player. Only explicit official evidence supports INACTIVE, ACTIVE or OUT. Unknown ID stays blank; join exact GSIS if known, otherwise require unambiguous name/team, and quarantine conflicts.
- `games.csv`: season,week,game_id,away_team,home_team,kickoff_at_utc,gameday_inactives_status,source_url. Status: official_complete, partial, pending, played. No later-game list becomes complete by assumption.
- `manifest.json`: schema_version, packet_id, season/week, phase, captured_at_utc, published_at_utc, observation_scope, files (path, bytes, SHA-256, rows if CSV), status counts, evidence/source URLs and explicit limitations. Latest is the exact immutable manifest. A seed carried forward from an earlier report may have limited CSV scope; it is labeled and must not be mistaken for complete structured coverage.

Observation time is report cutoff, not the actual injury onset; include source timestamp if reported in notes. Preserve different observations (e.g. IR and practice return) independently. A new report is not an edit of the prior one. If sources disagree, flag the conflict rather than silently promote a reported status. A new timestamp/packet must never overwrite a historical pre-kickoff board. No target-week actual results used in forecast changes. Use current official status to exclude/annotate, apply only already approved role-replacement rules, and log all changes before kickoff with packet ID. Preserve baseline and updated immutable board versions and publish charts/draft using the verified version.

Rowdy sends Aaron the full private PDF and concise relevant LOG advice separately. No raw LOG or paid inputs in this public branch. Sparky can ingest automatically; after verifying freshness and completeness, prepare refreshed charts and article draft and ask Aaron to approve exact publication text. If coverage is stale, hold the affected portion and flag it. Never publish an article solely because a data packet was uploaded.
