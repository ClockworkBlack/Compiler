# Report 05: A Long-Term, Day-One System for Running New Recompilations on the Galaxy Z Fold 7

> **Status on 2 December 2026.** [STATE.md](STATE.md) has what is true now; where it and this report disagree, STATE.md wins. Later work overturned these claims made here (each is marked where it stands):
> - Jet Force Gemini's Android pull request leaves "about 560 lines" of game-specific change (corrected 3 December 2026: about 560 of its 6,900 lines are the game's own; about 640 are not broken down)
> - Valve's ARM64 Proton 11 ships DXVK and vkd3d-proton as ARM64EC (corrected 3 December 2026, section 4a: since July and August 2026 it builds both as ARM64X; only dxvk-nvapi stays ARM64EC)
> - GameNative's drivers are "Turnip Gen8 V38, Banners A8xx builds, or the Qualcomm wrapper" (corrected 3 December 2026, section 5: its default is Turnip Gen8 V30; an imported Turnip is a Banners-AIO of 24 Nov 2026 or later, not Banners' A8xx)
> - OoT: Recompiled's Windows ARM64 self-build is "blocked" (corrected 3 December 2026, section 6.2: possible but manual, as section 6.5 says)
> - "Try Turnip Gen8 V38 first, then the Qualcomm wrapper" (corrected 3 December 2026, section 6.5 step 5: start on Turnip Gen8 V30; other drivers only after their own probe; not the phone's own driver for Direct3D 12)

> Research report compiled on November 30, 2026, as a follow-up to [report 01](01-windows-pc-games-on-galaxy-z-fold-7.md), [report 02](02-cutting-edge-fixes-build-vs-use-roadmap.md), [report 03](03-running-recompiled-ports-and-open-questions.md) and [report 04](04-native-arm64-builds-vs-avx-translation.md). It corrects report 04's verdict that Windows ARM64 builds in Wine were "not viable" (a fix landed on November 9, 2026), and it clarifies what the "Ocarina of Time recompile" actually is. Lightly edited for this repository: long quotations were shortened or paraphrased, first-person phrasing was removed, and the source list was appended at the end. Mirrors, third-party download and launcher pages, unvetted forks and low-quality secondary sites were left out of that list. Measured facts are kept apart from inference and estimates. General information, not legal advice.

> **Corrections applied on November 30, 2026.** [report 06](06-switch-2-games-natively-alongside-windows-stack.md) and [report 07](07-closing-open-challenges-banana-anka.md) found several items here wrong or out of date. They are fixed in place below, and each fix is marked "Corrected". The main changes:
> - Hookshot's latest version is v3.0.1 (21 Nov 2026), not v2.3.2, and it has a GitHub mirror again.
> - Banana Native is at v0.3.54 (28 Nov 2026) and changed lead maintainer and signing key on 30 Nov 2026. For Ocarina it now recommends Qualcomm's system driver. Its wiki gives about 26–30 fps in Kokiri Forest and calls Turnip 1.5–2× slower there; the one test in its game note gave 22–25.6 against 18 fps on an Adreno 840 (checked 3 December 2026).
> - The "25–30 fps" press figure was frame-generated from a base of about 15 fps.
> - Anka Native's repository is EddizEge/AnkaNative. The link previously listed here was a look-alike copy and has been removed.
> - GameNative's default for new containers is now Proton 11.0-2 rebuild 12 with FEX 2611-gn-7.
> - The Fold 7 may now be on Android 17 / One UI 9, so check the Android version and GPU driver on the phone first.

**Bottom line:** No single path runs every new recompile on the Fold 7 on day one. The most reliable long-term system is a tool that sorts each new release by the build it ships and sends it down a fixed ladder. A native APK comes first, whether a community fork or one built by our own shared Android host. Next comes a self-built Windows ARM64 binary in GameNative's Proton 11 ARM64 Wine, which a November 2026 fix has just made workable. The Windows x64 release under FEX is the universal day-one fallback. The "Ocarina of Time recompile" in question exists, but it is not Zelda 64: Recompiled. The N64 static recompilation is **OoT: Recompiled** by Jonathan Barnes, v0.6.2 (22 Nov 2026), a Windows-only Direct3D 12 build with no Android version. Separately, a wave of recompilations of the **Switch 2 remake** (Hookshot, Longshot, NX2navi/Triforce) target x86-64 PCs. Only experimental ARM64-native runners (Anka Native, Banana Native, OoT Native) run that remake on Android today, at about 12–30 fps.

## TL;DR

- **Standardize on a "classify, then route" tool, not on one runtime.** Run native APKs first. Use the Windows x64 build under GameNative/FEX as the guaranteed day-one fallback. Put engineering into two lanes: a shared Android host for N64Recomp/RT64 ports, and a CI lane that cross-compiles Windows ARM64 PE builds for GameNative. In Jet Force Gemini's Android PR (#35), "the game's own code and asset changes are about 560 lines" out of 6,900, and 5,700 of those 6,900 are SDL 2.32.10's unmodified Java glue.
- **Report 04's "Windows ARM64 PE in Wine is not viable" verdict is out of date.** The crash in Winlator-Ludashi #632 was traced to Wine's position-dependent ARM64 syscall thunks. GameNative/proton-wine PR #122, merged 9 Nov 2026, fixes it, and native ARM64 WoW then reached 60 fps on a Galaxy Z Fold 8. Native ARM64 PE now works when it gets pure-ARM64 or ARM64X DXVK/vkd3d-proton DLLs. Almost no recompiles *ship* Windows ARM64 builds, though, so this lane only pays off if we build them ourselves.
- **OoT on the Fold 7 today:** OoT: Recompiled (N64, v0.6.2) can only be tried as a Windows x64 custom game in GameNative with VKD3D-Proton (unverified). Ship of Harkinian on Android (linkzenic/Shipwright-Ports v9.3.1-ports.2) remains the proven native way to play N64 OoT (*3 Dec 2026:* the release exists, dated 30 Oct 2026; no device or frame rate is published for it). The Switch 2 remake runs natively only through experimental Android runners, at 12.7–16.2 fps measured on an Adreno 830 by Anka Native. Its x86-64 PC recompiles need Vulkan 1.3 mesh shaders, AVX2 (for the Linux AppImage), 16 GB of RAM and about 60 GB of build space, so they are not a sensible FEX target.

---

## 1. Bottom line: the recommended ladder

| Rank | Path | Use it when | One-line reason |
|---|---|---|---|
| 1 | **Native Android APK** (community fork, or self-built with our shared host) | An APK exists, or the project uses N64Recomp/RT64, libultraship or ReXGlue | Best performance and phone integration (touch, SAF, lifecycle, in-app Turnip). Proven by linkzenic, SansNope, JFG, Lamborghini and AeroGauge ports |
| 2 | **Self-built Windows ARM64 PE in GameNative Proton 11 ARM64** | Source is public but no APK exists; we cross-compile in CI and build locally against the user's ROM | Native ARM64 code with no game-specific porting. Unblocked by proton-wine PR #122 (9 Nov 2026). Needs ARM64/ARM64X graphics DLLs |
| 3 | **Shipped Windows x64 build in GameNative (FEX 2611)** | Always available on day one: almost every recompile ships Windows x64 | Zero build effort. Costs CPU translation overhead, which N64-class recompiles can afford |
| 4 | **Linux ARM64 build** (Termux:X11 + Turnip today; a purpose-built glibc runner later) | A release ships Linux ARM64 and the paths above fail | Common upstream artifact, but the on-device runtime is still the weakest link |
| 5 | **PC streaming (Moonlight/Sunshine)** | Switch 2-class recompiles, or anything needing mesh shaders or 16 GB+ | Always works if a PC is available. Not on-device |

**What to build first:** (1) the release watcher and asset classifier, (2) automation for GameNative custom-game import, which covers rank 3 for everything, (3) the N64Recomp shared Android host, (4) the Windows ARM64 CI lane.

**How the OoT recompile runs on the Fold 7 today:**

- **OoT: Recompiled (N64, JonB-Dev), v0.6.2:** Windows x64 only, Direct3D 12, SSE4.1, NTSC-U 1.0 ROM. On the Fold 7 the only route is rank 3, importing the portable build as a GameNative custom game with VKD3D-Proton. **Unverified:** nobody has reported running it under FEX. There is no APK or ARM64 build, and the GitHub repo holds one commit.
- **Ship of Harkinian (N64 OoT decomp port):** linkzenic/Shipwright-Ports v9.3.1-ports.2 (30 Oct 2026) is a native APK and works today (rank 1).
- **Switch 2 OoT remake:** the PC recompiles ship Windows x64 and Linux x86-64 only. On Android, the routes are Anka Native 0.3.0 (15 Nov 2026), Banana Native (Ocarina marked "experimental") and OoT Native (P1R4N351/oot-android v0.2.0-beta.2, 21 Nov 2026). All are early and need 12–16 GB of RAM. *Corrected:* [report 06](06-switch-2-games-natively-alongside-windows-stack.md) ranks them for the Fold 7: Banana Native v0.3.54 on the system driver first, Anka Native as the 12 GB fallback.

---

## 2. The Ocarina of Time recompile: what it actually is

### 2.1 The premise, corrected

- **Zelda 64: Recompiled has not shipped Ocarina of Time.** Its README still describes the project as covering Majora's Mask with Ocarina of Time to come, lists Ocarina of Time support under planned features, and says its no-AI policy also covers the Ocarina of Time support in development. The latest Zelda64Recomp release is still v1.2.2 (27 Aug 2025).
- **Two different things have been released, both by third parties:**
  1. N64 static recompilations of the original 1998 game, built on N64Recomp. The most complete is **OoT: Recompiled**.
  2. Static recompilations of the **Switch 2 remake** (released 5 Nov 2026), which translate the remake's ARM64 code to C. Hookshot is the best known; Longshot, NX2navi/Triforce, Ocarina Recomp, HeyListen and Ocarina Reborn are related or forked projects.

The request most likely meant one of these. Both are covered as worked examples, with OoT: Recompiled as the main N64Recomp case.

### 2.2 OoT: Recompiled (N64), the N64Recomp worked example

| Field | Value (as of 30 Nov 2026) |
|---|---|
| Name / author | OoT: Recompiled, Jonathan Barnes (`JonB-Dev/oot-recompiled`) |
| Method | N64Recomp (MIPS→C) + N64ModernRuntime + RT64. Patches written in C, compiled to MIPS and linked ahead of the recompiler output. 13,343 functions translated, 87 replaced by patches (project site) |
| Latest version | **0.6.2, 22 Nov 2026** (site metadata). The GitHub README still gives version 0.3.4, and the repo has a single commit. Releases are hosted off GitHub on the author's own release server |
| Official builds | **Windows x64 only** (signed setup installer and portable archive, Azure Trusted Signing, in-place auto-update). No Windows ARM64, Linux, macOS, Flatpak or Android builds |
| Renderer | RT64 on **Direct3D 12** (Shader Model 6), with ray-traced lighting, frame interpolation up to 240 Hz and widescreen up to 21:9 |
| CPU baseline | x86-64 with SSE4.1 (site and README), matching report 04's finding that RT64/N64ModernRuntime ports need only SSE4.1 |
| User supplies | Their own **NTSC-U 1.0** ROM, SHA-1-checked before any parsing. PAL and later NTSC revisions are planned |
| Build from source | Windows 11, VS 2022 with clang, CMake/Ninja, Python 3.10+, **WSL2 to build the zeldaret/oot decompilation for symbol tables** |
| Mods / texture packs | RT64 `.rtz` texture packs (e.g. OoT Reloaded). Not a Zelda64Recomp-style mod ecosystem |
| Licence | GPL-3.0, inherited from Zelda64Recomp. Dependencies N64Recomp, RT64, RmlUi and lunasvg are MIT |
| Provenance | Author states "An AI assistant wrote much of the recompilation app's code". Release builds contain translated game code, as Zelda64Recomp's do |
| Android | **None.** One unofficial fork, `n64hub/oot-recompiled-web`, builds it into a WebGPU web page through "N64Recomp-browser". It is AI-written and not endorsed by the author |

**Relation to Ship of Harkinian:** SoH (HarbourMasters, 9.3.1, 18 Oct 2026) is a decompilation port built on zeldaret/oot. It takes every NTSC/PAL version and has a mature Android fork. OoT: Recompiled runs the cartridge's own translated code and uses the decomp only for function names and boundaries.

**Other N64 OoT recompiles** (all AI-assisted and early):

- TOoT-R (`Unkn0wnAli4n`), v0.3.7, 20 Nov 2026, Windows and Linux, GPL-3.0
- `AsadSi/ocarina-of-time-recomp`, PAL 1.1, an unofficial fork of Zelda64Recomp
- `leggettc18/oot-recomp`, which "boots, but that's about it"

### 2.3 The Switch 2 remake recompiles

| Project | Latest | Builds | Notes |
|---|---|---|---|
| Hookshot (NotRexed) | *Corrected:* v3.0.1, 21 Nov 2026 (v2.3.2 was superseded by v3.0.0 on 20 Nov) | Windows x64 builder; Linux x86-64 AppImage | GPL-3.0. Left GitHub on 13 Nov 2026 for its own Git host; a GitHub mirror (ItsNotRexed/Hookshot) now lists the releases |
| Longshot (continuation of Hookshot) | v3.2.0 (tracker, checked 30 Nov 2026) | Windows, Linux x86-64 | GPL-3.0-or-later |
| NX2navi → Triforce | v0.12.0, 15 Nov 2026 (NX2navi's last version) | Windows x64; Linux x86-64 AppImage (0.10.1) | Merged into Triforce (GPL-3.0) |
| Ocarina Recomp (sostenesfreitas) | v0.3.4, 11 Nov 2026 | Windows | Standalone builds paused; points users to Hookshot |
| HeyListen | v0.4.4-rc2, 28 Nov 2026 | Windows, Linux | Performance fork of Hookshot |

**Requirements, from Hookshot's README:**

- Program `0400486024DEC000`, update v131072, build `e0f3ccfa`
- Vulkan 1.3 **with mesh shaders**
- **AVX2** for the Linux AppImage
- 16 GB of RAM ("A run uses about 10 GB")
- About 60 GB free during the build, which takes 10–45 minutes

These projects lift the remake's ARM64 code to C and compile it **to x86-64**. Running that output under FEX on an ARM64 phone would translate ARM64 game code into x86 and back again. That is the wrong direction for this hardware.

**Android-native routes for the remake** run the game's own ARM64 code with NVN→Vulkan:

- **Anka Native 0.3.0 (15 Nov 2026):** measured by its author on a POCO F8 Pro (Snapdragon 8 Elite, Adreno 830, 12 GB): **12.7–16.2 fps** at the start, 59.1 ms GPU time per frame. On-device preparation takes more than an hour. *Corrected:* Anka needs a Turnip driver on this chip, because the Adreno 830's stock driver lacks `VK_EXT_map_memory_placed` ([report 07](07-closing-open-challenges-banana-anka.md), §1).
- **Banana Native:** Ocarina is marked experimental. Android Authority (Nov 2026), citing a community tester, reports 25–30 fps on a Snapdragon 8 Elite phone (POCO F7 Ultra) with custom GPU drivers and frame generation, and says 16 GB of RAM is needed. *Corrected:* that figure was frame-generated from a base of about 15 fps, per 9to5Google ([report 06](06-switch-2-games-natively-alongside-windows-stack.md), §3.3). The current release is v0.3.54 (28 Nov 2026), which recommends Qualcomm's system driver for Ocarina. Banana Native's own OoT wiki page (moceure/BananaNative on git.eden-emu.dev) reports about 30 fps in Kokiri Forest on Qualcomm's driver and about 50 indoors. A lovegame.space news page (Nov 2026) says it holds a steady 30 fps by default, and that the compute fallback for mesh shading in v0.3.12 fixed the foliage, grass and houses.
- **OoT Native (P1R4N351/oot-android v0.2.0-beta.2, 21 Nov 2026):** about 15 fps on a 16 GB AYN Thor (Adreno 740).

The 12 GB Fold 7 should expect memory-pressure closures. Anka Native warns that "Android may close the game after a long session" on 12 GB phones.

---

## 3. The release landscape: what a new recompile ships

### 3.1 Build-artifact survey

**Method and limits:** this survey sampled tracker entries (Recompendium, allrecomps, recomp.gg, recompsoftware, heldgames) and project READMEs. It did not pull every GitHub release via the API, so the shares below are **estimates from a sample**, not a census. The tool's first job (section 6) should be to produce the census automatically.

| Family | Win x64 | Win ARM64 | Linux x64 | Linux ARM64 | macOS ARM64 | Flatpak/AppImage | Official Android |
|---|---|---|---|---|---|---|---|
| N64Recomp / RT64 | ~100% | Uncommon, but rising (e.g. Castlevania 64 v0.5.0) | Most | Common for mature ports (Zelda64Recomp v1.2.2, Starfox 64 Recompiled, Castlevania 64) | Common (Zelda64Recomp, CBFD-Recompiled) | Common | Rare upstream (AeroGauge ships an ARM64 Android build; JFG has an open PR). Most are community forks |
| XenonRecomp / XenosRecomp | ~100% | Rare | Some | Rare (Unleashed ARM64 CI PR #1812 closed unmerged, 28 Nov 2026) | Rare | Some | None upstream; SansNope fork |
| ReXGlue | ~100% (some Windows-only) | Rare (Top Spin 4 v0.3.1 ships "Windows (x64 and ARM)") | Many | **SDK CI builds linux-arm64**; several games ship it (Street Fighter III 3rd Strike OE, Blue Dragon re:Blue) | SDK CI builds mac-arm64 | Some | No official target. Naruto Storm ports ship ARM64 Android builds |
| libultraship decomps | ~100% | Some | ~100% (AppImage) | Some | Yes | AppImage | No official Android. linkzenic forks |
| Switch / Switch 2 recompiles | Most | Rare | 43 of 72 games have Linux builds (heldgames, 23 Nov 2026) | Some ("Linux on ARM" for BotW, Metroid Prime Remastered, Mario Kart World) | Some via nxnative | AppImage | **20 of 72 games have an Android build**, usually because the guest code is already ARM64 |

**Trends (inferred from the sample):**

1. **ARM64 Linux and macOS builds now come from shared SDK CI.** ReXGlue's release matrix lists `win-amd64 linux-amd64 linux-arm64 mac-amd64 mac-arm64`, so every game that adopts the SDK template inherits Linux ARM64. The same matrix has **no Windows ARM64 and no Android**.
2. **Windows ARM64 artifacts are the exception.** Projects that ship them use multi-arch installers (Top Spin 4, Castlevania 64, TheXTech).
3. **Android is moving upstream one project at a time.** The JFG maintainer agreed on 31 Oct 2026 to take Android upstream as an experimental build for version 1.4. Upstream RT64 still lacks Android support: the WCW recomp's planning doc notes that RT64's app window code still hits a `static_assert(false)` on Android.
4. **Switch-era recompiles reach Android fastest.** The guest ISA is already ARM64, and tools such as nx2android, DroidPlay and Anka Native turn a user's dump into an APK.

### 3.2 Upstream Android status of shared components

| Component | Android status (30 Nov 2026) |
|---|---|
| N64ModernRuntime | No upstream Android target found. Android changes live in per-game forks, e.g. `VibinToast/N64ModernRuntime#1` ("Android native library loading and multi-page protect") |
| RT64 / Plume | No upstream Android build found. Forks: `VibinToast/rt64#3` (native window, RGBA8, setPresentWindow), `VibinToast/plume#2` (Adreno-safe descriptor pools), `sp00nznet/rt64#5` (NDK cross-compile from Linux). The Lamborghini recomp carries its own patch series (e.g. PR #355 on present spinning and a gralloc stall) |
| recompui / RmlUi | Works on Android in every fork, which adds handheld layouts and SDL on-screen keyboard hooks |
| N64Recomp template | No Android CI found in the template |
| ReXGlue SDK | Release CI has no Android target. Android ports carry patches, e.g. RE5-Android-Recomp's `rexglue-android.patch` from report 04 |
| XenonRecomp / XenosRecomp / Plume | No upstream Android. Unleashed's ARM64 CI PR closed unmerged |
| libultraship / HarbourMasters | No official Android builds found. Wikipedia's SoH infobox lists Android among platforms, which probably reflects community ports |
| SDL2 / SDL3 | Mature Android backends. The JFG port needed SDL patches so Vulkan windows don't recreate EGL surfaces |

### 3.3 Day-one expectation for a recompile released next month (estimate)

| Artifact on day one | Probability |
|---|---|
| Windows x64 | ~95–100% |
| Linux x64 | ~60–75% |
| Linux ARM64 | ~25–40% (higher for ReXGlue-template games) |
| macOS ARM64 | ~25–40% |
| Windows ARM64 | ~5–15% |
| Official Android APK | ~3–8% for N64/X360. Higher for Switch-era games |
| Source sufficient to build locally | ~85–95% (some ship binaries with stale or partial source; OoT: Recompiled's GitHub repo lags its releases) |

**Conclusion:** plan for "Windows x64 binary plus buildable source" on day one. Everything else is a bonus.

---

## 4. Option-by-option evaluation

### 4a. Windows ARM64 / ARM64EC builds in ARM64EC Wine (deepest analysis)

**What changed since report 04 (measured and merged):**

1. **Root cause of Winlator-Ludashi #632.**
   - The issue was filed on an AYN Odin 3 (Snapdragon 8 Elite, Adreno 830, Android 15) with Ludashi v4.1/Wine 9.0.0 and GameNative Bionic/Wine 11.0.0.
   - Its fatal crash was `pc=0, x16=0` after `LDR x16,[pc,#16]; LDR x16,[x16]; BLR x16`.
   - The explanation comes from `aanze/wow-arm64-armada`. Each ARM64 syscall thunk found Wine's syscall dispatcher (`__wine_syscall_dispatcher`) by reading a pointer stored in ntdll's data section. World of Warcraft's native ARM64 client runs those thunks from a private copy of ntdll, as part of its anti-tamper code. In that copy the pointer is never filled in, so the thunk reads zero and branches to address 0.
2. **Fix merged into GameNative's Wine.** `GameNative/proton-wine` PR #122 was merged on 9 Nov 2026 into `proton_11.0-2`. Its patches:
   - "ntdll: Make the ARM64 syscall thunks position independent" (dispatcher loaded from the TEB at +0x2f8)
   - zeroing the ARM64 debug registers in exception contexts
   - an NLS private-copy fallback
   - stopping non-progressing ARM64 unwinds

   It was tested on a **Galaxy Z Fold 8 (Adreno 840, Turnip V38): "in-game at 60 fps. Only this one device has been tested."** It was added to the manifest as "Proton 11.0-2 rebuild 10" (GameNative PR #2399). *Corrected:* rebuild 12 with FEX 2611-gn-7 became the default for new containers on 17 Nov 2026 (PR #2454), and Proton 11.0-3 builds appeared on 26 Nov ([report 06](06-switch-2-games-natively-alongside-windows-stack.md), §1).
3. **DLL provisioning, the real blocker for recompiles.**
   - PR #122 notes that a pure ARM64 client can't load x86-64 or ARM64EC DLLs. GameNative's x86-64 `dxgi.dll` fails with `ERROR_BAD_EXE_FORMAT`.
   - GameNative PR #2132 added "DXVK 2.4.1 wowfix (ARM64 only)", a native aarch64 `d3d11`/`dxgi` build. PR #2157 auto-selects it for one game.
   - The PR #122 author tested ARM64X builds that load in both x64 and ARM64 processes: DXVK 2.7.1 ARM64X (`-marm64x`) and vkd3d-proton from its official CI.
   - Valve's ARM64 Proton 11.0 has the same gap upstream: it ships these DLLs as ARM64EC, which a pure ARM64 process can't load (per wow-arm64-armada, Steam Frame/Armada). *Corrected 3 Dec 2026 (Valve's Proton at `e78e123`, tag `proton-11.0-3`: `Makefile.in` lines 736–737, 764–769 and 861–862, commits `784ab1c` and `d5b5b76`; chain D15.43, L2.12, L13.24, D15.37, D15.38, D15.41, D17.38):* since July and August 2026 (DXVK from `784ab1c`, 23 Jul; vkd3d-proton from `d5b5b76`, 6 Aug) Valve's ARM64 Proton 11, 11.0-3 included, builds DXVK and vkd3d-proton as ARM64X: ARM64 and ARM64EC code in one file (`-marm64x`), which by format a pure ARM64 process can load; no run has checked this. Only dxvk-nvapi stays ARM64EC. Valve's Proton reaches the phone only through DroidDeck (L13.24). GameNative's own VKD3D 3.1 and the DXVK builds of its list that were read are x64; its "DXVK 2.4.1 wowfix (ARM64 only)" package was not read.

**What #632 means for recompiles:** the WoW crash came from anti-tamper code copying ntdll, which recompiles don't do. Its own small native ARM64 D3D11 (`d3dclear.exe`) and Vulkan (`vkclear.exe`) programs already presented frames before the fix. A recompile's ARM64 PE was therefore never blocked by #632. It was blocked by the launcher provisioning x64/ARM64EC graphics DLLs (the 0x8664 machine-type DXVK, error 193). The fix in PR #122 removes the remaining general risk for any ARM64 code that uses copied syscall stubs.

**What a recompile's Windows ARM64 build needs at runtime under Wine:**

| Need | N64Recomp/RT64 (Vulkan backend) | N64Recomp/RT64 (D3D12 only, e.g. OoT: Recompiled as documented) | ReXGlue / XenonRecomp (Vulkan) |
|---|---|---|---|
| Graphics | RT64 → Plume Vulkan → **winevulkan** → host Turnip/Qualcomm. **No DXVK needed** | Needs ARM64 or ARM64X **vkd3d-proton** (`d3d12.dll`, `d3d12core.dll`) | winevulkan directly |
| SDL2/SDL3 | ARM64 PE DLL, shipped beside the exe or statically linked | Same | Same |
| Audio | SDL → Wine mmdevapi/winepulse → Android audio (as for x64) | Same | Same |
| Input | SDL HIDAPI/XInput through Wine. GameNative's input bridge already serves x64 games | Same | Same |
| File dialogs | nativefiledialog → Wine comdlg32 (works, but clumsy on touch) | Same | Same |
| Launcher DLL provisioning | Must **not** inject x64/ARM64EC DXVK into a pure ARM64 process | Must inject ARM64/ARM64X vkd3d-proton | Must not inject |

**Who ships Windows ARM64 today:** a few multi-arch projects (Top Spin 4 Recomp v0.3.1, Castlevania 64 v0.5.0, TheXTech). Neither the N64Recomp template nor the ReXGlue SDK release matrix produces Windows ARM64 artifacts.

**Building it ourselves (feasible, moderate effort):**

- **Toolchain:** llvm-mingw `aarch64-w64-mingw32`, the same toolchain the #632 reporter used to rebuild DXVK as genuine ARM64. clang-cl or MSVC with ARM64 targets also works. The code already compiles for ARM64: Zelda64Recomp ships Linux ARM64, and ReXGlue and XenonRecomp use SIMDe.
- **Per-project friction:** OoT: Recompiled's build assumes Visual Studio's clang plus WSL for the decomp symbols. The recompiler step is ISA-neutral C generation, so only the final compile changes target.
- **Legal shape:** the build must run N64Recomp on the user's ROM, so the ARM64 binary is produced locally and never distributed. Our CI only proves that the *non-game* parts compile, using stub or empty generated sources.

**ARM64EC specifically:**

- It would let an ARM64 recompile load x64-only third-party DLLs in the same process.
- **No recompile toolchain was found that builds ARM64EC or ARM64X.**
- For N64Recomp mods it barely matters. Mod code is MIPS recompiled at load time by LiveRecomp, whose sljit backend supports ARM64 (per JFG PR #35), so ordinary mods are ISA-neutral. Only mods that ship **native DLLs** would need ARM64EC to load x64 code, and those are rare (inference).
- **Recommendation:** target pure ARM64 PE. Revisit ARM64EC only if a mod ecosystem built on native x64 DLLs appears.

**Performance expectation (inference, unmeasured):**

- CPU: native ARM64 code removes FEX's TSO, flags and dispatch costs, which report 04 identified as the dominant CPU cost.
- What remains: Wine syscall overhead (small for these games), X11 presentation through GameNative's X server, and the same Vulkan driver.
- Expect CPU-side frame time close to a native APK. Expect presentation latency and lifecycle robustness to be worse than an APK.

**Work to make it reliable:**

1. Make the launcher detect the PE machine type (0xAA64, ARM64EC or 0x8664) and pick a matching DLL set automatically, so per-game gamefixes like PR #2157 aren't needed.
2. Publish ARM64X DXVK/vkd3d-proton as first-class GameNative content (DXVK 2.7.1 ARM64X, vkd3d-proton CI).
3. Watch upstreaming. The thunk fix is in GameNative's fork, and `aanze` notes its fixed-address variant breaks on 16 KB-page kernels. Upstream Wine status was not verified.
4. Add a "pure ARM64" container preset that skips FEX entirely.

**Verdict:** not the best universal **primary** path, because almost no releases ship Windows ARM64. It is the best **zero-porting native** path for open-source recompiles. Every Windows-buildable project can be retargeted with one compiler flag, with no Android-specific code. Rank it second and invest moderately.

### 4b. Porting upstream to Android yourself (NDK + SDL + RT64 Vulkan / ReXGlue)

**What the forks show is reusable per toolchain (N64Recomp, from JFG PR #35 and linkzenic):**

- **Build:** `libmain.so` for SDL's Android activity. The CMake changes sit in `if (ANDROID)` blocks, and the DXC binary is chosen by host CPU.
- **Size of the change:** about 6,900 lines, of which roughly 5,700 are SDL 2.32.10's unmodified Java glue, of which the pull request counts **about 560 lines** as the game's own code and asset changes (Corrected (3 Dec 2026): this said "leaving about 560", but 6,900 − 5,700 is about 1,200; the PR does not break down the other ~640, carries the build fixes of PR #34, is still open and was tested only on a Retroid Pocket 6).
- **Renderer (shared):**
  - RT64 takes the activity's `ANativeWindow` and presents RGBA8.
  - Adreno-safe descriptor pools.
  - Swapchain `setWindow` on background and foreground. Without it the game crashed the first time the app was switched away.
- **Runtime (shared):** native mod libraries are copied out of noexec storage.
- **UI (shared):** handheld layout, hidden desktop-only settings, Android IME for text fields.
- **Storage (shared):** an Android document picker behind the ROM and mod dialogs (JNI bridge), plus zipped-ROM import.
- **Known limits:** Adreno-only testing, no touch controls in JFG (linkzenic has touch layouts), 11–28 s RT64 pipeline compile at start-up.
- **Lamborghini recomp:** shows long-tail Android-only bugs. RT64's present thread spun for about 17.5 s of CPU while blocked on a Qualcomm gralloc lock (PR #355).

**Per game:** asset and ROM verification, game-specific UI pages, patch sets and touch layouts.

**Shared host design:**

```
compiler-host-n64/            (GPL-3.0 if it includes Zelda64Recomp-derived code; else MIT)
├─ android/                   SDL2/3 activity, SAF picker, adrenotools loader, Fold display listener
├─ patches/rt64,plume,nmr/    rebased JFG/linkzenic/sp00nznet patch stacks, pinned per upstream commit
├─ touch/                     data-driven N64 touch layouts (per-game JSON)
├─ cmake/android.cmake        injected into a game's CMakeLists via a wrapper
└─ ci/                        builds host + runtime with EMPTY generated sources (no ROM in CI)
local-build/ (user's PC or phone)
└─ run N64Recomp on user ROM → RecompiledFuncs → link with host → sign with user key → adb install
```

**Estimate:** about 60–80% of a typical new N64Recomp release builds automatically. That is the runtime, RT64 and recompui with the shared patch stack. Manual work is usually needed for game-specific C++ (launcher pages, texture-pack downloaders, HTTP via curl), desktop-only libraries (nfd, curl), and, if the upstream pins a newer RT64, rebasing the patch stack. This estimate is extrapolated from the JFG diff.

**On-device or install-time recompilation (future-proof variant):**

- **Prior art exists and works:**
  - Recompia (Pokopia) ships no game files; it builds the game on the phone from the user's own dump, with no PC needed.
  - LASRecomp Android performs on-device setup.
  - Anka Native rewrites code and translates shaders on the phone (over an hour for OoT).
  - SansNope's Unleashed fork builds the patched executable on the device (report 04).
- **For N64Recomp the parts already exist:**
  - Patches are C compiled to **MIPS**, so they are ISA-neutral and shippable.
  - LiveRecomp/sljit already recompiles mod code on ARM64.
- **A generic runtime** could therefore run N64Recomp's analysis on the ROM at install time and either (a) JIT the whole game through sljit, or (b) emit C and compile it with an on-device clang (e.g. a Termux toolchain).
- **Limits:** per-game C++ host code still needs a native build. That can ship as a precompiled, game-data-free plugin built in CI. Whole-game sljit output would lose clang's optimizer.
- **No project doing whole-game install-time N64Recomp on Android was found.** It is a research item.
- **XenonRecomp/ReXGlue:** the generated C is far larger (multi-hundred-MB sources are typical; Hookshot keeps about 4 GB of build files for a Switch 2 title). On-device compilation is possible on a 16 GB Fold 7 but would take tens of minutes to hours and is thermally heavy. A PC build is the practical default.

### 4c. Installing existing native APKs

**Status of known forks (30 Nov 2026):**

| Fork | Latest | Notes |
|---|---|---|
| linkzenic/Zelda64Recomp-Android | 0.6.10, 29 Jul 2026 | Touch layouts, randomizer (0.6.9). No release since July |
| SansNope/UnleashedRecomp-Android | v0.6.1, 10 Oct 2026 | Per report 04 |
| linkzenic/Shipwright-Ports (SoH) | v9.3.1-ports.2, 30 Oct 2026 | Android and iOS |
| lokodoshape-png "OOT D.E." (SoH-based) | 0.11.1, 21 Nov 2026 | Portuguese-language SoH Android fork |
| AeroGauge recomp (upstream) | Ships Android 9+ ARM64 | Upstream-official |
| JFG Recompiled | PR #35 open | Upstream accepted "experimental" |
| OoT Native (Switch 2 OoT) | v0.2.0-beta.2, 21 Nov 2026 | Signed APK. SHA-256 published in its issue tracker |

**Lag after upstream release (examples):**

- The Switch 2 OoT remake (5 Nov) had an Android runner by 8 Nov, about 3 days.
- N64 forks track upstream loosely, and some go stale: Zelda64Recomp-Android has had no release since 29 Jul 2026.
- OoT: Recompiled has **no** fork 8 days after v0.6.2.
- Precise fork-lag statistics need the watcher's data.

**Bus factor:** nearly all forks are single-maintainer, and many are AI-assisted.

**Provenance signals to check automatically:**

- published SHA-256 (OoT Native, Hookshot `SHA256SUMS`)
- reproducible builds (GameNative's wrapper uses a pinned image and fixed `SOURCE_DATE_EPOCH`)
- a source tag that matches the APK version
- a consistent signing certificate across updates

**Licence compliance:** a GPL-3.0 fork must publish corresponding source. Check that the release tag exists.

**Discovery and update:** use the GitHub/GitLab/Gitea releases APIs, Obtainium-style. Quiver Launcher already does this cross-platform. Its Android head "installs and launches APK release assets", and games with no APK asset stay listed as having no Android build. Its catalogue is roughly 2,000 projects (heldgames, 14 Nov 2026).

**Verdict:** best experience when an APK exists. Not a day-one strategy on its own.

### 4d. Linux ARM64 builds in Termux:X11 + Turnip

- **Artefact issue (lfdevs/termux-packages #24):**
  - Not confirmed fixed for the Adreno 830.
  - lfdevs' mesa-for-android-container 26.2.0-devel-20260610 added "tu/kgsl,x11: fix Termux:X11 presentation on KGSL" and says patched Turnip is expected to work on Adreno 7xx/8xx.
  - A later KGSL present-wait-fence fix (PR #96, Sep 2026) targets flashing artefacts.
  - Testers on termux-packages PR #30162 still report "artifact, flickering, and tearing issues" on an Adreno 840.
- **Practicalities:** recompiles' Linux ARM64 builds are glibc binaries. On Termux they need proot-distro (overhead plus fake root), or glibc-runner/grun with a patched loader. PulseAudio over Termux works. Controller input through X11 is weaker than SDL's Android HIDAPI.
- **Better variants:**
  1. **Run Linux ARM64 binaries inside a GameNative/Winlator glibc rootfs** using its X server and adrenotools Turnip, with no Box64 and no Wine. GameNative currently launches only Wine (PR #2248 context), so this needs a code change. It is the most promising Linux variant.
  2. **A chroot with root:** works, but forfeits the no-root goal.
  3. **Android 16 Linux Terminal (AVF):** Android Authority (Mishaal Rahman) found a firmware overlay, present only on the Pixel 10, that turns on gfxstream GPU acceleration in Android 16 QPR2 Beta 3, after a Reddit user reported it working. Gadget Hacks notes that even there, only 47 of the 142 Vulkan extensions the Pixel 10 supports natively reach the Linux VM. Samsung received the Terminal with One UI 8 on select devices, but **no evidence of GPU acceleration on the Fold 7** was found. Not viable for games.
  4. **A purpose-built app that loads glibc ARM64 binaries and gives SDL/Vulkan an Android Surface:** no existing project found. Writing one means solving glibc-vs-bionic coexistence, and effort is comparable to the Android host in 4b.
- **Verdict:** keep it as a fallback. Building Linux ARM64 from source is easy because upstreams support it, but the on-phone runtime is the weak link.

### 4e. Baseline: the Windows x64 build in GameNative (FEX/Box64)

- It covers essentially every release on day one. For OoT: Recompiled the route is Add Custom Game → portable build → DXVK/VKD3D-Proton (needed for D3D12) → FEX 2611.
- **Evidence gap:** no public report was found of a specific N64Recomp, XenonRecomp or ReXGlue port running under GameNative on a Snapdragon phone with settings and fps. This is the first thing the measurement plan must fill.
- **Headroom (estimate):** report 04 established that these ports need only SSE4.1 (N64Recomp, ReXGlue) or AVX (Unleashed), and that FEX's general translation dominates. An N64 game's logic runs at 20–30 Hz with tiny working sets, so expect large CPU headroom. RT64 GPU cost and ray tracing are the limit.
- **Xbox 360-class recompiles** run three PowerPC cores' worth of work translated to x86-64 and then again by FEX. Expect them to be CPU-bound in heavy scenes.
- **Switch 2-class** x86-64 builds are out of scope (see 2.3).

### 4f. Anything newer or better

- **Quiver Launcher (Android head):** the closest existing "universal recompile manager" on Android, but it can only install APK assets. It complements our tool rather than replacing it.
- **N64Recomp-browser (WebGPU):** `n64hub/oot-recompiled-web` runs OoT: Recompiled in a browser with the user's own NTSC-U 1.0 ROM kept in the browser. Its README targets "Chrome or Edge 113 and up". Google's "What's New in WebGPU (Chrome 121)" post says WebGPU is on by default from Chrome 121 on Android 12+ devices with Qualcomm and ARM GPUs, which covers the Fold 7. That makes this a **zero-install day-one path worth testing** on the Fold 7. It is unverified, AI-written and unendorsed.
- **ARM64-native Switch runners** (nx2android, DroidPlay, Anka Native, Banana Native): for Switch-era games these outclass any PC-recompile route on Android.
- **Moonlight/Sunshine streaming:** the dependable fallback for Switch 2-class and mesh-shader titles.

### 4g. Summary comparison

| Option | Day-one coverage | Performance | Phone integration | Build effort | Maintenance | Legal risk (user-side) |
|---|---|---|---|---|---|---|
| Native APK (existing) | Low (~3–8%) | Best | Best | None | Depends on fork | Low if source-parity checked |
| Self-built APK (shared host) | Medium-high for N64Recomp; medium for libultraship/ReXGlue | Best | Best | High upfront, low per game | Rebase patch stacks | Low: builds stay on device |
| Win ARM64 PE in Proton 11 ARM64 | High if self-built; ~5–15% if shipped | Near-native CPU; X11 presentation | Medium | Medium (CI + DLL provisioning) | Low-medium | Low |
| Win x64 in GameNative/FEX | ~95–100% | Good for N64; weaker for X360 | Medium | None | Low | Low |
| Linux ARM64 in Termux:X11 | ~25–40% | Unknown on A830 (artefacts) | Poor | Low | High (Mesa churn) | Low |
| AVF Linux Terminal | Same as Linux | No GPU on Fold 7 | Poor | Low | — | Low |
| Streaming | 100% (with a PC) | PC-bound plus latency | Medium | Low | Low | Low |

---

## 5. Graphics compatibility across paths

| Renderer | Requirement (primary source) | Adreno 830 status |
|---|---|---|
| **Plume (RHI under RT64)** | `appInfo.apiVersion = VK_API_VERSION_1_2`. The **only** required device extension is `VK_KHR_swapchain`. Descriptor indexing, scalar block layout, robustness2, buffer device address and ray-tracing pipeline are optional "capabilities" (`renderbag/plume` main, `plume_vulkan.cpp`) | Met |
| **RT64 on top** | Gates on descriptor indexing (runtime arrays, partially bound, variable count; rt64 issue #102 asks to add non-uniform sampled-image indexing) and scalar block layout. Zelda64Recomp's README asks for Vulkan 1.2. Ray tracing is optional | Qualcomm driver 512.800.34 on Adreno 830 (gpuinfo report 40499): API 1.3.284, `descriptorBindingSampledImageUpdateAfterBind = true` |
| **ReXGlue / Xenia-derived** | Vulkan 1.2-class with descriptor indexing (from report 04; not re-verified this round) | Expected to be met |
| **Switch 2 remake recompiles** | Vulkan 1.3 **plus `VK_EXT_mesh_shader`**. Hookshot's compute fallback (since v2.0.6) skips mesh draws whose count comes from a buffer | **Gap.** Native mesh shaders are not exposed on the A830 by the stock driver (a software or chip-ID gate, per Adreno-Tools-Drivers #8) or by upstream Turnip (faux123's A830 notes). Banners-Turnip A8xx builds **emulate** mesh shaders with compute ("render passes with mesh draws run in sysmem"). *Corrected:* the chip-ID gate claim has no public evidence behind it, and the fastest route today is the runner's own compute lowering on the system driver ([report 07](07-closing-open-challenges-banana-anka.md), §2 and §3.1) |

**Maximum API versions on gpuinfo:** "Adreno (TM) 830 1.4.295" (Qualcomm), "Turnip Adreno (TM) 830 1.4.335", and an "Adreno (TM) 830 (raytracing disabled)" entry. Ray-query support on the stock driver could not be confirmed.

**Which path gives the most reliable driver access:**

1. **In-app adrenotools Turnip in an APK** is best. The app picks the exact driver per game, as Banana Native, Anka Native and OoT Native all bundle or download Turnip.
2. **GameNative containers through winevulkan** come second. They use the same adrenotools mechanism, with Turnip Gen8 V38, Banners A8xx builds, or the Qualcomm wrapper. *Corrected 3 Dec 2026 (chain C12.2, C12.3, C12.6, S12.10, C15.2; GameNative's `manifest.json` at `f674209`, `items.driver`):* GameNative's default for this GPU is Graphics Driver **Wrapper** with **Turnip Gen8 V30**, the set-up the DirectX 12 probe passed on; V38 and an imported Turnip come only after their own probe, and a pass makes a driver eligible, not better. An imported Turnip should be a Banners-AIO of Mesa main from 24 Nov 2026 or later, not Banners' A8xx builds, which are ruled out on this phone. "The Qualcomm wrapper" is no label in the app: it is Graphics Driver Version › System, the phone's own driver, or one of the Qualcomm drivers in GameNative's list (qcom-800.64, the 842 and 8E-800 series, qcom-849 among them); for Direct3D 12 the phone's own driver would most likely stop at feature level 11_1 (untested). The same holds for the driver-selector box in section 6.1's diagram.
3. **Termux's system-wide Mesa** is last, because it shares one Mesa across everything and carries the KGSL/X11 presentation bugs above.

---

## 6. The tool: architecture, components and roadmap

### 6.1 Pipeline

```
           ┌─────────────────┐
           │ release-watcher │  GitHub/GitLab/Gitea releases API, tracker feeds (recomp.gg API)
           └────────┬────────┘
                    ▼
           ┌─────────────────┐  inspects assets: APK? ELF aarch64? PE 0xAA64/0x8664/ARM64EC?
           │ asset-classifier│  source-only? reads PE/ELF headers, not file names
           └────────┬────────┘
                    ▼
           ┌─────────────────┐  ladder: APK > self-build(APK|WinARM64) > WinX64 > LinuxARM64 > stream
           │  path-selector  │  inputs: manifest history, device caps (Vulkan exts, RAM 12/16 GB)
           └────────┬────────┘
     ┌──────────────┼──────────────────┬─────────────────────┐
     ▼              ▼                  ▼                     ▼
 apk-installer  gamenative-import   build-farm (local)      linux-runner (later)
 (adb install,  (custom game, DLL   N64Recomp/ReXGlue on    glibc rootfs + Turnip
  verify sig)    set by PE machine)  USER ROM → APK/PE
                    ▼
           ┌─────────────────┐  adrenotools: Turnip Gen8 V38 / Banners A8xx / Qualcomm 0800.x
           │ driver-selector │
           └────────┬────────┘
                    ▼
           ┌─────────────────┐  probe/deploy/run/sample/collect/report (report 03 harness)
           │ validation-run  │
           └────────┬────────┘
                    ▼
           manifest update (compiler/manifest@1 → @2)
```

### 6.2 Manifest extension (`compiler/manifest@2`, backward-compatible with @1)

```yaml
schema: compiler/manifest@2
title: oot-recompiled
upstream: { forge: external, repo: JonB-Dev/oot-recompiled, toolchain: n64recomp }
release: { version: 0.6.2, date: 2026-11-22, assets: [ {name: setup.exe, kind: pe, machine: x86_64}, {name: portable.zip, kind: pe, machine: x86_64} ] }
inputs: { rom: { region: NTSC-U, revision: "1.0", hash: sha1 } }   # hash value stored on device only
requirements: { isa_x86: sse4.1, gfx: d3d12-sm6, vulkan_min: "1.2" }
paths:
  - { rank: 3, kind: gamenative-x64, dll_set: vkd3d-proton-x64, status: untested }
  - { rank: 2, kind: win-arm64-selfbuild, status: blocked, reason: "build uses VS clang + WSL decomp" }
results: []   # filled by harness
```

*Corrected 3 Dec 2026 (chain D2.29, D2.32, D2.33, D2.34, L2.12; VKD3D-Proton v3.1 `4522cc1` and DXVK v3.2 `1011dd9`, their release archives and `package-release.sh`, read 3 Dec 2026):* the `blocked` status above disagrees with section 6.5, which marks the same self-build "possible, manual", and 6.5 is right. The obstacle is the build host (Windows 11, Visual Studio 2022's clang and WSL2 for the decompilation step), not the loader. Its Direct3D 12 renderer then needs ARM64X vkd3d-proton and DXGI DLLs from VKD3D-Proton's and DXVK's CI or their build recipes, since neither project's release carries them; no run has checked this route. Read the row as `status: possible-manual`.

### 6.3 Components and licences

| Component | Builds on | Licence (verify before release) |
|---|---|---|
| Watcher, classifier, selector, manifest | New code | MIT (ours) |
| GameNative import automation | GameNative v1.4.1 | GPL-3.0 |
| Wine / Proton ARM64 | GameNative/proton-wine (PR #122) | LGPL-2.1 |
| DXVK / vkd3d-proton ARM64X | DXVK (zlib); vkd3d-proton (LGPL-2.1) | as noted |
| FEX | FEX 2611 | MIT |
| Turnip | Mesa | MIT |
| adrenotools | libadrenotools | BSD-2-Clause |
| Android host | SDL2/SDL3 (zlib), RT64/Plume (MIT), N64ModernRuntime (MIT), N64Recomp (MIT); Zelda64Recomp-derived code is GPL-3.0 | as noted |
| APK discovery (optional) | Quiver Launcher | check repo |

**No-root operation:** everything except the chroot variant runs without root. That covers APK install via adb or the package installer, GameNative containers, adrenotools, SAF and Termux.

### 6.4 Phased roadmap (effort estimates are inferences)

| Phase | Deliverable | Effort | Coverage gain |
|---|---|---|---|
| P0 | Watcher + header-based classifier + census of current releases | 1–2 weeks | Replaces the estimates in §3 with data |
| P1 | GameNative custom-game automation (adb push, container preset per PE machine type) + harness integration | 2–3 weeks | Rank 3 for ~all releases |
| P2 | N64Recomp shared Android host (rebase JFG/linkzenic patches, touch JSON, SAF, Fold display handling) + local build script | 6–10 weeks | Native APKs for most N64Recomp titles |
| P3 | Windows ARM64 CI lane (llvm-mingw aarch64) + ARM64X DLL content packs | 3–5 weeks | Near-native CPU for any buildable Windows recompile |
| P4 | ReXGlue/libultraship host variants; research spike on install-time N64Recomp via LiveRecomp/sljit | 8+ weeks | Wider native coverage; no per-game APK |
| P5 | glibc Linux ARM64 runner (GameNative rootfs without Wine) | 4–8 weeks | Uses Linux ARM64 artifacts |

### 6.5 Walk-through: OoT: Recompiled v0.6.2 through the tool

1. **Watch.** The watcher sees v0.6.2 (22 Nov 2026) on the author's release page; GitHub has no releases.
2. **Classify.** Assets are PE `0x8664` (setup and portable), with no APK or ARM64 build. The source repo exists, but its README is stale (0.3.4) and it holds one commit.
3. **Select path.** APK: none. Self-build to Windows ARM64: the build needs the WSL decomp step plus RT64 D3D12 → vkd3d-proton ARM64X. Mark it "possible, manual" because source-to-release parity is uncertain. Fallback: rank 3.
4. **Install.** Unpack the portable archive on the PC, adb-push it to the GameNative imports folder, register a custom game with the VKD3D-Proton DLL set and FEX 2611 INTERMEDIATE.
5. **Driver.** Try Turnip Gen8 V38 first, then the Qualcomm wrapper. *Corrected 3 Dec 2026 (chain C12.2, C12.3, C12.4, C15.9, O12.1, O12.2, L15.1, C15.2, O11.6; D2.32, which records this step, is partly replaced by C12.2, C15.9 and L15.1):* in GameNative a Direct3D 12 game starts on Wrapper with Turnip Gen8 V30, the set-up the DirectX 12 probe passed on (C12.2). Other drivers follow the order the chain set for GTA V (C12.3): V38 and a Banners-AIO of 24 Nov 2026 or later only after their own probe (C12.4, O12.1), where one that fails a must line (12_0, tiled buffer and texture ok) is out, since a pass makes a driver eligible, not better; then one A/B against V30 in the same container (O12.2, C15.9). Not the phone's own Qualcomm driver (Graphics Driver Version › System): VKD3D-Proton would most likely stop there at feature level 11_1 and shader model 6.0 (L15.1, C15.2; untested, O11.6).
6. **Validate.** The harness runs the workload in §7. The user selects their own NTSC-U 1.0 ROM in the launcher, which checks the SHA-1.
7. **Record.** The manifest gets the results. If it fails, the selector offers SoH Android (v9.3.1-ports.2) as the "same game, different port" alternative, and the WebGPU browser page as an experiment.

---

## 7. Measurement plan

**Cases:** OoT: Recompiled v0.6.2 and Zelda 64: Recompiled v1.2.2, each on every available path:

| Path | OoT: Recompiled | Zelda64Recomp |
|---|---|---|
| Native APK | — (none; SoH Android as control) | linkzenic 0.6.10 |
| Linux ARM64 | Self-build | Official v1.2.2 Linux ARM64 |
| Win ARM64 in Proton 11 ARM64 (rebuild 10+) | Self-build | Self-build |
| Win x64 under FEX 2611 | Official | Official |
| Win x64 under Box64 (glibc container) | Official | Official |
| Browser (WebGPU) | n64hub page | — |

**Workload:**

- A scripted 120 s route through a fixed save in each game: Kakariko by day for OoT, Clock Town at dawn for MM.
- Ray tracing off, then on, where supported.
- Fixed internal resolution 1080p on the inner screen (2184×1968, letterboxed 4:3 and 16:9).
- Cover screen (2520×1080) at 16:9 for the integration check.

**Metrics:**

- average fps, 1% lows, p99 frame time
- CPU per-cluster frequency (2 prime + 6 performance cores) and GPU frequency
- skin and SoC temperature
- battery power (from `dumpsys batterystats` / power-rail sampling)
- start-up to first frame, including RT64 pipeline compilation (11–28 s seen on Android)
- RSS and LMK kills on the 12 GB versus 16 GB SKU
- input latency via 240 fps camera tap-to-photon, where possible

**Protocol:**

- 5 runs per cell.
- 10 minutes cool-down to a fixed start temperature.
- Airplane mode, fixed brightness, Game Booster settings recorded.
- Driver recorded per run.
- Randomize run order.

**Decision rules:**

- A path is "viable" if its median p99 frame time is ≤ 1.5× the APK path's and it completes 5/5 runs.
- The Windows ARM64 lane is "worth investing in" if its CPU-bound frame time is within 15% of the APK while FEX x64 is more than 30% slower.
- Linux ARM64 in Termux is dropped if it shows rendering artefacts in more than 1 of 5 runs.

---

## 8. Legal and repository hygiene, and open questions

**What the tool may automate and publish:**

- runtimes, our host code, build scripts
- patch stacks against MIT/GPL upstreams
- manifests (with hashes of *public* artifacts only)
- the harness
- CI that builds non-game components with empty generated sources

**What must stay on the user's device and never be committed to the public repo:**

- ROMs, dumps and `.nup` files
- the user's ROM hashes, if they are considered sensitive
- generated `RecompiledFuncs` / lifted C
- built binaries and APKs that contain translated game code
- shader and pipeline caches
- saves
- proprietary Qualcomm drivers

**On-device generation** from the user's own ROM narrows the distribution question. Nothing derived from the game leaves the device, which is the model that Recompia, Hookshot (which tells users never to share the generated files) and OoT: Recompiled's own repo follow. Note that OoT: Recompiled's *release builds* do contain translated code, and the author says so openly.

**GPL obligations:** if we distribute a modified GameNative (GPL-3.0), Zelda64Recomp-derived host code (GPL-3.0) or Wine patches (LGPL-2.1), we must provide the corresponding source for each distributed binary. Tag releases, publish patch stacks, and keep build scripts reproducible.

**Enforcement update, November 2026:**

- Nintendo filed DMCA notices at GitHub dated 6 Nov 2026, including one that disabled 144 Switch modchip-firmware repositories.
- Four recomp and decomp projects were removed around 12–13 Nov: PowerMoon (Super Mario Odyssey), SkyRecomp (Skyward Sword HD), Project Tandem (Double Dash) and MTF-Recomp.
- Hookshot's GitHub repo disappeared on 13 Nov 2026, but no notice naming it was found in GitHub's archive.
- Take-Two's 24 Nov 2026 notice took down the Leonida GTA VI recompile and its forks.
- **Implication:** host nothing game-derived. Mirror our own code to a second forge. Expect some upstream release URLs to move, as Hookshot's did, so the watcher must support non-GitHub forges.

**Open questions:**

1. Does OoT: Recompiled's v0.6.2 source match its release, and can its RT64 build select Vulkan instead of D3D12?
2. Has PR #122's thunk fix been upstreamed to Wine or Valve's Proton, and does it work on 16 KB-page kernels?
3. Is the Termux:X11 artefact issue fixed on the Adreno 830 with Mesa 26.2+ and the KGSL fence fixes?
4. Does Chrome on the Fold 7 run the WebGPU OoT build at playable rates?
5. Will Samsung enable AVF GPU acceleration on One UI 8.5?
6. Can N64Recomp's LiveRecomp handle a whole game at install time with acceptable code quality?

---

## Sources

**The N64 Ocarina of Time recompilations**
- [OoT: Recompiled (project site)](https://www.ootrecompiled.com/)
- [JonB-Dev/oot-recompiled](https://github.com/JonB-Dev/oot-recompiled)
- [Zelda64Recomp/Zelda64Recomp](https://github.com/Zelda64Recomp/Zelda64Recomp)
- [n64hub/oot-recompiled-web (unofficial WebGPU build)](https://github.com/n64hub/oot-recompiled-web)
- [AsadSi/ocarina-of-time-recomp](https://github.com/AsadSi/ocarina-of-time-recomp)
- [leggettc18/oot-recomp](https://github.com/leggettc18/oot-recomp)
- [Wikipedia: Ship of Harkinian](https://en.wikipedia.org/wiki/Ship_of_Harkinian)

**The Switch 2 remake: recompiles and Android runners**
- [Ocarina Recomp wiki](https://ocarinarecomp.wiki/)
- [Ocarina Recomp wiki: Hookshot](https://ocarinarecomp.wiki/hookshot/)
- [Ocarina Recomp wiki: NX2navi](https://ocarinarecomp.wiki/nx2navi/)
- [nxnative: NX2navi](https://nxnative.org/nx2navi/)
- [Longshot design notes](https://github.com/YoshiRodriguez/Longshot/blob/main/docs/design.md)
- [Sacrappy/HeyListen](https://github.com/Sacrappy/HeyListen)
- [EddizEge/AnkaNative](https://github.com/EddizEge/AnkaNative)
- [P1R4N351/oot-android](https://github.com/P1R4N351/oot-android)
- [P1R4N351/oot-android issue #7](https://github.com/P1R4N351/oot-android/issues/7)
- [Android Authority: the Ocarina of Time remake on Android through Banana Native](https://www.androidauthority.com/the-legend-of-zelda-ocarina-of-time-remake-android-banananative-3733371/)
- [lovegame.space: Banana Native](https://lovegame.space/en/news/banana-native-switch-2-android/)
- [HeldGames: Anka Native guide](https://heldgames.com/guides/anka-native-switch-2-android)
- [HeldGames: Switch games running natively on Apple and Android devices](https://heldgames.com/guides/switch-games-native-apple-android)
- [HeldGames: Switch recompiled games list](https://heldgames.com/guides/switch-recompiled-games-list)
- [daily.dev: the Switch 2 Ocarina of Time remake on PC without an emulator](https://daily.dev/posts/i-played-the-switch-2-zelda-ocarina-of-time-remake-on-pc-without-an-emulator-and-it-runs-shockingl-gmicc0by2)

**Release landscape, toolchains and Android ports**
- [Recompendium](https://recompendium.com/en/)
- [Recompendium: recomps](https://recompendium.com/en/recomps/)
- [Recompendium: ReXGlue](https://recompendium.com/en/tool/rexglue/)
- [unricopie: recomps](https://nio03.github.io/unricopie/en/recomps/)
- [HeldGames: Lost Odyssey Recompiled](https://heldgames.com/guides/lost-odyssey-recompiled)
- [HeldGames: recomp launcher on Android](https://heldgames.com/guides/recomp-launcher-android)
- [rexglue/rexglue-sdk](https://github.com/rexglue/rexglue-sdk)
- [Jet Force Gemini Recompiled PR #35 (Android)](https://github.com/VibinToast/JetForceGemini-Recompiled/pull/35)
- [Jet Force Gemini Recompiled issue #31](https://github.com/VibinToast/JetForceGemini-Recompiled/issues/31)
- [WCW vs nWo World Tour recomp PR #9](https://github.com/jessetbh/WCWvsNWOWorldTourRecomp/pull/9)
- [Automobili Lamborghini recomp PR #355](https://github.com/alondero/automobililamborghini-recomp/pull/355)
- [sp00nznet/rt64 PR #5](https://github.com/sp00nznet/rt64/pull/5)
- [rt64 issue #102](https://github.com/rt64/rt64/issues/102)
- [linkzenic/Zelda64Recomp-Android releases](https://github.com/linkzenic/Zelda64Recomp-Android/releases)
- [ShizCalev/quiver-launcher](https://github.com/ShizCalev/quiver-launcher)

**Windows ARM64 in Wine**
- [GameNative/proton-wine PR #122](https://github.com/GameNative/proton-wine/pull/122)
- [Winlator-Ludashi issue #632](https://github.com/StevenMXZ/Winlator-Ludashi/issues/632)
- [aanze/wow-arm64-armada](https://github.com/aanze/wow-arm64-armada)
- [GameNative PR #2132](https://github.com/utkarshdalal/GameNative/pull/2132)
- [GameNative PR #2157](https://github.com/utkarshdalal/GameNative/pull/2157)
- [GameNative PR #2248](https://github.com/utkarshdalal/GameNative/pull/2248)
- [GameNative PR #1912](https://github.com/utkarshdalal/GameNative/pull/1912)

**Linux ARM64 on Android**
- [lfdevs/mesa-for-android-container discussion #73](https://github.com/lfdevs/mesa-for-android-container/discussions/73)
- [lfdevs/mesa-for-android-container PR #96](https://github.com/lfdevs/mesa-for-android-container/pull/96)
- [termux/termux-packages PR #30162](https://github.com/termux/termux-packages/pull/30162)

**Graphics drivers and Vulkan features**
- [Vulkan Hardware Database: report 40499 (Adreno 830)](https://vulkan.gpuinfo.org/displayreport.php?id=40499)
- [Vulkan Hardware Database: Vulkan support by device](https://vulkan.gpuinfo.org/vulkansupport.php)
- [Adreno-Tools-Drivers issue #8 (mesh shader gating)](https://github.com/StevenMXZ/Adreno-Tools-Drivers/issues/8)
- [Banners-Turnip release v26.3.0-20260930-r6](https://github.com/The412Banner/Banners-Turnip/releases/tag/v26.3.0-20260930-r6)
- [faux123/turnip-faux123-driver](https://github.com/faux123/turnip-faux123-driver)

**Enforcement**
- [TechPowerUp: Nintendo DMCA notice takes down 144 Switch modchip-firmware repos](https://www.techpowerup.com/354704/nintendo-dmca-notice-takes-down-144-switch-modchip-firmware-repos-on-github)
- [TheGamer: Nintendo takes down four fan-ported PC games](https://www.thegamer.com/nintendo-takes-down-four-fan-ported-pc-games-dmca-wave/)
