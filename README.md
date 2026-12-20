# DraftCaster: The Ultimate NFL Draft Simulator

Durable DraftCaster workspace for How Bout Wow. DraftCaster: The Ultimate NFL Draft Simulator. This repository holds the consensus board, team needs, GM tendencies, trade math, grading calibration, product research, and rebuild scripts that power the simulator on [howboutwow.com](https://howboutwow.com).

Last data refresh: Saturday, December 19, 2026 (CT). Initial repository sync: December 19, 2026.

## Product Vision and Brand

**DraftCaster: The Ultimate NFL Draft Simulator** is a fan-facing How Bout Wow product hosted on `howboutwow.com/draftcaster/` (legacy route `/mock-draft/` also works). The goal is to drive traffic and growth by giving draft fans a simulator that teaches real front-office thinking while they play.

The product educates fans while they simulate by surfacing real front-office intelligence on screen:

- GM tendencies (trade frequency, trade-up vs trade-down lean, trench vs skill build, QB urgency)
- Real trade chart math (Rich Hill, Jimmy Johnson, Fitzgerald-Spielberger / OTC)
- Historical NFL trade comps for similar jumps
- Prospect availability odds at the user's next pick
- Live team-need shifts as picks and trades land

The brand promise is a clean, broadcast-ready draft room that looks like How Bout Wow coverage, with How Bout Wow in front of every creator audience that streams or recaps a mock.

## Core Product Spec and Differentiators

### Educate while they simulate

Every draft should teach. On-screen intelligence includes:

- Named GM trade and positional tendencies, such as Nick Caserio's 3.17 trade-ups per draft or Dallas's 54% trench share in Rounds 1-3
- Live chart math on every offer, using the chart the user selected
- Real historical NFL trade comps for the jump being discussed
- Prospect availability odds at the next user pick
- Live team-need updates as the board moves

### Player cards with media, stats, and news

Player cards carry curated film, highlight, and game cutup links, college stats, and relevant news or scouting stories.

| Tier | Coverage |
|---|---|
| Top 100 to 150 | Curated, verified film, highlight, cutup, stats, and story links |
| 151 to 300 | Clean deep links, upgraded as players rise on the board |
| Refresh cadence | Links refresh alongside board updates |

The current durable board already stores measurables, class year, draft status, consensus ranks, mock averages, projected range, and 58 radio-ready scouting reports covering Top 60 ranks 1-19 and 22-60. Ranks 23 to 60 now include verified 2026 stats, 3 strengths, 3 weaknesses, scheme fit, stock/declaration notes, and 6 to 8 live-checked ESPN/Tankathon/YouTube/scouting/news links per player. Ranks 20 and 21 remain unprofiled, matching the prior packet. Media and news links for ranks 1-22 and 61-300 are the next product layer on top of that board.

### Creator Mode (16:9 Broadcast / Screen-Share Layout)

Creator Mode is a one-click toggle into a clean, high-contrast 16:9 layout built for YouTube, Twitch, and podcast screen shares.

- Toggleable webcam safe zone (bottom-left or bottom-right) so the host camera never covers player names, grades, or trade buttons
- Clean broadcast branding: top bar / lower-third "Powered by How Bout Wow" watermark
- Spotlight prospect and live trade-offer stage, with chart math and NFL comps side by side
- Persistent team haul and grade sidebar
- One-click 16:9 YouTube recap export and 9:16 Shorts / TikTok recap export

### Draft Controls and Full Competitor Parity

The simulator matches the standard control set fans already expect, then adds How Bout Wow intelligence on top.

| Control | Spec |
|---|---|
| Draft speed | Slow (pick-by-pick), Medium, Fast, Instant Jump to the user's next pick, plus Pause / Resume at any moment |
| Rounds | 1 to 7 selectable rounds |
| Team control | Single-team, multi-team, or full 32-team control, plus multiplayer / creator rooms |
| Board selector | How Bout Wow 300-player Consensus Board, public presets, host / creator boards, or custom CSV import |
| Realism vs Chaos | Slider using the Realistic vs Chaos anti-cheese trade and board-variance rules |
| Need vs BPA | Weighting slider from team need to best player available |
| Trades | Trade frequency slider, trade value chart selector (Rich Hill, Jimmy Johnson, OTC), CPU-to-CPU trade toggle, future-pick trade toggle |
| Comp picks | Compensatory picks toggle |
| Draft order | Custom draft order and manual trade-override setup |
| Pick timer | Off, or customizable seconds for live / creator rooms |
| Sharing | Shareable draft result links |

### Teardown highlights that shape the build

A December 19, 2026 teardown of current 2027-cycle simulators (PFN, PFF, NFL Draft Buzz, MDDB, Fanspeak, StickToTheModel, Mock Draft Hero, and others) found a consistent gap: fans want transparent, realistic trades, distinct GM personalities, living boards, in-draft scouting, explainable grades, and creator-ready sharing.

Highest-leverage differentiators this product is built to own:

1. Transparent, realistic trade pricing both ways, with Ask Price quotes and a realistic-trades-only mode
2. Distinct CPU GM personalities drawn from named front-office history
3. Consensus plus custom boards with a visible last-updated stamp
4. Explainable grading that respects need and resists late-round BPA gaming
5. Creator and audience war rooms with broadcast-ready recaps
6. Full roster context as the product grows (cap, contracts, veterans in trades)
7. Clean, ad-light experience with link sharing

User complaints that the engine is designed to answer: opaque or overly generous CPU trades, paywalled later rounds, stale boards, CPU teams drafting positions they do not need, and grades that reward best-available picks over need.

Full research lives in `reports/mock_draft_simulator_review.md`. Product notes live in `reports/simulator_product_spec_notes.md`. An interactive canvas version of the teardown lives in `reports/mock_draft_simulator_teardown.canvas.tsx`.

## Verified snapshot (December 19, 2026)

| Dataset | Verified count |
|---|---|
| Consensus prospects | 300 |
| Big boards averaged | 23 |
| Round 1 mock drafts averaged | 19 |
| Source records | 52 (42 averaged in) |
| Returning players excluded | 14 |
| Radio-ready scouting profiles | 58 (Top 60 ranks 1-19 and 22-60; ranks 20 and 21 still unprofiled) |
| Projected 7-round picks | 257 (224 standard + 33 projected compensatory) |
| Traded picks in the projected order | 65 |
| NFL teams | 32 |
| Weighted needs per team | 6 (192 team-need rows) |
| Consensus Top 3 Pre-2027 FA needs | 3 per team (96 rows) |
| GM tendency profiles | 32 |
| Historical trade rows | 249 (230 draft-day trades from 2020-2026, plus 19 Round 1 supplements from 2017-2019) |
| Trade value chart slots | 262 (Rich Hill, Jimmy Johnson, OTC) |
| Historical on-screen trade comps | 21 |
| Expected-slot calibration rows | 300 |
| Grading verification checks | 14 of 14 passed |

Pick counts by round in the projected 2027 order: Round 1 = 32, Round 2 = 32, Round 3 = 36, Round 4 = 37, Round 5 = 43, Round 6 = 41, Round 7 = 36.

## Complete Repository Data and Reports Inventory

### `data/`

| File | Purpose | Key counts |
|---|---|---|
| `data/consensus_board_2027.json` | Full 2027 Profiler consensus dataset: metadata, methodology, excluded returning players, sources, and every prospect with source ranks, mock picks, averages, consensus score, scouting reports where profiled, and media links for ranks 23-60 | 300 prospects, 52 sources, 23 boards averaged, 19 mocks averaged, 58 scouting reports, 38 players with 6 to 8 media links, 14 excluded returnees |
| `data/scouting_reports_23_60.json` | Standalone export of the 38 verified scouting reports for consensus ranks 23-60, including broadcast hooks, 2026 production, 3 strengths, 3 weaknesses, league-neutral scheme fit, stock/declaration notes, 6 to 8 live-checked media links, and sources | 38 reports |
| `data/consensus_board_2027.csv` | Flat table of the same 300-player board for spreadsheet and CSV import | 300 rows, 18 columns |
| `data/sources_2027.json` | Every board, mock, and consensus reference with outlet, author, date, type, depth, URL, access notes, and whether it is averaged in | 52 sources (24 big boards, 24 mock drafts, 4 consensus references); 42 averaged in |
| `data/team_needs_2027.json` | 32-team needs tracker: consensus Top 3 Pre-2027 FA needs, source lists, by-position index, weighted needs, and offseason move log schema | 32 teams, Top 3 needs each, 6 weighted needs each, 11 position codes, phase Pre-Free Agency |
| `data/team_needs_2027.csv` | Flat weighted-needs table used by the simulator and grading engine | 192 rows (32 teams x 6 weighted needs), 96 rows flagged as consensus Top 3 |
| `data/draft_picks_2027.json` | Projected 2027 7-round pick inventory with current owner, original owner, trades, compensatory markers, and chart values | 257 picks, 224 standard, 33 projected comps, 65 traded, 32 team buckets |
| `data/draft_picks_2027.csv` | Flat pick inventory for the draft order engine | 257 rows, 15 columns |
| `data/gm_tendencies_2027.json` | 32-team GM personality database: verified GMs, stats windows, simulator sliders, verified tendencies, and draft-day trade logs | 32 teams |
| `data/gm_tendencies_2027.csv` | Flat GM tendency table for CPU drafting and trading | 32 rows, 45 columns |
| `data/trade_value_charts.csv` | Pick values for Rich Hill, Jimmy Johnson, and Fitzgerald-Spielberger / OTC | 262 picks, 4 columns |
| `data/historical_trades_2020_2026.csv` | Priced historical draft trades used for comps, overpay ratios, and anti-cheese benchmarks | 249 rows, 48 columns |
| `data/trade_pricing_2027.json` | Historical trades and anti-cheese pricing database: charts, market benchmarks, QB trade-up premium, future-pick discount curve, 21 on-screen comps, and engine guardrails | 262 chart rows, 249 trade-log rows, 21 comps |
| `data/expected_slot_calibration_2027.csv` | Per-prospect expected draft slot, board spread, realistic range, and availability odds | 300 rows, 27 columns |
| `data/grading_calibration_2027.json` | Expected-slot calibration, positional value, round weights, anti-gaming rules, grading ledger spec, on-screen templates, and verification scenarios | 300 prospects, 7 round weights, 5 anti-gaming rules, 14 of 14 checks passed |

### `reports/`

| File | Purpose | Key counts |
|---|---|---|
| `reports/top_prospects_2027.md` | Radio-ready scouting packet: Top 60 table plus full profiles. Ranks 23-60 include verified 2026 stats, 3 strengths, 3 weaknesses, scheme fit, stock/declaration notes, and 6 to 8 live-checked ESPN/Tankathon/YouTube/scouting/news links per player | Top 60 table, 58 scouting profiles |
| `reports/gm_tendencies_summary_2027.md` | Readable GM tendency briefing: most active traders, trade-up and trade-down leaders, trench builders, Cowboys and Steelers profiles, and all 32 slider rows | 32 teams |
| `reports/simulator_product_spec_notes.md` | Product spec notes for DraftCaster: education pillar, player cards, Creator Mode, and draft controls | 4 core pillars |
| `reports/mock_draft_simulator_review.md` | Full competitor teardown and improvement blueprint, with feature table, user feedback, and sources | 9 simulators in the comparison table, plus challenger notes |
| `reports/mock_draft_simulator_teardown.canvas.tsx` | Interactive canvas version of the teardown for side-by-side review | Core and challenger simulator cards, praise and complaint quotes |

### `scripts/`

These rebuild scripts were written against the original Profiler workspace (`/workspace/profiler/`). Durable outputs now live in this repository. Raw snapshots (`raw/`) are outside this sync.

| File | Purpose |
|---|---|
| `scripts/build_consensus.py` | Parses original raw board and mock snapshots into the first consensus compute file |
| `scripts/build_300.py` | Extends the consensus to 300 prospects using deep boards (Drafttek 600, PFN 340, CBS Renner 200, Tankathon 173) |
| `scripts/finalize.py` | Builds the earlier top-60 dataset, CSV, sources file, and markdown report |
| `scripts/finalize_300.py` | Builds the 300-player JSON, CSV, and sources file from the 300-player compute output |
| `scripts/report_300.py` | Rebuilds `reports/top_prospects_2027.md` from `data/consensus_board_2027.json` |
| `scripts/verify_reports_23_60.py` | Verifies the 38 ranks 23-60 scouting reports: completeness, standalone export match, markdown coverage, zero em-dashes, and live media-link checks |
| `scripts/build_team_needs.py` | Builds `data/team_needs_2027.json` from parsed needs snapshots |
| `scripts/build_weighted_needs_2027.py` | Adds 6 weighted needs per team and writes `data/team_needs_2027.csv` |
| `scripts/build_draft_picks_2027.py` | Builds the 257-pick 2027 inventory JSON and CSV, including trades, comps, and chart values |
| `scripts/gm_parse_drafts.py` | Parses Wikipedia 2020-2026 draft pages into pick records |
| `scripts/gm_extract_trades.py` | Extracts draft-day and pre-draft trade text from those draft pages |
| `scripts/gm_classify_trades.py` | Classifies extracted trades by type, direction, and assets |
| `scripts/gm_schools.py` | Maps college programs to conferences for Power 4 share stats |
| `scripts/gm_compute.py` | Computes per-team GM window stats from picks, trades, RAS, and schools |
| `scripts/gm_build_outputs.py` | Writes `data/gm_tendencies_2027.json` and `.csv`, including simulator sliders |
| `scripts/gm_report.py` | Rebuilds `reports/gm_tendencies_summary_2027.md` from the GM JSON |
| `scripts/tp_parse_trades.py` | Parses historical trade text into structured assets for pricing |
| `scripts/tp_price.py` | Loads and extends Rich Hill, Jimmy Johnson, and OTC charts through pick 262, then prices trades |
| `scripts/tp_analyze.py` | Computes market benchmarks, QB premiums, and future-pick discount observations |
| `scripts/tp_build_outputs.py` | Builds priced trade records, future-pick observations, and chart tables |
| `scripts/tp_write_csv.py` | Writes `data/historical_trades_2020_2026.csv` and `data/trade_value_charts.csv` |
| `scripts/tp_assemble_json.py` | Assembles comps, guardrails, and the full `data/trade_pricing_2027.json` payload |
| `scripts/tp_write_json.py` | Writes the trade pricing JSON from assembled analysis outputs |
| `scripts/grading/calib_lib.py` | Expected-slot, variance, and availability calibration library for the 300-player board |
| `scripts/grading/grading_engine.py` | Explainable anti-gaming grading ledger: value, need, positional value, and trade surplus |
| `scripts/grading/build_grading_calibration_2027.py` | Builds `data/grading_calibration_2027.json` and `data/expected_slot_calibration_2027.csv` |
| `scripts/grading/order.json` | Cached expected-slot order for all 300 prospects, used by grading exploration scripts |
| `scripts/grading/explore_draft.py` | Exploration helper that writes the expected-slot order cache |
| `scripts/grading/explore_map.py` | Maps source board ranks onto consensus ranks to inspect calibration fit |
| `scripts/grading/explore_grade.py` | Prints sample class grades while tuning the ledger |
| `scripts/grading/explore_cases.py` | Runs named grading case studies against the engine |
| `scripts/grading/explore_cheese.py` | Tests late BPA cheese scenarios against class-grade caps |
| `scripts/grading/explore_cheese2.py` | Additional anti-cheese grading checks |
| `scripts/grading/explore_cheese3.py` | Additional anti-cheese grading checks |
| `scripts/grading/show_fn.py` | Pretty-prints a graded class and per-pick ledger for manual review |

## Consensus board: schema and methodology

### Prospect schema (`consensus_board_2027.json`, `prospects` list)

| Field | Meaning |
|---|---|
| `consensus_rank` | Profiler consensus overall rank, 1 to 300 (by `consensus_score`) |
| `position_rank` | Rank within position, e.g. QB2 |
| `name`, `position`, `school` | Player, normalized position (DT used for interior DL, IOL for guards and centers), school |
| `class_year` | Class from Drafttek codes (redshirt noted), then PFN, then CBS |
| `draft_status` | Declared with date (PFN declarations tracker), Senior, draft eligible, No declaration logged, or TBD |
| `height`, `weight` | Listed measurables (CBS first, then Drafttek, PFN, Tankathon); TBD if unverified |
| `avg_big_board` | Mean rank across boards where the player appears |
| `big_boards_counted` | Number of boards where the player appears |
| `consensus_score` | Depth-adjusted score used for ordering; lower is better |
| `big_board_ranks` | `source_id` to rank |
| `avg_mock` | Mean Round 1 pick across mocks where the player appears; null if never mocked in Round 1 |
| `mocks_counted` | Number of mocks where the player appears in Round 1 |
| `adjusted_avg_mock` | Mean counting missing Round 1 appearances as pick 33 |
| `mock_picks` | `source_id` to pick |
| `projected_range` | Top 5, Top 10, Round 1, Round 2, Round 3, Rounds 4-5, Rounds 6-7, Late Day 3 / Priority FA |
| `previous_top60_rank` | Rank in the initial top 60 edition, if listed there |
| `note` | Short trend, declaration, or mock landing note |
| `scouting_report` | production, strengths, weaknesses, scheme_fit, note (profiled players only). Ranks 23-60 also store broadcast_hook and stock_note |
| `media_links` | 6 to 8 live-checked stats, film, highlights, news, and scouting links (ranks 23-60) |
| `sources` | Source URLs used to verify the scouting report (ranks 23-60) |

### Methodology (300 edition)

1. 23 big boards are averaged, latest edition per analyst. Four boards go deep: Drafttek (600), PFN (340), CBS Sports / Mike Renner (200), Tankathon (173).
2. Consensus score: each board rank is divided by that board's depth. When a board of 50 or more leaves a prospect unranked, it counts as (depth + 1) / depth. Boards shorter than 50 only count where the prospect appears. The score is the mean of those values.
3. The initial top 60 edition used a rank-based adjusted average. With boards from 25 to 600 deep, that method compressed ranks past 100 and lifted players listed on only one deep board, so the 300 edition uses the depth-adjusted score. `previous_top60_rank` shows how the top moved.
4. Projected range: Top 5 or Top 10 when the adjusted mock average is 5.5 or less, or 10.5 or less. Otherwise Round 1 for ranks 1 to 32 or players in 3 or more Round 1 mocks; Round 2 for ranks 33 to 64; Round 3 for 65 to 100; Rounds 4-5 for 101 to 170; Rounds 6-7 for 171 to 260; Late Day 3 / Priority FA for 261 to 300.
5. Players listed as returning to school on the PFN declarations tracker are excluded. The excluded list is in `metadata.excluded_returning`.

### Scouting report editorial rule

All player scouting reports are strictly league-neutral. Scheme fit is described in general football terms and is not tied to any single team's coordinator or scheme, so fans of all 32 teams get clean, unbiased intel.

## Team needs tracker

`data/team_needs_2027.json` tracks each NFL team's consensus Top 3 needs going into 2027 free agency, plus 6 weighted needs per team for CPU drafting and grading.

| Field | Meaning |
|---|---|
| `last_updated` | Date of the last refresh (2026-12-19) |
| `phase` | Offseason phase, currently "Pre-Free Agency (Late Regular Season / CFP)". Change to "Free Agency", "Post-Draft", and later phases as the offseason moves |
| `position_codes` | The 11 board position codes |
| `method` | How the four sources are scored and reconciled, and how positions are mapped to board codes |
| `sources` | Each needs source and the Tankathon draft order, with outlet, author, date, type, URL, and `used_in_consensus` |
| `teams` | All 32 teams: team, abbr, current_pick, current_pick_note, top_3_needs, source_needs, offseason_moves_log, source_needs_full, weighted_needs |
| `by_position` | For each position: team_count and teams (team, abbr, need_rank, current_pick), sorted by need rank then pick |
| `weighted_needs` | Rank, position, weight (0-100), raw_score, tier, sources_listing, role_note, source_detail |

`offseason_moves_log` entries should record date, move type (signing, trade, cut, re-signing, draft pick), player, position, and the effect on needs, e.g. `{"date": "2027-03-12", "move": "signing", "player": "...", "position": "CB", "effect": "CB need drops out of top 3"}`.

### Refresh guide (free agency and offseason)

1. Re-download the sources: NFL.com Reuter draft order and needs, PFM team needs, MDDB team-needs-2027, the 32 Drafttek team pages, Tankathon mock draft page (draft order), and ESPN needs for context.
2. Re-parse into the needs snapshot JSON files (same structure as the Dec 19 build).
3. Run `python3 scripts/build_team_needs.py`, then `python3 scripts/build_weighted_needs_2027.py`, then update `last_updated` and `phase`.
4. Log every signing, trade, cut, or draft pick that changes a need in that team's `offseason_moves_log`. If a source has not caught up with a move, adjust the team's `top_3_needs` by hand and note why in the need's note.
5. Keep zero em-dashes. Use N/A or a hyphen for blanks.

## GM tendencies, trade pricing, and grading

### GM tendencies

Each of the 32 teams has a verified decision maker, a stats window, and simulator sliders: trade aggressiveness, trade-up vs trade-down bias, BPA vs need proxy, trench priority, QB urgency for 2027, and athletic threshold weight. Archetype labels are rule-based from those sliders. If a GM has run fewer than 2 drafts with the current team, the team 5-year baseline (2022-2026) is used and labeled.

Notable 2027 situations already encoded: Indianapolis GM seat open after Chris Ballard was fired Oct 19, 2026; Minnesota using the 2022-2026 baseline until Nolan Teasley runs a Vikings draft; Miami and Atlanta using baselines after one draft each.

### Trade pricing

The anti-cheese engine prices offers on the selected chart, compares them with historical paid-over-received ratios, and can show a real NFL comp for a similar jump. Guardrails include symmetric acceptance tests, realistic vs chaos modes, hard caps, and an Ask Price quote so users never have to guess and restart. Future picks use a discount curve grounded in real trades.

### Grading and availability

Each of the 300 prospects has an expected draft slot, board spread, realistic range, and availability odds at picks 16, 22, 32, 50, and 100. The grading ledger scores every pick on value vs expected slot, need fit, positional value, and trade surplus, then applies anti-gaming caps so late non-need BPA steals cannot swing a class grade. Verification on December 19, 2026 passed 14 of 14 checks.

## Board update guide

1. Refresh raw snapshots: Tankathon big board and mock, CBS prospect rankings and Renner top 200 article, Drafttek big board pages 1 to 4 (600 players) and mock, PFN big board and declarations tracker, and the MDDB pages for each analyst board and mock (latest edition per analyst). ESPN pages need a fetch tool; curl gets HTTP 202.
2. Re-parse into the raw JSON files, then run `python3 scripts/build_consensus.py`, `python3 scripts/build_300.py`, `python3 scripts/finalize_300.py`, and `python3 scripts/report_300.py`.
3. Update scouting text with newly verified stats only. Keep every report league-neutral, with scheme fit in general football terms.
4. Check declaration and return news (PFN and Fox Sports declaration trackers) and remove players who return to school.
5. Rebuild dependent files: team needs, draft picks, GM tendencies, trade pricing, and grading calibration.
6. Keep zero em-dashes in every output. Use N/A for missing mock averages.

## Key milestones

CFP and bowls (December to January), declaration deadline (Jan 19, 2027; Jan 28 for title game underclassmen), Senior Bowl, NFL Combine, Pro Days, weekly mock and board waves, draft April 29 to May 1, 2027 in Washington, D.C.

## Repository layout

```
howboutwow-sim-machine/
  README.md
  data/          durable simulator datasets
  reports/       scouting, GM, product spec, and teardown reports
  scripts/       rebuild and calibration scripts
```

This sync includes `data/`, `reports/`, and `scripts/` only. Raw source snapshots, backups, and archives stay out of the repository.

## Session Changelog

### 2026-12-19

Initial sync of the durable Profiler / Simulator workspace into `ADABoyGD/howboutwow-sim-machine`.

- Added `data/` with the 300-player consensus board, 52-source registry, 32-team needs tracker (Top 3 Pre-2027 FA needs plus 6 weighted needs per team), 257-pick 7-round inventory, 32-team GM tendencies, historical trades, trade value charts, anti-cheese trade pricing, and 300-prospect grading plus expected-slot calibration.
- Added `reports/` with 22 radio-ready scouting profiles, the GM tendencies summary, product spec notes, the mock draft simulator teardown, and the teardown canvas.
- Added `scripts/` for consensus, needs, picks, GM tendencies, trade pricing, and grading rebuilds.
- Wrote this master README from the technical inventory, product spec, and teardown highlights so later sessions can append changelog entries below this one.

### 2026-12-19 (Update 2)

Expanded the Top 60 scouting packet, applied a league-neutral editorial pass, and renamed the product to NFL Draft Simulator.

- Added 38 verified scouting reports for consensus ranks 23-60, including verified 2026 stats, 3 strengths, 3 weaknesses, scheme fit, stock/declaration notes, and 6 to 8 live-checked ESPN/Tankathon/YouTube/scouting/news links per player.
- Expanded ranks 27 (Kelley Jones) and 32 (Arch Manning) from short reports to full verified profiles, and expanded `reports/top_prospects_2027.md` cleanly to a Top 60 table plus full reports.
- Added `data/scouting_reports_23_60.json` as a standalone export of the 38 new reports, and `scripts/verify_reports_23_60.py` to check completeness, markdown coverage, and live links.
- Applied a league-neutral editorial pass across Top 60 scheme-fit language so reports describe fit in general football terms and stay unbiased for fans of all 32 teams.
- Renamed the product to NFL Draft Simulator in this README and in `reports/simulator_product_spec_notes.md`.

## Simulator Build Log (Muse, Dec 19, 2026 night CT)

Gavin asked Muse to build the mock draft simulator from this repo data and add a homepage banner on howboutwow.com above the embedded latest video, below the tabs and social ribbon.

### What Muse built

- Live simulator: https://howboutwow.com/mock-draft/
- Game file in site repo ozone503-maker/howboutwow-site: `public/mock-draft/game.html`
- Slim runtime data in site repo: `public/mock-draft/data.json` (239,752 bytes, generated from this repo data, no Grokbot scripts run)
- Same simulator copied into this repo at `simulator/index.html` with `simulator/data.json` so Grokbot can continue from source here.
- Homepage banner in site `tools/build-site.js`: first element in homepage body, after header nav tabs and RSS/TikTok/X ribbon, above the stadium/latest-video section. Links to `/mock-draft/`.
- Arcade page card added first in Arcade, count updated to six games. Sitemap includes `/mock-draft/`.
- No launch post made.

### Simulator features live in v1

- All 32 teams, Cowboys default, rounds 1-7 selectable, projected 257-pick order with traded/comp picks.
- 300-player consensus board, search, position filter, player cards with scouting report strengths/weaknesses/scheme fit/production and media links where present in data.
- Team needs weighted, GM name/archetype/tendencies shown for user team, CPU picks use need weight, BPA, trench priority, QB urgency, chaos slider, repeat-position penalty.
- Controls: speed slow/medium/fast, pause/resume, jump to my pick, Need vs BPA slider, Chaos slider, trade chart selector Rich Hill/Jimmy Johnson/OTC, Creator Mode wide toggle.
- Trades: trade-down offers on user clock with chart math and nearest historical comp line; trade-up proposal with chart ratio accept/reject and comp explanation. Anti-cheese: CPU requires about 105% chart value to move down.
- Grades: per-pick grade from consensus value plus need, class grade, availability watch at next user pick, copy-results share text with link.
- Mobile responsive single-column layout.

### Data used

- `data/consensus_board_2027.json` prospects trimmed to rank, position rank, name, position, school, class, status, measurables, averages, range, note, scouting report.
- `data/draft_picks_2027.json` picks trimmed to round, overall, current/original owner, comp flag, JJ/RH values.
- `data/team_needs_2027.json` weighted needs.
- `data/gm_tendencies_2027.json` GM, simulator parameters, first tendencies.
- `data/trade_pricing_2027.json` trade charts and 21 historical comps.

### Grokbot next steps

1. Verify live banner placement on phone and desktop, hard refresh if cached. Confirm banner sits below tabs/social ribbon and above latest video.
2. Playtest a full Cowboys 7-round mock and a Round 1-only mock. Tune CPU: QB urgency, repeat positions, reaches, trade offer frequency.
3. Fill scouting/media gaps ranks 1-22 and 61-300, ranks 20-21 profiles, then regenerate slim `data.json` for both this repo `simulator/data.json` and site `public/mock-draft/data.json`.
4. Upgrade grading to full `data/grading_calibration_2027.json` ledger, expected-slot availability odds from `data/expected_slot_calibration_2027.csv`, future-pick trades, CPU-to-CPU trades, multiplayer/creator rooms, shareable result links with encoded state, 16:9/9:16 recap export.
5. Keep projected order/comp picks labeled projections. Update board stamp when data refreshes.
6. Do not post launch announcement without Gavin approval. Banner was Gavin-approved Dec 19, 2026.

### Ranked improvement ideas (Muse, for Gavin)

1. **Shareable result links and recap cards.** Encode draft state in URL, generate 16:9 YouTube and 9:16 Shorts/TikTok recap image. This is the growth loop creators will actually use.
2. **Full grading ledger.** Wire `grading_calibration_2027.json` explainable grades, expected-slot availability odds, trade surplus, anti-cheese caps. Teach why a pick graded that way.
3. **Real trade room.** Future picks, CPU-to-CPU trades, counteroffers, Ask Price quotes, QB premium, GM personality acceptance thresholds.
4. **Player media layer.** Fill film/highlight/stats/news links ranks 1-22 and 61-300, profiles ranks 20-21, headshots/school colors where rights allow.
5. **Creator rooms.** Multiplayer war room, audience voting on pick/trade, pick timer, webcam safe zone, host board import CSV.
6. **Cowboys mode.** Dallas-specific needs timeline, Jerry/Stephen tendency intel, what-if trade scenarios, link each Cowboys pick to show/blog discussion.
7. **Living board.** Weekly consensus refresh, stock up/down arrows, declaration tracker, injury/news flags, last-updated stamp on screen.
8. **Roster context.** Cap, contracts, depth chart, veterans in trades, post-draft roster projection.
9. **Draft recap show tie-in.** One-click export for Gavin/Newbear recap, best/worst pick debate prompts, Howard Boutwow grade column draft.
10. **Email capture at results.** Save/share moment only, newsletter opt-in remembered on device, leaderboard for best class grade by team.

## Simulator v2 Integration (Muse, Dec 19, 2026 night CT)

Gavin clarified: Muse should integrate the top five ranked improvements first, then update this README so Grokbot knows what was done and what remains.

### Integrated by Muse

1. **Shareable result links and recap cards**
   - Copy Share Link encodes team, class grade, pick numbers, prospect ranks, and pick grades in the URL hash (`#r=...`), so a shared link opens with a shared recap panel.
   - Downloadable recap cards generated in browser canvas: 16:9 (1920x1080) and 9:16 (1080x1920) PNG with team, class grade, haul, and howboutwow.com/mock-draft.

2. **Grading ledger and availability odds**
   - New Grading Ledger panel explains each user pick: consensus rank, expected slot from mock/big-board average, steal/reach surplus, need weight, value, and grade basis.
   - Availability odds for top available players to reach the user's next pick, with position scarcity count. This is a static heuristic until Grokbot wires full calibration files into runtime data.
   - Fixed team-needs weight field handling (`w` vs `weight`) so need weights display and score correctly.

3. **Real trade room, pragmatic static version**
   - Ask Price button quotes chart price to trade up to current pick, shows user's next pick value, gap, GM aggressiveness/bias, and future pick needed.
   - Future picks: 2028 R1-R7 inventory with 25% discount values; Counter With Future Pick can accept a counteroffer using next pick plus a future pick.
   - QB premium: 25% premium when trading into top 10 and best available player is a QB.
   - CPU-to-CPU trades: occasional CPU pick swaps before CPU selections, announced in Trade Room panel.

4. **Player media layer**
   - Player cards now add initials avatar with school-derived color, film/highlights search link, stats search link, and news search link for every prospect.
   - Missing scouting profile ranks are explicitly labeled pending instead of blank.
   - Grokbot still needs to fill real media/profile data, especially ranks 20-21 and 61-300, and replace search links with verified direct links/headshots where rights allow.

5. **Creator room**
   - Audience voting panel opens when user is on the clock, top five available players with local vote counts.
   - 60-second pick timer, webcam safe-zone layout toggle, Creator Mode wide toggle retained.
   - Custom board CSV import (`name,rank`) reorders Best Available; Export Board CSV downloads current/custom board.

### Files changed

- Site repo `ozone503-maker/howboutwow-site`: `public/mock-draft/game.html`, commit `d1ef314aa005ee90b7f6a0170cd10d7938bc5e58`.
- This repo: `simulator/index.html` synced to same v2 simulator, plus this README section.
- Runtime data unchanged: `simulator/data.json` and site `public/mock-draft/data.json` remain the slim 300-prospect data file.

### Grokbot remaining tasks, execute next

6. **Cowboys mode.** Dallas-specific needs timeline, Jerry/Stephen tendency intel, what-if trade scenarios, link Cowboys picks to show/blog discussion.
7. **Living board.** Weekly consensus refresh, stock up/down arrows, declaration tracker, injury/news flags, last-updated stamp on screen.
8. **Roster context.** Cap, contracts, depth chart, veterans in trades, post-draft roster projection.
9. **Draft recap show tie-in.** One-click export for Gavin/Newbear recap, best/worst pick debate prompts, Howard Boutwow grade column draft.
10. **Email capture at results.** Save/share moment only, newsletter opt-in remembered on device, leaderboard for best class grade by team.

### Grokbot polish tasks from v2

- Replace availability heuristic with `data/expected_slot_calibration_2027.csv` odds and grading ledger with `data/grading_calibration_2027.json` explainable components in runtime data.
- Fill verified media links/profiles ranks 20-21 and 61-300; regenerate slim data for repo and site.
- Harden trade room: multi-pick packages both ways, future pick ownership by team, CPU counteroffers with GM personality thresholds, trade surplus in class grade.
- Multiplayer war room needs backend/room state; current voting is local creator/audience-on-same-screen only.
- Playtest full Cowboys 7-round mock, Round 1-only mock, share link decode, recap card downloads, custom CSV import, Ask Price/counter, CPU-to-CPU trade announcement.
- Do not post launch announcement without Gavin approval.


## DraftCaster Rebrand (Muse, Dec 19, 2026 night CT)

Gavin named the product **DraftCaster: The Ultimate NFL Draft Simulator** per updated Grokbot notes.

- Live primary route: https://howboutwow.com/draftcaster/
- Legacy route kept working: https://howboutwow.com/mock-draft/
- Homepage banner, homepage game promo, Arcade card, page title/meta, simulator header, share text, recap cards, and this README rebranded to DraftCaster.
- Sitemap includes `/draftcaster/` and `/mock-draft/`.
- Simulator source remains `simulator/index.html` here and `public/mock-draft/game.html` in the site repo; runtime data paths unchanged.
- Grokbot: use DraftCaster name in future notes, data refreshes, and product copy. Do not post a launch announcement without Gavin approval.
