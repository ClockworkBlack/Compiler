# Triage of [inferred]/[lead] lines: links 1, 2, 3, 5, 6, 7, 8, 10, 13, 15, 16, 17, 18, 19

Read 8 Dec 2026. Repositories read (read-only): GameNative (tags `v1.4.1` = 14c590537e, `v1.4.2-prerelease` = f674209e7d, `v1.4.2` = 5e5103b20d, commit c1dc119), mesa-tu8 at d185f62a24 (V30; VERSION 26.2.0-devel), DXVK `v2.4.1`.
Counts over all 14 inputs (95 lines): yes 16 (of which 9 read now, 7 already read at the code on 3 Dec and not re-read), partly 33, no 46. Code read for 13 lines (13 reads). Contradictions: 1 (D16.2, stale); refinements: 3 (D17.12, D17.26, D17.40); the rest confirm.

Paths below are relative to the clone: GameNative `src/GameNative/`, Mesa `src/mesa-tu8/`, DXVK `src/dxvk/`.

## Link 1

| ID | Code can settle it? | Why / which clause | Verdict |
|---|---|---|---|
| D1.5 | no | A web guide that was never found, and Reborn's fork has no public source | not read |
| D1.10 | partly | "Thor ran proton-11.0-1-arm64ec with esync, kernel 5.15, no ntsync" is settled by the Proton tags in GameNative/proton-wine and the Thor's kernel; the fps and RAM numbers are device-only. Repo: GameNative/proton-wine (tag `proton-11.0-1-arm64ec-*`, its `esync` files) and tarikbc/gtav-android at 4abe481 | not read (neither repo cloned) |
| D1.15 | no | A report's flow from a Rockstar/Steam account; no code | not read |
| D1.22 | no | A judgement of a report | not read |
| D1.27 | no | Reborn's launcher and online service are closed; the Dolphin 2609 NetPlay change is code, but "unverified and unlikely" is about Reborn | not read |

## Link 2

| ID | Code can settle it? | Why / which clause | Verdict |
|---|---|---|---|
| D2.4 | no | Estimate from a sample of trackers | not read |
| D2.18 | no | Rockstar's account flow | not read |
| D2.24 | no | A publication rule | not read |
| D2.25 | partly | "GameNative launches only Wine" is code: GameNative `XServerScreen.kt` launch path; the artefact and proot claims are device results | not read |
| D2.26 | no | A measurement plan | not read |
| D2.27 | partly | "whether GameNative still hands x64 DLLs to ARM64 programs" and "winhandler.exe is x86-64": GameNative `app/src/main/assets` and its Wine DLL copy logic, and the Proton tree | not read |
| D2.30 | no | Performance forecast | not read |
| D2.32 | no | A walk-through and plan; the driver step is already replaced | not read |
| D2.33 | partly | The last clause, that the CI artifact holds `arm64x/`: HansKristian-Work/vkd3d-proton v3.1 `package-release.sh` lines 94–99 and `.github/workflows/artifacts.yml`, or the artifact list; the rest is already read in that repository | not read (repo not cloned) |

## Link 3

| ID | Code can settle it? | Why / which clause | Verdict |
|---|---|---|---|
| D3.16 | no | Its inferred sentence is already replaced by D12.1, D12.2 (libadrenotools source) | not read |
| D3.19 | no | Which driver build players' logs ran is in logs, not code | not read |

## Link 5

| ID | Code can settle it? | Why / which clause | Verdict |
|---|---|---|---|
| D5.9 | no | A power estimate | not read |
| D5.10 | no | Power estimates | not read |
| D5.12 | no | Why Android killed an app: the phone | not read |
| D5.14 | no | Partly replaced; third-party notes | not read |
| D5.15 | no | Samsung's Thermal Guardian | not read |
| D5.18 | partly | "Android computes headroom on a 30-degree scale" is AOSP `HardwarePropertiesManagerService`/`thermal` HAL source (frameworks/base, hardware/interfaces/thermal); Samsung's copy is closed | not read (AOSP not cloned) |
| D5.19 | partly | Clock-now vs cap meanings: Banana Native's heat-log source (v0.3.54) and KGSL in Samsung's S25 kernel tree | not read |
| D5.20 | no | Samsung kernel source (not git) and the phone's table; already partly replaced | not read |
| D5.24 | partly | The overlay's yellow/red marks are in Banana Native v0.3.54's overlay source; "red when cool" needs the phone's 57 % cap | not read (Banana Native not cloned) |
| D5.34 | no | Cooling model | not read |
| D5.45 | partly | Whether One UI 8 keeps the three developer options: only Samsung's closed Settings | not read |
| D5.50 | no | The phone's log, not stored | not read |
| D5.52 | no | Targets and measurements to take | not read |
| D5.55 | no | Why Android ended a process | not read |

## Link 6

| ID | Code can settle it? | Why / which clause | Verdict |
|---|---|---|---|
| D6.16 | partly | Pass order (sky, depth-only, EQUAL colour draws) is in Banana Native's `rendering.md` and shader code; the colour "gold" is not code | not read |
| D6.21 | partly | Arena sizes 32 to 64 MiB are in our own patch 0006 (`banana/patches/0006-*.patch`, local repo, not a cloned upstream); the counts on the logged asks are arithmetic on the logs | not read |
| D6.30 | partly | The depth-then-EQUAL pass order, same source as D6.16 | not read |
| D6.33 | no | Forecast of frames and passes | not read |

## Link 7

| ID | Code can settle it? | Why / which clause | Verdict |
|---|---|---|---|
| D7.7 | partly | "11.0-2 has no esync, no `WINEFSYNC`": GameNative/proton-wine's 26 `proton-11.0-2-*` tags; `Container.java` line 38 at `c78519c`. That commit is not in the 200-deep clone | not read (needs a deeper fetch) |
| D7.8 | yes (DXVK half) | In DXVK 2.4.1 a present with interval N shows the image N times; the game's choice of Half and the Thor figures are not code | confirms, see ND1 |
| D7.9 | partly | `kit/f7kit/stats.py` `verdict()` in this repository; already "worked from the code", re-run on 3 Dec | not read (local repo, not one of the cloned three) |
| D7.15 | no | A proposed set of thresholds | not read |
| D7.16 | no | Arithmetic and Android vitals' rule | not read |
| D7.17 | partly | "Banana Native's frame step counts 1/60 s vsyncs whatever the panel does" and the 28.3/31.7 ms values: Banana Native v0.3.54 frame-step code; the Gamescope grid is in GameNative's native `gndrm` presenter (not Kotlin) | not read |
| D7.29 | no | A forecast of what Android 17 brings | not read |
| D7.38 | no | Telemetry reading | not read |

## Link 8

| ID | Code can settle it? | Why / which clause | Verdict |
|---|---|---|---|
| D8.35 | no | Whether Valve's current client runs under F7 Wine: a run on the phone | not read |
| D8.42 | no | A hope about Rockstar's licence | not read |

## Link 10

| ID | Code can settle it? | Why / which clause | Verdict |
|---|---|---|---|
| D10.17 | partly | Samsung S25+ kernel config `oem/sun_sec.config` line 42 was read on 3 Dec; the Fold 7's own kernel package is unread, so "for the Fold 7" stays inferred | not read (Samsung's source zip) |
| D10.22 | yes | LLVM processor list at commit `3b5e7c83` (llvm/llvm-project on GitHub): no Oryon; read on 3 Dec as D10.52; a compiler run is the stronger proof | not read (llvm-project not cloned; D10.52 cites lines) |
| D10.31 | partly | The VSR requirement and KGSL's tracepoint are in AOSP and Samsung's kernel source; whether the shell prints rows is a phone test | not read |
| D10.36 | no | Reports of a tool's effect on One UI | not read |
| D10.51 | partly | Fold 7's board tree is unread; S25 tables were read on 3 Dec | not read (Samsung source) |
| D10.52 | yes | LLVM `3b5e7c83`: `AArch64TargetParser.h` 759–765, `Arch/AArch64.cpp` 93–107, 236–244 and the NDK changelog; already read on 3 Dec | not read again (llvm-project not cloned) |
| D10.56 | no | A Pixel 7 study and arithmetic | not read |

## Link 13

| ID | Code can settle it? | Why / which clause | Verdict |
|---|---|---|---|
| D13.14 | partly | "only through DroidDeck": DroidDeck's and GameNative's Proton selection code (GameNative `ContainerUtils` Wine list); a negative cannot be proven by reading | not read |
| D13.15 | no | A raw report's claim about a Valve build and a device | not read |
| D13.26 | partly | FEX's article is a doc; its source for LRCPC use is FEX-Emu/FEX `Source/Interface/Core/CPUID.cpp` and the x86 memory-model code | not read (FEX not cloned) |
| D13.29 | partly | Kernel default VA bits: Samsung kernel config for the S25+; "512 GiB on the Fold 7" needs the Fold 7's own `/proc` | not read |

## Link 15

| ID | Code can settle it? | Why / which clause | Verdict |
|---|---|---|---|
| D15.19 | partly | "Could matter only if shaders use wave ops": the game's shaders are closed; the Turnip side (128 lanes) is read here, see ND2, ND3 | not read for the game |
| D15.22 | partly | Whether V30 carries !45930 (1 GiB buffer descriptors) or !46441: grep `tu_descriptor_set.cc`/`tu_cmd_buffer.cc` of mesa-tu8 at d185f62a24 against Mesa 26.3.0's diffs; Mesa's tree is on gitlab.freedesktop.org (blocked) | not read |
| D15.31 | no | A Mac stack's report and a closed game | not read |
| D15.36 | no | A raw report's list of fallbacks and their costs | not read |

## Link 16

| ID | Code can settle it? | Why / which clause | Verdict |
|---|---|---|---|
| D16.2 | yes | Tags and dates of GameNative are in the repository | **contradicts (stale)**, see ND7 |
| D16.9 | partly | Same package name is code; the Play signature is not | refines, see ND8 |
| D16.21 | yes (name form) | The adapter name form is in the fork's `tu_device.cc`; whether a silent fallback left `nolrz` is a phone fact | confirms, see ND3 |
| D16.27 | no | The probe's frame count and panel mode | not read |
| D16.32 | yes | GameNative base values read; patch 0001 is our own code | confirms, see ND10 |
| D16.44 | no | A recommendation | not read |
| D16.45 | no | A recommendation | not read |
| D16.47 | yes | `build.gradle.kts` and tags | confirms for the prerelease, adds the release (code 30), see ND9 |
| D16.48 | yes | Database version and migration list in both tags | confirms, see ND11 |

## Link 17

| ID | Code can settle it? | Why / which clause | Verdict |
|---|---|---|---|
| D17.6 | partly | V30 side read (version, 128 lanes, zero wait, no default binning off); V38's wave width is in a build not cloned (StevenMXZ's Mesa 27.0.0-devel) | confirms for V30, see ND3, ND4 |
| D17.12 | yes (GameNative half) | Default and effect of the switch are in GameNative; what the probe's wrapper was is not | refines, see ND12 |
| D17.15 | yes (Turnip half) | Mesa's `FD_DEV_FEATURES` parser and the lane-width code; the compiler's real width on the phone is not | confirms, see ND2 |
| D17.26 | yes | Default on at 60 is code; "even steps 120, 60, 40, 30, 24, 20" is not what the limiter offers | confirms the default, **refines** the steps, see ND13 |
| D17.35 | partly | DXVK's hard requirements are in DXVK `src/dxvk/dxvk_device_info.cpp`/`dxvk_adapter.cpp`; whether Qualcomm's driver meets them needs the driver's feature list (the phone's 1 Dec log) | not read |
| D17.39 | no | The maker's workflow of 19 Oct and a size match; the repository is not cloned | not read (StevenMXZ's workflow, commit b3b32ad) |
| D17.40 | yes | Binning conditions, `nolrz`, the prefer_sysmem profile | confirms, **refines**, see ND5 |
| D17.41 | partly | Mesa main's `use_lrz` read in V30 (the 15 Jul to 19 Oct commits are after V30); the 4 Nov fix is absent from V30; T30's and Rutabaga's sources do not exist | confirms for V30, see ND6 |
| D17.44 | yes | GameNative's pick-list and its edit logic | confirms, see ND14 |

## Link 18

| ID | Code can settle it? | Why / which clause | Verdict |
|---|---|---|---|
| D18.1 | no | Lineage and no-route judgement | not read |
| D18.9 | partly | The per-driver cache and the firmware-update empty cache: Banana Native's cache-key code (`vka_*` pipeline-cache id) at v0.3.54; this phone's ID needs the phone | not read |
| D18.16 | no | Other phones' logs and a guess | not read |
| D18.23 | partly | "the cap also sets the GPU's minimum clock and power hint (PR #548)": Banana Native v0.3.51 source; the heat figure is a lead | not read |
| D18.24 | partly | "the floor asks for the top clock the caps allow": Banana Native v0.3.54 clock-floor code and PR #710; whether it holds is a phone fact | not read |
| D18.28 | partly | The environment names `DM_VK_FRAME_RATE_COMPAT`/`_TOUCH`: Banana Native F7 patch 0010 (local) and upstream `vka_present.c`; the effect on the panel is a phone test; `cmd game set` needs the game category (D18.29) | not read |
| D18.29 | yes | The F7 build's manifest: `AndroidManifest.xml` line 24 in v0.3.54 and our patches (local); already read on 3 Dec | not read again (Banana Native not cloned) |
| D18.30 | yes | `vka_present.c` lines 7–8, 1005–1017 at v0.3.54, read on 3 Dec; line 177 of the log is device data | not read again |
| D18.32 | no | What took the CPU: a log | not read |
| D18.39 | no | A licence reading, not legal advice | not read |
| D18.50 | yes | `android/FRONTENDS.md` 3–19, 106 and `AndroidManifest.xml` 40–52 at v0.3.54 read on 3 Dec; the F7 name follows from the app id | not read again |

## Link 19

| ID | Code can settle it? | Why / which clause | Verdict |
|---|---|---|---|
| D19.5 | no | Whether a driver shows a miscompile: the phone | not read |
| D19.25 | partly | Dolphin's Vulkan present-mode choice (dolphin-emu/dolphin `Source/Core/VideoBackends/Vulkan/VulkanContext.cpp`/`SwapChain.cpp`, `SelectPresentMode`) and Android's mailbox availability (AOSP `vulkan/libvulkan/swapchain.cpp`) | not read (neither cloned) |
| D19.27 | no | A guess about a mod's release | not read |
| D19.32 | no | A reading of a benchmark | not read |
| D19.36 | partly | Turnip's tile tables (`tu_tile_config.cc`, `fd6_calc_gmem_cache_offsets`) are in mesa-tu8; the 12 MiB GMEM size comes from the kernel (KGSL), and the 640×528 frame buffer is unchecked. The A830 entry lists 6 CCUs, gmem color cache 16 KiB and depth 256 KiB each (`freedreno_devices.py` 1323–1337), which I did not reconcile with 10,032 KiB | not finished |
| D19.39 | partly | Reborn's game ID: only the image (or GameNative-style INI keys in Dolphin's `GameSettings`); the disc's ID is data | not read |
| D19.50 | no | Two unbacked claims; READMEs of the ports could be read (HarbourMasters/Shipwright, OoT Recompiled) | not read |

## Staged lines

| ID | Fact | Label | Source | Link |
|---|---|---|---|---|
| ID | Data | Label | Source | Belongs to |
|---|---|---|---|---|
| ND1 | In DXVK 2.4.1's Direct3D 11 swap chain a present with sync interval N runs its present loop N times for the same image (`for (i = 0; i < SyncInterval \|\| i < 1; ...)`), so an interval of 2 shows a frame for two refreshes; the Direct3D 9 swap chain does the same; the option `dxgi.syncInterval` replaces the game's value, and an interval above 4 is refused. Whether GTA V asks for 2 under "Half" is the game's behaviour, not read here. | [doc] | dxvk at v2.4.1 `src/d3d11/d3d11_swapchain.cpp:360-366`; `src/d3d9/d3d9_swapchain.cpp:785-793`; `src/dxgi/dxgi_swapchain.cpp:328-342` (read 8 Dec 2026, checked at the code) | Belongs to: link 7; answers D7.8 (confirms its DXVK half; GameNative's patched build still unread) |
| ND2 | In V30's source, `supports_double_threadsize` is a property any name in `FD_DEV_FEATURES` can set (`name=value` pairs split on `:`); a name that is not a property, or an entry with no name, logs "Invalid feature" and exits. Setting it to 0 on an Adreno 830 changes the Vulkan `subgroupSize` and `maxSubgroupSize` from base times 2 to the base, and makes the shader compiler use single-width waves only for every shader. The Adreno 830 entry takes the default base of 64 (no `threadsize_base` is set for it), so the two values are 128 and 64. | [doc] | mesa-tu8@d185f62a24 `src/freedreno/common/freedreno_dev_info.py:222-255`; `freedreno_devices.py:1283-1288`, `1404-1424`; `src/freedreno/common/freedreno_dev_info.py:108-121`; `src/freedreno/vulkan/tu_device.cc:890-891`, `1045`; `tu_shader.cc:3476-3478` (read 8 Dec 2026, checked at the code) | Belongs to: link 17; answers D17.15 (confirms its Turnip half; what the shipped build compiles at runtime is still unchecked) |
| ND3 | V30's Adreno 830 profile sets `supports_double_threadsize = True` (inherited from the 8xx base), the 128-wide default; it also sets 32 KiB of compute shared memory (`cs_shared_mem_size = 32 * 1024`). The source tree is version 26.2.0-devel. The device name the driver reports is the Mesa name plus the driver's version string in brackets (`"Adreno (TM) 830 (" TUGEN8_DRV_VERSION ")"`); this tree carries the string "unknown", so a build that shows empty brackets ("Adreno (TM) 830 ()") has replaced it. Vendor id stays Qualcomm's 0x5143. | [doc] | mesa-tu8@d185f62a24 `VERSION`; `src/freedreno/common/freedreno_devices.py:1283-1288`, `1404-1424`; `src/freedreno/vulkan/tu_device.cc:1263-1288`, `1660-1672`; `tu_version.h:1` (read 8 Dec 2026, checked at the code) | Belongs to: links 16, 17; answers D16.21 (confirms the form is Turnip Gen8's own; vendor id cannot tell it from the stock driver) and D17.6 (confirms the V30 clauses on 128-wide waves and 32 KiB shared memory) |
| ND4 | In V30 the KGSL wait turns a deadline already past into a 0 ms wait (`get_relative_ms` returns 0 when the deadline is not later than now), and passes it to the kernel's wait call; the fork has no zero-timeout special case. | [doc] | mesa-tu8@d185f62a24 `src/freedreno/vulkan/tu_knl_kgsl.cc:737-751`, `760-767` (read 8 Dec 2026, checked at the code) | Belongs to: link 17; answers D17.6 (confirms "lacks the KGSL zero-timeout fix") |
| ND5 | In V30, concurrent binning is switched off for a render pass when: its caller says so, the pass has an LRZ view but LRZ fast clear is off, `TU_DEBUG` has `nocb`, an xfb, primitive-generated, vertex-statistics query or primitive counters are running, or hardware binning is off; it also switches off at run time when the visibility pass is not far enough ahead (the two on-chip timestamps are equal). A sysmem pass carries its binning code in a patchable block, patched out when the binning cannot run in parallel with the pass. Under `nolrz` no depth image gets an LRZ layout (`use_lrz` false), so no LRZ view exists and the LRZ condition never fires. The built-in profile for engines `DXVK\|vkd3d` sets `tu_autotune_algorithm` to `prefer_sysmem`, which is the algorithm a typed `TU_AUTOTUNE_ALGO` replaces. The old line missed the run-time timestamp test and the queries, and says sysmem passes are patched out "by default" where the code does it only when binning cannot run in parallel. | [doc] | mesa-tu8@d185f62a24 `src/freedreno/vulkan/tu_cmd_buffer.cc:3052-3077`, `3108-3150`, `3295-3375`; `tu_queue.cc:185`; `tu_device.cc:3149`; `tu_image.cc:619`; `tu_autotune.cc:277-292`; `src/util/00-mesa-defaults.conf:1396-1425` (read 8 Dec 2026, checked at the code) | Belongs to: link 17; answers D17.40 (confirms all its stops, refines the sysmem sentence and adds two stops) |
| ND6 | Mesa commit 2ce86eedc5 (4 Nov 2026) is not an object in the V30 tree (the tree's head is dated 19 Apr 2026 and holds 221,654 commits), so V30 lacks that A8XX partial LRZ fast-clear fix. In V30 `use_lrz` is `!TU_DEBUG_START(NOLRZ)`, so the V30 base already has the switch. | [doc] | mesa-tu8@d185f62a24 `git cat-file -t 2ce86eedc5` fails; `src/freedreno/vulkan/tu_device.cc:3149` (read 8 Dec 2026, checked at the code) | Belongs to: link 17; answers D17.41 (confirms for V30; T30, Rutabaga and V38 have no source here) |
| ND7 | GameNative's repository now carries a tag `v1.4.2`, the release (commit 5e5103b20d, 7 Dec 2026, "bumped version code again for google play"), 63 commits after v1.4.1; the tags v1.4.1 (25 Nov, 14c590537e) and v1.4.2-prerelease (3 Dec, f674209e7d, 47 commits after v1.4.1; 645da3f is 2 Dec, 42 commits) are as the old line says. | [doc] | GameNative `git for-each-ref refs/tags`; `git log 14c5905..v1.4.2` (read 8 Dec 2026, checked at the code) | Belongs to: link 16; answers D16.2 (contradicts "No 1.4.2 date is set": the release came out on 7 Dec, 4 days after the prerelease's last push) |
| ND8 | The release flavors `legacy` and `modern` share the application id `app.gamenative`; the workflow's own post calls the modern one the "Play Store, features stripped" build. A separate "gold" build adds the suffix `.gold`. The GitHub APK is signed with the project's own "pluvia" key; the key Play uses to sign its copy is not in the repository. | [doc] | GameNative at v1.4.1 `app/build.gradle.kts:68`, `132-165`, `186-196`; `.github/workflows/app-release-signed.yml:196` (read 8 Dec 2026, checked at the code) | Belongs to: link 16; answers D16.9 (confirms same package name; the signature clause stays inferred) |
| ND9 | GameNative 1.4.1 and 1.4.2-prerelease both declare `versionCode = 28` with `applicationId = "app.gamenative"`; the release 1.4.2 declares `versionCode = 30` (versionName "1.4.2"), so the release also installs over either. | [doc] | GameNative at v1.4.1, @f674209e7d, @v1.4.2 `app/build.gradle.kts:68-77` (read 8 Dec 2026, checked at the code) | Belongs to: link 16; answers D16.47 (confirms for the prerelease; adds the release's code 30) |
| ND10 | GameNative's own adaptive cap (commit c1dc119) steps one rung down after 30 cycles in a row more than 3 fps under the effective cap, its rungs are the user cap, three quarters and a half (rounded), never under 20, and a cycle is one second (60 per minute). Patch 0001's rungs, thresholds (heat step at headroom 0.80 for 20 cycles, a second after 120, probe block at 0.75, backoff 300) and divisor ladder are in the patch's constants and unit tests. | [doc] | GameNative@c1dc119 `app/src/main/java/app/gamenative/powercontrol/autotuning/AdaptiveFpsCap.kt:54-64`, `83-91`; `kit/gamenative/patches/0001-Power-control-pace-adaptive-caps-on-refresh-divisors.patch` lines 205-251, 453-474 (read 8 Dec 2026, checked at the code) | Belongs to: link 16; answers D16.32 (confirms, including "about 20 s, 2 and 5 min" at one second a cycle) |
| ND11 | GameNative's database is version 30 in 1.4.1, version 31 in 1.4.2-prerelease and 1.4.2, with an automatic migration 30 to 31 that adds the `store_games` table. The database builder lists seven hand-written upward migrations and no destructive fallback in the app code (only a test comment mentions one), so 1.4.1 has no path from version 31 and Room would throw at open. | [doc] | GameNative `app/src/main/java/app/gamenative/db/PluviaDatabase.kt:72` (v1.4.1), `75`, `101` (f674209); `di/DatabaseModule.kt:35-47` (read 8 Dec 2026, checked at the code) | Belongs to: link 16; answers D16.48 (confirms) |
| ND12 | GameNative's "Use Adrenotools Turnip" switch is on by default (`adrenotoolsTurnip` read with default "1"). At launch the Vulkan driver file is the freedreno one only when the chosen driver's name contains "turnip" and the switch is "0"; in every other case it is the wrapper's. `nolrz` is added to `TU_DEBUG` only when the chosen driver version name contains "gen8". So with the switch on, a "Turnip Gen8 V30" selection also goes through the wrapper's driver file. | [doc] | GameNative at v1.4.1 `ui/screen/xserver/XServerScreen.kt:4733-4737`, `6939`, `6965-6968`; `ui/component/dialog/ContainerConfigDialog.kt:844`; `GraphicsTab.kt:240-247` (read 8 Dec 2026, checked at the code) | Belongs to: link 17; answers D17.12 (refines: confirms the default and the off-route; the wrapper's own name and subgroups are other code, unread) |
| ND13 | GameNative's FPS limiter starts enabled at 60 for a container with no stored value, and the quick-menu slider moves in steps of 5 up to its maximum (5, 10, ... 60; a maximum that is not a multiple of 5 is added), so 24 cannot be picked by the slider and 40, 30 and 20 can. The "even steps on the vsync grid" are the presenter's business, not the limiter's list: Kotlin only passes the cap and a multiplier of 2 to the native presenter. | [doc] | GameNative at v1.4.1 `ui/screen/xserver/XServerScreen.kt:321-335`, `889`; `ui/component/FpsLimiterUtils.kt:13-24`, `42-52` (read 8 Dec 2026, checked at the code) | Belongs to: link 17; answers D17.26 (confirms "on, at 60"; refines "at 120 Hz the even steps are ...": those are the divisors patch 0001 uses, not what the stock limiter offers) |
| ND14 | GameNative's Environment tab lists `TU_DEBUG` as a multi-select with 26 names (startup, nir, nobin, sysmem, gmem, forcebin, layout, noubwc, nomultipos, nolrz, nolrzfc, perf, perfc, flushall, syncdraw, push_consts_per_stage, rast_order, unaligned_store, log_skip_gmem_ops, dynamic, bos, 3d_load, fdm, noconform, rd, deck_emu), no `nocb`. Ticking a name rewrites the value from the listed names that are set, so a typed name the list lacks is dropped. In the "+" dialog the value is kept as typed text until a name in the list is ticked, and the OK button writes the name and the text exactly as held, so typing the value first, then the name `TU_DEBUG`, writes it unchanged; the code has no check against the list there. The files in 1.4.2-prerelease are unchanged against 1.4.1. | [doc] | GameNative at v1.4.1 `com/winlator/core/envvars/EnvVarInfo.kt:197-205`; `ui/component/settings/SettingsEnvVars.kt:45-68`; `ui/component/dialog/EnvironmentTab.kt:138-183`, `234-245` (read 8 Dec 2026, checked at the code; the three files have no diff to f674209e7d) | Belongs to: link 17; answers D17.44 (confirms, and the "+" route is plausible by the code; untested) |

## Lines I could not finish, and what would

- D1.10, D7.7: GameNative/proton-wine tags for 11.0-1 and 11.0-2 (esync files) and `Container.java` at `c78519c` (needs a deeper GameNative fetch).
- D2.33: HansKristian-Work/vkd3d-proton v3.1 `package-release.sh` and the `artifacts.yml` run's artifact list.
- D5.18, D5.19, D5.24, D7.17, D18.9, D18.23, D18.24, D18.28, D6.16, D6.30: Banana Native v0.3.54 and F7 build sources (overlay, heat log, frame step, clock floor, pipeline cache id, rendering notes); the repository is not among the three clones.
- D10.17, D10.31, D10.51, D13.29: Samsung's S25 and S25+ kernel source (zip, not git), and the Fold 7's own package.
- D10.22, D10.52: llvm-project at 3b5e7c83 and the NDK r28 changelog (already read on 3 Dec; a compiler run would settle it).
- D13.26: FEX-Emu/FEX x86 memory model code for LRCPC use.
- D15.22: V30 against Mesa 26.3.0's diffs for !45930 and !46441 (gitlab blocked; needs a GitHub mirror of Mesa).
- D17.35: DXVK 2.4.1 required-features list against the phone's driver feature list.
- D17.39: StevenMXZ's workflow at b3b32ad (not cloned).
- D19.25: Dolphin's Vulkan `SelectPresentMode` and AOSP's swapchain code.
- D19.36: finish the tile arithmetic from `tu_tile_config.cc`; the 12 MiB figure comes from the kernel.
- D7.9, D6.21, D18.28: our own `kit/` and `banana/` files, readable at once in this repository (not one of the three clones).
