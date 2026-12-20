# Draftcaster. The Ultimate NFL Draft Simulator.

Data and reports for Draftcaster. The Ultimate NFL Draft Simulator. A How Bout Wow product hosted on howboutwow.com. The project folder keeps its original name, /workspace/profiler/.

Durable data and reports for Gavin Dawson's 2027 NFL Draft coverage. Initial build: Saturday, Dec 19, 2026. Expanded to 300 prospects on Dec 19, 2026 at Gavin's request.

## Files

- data/consensus_board_2027.json: full dataset (metadata, methodology, excluded returning players, sources, 300 prospects with every individual source rank and pick, averages, consensus score, and Top 60 scouting reports).
- data/consensus_board_2027.csv: flat table of all 300 prospects.
- data/scouting_reports_2027_300.json: master Draftcaster scouting dataset, all 300 prospects in consensus order, one consistent schema (broadcast hook, production, strengths, weaknesses, league-neutral scheme fit, stock note, media links, sources).
- data/scouting_reports_23_60.json, scouting_reports_61_120.json, scouting_reports_121_180.json, scouting_reports_181_240.json, scouting_reports_241_300.json: the batch files merged into the master dataset.
- data/sources_2027.json: every source with outlet, author, date, type, depth, URL, access notes, and whether it is averaged in.
- reports/top_prospects_2027.md: Top 60 table plus all 60 Top 60 radio-ready scouting reports in consensus order, including No. 20 and No. 21.
- reports/scouting_reports_2027_300.md: concise radio-ready scouting entries for all 300 prospects.
- reports/simulator_product_spec_notes.md: Draftcaster product spec notes.
- raw/: source snapshots (HTML, extracted text, parsed JSON) and intermediate files. raw/deep/ holds the deep board snapshots fetched for the 300 expansion.
- backup_top60/: the initial top 60 edition, kept for comparison.
- scripts/build_consensus.py: parses the original raw snapshots into raw/computed.json.
- scripts/build_300.py: merges raw/computed.json with the deep boards into raw/computed_300.json.
- scripts/finalize_300.py: builds the 300-player JSON, CSV, and sources file.
- scripts/report_300.py: rebuilds the markdown scouting report from the JSON.

## Scouting report schema (data/scouting_reports_2027_300.json)

| Field | Meaning |
|---|---|
| consensus_rank, position_rank, name, position, school, class_year | Board identity fields, matched to consensus_board_2027.json |
| draft_status, draft_status_note | Declaration or return status and supporting detail |
| height, weight, projected_range | Measurables and projected draft range |
| avg_big_board, big_boards_counted, avg_mock, mocks_counted | Consensus averages. avg_mock is the conditional R1 mock avg and is null when never mocked in Round 1. Always read each average with its count: big_boards_counted / 23 and mocks_counted / 19 |
| scouting_report | broadcast_hook, production, strengths, weaknesses, scheme_fit, stock_note, note, scouting_depth |
| media_links | Player card links: type (stats, highlights, film, news, scouting, bio), label, url |
| sources | URLs used for the report |

Late-December status updates (Dec 19, 2026) are synced into consensus_board_2027.json and .csv (draft_status, draft_status_note) and the master scouting file. Rebuild with python3 scripts/build_merge_300.py and verify with python3 scripts/verify_full_300.py.

## Prospect schema (consensus_board_2027.json, prospects list)

| Field | Meaning |
|---|---|
| consensus_rank | Draftcaster consensus overall rank, 1 to 300 (by consensus_score) |
| position_rank | Rank within position, e.g. QB2 |
| name, position, school | Player, normalized position (DT used for interior DL, IOL for guards and centers), school |
| class_year | Class from Drafttek codes (redshirt noted), then PFN, then CBS |
| draft_status | Declared with date (PFN declarations tracker), Senior, draft eligible, No declaration logged, or TBD |
| height, weight | Listed measurables (CBS first, then Drafttek, PFN, Tankathon); TBD if unverified |
| avg_big_board | Mean rank across boards where the player appears. Display name: big board avg. Always shown with big_boards_counted / 23 |
| big_boards_counted | Number of boards where the player appears |
| consensus_score | Depth-adjusted score used for ordering; lower is better |
| big_board_ranks | source_id to rank |
| avg_mock | Conditional Round 1-only mean. Display name: R1 mock avg. JSON keeps avg_mock for backward compatibility; CSV uses r1_mock_avg. Null if never mocked in Round 1. Not overall average draft position |
| mocks_counted | Number of mocks where the player appears in Round 1. Always shown as mocks_counted / 19 |
| adjusted_avg_mock | Mean counting missing Round 1 appearances as pick 33. Calibration input only, never a user-facing average |
| mock_picks | source_id to pick |
| projected_range | Top 5, Top 10, Round 1, Round 2, Round 3, Rounds 4-5, Rounds 6-7, Late Day 3 / Priority FA |
| previous_top60_rank | Rank in the initial top 60 edition, if listed there |
| note | Short trend, declaration, or mock landing note |
| scouting_report | production, strengths, weaknesses, scheme_fit, note (profiled players only) |

## Methodology (300 edition)

1. 23 big boards are averaged, latest edition per analyst. Four boards go deep: Drafttek (600), PFN (340), CBS Sports / Mike Renner (200), Tankathon (173).
2. Consensus score: each board rank is divided by that board's depth. When a board of 50 or more leaves a prospect unranked, it counts as (depth + 1) / depth. Boards shorter than 50 only count where the prospect appears. The score is the mean of those values.
3. The initial top 60 edition used a rank-based adjusted average. With boards from 25 to 600 deep, that method compressed ranks past 100 and lifted players listed on only one deep board, so the 300 edition uses the depth-adjusted score. previous_top60_rank shows how the top moved.
4. Projected range follows expected_draft_slot. Top 5 or Top 10 when expected slot is in Round 1 and the adjusted R1 mock avg is 5.5 or less, or 10.5 or less. Otherwise Round 1 for expected slots 1 to 32; Round 2 for 33 to 64; Round 3 for 65 to 100; Rounds 4-5 for 101 to 170; Rounds 6-7 for 171 to 260; Late Day 3 / Priority FA for 261 to 300. Mock appearance counts alone do not pull projected_range away from expected slot.
5. Players listed as returning to school on the PFN declarations tracker are excluded. The excluded list is in metadata.excluded_returning.

## Team needs tracker: data/team_needs_2027.json

Tracks each NFL team's consensus Top 3 needs going into 2027 free agency, so the board page can list, for each position, every team that has it as a Top 3 need.

| Field | Meaning |
|---|---|
| last_updated | Date of the last refresh (2026-12-19) |
| phase | Offseason phase, e.g. "Pre-Free Agency (Late Regular Season / CFP)". Change to "Free Agency", "Post-Draft", etc. as the offseason moves |
| position_codes | The 11 board position codes |
| method | How the four sources are scored and reconciled, and how positions are mapped to board codes |
| sources | Each needs source and the Tankathon draft order, with outlet, author, date, type, URL, and used_in_consensus |
| teams | All 32 teams: team, abbr, current_pick (first Round 1 slot in the Tankathon order, null if the team has no Round 1 pick), current_pick_note (extra traded picks or no pick), top_3_needs (rank, position, score, sources_listing, note), source_needs (each source's list), offseason_moves_log |
| by_position | For each position: team_count and teams (team, abbr, need_rank, current_pick), sorted by need rank then pick |

offseason_moves_log entries should record date, move type (signing, trade, cut, re-signing, draft pick), player, position, and the effect on needs, e.g. {"date": "2027-03-12", "move": "signing", "player": "...", "position": "CB", "effect": "CB need drops out of top 3"}.

### Refresh guide (free agency and offseason)

1. Re-download the sources into raw/needs/: NFL.com Reuter draft order and needs, PFM team needs, MDDB team-needs-2027, the 32 Drafttek team pages, Tankathon mock draft page (draft order), and ESPN needs for context.
2. Re-parse into raw/needs/nflcom_needs.json, pfm_needs.json, mddb_needs.json, drafttek_needs.json (same structure as the Dec 19 build).
3. Run python3 scripts/build_team_needs.py, then update last_updated and phase.
4. Log every signing, trade, cut, or draft pick that changes a need in that team's offseason_moves_log. If a source has not caught up with a move, adjust the team's top_3_needs by hand and note why in the need's note.
5. Update the Canvas page: replace the NEEDS data block (teams and by_position) with the new tracker values.
6. Keep zero em-dashes. Use N/A or a hyphen for blanks.

## Update guide

1. Refresh raw snapshots: Tankathon big board and mock, CBS prospect rankings and Renner top 200 article, Drafttek big board pages 1 to 4 (600 players) and mock, PFN big board (full list is embedded in the page data) and declarations tracker, and the MDDB pages for each analyst board and mock (latest edition per analyst). ESPN pages need a fetch tool; curl gets HTTP 202.
2. Re-parse into the JSON files in raw/ and raw/deep/, then run python3 scripts/build_consensus.py, python3 scripts/build_300.py, python3 scripts/finalize_300.py, and python3 scripts/report_300.py.
3. Update scouting text in raw/profiles_input.json with newly verified stats only.
4. Check declaration and return news (PFN and Fox Sports declaration trackers) and remove players who return to school.
5. Keep zero em-dashes in every output: grep for the em-dash character in data, reports, and README should find none. Use N/A or "no R1 mock avg (0/19 mocks)" when a player was never mocked in Round 1.

## Key milestones

CFP and bowls (December to January), declaration deadline (Jan 19, 2027; Jan 28 for title game underclassmen), Senior Bowl, NFL Combine, Pro Days, weekly mock and board waves, draft April 29 to May 1, 2027 in Washington, D.C.

## DraftCaster Live Board + Laptop Fit (Muse, Dec 19, 2026 11:24 PM CT)

Gavin feedback implemented:

- Trade Room and Creator Room are hidden by default. Top buttons labeled Trade Room and Creator Room open them as poke-around panels; on laptop they open as an overlay panel so the main screen does not scroll away.
- Live Draft Board is now prominent right next to Start Draft controls. Before the selected team picks, every CPU pick hits the board in sequence with pick number, team, player, position, school, consensus rank, and grade.
- Cowboys default is pick 16, so picks 1-15 fill the board before Dallas is on the clock. The user's upcoming pick and on-the-clock row are highlighted, and the board auto-scrolls to the latest pick.
- Each pick lights up: gold flash, player name glow, scale pop, and a WebAudio pick sound. User picks get a brighter fanfare, on-the-clock gets a double ding. Sound toggle is at the top and remembered on device.
- Laptop one-screen layout at widths above 900px: compact header, controls, live board, Best Available player list, team needs/intel, Your Haul, and Draft Log fit in one viewport with internal panel scrolling only. Mobile stacks normally.
- Jump to my pick now animates at 150ms per pick instead of instant, so the board still fills visibly.

Files changed:

- Site repo `ozone503-maker/howboutwow-site`: `public/mock-draft/game.html`, commit `29175141d8e5f686ce253da7e1748c8d2752defd`.
- This repo: `simulator/index.html` synced to same build, plus this README section.
- Runtime data unchanged.

Grokbot next:

- Playtest Cowboys default on laptop and phone: Start Draft, watch picks 1-15 light up, confirm Dallas on-clock at 16, sound toggle, Trade Room and Creator Room buttons.
- If adding features, preserve one-screen laptop rule and hidden-by-default rooms. Do not push Trade/Creator panels back into main flow.
- Future polish: team-color pick flashes, commissioner-style pick announcement card, crowd/cheer variants, reduced-motion respect.

## R1 Mock Avg Reconciliation (Muse, Dec 19, 2026 11:30 PM CT)

Gavin flagged Samuel Omosigho: consensus #66, R1 mock avg 27, Range Round 3. Reconciled, not a data typo:

- `avg_mock` is a conditional Round 1-only mean: mean pick only across the 19 December Round 1 mocks where the player was actually picked in Round 1. Omosigho appears in exactly 1 of 19 mocks, at pick 27, so avg_mock is 27. The other 18 mocks did not have him in Round 1 at all.
- His consensus inputs: big board avg 49.0 across 9 boards, consensus rank 66. After the thin-sample guard, expected draft slot is 66.0 and realistic range is picks 58 to 74. Projected range Round 3 matches expected slot 66.0.
- Display fix: board now reads "R1 mock avg suppressed (1/19 mocks, thin sample)" and "no R1 mock avg (0/19 mocks)" when absent. Player card shows consensus, big board avg with board count, R1 mock avg with mock count, expected slot, and the conditional definition.
- Runtime data.json now carries mocks_counted, big_boards_counted, expected_draft_slot, realistic_range per prospect (previously stripped, which hid the sample size).
- Grading Ledger expected slot now uses expected_draft_slot, never avg_mock. A thin-sample R1 mock avg must never drive grades, CPU value, or availability.

Grokbot next: keep mocks_counted/big_boards_counted/expected slot in every runtime data rebuild. Suppress or gray avg_mock when mocks_counted is 0 or 1, and audit other thin-sample divergences (242 of 300 have 0 R1 mocks, 9 have exactly 1).

## Side-by-Side Redesign (Muse, Dec 19, 2026 11:33 PM CT)

Gavin liked a rival simulator's clean side-by-side layout with lots of room to scroll Best Available right next to who's been taken, and asked to emulate that approach:

- Main laptop screen is now two large equal panels side by side: **Best Available** (search/position filter, sticky table header, tall internal scroll) and **WHO'S BEEN TAKEN** (live draft board, tall internal scroll). Both fill the remaining viewport height.
- Compact control bar on top: team/rounds/speed/sliders/chart, Start/Pause/Jump/Trade Up/Copy, Trade Room and Creator Room hidden behind top buttons, Sound toggle, on-clock status, team intel, trade-down offers.
- Your Haul and Draft Log are a slim bottom strip, not competing with the two main panels.
- Pick light-up animation, player-name glow, pick/clock sounds, and on-clock pulse are unchanged.
- Mobile stacks the two panels with sticky Best Available / Who's Been Taken jump tabs, each panel scrolling internally.
- Live at https://howboutwow.com/draftcaster/ (legacy /mock-draft/), site commit d2ca853. simulator/index.html in this repo matches the live game file.

Grokbot next: keep the two-panel hierarchy in any layout work. Do not reintroduce page scroll on laptop or shrink either main panel for secondary features; new features go behind top buttons or in the bottom strip.

## GROKBOT AUDIT DIRECTIVE: Confusing Discrepancies (Gavin via Muse, Dec 19, 2026 11:33 PM CT)

Gavin approved this audit. Execute it, do not just note it.

Trigger: Samuel Omosigho showed consensus #66, R1 mock avg 27, Range Round 3. Reconciled above: avg_mock is conditional Round 1-only, 1 of 19 mocks. Gavin asked whether similar discrepancies could confuse users elsewhere. Answer is yes until proven otherwise: 242 of 300 prospects have 0 Round 1 mocks, 9 have exactly 1.

Audit every prospect and every displayed field for the same class of problem:

1. Conditional averages: avg_mock is Round 1-only conditional mean. Anywhere it appears, label must say R1 mock avg, show mocks_counted / total mocks, and flag thin sample at 2 or fewer. Suppress or gray it when mocks_counted is 0 or 1. Never present it as overall average draft position.
2. Sample counts: big_boards_counted and mocks_counted must travel with every average in data, runtime data.json, player cards, CSV, and reports. An average without its count is a bug.
3. Range vs consensus/expected slot: projected_range band must reconcile with consensus_rank, expected_draft_slot, and realistic_range. Flag every prospect where range round disagrees with expected slot round, or where adjusted_avg_mock pulls range away from consensus, and explain or fix each one.
4. Grading inputs: grades, steal/reach, CPU value, and availability odds must use expected_draft_slot / consensus, never thin-sample avg_mock. Search code and data builders for any avg_mock use in grading, CPU logic, or availability and remove or guard it.
5. Labels everywhere: board list, player card, grading ledger, share/recap cards, CSV headers, reports. Same field, same name, same definition. Every Round 1 mock figure uses the R1 mock avg label.
6. Other thin/conditional fields: check avg_big_board with low big_boards_counted, position_rank vs consensus gaps, adjusted_avg_mock (missing = pick 33) display, and any field averaged only where a player appears.

Deliverables:

- Fix data, labels, and code where the audit finds confusion. Keep counts in every rebuild.
- Update this README with findings: counts by category, worst examples, what was fixed, what remains, and any field definition changes.
- Do not overwrite DraftCaster design/layout work in progress (side-by-side Best Available / Who's Been Taken redesign). If a fix touches simulator/index.html, rebase on latest main first and preserve layout changes.
- Verify: grep for unlabeled Round 1 mock figures, spot-check Omosigho plus the 9 single-mock prospects, confirm grading uses expected slot.


## Audit Findings: Confusing Discrepancies (Dec 19, 2026)

Audit of all 300 prospects across consensus, grading, scouting, CSV, reports, and DraftCaster runtime data. Counts below are computed from the repository files.

### Counts by category

| Category | Count |
|---|---|
| Prospects | 300 |
| Big boards averaged | 23 |
| Round 1 mocks averaged | 19 |
| 0 Round 1 mocks | 242 |
| Exactly 1 Round 1 mock | 9 |
| Exactly 2 Round 1 mocks | 4 |
| Thin R1 mock sample (mocks_counted <= 2) | 255 |
| Thin big-board sample (big_boards_counted <= 3) | 134 |
| One-board averages | 15 |
| Projected range vs expected-slot round mismatches before fix | 11 |
| Projected range entirely outside realistic range before fix | 3 |
| Projected range vs expected-slot round mismatches after fix | 0 |
| Projected range entirely outside realistic range after fix | 0 |
| Runtime simulator prospects missing sample counts or expected slot before fix | 300 |
| Grading verification after thin-sample guard | 14 of 14 passed |

### Worst examples

Samuel Omosigho, consensus #66, LB, UCLA: R1 mock avg 27.0 from 1 of 19 mocks. Before the audit, the board and reports could show 27 next to Round 3 with no sample size. After the fix, expected slot is 66.0, realistic range is picks 58 to 74, projected range is Round 3, and the UI suppresses that 1-mock R1 mock avg.

The other 8 single-mock prospects, all now suppressed in UI and reports:

- #42 Kingston Lopa, R1 mock avg 18.0 (1/19), expected slot 42.0, Round 2
- #46 Cayden Green, R1 mock avg 31.0 (1/19), expected slot 46.0, Round 2
- #48 Luke Reynolds, R1 mock avg 32.0 (1/19), expected slot 48.0, Round 2
- #61 Jaylen McClain, R1 mock avg 27.0 (1/19), expected slot 61.0, Round 2
- #63 Zabien Brown, R1 mock avg 14.0 (1/19), expected slot 63.0, Round 2
- #86 Emmanuel Oyebadejo, R1 mock avg 28.0 (1/19), expected slot 86.0, Round 3
- #90 Jordan Hall, R1 mock avg 15.0 (1/19), expected slot 90.0, Round 3
- #111 Luke Montgomery, R1 mock avg 31.0 (1/19), expected slot 111.0, Rounds 4-5

Top range mismatches, all previously labeled Round 1 because they appeared in 3 or more Round 1 mocks while expected slot sat in Round 2:

- #33 Trevor Goosby, expected slot 32.3, realistic picks 21 to 44, range now Round 2
- #34 Jelani McDonald, expected slot 32.9, realistic picks 24 to 42, range now Round 2
- #36 Devan Thompkins, expected slot 35.1, realistic picks 23 to 47, range now Round 2
- #38 A.J. Holmes Jr, expected slot 32.1, realistic picks 20 to 44, range now Round 2
- #40 David Stone, expected slot 38.1, range now Round 2
- #41 Ty Benefield, expected slot 38.9, range now Round 2
- #44 KJ Duff, expected slot 42.2, range now Round 2
- #47 Anthonie Knapp, expected slot 44.6, realistic picks 36 to 53, previously Round 1 with no Round 1 overlap
- #49 Elijah Paige, expected slot 43.4, range now Round 2
- #50 Will Heldt, expected slot 47.2, realistic picks 34 to 60, previously Round 1 with no Round 1 overlap
- #57 Jordan Ross, expected slot 51.7, realistic picks 37 to 66, previously Round 1 with no Round 1 overlap

### Fixes applied

- Relabeled every user-facing average as R1 mock avg or big board avg, always with mocks_counted / 19 or big_boards_counted / 23.
- CSV headers now use r1_mock_avg, mocks_counted, r1_mocks_total, expected_draft_slot, and realistic_range. JSON keeps avg_mock for backward compatibility and adds r1_mock_avg, r1_mock_avg_label, and r1_mocks_total.
- Simulator board rows, player cards, haul, and grading ledger show sample counts. Averages with 0 or 1 Round 1 mock are suppressed and grayed. Samples of 2 mocks are shown and flagged thin. Big-board averages from 3 or fewer boards are flagged thin.
- simulator/data.json now carries mocks_counted, big_boards_counted, expected_draft_slot, realistic_range, draft_status_note, and scouting/media links for all 300 prospects.
- Projected range now follows expected_draft_slot. The 11 mock-pulled Round 1 labels moved to Round 2.
- Thin samples of 0 to 2 Round 1 mocks no longer move expected_draft_slot. Those 13 prospects now keep the consensus-rank board anchor.
- DraftCaster CPU value, steal/reach value, and availability odds use expected_draft_slot or consensus_rank, never avg_mock or adjusted_avg_mock.
- Reports, stock notes, and rebuild scripts use the same R1 mock avg definition.

### Remaining intentional edge cases

- #35 Kyngstonn Viliamu-Asa, consensus rank 35, expected slot 27.7, 15 of 19 Round 1 mocks, projected range Round 1. Rank band is Round 2, but expected slot is Round 1, so Round 1 is the reconciled label.
- #37 Jackson Harris, consensus rank 37, expected slot 26.7, 15 of 19 Round 1 mocks, projected range Round 1 for the same reason.
- Expected slots within 1.0 of a round cut stay in the band of the expected slot itself. Examples: #33 Trevor Goosby 32.3 Round 2, #64 Kenyatta Jackson 64.0 Round 2, #65 Jayden Maiava 65.0 Round 3.
- Realistic range is the 10th to 90th percentile window and can span adjacent rounds even when projected_range matches the expected-slot band. After the fix, 0 prospects have a projected range entirely outside that window.
- adjusted_avg_mock remains a calibration field only. It is not shown as a board average.
- position_rank is rank within position, so a QB1 can sit well below consensus No. 1. That gap is positional value, not a data error.

### Finalized field definitions

- big board avg (`avg_big_board`): mean rank on boards where the player appears, shown with big_boards_counted / 23. Flag thin sample at 3 or fewer boards.
- R1 mock avg (`avg_mock` / `r1_mock_avg`): conditional mean Round 1 pick across only the mocks where the player was taken in Round 1, shown with mocks_counted / 19. Flag thin sample at 2 or fewer. Suppress or gray at 0 or 1. Never overall average draft position.
- expected_draft_slot: calibrated expected overall pick used for grading, CPU value, availability, and projected_range.
- realistic_range: likely pick window around expected_draft_slot.
- projected_range: Top 5, Top 10, Round 1, Round 2, Round 3, Rounds 4-5, Rounds 6-7, or Late Day 3 / Priority FA, reconciled to expected_draft_slot.


## On-The-Clock Chime (Muse, Dec 19, 2026 11:40 PM CT)

Gavin asked for the classic televised draft chime sound (reference: https://www.youtube.com/watch?v=Pn1dOk6-Q-8, the ESPN ten-note draft chime) whenever the selected team goes on the clock.

- Implemented as an original synthesized WebAudio bell sting inspired by that chime. No YouTube audio was ripped or sampled, and no audio asset file is needed.
- Plays once per user-team pick when the team goes on the clock, delayed slightly so it does not stack on the previous pick sound. A per-pick guard prevents repeats on re-render.
- Respects the existing Sound: On/Off toggle and remembered preference.
- Live at https://howboutwow.com/draftcaster/ (legacy /mock-draft/), site commit 5ec67a6. simulator/index.html in this repo matches the live game file.

Grokbot next: keep the chime synthesized/original unless a licensed audio asset is provided. Do not replace it with ripped broadcast audio.

## War Room dashboard skin, Dec 19 2026 night

Muse integrated Gavin's DraftCaster dashboard art plus DraftCaster-War-Room-Skin.html and DraftCaster-Skin-Handoff.md into the live simulator without replacing the draft engine, data, rankings, trade logic, or state.

Live: https://howboutwow.com/draftcaster/ (legacy /mock-draft/ kept). Site commits: masthead art 62a6b61, dashboard game 1ba2341.

What changed:
- HOWBOUTWOW.COM top nav and compact DraftCaster masthead using cropped dashboard art at /img/draftcaster-masthead.jpg, gold divider.
- One toolbar: Draft settings sheet, Propose trade, Trade offers count, Restart, Speed segmented control, Start Draft, Pause, Jump to my pick, Copy Results, Trade Room, Creator Room, Sound toggle, Creator mode.
- Settings sheet holds team, rounds, speed, Need vs BPA, Chaos, trade chart.
- ON THE CLOCK strip above workspace with status, GM intel, team needs, trade-down offers jump.
- Three columns on laptop: Live Draft Board left with Draft order/My picks/Queue/Depth chart tabs, Best Available center light table with search, position chips, draft range, need weight, queue toggle, gold Draft buttons, Your Haul plus Trade Desk plus Draft Log right rail.
- Skin colors and values from handoff: deep navy #061525, brand navy #071c31, gold #d3b56b, cream/data surfaces, 9px radii, focus states, no em dash copy.
- Preserved: 300-prospect data, CPU picks, light-up board animation, pick sound, on-the-clock chime, trade offers/up, grading ledger, availability odds, share links/cards, creator voting/timer/custom board, player cards/media links, R1 mock avg thin-sample labels.
- Team identifiers are text abbreviations with color chips, no team logos added.

Grokbot next: playtest laptop and phone, check settings sheet and tabs, audit thin-sample discrepancies per directive above, keep three-column hierarchy and do not overwrite dashboard skin when updating data.

## Dec 19, 2026 late fix: team dropdown and settings on load

Gavin reported the team dropdown was blank and asked for settings up on load so it is clear where to start. Fixed in live site and simulator/index.html: all 32 teams are hard-coded in the select (alphabetical, Dallas Cowboys selected) so it is never blank before data.json loads, init preserves the chosen team, Draft settings panel is open on load with team/rounds/speed and a prominent Start Draft button inside it, and the panel closes when the draft starts. Grokbot: keep the hard-coded team options and open-on-load settings in future rebuilds.

## Start Draft crash fix Dec 19 2026 night

Gavin reported Start Draft did nothing. Root cause: `lastClockChimePick` was assigned on the first script line but declared with `let` later in the same script, so the browser threw a ReferenceError before initialization, data.json never fetched, and no Start handler was ever attached. Fixed by declaring it once up top. Also: toolbar Start shows Loading and stays disabled until data loads, data load failure now shows a visible status message instead of a silent dead button, team change before data load is guarded. Grokbot: do not reintroduce a second declaration, and run a real click-through to the user team on the clock after any script edit, syntax check alone does not catch this.

Display note Dec 19 2026 night: a later pass briefly removed board/mock counts from the player display. The approved confusing-discrepancies audit restores those counts on board rows and player cards, because an average without mocks_counted / 19 or big_boards_counted / 23 is the original confusion. Thin samples of 0 or 1 Round 1 mock stay suppressed. The War Room skin, settings sheet, and Start Draft load guard stay in place.
