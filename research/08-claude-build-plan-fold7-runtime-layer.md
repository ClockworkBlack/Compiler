# Report 08 (Claude): The Build Plan for a Fold 7 Translation and Runtime Layer

> **Status on 3 December 2026.** [STATE.md](STATE.md) has what is true now; where it and this report disagree, STATE.md wins. Later work overturned these claims made here; the [corrections log](../README.md#corrections-log) gives the current position for each:
> - The Fold 7 runs Android 17 / One UI 9 (corrected by report 12)
> - A frame cap that steps down at thermal headroom 0.85 (corrected by report 12)
> - Cap GTA V at 40 with the adaptive ladder as the default (corrected by FPS research 04, 05)
> - In-game "VSync Half" locks 30 fps (corrected by FPS research 04, 05)
> - Bypass charging needs the app in Gaming Hub and belongs in the best setup (corrected by FPS research 02)
> - GTA V Enhanced is experimental (and, in the kit notes, the edition that may start) (corrected by FPS research 04)
> - Android 17 broke custom drivers, so the Fold 7 needs GameNative PR #2520 now (corrected by FPS research 06)
> - Banana Native lives at git.eden-emu.dev/moceure/BananaNative (corrected by objects study)
> - Banana Native was measured at about 26–30 fps in Kokiri Forest on an Adreno 840 (corrected 3 December 2026: that is its wiki's figure; the one test in its game note gave 22–25.6 fps against 18 on Turnip)
> - The A830 may share a native mesh path with the 8 Elite Gen 5 (still unverified, and less likely: the AQE firmware files differ; refined by the Adreno 830 report)
> - The kernel's page size and version are open (answered from the firmware by [report 13, firmware and Android](13-fold7-firmware-and-android/06-open-questions-answered.md), answer 3: 6.6.57-android15-8 with 4 KB pages on One UI 8.0; not yet read on the owner's phone)
> - F966U1UESECZK2 came out on 7 Nov 2026, per samdb (corrected by [report 13, firmware and Android](13-fold7-firmware-and-android/01-firmware.md), section 1.7: 17 Nov 2026 on Samsung's update page; the owner's phone is on F966U1UES5AYJ3, One UI 8.0 on Android 16)
> - Whether PR #2520 has shipped in a release is open (answered on 3 December 2026 from GameNative's tags: it is only in the v1.4.2-prerelease of 2 Dec; v1.4.1 is still the newest release and lacks it)
> - Whether GameNative's FEX build is "2611-gn-7" or "-gn-8" is open (answered on 3 December 2026 from GameNative's source: gn-7 is v1.4.1's default for new containers, and gn-8 was never the default)

> Research report compiled by Claude on November 30, 2026, as a follow-up to [report 01](01-windows-pc-games-on-galaxy-z-fold-7.md) through [report 07](07-closing-open-challenges-banana-anka.md). Device: Samsung Galaxy Z Fold 7, model **SM-F966U1** (US unlocked). It turns reports 01–07 into a buildable plan for a "Wine/Proton-like" layer covering GTA V, the Switch 2 *Ocarina of Time* recompiles and NFL Street Reborn. Labels: **measured** = a named source measured it; **estimate** = a projection; **unverified** = claimed, not reproduced. General information, not legal advice.

**Bottom line:** Do not build a new Wine, Proton or CPU translator. The "layer" for the SM-F966U1 should be a thin product we own, called **Fold7 Runtime Kit (F7RK)**, built on what already works:

1. a small, upstreamable patch set for GameNative (GPL-3.0): Android 17 safety, PE-machine-aware DLL provisioning, FEX disk cache, ADPF/thermal pacing and launcher-aware pinning;
2. our own CI that builds ARM64X DXVK 3.2 / VKD3D-Proton and FEX content packs in GameNative's existing WCP format;
3. Android-native runners for the console-derived games: Banana Native for the Switch 2 Ocarina, official Dolphin for NFL Street Reborn;
4. tooling: a classifier/selector, an adb benchmark harness and a release watcher.

Every piece a "Proton for Android" needs already exists and is moving fast. GameNative ships Proton 11 ARM64EC with FEX, DroidDeck ships Valve-style ARM64 Proton in a glibc environment, and Winlator Ludashi 5.0 ships a native C++ X server. Writing our own versions would only duplicate them. What is actually missing is Fold 7-specific work: Android 17 / One UI 9 verification, thermal-aware pacing, cache warm-up, DLL routing by machine type, and measurements on this exact phone.

## TL;DR

- **GTA V (story mode):** stays on GameNative 1.4.1 + Proton 11 ARM64EC + FEX 2611.x + DXVK, in-game VSync off, cap set in the launcher. Three facts change this round:
  - The phone is now on **Android 17 / One UI 9** (unlocked build F966U1UEUCCZIH; security build F966U1UESECZK2, 7 Nov 2026, per samdb).
  - GameNative PR #2520 documents a **SIGILL crash on Android 17** in the adrenotools linker bypass, and notes the Vortek renderer still carries the old code.
  - **Gamescope** has been GameNative's default renderer on Adreno since v1.4.0.
  - Plan on 30–40 fps sustained, 40–50 fps bursts (**estimate**). The only same-SoC data point is secondhand: Tom's Hardware reports ETA Prime's test on a Lenovo Y700 Gen 4 (8 Elite, 12 GB) at 720p Normal at just above 40 fps. GTA V Enhanced (DX12) is still not recommended.
- **Ocarina of Time (Switch 2 remake):** no PC recompiler (Hookshot, Longshot, Triforce) has an Android or ARM64 build. Play it in **Banana Native**, which handed over to a new maintainer and signing key on 30 Nov 2026 and needs a one-time reinstall. Back up saves first with the per-game *Saves → Back up saves*, which writes to `/sdcard/Switch2/save-backups` (survives an uninstall, per v0.3.54 notes, 28 Nov 2026). The long-term bet is an **android-arm64 target for Triforce** following Recompia v0.18.1; running the x64 build under FEX should be measured, not shipped. For the N64 game, Ship of Harkinian remains the native answer.
- **NFL Street Reborn:** play offline in official Dolphin for Android 2609b with the PC-patched image and texture folder. The Dolphin fork found on GitHub (TheMac3/NFLStreet-dolphin) is **not Reborn's**: it belongs to NFLStreetRemastered, a separate GPL-2.0-or-later netplay project built only for Windows x64. Reborn's own fork source is still unpublished, so online play stays on the PC (or the phone by streaming).

---

## 1. What is new since reports 01–07

| Area | Newest state (date, source) | What it means for us |
|---|---|---|
| GameNative | v1.4.1, 25 Nov 2026. v1.4.0 (5 Nov) made gamescope the default renderer on Adreno ("potential breaking change"). Manifest lists Turnip Gen8 V38, Turnip v27.0.0-R1, DXVK 3.1.1, vkd3d-proton 3.1 (#2343). New "Limiting factor" HUD toggle (heat/CPU/GPU, #2315) | Gamescope's limiter is the natural frame-cap point; the HUD toggle is a free first thermal diagnostic |
| GameNative on Android 17 | PR #2520: the adrenotools copy in `libextras.so`, `libvulkan_renderer.so` and `libhook_impl.so` made an indirect call into a BTI-guarded page of `libdl.so` → SIGILL on Android 17 betas. The PR says Android 17 was not tested on a device; `libvortekrenderer.so` keeps the old constructor. GameNative/gamescope PR #3 execs children directly, using linker64 only on EACCES | Verify crash-free start on the phone first. Treat Vortek as unsafe until rebuilt |
| GameNative/proton-wine | 11.0-3 builds: WINE_FAST_YIELD hook, FEX integration (stats shm, SkipThreadAttach guard), FEX unixlib loader, WINEVMEMMAXSIZE cap; single SDK 28 build with 16 KB page support | 16 KB pages handled at the Wine level; still measure this phone's page size |
| Valve Proton | 11.0-3 (24 Nov 2026): FEX updated to 2610; FFXIV launcher fixed on Steam Frame | Valve's ARM64 stack is one FEX release behind GameNative's |
| Upstream Wine | 11.22 (13 Nov): AVX in the ARM64EC x86 emulation path (Phoronix). 11.23 (27 Nov): ARM64 macOS support, vkd3d 2.2, AVX in 32-bit emulation on ARM64 | ARM64EC plumbing is landing upstream; inherit rather than patch |
| FEX | FEX-2611: RDPID/RDTSCP under Wine via TPIDRRO_EL0, needs a kernel patch that missed the release. FEX-2611.1 (11 Nov): disk cache keys SVE/AVX per process, cache FormatVersion 42→43, Steam Frame CPUID fix, FEX_VOLATILEMETADATA fixed. Nightlies at FEX-2611+97 (25 Nov) | Disk cache still off by default (`FEX_DISKCACHE=1`); pre-2611.1 caches are invalid, so warm-up is per FEX version |
| Box64 | v0.4.4 (2 Aug 2026). v0.4.5-1 tag previews non-4K page handling; v0.4.6 "a few months" away (box86.org). Ludashi 5.0 bundles 0.4.5 | Fallback only; non-4K work matters only if the kernel uses 16 KB pages |
| DXVK / VKD3D-Proton | DXVK 3.2 (26 Nov 2026): `VK_EXT_present_timing` pacing; descriptor-buffer path deprecated; shipped in GE-Proton 11-15. VKD3D-Proton 3.1 stable, "big v3.2" announced | Build ARM64X packs of DXVK 3.2. Present timing needs VSync plus gamescope WSI or Wayland Proton (Linuxiac), which conflicts with VSync-off GTA V |
| Other launchers | Winlator Ludashi 5.0 (11 Nov; hotfix 14 Nov): native C++ "X++" X server with async presentation, Turnip 27.0.0, Box64 0.4.5, FEXCore 2611, Proton 11, LSFG/WFG frame generation. DroidDeck: ARM64 glibc Steam client and DroidDeck-Proton 11-14.1 (24 Nov; GE-based, esync, ARM64X import-thunk hotpatch fix) | "Valve-style ARM64 Proton on Android" already exists as DroidDeck: test it, don't rebuild it |
| Turnip / A8xx | Banners-Turnip ships Mesa 27.0.0-devel daily (latest seen v27.0.0-20261130-r2); several labelled "not tested on a device". A830 limits: shared memory > 32 KiB fails CTS; double threadsize gives wrong subgroup results. KGSL syncobj fixes upstream as MR 44838 (8 Oct). Mesh shaders on A8xx only as out-of-tree compute emulation or airidosas252's AQE-gated path | Pin drivers by SHA-256, not "latest" |
| Phone firmware | Stable One UI 9 (Android 17) for SM-F966U1: F966U1UEUCCZIH; latest security build F966U1UESECZK2 (7 Nov, samdb). One UI 9.5 beta 1 began 18 Nov | Advice written against Android 16 / One UI 8.x is stale |
| Banana Native | v0.3.54 stable and v0.3.55-preview (28 Nov). From 30 Nov led by Wick3dPhant0m with a new key ("one-time reinstall"; "back up your saves first"). Forgejo repo calls itself a temporary home | Trust/continuity risk: pin the hash of the last old-key build |
| Switch 2 Ocarina recompilers | Triforce = NX2navi merged and built off Hookshot. Pipeline `nx2/lift.py` → `nx2/build.py` with `host/` → NVN2 replay in `gpu/vk/`; GPL-3.0-or-later. Longshot needs a 6-core+ CPU with Vulkan 1.3. ocarinarecomp.wiki: none of these projects publishes an Android, iOS or macOS build | No Android target exists; Triforce's `host/` and `gpu/vk/` split is the seam for one |
| Recompia | v0.18.1 APK (28 Nov): Android 11+, Vulkan 1.3, builds the game on the phone and raises clocks for it | Working proof of on-device Switch 2 recompile + build, and a perf-hint pattern to copy |
| NFL Street Reborn | Download page offers only Launcher 3.0.40 for Windows 10/11; FAQ adds Apple-silicon Mac, Steam Deck, 64-bit Linux. Thanksgiving roster update 27 Nov; team "nearing the end" of the 3.0 cycle. No Android mention | Android stays unofficial and offline only |
| Dolphin | 2609b stable dated 8 Nov 2026 (Wikipedia); dev builds around 2609-332 | Use 2609b or newer dev builds |

---

## 2. Architecture decision

### 2.1 Options compared

| # | Option | What exists | What we would write | Toolchain | Perf evidence | Maintenance / licence | Verdict |
|---|---|---|---|---|---|---|---|
| 1 | Patch set / soft fork of GameNative | Full stack: bionic container, Proton 11 ARM64EC, FEX, DXVK/VKD3D-Proton, Turnip/system/Wrapper drivers, gamescope, store integration | ~6 focused patches (B0–B7), each sent upstream | Gradle + NDK 27 (as in PR #2520), CMake | Crowd: 217 Fold 7 sessions, 32 fps median (largely the VSync Half lock). **Measured** AYN Thor: 59.5 fps (720p borderless, VSync off) vs 31.3 (VSync Half), fan on, 86–88 °C (tarikbc/gtav-android) | GPL-3.0; low burden if upstreamed | **Adopt (primary)** |
| 2 | Own "Proton for Android" + own launcher | All parts exist separately: proton-wine build scripts, Pepelespooder's proton-arm64-nightlies, FEX ARM64EC DLLs, Hadron's llvm-mingw recipe | Launcher, presentation, input, audio, store login, updates: months to reach parity | NDK, llvm-mingw, Meson | None better than option 1 | Very high; duplicates GameNative | **Reject as a product.** Keep only component CI (B2) |
| 3 | Valve ARM64 Proton / Steam Frame runtime | DroidDeck already runs ARM64 Steam, Proton Experimental ARM64 and DroidDeck-Proton (steamrt4 arm64) | Nothing | — | No Fold 7 data | Third-party app | **Test, don't build** (A/B for the Rockstar launcher) |
| 4 | Pure-ARM64 container for self-built Windows-ARM64 ports | Possible since proton-wine PR #122 (9 Nov) | Preset that skips FEX + DLL routing (B1) | llvm-mingw aarch64 | None | Small | **Adopt as a preset** |
| 5 | glibc Linux-ARM64 runner without Wine | DroidDeck glibc env; Termux:X11 + Turnip (A830 artefacts, report 03) | Per-port packaging | CMake | None | Medium | **Defer** |
| 6 | Android-native hosts per toolchain | Banana/Anka (Switch 2), SoH (N64 OoT), Dolphin, Recompia pattern | Shared N64Recomp/RT64 host (report 05); later Triforce android-arm64 | NDK, CMake, Gradle | **Measured** Banana ~26–30 fps Kokiri (Adreno 840, report 06). *Corrected (3 Dec 2026):* the wiki's figure; the game note's one test gave 22–25.6 fps | Mostly GPL-3.0 | **Adopt** for console-derived games |
| 7 | Newer ideas | Gamescope on Android, X++ (Ludashi 5.0), DXVK 3.2 present timing; desktop Wine Wayland driver | A direct-ANativeWindow Wine driver | — | None on Android | Very high | **Reject for now**; two projects are already solving presentation |

**Recommended combination:** 1 + 4 + 6, with 2 reduced to content-pack CI and 3 used as an A/B test bed.

### 2.2 F7RK component map

```
F7RK
├─ route/        classifier + selector (PE/ELF/APK machine, API, AVX need) → manifest@2
├─ packs/        CI: ARM64X DXVK 3.2, VKD3D-Proton 3.1, FEX 2611.x (+cache on) as .wcp
├─ gn-patches/   GameNative PRs B0, B1, B3–B7
├─ pace/         ADPF hint + thermal-headroom cap (Kotlin, inside the GameNative patch)
├─ bench/        adb harness: probe/deploy/run/sample/collect/report
├─ nfl/          image + texture placement helper for Dolphin (no game data)
└─ watch/        release watcher (GameNative, proton-wine, FEX, Banners-Turnip, Banana, Triforce, Dolphin, Reborn)
```

---

## 3. Build specifications

**B0 — Android 17 / One UI 9 start-up verification (new, top priority)**
- Upstream: GameNative (GPL-3.0), PR #2520 and gamescope PR #3.
- Work: on F966U1UESECZK2, confirm app start and game launch on each driver path (Wrapper/Turnip, System, Vortek). If Vortek crashes, rebuild `libvortekrenderer.so`'s adrenotools copy as #2520 did (NDK 27.3, API 26, 16 KB pages), or hide Vortek on Android 17.
- Test: 20 cold launches per driver path; `adb logcat -b crash` for SIGILL.
- Gain: decides whether anything works at all (**unverified** on device). Effort 0.5–2 days. Risk low.

**B1 — PE-machine-aware DLL provisioning + "pure ARM64" preset (keep)**
- Upstream: GameNative container setup; replaces per-game workarounds #2132 / #2157.
- Design: read the PE `Machine` field (0x8664 x64, 0xAA64 ARM64, ARM64X via hybrid metadata). x64 games get the x64/ARM64EC DXVK/VKD3D set; ARM64 PEs get the ARM64X set and skip FEX.
- Test: one x64 game, one self-built ARM64 D3D11 sample, one ARM64X DLL; check `WINEDEBUG=+loaddll`.
- Gain: makes report 05's rank-2 path usable without hacks; speed gain **estimate**. Effort 3–5 days. Risk medium (ARM64X loader edge cases; DroidDeck-Proton 11-12.2 needed a winebuild import-thunk fix).

**B2 — Content-pack CI (keep; replaces "own Proton")**
- Upstream: DXVK 3.2 (zlib), VKD3D-Proton 3.1 (LGPL-2.1), FEX 2611.1 (MIT).
- Design: GitHub Actions + llvm-mingw; build DXVK/VKD3D-Proton as x86_64, arm64ec and ARM64X, plus FEX ARM64EC/WoW64 DLLs; package as GameNative `.wcp`; record SHA-256; never bundle game data. References: Hadron scripts, MetalVulkan ARM64X packaging.
- Test: CI smoke test under Wine on an ARM64 Linux runner, then B9 on the phone.
- Gain: DXVK 3.2 present-timing needs VSync plus gamescope WSI or Wayland Proton (Linuxiac), so **no gain** for the VSync-off GTA V setup; a VSync-on gamescope-WSI path on Adreno is **unverified**. Effort 1 week. Risk medium.

**B3 — FEX disk code cache: enable, warm up, measure (keep)**
- Upstream: FEX (MIT), `FEX_DISKCACHE=1`.
- Design: per-game toggle that writes the FEX config; warm-up mode runs the benchmark scene twice. FEX already removes old caches on update and caps them at 1 GB (FEX-2611 notes); the 2611.1 format bump invalidates old caches, so rerun warm-up after each FEX update.
- Test: GTA V time-to-menu and first-5-minute 1% lows, cold vs warm, 5 runs each.
- Gain: shorter loads, fewer stalls (**estimate**; unmeasured for GTA V anywhere). Effort 3 days. Risk low.

**B4 — ADPF performance hints + thermal-headroom adaptive cap (keep)**
- Upstream: GameNative (Kotlin service) + gamescope limiter.
- Design: a PerformanceHintManager session for the game's render/main threads (same app UID; **unverified** for Wine threads), reporting real frame durations. Poll `PowerManager.getThermalHeadroom()` every 2 s: below 0.7 keep the user cap (e.g. 45); above 0.85 step to 40, then 30.
- Test: 30-minute GTA V run, frame-time variance and skin temperature vs fixed GPU floor.
- Gain: steadier sustained fps (**estimate**). Effort 1–2 weeks. Risk medium (GOS may override).

**B5 — Launcher-aware core pinning (keep, narrowed)**
- Design: export `WINE_CPU_TOPOLOGY` and affinity into launcher-spawned processes so Rockstar Launcher children inherit it. Default game threads to performance cores cpu0–5, leave prime cores cpu6–7 unpinned. Confirm the core map from `/sys/devices/system/cpu/cpu*/cpufreq/cpuinfo_max_freq` (inferred in report 03).
- Gain: **unverified** on the 8 Elite. **Measured** on the 8 Gen 2 AYN Thor (tarikbc v0.2.0): pass 4 from 42 to 52 fps (57 with `FEX_TSOENABLED=0`); GPU top clock +22% overall (with TSO off by mistake: chain D1.9); Android parked the heaviest threads on slow cores in 3 of 12 runs. Effort 3 days. Risk low.

**B6 — Sync primitives probe (measurement only)**
- `ls /dev/ntsync` (very likely absent on a phone GKI kernel); esync needs eventfd and a raised `ulimit -n`; fsync needs `futex_waitv`. Keep `WINEESYNC=1`; build nothing unless ntsync appears. Effort 1 hour.

**B7 — Presentation and latency (measure, don't build)**
- Compare gamescope (default since 1.4.0) against the X-server path. Input-to-photon latency with a 240 fps camera; pacing on the 120 Hz panel with caps of 40 or 60. The 30 fps "VSync Half" lock remains the trap. Effort 2 days.

**B8 — Mesh-shader lowering as a shared Vulkan layer (drop for now)**
- Banners-Turnip already carries compute-based mesh emulation (forces sysmem); airidosas252 has an AQE-gated native path; Banana and Anka lower on the runner side. A layer would be a third implementation without the GMEM advantage. A 25 Nov 2026 issue on StevenMXZ/Adreno-Tools-Drivers claims the A830 shares a native mesh path with 8 Elite Gen 5: **unverified**, redirected to Mesa. Instead help upstream Turnip's emulation and keep runner-side lowering.

**B9 — Benchmark harness `f7bench` (keep)**
- adb-only: probe (`getprop`, `uname -r`, `getconf PAGE_SIZE`, GPU driver string from `dumpsys SurfaceFlinger`, `/proc/sys/vm/max_map_count`, `dumpsys thermalservice`), deploy, run, sample (GameNative HUD log or gamescope stats; temperatures every 1 s), collect, report. Output CSV + manifest@2 record. Effort 1 week.

**B10 — 12 GB memory profile (keep, from report 07)**
- Runner-side arena allocator against `vm.max_map_count` (65,530); close background apps; cap texture quality. GTA V Legacy at 720p fits in 12 GB (**estimate**); Switch 2 runners at ~9–10 GB resident are at the edge on 12 GB (report 06).

**B11 — android-arm64 target for Triforce (keep as the long-term bet)**
- Upstream: Triforce (GPL-3.0-or-later, its own Forgejo).
- Design (Recompia pattern): lifted C from `nx2/lift.py` is architecture-neutral → compile with NDK clang for aarch64; port `host/` (file, thread, audio, input) to Android (AAudio, GameActivity input); `gpu/vk/` needs a mesh path on the A830 (Turnip emulation or Banana-style runner fallback). The build needs ~60 GB, so build on a PC "prepare farm" from the user's own copy; never share output.
- Beats x64-under-FEX by avoiding ARM64 → x86-64 → ARM64 double translation and AVX2 assumptions. Banana comes first because it already plays the game. Effort 2–4 months. Risk high.

**B12 — NFL Street Reborn helpers (revised)**
- Keep: a helper that verifies the patched GN7E69 image hash against what the user's own PC produced and places `Load/Textures/GN7E69` in Dolphin's user folder.
- Drop: running Reborn's Windows launcher under Wine on the phone to patch the image (self-updates, downloads content, expects its own Dolphin fork; the PC does it in minutes).
- Drop: an Android build of Reborn's fork (source unpublished). TheMac3/NFLStreet-dolphin (Dolphin 2512 base, ENet lockstep moving to rollback, Windows x64 CI only) belongs to NFLStreetRemastered; an Android build would not reach Reborn's service and should wait for its author's consent.
- Online on Android: Dolphin NetPlay between two 2609 instances with identical patched images may work for private matches (**unverified**); it does not interoperate with Reborn's launcher-based online.

**B13 — Release watcher / classifier / selector (keep)**
- Feeds: GameNative, GameNative/proton-wine, FEX tags, Banners-Turnip, Banana Forgejo, Triforce, Dolphin, nflstreetreborn.com blog. Pin by SHA-256; alert on signing-key changes (Banana on 30 Nov is the template case). Effort 3–4 days.

---

## 4. Per-game answers (SM-F966U1, 12 GB and 16 GB)

### 4.1 GTA V (Legacy, story mode)

1. **Best today:**
   - GameNative 1.4.1, bionic container, Proton 11 ARM64EC (rebuild 12 or 11.0-3), FEX 2611.x INTERMEDIATE with TSO on, DXVK 3.1.1 (bundled) or 2.4.1 gplasync.
   - Drivers: Turnip Gen8 V38 via Wrapper → pinned Banners-Turnip A8xx (after 20 Nov) → System. Avoid Vortek on Android 17 until B0 passes.
   - In game: 1280×720 borderless, VSync **off**, cap 40 in gamescope's limiter (even divisor of 120 Hz), `WINEESYNC=1`, `-nobattleye`.
   - Phone: GPU floor 8/8 where offered; bypass charging (Samsung: ≥ 20% battery, 25 W PPS charger).
   - Prefer an Epic copy if Rockstar activation of a Steam copy fails. Same settings on 12 GB and 16 GB; on 12 GB close background apps first.
2. **With F7RK builds:** B3 + B4 should lift 1% lows and hold 30–40 fps longer (**estimate**). Reference points: AYN Thor 59.5 fps prologue (**measured**, fan-cooled 8 Gen 2); Y700 Gen 4 "just above 40" at 720p Normal (secondhand). A hot, passively cooled Fold 7 should land below both (**estimate**).
3. **Enhanced:** still experimental under VKD3D-Proton on A8xx; stay on Legacy.
4. **Fallback:** stream from your PC (Steam Link / Moonlight) — also the only way to play GTA Online.
5. **Ignore** "GTA 5 Android port" download sites: unverifiable, and any port file not from your own copy is off-limits.

### 4.2 Ocarina of Time — Switch 2 remake

1. **Best today:** Banana Native on the Qualcomm system driver (~26–30 fps Kokiri, **measured** on Adreno 840; Galaxy S25 logs 30–48 fps medians; *corrected (3 Dec 2026):* the 26–30 is the wiki's figure, and the game note's one test gave 22–25.6 fps). Back up saves before moving past v0.3.54 (last old-key build). 12 GB: 30 fps cap, close everything else. Anka Native on Turnip (12.7–16.2 fps on A830) is the backup.
2. **With builds:** B10 plus report 07's exported-alias memory port for Anka. Long term, B11 could beat the runners (**estimate**, unproven).
3. **Windows x64 recompile under FEX (measure-first, don't ship):** build Hookshot/Triforce for Windows x64 on the PC from your own copy; import as a GameNative custom game (native Vulkan 1.3); needs Turnip A8xx with mesh emulation. Measure time-to-title, Kokiri fps, RSS and crashes over 3 × 10 min. Kill criteria: < 15 fps or > 11 GB resident. Expect it to lose to Banana (**estimate**).
4. **N64 "OoT: Recompiled" v0.6.2:** Windows x64, RT64 on D3D12; GameNative custom-game test possible but **unverified**. Ship of Harkinian on Android is the proven native route.
5. **Not this game:** Ocarina ReTuned ships an Android ARM64 APK but recompiles the 3DS *Ocarina of Time 3D*.
6. **Fallback:** stream a PC recompile from your PC.

### 4.3 NFL Street Reborn

1. **Offline:** patch on the PC with the Reborn launcher, copy the patched US GN7E69 image and `Load/Textures/GN7E69` to the phone, run official Dolphin for Android 2609b+ with texture replacement on. 3.0 on Android is unconfirmed: test it. Identical on 12 GB and 16 GB.
2. **With builds:** B12 helper only; Dolphin on the 8 Elite isn't the bottleneck (**estimate**).
3. **Online:** PC only (launcher + fork); on the phone, stream from the PC.

---

## 5. Roadmap

| When | Item | Effort | Depends on | Upstream to |
|---|---|---|---|---|
| This week | B0 Android 17 verification; B6 probe; B9 v0 (probe only); record firmware, page size, driver string | 2–3 days | — | GameNative issue/PR |
| This week | Back up Banana saves; pin v0.3.54 hash; test Reborn 3.0 in Android Dolphin | 0.5 day | — | — |
| This month | B3 FEX cache; B5 pinning; B7 gamescope vs X; B13 watcher | 2 weeks | B9 | GameNative, FEX docs |
| This month | B2 pack CI (DXVK 3.2 ARM64X, VKD3D-Proton 3.1, FEX 2611.1) | 1 week | — | GameNative manifest |
| This quarter | B1 PE-aware provisioning + pure-ARM64 preset; B4 ADPF/thermal pacing | 3–4 weeks | B2, B9 | GameNative |
| This quarter | B10 memory work in Banana/Anka; B11 Triforce android-arm64 spike (`host/` only) | 1–2 months | Triforce maintainers' interest | Triforce, Banana |

## 6. Measurement plan (no root)

| Question | Method | Settles |
|---|---|---|
| Firmware, kernel, page size | `adb shell getprop ro.build.display.id`; `uname -r`; `getconf PAGE_SIZE` | 16 KB relevance for Box64/Wine |
| Stock GPU driver | `adb shell dumpsys SurfaceFlinger \| grep -i GLES` | Driver order |
| Phantom-process limits | `adb shell device_config get activity_manager max_phantom_processes`; `settings get global settings_enable_monitor_phantom_procs` | Wine child kills |
| Thermals and GOS | `dumpsys thermalservice` each second, Game Booster on vs off | GOS throttling |
| FEX cache | B3 protocol | Cache value |
| FEX vs Box64 on 8 Elite | Same GTA V benchmark pass, 5 runs each, fixed 45 °C start | Translator choice |
| Map count / LMK | `cat /proc/sys/vm/max_map_count`; `dumpsys meminfo` during Banana | 12 GB viability |

## 7. Corrections to reports 01–07

| Earlier claim | Report | Now | Source (date) |
|---|---|---|---|
| Firmware trackers merely list Android 17 builds | 07 | Stable One UI 9 is out for SM-F966U1 (F966U1UEUCCZIH); latest security build F966U1UESECZK2, 7 Nov 2026; One UI 9.5 beta since 18 Nov | samdb; SamMobile; Wikipedia |
| Vortek is a safe last resort | 02, 07 | May crash on Android 17: `libvortekrenderer.so` keeps the old constructor | GameNative PR #2520 |
| GameNative presents through its X server | 01–03 | Gamescope is the default renderer on Adreno since v1.4.0 | GameNative v1.4.0 (5 Nov 2026) |
| Bundled DXVK 3.1.1 is current | 07 | DXVK 3.2 released 26 Nov 2026 | GE-Proton 11-15 notes |
| Reborn's fork source "not found" (search further) | 02–07 | Still unpublished; the public fork TheMac3/NFLStreet-dolphin belongs to NFLStreetRemastered | Fork README (Nov 2026) |
| Dolphin 2609b dated 7 Nov 2026 | 02 | 8 Nov 2026 | Wikipedia |
| Box64 0.4.5/0.4.6 status unclear | baseline | 0.4.4 released 2 Aug 2026; 0.4.5-1 is a tagged preview; 0.4.6 not out | box86.org |
| Hookshot is the main Switch 2 Ocarina project | 05–06 | Triforce (built off Hookshot, merged with NX2navi) is consolidating; Ocarina Recomp paused at v0.3.4 | ocarinarecomp.wiki |

## 8. Risk register

| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| Android 17 breaks container start | Medium | High | B0 first; note the One UI build |
| Banana new-key build untrusted or abandoned | Medium | High | Pin the old build, back up saves, watcher alerts |
| Turnip daily builds regress | High | Medium | Pin by SHA-256; keep System fallback |
| ADPF ignored or overridden by GOS | Medium | Medium | Measure; fall back to fixed cap |
| Triforce rejects an Android target | Medium | Medium | Keep an out-of-tree GPL port |
| Rockstar launcher change breaks Wine | Medium | High | Stream from the PC |

## 9. Legal and hygiene notes

Own every game. Never redistribute or commit game images, ROMs, recompiled or lifted code, packs, shader caches or FEX caches. Use no keys, firmware or proprietary driver blobs of unclear origin (including the GameHub-extracted Qualcomm drivers). GameNative patches are GPL-3.0, Dolphin forks GPL-2.0-or-later, Triforce GPL-3.0-or-later: ship corresponding source with any binary. FEX and Box64 are MIT. General information, not legal advice.

## 10. Open questions

- Does GameNative 1.4.1 start cleanly on F966U1UESECZK2, and has PR #2520 shipped in a release? *Corrected 3 Dec 2026 ([report 13, firmware and Android](13-fold7-firmware-and-android/01-firmware.md), section 1.7; [STATE.md](STATE.md), "The phone"; [GameNative 01](gamenative/01-builds-and-versions.md), sections 1 and 3):* answered. The phone is not on that build. F966U1UESECZK2 (One UI 9, Android 17) is the newest SM-F966U1 security build, released on 17 Nov 2026 by Samsung's update page, not 7 Nov; the owner's phone is on F966U1UES5AYJ3 (One UI 8.0, Android 16; `f7 doctor`, 2 Dec) **[F7]**, and GameNative 1.4.1 runs there (GTA V's container, 1 Dec; [`kit/gamenative/README.md`](../kit/gamenative/README.md)) **[F7]**. PR #2520 is in no release yet: only in the v1.4.2-prerelease, tagged on 2 Dec at `645da3f` (on 3 Dec the tag moved to `f674209`, which has it too). The newest release, v1.4.1, lacks it (GameNative's tags and history, read 3 Dec) **[doc]**.
- Does the Fold 7 kernel use 4 KB or 16 KB pages, and which kernel version does it run? *Corrected 3 Dec 2026 ([report 13, firmware and Android](13-fold7-firmware-and-android/06-open-questions-answered.md), answer 3):* answered from the firmware: 6.6.57-android15-8 with 4 KB pages on One UI 8.0 (another Fold 7 reports a 4,096-byte page size); One UI 8.5 and 9 keep the branch and the page size. Still to read on the owner's phone: `adb shell uname -r` and `adb shell getconf PAGE_SIZE`.
- Can a VSync-on gamescope-WSI path on Turnip A8xx or the stock driver meet DXVK 3.2's present-timing conditions?
- Is GameNative's FEX build "2611-gn-7" or "-gn-8"? *Corrected 3 Dec 2026 (GameNative's `DefaultVersion.java` and `manifest.json` at each commit, read 3 Dec; [GameNative 01](gamenative/01-builds-and-versions.md), section 3):* answered. The FEX that new containers get is 2611-gn-7 in v1.4.1, the version on the phone; 2611-gn-9 at `c1dc119`, the base of the F7 build; 2611-gn-13 in the v1.4.2-prerelease. A container keeps the FEX it was made with. gn-8 was never the default: it was in GameNative's component list only from 22 to 26 Nov (#2489 added it, #2518 took it out) **[doc]**.
- Does Reborn 3.0's patched image run in Dolphin 2609b on Android?
- Is the claimed A830 native mesh path real?
- Is FEX 2611's RDPID kernel patch in any Android GKI kernel?

---

## Sources

**Launchers and Wine/Proton**
- [GameNative releases](https://github.com/utkarshdalal/GameNative/releases)
- [GameNative v1.4.0](https://github.com/utkarshdalal/GameNative/releases/tag/v1.4.0)
- [GameNative PR #2520 (Android 17 SIGILL)](https://github.com/utkarshdalal/GameNative/pull/2520)
- [GameNative/gamescope PR #3](https://github.com/GameNative/gamescope/pull/3)
- [GameNative/proton-wine releases](https://github.com/GameNative/proton-wine/releases)
- [Retro Handhelds: GameNative 1.4 pre-release](https://retrohandhelds.gg/gamenative-drops-their-1-4-pre-release-with-some-more-focused-updates/)
- [Tech Insider: Winlator vs GameNative vs GameHub (2026)](https://tech-insider.org/winlator-vs-gamenative-vs-gamehub-2026/)
- [Winlator Ludashi v5.0](https://github.com/StevenMXZ/Winlator-Ludashi/releases/tag/v5.0)
- [Winlator Ludashi releases](https://github.com/StevenMXZ/Winlator-Ludashi/releases)
- [DroidDeck (TechSpot)](https://www.techspot.com/downloads/7924-droiddeck.html)
- [DroidDeck-Proton 11-14.1](https://github.com/Droid-Deck/DroidDeck-Proton/releases/tag/DroidDeck-Proton-11-14.1)
- [xlulx/DroidDeck-Proton](https://github.com/xlulx/DroidDeck-Proton)
- [Pepelespooder/proton-arm64-nightlies](https://github.com/Pepelespooder/proton-arm64-nightlies/releases)

**CPU translation**
- [FEX-2611 release](https://github.com/FEX-Emu/FEX/releases/tag/FEX-2611)
- [FEX-2611.1 coverage](https://www.linuxcompatible.org/story/fex26111-stable-patch-ships-with-codecache-rework-and-steam-frame-crash-fix)
- [FEX-2611 coverage](https://www.linuxcompatible.org/story/fex2611-release-valvefunded-x86onarm64-emulator-gains-avxneconvert-necesse-fix)
- [The412Banner/Nightlies](https://github.com/The412Banner/Nightlies/releases)
- [Box64: non-4K page-size preview](https://box86.org/2026/08/preview-of-next-box64-improved-non-4k-pagesize-handling/)
- [Box64 SourceForge mirror](https://sourceforge.net/projects/box64.mirror/files/)
- [Wikipedia: Box86](https://en.wikipedia.org/wiki/Box86)

**Drivers**
- [Banners-Turnip v27.0.0-20261130-r2](https://github.com/The412Banner/Banners-Turnip/releases/tag/v27.0.0-20261130-r2)
- [Banners-Turnip v27.0.0-20261128-r3](https://github.com/The412Banner/Banners-Turnip/releases/tag/v27.0.0-20261128-r3)
- [Banners-Turnip v27.0.0-20261127-r3](https://github.com/The412Banner/Banners-Turnip/releases/tag/v27.0.0-20261127-r3)
- [Banners-Turnip v27.0.0-20261104-r3](https://github.com/The412Banner/Banners-Turnip/releases/tag/v27.0.0-20261104-r3)
- [Banners-Turnip PR #7](https://github.com/The412Banner/Banners-Turnip/pull/7)
- [airidosas252/turnip-patches](https://github.com/airidosas252/turnip-patches)
- [Adreno-Tools-Drivers issue #8](https://github.com/StevenMXZ/Adreno-Tools-Drivers/issues/8)

**Phone firmware**
- [samdb: SM-F966U1](https://samdb.org/model/SM-F966U1)
- [Wikipedia: One UI](https://en.wikipedia.org/wiki/One_UI)

**Switch 2 Ocarina and runners**
- [Banana Native repository](https://git.eden-emu.dev/moceure/BananaNative)
- [Banana Native releases](https://git.eden-emu.dev/moceure/BananaNative/releases)
- [Banana Native wiki: Updates](https://git.eden-emu.dev/moceure/BananaNative/wiki/Updates)
- [Ocarina Recomp wiki](https://ocarinarecomp.wiki/)
- [Ocarina Recomp wiki: downloads](https://ocarinarecomp.wiki/download/)
- [Ocarina Recomp wiki: Triforce](https://ocarinarecomp.wiki/triforce/)
- [Ocarina Recomp wiki: Hookshot](https://ocarinarecomp.wiki/hookshot/)
- [Ocarina Recomp wiki: Ocarina ReTuned](https://ocarinarecomp.wiki/ocarina-retuned/)
- [Triforce wiki](https://triforcerecomp.wiki/)
- [Longshot](https://github.com/longshot-hookshot/Longshot-Ocarina-Recomp)
- [Recompia releases](https://github.com/Dittobyte/Recompia/releases)
- [OTPR26/Ocarina-ReTuned](https://github.com/OTPR26/Ocarina-ReTuned)

**Dolphin and NFL Street Reborn**
- [Dolphin downloads](https://dolphin-emu.org/download/)
- [Wikipedia: Dolphin](https://en.wikipedia.org/wiki/Dolphin_(emulator))

**GTA V performance context**
- [Tom's Hardware: PC games on a Snapdragon 8 Elite Android device](https://www.tomshardware.com/video-games/pc-gaming/youtuber-successfully-runs-several-pc-games-on-snapdragon-8-elite-android-device-with-16gb-ram-the-witcher-3-spider-man-miles-morales-and-cyberpunk-2077-playable-at-720p)
