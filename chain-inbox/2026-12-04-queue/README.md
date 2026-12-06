# The queue of 4 December, staged for the chain

**Result.** Every section the chain queue listed as ready on 4 December (1,542, of which 1,075 are in `expert/`) has been read and staged here, in 146 slice files of at most 20 sections each. They hold 2,195 data lines, 309 logic lines and 146 open items. 1,282 data lines were checked again in the pinned upstream source and 156 in another file of this repository; 757 were only read in their report and say so. Nothing here is in the chain yet: folding in is the owner's call (`../README.md`).

The facts that change what the chain or `research/STATE.md` says are listed below, under "What changes", most important first. Each names the staged lines to read.

## How to use it

- **A program or an agent:** read [`../STAGED.json`](../STAGED.json). Every line is there with its text, its labels and the weakest of them, whether it was checked (`src`, `repo`, `report`), its source resolved to a file and section (with the line where that section starts today), the links and chain lines it belongs to, and the chain lines it contradicts.
- **A session folding lines in:** open the slice for the link (the file names say the folder and the link), check each line you take at its source, add it to the link with a new chain ID, and cite the same section from its Source cell; the section then leaves the queue. Read "What changes" first: those lines move existing chain lines.
- **Commands:**
  - `python3 kit/f7.py chain inbox`: totals, and whether `STAGED.json` is current;
  - `--check [FILE]`: the form of one slice or all;
  - `--coverage`: ready sections not staged yet (now none);
  - `python3 kit/f7.py chain queue FOLDER --status staged`: the staged sections of a folder.

## What is here

| Source folder | Slices | Sections | Data | Logic | Open | Checked in source | Checked in the repository |
|---|---|---|---|---|---|---|---|
| `expert/` (Mesa, FEX, DXVK, Dolphin and the top files) | 74 | 1,075 | 1,533 | 205 | 96 | 1,116 | 20 |
| `research/fps` | 12 | 99 | 168 | 29 | 11 | 8 | 38 |
| `research/upstream-dxvk` | 9 | 128 | 160 | 11 | 6 | 68 | 3 |
| `research/vulkan` | 10 | 80 | 49 | 5 | 2 | 37 | 1 |
| `research/adreno-830` | 8 | 39 | 62 | 14 | 3 | 17 | 4 |
| `research/13-*` (four tracks) | 9 | 37 | 66 | 15 | 5 | 21 | 5 |
| `research/gamenative`, `memory-maps`, `turnip-adreno830` | 15 | 66 | 80 | 11 | 9 | 10 | 30 |
| Other `research/` folders and pages | 7 | 11 | 23 | 9 | 7 | 5 | 8 |
| `chain-inbox/` (the runs of 3–4 Dec, the merged branches) | 2 | 7 | 54 | 10 | 7 | 0 | 47 |
| **All** | **146** | **1,542** | **2,195** | **309** | **146** | **1,282** | **156** |

378 sections staged nothing new: the chain already held them (the slice names the chain lines), or they held method and no fact. Each is still listed in its slice with the reason.

**How it was done.** Twelve agents each took about 130 sections, read each in full, searched the chain for what it already held, and checked figures, defaults, flags, environment variables, versions and orderings in the upstream trees at the commits in [`expert/pins.json`](../../expert/pins.json) (Mesa `d6cc2dc`, FEX `efe2bb7`, DXVK `736e80b`, Dolphin `44f6a70`). A few lines were checked in other public trees, named in the line (Banana Native v0.3.54, a mirror of Samsung's S25+ kernel source). The label rules: one of the project's labels on each part of a line; a line that joins facts of different origins carries each, and counts as its weakest. Since 5 December 2026 [F7] is the owner's phone only and another person's Fold 7 is [F7-other], saying whose: every data line here with an [F7] label was read again that day, and 14 rows changed (13 from [F7] to [F7-other]: XFD2, XMD1, XOD5, XUD6, XUD7, XUD8, XUD10, XUD12, XVD5, XVD6, XYD9, XZD21 and YMD8; XOD3 gained [F7-other] for the review unit's figure beside its [8E]).

## What changes

### For the next sessions on the phone

| Finding | Staged lines | Chain lines it moves |
|---|---|---|
| On the bare phone, Ocarina did not hold 30 in light scenes: run A went from headroom 0.70 to status 3 in about 3 min and held Link's house at 21.9 fps; only run E with the cooler held 29–30. The village view ran 11.8–12.3 fps with every cap at its top (Draw distance Auto, Keep cave walls on) | XVL3, XWL1, XWL2, QAD22, QAL5 | C5.4, C7.1 (older) |
| The 1,996 / 1,958 MHz CPU pair is a step for a warm skin, not a ceiling: at status 0 the top pair, 3,532 / 4,473 MHz, held on 234 of the 500 lines (headroom 0.55–0.77), on 188 of the 220 under 0.73 (RD8) | QAD8, QAL2, XUL2, WYD1 | C5.13 (older) |
| A restart does not empty the swap: 4,706 MiB stayed | QAD7, XUL1 | C5.12 (older) |
| Build 4's Automatic settings would have held Link's house at 20 in run E, where it held 29–30: it counts a GPU cap under 85 % as a warm phone, and this phone capped the GPU at 832–967 MHz there already at status 0. Keep it off | XWL5 | D6.23; Banana Native patch 0015 |
| Report 12's pass test cannot be passed in a 30-minute session here: its GPU mark (1,020 MHz or more) fails from headroom about 0.76, its memory mark (more than about 2 GiB free) failed in both runs | XXL2 | D5.30 (older) |
| Run A was played at Draw distance Auto, not at the plan's Draw distance 150 with Fog Light: O9.2 is answered for Auto only | XXD6, XXL5, WYD3 | O9.2 |
| `thermal_pwrlevel` and `max_pwrlevel` are readable over adb (only `gpuclk` is refused), so the GPU cap can be logged for any app without root | QAD4, XJL1, XHD1 | C11.5 (partly older) |
| The heavy windows of the fourth 1 Dec log read 210–305 ms at 160 MHz and 209–346 ms at 222 MHz; scaled to full clock 28–64 ms, so 30 fps is not excluded | XGD1 | D5.5 (subsets only) |
| GameNative patch 0004 (Show CD key) has run on the phone (it ended in a CancellationException) | QBD1 | D16.34, B8.2 (older) |
| FEX reads its booleans as numbers: a value written `true` reads as off, only `1` turns an option on. Whether GameNative writes `1` or `true` is open | WGD8, WGO1 | — |
| GameNative's default code-map capture (`FEX_ENABLECODECACHINGWIP=1`) also starts each FEX process with a 128 MiB code buffer instead of 16 MiB; FEX's disk cache is off in GameNative containers | WAD13, WAL1, XLD2 | D13.53, L13.15 (refines) |
| Since FEX-2605 FEX sets Turnip's `tu_override_uncached_as_cache_coherent`; Mesa added that option on 8 May 2026, after V30's base, so a driver A/B against a newer Turnip also changes this | YBD15, YBL1, QED10, QEL1 | O12.2 (a confound) |
| DXVK reports the driver's own device name to the game unless `dxgi.customDeviceDesc` is set, so a driver swap may reset GTA V's settings | YED1, YEL1 | O12.1, O12.2 |
| Dolphin: a save state from the installed 2603a will not load in 2609b (state version 177 against 192); use in-game saves across the update | QRD8 | — |

### Chain lines that read older than their source

| Chain line | What the source says | Staged lines |
|---|---|---|
| L13.17 | RDTSCP and RDPID do not keep a slow path under Wine: in FEX's ARM64EC module, without `SupportsCPUIndexInTPIDRRO`, both are unimplemented and hidden from CPUID; the slow path exists only on Linux hosts | VXD14, VXD15, VXL1, VVD12, VVL1 |
| D14.41 | DXVK's Direct3D 11 staging throttle allows 3 × 48 MiB (144 MiB) from 2.5 to 3.1; 4 × (192 MiB) only from `97a20610` in 3.2 | VKD3, VKL1, VGD18 |
| D13.18 | FEX main had 149 commits not in FEX-2611.1 at the pin (96 without merges), not 349; 2611.1 is a side branch | VUD15, VUD16, WDD21, WED2 |
| D12.55 | Present timing and calibrated timestamps reach Turnip on KGSL only with `e4415d24616` (11 Nov 2026, main only), not in 26.1 | WUD9, WUD10, WUL1 |
| D8.40 | `FEX_SMCCHECKS=full` keeps the write faults; it does not avoid them, as `kit/wine/README.md` says | WCD28, WCL4 |
| D14.26 | From DXVK 3.2 the sign of the frame-rate limit is ignored; the line holds for 2.x to 3.1.1 | VMD1, VMD5; `expert-dxvk-link14-09`, Corrections found |
| L7.21 | "VSync Half presents each frame twice" holds for DXVK 2.4.1 only; from 2.5 it is FIFO plus a limit at half the refresh rate | `expert-dxvk-link14-09`, Corrections found |
| D14.13, S14.4 | `dxgi.maxDeviceMemory` and `maxSharedMemory` only lower the adapter description; the QueryVideoMemoryInfo budget is unchanged (2.4.1 and the pin) | VND24 |
| D14.31 | `DXVK_LOG_LEVEL` also takes `trace` (2.4.1 and the pin) | VND18, VED13 |
| D14.1 | DXVK report 19 says D7VK needs a Vulkan 1.4-class driver; DXVK's own gate is Vulkan 1.3 plus 53 features (the chain line is right, the report is not) | ZFD11 |
| D16.33 | `libperfsdk.performance.samsung.so` is named in report 13 section 4.5 and was found on the phone | XFD6 |
| D19.12 | Dolphin saves the GPU Driver choice only when the settings screen closes, but ordinary items, the back end included, save at once since `82c86221` (2609a) | QOD15, QOD16 |
| D19.10 | The kernel-device condition holds up to 2609b; Dolphin master dropped it on 2 Dec 2026 | QOD5 |
| D19.21 | Only a SUBOPTIMAL from the present is ignored on Android; one from the acquire makes Dolphin submit, wait and resize the swap chain (2603 and 2609) | QVD18 |
| D12.67 | Two released A8xx fixes (`5b2db4b8e3e`, `baa85bd0782`) carry `Fixes:` trailers too; the line holds only for unreleased fixes | WJL2 |
| D15.15 | Upstream Turnip reads `TU_AUTOTUNE_ALGO` before drirc (D17.40 already confirms it for V30) | WQL5 |
| D13.42 | Box64 0.4.4 is an option in GameNative; 0.3.7 stays the default (PR #2178) | XLD9 |

### Reports and notes that needed a fix (fixed on 4 Dec)

Each row was read again at its source and the file corrected in place on 4 Dec; the rows are in [STALE-FIXED.md](../../research/STALE-FIXED.md), the expert ones also in [expert/CHANGELOG.md](../../expert/CHANGELOG.md). Where the second reading differed from the staging, the cell below says so. The staged lines still carry the old reading until they are folded in.

| Where | Says | The source says | Staged lines |
|---|---|---|---|
| `kit/wine/README.md` | `FEX_SMCCHECKS=full` "avoids those faults" | It keeps them | WCD28 |
| `expert/dxvk/08` section 13, `expert/dxvk/11` "Two settings…" | GameNative's frame-rate field uses `DXVK_FRAME_RATE` | Overturned by D17.42 | VPD3; `expert-dxvk-link14-09` and `-12`, Corrections found |
| `expert/dxvk/09` "Extensions" | `dxvk.maxMemoryBudget` caps heaps without VK_EXT_memory_budget | `updateMemoryHeapBudgets()` returns early without it | VMD28 |
| `expert/dxvk/README.md` "By symptom on the phone" | A Direct3D 9 game takes an AMD path on Adreno | Only from DXVK 2.7 (`d121ec5d`); 2.4.1 passes Qualcomm's vendor ID | VCD12, VBD6 |
| `expert/fex/09` section 6 and P5 | The Rockstar service ran on FEX defaults before patch 0006, which was "Needed" | D8.16, L8.9, C8.5 (newer) | WCD15 |
| `expert/fex/08` banner and "Not covered" | FEX's Linux mode never runs on the phone | It does in GameNative's anti-cheat mode (D13.43, D13.51) | WBD2, WBL1 |
| `expert/fex/04` section 11 | Fault-free synchronous faults since `065ea01e1` (23 Nov) | ARM64EC since `27cfd41bf` (13 Oct, FEX-2611); WOW64 and Linux 22–23 Nov | VXD27 |
| `expert/mesa` 06, 09, 10, 11, 15 and the README | Commit dates | Several are author dates; the landing dates differ by days to months (each listed in its slice's "Corrections found"), e.g. the `noconform` removal landed on 23 Sep 2026, so V30 still parses it | WOD23, WTD20; `expert-mesa-link12-09` and `-14`, Corrections found |
| `expert/dolphin` 03, 04 "How to check" | "Total failed tests: 0" means a pass | The script sums every exit status it pushes; the verdict is gtest's `[  PASSED  ]` | QXD9, QYD1 |
| `expert/dolphin` (menu text) | `render_time.txt` | Dolphin writes `render_times.txt` | QPD9 |
| `research/13-measurement-gaps` README §1 and §4 | adb's GPU-clock read was never tried; the kit's message is a test fixture | `f7 doctor` read it on 2 and 3 Dec (Permission denied for `gpuclk`) | XHD1, QBD12 |
| `research/adreno-830` power note | The perf-mode tag applies from 1,050 MHz | From DDR 2,736 MHz, so every step from 734 MHz up (its own fact-check, D11.8) | XND1; `research-adreno-830-link5`, Corrections found |
| `research/13-banana-native` design patterns, P5 | The "Turnip before Qualcomm 512.800" rule is in the Orbitals note | It is in another game's `game.tsv` and the `qcom_old` test in `vka_dev.c` | XDD1, XDD2 |
| `research/fps/06` section 3.4; `memory-maps/01` section 4 | 0.63–1.19 blocks a pipeline; a "25-hour session" | Two phases (0.63–0.68 while prewarming, 1.13–1.19 after an area load); 25 h kept: upstream says the session was suspended in between, so it is wall-clock time; the 185,000 frames are about 2.7 h of play [inferred] (YPD4's "2.5 hours" did not hold) | YRL2, YPD4 |
| `research/fps/06` section 4.1 | `dxgi.maxDeviceMemory` is "the DXVK budget" | It is the memory reported to the game (D14.13) | `research-fps-link14`, Corrections found |
| `research/gamenative/03` | New containers get FEX 2611-gn-13 | On 1.4.1 they get gn-7; gn-13 is the prerelease default (D17.2) | `research-gamenative-link11`, Corrections found |
| `chain-inbox/2026-12-04-fold7-runs/data.md` | RD20's caps; RD9's steps | GPU cap 525–1,100 MHz (607–734 on most lines), CPU down to 960 MHz; RD9 omits 832 MHz (the staging's 525–967 did not hold) | QAD9, QAD30; `chain-inbox-2026-12-04-fold7-runs-link5`, Corrections found |
| `research/fps` ledgers | prior-device-74, -76, prior-ocarina-60, -66, -69, -106, prior-gtav-61, -64 "current" | Overturned or superseded (D7.33, D6.23, RD19; Android 17 is not installed) | `research-fps-link7-02`, `-link11` and `-link18`, Corrections found |
| Banana Native patch 0015's table (`banana/`) | Settings › Automatic settings | Settings › Display › Automatic settings (D6.23, D18.21). STATE.md already had the right path. Not edited: a push under `banana/` starts a full build | XWD2; `research-fps-link7-01`, Corrections found |

### Upstream slips found on the way (reported nowhere)

DXVK: `d3d9.floatEmulation=False` behaves like Strict (VID14); the fragment-output pipeline library's error text is the vertex-input one's (VID5); `SetResourceMinLOD()`'s warning never prints (VKD8); dxbc-spirv's `lowerUdiv` option is dead (VJD5). Dolphin: libadrenotools is missing from `Externals/licenses.md`, and `LICENSES/` has no MPL-2.0 or Apache-2.0 text (QID3). Mesa: `docs/meson.rst` contradicts `meson.build` on `b_ndebug` (WKD4). Each project's rules for AI help are in [`expert/00-ai-rules.md`](../../expert/00-ai-rules.md): only the owner may send anything.

## Open items worth a slot soon

| Item | Why |
|---|---|
| VXO2 | A CPUID read on the phone settles L13.17 (RDTSCP and RDPID hidden or slow) |
| WGO1 | Whether GameNative writes `1` or `true` into FEX's options |
| WJO1 | The SDK level of each Turnip candidate: built below 35 with `android-strict`, it hides maintenance5, maintenance6 and `load_store_op_none`, and no DXVK game starts (WJL3, WKL1, WXD4) |
| VXO1 | Whether GameNative's FEX carries three November fixes missing from FEX-2611 and 2611.1 (trap flag after a syscall, a host-stack leak on each CPUID exit, fault-free signals for WOW64) |
| XZO1 | `f7 doctor` does not read `persist.sys.fflag.override`, so D17.31's "switch off" may be a misread |
| WRO1 | Whether GTA V samples D24S8 depth: V30 predates the fix that keeps it compressed under DXVK (WRL1) |
| WJO2 | Whether a native backtrace from `MESA_VK_ABORT_ON_DEVICE_LOSS=1` can be read on the phone |
| QOO1, QPO1, QRO1, QYO1 | A clone of Dolphin's 2609b tag, to confirm which master-only changes it lacks |
