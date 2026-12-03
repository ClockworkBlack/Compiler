# 02 · The engines

> Part of the [design-patterns study](README.md) in [report 13](../README.md). Read its status box first: where this file and [STATE.md](../../STATE.md) disagree, STATE.md wins. Each game's status on the owner's phone is in STATE.md, "Each game".

## GameNative (Winlator lineage)

- **Architecture:** Wine/Proton arm64ec + FEX/Box64 + DXVK/VKD3D-Proton inside a container, with Steam/Epic/GOG/Amazon stores. 1.4.0 (5 Nov 2026) made Gamescope "the default renderer for Adreno", which the notes flag as a "potential breaking change" [doc, via tech-insider].
- **Versions:**
  - 1.4.1 (preview): Optimize presets Balanced / Quality / Performance / Power and heat / Potato / Off, plus "shared shader and FEX caching" [doc, Android Authority].
  - 1.4.2 prerelease: version bumped on 2 Dec 2026 (#2553) [doc].
- **Launch:** `am start -n app.gamenative/.MainActivity -a app.gamenative.LAUNCH_GAME --es game_source STEAM --ei app_id <id>`. PR #2365 makes cold offline launches keep the saved executable [doc].
- **Thermal and telemetry:**
  - Quick Menu › **Power Control** caps CPU/GPU clocks "on supported devices". (*Repository note:* on a Fold 7 it starts switched off, and pinning and per-cluster tuning are unavailable on Samsung phones; [FPS 04](../../fps/04-gta-v-in-gamenative.md).)
  - The Performance HUD can show **Limiting factor** (CPU, GPU or heat).
  - The game menu has **Export last run metrics** [doc, FAQ].
  - Optimize now records `gpu_busy_p95`, `fps_p10`, frame-time p50/p99, `refresh_hz`, `fps_ceiling_reason` and GPU work per frame (PR #2385), and gives a verdict after about three minutes (PR #2480) [doc].
- **Measured:** PR #2385 (utkarshdalal) says: "Between runs, fps also moved about 15 % with thermal GPU clock swings (660-940 MHz)". It defines `gpu_work_per_frame` as GPU busy (0–1) × mean GPU clock in MHz / mean fps [other, device not named in the PR].
- **LSFG:** set per game in container settings. The app is downloaded through the user's Steam account; 2×/3×/4× [doc, Tom's Hardware].
- **The owner's patches:** 120 Hz-divisor caps with a 0.80 headroom step, the Samsung Performance SDK library declaration, and FEX code-data upload off. Upstream Optimize overlaps with the cap logic. Keep F7's deterministic cap, and treat Optimize as an advisor [inferred]. (*Repository note:* the SDK declaration matters at most for the Play build; see the status box.)

## Winlator forks, GameHub

- Winlator 11.2 (19 Aug 2026) was still marked Latest on 13 Nov 2026 [report, tech-insider].
- GameHub Lite launch: `-n gamehub.lite/com.xj.landscape.launcher.ui.gamedetail.GameDetailActivity -a gamehub.lite.LAUNCH_GAME --es steamAppId "<id>" --ez autoStartGame true` [doc, issue #9].
- Ludashi, Bionic and Bannerlator were not researched in this pass [lead]. None adds a capability that GameNative F7 lacks for GTA V [inferred].

## Banana Native (and family)

- **Banana Native:** see [01](01-design-patterns.md).
  - Requirements: Android 13+. Per a README mirror (Shigarui), it needs a Snapdragon phone (Adreno GPU) with 12–16 GB of RAM and was tested only on a Snapdragon 8 Elite Gen 5 (Adreno 840) with 16 GB. 16 GB is needed for Mario Kart World [doc].
  - Logs: ⋯ › Share log. Hokkaido documents the embedded copy's logs as "the game's newest log in Android/data/dev.lichii.android/files/logs/" [doc]. The standalone app's package-relative path is analogous [inferred].
- **Hokkaido:** a fork of zortos293/Lichii.
  - It "continues the work of yuzu, Sudachi, Eden, Eglantine and Lichii" (GPL lineage).
  - It is tested on Exynos 2600 / 2400 under Android 17 One UI with a custom RADV driver [doc].
  - 0.7.0 embedded Banana Native v0.3.41; 0.7.1 embedded v0.3.45. "One game at a time". The APK is "about 100 MB" [doc].
  - Tools: `tools/android/sync_bananative.sh <checkout> <tag> <apk> <url>`, and `tools/android/build_bananative_native.sh`, which "builds Banana Native's game hosts from source" [doc].
  - Its Ocarina setup targets the S26: "mesh draws through compute, Hold 60 fps" [doc]. It has **no Adreno 830 results**, so it is not a route for the Fold 7 [inferred].
- **loopnull3 fork:** three engines (an emulator, LoopNative, and LoopNative Pack = Banana Native with its changes) [doc]. Not a route.
- **Peanuts Native (igawa6):** Switch 1, a fork of Banana Native.
  - Package `dev.nxnative.android.peanuts`. Launch activity `.Launch` with string extra `game` (documented in `android/FRONTENDS.md`) [doc].
  - v0.1.10 reportedly brings the total to 153 titles [report, aggregator].
  - **It needs your own prod.keys and firmware**, unlike Banana Native [doc].
  - A downstream fork says "Peanuts Native is no longer synced from Banana Native" (2 Dec 2026) [doc].
- **Anka Native:** no public source found in this pass [lead]. (*Repository note:* reports 06 and 07 cite EddizEge/AnkaNative.)

## Dolphin for Android

- **Version:** 2609b ("Second hotfix for 2609"), reportedly 7 Nov 2026; 2609a was 7 Oct 2026 [report, third-party dating]. Dev build 2609-332 [doc]. (*Repository note:* report 08 dates 2609b to 8 Nov 2026.)
- **Launch (ES-DE's shipped rule):**
  - Component `org.dolphinemu.dolphinemu/.ui.main.TvMainActivity`, `%ACTION%=android.intent.action.MAIN`, `%CATEGORY%=android.intent.category.LEANBACK_LAUNCHER`, `%EXTRA_AutoStartFile%=%ROMSAF%` (a `content://com.android.externalstorage.documents/...` URI) [doc].
  - The adb equivalent: `am start -n org.dolphinemu.dolphinemu/.ui.main.TvMainActivity -a android.intent.action.MAIN -c android.intent.category.LEANBACK_LAUNCHER --es AutoStartFile "<content URI>"` [inferred].
- **Config:**
  - The user directory is `Android/data/org.dolphinemu.dolphinemu/files`. Dolphin's guide says "5.0-15348 and newer comply with Google's scoped storage policy" [doc].
  - Per-game INI in `GameSettings/<GameID>.ini` [report].
  - Logs probably in `Logs/dolphin.log` [lead].
  - Without root, use Settings › Config › User Data › Import/Export [report].
- **NFL Street Reborn:** a GameCube mod. Its INI should key on the mod's game ID, which may differ from retail NFL Street 2 [inferred]. Check the ID in the game's Properties before writing a profile.

## Native ports

| Port | Android status (Dec 2026) | Label |
|---|---|---|
| Ship of Harkinian | Upstream 9.3.0 "Dewey Alpha", 5 Oct 2026. Lists Android among its platforms | [doc, Wikipedia] |
| SoH (linkzenic Shipwright-Ports) | v9.3.1-ports.2, 30 Oct 2026; Android 7+, GLES 3.0; install over the old build to keep data. This is the build `kit/manifests/soh-oot-n64.json` already uses | [doc] |
| SoH (Dualkinian, dual-screen) | duo-0.7.1; "written nearly entirely by Claude Code" | [doc] |
| 2 Ship 2 Harkinian (Waterdish Android) | v1.1.2P1, 14 Jun 2025 | [report] |
| Zelda64Recomp / OoT: Recompiled on Android | An "early beta Android fork" claimed by an AI-generated social post only. (*Repository note:* the kit already tracks linkzenic/Zelda64Recomp-Android as Majora's Mask's native port; OoT: Recompiled is a Windows-only N64 project, per report 05) | [lead] |
| Starship, SpaghettiKart | Not checked in this pass | [lead] |

RT64 on Adreno 830 was not verified in this pass [lead]. SoH on Android uses OpenGL ES (libultraship's `gfx_opengl.cpp` needed a highp fix in one fork), so RT64/Vulkan behaviour does not apply to the SoH route [doc].

## Streaming

Moonlight, Apollo and Steam Link were not re-researched. They remain the last resort, and the shell only needs `am start` for them [lead].
