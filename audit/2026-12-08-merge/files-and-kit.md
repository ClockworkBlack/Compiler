# Merge of 8 Dec: the files and the kit outside `chain/`

The other line of work (OURS, commit `c7e9806c`) changed 124 paths outside `chain/`, `research/STATE*.md`, `research/STALE-FIXED.md`, `README.md` and `CLAUDE.md` since `95fce4bb`. This page says what happened to each on the base line (BASE, `40ab3525` and on). Most of it went into commit `74d11375` (the orchestrator committed the work in progress); `kit/README.md` was finished after it.

**Result first.**
- Documents: 18 new files added (BASE had none of them), 6 taken whole (BASE had not changed them), 20 merged by content (the kit's and workflows' pages among them), 1 kept as BASE had it; BASE's copies of everything OURS deleted kept.
- Kit: the source pool's new code taken whole (BASE had not touched it); `f7 report FILE` for GameNative's exported run file, the Enhanced manifest, `winediag` for Enhanced, the start check before each run of `f7 ab` and `f7 repeat`, a charging USB cable as a FIX, and the screen and heat-manager readings ported onto BASE's kit. Everything else in OURS' kit was already in BASE in its own form, or was OURS' continuation-file scheme, which is dropped.
- Tests: the source pool's 31 pass. The kit's 418 tests (403 before the port) run with 5 failures, none in code this port touched: 3 are generated files not yet rewritten, 1 is another agent's chain page, 1 is STATE.md's test count (403, now 418).
- Chain IDs that are new on OURS' line are written `{{ours:ID}}` in what was added here, for the orchestrator to replace.

## How it was done

For a file both lines changed: a three-way merge (`git merge-file`, base `95fce4bb`, BASE's working copy, OURS' `c7e9806c`), then each clash decided by hand, newer evidence first and BASE's content never dropped. In lines that came only from OURS, every ID listed in `ours-new-ids.txt` became `{{ours:ID}}`; IDs from before 7 Dec stay as they are. Every relative link in the Markdown files touched here was checked to open.

## Generated files: BASE's kept, not merged

The orchestrator rewrites these: every `CHAIN-INDEX.md` and `CHAIN-QUEUE.json` OURS changed, added or deleted (`expert/{dolphin,dxvk,fex,mesa}`, `kit/gamenative` (OURS deleted its queue), `kit/manifests`, `kit/wine`, `research`, `research/{12-fold7-heat-fix,13-banana-native,13-fold7-firmware-and-android,13-measurement-gaps,14-expert-measurement-gaps,adreno-830,fps,memory-maps,objects,pool,turnip-adreno830,upstream-dxvk,vulkan}`, `research/15-gemini-platform-and-observability/CHAIN-INDEX.md` (not added: it gets written)), `chain-inbox/AUDIT.md`, `chain-inbox/audit.json`, `chain-inbox/pool/README.md`, `chain-inbox/pool/pool.json`.

## Files OURS deleted: BASE's copies kept

BASE's inbox protocol governs these, so they stay:
- `chain-inbox/2026-12-04-fold7-runs/` (all eight files, plus its index and queue): OURS moved it to `research/12-fold7-heat-fix/runs-2026-12-04/` (below).
- `chain-inbox/2026-12-05-expert-measurement-gaps/` (six files, plus its index and queue): OURS moved it to `research/14-expert-measurement-gaps/staged-2026-12-05/` (below).
- `chain-inbox/2026-12-04-merged-branches/README.md` (plus its index and queue): OURS folded it and deleted it.
- `handoff/2026-12-04-judge/PROMPT.md`: OURS deleted it; BASE changed it since, so it stays.

## Research and audit files

| Path | Action | Notes |
|---|---|---|
| `research/12-fold7-heat-fix/runs-2026-12-04/` (8 files) | added | The full copy of the 3–4 Dec runs OURS' chain lines cite. The `.md` files are OURS' (every line kept, where BASE's inbox copy deleted the folded ones); `timeline.tsv`, `make_timeline.py` (paths set for this folder) and `readings.tsv` are BASE's newer versions (more cost columns; RR7's cached block corrected); RD43 has BASE's correction of 5 Dec. `make_timeline.py` was run here and gives BASE's `timeline.tsv` byte for byte. The README's "Where these lines went" now points to BASE's staged folder and `FOLDED.tsv` (OURS' promised table did not exist). Privacy: checked; the files hold the same local clock times as BASE's inbox copy and the stored logs, and one generic app data path, nothing else personal |
| `research/14-expert-measurement-gaps/staged-2026-12-05/` (6 files) | added | Same approach: OURS' `.md` files, BASE's `derived.tsv`, `derive.py` with BASE's column name (`replay_cpu_ms`); run here, it gives BASE's `derived.tsv` byte for byte. The README's two result lines are BASE's corrections of 5 Dec (every cap at its top; Perfetto's sign agrees); its "Folded into the chain" table has 55 `{{ours:…}}` marks |
| `research/15-gemini-platform-and-observability/` (README, 01, 02) | added | Gemini's raw, unchecked round of 8 Dec. Checked for personal details: none |
| `research/README.md` | merged | BASE's page; the 14 row also names the full copy in `staged-2026-12-05`; a new row for folder 15 (OURS had none) |
| `research/14-expert-measurement-gaps/README.md` | merged | BASE's edits kept, links still to BASE's inbox folder; "Read first" also names the full copy |
| `research/adreno-830/README.md`, `notes/platform-vendor-features.md` | merged | OURS' corrections of 8 Dec (Dolphin's Screen Orientation During Emulation, not the grip) |
| `research/fps/01-action-plan.md`, `02-…`, `03-…`, `05-…`, `07-…` | merged | OURS' corrections of 8 Dec added to BASE's text (the village porch's CPU time; Export last run metrics and `f7 report FILE`). Where both changed a line, BASE's text and labels ([F7-other]) kept, OURS' sentence added |
| `research/pool/README.md`, `registry/feeds.yaml`, `pages.yaml`, `rules.yaml`, `settings.yaml` | added OURS' version | BASE had not changed them since `95fce4bb` |
| `research/pool/registry/projects.yaml` | merged | GameNative v1.4.2 (7 Dec) with BASE's prerelease history and chain IDs; proton-wine 11.0-3 test builds to 3 Dec; FEX-2612 both notes; VKD3D-Proton 3.2, Wine 12.0-rc1, Banners-Turnip v27 and the Perfetto project from OURS. OURS' citations of the deleted `chain-inbox/2026-12-08-pool-digest` became "source pool digest of 4–7 Dec" |
| `audit/2026-12-03/README.md` | added OURS' version (BASE unchanged) | The fix queue's State column, with 11 `{{ours:…}}` marks (D13.24 is the same line on both: left plain), "staged as" numbers of a deleted folder reworded, and a merge note that the continuation files were not kept |
| `audit/2026-12-08-fold-in/README.md` | added | OURS' record of its step-5 fold, 282 `{{ours:…}}` marks and a note that its eight staged folders never existed on BASE |
| `chain-inbox/README.md` | merged | BASE's page and protocol; one paragraph on what OURS folded and where its copies are; the pool, merged-branches and measurement-gaps rows say OURS folded them too |
| `expert/fex/09-wine-arm64ec-and-wow64.md` | kept BASE | BASE's 0006 row already says what OURS' correction says (the service most likely had Stability's values from GameNative's file) |
| `banana/README.md` | merged | BASE's 5 Dec correction kept; OURS' rule added: "lost" within 10 % stays the check for Dynamic state resend, Drop stale LRZ depth and the split |
| `kit/gamenative/README.md`, `FULL-STEAM.md` | merged | OURS' notes of 8 Dec at the top (build on v1.4.2 `5e5103b`; do not test the APKs on `c1dc119` or `f674209`), with BASE's `c0115b2` history; "all six also apply to `5e5103b`" added to BASE's line |
| `kit/wine/ENHANCED.md` | merged | BASE's step 5 (wave check, tile mapping) with OURS' step 6 (`f7d3d12probe_dxgi.log`); OURS' "Before the first start" checklist replaces BASE's paragraph, but its "the switch is off today" became BASE's L17.16: unread, as the doctor of 2 Dec read only the global setting |
| `kit/wine/README.md` | merged | OURS' step 3 (`version_code` 7015 for the #142 rebuild); both clashes kept BASE's text, which already held OURS' correction |
| `kit/README.md` | merged | BASE's rows, with the ported features added (`bench`, `repeat`, `ab`, `heat check`, `report FILE`), OURS' `winediag` row and the `gtav-enhanced` row; BASE's `chain` row |
| `.github/workflows/f7-proton-wine.yml`, `source-pool.yml` | merged (no clash) | OURS' `version_code` 7015 rule and guard; BASE's wave-check shader step; OURS' Wayback smoke ids with BASE's rebase abort |

## The kit

| OURS' change (commit) | Action on BASE |
|---|---|
| Source pool: expert-gap sources, committed page history, Wayback tracker (`d87d0f5f`: `kit/pool/**`, `wayback.py`, its tests) | taken whole: BASE had not changed `kit/pool/` |
| `f7 report FILE`: GameNative's exported run file (`ef7a5f77`: `gnrun.py`, `test_gnrun.py`) | ported: new module and test; `cmd_report` reads a file, else a run folder as before; `--target`, `--json` |
| `kit/manifests/gtav-enhanced.json` (`ef7a5f77`) | added, with its test in `test_tools.py` |
| `winediag`: `GTA5_Enhanced.exe`, `dll.load`, `msgbox.show`, `fex_tso`, `vkd3d_fl` (`ef7a5f77`) | taken whole (BASE had not changed `winediag.py` or its test) |
| `f7 ab` and `f7 repeat` refuse a warm start, or mark it void (audit item 14) | ported onto BASE's `cmd_ab` (A B B A order, frame step-downs kept) and `cmd_repeat`: `--start-check stop|void|off` (default stop), after BASE's `--cool-to` (31.5 °C) wait; the check uses `heat wait` at BASE's 0.55 headroom; a void run is left out of the decision and the step-down table; `stats.floor_test(warm_start=…)` voids it; `bench.render_md` shows the start check |
| A charging USB cable is a FIX in `heat check` (audit item 6) | ported; `judge` also returns `power_fix`, which the start check gates on; BASE's test of the old note replaced |
| Screen brightness, Adaptive brightness and `sys.siop.level` (audit item 6) | ported: `heat check` notes them (never judged); `bench` reads them at the start and the end into `run.json` and the summary (BASE already logged `sys.siop.level` each sample) |
| Inbox audit serial pattern (`d3bf1a67`) | BASE already had an equivalent (stricter) pattern; OURS' two test cases added to `test_prep.py`, both pass |
| CPU caps, GPU thermal level, watts from `dumpsys battery`, unplugged-only watts, 21-minute default, warm-skin wording, Link's house as a light scene, the floor notes, `thermal_pwrlevel` in `heat check` | not ported: BASE has each in its own form (`@@CEIL`, `gpu_heat_level`, `current_now_ua`, `power_samples_skipped`, `--minutes` 21, 2,000-draw split, build 3–5 floor notes). Two small things left out: OURS' warning when `--minutes` is under 21 with a target, and its reading that a moving floor with no description line follows the frame |
| Continuation files `chain/NNb-*-continued.md` (`e164d1d6`: `chain.py`, `test_chain.py`) | **dropped**: BASE has its own numbered pages (`NN-name.2.md`, `chain page`) |
| `chainindex.FOLDER_LINKS` key moved to `research/12-fold7-heat-fix/runs-2026-12-04` | dropped: BASE's inbox folder stays and keeps its key; the research copy is indexed under `research/12-fold7-heat-fix` |

## Tests (8 Dec, after the port)

- `cd kit/pool/tests && python3 -m unittest`: 31 tests, OK.
- `cd kit/tests && F7_LOG_DIR=/tmp/f7-logs python3 -m unittest`: 418 tests (403 before the port), 5 failures, none in code touched here:
  - `test_chainindex` (every index current), `test_inbox` (STAGED.json current), `test_prep` (PLAN.md current): generated files, to be rewritten (`chain index --write`, `chain inbox --write`, `chain plan --write`).
  - `test_chain` (the kit's reader): `README.md` and `research/STATE.md`, `STATE.open-items.md` name C7.11 and C7.12, which link 7 does not hold yet: another agent's link 7 is in progress.
  - `test_verify` V30: STATE.md says 403 tests (59 for the chain); there are now 418 (59). STATE.md's Kit line needs 418.
- New or changed tests, all passing: `test_gnrun` (5), `test_winediag` (OURS' new cases), `test_repeat.StartCheckTest` (5), `test_heat` (a charging USB cable is a FIX; screen and SIOP recorded), `test_measure` (warm-start void and the screen context in the summary; `parse_context`), `test_tools` (the Enhanced manifest), `test_prep` (two serial cases). Two older tests now pass `--start-check off`, as their stub phones answer no heat check.
