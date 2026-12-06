# 05: What the grading branch added on 4–5 Dec (audit/2026-12-04-grading; inbox 2026-12-04-grading, 2026-12-05-exam, 2026-12-05-kit-caps, 2026-12-05-probe-tiles; chain/exam)

*The reviewer's report of 5 December 2026, as written, kept as the evidence behind the fixes. Only its scratch paths were shortened. This session read each finding again at its source before changing anything; the [README](README.md) says what changed and which findings were not taken up, and why.*

Reviewed 5 Dec 2026. Sources read: the five inbox folders and their evidence (the run logs of 1–4 Dec, `timeline.tsv`, the thermal dumps, the probe's source at HEAD and at `f5319b4^`, its 2 Dec result); the kit's code (`heat.py`, `heatlog.py`, `stats.py`, `cli.py`, `bench.py`, `log.py`, `thermal.py`, `doctor.py`, `verify.py`) and `f7 heat log` rerun on run E; the build refs (`git ls-remote https://github.com/ClockworkBlack/Compiler 'refs/builds/*'` at 15:48 UTC; `6be19c7`, `14e7c4f` and `7742999` fetched into a scratch clone, their `build-info.txt` and trees); Wine's wiki repository (`gitlab.winehq.org/wine/wine.wiki.git`, commit `245e599`) and merge requests !10985, !11051 and !11256 (GitLab `discussions.json`); clones of Mesa `a3951e61ed`, Dolphin `ab643b93f6`, FEX `18f5d5233`, Banana Native `f906fa0b` and `v0.3.54`; AOSP `GameManagerService.java` (GitHub's aosp-mirror, main); the 15 files of `chain/exam/grading/`.

Exam: the counts in `chain/exam/README.md` match the grading files (3 Dec 16 correct, 35 partly, 0 wrong, 1 reference wrong; 5 Dec 23 correct, 29 partly; fresh 0 and 15), but CLAUDE.md and the spine drop the 52nd question (F11). The cited evidence of ten graded questions was checked at the chain and at the primary sources, and all of it holds: gpu Q3, dx12 Q2, wine Q1, dolphin Q5 (Dolphin `StagingBuffer.cpp` 149–157, `VertexManagerBase.h:254` (10 draws), `GraphicsSettings.cpp:105` (100), `MainSettings.cpp:61`), turnip Q5 (Mesa `vk_device.c` 232–234, `tu_knl_kgsl.cc` 1737 and 2190; the timelines line is in all five stored logs), heat Q1, gamenative Q2, android Q2, switch Q3 (upstream `dm/games/0400486024DEC000/README.md` 282–284) and measurement Q1. The repository's HEAD moved during the review (to `7cdab40`, 15:45 UTC), and the Banana build ref moved at 15:46 UTC.

## Counts

| Verdict | Data lines |
|---|---|
| primary-ok | 53 |
| repo-ok | 5 |
| drift | 6 |
| wrong | 0 |
| stale | 5 |
| unverifiable | 0 |

69 of 86 data lines checked: GRD1–GRD12, CPD1, TD1 and 55 of ED1–ED72. The other 17 are listed under "Not reached".

## Every data line

| ID | Verdict | Checked at | Note |
|---|---|---|---|
| GRD1 | primary-ok | `git ls-remote` 15:48 UTC; tree of `7742999` | gamenative-f7 = `7742999` (3 Dec 16:35 UTC): two `GameNative-F7-c0115b2` parts and SHA256SUMS. |
| GRD2 | primary-ok | `git ls-tree` of `6be19c7` and `7742999` | Still true on the new banana-f7 tree: APK, SHA256SUMS, build-info, apk-compare, pack-fit; no COPYING, NOTICE or source. |
| GRD3 | drift | wine.wiki `245e599`; MRs !10985, !11051, !11256 | The policy exists (14 Apr 2026) and is applied; "in May 2026 patches that named Claude" is not what the record shows (F2). |
| GRD4 | primary-ok | run E log, lines 12958–12959 | |
| GRD5 | drift | `timeline.tsv`, by run, status and cap | The status-0 medians mix 208 lines at the 30 cap with 80 at the 20 cap; run A's status 3 mixes caps too (F3). |
| GRD6 | primary-ok | the overlay's throttle lines in runs A and E | |
| GRD7 | stale | `f7d3d12probe.c` at `f5319b4^` and at HEAD | True of the 2 Dec probe; since `f5319b4` (5 Dec 06:07 UTC) the probe calls `UpdateTileMappings` (F4). |
| GRD8 | primary-ok | `stats.py` 277–298; `cli.py` 307–311 | |
| GRD9 | primary-ok | `cli.py` 290–293; `bench.py` 287, 462, 522–580 | |
| GRD10 | primary-ok | `log.py` 43–44 and 241–255 | |
| GRD11 | stale | `expert/fex/09` at HEAD; `312ec05`; patch 0006 lines 7–9 | expert/fex/09 was corrected on 4 Dec; only 0006's commit message keeps the premise (F6). |
| GRD12 | primary-ok | `2026-12-04-0214-thermalservice-after-run-a.txt` | |
| CPD1 | primary-ok | `heat.py` judge 167–300; `heatlog.py` CAPS_NOT_HEAT | |
| TD1 | primary-ok | `f7d3d12probe.c` 832–1110 and 1188–1215 | Not yet run on the phone. |
| ED1 | primary-ok | research/12-fold7-heat-fix/logs/2026-12-04-013335-fold7-oot-run-a.log | Holds at its cited source. |
| ED2 | primary-ok | research/12-fold7-heat-fix/logs/2026-12-04-030731-fold7-oot-run-e-cool | Holds at its cited source. |
| ED3 | repo-ok | chain-inbox/2026-12-04-fold7-runs/charging-events.tsv | Holds at its cited source. |
| ED4 | primary-ok | chain-inbox/2026-12-04-fold7-runs/timeline.tsv | Holds at its cited source. |
| ED6 | primary-ok | research/12-fold7-heat-fix/logs/2026-12-04-030731-fold7-oot-run-e-cool | Holds at its cited source. |
| ED7 | primary-ok | research/12-fold7-heat-fix/logs/2026-12-04-030731-fold7-oot-run-e-cool | Holds at its cited source. |
| ED8 | primary-ok | research/12-fold7-heat-fix/logs/2026-12-04-030731-fold7-oot-run-e-cool | Holds at its cited source. |
| ED9 | primary-ok | banana/research/2026-12-02-build3/README.md | Split table and warm sweep match upstream game README 282-284, 299; the light spots' GPU ms not located (see Could not verify). |
| ED10 | primary-ok | research/turnip-adreno830/02-the-fold-7-as-a-turnip-target.md | Holds; checked at Mesa a3951e61ed (freedreno device table). |
| ED11 | primary-ok | expert/mesa/05-turnip-architecture.md | Holds; checked at Mesa a3951e61ed, tu_knl_kgsl.cc. |
| ED12 | primary-ok | research/12-fold7-heat-fix/logs/2026-12-01-233021-fold7-oot-banana-f7. | Holds at its cited source. |
| ED14 | primary-ok | research/12-fold7-heat-fix/logs/2026-12-04-030731-fold7-oot-run-e-cool | Holds at its cited source. |
| ED16 | primary-ok | research/adreno-830/notes/platform-vendor-features.md | Holds at its cited source. |
| ED17 | primary-ok | research/fps/07-proving-a-30-fps-floor.md | Holds at its cited source. |
| ED19 | drift | expert/fex/06-memory-model-tso-smc-signals.md | FEX's warning belongs to the half-barrier backpatch (on), not to off: Config.json.in 637-639 (F7). |
| ED20 | primary-ok | expert/fex/01-tree-build-config.md | Holds; checked at FEX 18f5d5233. |
| ED21 | primary-ok | research/13-wine-proton/02-open-questions-answered.md | Holds at its cited source. |
| ED22 | repo-ok | research/fps/notes/gtav-translation-stack.md | Holds at its cited source. |
| ED24 | repo-ok | research/fps/notes/gtav-translation-stack.md | Holds at its cited source. |
| ED27 | drift | expert/mesa/05-turnip-architecture.md | Mesa part holds (tu_knl_kgsl.cc); its source cell says the probe has no tile-mapping call: stale since f5319b4 (F4). |
| ED29 | primary-ok | kit/gamenative/patches/0004-show-steam-cd-key.patch | Holds at its cited source. |
| ED30 | primary-ok | banana/withdrawn/0005-Banana-Native-F7-the-GPU-clock-floor-follows-the | Log part checked against the run logs. |
| ED31 | primary-ok | research/12-fold7-heat-fix/logs/2026-12-04-030731-fold7-oot-run-e-cool | Holds at its cited source. |
| ED34 | primary-ok | research/12-fold7-heat-fix/logs/2026-12-04-013335-fold7-oot-run-a.log | Holds at its cited source. |
| ED36 | drift | banana/withdrawn/0005-Banana-Native-F7-the-GPU-clock-floor-follows-the | Patch text matches; the app's path is the game's page › Performance › Speed › Keep GPU clock up (F8). |
| ED37 | primary-ok | banana/research/2026-12-02-build3/README.md | Holds at its cited source. |
| ED40 | primary-ok | research/fps/notes/ocarina-adreno830-driver-mesh.md | Log part checked against the run logs. |
| ED41 | primary-ok | research/12-fold7-heat-fix/logs/2026-12-04-030731-fold7-oot-run-e-cool | Holds at its cited source. |
| ED42 | primary-ok | chain-inbox/2026-12-04-fold7-runs/timeline.tsv | Holds at its cited source. |
| ED43 | primary-ok | research/12-fold7-heat-fix/logs/2026-12-04-030731-fold7-oot-run-e-cool | Holds at its cited source. |
| ED44 | primary-ok | research/12-fold7-heat-fix/logs/2026-12-04-030731-fold7-oot-run-e-cool | Holds at its cited source. |
| ED45 | primary-ok | research/12-fold7-heat-fix/logs/2026-12-04-013335-fold7-oot-run-a.log | Holds at its cited source. |
| ED46 | primary-ok | research/fps/05-frame-pacing-frame-generation-upscaling.md | Default 60: GameManagerService.java getInt(..., 60), read at the AOSP mirror; dumpsys commands not run. |
| ED47 | primary-ok | kit/f7kit/thermal.py | Holds at its cited source. |
| ED49 | primary-ok | chain-inbox/2026-12-04-fold7-runs/timeline.tsv | Holds at its cited source. |
| ED50 | stale | kit/f7.py | Heat log rerun 5 Dec: CPU clause now reads 200 of 400 windows, first at 83 s, reported not judged (F5). |
| ED51 | primary-ok | chain-inbox/2026-12-04-fold7-runs/timeline.tsv | Holds at its cited source. |
| ED52 | primary-ok | audit/2026-12-04-grading/05-engineering.md | Holds at its cited source. |
| ED53 | repo-ok | kit/manifests/oot-switch2.json | Holds at its cited source. |
| ED54 | stale | audit/2026-12-04-grading/04-apps-emulators.md | Ref moved twice since: 5b589ae, then 6be19c7 at 15:46 UTC (F1). |
| ED55 | repo-ok | .github/workflows/banana-native-f7.yml | Workflow lines 154-158 and 145-150 match, no retention-days set; 90 days rests on D14.42, not re-read. |
| ED58 | stale | research/STATE.md | Point stands; its example is stale: the ref now names fc32452, on an unmerged branch (F1). |
| ED59 | primary-ok | expert/dolphin/06-vulkan-backend.md | Holds; checked at Dolphin ab643b93f6. |
| ED60 | primary-ok | expert/dolphin/05-videocommon.md | Holds; checked at Dolphin ab643b93f6. |
| ED61 | primary-ok | expert/dolphin/05-videocommon.md | Holds; checked at Dolphin ab643b93f6. |
| ED62 | primary-ok | expert/dolphin/08-config-and-game-inis.md | Holds; checked at Dolphin ab643b93f6. |
| ED63 | primary-ok | expert/dolphin/05-videocommon.md | Holds; checked at Dolphin ab643b93f6. |
| ED64 | primary-ok | kit/f7kit/bench.py | Holds at its cited source. |
| ED65 | primary-ok | kit/f7kit/bench.py | Holds at its cited source. |
| ED66 | primary-ok | kit/f7kit/stats.py | Holds at its cited source. |
| ED67 | primary-ok | chain-inbox/2026-12-04-fold7-runs/timeline.tsv | Holds at its cited source. |
| ED68 | primary-ok | research/fps/07-proving-a-30-fps-floor.md | Holds at its cited source. |
| ED70 | drift | kit/f7kit/prep.py | 38 of 399 commits on HEAD 7cdab40; 36/260 and 38/247 on earlier tips; 40/265 not reproduced (F9). |
| ED71 | primary-ok | kit/f7kit/doctor.py | Holds at its cited source. |
| ED72 | primary-ok | research/12-fold7-heat-fix/logs/2026-12-04-013335-fold7-oot-run-a.log | Holds at its cited source. |

## Findings

### F1. STATE (Banana Native F7 build 4), ED54, ED58, check V42: stale: the hand-over ref now holds a build of an unmerged commit, with a 16th patch
- **Says:** "read its `build-info.txt` before signing. On 5 Dec it holds build 4 (`5b589ae`), not build 5." (research/STATE.md:58)
- **Source:** `git ls-remote https://github.com/ClockworkBlack/Compiler 'refs/builds/*'` at 15:48 UTC: "6be19c7d0e74ae2df81131dcf740e38633beacb1 refs/builds/banana-f7". Commit `6be19c7` (5 Dec 15:46:38 UTC): "Banana Native F7 build of fc32452ca235f9abdb71897b253d1547ebc6265d"; its `build-info.txt` opens with "applied: 9251af50 Banana Native F7: the battery on the five-second pace line", then build 4's patches (0005's "the GPU clock floor follows the frame" among them, no `pick 024b2509`); the APK is `banana-native-f7-v0.3.54-9251af50.apk`. `fc32452` (15:43:59 UTC, "Add a wave check to the DirectX 12 probe and the battery to Banana's pace line") is contained only in `ccr-026eea70-n7k5zm`; this repository does not hold it (`git cat-file -t fc32452`: "Not a valid object name"), and its `banana/patches/` ends at 0015. V42 still passes, because it checks only that 0005 and 0015 are applied and #710's pick is absent (kit/f7kit/verify.py:608–618).
- **Fix:** STATE `On 5 Dec it holds build 4 (`5b589ae`), not build 5.` → `It holds build 4 plus an unmerged 16th patch (`6be19c7`).` (+6 bytes; STATE is 32,756). ED54 `On 5 Dec refs/builds/banana-f7 is 131cb0a (4 Dec 22:30 UTC,` → `On 5 Dec refs/builds/banana-f7 was 131cb0a, then 5b589ae, and from 15:46 UTC 6be19c7 (build 4 plus the battery patch, built from fc32452); 131cb0a (4 Dec 22:30 UTC,`. ED58: add `The next build, 6be19c7, names fc32452, a commit only on an unmerged session branch.` V42: also fail when an `applied:` subject in `build-info.txt` has no patch in the default branch's `banana/patches/`.
- **Also stated in:** audit/2026-12-05/README.md:28 ("still holds build 4 (`5b589ae`, …)"); research/STALE-FIXED.md:146; kit/f7kit/verify.py:601–605 (V42's text); chain-inbox/2026-12-05-exam/README.md:64 (ED54), :68 (ED58).

### F2. GRD3: drift: Wine's policy date and the "May 2026, Claude" example do not match Wine's own record, and the line rests on a web search
- **Says:** "Wine's clean-room guidelines took a note on LLM-written code in April 2026, and its maintainers apply it: in May 2026 patches that named Claude were flagged under it. Checked: wine-devel and wine-gitlab archives, through a public web search (pages not opened in full)" (chain-inbox/2026-12-04-grading/README.md:13)
- **Source:** the wiki's commit `245e599` of 14 Apr 2026, "Add notes about LLM-generated code." (Clean-Room-Guidelines.md +3, Developer-FAQ.md +6). Clean-Room-Guidelines.md:40–42: "Don't use an LLM tool to generate code. There's no guarantee that the training material of that LLM respects our Clean Room Guidelines, or that its output is compatible with the LGPL." Developer-FAQ.md:54–58: "Can I contribute code generated by a Large Language Model (LLM) tool? No. The copyright and licensing status of LLM-generated code is not well-defined, and we can't assume that we are allowed to distribute that code under the Wine license." Applied: !10985 (opened 23 May, closed 27 May 2026 by its own author: "I realized that LLM-generated code is not allowed and this MR contains some LLM-generated code"); !11051 (2 Jun, closed by Wine's maintainer: "I don't think that using an LLM to churn out these kinds of "fixes" is a good use of developer resources."); !11256 (25 Jun to 7 Jul, closed; a note of 26 Jun quotes its description: "LLM APIs from Claude, OpenAI, and Gemini were actively used during development"). No May merge request naming Claude was found (gitlab.winehq.org/wine/wine/-/merge_requests/N/discussions.json).
- **Fix:** `took a note on LLM-written code in April 2026, and its maintainers apply it: in May 2026 patches that named Claude were flagged under it. Checked: wine-devel and wine-gitlab archives, through a public web search (pages not opened in full)` → `and developer FAQ took a note on LLM-written code on 14 April 2026 ("No. The copyright and licensing status of LLM-generated code is not well-defined"), and it is applied: merge requests with LLM code were withdrawn or closed in May to July 2026 (!10985, !11051, !11256, the last naming Claude). Checked: the wiki's repository (commit 245e599) and the three merge requests`; Source cell → `https://gitlab.winehq.org/wine/wine/-/wikis/Developer-FAQ`. audit 02 `updated in late April 2026` → `updated on 14 April 2026`. The conclusion (0001 cannot go as it is; B13.6 stands) holds.
- **Also stated in:** audit/2026-12-04-grading/README.md:114 ("in May, patches that named Claude were flagged under it"); audit/2026-12-04-grading/02-windows-layer.md:69 (E1.1: "late April 2026").

### F3. GRD5: drift: the status-0 medians mix two frame caps, and so do run A's
- **Says:** "status 0, headroom 0.76, GPU cap 1,100, CPU caps 2,745 / 2,649, 28.1 fps at a 30 cap. Run A at status 3: headroom 0.98, GPU cap 660, CPU caps 1,996 / 1,958, 12.7 fps" (chain-inbox/2026-12-04-grading/README.md:15)
- **Source:** chain-inbox/2026-12-04-fold7-runs/timeline.tsv grouped by run, `thermal` and `cap_fps`: run E's 288 status-0 lines are 208 at the 30 cap (headroom 0.77, GPU cap 900–967, CPU caps 2,400 / 2,438, 29.25 fps) and 80 at the 20 cap (headroom 0.70, GPU cap 1,200, CPU caps 3,532 / 4,473, 12.0 fps). Run A's 331 status-3 lines are 151 at the 30 cap (GPU cap 660, 21.8 fps) and 180 at the 20 cap (GPU cap 734, 12.2 fps), CPU 1,996 / 1,958 in both.
- **Fix:** `status 0, headroom 0.76, GPU cap 1,100, CPU caps 2,745 / 2,649, 28.1 fps at a 30 cap.` → `status 0 at the 30 cap (208 lines): headroom 0.77, GPU cap 900–967, CPU caps 2,400 / 2,438, 29.3 fps; status 0 at the 20 cap (80 lines): headroom 0.70, every cap at its top, 12.0 fps.`; `Run A at status 3: headroom 0.98, GPU cap 660, CPU caps 1,996 / 1,958, 12.7 fps` → `Run A at status 3: headroom 0.98, CPU caps 1,996 / 1,958; GPU cap 660 and 21.8 fps at the 30 cap, 734 and 12.2 fps at the 20 cap`. GRL3 is strengthened: at status 0 and missing its 20 cap, every cap was at its top.
- **Also stated in:** none found with these figures; research/STATE.md:21 ("the top pair … at status 0–2 in run E") holds.

### F4. GRD7, GRL5, ED27, kit/wine/ENHANCED.md:59: stale: the probe maps tiles since 5 Dec
- **Says:** "never calls `UpdateTileMappings`, `CopyTileMappings` or `GetResourceTiling`. Checked: `f7d3d12probe.c`, lines 598–618, and a search of the file" (GRD7); "the probe maps no tile (it never calls `UpdateTileMappings`)" (kit/wine/ENHANCED.md:59); "Enhanced's driver stop rule tests creation only" (GRL5); "lines 598-618 (and no tile-mapping call anywhere in the file)" (ED27's source cell)
- **Source:** commit `f5319b4` (5 Dec 06:07 UTC), "DirectX 12 probe: map a tile, read it back and read an unmapped one"; f7d3d12probe.c:875 "ID3D12CommandQueue::UpdateTileMappings is method 8", :1020 `stage = "tiles: UpdateTileMappings";`, :1209–1213 "Tile mapping: works … / FAILS at"; ENHANCED.md:52 "Tile mapping: FAILS (added 5 Dec 2026) | That driver is out".
- **Fix:** GRD7 `The DirectX 12 probe creates` → `The DirectX 12 probe of 2 Dec created` and `never calls` → `never called`, its Checked cell `lines 598–618` → `lines 598–618 at f5319b4^ (since 5 Dec the probe maps tiles: TD1)`; ENHANCED.md:59 `but the probe maps no tile (it never calls `UpdateTileMappings`)` → `but the 2 Dec probe mapped no tile (the tile test came on 5 Dec: step 2's Tile mapping line)`; GRL5: drop `; Enhanced's driver stop rule tests creation only`; ED27 `lines 598-618 (and no tile-mapping call anywhere in the file)` → `lines 598-618 at f5319b4^ (the 2 Dec probe)`.
- **Also stated in:** research/STATE.md:36 ("no tile mapped: inbox GRD7"), which is true of the 2 Dec run: keep.

### F5. ED50: stale: the kit reads the CPU caps differently since `6def12c`
- **Says:** "the CPU pair under 1,996 / 1,958 MHz in 1 (1,555 / 1,689 at 1,350 s, on the porch)" (chain-inbox/2026-12-05-exam/README.md:60)
- **Source:** `python3 kit/f7.py --no-log heat log research/12-fold7-heat-fix/logs/2026-12-04-030731-fold7-oot-run-e-cooler.log` at HEAD `7cdab40`: "[NOTE] CPU clocks capped below 85 % of their top clocks in 200 of 400 windows: lowest pair 1555 / 1689 MHz; first at 83 s (line 725). By load: light scenes 1 of 1, open scenes 193 of 358. Reported, not judged"; commit `6def12c` (5 Dec 06:02 UTC), "Kit: no CPU pair is a pass mark; caps are reported beside the load". The rest of ED50 matches the rerun (GPU 135 of 400 from 424 s, status 2 in 89 from 1,059 s, 1,289 MiB, 5,167 MiB, 15.1 fps over 358, 27.1 at status 0).
- **Fix:** `the CPU pair under 1,996 / 1,958 MHz in 1 (1,555 / 1,689 at 1,350 s, on the porch)` → `the CPU clocks under 85 % of their tops in 200 (lowest 1,555 / 1,689, first at 83 s; reported, not judged, since 6def12c)`
- **Also stated in:** chain/exam/grading/measurement.md:238 (a dated grading note that describes the kit before `6def12c`; leave it).

### F6. GRD11: stale: expert/fex/09 was corrected on 4 Dec; only patch 0006's message keeps the premise
- **Says:** "`expert/fex/09` says patch 0006 was "Needed: before it, the Rockstar service ran at FEX defaults" and tags it [F7] (lines 189, 196, 429); 0006's own commit message argues from the same premise." (chain-inbox/2026-12-04-grading/README.md:21)
- **Source:** commit `312ec05` (4 Dec 16:46 UTC), "Expert notes: fix commit dates and claims the queue's staging found"; expert/fex/09:196 now reads "In the working build, need untested. Before it the Rockstar service lacked the container's `FEX_*` variables but most likely had Stability's values", :429 "(not on FEX's bare defaults either". Still true of kit/wine/patches/0006-services-Pass-the-FEX_-emulator-settings-on-to-the-s.patch:7–9: "kept only a few FEX variables, so services ran under FEX's defaults (for example SMC checks by memory tracking) instead of the container's preset."
- **Fix:** GRD11 → `Patch 0006's own commit message says services "ran under FEX's defaults" (lines 7–9); expert/fex/09 said so too, tagged [F7], until 312ec05 (4 Dec) corrected lines 189, 196 and 429. Checked: both files and 312ec05`. Its contest of D8.15 and D8.16 stays for the patch message only, and staged MD13 no longer carries it in.
- **Also stated in:** none found.

### F7. ED19: drift: FEX's warning is quoted for the wrong setting
- **Says:** "Off, they are plain loads and stores, and with half-barrier off the back-patched ones get no barrier: 'aligned loadstores through the same code now become non-atomic'." (chain-inbox/2026-12-05-exam/README.md:29)
- **Source:** FEX `18f5d5233`, FEXCore/Source/Interface/Config/Config.json.in:633–639: `HalfBarrierTSOEnabled`, default true, "When TSO emulation is enabled, controls if unaligned loads and stores should be backpatched to half-barrier atomics.", "Can be dangerous due to aligned loadstores through the same code now become non-atomic."; Source/Windows/Common/TSOHandlerConfig.h:14–18: on → `UnalignedHandlerType::HalfBarrier`, off → `NonAtomic`; FEXCore/docs/MemoryModelEmulation.md:15: "On unaligned access the code gets backpatched to a non-atomic load plus a memory barrier". The warning is about the half-barrier back-patch (on).
- **Fix:** `HalfBarrierTSOEnabled back-patches an unaligned access to a plain access plus a barrier;` → `HalfBarrierTSOEnabled back-patches an unaligned access to a plain access plus a barrier, which FEX warns 'can be dangerous due to aligned loadstores through the same code now become non-atomic';` and `with half-barrier off the back-patched ones get no barrier: 'aligned loadstores through the same code now become non-atomic'.` → `with half-barrier off the back-patched ones get no barrier (NonAtomic).`
- **Also stated in:** expert/fex/06-memory-model-tso-smc-signals.md:71 ("Off: … The option text warns: "aligned loadstores through the same code now become non-atomic"").

### F8. ED36: drift: the menu path is the code's shorthand, not the page the app shows
- **Says:** "Off: DM_VK_GPU_FLOOR_AUTO=0 (live), or Game settings › Keep GPU clock up (at launch)" (chain-inbox/2026-12-05-exam/README.md:46)
- **Source:** Banana Native `v0.3.54` GameSettings.java:425–427 (`f906fa0b`: 437–439): Keep GPU clock up is added to the `speed` section (R.string.game_speed, "Speed"), beside GPU driver; the page's tabs (line 291): Performance, Game, Saves, Storage; Prefs.java:657: "Game settings › Speed › Keep GPU clock up". STATE gives the driver as "its own page (tap its tile) › Performance › Speed › GPU driver".
- **Fix:** `Game settings › Keep GPU clock up (at launch)` → `the game's page (tap its tile) › Performance › Speed › Keep GPU clock up (at launch)`
- **Also stated in:** banana/withdrawn/0005-Banana-Native-F7-the-GPU-clock-floor-follows-the-fra.patch:47 (withdrawn; leave).

### F9. ED70: drift: the commit count does not reproduce
- **Says:** "40 of the 265 commits on HEAD carry a non-UTC date (counted 5 Dec" (chain-inbox/2026-12-05-exam/README.md:80)
- **Source:** `git log --format='%ai|%ci' HEAD` at `7cdab40` (5 Dec 15:45 UTC): 38 of 399 commits carry a non-UTC author or committer date; earlier on 5 Dec, 36 of 260 (the grading branch's tip) and 38 of 247 (the default branch). The offsets are not repeated here.
- **Fix:** `40 of the 265 commits on HEAD` → `38 of the 399 commits on HEAD (7cdab40)`
- **Also stated in:** none found.

### F10. The grading and kit-caps inbox headers: drift: they name the old prefixes
- **Says:** "IDs use a G prefix (GD data, GL logic, GO open items)" (chain-inbox/2026-12-04-grading/README.md:5); "IDs use a K prefix (KD data; KC a conclusion, in the logic table)" (chain-inbox/2026-12-05-kit-caps/README.md:5)
- **Source:** the same files' tables use GRD, GRL and GRO (lines 11–41) and CPD1 and CPC1 (lines 11, 17); GD and GL now belong to chain-inbox/2026-12-04-gemini-research; research/STATE.md:21 cites "GRD5, GRL3" and "CPD1".
- **Fix:** `a G prefix (GD data, GL logic, GO open items)` → `a GR prefix (GRD data, GRL logic, GRO open items)`; `a K prefix (KD data; KC a conclusion` → `a CP prefix (CPD data; CPC a conclusion`
- **Also stated in:** none found.

### F11. CLAUDE.md and the spine: drift: the 3 Dec exam count leaves out one question
- **Says:** "52 questions … (3 Dec: 16 correct, 35 partly, none wrong; …)" (CLAUDE.md:10); "(3 Dec: 16 correct, 35 partly; …)" (chain/README.md:58)
- **Source:** chain/exam/README.md:35, the All row: "**16** | **35** | **0** | **1**" (the last column is Reference wrong); chain/exam/grading/android.md:124: "**Graded 3 Dec:** reference wrong". 16 + 35 = 51 of 52.
- **Fix:** CLAUDE.md `16 correct, 35 partly, none wrong;` → `16 correct, 35 partly, none wrong, 1 reference wrong;`; chain/README.md `(3 Dec: 16 correct, 35 partly;` → `(3 Dec: 16 correct, 35 partly, 1 reference wrong;`
- **Also stated in:** none found.

## Logic, conclusions, settings, builds and open items with a problem

| ID | Problem | Evidence | Proposed fix |
|---|---|---|---|
| GRL2 | "headroom 0.98–1.00 in 93 % of its lines": 92 % lie in that band; 93 % are 0.98 or more, up to 1.03 | `timeline.tsv`, run A, status 3: 305 of 331 in 0.98–1.00, 309 at 0.98 or more, maximum 1.03 | `0.98–1.00 in 93 % of its lines` → `0.98 or more in 93 % of its lines (up to 1.03)` |
| GRL3 | Holds, but rests on GRD5's mixed medians (F3) | Run E, status 0 at the 20 cap: 80 lines, every cap at its top, 12.0 fps | Cite the split values once GRD5 is fixed |
| GRL5 | Second clause stale | kit/wine/ENHANCED.md:52 (Tile mapping stop rule, 5 Dec) | Drop `; Enhanced's driver stop rule tests creation only` |
| GRO3 | The build half is done | Commit `f5319b4`; TD1 | Needs `a build, then the phone` → `the phone (the build is f5319b4: TD1)` |

## Could not verify

- GRD3's "wine-devel archives": list.winehq.org did not answer (no HTTP status), and GitLab's notes API asks for a sign-in (401), so the `discussions.json` pages were read instead.
- ED9: the light spots' GPU times (26.1–26.2, 25.9–26.2 and 23.9–24.1 ms) are not in upstream's game README (searched); the split table and the warm sweep are (lines 282–284, 299). PR #629's text was not read.
- ED46: AOSP's own server (android.googlesource.com) did not answer; the default 60 was read at GitHub's aosp-mirror (main, `GameManagerService.java` 1587–1588: `getInt(PROPERTY_RO_SURFACEFLINGER_GAME_DEFAULT_FRAME_RATE, 60)`), which may lag AOSP.
- ED55: GitHub's 90-day default and who may download artifacts were not read again at GitHub's documentation (the line rests on D14.42).

## Not reached

- Exam data lines: ED5, ED13, ED15, ED18, ED23, ED25, ED26, ED28, ED32, ED33, ED35, ED38, ED39, ED48, ED56, ED57, ED69.
- The exam inbox's EL, EC, ES, EB and EO lines (their menu paths and defaults among them), beyond those the ten sampled gradings name.
- audit/2026-12-04-grading/ files 00, 01, 03, 04, 05, 06 and README, except where a GRD or GRL line carries their claim (02's E1.1, 03's H1 through GRL2, 04 through GRD1 and GRD2, 05 through GRD8–GRD10, README row 3).

## Leads (from your own knowledge; not facts)

- GitHub keeps Actions artifacts for 90 days by default, and on a public repository any signed-in user can download them (confidence high; check docs.github.com, "Downloading workflow artifacts" and the retention-period page).
- Earlier wine-devel threads (before April 2026) may hold the maintainers' first statements on LLM patches, which would date the policy's practice before the wiki note (confidence low; check list.winehq.org's archives when reachable).
