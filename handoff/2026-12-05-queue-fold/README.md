# Handoff: the Fold 7 session of 4–5 December 2026

## Start here (end of the 5 Dec session)

Everything is committed and pushed on `ccr-5756739d-dxf694`; tests (221) and `f7 chain check` pass; STATE.md is 30.9 of 32.8 KB.

**Done this session:** links 20–22 folded in and marked; the kit closes FPS 07's gaps that need no phone (ceilings, timestats, memory, a FAIL's cause, `heat log --bench`, report 13's statistics, RO7's fixes); STATE.md trimmed and given an update guide; the queue's eight smallest slices folded (D22.24–D22.30); proton-11.0-3 read against our patches (D22.31: C13.1 stands).

**Next, in order:**
1. Owner, phone (70 s): `bash handoff/2026-12-05-queue-fold/next-reads.sh` with Ocarina running; paste the five files.
2. Owner, phone (30 min): run C with the cooler (STATE, the Ocarina row).
3. Claude: the queue's 138 slices. By hand, smallest first, several sessions; or one workflow of about 10–15 agents if the owner says "fold the queue with a workflow".
4. Owner's calls: the two-line `banana/` text fix (starts a build), fast-forwarding the default branch, the exam (26 agents, to do).


The work is on branch `ccr-5756739d-dxf694` (see `git log` for the latest). The default branch is older: read this branch's `research/STATE.md`, then `chain-inbox/`, which holds everything below that is not yet in the chain.

**The result first.** Run A2 (5 Dec) repeated run A: a start that passed the heat check (headroom 0.67) still reached thermal status 2 at 169 s and sat at status 3 for most of the run. The phone's own heat table puts the check's 0.70 at a skin of 36 °C, 9 °C below the severe line. And the adb shell **can** read the GPU's clock, temperature and time per clock step through `clock_mhz`, `temp` and `gpu_clock_stats`; only `gpuclk`, the one file the kit reads, is refused.

## Done

| Item | Where it is |
|---|---|
| Every section the queue listed as ready (1,542) staged in the chain's form, 146 slice files | `chain-inbox/2026-12-04-queue/` (its README first, "What changes"); the same as data in `chain-inbox/STAGED.json` |
| A tool for the inbox: `python3 kit/f7.py chain inbox` (`--check`, `--coverage`, `--json`, `--write`); the chain index and queue know a "staged" status | `kit/f7kit/inbox.py`, `kit/f7kit/chainindex.py`, `kit/tests/test_inbox.py`; 208 tests pass |
| About 70 errors the staging found in reports and notes, each read again at its source and fixed in place: Mesa commit dates (the landing date, not the writing date), DXVK, FEX and Dolphin claims, research reports, `kit/wine/README.md`, the phone-run notes | `research/STALE-FIXED.md` (sections of 4 and 5 Dec), `expert/CHANGELOG.md`, the corrections log in `README.md`; the queue README's "Reports and notes that needed a fix" |
| Run A2 of 5 Dec, the log with the signer, the game file's name and the time zone taken out | `research/12-fold7-heat-fix/logs/2026-12-05-140215-fold7-oot-run-a2.log`; read below |
| Two adb sessions of 5 Dec (14:47 and 14:58), raw outputs as the commands wrote them | `research/12-fold7-heat-fix/logs/2026-12-05-1447-*.txt` and `2026-12-05-1458-*.txt` |
| Those reads in the chain's form: ED1–ED24, EL1–EL9, EO1–EO8 | `chain-inbox/2026-12-05-fold7-reads/` |
| The Fold 7's CPU part, 0x001, now read on the phone, not inferred | `expert/fex/01-tree-build-config.md`, section 6 |

## Run A2, 5 December (bare phone, no cooler)

Named A2 because it repeats run A; the proof plan's run F is the cave-walls test. Same build (`3924821`), settings and route as run A: Automatic settings off, Draw distance Auto, Keep cave walls on.

| Time | What (the owner's notes) |
|---|---|
| 1:54–2:01 | Heat check cool; game started 1:56, closed 1:59 at headroom 0.69; `heat wait` passed 2:01 |
| 2:02 | Game started (the log begins 14:02:15) |
| 2:05 | In Link's house, cap 30; room 76 °F |
| 2:14–2:15 | On the porch facing the village, cap 20; room 75 °F |
| 2:20, 2:27 | The phone showed 36 °C, then 37 °C (most likely the battery, which lags the skin); stopped at 2:27 |

`python3 kit/f7.py heat log` on the log: **HOT**. Start status 0, headroom 0.67, battery 31 °C; the warm-up had finished (3,294 of 3,484 pipeline keys in 4 s, so not a warm-up run); 1,481 s. Status 2 or worse in 262 of 294 five-second windows, 3 in 211, the first status 2 at 169 s. GPU cap under 1,020 MHz in 246 windows (443–967); CPU caps down to 960 / 1,017 MHz. Light scenes 21.5 fps (20.0 at status 3) at the 30 cap; open scenes 11.7 fps at the 20 cap. MemAvailable fell to 995 MiB; swap 3,106 to 9,092 MiB (the phone was not restarted before it). Against run A (21.9 and 12.2 fps, status 3 from minute 3): the same result.

## What the reads of 5 December changed

- **The heat table** (same as 3 Dec, RD1): light 40 °C, moderate 42, severe 45; headroom = (skin − 15) / 30. So 0.70 is 36 °C, GameNative patch 0001's 0.80 is 39 °C, Banana Native F7's 0.85 is 40.5 °C. Runs A and A2 started at 35–36 °C and hit status 3 in about 3 minutes; run E started at 29 °C (with the cooler) and did not. Proposed start mark: 0.55, about 31.5 °C, untried without a cooler (EL2).
- **Cool-down, first times:** status 3 (about 44 °C) at 14:27; skin 34.0 °C at 14:35; 31.1 °C (0.54) at 14:47 (ED17).
- **The GPU over adb** (ED19, ED20): `clock_mhz`, `max_clock_mhz`, `min_clock_mhz`, `freq_table_mhz`, `gpu_busy_percentage`, `temp` (33600, most likely millidegrees), `throttling`, `thermal_time`, `gpu_model` (`Adreno830v2`, the revision Samsung's source predicted) and `gpu_clock_stats` (time per step since boot, most likely microseconds) all read. STATE.md, chain D11.12 and C11.5, and `f7 doctor`'s message say the GPU clock is not readable over adb: true only of `gpuclk`.
- **Both updatable driver packages are shells** (ED22): Qualcomm's 8.5 KB, Samsung's 13 KB, no native libraries. STATE's open item 10 has no basis on this firmware.
- **RAM Plus writes back to storage** (ED8, ED23): `zram0`'s backing device is `/dev/block/loop50`; `bd_stat`, read as mainline's layout, says 8.4 GiB written since boot [inferred: Samsung's layout is longer].
- **Platform** (ED1–ED7): firmware unchanged (F966U1UES5AYJ3, patch 2025-10-01), locked; kernel `6.6.57-android15-8-…-4k`, 4 KB pages, SELinux Enforcing; CPU 0x51 / 0x001, no LRCPC3, SVE, SME or MTE; the Vulkan loader is 1.4.0, the driver's own version not read.

## Next, in order

1. *STATE.md brought up to date on 5 Dec* (the cooler, the firmware reads, adb's GPU files, RAM Plus, the Ocarina row, open items 1, 2 and 10; 32,331 bytes). **Fold in** `chain-inbox/2026-12-04-fold7-runs/` and `2026-12-05-fold7-reads/` (the phone's own data wins), then the queue's "What changes". STATE.md is at its 32,768-byte budget: trim while folding. Lines to move first: D11.12, C11.5, O9.1, O10.1, D12.49, D10.17, C10.5, and STATE's "Read by `f7 doctor`", "Not read yet" and open items 1, 8, 10 and 13.
   **Decided and done (5 Dec):** the owner chose new link files when a link is full. Link 20 (`chain/20-phone-runs-and-reads.md`) folds in the runs of 3–4 Dec and the reads of 5 Dec (D20.1–D20.15, L20.1–L20.8, C20.1–C20.5, O20.1–O20.5); its last section lists what it changes in links 5, 9, 10, 11 and 12, as those files have no room to mark lines in place. **Done too (5 Dec):** link 21 (`chain/21-merged-branches-4-dec.md`) folds in `chain-inbox/2026-12-04-merged-branches/` (D21.1–D21.12, C21.1–C21.4, O21.1–O21.4: Show CD key timed out, route C hung at the web helper, #776 works, Android 17 offered, report 13's gaps); STATE's GameNative F7, Legacy row and open item 7 follow it. Link 22 (`chain/22-queue-findings-4-dec.md`) folds in the queue README's "What changes" (D22.1–D22.21, C22.1–C22.3, O22.1–O22.5: the 2 GHz CPU pair follows the skin, Automatic settings misread the GPU cap, a Turnip A/B also swaps FEX caching, V30's depth compression and the adapter name, and 15 older chain lines). The lines links 20–22 overturn are now marked in place in links 5–16 and 19 (about 45 marks; to make room, 13 long quotes of replaced text were shortened, the full text kept in git history before 5 Dec). The exam keys of six disciplines carry grader's notes of 5 Dec for the points links 20–22 moved; the exam itself has not been sat again (26 agents: the owner's call). Every staged line that contradicts a chain line is now covered by links 20–22 (69 checked; two stale report passages fixed: `turnip-adreno830/02`'s tag commit, `gap-gtav-enhanced`'s stage 3). Still to fold in: the rest of the queue's 146 slices (refinements that move no conclusion; `python3 kit/f7.py chain inbox` lists them) (continue full links in new files, a spine row each; the chain README is at its 14 KiB budget too).
2. **The kit** (EO7; the owner asked on 5 Dec to carry out this page, so go ahead). *Started 5 Dec:* `f7 doctor` now reads `clock_mhz`, `max_clock_mhz`, `temp` and `gpu_model` beside `gpuclk` and says so (`kit/f7kit/doctor.py`, `gpu_mhz_files`; test in `test_tools.py`). `heat check` falls back to `clock_mhz` and `max_clock_mhz` when `gpuclk` and `max_gpuclk` are refused (`kit/f7kit/heat.py`, section `@@GPUMHZ`; test in `test_heat.py`; 209 tests pass). `bench` falls back to `clock_mhz` for its GPU column (`kit/f7kit/bench.py`, section `@@GPUMHZ`; test in `test_measure.py`). `heat check` now also records `gpu_clock_stats`, the step table and `temp` (`reading["gpu_stats"]`, kept in each session record), and `heat.step_shares(before, after)` gives a run's per-cent time per step; 210 tests pass. *Done 5 Dec:* `heat check` prints that share when a check from before the run is in the session logs (`heat.previous_gpu_stats`, `heat.render_shares`; 212 tests pass). `bench` reads `gpu_busy_percentage` too; `heat check` and `heat wait` now start at headroom 0.55 by default (C20.1; `heat log` keeps 0.70 for old logs); `doctor` reads the phantom-process `persist.` flag that Developer options writes (O22.4). `bench`, `repeat` and `ab` measure 21 minutes by default; `--floor`; a cable voids the verdict and the watts; `ab` leads with late frames; `heat log` counts frame-step holds (FPS 07 gaps 2, 4, 5, 7, 9). `bench` logs the CPU and GPU ceilings and reports the first ceiling drop, the status changes and a FAIL's likely cause (gap 3 closed); it reads `sys.siop.level` and saves the clock holders at 60 s (gap 6); `doctor` takes FPS 07's day-one reads 2 and 4–7 (gap 6 closed); `bench` logs MemAvailable, swap, refresh changes and the exit record and timestats as a second frame source (gap 8 closed); a start at status 2 or more voids a verdict (gap 4); `heat log --bench RUN` prints the floor beside the heat verdict (gap 9 closed). Report 13's kit items (chain D21.13): a Wilson interval and late events in the floor, no 1% low under a cap, no winner below four runs per arm. RO7's fixes (chain D20.16): `heat log` splits scenes at 2,000 draws (the house counted as open before), `bench` takes watts from `dumpsys battery` when sysfs is refused, `heat check` reads `thermal_pwrlevel`. 221 tests pass.
3. **On the phone, read-only** (all four in one script, [next-reads.sh](next-reads.sh): from the Compiler folder, with Ocarina running, `bash handoff/2026-12-05-queue-fold/next-reads.sh`; about 70 s; it writes five files to `research/12-fold7-heat-fix/logs/`, the phantom-process flag of O22.4 and the battery current's unit (FPS 07, gap 5) included): EO6 (the units: two reads 60 s apart with a game running), EO8 (`gpuclk` again in the same session), the driver's Vulkan version (`cmd gpu vkjson` past its first 400 bytes, without identifiers).
4. **Run C with the cooler** (proof plan, section 4): the porch route at cap 20, Draw distance Medium, then Short, one change a session. The cooler holds status 0, so a change in fps is work per frame. Run E showed the porch at about 12 fps even at status 0 with every clock at its top (GPU 48.5 ms, host CPU about 43 ms a frame): outdoors needs less work, not only less heat.
5. **To do, skipped 5 Dec at the owner's word:** sit the exam again (`chain/exam/exam-workflow.js`, 26 agents), as links 20–22 moved six keys.
6. **Then** Automatic settings on, no cooler, same route; then runs J (cool-down, from `heat wait`), D, G, K, H; then the flicker A/B.

Before every run: restart the phone (MemAvailable 8,000 MiB or more: the 14:47 check read 7,197); `python3 kit/f7.py heat wait --headroom 0.55`; unplugged, open, out of its case; one run a cool session.

**proton-11.0-3 checked (5 Dec, chain D22.31, L22.10):** GameNative's newest 11.0-3 tag carries #142, and F7 Wine's 12 patches apply to it but for one diagnostic line each in 0002, 0004 and 0007. C13.1 stands: the lean build on `63a44331fa`, 11.0-3 only as an anti-cheat test build.

**The queue's eight smallest slices (5 Dec):** folded into link 22 (D22.24–D22.30, L22.8, L22.9, O22.6, M22.3) and marked folded in their files (not deleted, at the owner's word); their sections have left the queue. 138 slices remain; take the smallest first (`STAGED.json`, each slice's line count).

**STATE.md's budget (5 Dec, the owner's question):** kept at 32 KiB. Instead the doctor line, F7 Wine, GameNative F7, Kit and open item 5 were cut to status and next step (29.6 KB, about 3 KB free); the detail is in `kit/wine/README.md`, `kit/gamenative/README.md`, `kit/README.md`, FPS 07 section 3 and chain links 10, 16 and 20. When a fact changes, put the detail there and one line in STATE.md.

## Left for the owner

- **Privacy.** Four logs named the game file (`… [04004860224DEC000].nup`) in their decompression lines: `2026-12-02-162444-…`, `2026-12-03-204735-…`, `2026-12-04-013335-…run-a.log`, `2026-12-04-030731-…run-e-cooler.log`. Fixed in place on 5 Dec (now `<game file>`); older commits still hold the name, and removing it from history needs a rewrite and force-push, the owner's call.
- **`banana/`:** patch 0015's table still gives Settings › Automatic settings (the app's path is Settings › Display › Automatic settings), and patch 0003's text says "lmkd closed the game". Not edited: a push under `banana/` starts a full build.
- `research/13-measurement-gaps/notes/verification/gap-cpu-heat-budget.verify.md` says six samples; the log has seven. Left: it is that check's own record.
- The Chromebook's git has no name set, and the owner cannot push from it: send logs and reads through the chat, as on 5 Dec.

## Rules to keep

- Push only to the branch the session is given; no pull request unless the owner asks.
- No game binaries, assets, dumps, keys or caches; take personal details (account names, signer hashes, game file names, time zones) out of a log before its first commit.
- A claim about the Fold 7 not from its own logs names the device it came from; never renumber a chain ID.
- The owner reads on the phone: plain words, the result first, exact menu paths.
