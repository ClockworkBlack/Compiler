# Compiler

Research notes on running Windows PC games, recompiled console ports and emulated games on Android, specifically on a Samsung Galaxy Z Fold 7 (Snapdragon 8 Elite for Galaxy, Adreno 830), and on what could be built to make that work better.

**Start here:** [research/STATE.md](research/STATE.md) has what is true now, what each fix does and what is still open; [research/README.md](research/README.md) maps every report. All research lives under [`research/`](research/README.md).

## Research

| # | Report | Date | Covers |
|---|---|---|---|
| 01 | [Running Windows PC games on a Galaxy Z Fold 7](research/01-windows-pc-games-on-galaxy-z-fold-7.md) | 2026-11-30 | Feasibility of GTA V, GTA VI and NFL Street; recompilation vs. compatibility layers vs. console emulation vs. streaming; GameNative setup guide |
| 02 | [Cutting-edge fixes, build-vs-use verdict and roadmap](research/02-cutting-edge-fixes-build-vs-use-roadmap.md) | 2026-11-30 | Adreno 830 driver state and driver order; reliability playbook; FEX/Box64/ARM64EC translation speed; NFL Street Reborn on Android Dolphin; whether to build a recompiler; ranked build roadmap |
| 03 | [Running recompiled PC ports, and closing the open questions](research/03-running-recompiled-ports-and-open-questions.md) | 2026-11-30 | Runtime paths for recompiled and decompiled ports (native Android first, GameNative as fallback); answers and on-device experiment designs for open questions B1–B14; runtime-selection manifest schema; extended benchmark harness; updated roadmap |
| 04 | [Getting past AVX-to-NEON translation: native ARM64 builds for recompiled ports](research/04-native-arm64-builds-vs-avx-translation.md) | 2026-11-30 | Why AVX translation is a small cost for these ports; how FEX and Box64 handle AVX on NEON; native Android builds as the answer; options table; build outlines; measurement plan E-A4 |
| 05 | [A long-term, day-one system for running new recompilations](research/05-day-one-system-for-new-recompilations.md) | 2026-11-30 | What the "Ocarina of Time recompile" actually is (the N64 OoT: Recompiled, and the Switch 2 remake recompiles); what new recompiles ship; a ranked runtime ladder; Windows ARM64 builds in Wine; tool architecture, manifest v2 and phased roadmap |
| 06 | [Running Switch 2 games natively alongside the Windows stack](research/06-switch-2-games-natively-alongside-windows-stack.md) | 2026-11-30 | The Android routes for the Switch 2 remake of Ocarina of Time compared and ranked for 12 GB and 16 GB Fold 7 models; why it is slow; all approaches from native runners to streaming; what to build; how it coexists with the Windows stack; measurement plan |
| 07 | [Closing the open challenges for Banana Native and Anka Native](research/07-closing-open-challenges-banana-anka.md) | 2026-11-30 | Fixes for every open problem with the two top-ranked Switch 2 runners: mesh-shader lowering, drivers, 12 GB memory, shader compilation, thermals and pacing, frame generation, trust and maintenance; build specifications and roadmap. Includes a source pass that replaced hedged wording with named sources |
| 08 | [Claude: build plan for a Fold 7 translation and runtime layer](research/08-claude-build-plan-fold7-runtime-layer.md) | 2026-11-30 | Architecture decision for a "Wine/Proton-like" layer (Fold7 Runtime Kit on top of GameNative, not a new translator); Android 17 / One UI 9 findings; build specifications B0–B13; per-game answers for GTA V, the Switch 2 Ocarina recompiles and NFL Street Reborn; roadmap, measurement plan, risk register |
| 09 | [Gemini: fact-check of report 08](research/09-gemini-fact-check-of-report-08.md) | 2026-11-30 | Gemini's raw, unchecked fact-check of report 08 and its "F7RK v2" plan: Android 17 firmware, GameNative 1.4.1 and PR #2520, HOOKSHOT-ARM, ntsync-android, Force SSBS, Samsung GOS spoofing, frame generation and presentation |
| 10 | [Gemini: fact-check of the research archive](research/10-gemini-fact-check-of-research-archive.md) | 2026-11-30 | Gemini's raw, unchecked response to the reports 01–09 archive, in full (it could not read the files' text): a "Fold7-OmniLayer" plan with a hardware and OS audit; per-game blueprints for GTA V (bionic Proton ARM64EC layers + FEX 2611), the Switch 2 Ocarina (Swap2-Native and a proposed "Swap2-Fold7" fork) and NFL Street Reborn ("RebornSync-Android"); a nine-patch "Fold7-Turnip" driver; a zero-copy display and fold-continuity layer; a "RecompForge-ARM64" build system; a build-vs-patch matrix and roadmap |
| 11 | [Claude: fact-check of Gemini's F7RK-Unified document](research/11-claude-fact-check-of-gemini-f7rk-unified.md) | 2026-11-30 | Claim-by-claim check of Gemini's "F7RK-Unified" plan (D1–D28): PR #2520 merge commit, SSBS fix already shipped, ntsync and FEX cache defaults, com.tencent.ig rejected, Switch 2 runner items already upstream; keeps the thin shell plus separate apps; ranked build list, honest sustained targets and a no-root measurement plan |
| 12 | [Claude: fixing heat on the Fold 7 for Banana Native and other game runners](research/12-fold7-heat-fix/README.md) | 2026-12-02 | A folder, not one file. The 1 December Banana Native log read line by line (thermal status 4 before the first frame, GPU held at 160–222 of 1,200 MHz); where the heat comes from; a start-cool checklist; the runner's cool profile; build changes for Banana Native F7 with a ready patch; Samsung settings; coolers, posture and charging; a power budget; a proof plan; evidence files with sources and a skeptic's re-check of every finding |

### FPS research (2 December 2026)

[`research/fps/`](research/fps/README.md) is a separate study of one question: how to **maintain at least 30 fps** on the Fold 7 in the Switch 2 *Ocarina of Time* in Banana Native and in GTA V in GameNative. Sixteen research angles, each with an independent fact-check of its decisive claims (192 claims: 97 confirmed, 93 corrected, 1 refuted, 1 not confirmed). Its reports also take in the owner's own Ocarina logs of 1 December 2026 (report 12): four sessions, all started hot. GTA V has not been measured on the phone.

| # | Report | Covers |
|---|---|---|
| FPS 01 | [Action plan](research/fps/01-action-plan.md) | Starting each session cool, what to read off the phone, settings for each game, experiments in order, what to check when the floor breaks |
| FPS 02 | [The Fold 7 as a heat and power problem](research/fps/02-fold-7-heat-power-and-samsung-limits.md) | Ten published stress runs, what the owner's phone allowed on 1 December, the headroom rule, a watt budget, Samsung's clock clamp, software switches, coolers and charging |
| FPS 03 | [Ocarina of Time in Banana Native](research/fps/03-ocarina-of-time-in-banana-native.md) | The 60/30/20 frame step, the owner's hot Fold 7 sessions, what has been measured on Adreno 830, every lever with its measured effect, drivers, the Banana Native F7 build, expectations scene by scene |
| FPS 04 | [GTA V in GameNative](research/fps/04-gta-v-in-gamenative.md) | What limits the frame rate under translation, 30 against 40, stack and in-game settings, the Enhanced edition |
| FPS 05 | [Frame pacing, frame generation and upscaling](research/fps/05-frame-pacing-frame-generation-upscaling.md) | Quantised frame times on a 120 Hz panel, where to cap in each app, what frame generation and scaling can and cannot do |
| FPS 06 | [Memory and platform stability](research/fps/06-memory-and-platform-stability.md) | Memory kills, the memory-map crash, Android 17's memory limiter (only after a firmware update), firmware and custom-driver exposure |
| FPS 07 | [Proving a 30 fps floor](research/fps/07-proving-a-30-fps-floor.md) | A definition of "holds 30", no-root tools, where the kit falls short, the run protocol, the order of experiments |
| FPS 08 | [Claims ledger](research/fps/08-claims-ledger.md) | Every decisive claim with its fact-check verdict and source; the researchers' notes and fact-check files are in `notes/` |

## Objects: Ocarina of Time on Banana Native

[`research/objects/`](research/objects/README.md) (2026-12-02) covers how to make every object and item in the Switch 2 *Ocarina of Time* show properly on Banana Native on the Fold 7: no pop-in, no flicker, no objects turning gold and then back to normal.

| File | Covers |
|---|---|
| [README](research/objects/README.md) | An update for the owner's phone and the F7 build, **which settings to use when** (picture or frame rate), the bottom line, what only upstream can fix |
| [01 Symptoms, causes and fixes](research/objects/01-symptoms-causes-fixes.md) | Every known cause of vanishing, pop-in, flicker and wrong colours, with status as of 2 Dec 2026 and Fold 7 relevance |
| [02 Gold flashes](research/objects/02-gold-flash.md) | Twelve ranked candidates for objects turning gold and back, and a step-by-step way to tell them apart |
| [03 Settings profile](research/objects/03-settings-profile.md) | Visual-correctness settings for the 12 GB and 16 GB Fold 7, the driver choice, first-run procedure and trade-offs |
| [04 Test and diagnosis](research/objects/04-test-and-diagnosis.md) | Tools, log lines, switches, test spots, counting methods and upstream reporting |
| [05 Upstream work](research/objects/05-upstream-work.md) | Fixes merged but unreleased, changes still needed, and what other runners of the same game found |
| [Sources](research/objects/sources.md) | All sources, grouped |

## Memory maps: the Fold 7's limit and what fills it

[`research/memory-maps/`](research/memory-maps/README.md) (2026-12-03) explains Banana Native's memory-map crash on the owner's phone:
- why Qualcomm's driver fills the maps: about 2.6 host blocks a pipeline, each its own map with guard pages;
- the Fold 7's limit: 65,530, by inference, and how the new f7-maplimit probe measures it without root;
- why the app's count reads at least 631 lines high;
- what fills the maps on the phone with the F7 build's arena, where Banana Native's own guest memory is the largest part.

Every fact is also a record in [facts.json](research/memory-maps/facts.json), tied to its source and to the facts it rests on.

| File | Covers |
|---|---|
| [README](research/memory-maps/README.md) | The answer, what to do, how the folder fits the repository |
| [01 Why the maps fill](research/memory-maps/01-why-the-maps-fill.md) | Kernel accounting and merge rules, the driver's host blocks, Scudo's guard pages, the arena, kgsl and dma-buf maps, the guest block |
| [02 The Fold 7's limit](research/memory-maps/02-the-fold-7-limit.md) | Where 65,530 comes from, SELinux, the `[page size compat]` lines, the crash points, f7-maplimit |
| [03 The map budget](research/memory-maps/03-the-fold-7-map-budget.md) | Every reading of the 1 December log, what each group is, rates, other devices, the space left |
| [04 What to watch and measure](research/memory-maps/04-what-to-watch-and-measure.md) | `f7 maps log`, the levels, measuring the limit, the open tests |
| [facts.json](research/memory-maps/facts.json), [sources](research/memory-maps/sources.md) | The facts as records with their chain; every source with its passage |

## Fold7 Runtime Kit

[`kit/`](kit/README.md) turns the research into a working system: one ladder that decides how any release runs on the phone, one manifest per game (`compiler/manifest@2`), a no-root benchmark, repeatability check and A/B harness (report 11's *f7bench*) with the research's pass/fail rules, a daily release watcher, and patches for a GameNative fork. Every command writes a session log (each step, every adb call, errors with tracebacks, raw outputs) and `f7 bundle` zips logs with personal details removed for troubleshooting.

| Part | What it is |
|---|---|
| [`kit/f7.py`](kit/f7.py) | The `f7` command line (Python standard library only): `doctor`, `sources`, `import`, `library`, `classify`, `plan`, `launch`, `bench`, `repeat`, `ab`, `heat`, `maps`, `ladder`, `watch`, `nfl`, `logs`, `bundle` |
| [`kit/tools/maplimit/`](kit/tools/maplimit/README.md) | f7-maplimit: measures the phone's memory-map limit without root (built for the phone by the Kit tests workflow) |
| [`kit/manifests/`](kit/manifests) | GTA V Legacy, Ocarina of Time (Switch 2), NFL Street Reborn, Ship of Harkinian, and one template per path |
| [`kit/watch/projects.json`](kit/watch/projects.json) | The tracked recompile projects, back ends, runners and drivers |
| [`kit/gamenative/`](kit/gamenative/README.md) | Patches: frame caps on divisors of 120 Hz that step down on heat, the Samsung Performance SDK fix, FEX code uploads off |
| [`.github/workflows/`](.github/workflows) | Kit tests (Linux, Windows, macOS), the daily release watch, and the GameNative F7 build |

## Banana Native F7

[`banana/`](banana/README.md) builds Banana Native for the Fold 7: the official v0.3.54 release plus chosen upstream fixes (first: PR #629, the cheaper Keep cave walls for Ocarina of Time) and our own patches. The APK installs next to the official app and takes the official app's exported pack, so there's no new Prepare. The build runs on every push to the folder (`.github/workflows/banana-native-f7.yml`).

## Corrections log

Later reports overturned some assumptions in earlier ones. The earlier reports have been fixed in place, with each fix marked "Corrected" or "superseded", and each has a summary of its corrections at the top. This table records what changed. Rows corrected by "FPS" come from the FPS research of 2 December 2026; reports 01–11 and the kit have not yet been edited for them.

| Earlier assumption | Made in | Corrected by | Current position |
|---|---|---|---|
| GTA V is held near 30 FPS by x86-to-ARM translation of its simulation | 01 | 02 | Mostly a configuration artefact: the game's default "VSync Half" setting locks 30 FPS. Plan for 40–50 FPS bursts and a 30–40 FPS sustained cap (an estimate; no controlled Fold 7 run exists yet) |
| Use a Box64 or FEX speed preset, and cap frames with the game's own VSync | 01 | 02 | A bionic container with ARM64EC Proton 11 and FEX; the game's VSync off; the frame cap set in the launcher; the GPU clock floor raised |
| Mature Turnip builds don't cover the Adreno 830, so use the Vortek wrapper | 01 | 02 | A830 support has been upstream since Mesa 26.1.0 and community A8xx builds carry fixes. Vortek is a last resort. A8xx Turnip is still experimental |
| NFL Street Reborn on Android is an unverified idea | 01 | 02, 03 | The pre-3.0 release has been shown running in official Dolphin for Android. Version 3.0 is unconfirmed, and online play is PC-only |
| A clip-on cooler helps a lot | 01 | 02, 03 | Plausible, but no Fold 7 measurements were found |
| Pin GTA V to the "big cores" (mask `f8`) and park launchers on small cores | 02 | 03 | The 8 Elite has 2 prime + 6 performance cores and no small cores. Use report 03's masks and pin from inside the container. The gain is unverified on this chip |
| Mesa merge request 46551 may not have landed | 02 | 03 | Merged on November 20, 2026 |
| A ReXGlue Gears of War 2 port ships an Android APK | 02 | 03 | Could not be verified |
| Recompiled ports are AVX-heavy, and AVX-to-NEON translation is a large cost | 03 | 04 | They are mostly SSE-level code. Only Unleashed Recompiled requires AVX. The cost is small |
| Windows ARM64 builds in Wine are unproven or not viable | 03, 04 | 05 | Workable since a November 9, 2026 fix in GameNative's Proton 11. A self-built Windows ARM64 binary is the second-choice path |
| A profile-guided ahead-of-time translator on FEX is worth building | 02, 03 | 04, 05 | Dropped for recompiled ports. Native ARM64 builds are the better investment |
| The "Ocarina of Time recompile" is part of Zelda 64: Recompiled | request for 05 | 05 | It isn't. OoT: Recompiled is a separate, Windows-only N64 project, and a separate group of projects recompiles the Switch 2 remake |
| Hookshot v2.3.2 is the latest; Banana Native is in its 0.3.12 era; GameNative's default is Proton 11.0-2 rebuild 10 | 05 | 06 | Hookshot v3.0.1 (21 Nov 2026); Banana Native v0.3.54 (28 Nov), with a new lead maintainer and signing key from 30 Nov; rebuild 12 with FEX 2611-gn-7 |
| Use Turnip for the Switch 2 runners, as for Windows games | 05 | 06 | For Ocarina, Banana Native recommends Qualcomm's system driver, where it measures about 26–30 fps in Kokiri Forest. Turnip is 1.5–2× slower there |
| Banana Native reaches 25–30 fps on a Snapdragon 8 Elite phone (press figure) | 05 | 06 | That figure was frame-generated from a base of about 15 fps |
| Anka Native's repository is the copy linked in report 05 | 05 | 06 | The author's repository is EddizEge/AnkaNative. The earlier link was a look-alike and was removed |
| Anka Native is MIT-licensed; RAM Plus adds storage swap; Qualcomm's 891.14 driver may hide a mesh pipeline on the Adreno 830 | 06 | 07 | Most Anka code is MIT but the app as a whole is GPL-3.0-or-later; RAM Plus is compressed RAM; no public evidence for the hidden pipeline |
| The Fold 7 runs Android 16 / One UI 8–8.5 | 01–06 | 07 (source pass) | Firmware trackers list Android 17 / One UI 9 builds for the US model from September 2026. Read the Android version and GPU driver version off the phone before relying on driver or settings advice |
| Samsung's bypass charging needs 21% battery; Arm ASR became open source in 2026; Mesa MR 46551 is carried ahead of merge | 07 (first draft) | 07 (source pass) | 20% battery and a 25 W PPS charger, per Samsung; open source since March 2025, per Arm; merged on November 20, 2026, as report 03 found |
| The Fold 7 may be on Android 17 (trackers list builds) | 07 | 08 | Stable One UI 9 / Android 17 is out for SM-F966U1 (F966U1UEUCCZIH; security build F966U1UESECZK2, 7 Nov 2026); GameNative PR #2520 documents an Android 17 SIGILL in the adrenotools bypass |
| Vortek is a safe last resort | 02, 07 | 08 | May crash on Android 17 (its renderer keeps the old constructor, per PR #2520); avoid until verified |
| GameNative presents through its X server | 01–03 | 08 | Gamescope is GameNative's default renderer on Adreno since v1.4.0 |
| DXVK 3.1.1 is current | 07 | 08 | DXVK 3.2 released 26 Nov 2026 |
| Reborn's Dolphin fork source may be findable | 02–07 | 08 | Still unpublished; the public TheMac3/NFLStreet-dolphin fork belongs to the separate NFLStreetRemastered project |
| Dolphin 2609b dated 7 Nov 2026 | 02 | 08 | 8 Nov 2026 |
| Hookshot is the main Switch 2 Ocarina project | 05, 06 | 08 | Triforce (built off Hookshot, merged with NX2navi) is consolidating; no project ships an Android build |
| GameNative PR #2520's commit is e69451f; Vortek can be rebuilt | 08, 09 | 11 | Merge commit 7a79381 (27 Nov 2026); Vortek has no source in GameNative, so hide it on Android 17 |
| No launcher uses ADPF or thermal headroom; the governor (B4/B5) is a new module with one ADPF session over game threads | 02, 08 | 11 | GameNative already has thermal headroom, an adaptive frame cap, a Samsung Performance SDK driver and no-root affinity. ADPF sessions only take the calling process's threads. B4/B5 become patches to that code; check that the Samsung SDK library actually loads |
| Proton 11 needs a Wine MR 12262 (SSBS) backport; proton-11.0-3-20261130 is commit 2d06b1a | 09, 10 | 11 | Already in GameNative's proton-wine (PR #89, re-enabled by #123 on 8 Nov 2026); the tag commit is adeddb9 |
| NTSYNC_SPIN_ITERS and WINE_FAST_YIELD should be on by default | 09 | 11 | ntsync-android says 0 stays the default; both are per-game A/B items |
| Use a com.tencent.ig build flavor to avoid Samsung throttling | 09, 10 | 11 | Rejected: no method behind the numbers, and the clamp held regardless of package name |
| Build PC-side prepare, an Anka alias port, mesh dispatch merging, an onTrimMemory shrink and a Triforce/HOOKSHOT-ARM NDK port for Ocarina | 09, 10 | 11 | PC packing exists in Banana since v0.2.0; Banana/Swap2 already have the alias; close mesh experiments gained little; foreground apps get no RUNNING_* trim levels since Android 14; the NDK port has no basis. Ocarina targets: 30 in light scenes, 20 outdoors |
| FEX_DISKCACHE and lazy AFP are unverified | 02–09 | 11 | Both real (FEX 2609+; K1r0h FEX-2611.1-xla, measured in FFXIV). A/B items for GTA V |
| The Fold 7 runs Android 17 / One UI 9 | 07 (source pass), 08, 11 | 12 | The phone's own logs say Android 16 (SDK 36) with Qualcomm driver 512.800.39 of April 2025. One UI 9 exists for the model and is not installed; updating is a separate, measured step, not a heat fix |
| "Keep GPU clock up" helps thermals | 06 | 12 | It costs heat. Up to Banana Native v0.3.54 the GPU clock floor was at its highest setting on this phone even with that switch off; upstream turned that default off on 30 Nov 2026 (pull request 710) |
| Expect clocks to fall within about 10 to 15 minutes (10 to 20 in report 01) | 01, 06 | 12 | No Fold 7 session has started cool. From thermal status 2 the phone reached status 3 after 4.7 minutes of play; at status 4 the GPU was held at 160–222 of 1,200 MHz and the game ran at 3 to 5 fps. A start check (thermal status 0) comes before any measurement |
| A frame cap that steps down at thermal headroom 0.85 | 07, 08, 11 | 12 | Probably too late on a Samsung: on a Galaxy S25 Ultra's thresholds the light and moderate lines sit at 0.83 and 0.90. Start from about 0.80 until the Fold 7's own thresholds are read with `dumpsys thermalservice` |
| Ocarina targets: 30 in light scenes, 20 outdoors, on a bare phone | 11 | 12 | 30 in light scenes stays likely, and is still unproven from a cool start. 20 outdoors for 30 minutes is borderline without moving air or a cooler: an estimated 3.6 to 5.6 W against a body that sheds 3 to 4 W |
| Cap GTA V at 40 with the adaptive ladder as the default | 08, kit manifest | FPS 04, 05 | Start at a 30 cap with the adaptive cap off (GameNative's own next step under 30 is 23). 40 with "Automatic FPS reduction" is an experiment for a 120 Hz session; the one measured comparison, one user's runs on a Dimensity 9500 phone, found 40 worse than 30 |
| GameNative's adaptive cap, power control and Samsung SDK driver are ready to use on the Fold 7 | 11, kit | FPS 04 | On a Fold 7 power control and the adaptive cap start switched off (the cap can be switched on by hand); pinning and per-cluster tuning are unavailable on Samsung phones; GameNative sends the Samsung SDK's requests with a timeout of 0 and ignores whether the SDK started, and no frame-rate gain has been measured |
| Declare Samsung's performance library or the SDK silently fails (kit patch 0002) | 11, kit | FPS 02, 04 | The GitHub "Standard" APK targets SDK 28, where no declaration is needed; the patch matters at most for the Play build |
| In-game "VSync Half" locks 30 fps | 01, 02, 08, kit manifest | FPS 04, 05 | Half is half of whatever rate the game's presentation path runs at: 31.3 fps on the one measured device, possibly 60 under Gamescope at 120 Hz. Unmeasured on a Fold 7: do not rely on it |
| The Switch 2 runner accepts caps of 60/30/20/15, and a 24 fps step would help | 07, 11, kit manifest | FPS 03, 05 | For Ocarina the list is 60/45/40/30/20 and only 60, 30 and 20 are real; the default cap is 60 since 11 Nov 2026. A 24 fps step is not possible: the frame step takes whole vsyncs of 1/60 s |
| Draw distance Medium cuts the Castle Town market from 3,018 to 1,885 draws | 07 | FPS 03 | 1,885 was at distance 50. Medium is 150 and barely changes the market; it does work in Hyrule Field (about 2,600 to 1,445 draws on an Adreno 840 phone) |
| "Keep GPU clock up" follows thermal headroom; its "6 of 6 runs" was a Swap2-Native measurement | 11, kit manifest | FPS 03 | A per-game switch against a GPU clock left low after a menu, measured in Banana Native on an AYN Odin 3. It adds heat: leave it off, except for one start that sticks at 20 fps after a menu on a cool phone |
| No Adreno 830 driver exposes mesh shaders | 06, 07 | FPS 03 | Turnip v27.0.0-R3 does, by emulation, and was still about 20% slower than Qualcomm's driver. The measured levers are scene settings |
| The owner of the memory maps is unproven and there is no fix | 11 | FPS 06 | Measured on an Adreno 830 (the Qualcomm driver's host blocks). A fix (PR #776, 1 Dec 2026) is merged in Banana Native's development branch and is in no release yet; the Banana Native F7 build above carries it |
| The Fold 7's memory maps fill at about 2.6 driver blocks per pipeline | FPS 06 | memory-maps | That is the Odin 3's figure (driver 512.800.72), about 5 maps a pipeline without the arena. On the owner's phone with the F7 build's arena the arena held 0.63–1.19 blocks a pipeline, and Banana Native's own guest memory was the largest part (58 % at 95 s) |
| The phone's map limit can be read with `cat` over adb, and `memory maps: N of 65530` counts maps | FPS 06, kit | memory-maps | SELinux refuses the read to apps (errno 13 on the phone) and almost certainly to `adb shell`; the f7-maplimit probe measures it. N counts lines: at least 631 are `[page size compat]` lines, not maps, so the crash comes near 66,160 of the app's lines. The published crash points (65,560–66,276) fit the default 65,530 |
| Clocks fall after about 10–15 (or 10–20) minutes | 01, 06 | FPS 02 | Under full load throttling starts within the first minutes, and a Samsung policy clamp was measured arriving about 14 s after launch on a Galaxy tablet |
| Fold 7 stress stability is "roughly 45–64%" | 02, 03, 06, 11 | FPS 02 | Ten published runs: 45.4–66.9%, median about 52%, and 22% in one warmer room. The phone has no vapour chamber |
| Test a clip-on cooler on the cover side; a cooler helps a lot | 01, 07 | FPS 02 | The heat sits in the camera half. No cooler has been measured on a book-style foldable; on other phones one clip-on cooler lifted the worst loop by 3% to 43% |
| Bypass charging needs the app in Gaming Hub and belongs in the best setup | 01, 08 | FPS 02 | Guides report that adding the app is not enough (Samsung must recognise it as a game), and the one readable test found a negligible effect. Play short sessions on battery |
| Samsung's GOS may throttle sideloaded apps (unverified) | 01, 11 | FPS 02 | The service is SSRM; a clamp was measured on a Tab S8 Ultra and reported on a Galaxy S25. With Banana Native on the owner's Fold 7 the GPU cap followed the thermal status (heat, not a clamp); whether Samsung holds the app's CPU near 2.0 GHz there, as a Galaxy S25+ log suggests, is open (report 12). Unknown for GameNative |
| Population Variety and Texture Quality are frame-rate levers in GTA V | 01 | FPS 04 | They are memory settings. The CPU-side levers are Extended Distance Scaling, Population Density and Distance Scaling |
| Keep GameNative's FEX code caches local-only; ntsync off and FEX_DISKCACHE are A/B items | 11, kit manifest | FPS 04 | The app has no local-only cache mode. On one phone GameNative's code cache was about 8 fps slower (on GameNative 1.3.0) and turning ntsync off cost 62%: leave both at their defaults. FEX_DISKCACHE is a different FEX cache, untested on GameNative's FEX builds |
| GTA V Enhanced is experimental (and, in the kit notes, the edition that may start) | 01, 02, 08, kit | FPS 04 | The blocker the FEX wiki describes was fixed in vkd3d-proton 3.1 (GameNative offers it but defaults to 2.14.1). Nobody has shown Enhanced in gameplay in GameNative, and no launch of it is recorded on the owner's phone |
| Android 17 broke custom drivers, so the Fold 7 needs GameNative PR #2520 now | 08, 11, kit | FPS 06 | The owner's phone runs Android 16, so the crash cannot reach it before an update, and on Android 17 it was reproduced only on a later base than the newest SM-F966U1 firmware's (CP2A.260605.016). The fix stays the safe choice before a firmware update changes the base |
| The kit's pass rule shows a sustained target was met | 03, kit | FPS 07 | It would pass a 30-cap run whose slowest 1% of frames take 66.7 ms. A floor needs a per-minute late-frame test, and the kit's power reading is valid only with the cable out |
| Leave frame generation off below a 25 fps base | 06 | FPS 05 | Today's documentation has no 25 fps figure: Banana Native's documented floor is 30 fps in target-rate mode, and Lossless Scaling states a 30 fps minimum. Frame generation never raises rendered frames, it can turn Ocarina's 30 into 20, and SurfaceFlinger, the kit and GameNative's counter include the generated frames: keep it off while proving a floor |
| Banana Native's Recommended settings (Full vegetation off, Draw distance Medium) are the setup to use for Ocarina | 07 | research/objects, FPS 01 | They are speed settings: Full vegetation off leaves plants out, and a Draw distance below Auto cuts scenery off so it pops in. Use the full picture (distances on Auto, Full vegetation on) in light scenes on a cool phone and when testing a flicker; use the reduced distances with a 20 cap for normal play in open areas. The table is in [objects/README.md](research/objects/README.md) |
| Use RAM saver Strong on the 12 GB Fold 7 | 07 | research/objects | Strong drops two texture levels and compiles one pipeline at a time, so pop-in lasts longer. Keep RAM saver off; use plain RAM saver only if Android keeps killing the game |
| Banana Native lives at git.eden-emu.dev/moceure/BananaNative | 06–08, 11 | research/objects | Moved to [git.eden-emu.dev/Wick3dPhant0m/BananaNative](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative) on 30 Nov 2026; old `git.eden-emu.dev/moceure` links redirect, and the older GitHub page no longer loads. No release since v0.3.54 / v0.3.55-preview (28 Nov); the new team's first release installs as a new app |

## Ground rules

This repository holds original documentation, configs and scripts only. No game binaries, game assets, decompiled game code, or packages that bundle them.
