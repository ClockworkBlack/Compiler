# Link 22: What the queue's staging of 4 December changes

**Question.** On 4 December, 1,542 sections of the reports and expert notes were staged in the chain's form ([chain-inbox: queue](../chain-inbox/2026-12-04-queue/README.md)). Which of those findings move a test on the phone? Which chain lines did the sources show to be older than they are?

**Rests on:** C5.12, C5.13, D6.23, D5.30, O9.2, D5.5, D13.53, L13.15, L13.17, O12.1, O12.2, D12.55, D12.67, D13.18, D8.40, D14.13, D14.26, D14.31, D14.41, D15.15, D19.10, D19.12, D19.21. **Leads to:** [link 9](09-next-data.md), [link 20](20-phone-runs-and-reads.md) (the next runs), links 12–14 and 19.

**Read in full:** the queue README's "What changes" and "Open items worth a slot soon"; each line's slice in `chain-inbox/2026-12-04-queue/`, named by its staged ID. The remaining staged lines refine links without moving a conclusion, and wait in the inbox.

Written on 5 December 2026. Each source below was read again on 4 Dec, when the staging was checked and the reports were fixed. The last section lists each change it makes in earlier links; each is also marked in place.

## How it works

- The CPU's 2.0 GHz pair follows the skin, not a fixed policy D22.1 D22.2. So a cool start gives back CPU clock too L22.1.
- Build 4's Automatic settings misread this phone's normal GPU cap as heat D22.4. Keep it off L22.3.
- A Turnip A/B for GTA V changes more than the driver. FEX's cache option D22.9, DXVK's device name D22.10 and V30's depth compression D22.20 change with it L22.5 L22.6.
- Several chain lines on FEX, DXVK, Mesa and Dolphin are older than their sources D22.11–D22.19. Each is noted in the last section.

## Data

| ID | Fact | Label | Source |
|---|---|---|---|
| D22.1 | Banana Native F7 build 4's overlay at thermal status 0 (3–4 Dec): CPU caps 3,532 / 4,473 MHz (the top clocks) at headroom 0.55–0.73; stepped caps from 0.64 up (3,321 / 4,089, 3,072 / 3,513–3,840); 2,400 / 2,438 to 2,745 / 2,841 at 0.76–0.80; the 1,996 / 1,958 pair at 0.73–0.80, all still status 0 (staged QAD8) | [F7] | [runs of 3–4 Dec](../chain-inbox/2026-12-04-fold7-runs/data.md), "The clocks against headroom, at thermal status 0"; run E's log line 244 |
| D22.2 | The last 1 Dec Ocarina log reads `thermal 4, headroom 1.05` with `CPU MHz 1996/1996 1958/1958` (lines 1444, 1574): the pair also comes at status 4 (WYD1) | [F7] | [STALE-FIXED](../research/STALE-FIXED.md), the audit of 3 Dec (night) |
| D22.3 | A fresh restart left 4,706 MiB in compressed swap (4 Dec, the heat check before run A) (QAD7) | [F7] | [runs of 3–4 Dec](../chain-inbox/2026-12-04-fold7-runs/data.md), RD7 |
| D22.4 | Build 4's Automatic settings count a GPU cap under 85 % of the highest seen as a warm phone; this phone's cap sits at 900–967 MHz (75–81 %) from headroom about 0.76 at status 0, where run E held Link's house at 29–30 fps (XWL5) | [F7]; [doc] | [FPS 07](../research/fps/07-proving-a-30-fps-floor.md); Banana Native patch 0015 |
| D22.5 | Report 12's pass test needs a GPU clock of 1,020 MHz or more and MemAvailable above about 2 GiB in play; both failed in runs A and E, though run E held 29–30 fps at status 0 (XXL2) | [F7]; [doc] | [FPS 07](../research/fps/07-proving-a-30-fps-floor.md), section 6 |
| D22.6 | Run A (4 Dec) was played at Draw distance Auto with Keep cave walls on; the proof plan's run A is Draw distance 150 with Fog at the cut Light (XXD6, WYD3) | [F7]; [doc] | [FPS 07](../research/fps/07-proving-a-30-fps-floor.md), section 6; [proof plan](../research/12-fold7-heat-fix/08-proof-plan.md), line 60 |
| D22.7 | The fourth 1 Dec log (status 4 throughout) has eleven heavy windows: 210–305 ms of GPU time at 160 MHz and 209–346 ms at 222 MHz; scaled to the full clock, 28–64 ms (XGD1) | [F7]; [inferred] (the scaling) | [13-measurement-gaps/claims-ledger](../research/13-measurement-gaps/claims-ledger.md), "Error bars on derived numbers" |
| D22.8 | FEX reads every boolean option as a number (`strtoull`): a value written `true` reads as off; only `1` turns an option on (WGD8). With `EnableCodeCachingWIP` set, FEX starts each process with the 128 MiB code buffer instead of 16 MiB (WAD13). FEX's `DiskCache` defaults to false; only its Steam template turns it on (XLD2) | [doc] | [expert/fex/README](../expert/fex/README.md), "By symptom on the phone"; [expert/fex/07](../expert/fex/07-code-cache-and-performance.md), section 5; [Wine 01](../research/13-wine-proton/01-deep-research-report.md), section 4 |
| D22.9 | Since FEX-2605 (`b7bfbc3fc`, 8 May 2026), FEX sets Turnip's `tu_override_uncached_as_cache_coherent` unless the user did. Mesa's option landed on 8 May 2026 (`103887766cb`), after V30's base (main of 25 Apr) (YBD15, QED10) | [doc] | [expert/01](../expert/01-stack-on-the-fold7.md), section 5 |
| D22.10 | DXVK reports the Vulkan driver's `deviceName` as the adapter description unless `dxgi.customDeviceDesc` is set. GTA V keys its settings reset on that description (`VideoCardDescription` in `settings.xml`). `-ignoreDifferentVideoCard` is unconfirmed for current builds (YED1) | [doc] | [FPS 04](../research/fps/04-gta-v-in-gamenative.md), section 6 |
| D22.11 | Under Wine, FEX reports RDTSCP and RDPID in CPUID only when a `prctl` for the CPU index in `TPIDRRO_EL0` succeeds; otherwise both are hidden, and the slow `getcpu` path exists only in FEX's Linux mode (VXD14, VXD15) | [doc] | [expert/fex/04](../expert/fex/04-arm64-jit-backend.md), section 5 |
| D22.12 | DXVK's Direct3D 11 staging throttle: 48 MiB per submission, 3 × (144 MiB) in flight from 2.5 to 3.1, 4 × (192 MiB) only from `97a20610` (3.2) (VKD3) | [doc] | [expert/dxvk/06](../expert/dxvk/06-d3d11-and-dxgi.md), section 7 |
| D22.13 | At the pin (2 Dec), FEX main held 149 commits not in FEX-2611.1, 96 without merges; FEX-2611.1 is a side branch (VUD15, VUD16) | [doc] | [expert/fex/01](../expert/fex/01-tree-build-config.md), section 8 |
| D22.14 | Turnip on KGSL offers present timing and calibrated timestamps only from `e4415d24616` (11 Nov 2026, main, Mesa 27.0), not from 26.1 (WUD9, WUD10) | [doc] | [expert/mesa/12](../expert/mesa/12-bleeding-edge-2026.md), sections 3 and 5 |
| D22.15 | On Windows, FEX's `SMCChecks` full keeps page protection and so the write faults; it adds a check of each instruction's bytes (WCD28) | [doc] | [expert/fex/09](../expert/fex/09-wine-arm64ec-and-wow64.md), section 9 |
| D22.16 | From DXVK 3.2 (`e7162359`), the frame-rate limit's sign is ignored (`std::abs`); "engage only if exceeded" holds for 2.x to 3.1.1 (VMD1). From 2.5, VSync Half is FIFO plus a limit at half the refresh rate, not each frame presented twice | [doc] | [expert/dxvk/08](../expert/dxvk/08-presentation-and-frame-pacing.md), section 8 |
| D22.17 | `dxgi.maxDeviceMemory` and `maxSharedMemory` only lower DXVK's adapter description; `QueryVideoMemoryInfo`'s budget is unchanged (VND24). `DXVK_LOG_LEVEL` also takes `trace` (VND18). Both hold at 2.4.1 and at the pin | [doc] | [expert/dxvk/10](../expert/dxvk/10-config-debugging-testing.md), sections 6 and 7 |
| D22.18 | Dolphin: ordinary settings save at once since `82c86221` (2609a); the GPU Driver choice reaches GFX.ini only when the settings screen closes (QOD15, QOD16). Master dropped the KGSL and Mali device check on 2 Dec 2026 (QOD5). A SUBOPTIMAL from the acquire makes Dolphin submit, wait and resize the swap chain (2603, 2609) (QVD18). Save states: version 177 in 2603, 192 in 2609 (QRD8) | [doc] | [expert/dolphin/07](../expert/dolphin/07-android-app.md), section 8; [06](../expert/dolphin/06-vulkan-backend.md), sections 3.1 and 12; [02](../expert/dolphin/02-core-threads-timing-state.md), section 10.3 |
| D22.19 | Mesa fixes `5b2db4b8e3e` (in 26.3.0) and `baa85bd0782` (the KGSL repair) carry `Fixes:` trailers too (WJL2); upstream Turnip reads `TU_AUTOTUNE_ALGO` before drirc (WQL5) | [doc] | [expert/mesa](../expert/mesa/README.md), slices `expert-mesa-link11-02`, `-link12-07` |
| D22.20 | V30's base predates `9a247643ebd` (13 May 2026), so under DXVK sampled D24S8 depth images on V30 most likely run without UBWC, a cost V38 and later do not pay (WRL1) | [inferred] | slice `expert-mesa-link12-08` |
| D22.21 | With `android-strict`, a Turnip package built below Android level 35 hides `maintenance5`, `maintenance6` and `load_store_op_none`, and so cannot run current DXVK; Meson's default level is 35 (WXD4, WKL1) | [doc]; [inferred] | [expert/mesa/15](../expert/mesa/15-turnip-on-android.md), "Pitfalls" |
| D22.24 | DXVK commit 8b751b0b (4 Jul 2026, first in v3.0.1; "Tired of getting undebuggable GPU hangs.") turned secondary command buffers off on desktop GPUs; with d92226b6, tiler mode keeps them for every render pass. The Adreno 830 under Turnip takes that path on any DXVK 3.x, never on 2.4.1-gplasync (XQD1, folded 5 Dec) | [doc] | [adreno-830/notes/translation-layers](../research/adreno-830/notes/translation-layers.md), "GTA V Legacy (DirectX 11)" |
| D22.25 | GameNative's default VKD3D, 2.14.1, is a January 2025 release, older than GTA V Enhanced (4 Mar 2025); its "VKD3D 3.1" came on 4 Nov 2026 (PR #2343) without changing the default (YDD1) | [doc] | [fps/notes/gap-gtav-enhanced](../research/fps/notes/gap-gtav-enhanced.md), "Summary" |
| D22.26 | On x86 Linux GTA V Enhanced works in story mode (ProtonDB gold, 421 reports); Valve rates it Unsupported on Steam Deck for its anti-cheat set-up, and story mode there starts with `SteamDeck=1 %command%`, which drops BattlEye (YDD2) | [report]; [vendor] | [fps/notes/gap-gtav-enhanced](../research/fps/notes/gap-gtav-enhanced.md), "Summary" |
| D22.27 | GameNative adds `FD_DEV_FEATURES=enable_tp_ubwc_flag_hint=1` by itself only on Samsung phones with an Adreno 740; a known config shared from a Samsung phone keeps it on other Samsung phones, the Fold 7 included (#2379). In Mesa at `d6cc2dc` the hint is a per-GPU property and no A8xx entry sets it (YKD1, YKD2) | [doc] | [gamenative/02](../research/gamenative/02-what-gamenative-sets-on-a-fold-7.md), section 5 |
| D22.28 | GameNative's **Audio Driver** (Edit container › General): ALSA, PulseAudio (the default) and, from 1.4.2, **GNAudio** (#2476), an in-process ALSA plugin with lower CPU use by its own text, a **Low latency** switch (off by default), Bionic containers only, no microphone; its heat saving is unmeasured (YND1) | [doc]; [inferred] (the heat) | [gamenative/04](../research/gamenative/04-features-and-settings.md), section 4 |
| D22.29 | Mesa `2ce86eedc5d` (4 Nov 2026) fixes partial LRZ fast-clear on A8XX, where each LRZ slice has its own fast-clear bits; `e1852a339be` aligns the A8XX LRZ pitch to 32. Neither has a `Fixes:` trailer, so neither is in 26.3.0 or 26.3.1 (XBD1) | [doc] | [STALE-FIXED](../research/STALE-FIXED.md), "Stale statements fixed on 3 December 2026 by the desk reads of the chain's open items"; [expert/mesa/13](../expert/mesa/13-recipes.md), recipe 12 |
| D22.30 | GameNative's suggested trial of its anti-cheat mode: a new container on proton-11.0-3-arm64ec-1 with **Enable Anti-Cheat** on, a game that runs with anti-cheat on the Steam Deck, an account the owner can afford to lose, a cool start with the HUD's Limiting factor on (expected: the CPU) (YGD1) | [doc] (the menu paths); [inferred] | [gamenative/05](../research/gamenative/05-anti-cheat-mode.md), section 5 |
| D22.31 | GameNative's proton-wine tag `proton-11.0-3-20261203` (`4e69a3f`) is a fresh port of Proton 11.0-3 (`2655ade`), not a descendant of F7 Wine's base `a23e5548d1` (they part at `dc26e61847`). It carries #142's seven semaphore-recycling patch files (`android/patches/common/*semaphore_recycle.patch`), applied by `build-step-arm64ec.sh` (`WINE_SEMAPHORE_RECYCLE=0` turns it off). F7 Wine's 12 patches, applied in order to its tagged source files: all apply but one hunk each of 0002 (`debug.c`), 0004 (`signal_arm64.c`) and 0007 (`wintrust_main.c`), each a one-line call into our diagnostic log; none is already in, so 0001's bug is still there. Read 5 Dec with `git apply` on the touched files only, before GameNative's Android patches; not built | [doc] | `kit/wine/patches/`; GameNative/proton-wine at `proton-11.0-3-20261203` |
| D22.22 | `f7 doctor` on 3 Dec found Samsung's `libperfsdk.performance.samsung.so` on the phone (QAD4), and report 13 names it as the Galaxy Performance SDK's native library (XFD6) | [F7]; [doc] | [runs of 3–4 Dec](../chain-inbox/2026-12-04-fold7-runs/data.md), "The phone's own heat table and platform"; [report 13, firmware, 04](../research/13-fold7-firmware-and-android/04-coding-for-it.md), section 4.5 |
| D22.23 | GameNative offers Box64 0.4.4 (Bionic and WowBox64) as an option; 0.3.7 stays its default (PR #2178) (XLD9) | [doc] | [Wine 01](../research/13-wine-proton/01-deep-research-report.md), section 4 |

## Logic

| ID | From | Therefore |
|---|---|---|
| L22.1 | D22.1, D22.2, C5.13 | The 1,996 / 1,958 pair is a step for a warm skin (about headroom 0.73–0.80), and it also comes at status 4; at 0.73 and under the CPU had its top clocks. C5.13's "policy, not heat" does not hold: a cool start (C20.1) gives back CPU clock too |
| L22.2 | D22.3, C5.12, C20.5 | A restart does not empty the swap, so "restart" alone is not the memory test: read MemAvailable (8,000 MiB or more) after it, as C20.1 says |
| L22.3 | D22.4 | Automatic settings would hold 20 fps in a scene that runs 29–30 at status 0. Keep it off until its rule uses headroom, not the cap's share |
| L22.4 | D22.5, D22.6, L20.3 | Report 12's pass test fails runs that held their target, so judge Ocarina runs by the late-frame floor (C7.6) until it is rewritten. O9.2 is answered for Draw distance Auto only; run C (O20.1) is the read on draw distance |
| L22.5 | D22.9, D22.10, D22.20, O12.2 | A GTA V Turnip A/B (V30 against a newer Turnip) also changes FEX's host-memory caching, V30's depth compression and the adapter name the game keys its settings on. Pin the name with `DXVK_CONFIG` `dxgi.customDeviceDesc=…`, and open Settings › Graphics after each driver change |
| L22.6 | D22.8, D13.53, L13.15 | GameNative's code-map upload also costs each FEX process 112 MiB more code buffer. Whether its FEX options take effect depends on whether it writes `1` or `true` (O22.2) |
| L22.7 | D22.11, L13.17 (replaced) | Under GameNative's FEX on this phone, RDTSCP and RDPID are most likely hidden, not slow [inferred]: the `prctl` is not known on Android kernels |
| L22.8 | D22.24, D14.6, C14.4, L12.11 | A DXVK 3.x arm for Legacy runs the path DXVK's author turned off on desktop GPUs for hangs: a hang on that arm is not evidence against Turnip alone. Compare it with 2.4.1-gplasync on the same driver, and record the DXVK version with every hang (XQL1) |
| L22.9 | D22.29, D17.41, O12.2 | A Turnip has the A8XX LRZ fixes only if built from Mesa main after 4 Nov 2026, as no 26.3.x release has them: O12.2's LRZ-on arm (B2) should name its build's Mesa commit, and a depth glitch there points first at a missing fix (XBL1) |
| L22.10 | D22.31, C13.1, D16.3 | C13.1 holds: rebuild on `63a44331fa` (11.0-2 with #142, the line every launcher run used) and change one thing at a time. An 11.0-3 test build, if Enhanced needs Enable Anti-Cheat, is cheap: #142 is already in, the patches the launcher needs apply, and only three diagnostic call sites need placing by hand |

## Conclusions

| ID | From | Conclusion | Status |
|---|---|---|---|
| C22.1 | L22.1, L22.2 | A cool start, read after a restart with 8,000 MiB free, is the only lever on both CPU and GPU clocks; replaces C5.13's "policy" reading | holds (5 Dec) |
| C22.2 | L22.3, L22.4 | Keep Automatic settings off; judge Ocarina by the late-frame floor, not report 12's pass test | holds (5 Dec) |
| C22.3 | L22.5 | In every GTA V driver A/B, pin DXVK's device name and check the game's graphics settings after the swap | holds (5 Dec) |

## Open items: the data still missing

| ID | The missing data | How to get it | Needs | We expect | It decides |
|---|---|---|---|---|---|
| O22.1 | Whether the phone's FEX reports RDTSCP and RDPID | Add CPUID leaf 7 ECX bit 22 and leaf 8000_0001h EDX bit 27 to the DirectX 12 probe; run it once (VXO2) | phone | Both absent (L22.7) | L22.7, L13.17 |
| O22.2 | Whether GameNative writes FEX values as `1` or `true` | Read `FEXCoreManager.java` at v1.4.1, or the container's FEX files (WGO1) | desk | `1` (its presets are known to work) | L22.6 |
| O22.3 | Each candidate Turnip's `platform-sdk-version` | Each package's build recipe, or its extension list (WJO1) | desk; phone | 35 or more for V30 and V38 | D22.21, O12.1 |
| O22.4 | Whether the phantom-process limit is really on | `adb shell getprop persist.sys.fflag.override.settings_enable_monitor_phantom_procs` (XZO1) | adb, 1 minute | On, as D17.31 says | D17.31 |
| O22.5 | GTA V's depth format, and whether it is sampled | One launch with `TU_DEBUG` and `layout` on V30 (WRO1) | game running | Unknown | D22.20 |
| O22.6 | Whether GNAudio lowers CPU use or heat against PulseAudio | One cool-start A/B at a 30 cap on GameNative 1.4.2 or later: `f7 bench` verdict and battery temperature (YNO1) | a game that reaches play; 1.4.2 | No measurable difference at a 30 cap [inferred: sound is a small share of the CPU] | D22.28 (whether the audio driver is a heat lever) |

## Where the detail is

| ID | Topic | Read | What is there |
|---|---|---|---|
| M22.1 | Every staged line and the source of each | [queue README](../chain-inbox/2026-12-04-queue/README.md); `chain-inbox/STAGED.json` | 1,542 sections, 146 slices |
| M22.2 | Upstream slips found on the way | [queue README](../chain-inbox/2026-12-04-queue/README.md), "Upstream slips found on the way" | DXVK, Dolphin and Mesa slips reported nowhere |
| M22.3 | Sections the queue read and found nothing new in: each restates chain lines | [13-measurement-gaps/MERGE](../research/13-measurement-gaps/MERGE.md), section 1; [gamenative/07](../research/gamenative/07-bleeding-edge-and-upstream.md), section 6; [fps/04](../research/fps/04-gta-v-in-gamenative.md), section 9; [STALE-FIXED](../research/STALE-FIXED.md), "Stale statements fixed on 3 December 2026 by the chain's fold-ins and the exam" | The study's method; #2520 and the hold on updates (D16.3, C10.1); frame generation and the cap rule (D7.10, S16.8); rows that restate chain lines |

## What this link changes in earlier links

Each line named below was also marked in place on 5 Dec (long quotes of old text were shortened to make room; the full text is in git history).

- **Link 5:** C5.13 and L5.26 are replaced by L22.1 and C22.1; C5.12's restart step by L22.2; D5.5's heavy windows by D22.7; D5.30's pass test by L22.4.
- **Link 5, again:** D5.14's borrowed S25 Ultra table is the Fold 7's own (D20.1). C5.4's "30 in light scenes (likely)" did not hold bare: 21.5–21.9 fps from a 0.70 start, 29–30 only with the cooler (D20.4–D20.6); its "20 outdoors" needs less work a frame, not only air (L20.3). D5.52's GPU-cycles reading rests on D22.7's 28–64 ms range, and run E's 48.5 ms is the cool figure.
- **Link 7:** C7.1's caps stand; at Draw distance Auto the porch ran 12 fps even cooled, so "20 before open areas" needs run C's draw distance (O20.1).
- **Link 6:** D6.23 (Automatic settings) by L22.3.
- **Link 8:** D8.40: `FEX_SMCCHECKS=full` keeps the write faults (D22.15).
- **Link 9:** O9.2 is answered for Draw distance Auto only (D22.6).
- **Link 12:** D12.55 by D22.14; D12.67 is qualified by D22.19; O12.1 and O12.2 gain the confounds of L22.5 and D22.21.
- **Link 13:** D13.18's 349 is 149 (D22.13); L13.17 by L22.7; D13.53 and L13.15 gain D22.8.
- **Link 14:** D14.41 by D22.12; D14.26 and L7.21 by D22.16; D14.13, S14.4 and D14.31 by D22.17.
- **Link 15:** D15.15's last sentence is answered (D22.19).
- **Link 13, again:** D13.42's "ships Box64 0.4.4": 0.4.4 is an option, 0.3.7 the default (D22.23).
- **Link 16:** D16.33's "that name is in no public source": report 13 names it, and the phone has the library (D22.22).
- **Link 19:** D19.10, D19.12 and D19.21 by D22.18.
