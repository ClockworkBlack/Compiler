# Report 06: Running Switch 2 Games Natively on the Galaxy Z Fold 7 Alongside the Windows Stack

> **Status on 2 December 2026.** [STATE.md](STATE.md) has what is true now; where it and this report disagree, STATE.md wins. Later work overturned these claims made here; the [corrections log](../README.md#corrections-log) gives the current position for each:
> - "Keep GPU clock up" helps thermals (corrected by report 12)
> - Expect clocks to fall within about 10 to 15 minutes (10 to 20 in report 01) (corrected by report 12)
> - No Adreno 830 driver exposes mesh shaders (corrected by FPS research 03)
> - Clocks fall after about 10–15 (or 10–20) minutes (corrected by FPS research 02)
> - Fold 7 stress stability is "roughly 45–64%" (corrected by FPS research 02)
> - Leave frame generation off below a 25 fps base (corrected by FPS research 05)
> - Banana Native lives at git.eden-emu.dev/moceure/BananaNative (corrected by objects study)
> - Turnip is 1.5–2× slower than the system driver in Ocarina (corrected 3 December 2026: 22–25.6 against 18 fps in the one same test, on an Adreno 840)
> - Anka issue #16 does not apply to the Fold 7 (corrected 3 December 2026: the maintainer reads it as the game's own code, like #12 on an Adreno 830)
> - GameNative's default Proton is rebuild 12 (corrected 3 December 2026: rebuild 13 since 22 Nov, PR #2488; research/gamenative 01 and 02)
> - Samsung RAM Plus is compressed RAM, not storage swap (corrected 3 December 2026 by [report 13, firmware and Android](13-fold7-firmware-and-android/06-open-questions-answered.md), answer 18: it is zram, and the same-chip kernel can also write compressed pages back to storage; which the owner's phone does is unread)
> - Changing the GPU driver resets Banana Native's pipeline cache (corrected 3 December 2026: it keeps one cache per driver; only a driver's first start, or a new build of the driver, starts empty, and switching back to a driver already warmed keeps its cache; chain D3.21)

> Research report compiled on November 30, 2026, as a follow-up to [report 01](01-windows-pc-games-on-galaxy-z-fold-7.md), [report 02](02-cutting-edge-fixes-build-vs-use-roadmap.md), [report 03](03-running-recompiled-ports-and-open-questions.md), [report 04](04-native-arm64-builds-vs-avx-translation.md) and [report 05](05-day-one-system-for-new-recompilations.md). It corrects several items in report 05 (table in §1). Lightly edited for this repository: quotations were shortened or paraphrased, first-person phrasing and private usernames were removed, and the source list was appended at the end. Mirrors, look-alike repositories, third-party download and launcher pages, unvetted forks and low-quality secondary sites were left out of that list. Measured facts are kept apart from inference and estimates. No dumping procedure is given or endorsed. General information, not legal advice.

> **Corrections applied on November 30, 2026.** [Report 07](07-closing-open-challenges-banana-anka.md) checked several items in this report against named sources. They are fixed in place below, and each fix is marked "Corrected". The main changes:
> - Anka Native is not plain MIT. Its README says most code is MIT but the Android app as a whole is GPL-3.0-or-later.
> - Samsung RAM Plus is compressed RAM (zRAM), not storage swap.
> - Anka Native's driver limit is the Adreno 830's stock driver, which lacks one extension. It is not a limit of Qualcomm drivers in general.
> - The claim that Qualcomm's 891.14 driver hides a working mesh-shader pipeline on the Adreno 830 has no public evidence behind it.
> - The Fold 7 may now be on Android 17 / One UI 9, so check the Android version and GPU driver on the phone first.

The best way to play the Switch 2 remake of *Ocarina of Time* on a Fold 7 today is **Banana Native on Qualcomm's own (system) driver with the "Performance" preset**. The project's wiki gives about 26–30 fps in Kokiri Forest and about 50 fps indoors on that driver (Corrected (3 Dec 2026): the measured test in its game note gave 22–25.6 fps in Kokiri Forest, on the maintainers' Adreno 840 phone). Anka Native is the fallback for 12 GB phones. The faster long-term route is a PC-prepared pack plus contributions to Banana Native's mesh and memory paths. Everything installs as ordinary per-app APKs with app-private GPU drivers, so the GameNative/Proton stack for GTA V is untouched.

## TL;DR

- **Play now:** Banana Native v0.3.54 (28 Nov 2026), on the system driver, with the Performance preset and frame generation off. Prepare the pack on a PC.
  - The project's Ocarina wiki page gives about 26–30 fps in Kokiri Forest on Qualcomm's driver and about 50 indoors. On Turnip V39 Patched the same spot ran 18 fps. *Corrected (3 Dec 2026):* the 18 fps comes from the game note's test of 12 Nov 2026 on the maintainers' Adreno 840 phone, where the system driver ran 22 fps at Quality, 24.4 at Performance and 25.6 at Max performance: about 1.2–1.4× Turnip, not 26–30 against 18.
  - Samsung S25 phones (the same SM8750-AC chip as the Fold 7) log 30–48 fps medians on the system driver.
  - Expect roughly 20–28 fps sustained on a Fold 7 once it heats up. That is an estimate, not a measurement.
  - On 12 GB models, turn on RAM saver (Strong) and use the preview line, which adds lower Ocarina memory caps for 12 GB phones.
  - Anka Native 0.3.0 is the stability fallback. OoT Native is a handheld-focused fork, not a Fold 7 pick.
- **Ladder for Switch 2-class titles:**
  1. An ARM64-native runner APK (Banana Native, Anka Native, DroidPlay Core).
  2. A game-specific Android recompile APK, where one exists (Recompia builds *Pokopia* on the phone).
  3. Streaming the PC recompile (Longshot v3.2.0, Hookshot v3.0.1) from your own PC.
  4. Android Switch 2 emulation (Hokkaido), last.
  - A Windows x64 recompile under FEX in GameNative is not a sensible route. That confirms report 05.
- **What to build:**
  - A PC-side "prepare farm" that produces runner packs from your own dump, plus driver/preset automation and a harness for the native-runner path.
  - Contributions to Banana Native's 12 GB memory path and mesh-shader fallback.
  - Longer term, an Android target for an open-source Switch 2 recompiler, following the pattern Recompia already ships.
- **Windows games stay supported** because the runners never touch GameNative's containers, drivers or settings. Re-run the GTA V regression check after each change.

---

## 1. Bottom line

**What changed since report 05 (corrections):**

| Item | Report 05 said | Now (late Nov 2026) |
|---|---|---|
| Hookshot | v2.3.2 (15 Nov) latest | **v3.0.0 (20 Nov) and v3.0.1 (21 Nov)**, published on the project's own Git host (git.notrexed.dev) with a GitHub mirror (ItsNotRexed/Hookshot). v3.0.0 adds a Mods tab, FSR 3.1 frame generation and a save editor. Builds are still Windows x64 / Linux x86-64 only |
| Longshot | v3.2.0 | v3.2.0 confirmed (Linux AppImage uploaded 24 Nov 2026, GPL-3.0). Its changes are being merged into Hookshot |
| NX2navi → Triforce | v0.12.0 | v0.12.0 was NX2navi's last version (15 Nov). NX2navi merged into **Triforce** (git.triforceproject.com, GPL-3.0) |
| Banana Native | 0.3.12 era, Ocarina "experimental" | **v0.3.54 stable (28 Nov 2026)**, 11 games in the README. Ocarina is still Experimental, but the README says it plays on the system driver and on Turnip with full foliage. **The lead maintainer changes to Wick3dPhant0m on 30 Nov 2026**, with a new signing key (§2) |
| Stock driver | neither the stock driver nor Turnip exposes mesh shaders | Still true for `VK_EXT_mesh_shader` on the A830. But Banana Native now *recommends* the system driver for Ocarina (from driver version 0x80320000) and calls Turnip 1.5–2× slower here (its game note's one test: 22–25.6 against 18 fps, about 1.2–1.4×; corrected 3 Dec 2026) |
| GameNative Proton | 11.0-2 rebuild 10 | **Rebuild 12 + FEX 2611-gn-7** became the default for new containers (PR #2454, merged 17 Nov 2026). Proton-wine **11.0-3** builds appeared on 26 Nov 2026. **Corrected 3 Dec 2026:** rebuild 13 (`proton-11.0-2-arm64ec-13`) replaced rebuild 12 on 22 Nov (PR #2488) and is GameNative 1.4.1's default ([research/gamenative 01, 02](gamenative/02-what-gamenative-sets-on-a-fold-7.md)) |
| Anka Native's repository | linked a look-alike copy | The author's repository is **EddizEge/AnkaNative** |
| "25–30 fps" press figure | reported as a frame rate | It was frame-generated: about 15 fps base, per 9to5Google (§3.3) |
| New projects | — | **Hokkaido** (an Android Switch 2 emulator that embeds Banana Native as a second engine), **Recompia v0.18.1** (an Android APK that builds *Pokopia* on the phone), **Echora** (a Rust ahead-of-time recompiler for Ocarina, PC only) |

**Recommended set-up on the Fold 7 (both RAM tiers):**

1. Install Banana Native from git.eden-emu.dev and check the published SHA-256.
2. Prepare the Ocarina pack on a PC with the project's `scripts/bananative.bat`. Copy `<title-id>-work/android-pack` beside the dump on the phone.
3. Tap the game's *Recommended* button. On Qualcomm phones it selects the system driver, the Performance preset (scene about 960×540) and Full vegetation off.
4. Leave frame generation off unless the game already holds ≥ 25 fps (§3).
5. Before moving to the new maintainer's release, back up saves and export the pack (§2, Trust).

---

## 2. The Android routes in depth

### 2.1 Comparison table

| | **Banana Native** | **Anka Native** | **OoT Native** | **DroidPlay Core** | **Hokkaido** |
|---|---|---|---|---|---|
| Host / repo | git.eden-emu.dev/moceure/BananaNative (a temporary home while its GitHub repository is unavailable) | github.com/EddizEge/AnkaNative | github.com/P1R4N351/oot-android | github.com/enjoyerofslop/droidplay-core | github.com/pavelgajdo/Hokkaido |
| Latest | v0.3.54 stable, 28 Nov 2026 (SHA-256 `462157f5…116ebc`); v0.3.55-preview the same day | 0.3.0, 15 Nov 2026 | v0.2.0-beta.2, 21 Nov 2026 | v0.8.13 (per nxnative.org) | 0.8.0 mentioned in the README (date not verified) |
| Licence | GPL-3.0-or-later as a whole, per its README (android/NOTICE.md), because it includes Eden/lsfg-vk frame generation and switch2mac/Eglantine mesh lowering | *Corrected:* most code is MIT, but the Android app as a whole is GPL-3.0-or-later (its README; [report 07](07-closing-open-challenges-banana-anka.md), §3.7) | MIT core; GPL-3.0-or-later mesh/compute and frame-generation components (README) | MIT (per nxnative.org) | not verified |
| Lineage | Android port of seedds/nxnative; mesh lowering from switch2mac/Eglantine | the same nxnative foundation | built on Banana/nxnative host code | nxnative + an Android port | its own emulator + an embedded Banana Native engine |
| Execution model | The game's ARM64 code runs directly. The code is **rewritten once** ("Prepare"). A small host answers system calls. NVN graphics calls are replayed as Vulkan | Same | Same | Same | Emulation *or* the Banana engine, per game |
| Games | 11 listed. Supported: Bananza, Mario Kart World, Pokopia, Fire Emblem, Star Fox, Mario Tennis Fever. Experimental: Ocarina, Fast Fusion, Hyrule Warriors, Wonder, Splatoon Raiders | Ocarina only | Ocarina only (plus sibling forks for other games) | Switch 1 + Switch 2 | Switch 2 |
| RAM need | ≥ 12 GB; 16 GB for Mario Kart World | 12–16 GB; RAM saver below 16 GB | targets the 16 GB AYN Thor | — | — |
| Driver | System (recommended for Ocarina at ≥ 0x80320000) or Turnip through an in-app picker | Needs `VK_EXT_map_memory_placed`. *Corrected:* the Adreno 830's stock driver lacks it, so on this chip Anka needs Turnip | Bundled Mesa Turnip 27.0.0-devel | a driver file dropped into the app folder | shared Hokkaido driver |
| Mesh shaders | Task and mesh shaders lowered to compute; foliage drawn on every driver | Lowered; on first start foliage appears after about 45 s | compute lowering of 20 task + 500 mesh shaders | lowers Switch 2 mesh shaders to compute on Snapdragon (v0.8.0–0.8.2) | through the Banana engine |
| Prepare | Phone, or a PC/Mac script. First Prepare 20–45 min (README). About 1 GB pack + 2 GB temporary on the phone | Phone (experimental) or PC. On-phone shader translation 2–2.5 h for 42,346 shaders | PC only (`scripts/pack_android.py`, 42,843 shaders); on-device Prepare tracked in issue #6 | PC/Mac desktop packer; multi-core post-processing about 7 min instead of 51 | phone |
| AI authorship | The README says most code was written with an AI coding assistant and tested by hand | Extent not stated | not stated | not stated | not stated |

### 2.2 Notes per route

**Banana Native**

- **How it works.** The README compares it to Wine: it emulates no hardware. The game's own ARM64 code runs on the phone's CPU, and Banana Native supplies the system services the game calls and translates its graphics to Vulkan. Each game is prepared once into a pack, with its code rewritten for Android and its shaders translated. So it is direct execution of the original code plus one-time patching of the binary. It is not a static recompile.
- **What you supply.** Your own copy of the game as a folder or a `.nup` file. Encrypted retail formats don't work. No keys or firmware are used.
- **Ocarina status.**
  - README (v0.3.54): about 30 fps in Kokiri Forest and 50 indoors, on the system driver and on Turnip, with full foliage.
  - Wiki: about 26–30 fps in Kokiri Forest on Qualcomm's driver. The same spot ran 18 fps (GPU 53 ms) on Turnip V39 Patched. *Corrected (3 Dec 2026):* in that test the system driver ran 22–25.6 fps (game note, 12 Nov 2026, Adreno 840).
  - The author's test phone is a Snapdragon 8 Elite Gen 5 (Adreno 840) with 16 GB, *not* an A830.
  - First starts can sit on the loading screen for minutes, then run at 1–20 fps with black frames until the pipeline cache fills. Changing the driver resets that cache. *Corrected (3 Dec 2026):* Banana Native keeps one pipeline cache per driver. A driver's first start, or a new build of the driver, starts empty, while switching back to a driver already warmed keeps its cache (Banana Native v0.3.54 (41b24b42ee, public mirror github.com/Kaoz625/BananaNative), `dm/gfx/vk_android/vka_pso.c` lines 141–238, read 3 Dec 2026; chain D3.21).
- **Features.** On-screen controls, gamepad, frame-rate cap, resolution presets, performance overlay, Turnip downloads, save backups, pack export/import, and inner/outer-screen support for foldables (v0.3.40). Frame generation is ported from Eden/lsfg-vk and needs the user's own copy of a proprietary DLL, which is not included.
- **Trust.**
  - A published SHA-256 per APK, and source tarballs per tag.
  - Hosted on Eden's Forgejo, but it states it is not affiliated with Nintendo, nxnative or Eden.
  - About 1,372 commits; 122 open pull requests at the time of reading.
  - **Hand-over risk.** v0.3.54 is the last release signed with the old key. The next release installs as a new app. Back up saves to `/sdcard/Switch2/save-backups` and use *Export pack…* before moving.
  - Verify the new key's certificate against the maintainer's announcement before installing.

**Anka Native**

- **Version and licence.** 0.3.0, dated 15 Nov 2026; 390 commits. *Corrected:* the licence is mixed, as in the table above.
- **Ocarina only, built per game.** Each game is built into its own app, with its own package ID.
- **Measured on one phone.** POCO F8 Pro (Adreno 830, 12 GB) with Turnip:
  - about 14 fps in Kokiri Forest (up from about 5 before a shader index was added); 20 fps is not reached;
  - about 10 of the phone's 10.9 GiB in use; 9.6 GB in total with the RAM saver on.
- **Known issues in 0.3.0.** A white glow for about 10 s on first start; mesh-drawn plants appear after about 45 s. Earlier builds had a low internal resolution and shimmering.
- **Preparing on the phone** (0.2.0 notes): code rewrite about 3 min, shader scan about 35 min, then translation at about 5 shaders a second, so 2–2.5 hours for all 42,346.
- **Trust.** Release 0.1.1 publishes a signing-certificate SHA-256, and releases ship `SHA256SUMS.txt`. Look-alike repositories re-host the release notes; use only EddizEge/AnkaNative.
- **A crash report to note.** Issue #16: a POCO F7 (Snapdragon 8s Gen 4, 12 GB) with Turnip Gen8 V38 crashed at launch on 0.3.0. *Corrected:* that phone has an Adreno 825, not an 830 ([report 07](07-closing-open-challenges-banana-anka.md), §2). *Corrected again (3 Dec 2026):* its readiness check passed, and Anka's maintainer (27 Nov) reads the log as a crash in the game's own code while it loads cutscene textures, like issue #12 on an Adreno 830 phone (HONOR Magic7 Pro, mainline Turnip v32). Both used a Turnip build other than Anka Turnip, and both are open, so it may also hit a Fold 7 running Anka on such a build.
- **One hands-on comparison.** A viewer comment on a video (POCO F8 Ultra 16 GB, the same Turnip build on both apps) found Anka smoother and close to 30 fps in places, and Banana slow. This is anecdotal, and it predates Banana's system-driver recommendation.

**OoT Native**

- **Target.** A dual-screen companion port for the AYN Thor (Adreno 740, 16 GB), with minimaps, the item grid and an ocarina sequencer on the second screen.
- **Release.** v0.2.0-beta.2, 21 Nov 2026. The APK can't prepare a pack, so the pack must be made on a PC.
- **Provenance discrepancy.** Issue #7 and the README give different sizes and SHA-256 hashes for the beta.2 APK. Treat the build as unverified until they match.
- **Engineering notes from the issues.**
  - The game reserves a 9 GiB pool (6.20 GiB startup heap) using `VK_EXT_map_memory_placed`. This is the clearest primary explanation of why 12–16 GB is needed.
  - Early 3D gameplay ran at 12–13 fps and 0.60–0.82× speed.
- **For the Fold 7.** No Adreno 830 or Fold testing; low priority.

**DroidPlay Core.** The most upstream-tracking Android port: it merges nxnative's main branch regularly and offers its changes back upstream. Good for Switch 1 titles and as a contribution target. No Ocarina-on-A830 data.

**Hokkaido.** An experimental Android Switch 2 emulator that, since 0.7.0, also carries Banana Native as a second engine sharing its screens, driver, saves and settings. It lists Ocarina as playable on a Galaxy S26 (Xclipse GPU). Useful as a single front end, but it adds a dependency on a second maintainer. Prefer Banana Native directly.

**Recompia-style builders.** Recompia (GPL-3.0) v0.18.1 (28 Nov 2026) is a single ARM64 APK that builds the game on the device from the user's own copy (Android 11+, Vulkan 1.3). This proves the *recompiler* pattern can target Android, but it covers *Pokopia* only.

### 2.3 Ranking for the Fold 7

| Rank | 16 GB (1 TB model) | 12 GB (256/512 GB models) |
|---|---|---|
| 1 | **Banana Native v0.3.54**, system driver, Performance preset, PC-prepared pack | **Banana Native preview line (v0.3.55-preview)**, which carries lower Ocarina memory caps for 12 GB phones, plus RAM saver **Strong**, Performance preset, frame cap 30 |
| 2 | Anka Native 0.3.0 (needs Turnip; slower) | **Anka Native 0.3.0 + RAM saver**: the only runner with a documented 18-minute session on a 12 GB A830 phone (9.6 GB total) |
| 3 | Hokkaido (Banana engine) for a unified UI | Banana Native stable without the preview caps (low-memory kills reported on 12 GB S25 phones) |
| 4 | OoT Native (handheld-specific) | OoT Native: not recommended |

---

## 3. Why it is slow and what fixes it

### 3.1 Bottlenecks (Ocarina remake on Adreno 830)

- **GPU-bound, and not mainly by resolution.**
  - Banana's wiki, Kokiri Forest on an Adreno 840 with the system driver: GPU time 42.7 ms at Quality against 39.0 ms at Performance. Full vegetation off: 41.0 ms against 42.7 ms.
  - Draw distance: about 2,600 objects a frame at Auto against about 1,400 at Medium.
  - Anka's author measured 59.1 ms of GPU time per frame on an A830 (report 05).
  - **Inference:** the cost is in geometry, mesh work and draw count, not pixels. Upscalers buy little.
- **Mesh shaders.** The game has 20 task shaders and 500 mesh shaders (OoT Native issue #2). On the A830 every one is lowered to compute, either in the runner or in a patched Turnip.
- **Driver quality.** Turnip is 1.5–2× slower than the system driver for Ocarina, by the wiki (Corrected (3 Dec 2026): the one same-test figure is 22–25.6 against 18 fps, about 1.2–1.4×, on an Adreno 840; on an Adreno 830 the game note puts Turnip v27.0.0-R3 about 20% behind). In one test the custom-loaded Qualcomm 891.11/891.14 builds skipped 16–49% of draws (foliage compute).
- **Shader and pipeline compilation.** Ocarina has about 42,300–42,850 shaders. First starts stutter until the pipeline cache (about 114–146 MB) fills, and any driver change resets it (*Corrected (3 Dec 2026):* each driver keeps its own cache, so only a driver's first start, or a new build of it, starts empty; v0.3.54, chain D3.21). Since v0.3.40 Banana builds shaders in the background; v0.3.52-preview adds a "Compiling shaders" screen capped at 90 s.
- **Memory.** About 9–10 GB resident on a 12 GB device that leaves about 10.9 GiB to Android. Android's low-memory killer closed Ocarina on a 12 GB Galaxy S25 (issues #236, #338).
- **Thermals.** Capped at 30 fps in Link's house, the test phone rose from 51 to 62–64 °C over a run (Banana's game note, 10 Nov 2026; it names neither the phone nor the sensor). Reviews measured the Fold 7's 3DMark stress stability at 45.4% (HotHardware) and 64.3% (SlashGear); TechAdvisor reported 52%, and far lower in a warm room. Expect clocks to fall within about 10–15 minutes.

### 3.2 Mesh shaders on Adreno 8xx

| Layer | Status (late Nov 2026) |
|---|---|
| Upstream Mesa Turnip (A830) | **No `VK_EXT_mesh_shader`.** faux123's A8xx Turnip notes list it as not exposed on the Adreno 830 |
| Banners-Turnip A8xx | Carries a patch that emulates mesh shaders with compute: task and mesh shaders run as compute into a ring that a generated vertex shader draws. **Cost:** render passes with mesh draws use sysmem (no GMEM tiling), which means extra memory bandwidth and barriers |
| Native A8xx mesh path (airidosas252/turnip-patches) | Adds `VK_EXT_mesh_shader` with a native path that is enabled only when the kernel has enabled the AQE. Developed on an X2 Elite laptop and an Adreno 840; **not shown on an A830 or on Android's KGSL kernel driver.** [Report 07](07-closing-open-challenges-banana-anka.md), §3.1, explains what the AQE is |
| Qualcomm proprietary | An A830 stock driver (512.800.48) lacks the extension (*3 Dec 2026, unchecked:* if this was `0x80320048`, that is 512.800.72). A community issue (Adreno-Tools-Drivers #8, written with AI help) claims driver 891.14 contains a full mesh pipeline that is switched off on the A830. *Corrected:* no public evidence supports this, and Qualcomm presents mesh shading as new in the following chip generation. Don't pursue it |
| Runners | Banana, Anka, OoT Native and DroidPlay all lower task and mesh shaders to compute themselves |

**Fastest today:** the runner's own compute lowering on Qualcomm's system driver. Banana's wiki puts it 1.5–2× ahead of Turnip (Corrected (3 Dec 2026): about 1.2–1.4× in the one same-test measurement, on an Adreno 840).

**What next:** a native A8xx mesh path in Turnip for the A830 is plausible but has no date. It is speculative.

### 3.3 Upscaling and frame generation

- **Banana Native.**
  - Resolution presets: Quality (1920×1080 window, dynamic), Balanced (1080p window, 720p scene), Performance (720p window, about 960×540 scene).
  - Frame generation: 2×/3×/4×, or a 60/90/120 target, with some added latency. It needs the user's own proprietary DLL and pauses under 10 fps.
  - One Ocarina data point: 21–26 fps with frame generation off fell to a 14.7 fps base with it on (Corrected (3 Dec 2026): a player's report on a Xiaomi M154FF, Banana issues #97 and #98 of 10 Nov 2026, not the project's measurement). It costs real frames on a GPU-bound title.
- **Anka Native.** A "3D resolution › Lowest" option.
- **The press figure of 25–30 fps.** Android Authority reported it from a community tester on a POCO F7 Ultra using frame generation and custom drivers. 9to5Google (10 Nov 2026) says the game was really running at around 15 fps and being interpolated to look like 30. Treat it as a claim, not a measurement.
- **Recommendation:** frame generation off on the Fold 7 until the base rate is ≥ 25 fps. At a 15 fps base, interpolation adds about one to two base frames of latency (about 65–130 ms; an inference from the frame time) and makes artefacts visible.

### 3.4 Memory on 12 GB vs 16 GB

- **Why 12–16 GB.** The game's own 9 GiB pool, plus texture and shader caches, plus the host. Banana's Donkey Kong Bananza page shows 6.3–8.1 GB resident on a 16 GB phone.
- **Runner mitigations.**
  - Banana's RAM saver keeps a game's large texture pools in a file in the app's cache folder instead of in RAM. A Strong level and a quarter-of-RAM texture-cache cap arrived in v0.3.43.
  - Troubleshooting advice: turn Soft textures on after low-memory kills.
  - A low-memory mode exists for Fire Emblem (`DM_VK_LOW_RAM`); it is not confirmed for Ocarina.
  - Ocarina-specific 12 GB caps are in the preview line.
- **No-root mitigations.**
  - Close background apps, and don't keep GameNative running in the background.
  - RAM Plus. *Corrected:* it is compressed RAM (zRAM), not storage swap, and it adds no physical memory. Leave it at default and measure ([report 07](07-closing-open-challenges-banana-anka.md), §3.3). *Corrected 3 Dec 2026 ([report 13, firmware and Android](13-fold7-firmware-and-android/06-open-questions-answered.md), answer 18):* it is zram, but the same-chip kernel can also write compressed pages back to storage (`CONFIG_ZRAM_WRITEBACK=y`). Which the owner's phone does is unread: `adb shell cat /proc/swaps`, then `adb shell cat /sys/block/zram0/backing_dev` (a path there means write-back to storage).
  - Battery: Unrestricted for the runner.
  - The phantom-process ADB setting (report 05) does not protect a foreground game from the low-memory killer.
- **12 GB realism:** playable in sessions, with a real risk of kills in heavy areas. 16 GB removes most of it.

### 3.5 Expected frame rates on a Fold 7 (Kokiri Forest)

| Configuration | Fps | Basis |
|---|---|---|
| Banana, system driver, Performance preset, cold phone | 25–30 | **Measured** on other phones: project wiki; S25 (same chip) log medians of 30 and 47.9 |
| Same, after 15 min in a thin foldable | about 20–26 | **Estimate** from Fold 7 stress stability |
| Anka 0.3.0, Turnip | about 12–16 | **Measured** on a 12 GB POCO F8 Pro (author) |
| After a native A8xx mesh path in Turnip or the driver | +10–30% | **Estimate**; no A830 data |
| After Draw distance Medium + vegetation off | +5–10% | Inferred from Banana's GPU-time numbers |
| Locked 30 with an external cooler | plausible indoors, not in Hyrule Field | **Estimate** |

---

## 4. All approaches compared (a–g)

| Approach | Day-one coverage | Fold 7 performance | RAM / storage | Integration | Effort / maintenance | Trust | Legal risk |
|---|---|---|---|---|---|---|---|
| **a. ARM64-native runners** (Banana, Anka, DroidPlay) | Fast: Banana went from 0 to 11 titles in about 4 weeks. Games still need per-title profiles | Best available (25–30 fps Ocarina) | 12–16 GB; game copy + about 1 GB pack + 2 GB temporary | Native APK, launcher-friendly | Low to use; churny (maintainer changes, key rotation) | Open source, hashes, AI-written code | The tool itself is low; depends on a lawful copy |
| **b. Retarget PC recompilers to ARM64** | Slow (per game) | Potentially ≥ native runners, but unproven for Ocarina | The build needs about 60 GB and 10–45 min on a PC (x86 numbers) | An APK like Recompia | High to build | GPL-3.0 sources | Generated code is derived from the game: never distribute |
| **c. Windows ARM64 recompile in GameNative Proton 11** | None exists for Switch 2 titles | Worse than (a): mesh shaders through Wine and Turnip emulation | +1–2 GB of Wine overhead | Fits report 05's ladder | High | — | Same as b |
| **d. Windows x64 / Linux x86-64 build under FEX/Box64** | All PC recompiles | **Not sensible.** AVX2 (Linux AppImage), mesh shaders, 16 GB, and ARM64 → x86 → ARM64 double translation. No credible success reports found | Highest | Possible in GameNative | Low effort, poor result | — | Same as b |
| **e. Emulation** | Desktop emulators ship builds; Android: Hokkaido | Lower than native runners on the same phone | High | APK | Medium | Mixed provenance | Higher scrutiny |
| **f. Streaming from your own PC** (Moonlight + Sunshine/Apollo) | Every PC recompile on day one (Longshot v3.2.0 measured 102.1 fps at 1080p on an RTX 3090) | 60 fps at full quality, limited by the network | Phone: none | Moonlight app; custom resolution for the 2184×1968 inner screen | Low | Mature open source | Lowest on the phone |
| **g. Newer** (Echora, Rust ahead-of-time; WebGPU) | Echora: Ocarina, PC, experimental. No WebGPU builds found | n/a on Android | — | — | Watch only | GPL-3.0-or-later | — |

**Notes**

- **(b)** The pipeline is target-agnostic C: Hookshot lifts ARM64 to C and compiles it with clang/lld. Recompia ships an Android build of the same pattern. A community ARM fork of Hookshot was archived on 21 Nov 2026 without a verified ARM64 Ocarina build.
- **(b) compared with (a).** A recompile keeps mod hooks and avoids the runtime code rewrite. But it multiplies build time and produces generated code that must never be published.
- **(c)** Report 05's view stands for Switch 2 titles. Proton adds overhead and nothing a native APK lacks.
- **(f)** Moonlight, Sunshine and Apollo versions were not re-verified this round. Set a host resolution matching 2184×1968 (or 1092×984) to avoid letterboxing on the inner screen; use 2520×1080 for the cover screen.

**Verdict.** Use (a) on the phone and (f) at home. Build toward (b) for titles that matter long term. Skip (c) and (d) for Switch 2-class games. Use (e) only for titles no runner supports.

---

## 5. What to build (ranked)

| # | Project | Prerequisites | Feasibility / effort | Upstream receptiveness | Licence |
|---|---|---|---|---|---|
| 1 | **PC prepare farm**: produce Banana/Anka packs from your own copy on a PC and push them over ADB; cache by (title ID, update, runner version, driver) | Banana's `scripts/bananative.*` (the Windows script is not yet tested on a real PC), Anka's computer prepare, ADB | High / 1–2 weeks | High: Banana explicitly wants Windows reports | Your scripts: MIT. Never commit packs |
| 2 | **Driver selector + harness for the native-runner path** (extends report 05's tool) | adb, `dumpsys gfxinfo`, runner logs, per-app driver folders | High / 2–3 weeks | n/a (this repository) | MIT |
| 3 | **Banana Native 12 GB memory work**: promote the preview Ocarina caps and RAM saver Strong defaults; port `DM_VK_LOW_RAM` to Ocarina; add a `[mem] rss` regression test | C host code; a 12 GB Fold 7 | Medium / 2–6 weeks | High: many community pull requests merged; new maintainer | GPL-3.0-or-later |
| 4 | **Faster mesh fallback in the runner**: keep GMEM-friendly passes, batch dispatches | Vulkan/SPIR-V; profiling on Adreno | Medium-hard / 1–3 months | High (Banana, DroidPlay) | — |
| 5 | **Android target for Triforce/Hookshot** (a Recompia-style APK that builds on the device) | GPL-3.0 sources, NDK clang, about 60 GB of build disk on a PC | Hard / 2–4 months; shown feasible by Recompia | Medium: these projects focus on PC | GPL-3.0 (must stay GPL) |
| 6 | **Native A8xx mesh shaders in Turnip on the A830 with KGSL** | Freedreno reverse-engineering skills; airidosas252's patches as a base | Very hard / 3–6+ months | Mesa upstream: high if clean | MIT (Mesa) |

[Report 07](07-closing-open-challenges-banana-anka.md) turns items 1–4 into build specifications and adds an Anka memory port that would let Anka run on the stock driver.

---

## 6. One system for everything

### 6.1 Architecture changes to report 05's tool

New **path kind** `android-native-runner`, with attributes:

- `runner`: `banana`, `anka`, `droidplay` or `hokkaido`
- `pack_source`: `phone` or `pc`
- `driver`: `system` or `turnip:<build>`

**Classifier rules for Switch-era releases**

- A release asset is an APK whose package is `dev.ankanative.*`, Banana's package, or `org.nxnative.*` → kind `native-runner`.
- Assets named `*Builder.exe` or `*-x86_64.AppImage`, with a README mentioning `.nup` or `exefs` → kind `pc-recompiler` (route to the PC build farm and streaming).
- An APK whose README says it builds the game on the device (Recompia) → kind `android-recompile`.

**Selector rules**

1. If a runner profile matches the title ID and update, take `native-runner`.
2. Else, if an `android-recompile` APK exists, take it.
3. Else, if a PC recompile exists, take `stream`.
4. Else, take `emulator`.
5. Never route Switch 2 titles to `fex-x64`.

**Updated ladder**

| Category | Ladder (best first) |
|---|---|
| Windows store games (GTA V Legacy) | GameNative bionic container (Proton 11.0-2 rebuild 13 or 11.0-3, FEX 2611-gn-7, DXVK; corrected 3 Dec 2026: rebuild 12 was the default only from 17 to 22 Nov) → Winlator → PC streaming |
| Windows recompiles and decomp ports (N64, Xbox 360-class) | Native APK → self-built Windows ARM64 binary in Proton → Windows x64 under FEX → Linux ARM64 → streaming |
| Switch 2-class recompiles | Native runner APK → Android recompile APK → stream the PC recompile → Android emulator |
| Console emulation (NFL Street Reborn via Dolphin) | Dolphin for Android (native) → streaming |

### 6.2 Coexistence checklist (Fold 7)

- **Storage (256 GB model, no microSD).**
  - GTA V Legacy: 125 GB.
  - GameNative containers + Proton/FEX: about 5–10 GB (estimate).
  - Ocarina copy: size not verified, so measure it.
  - Banana pack: about 1 GB, plus 2 GB temporary if prepared on the phone, plus a 114–146 MB pipeline cache per driver.
  - Anka: a pack per game app.
  - **Rule:** prepare on the PC and keep only one runner's pack per game. The 512 GB and 1 TB models remove the squeeze.
- **RAM.** Never run GameNative and a Switch runner at once. Force-stop the other before launching.
- **GPU drivers.**
  - Each runner keeps its driver inside the app. In Banana, removing a picked driver deletes the app's copy and the game goes back to the system driver. GameNative selects drivers per container.
  - libadrenotools loads a custom driver only into the calling app's process. That is its design, but Banana's documentation doesn't name it, so this was not confirmed for every runner.
  - Keep a list of driver names with `meta.json` details and SHA-256 hashes in this repository's manifest, not the binaries.
- **Android / One UI settings.**
  - Phantom-process ADB setting: harmless to the runners.
  - Game Booster / Game Optimizing Service: test with and without; it may throttle. Untested for the runners.
  - RAM Plus: test both ways.
  - Battery: Unrestricted for each game app.
  - Banana's "Keep GPU clock up" (opt-in) and a 30 fps cap help thermals.
  - No device-wide setting conflicts were found.
- **Package conflicts.** None found. Anka uses per-game IDs. Banana changes its signing key at the hand-over, so it installs as a second app once.
- **Front end.** ES-DE or Daijisho can launch Android apps by package. GameNative's library holds the Windows games only. **Proposal:** ES-DE or Daijisho as the single shelf, with an "Android apps" system listing the Banana/Anka packages and GameNative's per-game home-screen shortcuts.

### 6.3 Manifest example

```yaml
schema: compiler/manifest@2
title:
  name: "The Legend of Zelda: Ocarina of Time (Switch 2)"
  title_id: "0400486024DEC000"
  update: "v131072"            # Banana calls this "2.0"
  ownership: "purchased copy"  # never store game files in git
path:
  kind: android-native-runner
  runner: banana
  runner_version: "0.3.54"
  runner_sha256: "<copy the full hash from the release page>"
  signer_note: "key rotates at the maintainer hand-over"
  pack_source: pc
  pack_paths:
    game: "/sdcard/Switch2/<game>"
    pack: "/sdcard/Switch2/0400486024DEC000-work/android-pack"
driver:
  primary: system               # require >= 0x80320000
  fallback: "turnip:banners-a8xx-v27.0.0-20261118"
settings:
  preset: performance
  full_vegetation: false
  draw_distance: medium
  frame_cap: 30
  frame_generation: false
  ram_saver: strong             # 12 GB models
device_profile:
  model: "SM-F966x"
  ram_gb: [12, 16]
validation:
  route: ["kokiri_spawn", "kokiri_loop", "hyrule_field_gate"]
  pass: { avg_fps_min: 24, p1_low_min: 15, lmk_kills: 0, duration_min: 20 }
exclude_from_repo: [game_files, packs, pipeline_caches, keys, firmware, apks, drivers_proprietary]
```

### 6.4 GTA V regression check (after the Switch-side set-up)

- Same container and the same driver as in report 05.
- Same scripted route (story mode, fixed save).
- In-game VSync off; GPU floor and phantom-process setting unchanged.
- Compare average fps, 1% lows and p99 frame time over 3 runs each.
- **Pass:** within ±5% average and ±10% 1% lows of the report 05 baseline, with no new crashes.
- Also check that the GameNative driver list and container defaults weren't altered. App updates moved new containers to rebuild 12 and, on 22 Nov, to rebuild 13 (corrected 3 Dec 2026: GameNative 1.4.1's default), so pin an existing container's Proton version deliberately.

---

## 7. Measurement plan (Fold 7)

- **Harness extension.**
  - `probe`: device, Android version, RAM tier, Vulkan driver version, extension list (`VK_EXT_map_memory_placed`, `VK_EXT_mesh_shader`).
  - `deploy`: APK + pack + driver, checking hashes.
  - `run`: scripted controller input over ADB.
  - `sample`: once a second, `dumpsys gfxinfo` or the runner's overlay log, the GPU clock, CPU frequency, thermal zones, battery current, `dumpsys meminfo`, and `logcat` for low-memory-killer events.
  - `collect`, `report`.
- **Workload.** A fixed save at the Kokiri spawn; a 5-minute Kokiri loop; a walk to the Hyrule Field gate and 5 minutes in the field; then indoors (Link's house). Total 20 minutes.
- **Metrics.**
  - Frame rate: average fps, 1% lows, p99 frame time.
  - GPU time per frame (runner overlay).
  - Clocks and temperature.
  - Power.
  - Memory: RSS/PSS and low-memory-killer events.
  - Set-up cost: preparation time (phone vs PC) and storage used.
- **Variables.**
  - Runner: Banana stable / preview, Anka 0.3.0.
  - Driver: system, Turnip Gen8 V38/V39, Banners A8xx with mesh emulation, upstream Turnip without it.
  - Preset: Performance / Balanced.
  - Frame generation on/off.
  - Cooler on/off.
- **Repetitions and decisions.**
  - 3 runs per cell, with a 10-minute cool-down to under 35 °C.
  - Report the median and range.
  - A configuration wins if its median average fps is ≥ 10% higher, with 1% lows not worse and zero low-memory kills. Otherwise prefer the more stable one.
- **Before/after.** The GTA V regression (§6.4), before installing any runner and after the final configuration.

---

## 8. Legal and repository hygiene (general information, not legal advice)

- **The tools.** Banana, Anka, DroidPlay and the PC recompilers state that they contain no Nintendo code, keys or firmware. Distributing them is the lowest-risk part, but the November 2026 removals show that hosting is still fragile.
- **Obtaining game files.**
  - All of these tools require a copy of a game you own, made from your own console.
  - In the US, DMCA §1201 prohibits circumventing technological protection measures regardless of ownership. Making such a copy from a Switch 2 generally means circumventing its protections, and no exemption covering this was identified.
  - The EU and UK also protect technical measures (InfoSoc Directive Art. 6; UK CDPA s.296ZA), with narrow private-copy rules that vary by country.
  - The risk is mainly civil and lies with the act of circumvention, not with the runners.
  - No procedure is given or endorsed here.
- **Recompiled output.** Lifted C, packs, built APKs and executables, and shader caches are derived from the game. Keep them private and never redistribute them.
- **Enforcement in November 2026.**
  - Nintendo filed four DMCA notices at GitHub on 6 Nov 2026. One formally targeted a single repository, but GitHub blocked that repository's whole network of forks; the same batch reportedly disabled dozens of emulator repositories.
  - Secondary outlets report several PC recompile projects removed around 13 Nov.
  - Banana Native's GitHub repository became unavailable around 8 Nov and the project moved to Eden's Forgejo. Hookshot left GitHub on 13 Nov for its own host; a GitHub mirror still lists v3.0.1.
  - No notice naming Hookshot or Banana Native was found.
- **Implication for the release watcher.**
  - Track by content hash and signing certificate, not by URL.
  - Follow the release feeds of the projects' own Git hosts.
  - Flag key rotations (Banana's hand-over) and look-alike mirrors.
- **What may live in this repository:** scripts, the harness, manifests (hashes and paths only), measurement CSVs, driver *names* and hashes, and the reports.
- **What must not:** game copies, keys, firmware, packs, lifted or generated code, built APKs and executables, pipeline caches, proprietary Qualcomm driver binaries, and proprietary frame-generation DLLs. Add these to `.gitignore` and a pre-commit check.

### Open questions

- The Fold 7's system driver version against Banana's 0x80320000 threshold: run `probe` first. [Report 07](07-closing-open-challenges-banana-anka.md), §3.2, narrows this.
- Whether Banana's 12 GB Ocarina caps reach the stable line under the new maintainer.
- The OoT Native beta.2 hash mismatch.
- Hokkaido's licence.
- The size of the Ocarina copy, for the storage budget.
- Current Moonlight and Apollo versions (not re-verified).

---

## Sources

**Banana Native**
- [Banana Native repository](https://git.eden-emu.dev/moceure/BananaNative)
- [Banana Native releases](https://git.eden-emu.dev/moceure/BananaNative/releases)
- [Banana Native wiki: Ocarina of Time](https://git.eden-emu.dev/moceure/BananaNative/wiki/Game-Zelda-Ocarina-of-Time)
- [Banana Native wiki: GPU drivers](https://git.eden-emu.dev/moceure/BananaNative/wiki/GPU-Drivers)
- [Banana Native wiki: Device reports](https://git.eden-emu.dev/moceure/BananaNative/wiki/Device-Reports)
- [Banana Native wiki: Playing](https://git.eden-emu.dev/moceure/BananaNative/wiki/Playing)
- [Banana Native wiki: Troubleshooting](https://git.eden-emu.dev/moceure/BananaNative/wiki/Troubleshooting)
- [Banana Native wiki: Donkey Kong Bananza](https://git.eden-emu.dev/moceure/BananaNative/wiki/Game-Donkey-Kong-Bananza)
- [Banana Native wiki: Fire Emblem](https://git.eden-emu.dev/moceure/BananaNative/wiki/Game-Fire-Emblem-Fortunes-Weave)
- [Banana Native release v0.3.43](https://git.eden-emu.dev/moceure/BananaNative/releases/tag/v0.3.43)
- [Banana Native issue #34](https://git.eden-emu.dev/moceure/BananaNative/issues/34)
- [Banana Native issue #338](https://git.eden-emu.dev/moceure/BananaNative/issues/338)
- [Android Authority: Banana Native brings Switch 2 games to Android](https://www.androidauthority.com/banana-native-switch-2-games-android-3736047/)

**Anka Native, OoT Native, DroidPlay Core, Hokkaido, Recompia**
- [EddizEge/AnkaNative](https://github.com/EddizEge/AnkaNative)
- [Anka Native issue #15](https://github.com/EddizEge/AnkaNative/issues/15)
- [Anka Native issue #16](https://github.com/EddizEge/AnkaNative/issues/16)
- [P1R4N351/oot-android](https://github.com/P1R4N351/oot-android)
- [oot-android issue #2](https://github.com/P1R4N351/oot-android/issues/2)
- [oot-android issue #3](https://github.com/P1R4N351/oot-android/issues/3)
- [oot-android issue #6](https://github.com/P1R4N351/oot-android/issues/6)
- [oot-android issue #7](https://github.com/P1R4N351/oot-android/issues/7)
- [enjoyerofslop/droidplay-core](https://github.com/enjoyerofslop/droidplay-core)
- [DroidPlay Core pull request #158](https://github.com/enjoyerofslop/droidplay-core/pull/158)
- [nxnative: platforms](https://nxnative.org/platforms/)
- [nxnative: DroidPlay Core](https://nxnative.org/droidplay-core/)
- [pavelgajdo/Hokkaido](https://github.com/pavelgajdo/Hokkaido)
- [Dittobyte/Recompia releases](https://github.com/Dittobyte/Recompia/releases)

**PC recompiles**
- [ItsNotRexed/Hookshot releases (GitHub mirror)](https://github.com/ItsNotRexed/Hookshot/releases)
- [Longshot release v3.2.0](https://git.magicbean.dev/MagicBeanDev/Longshot/releases/tag/v3.2.0)

**Drivers and the Windows stack**
- [The412Banner/Banners-Turnip](https://github.com/The412Banner/Banners-Turnip)
- [airidosas252/turnip-patches](https://github.com/airidosas252/turnip-patches)
- [faux123/turnip-faux123-driver](https://github.com/faux123/turnip-faux123-driver)
- [Adreno-Tools-Drivers issue #8](https://github.com/StevenMXZ/Adreno-Tools-Drivers/issues/8)
- [GameNative/proton-wine releases](https://github.com/GameNative/proton-wine/releases)
- [GameNative pull request #2454](https://github.com/utkarshdalal/GameNative/pull/2454)
