# Report 03: Running Recompiled PC Ports on the Galaxy Z Fold 7, and Closing the Open Questions

> **Status on 3 December 2026.** [STATE.md](STATE.md) has what is true now; where it and this report disagree, STATE.md wins. Later work overturned these claims made here; the [corrections log](../README.md#corrections-log) gives the current position for each:
> - Fold 7 stress stability is "roughly 45–64%" (corrected by FPS research 02)
> - The kit's pass rule shows a sustained target was met (corrected by FPS research 07)
> - No Play/Galaxy Store-updatable GPU driver was found for the S25 or Fold 7 (B1; corrected by report 13)
> - GTA V on FEX 2611-gn-8 with the drivers Turnip Gen8 V38, Banners-Turnip A8xx and Qualcomm 0800.64.8 (B3, §4.1; corrected 3 December 2026, chain D1.28, C12.3 and C12.6: new containers on v1.4.1 get 2611-gn-7; V30 first, then one A/B against a Banners-AIO of 24 November or later; the phone's own driver, 512.800.39, is Legacy's DirectX 11 fallback only)
> - A Turnip A8xx build is Dolphin's and the Zelda 64 port's Turnip arm (B11, Zelda 64 step 3, §4.1; corrected 3 December 2026, chain C12.6 and S19.3: a Banners-AIO of 24 November or later, for Dolphin also StevenMXZ's R3, run last; never Banners' A8xx zip)
> - GTA V's protocol and manifest sketch: DXVK 3.1.1, a 60 fps cap, "in-game VSync Half locks 30 FPS", `WINEESYNC=1`, and a 10-minute cool-down to a battery at 32 °C or less (B3, §4.1; corrected 3 December 2026, chain C14.4, C7.3, L7.21, D13.56, C5.7 and C5.10: keep DXVK 2.4.1-gplasync for the first runs, then one version per session; cap 30 with GameNative's FPS limiter; turn the game's VSync off; GameNative's Proton 11.0-2 has no esync; cool until the start check passes, its battery mark 35 °C)
> - Three 10-minute runs per driver verify Dolphin (B11; corrected 3 December 2026 by the kit's floor test, chain D7.14 and O19.2: each arm at least 21 minutes from a cool start, three alternated runs per arm)

> Research report compiled on November 30, 2026, as a follow-up to [report 01](01-windows-pc-games-on-galaxy-z-fold-7.md) and [report 02](02-cutting-edge-fixes-build-vs-use-roadmap.md). Lightly edited for this repository: long quotations were shortened or paraphrased, and the source list was appended at the end. Third-party download mirrors, forks not named in the text, low-quality secondary sites and repackaged driver downloads were left out of that list. General information, not legal advice.

> **Corrections applied on November 30, 2026.** Later reports revised several points here. They are fixed in place below, and each fix is marked "Corrected" or "superseded":
> - Zelda 64: Recompiled no longer requires AVX (its current README asks for SSE4.1), the ReXGlue SDK's baseline is SSE4.1, and AVX-to-NEON translation is a small cost for these ports, not a large one ([report 04](04-native-arm64-builds-vs-avx-translation.md)).
> - Windows ARM64 builds in GameNative's Wine are no longer "unproven". A fix merged on November 9, 2026 makes native ARM64 executables workable, and a few ports do ship Windows ARM64 builds ([report 05](05-day-one-system-for-new-recompilations.md), §4a).
> - The decision tree and roadmap here are superseded by report 05, §1 and §6.4.

For recompiled and decompiled ports, use the port's own native Android ARM64 build when a trustworthy one exists. Use the Windows x64 build under GameNative only as the fallback. Under GameNative these ports are not "free": the game logic is x86-64 code that FEX or Box64 must translate. *Corrected:* an earlier version of this paragraph called that code AVX-heavy and blamed the cost on emulating 256-bit AVX with pairs of NEON operations. Later, [report 04](04-native-arm64-builds-vs-avx-translation.md) showed that these ports are mostly SSE-level code, so the cost is ordinary x86 translation overhead.

## 1. Bottom line

### Best path per category

| Category | Best path on the Fold 7 | Fallback | Confidence |
|---|---|---|---|
| Modern Windows store games (GTA V Legacy, story mode) | Unchanged from report 02: GameNative v1.4.1, Proton 11 ARM64EC, FEX 2611, DXVK, A8xx Turnip | Xbox Cloud Gaming stream of the console GTA V. This needs a console licence plus cloud playtime, and it is the only route that includes GTA Online on a phone. | High |
| Static recompilations (N64Recomp, XenonRecomp, ReXGlue) | Native Android APK of the port, if one exists (Zelda 64: Recompiled → linkzenic fork; Unleashed Recompiled → SansNope fork) | Windows x64 build in GameNative, with the Vulkan renderer selected | Medium |
| Decompilation ports (libultraship family, sm64coopdx) | Community Android APKs that track upstream closely (SoH 9.3.1 Android, 2S2H 5.0.1 Android, sm64coopdx Android v1.5.1) | Windows x64 build in GameNative (OpenGL/DX11 via DXVK) | Medium-high |
| Windows ARM64 builds | *Corrected per report 05:* workable since a Wine fix merged into GameNative's Proton 11 on November 9, 2026, provided the launcher supplies ARM64 or ARM64X graphics DLLs. A few ports ship Windows ARM64 builds (Top Spin 4 Recomp, Castlevania 64, TheXTech). For the rest it means building one yourself. | — | Medium |
| Linux ARM64 builds (e.g. Zelda64Recompiled-v1.2.2-Linux-ARM64) | Experimental only: Termux + Termux:X11 + Turnip on KGSL. Known A830 rendering artefacts. | — | Medium |
| Console games via emulators (NFL Street Reborn) | Official Dolphin for Android, offline only. Reborn 3.0's launcher, fork and online play remain PC-only. | PC / Steam Deck for online play | Medium |

### Short answers to B1–B14

| # | Question | Short answer | Confidence |
|---|---|---|---|
| B1 | Fold 7 Qualcomm driver per firmware; updatable driver? | 0800.64.8 is the only Fold 7 version found in public data. No per-build mapping exists publicly. Samsung's GameDriver app (Dec 2020) was a GPU driver update for selected games on the S20 and Note20 (Call of Duty: Mobile, Black Desert and Fortnite, per Lowyat.NET), and no updatable driver for S25/Fold 7 was found. Read the version on the device (commands in §3). | Medium |
| B2 | Mesa MR !46551 merged? | **Yes, effectively.** Mesa main commit **901c006e**, "freedreno/common: fix A8XX VPC position cache size typos", landed on **2026-11-20**. Banners-Turnip's README "carried patch" line is stale. The fix is on main (27.0.0-devel) only, so the first release containing it will be the next feature release branched from main. GitLab blocks automated reading, so confirm with `git branch --contains`. | Medium-high |
| B3 | Controlled GTA V run on Fold 7 / S25 Ultra? | None found. Protocol in §3. | High (absence) |
| B4 | Box64 vs FEX head-to-head on 8 Elite? | None found with methodology. Design in §3. | High (absence) |
| B5 | Oryon features, SVE, TSO | No SVE/SVE2. Present: LSE atomics, LRCPC, LRCPC2 (`ilrcpc`), LSE2 (`uscat`), FlagM/FlagM2, FRINTTS, AFP, RPRES, I8MM, BF16, RNG, ECV. Absent: LRCPC3, WFxT. No documented hardware TSO mode reachable from Android. | Medium (table data, not an on-device dump) |
| B6 | Reborn 3.0 needs its Dolphin fork? | The launcher and online play do. The fork's source is not published anywhere found, which is a GPL-2.0+ compliance question. No confirmed 3.0-on-Android report exists. | Medium |
| B7 | Why HONOR/S25 Edge beat Fold 7/S25 Ultra | Cannot be settled from public data. No per-session export was found. Likely confounders: thermals, launcher/driver mix, small samples. Analysis and controlled designs in §3. | Low |
| B8 | Samsung GOS throttling | Not settled publicly. The DroidDeck ~300 MHz claim is unverified. Measurement protocol in §3. | Low |
| B9 | Steam GTA V in GameNative | Both earlier reports can be true. Steam download and launch work, but Rockstar account linking and activation is a separate step that can fail. Flow and test in §3. | Medium-low |
| B10 | Core numbering and pinning | Inferred: cpu0–5 = performance cluster (3.53 GHz), cpu6–7 = prime cluster (4.47 GHz on the "for Galaxy" bin). Verify with sysfs. Pin inside the container (`start /affinity`, `taskset`, `WINE_CPU_TOPOLOGY`), not from adb. | Medium |
| B11 | Dolphin textures and settings | Put textures under Dolphin's user directory `Load/Textures/<GameID>`, using Dolphin's in-app user-data import or a file manager with SAF access. Vulkan backend; system driver first, Turnip A8xx second. *Corrected 3 Dec 2026 (chain S19.3, C12.6, O19.2):* the Turnip arm is a Banners-AIO of Mesa main dated 24 Nov 2026 or later, or StevenMXZ's R3, run last; not Banners' A8xx zip. | Medium |
| B12 | Licences | GameNative GPL-3.0, Zelda64Recomp GPL-3.0, 2S2H CC0-1.0, Dolphin GPL-2.0+. Winlator's licence must be read from the repo LICENSE file; it was not verifiable this round. | Medium |
| B13 | GTA VI PC / cloud / Game Pass | GTA VI launched 19 Nov 2026 on PS5/Xbox Series only, with **no PC announcement**. Xbox Cloud Gaming streams GTA VI to Xbox One and Series consoles; phones are not a confirmed target. GTA V left Game Pass on 15 Apr 2026. GTA V console versions do have Xbox Cloud Gaming pages. | Medium-high |
| B14 | Shared FEX caching | FEX's on-disk cache exists (2609+). 2611.1 reworked its hashing (SVE/AVX moved into a per-process hash) so Linux, WoW64 and ARM64EC caches bucket correctly. Whether GameNative's "shared FEX caching" sets `FEX_DISKCACHE=1` is unverified. No stutter measurements found. | Medium-low |

---

## 2. Running recompiled games

### 2.1 Inventory (released ports, late November 2026)

| Port | Method | Latest version (date) | Official platforms | Windows graphics | x86 ISA need (Windows build) | User supplies | Licence | Android builds (unofficial unless noted) |
|---|---|---|---|---|---|---|---|---|
| **Zelda 64: Recompiled** (Majora's Mask), `Zelda64Recomp/Zelda64Recomp` | N64Recomp + RT64 | **v1.2.2 (27 Aug 2025)**; last push 25 Sep 2026 | Windows x64, Linux x64, **Linux ARM64**, Flatpak, macOS | RT64: D3D12 (SM6) or Vulkan 1.2; Metal on macOS | SSE4.1 (*corrected per report 04:* the "AVX required" claim came from a 2024 README) | Own MM ROM (US). No assets in the binary. The binary *does* contain machine-translated game code, regenerated from the user's ROM at build time only by the developers. | GPL-3.0 | `linkzenic/Zelda64Recomp-Android` v0.6.10 (29 Jul 2026), early beta, Android 7+, RT64, touch and gyro |
| **Unleashed Recompiled** (Sonic Unleashed, X360), `hedge-dev/UnleashedRecomp` | XenonRecomp + XenosRecomp + Plume | **v1.0.3 (3 Apr 2025)** | Windows 10 1909+, Linux | Plume: D3D12 (SM6) or Vulkan 1.2 | **AVX required** (v1.0.2 added an explicit error for non-AVX CPUs) | US/EU Xbox 360 disc or dump **plus title update**; DLC optional. 6 GiB, or 10 GiB with DLC. JP not supported. | See repo LICENSE (not re-verified) | `SansNope/UnleashedRecomp-Android` v0.6.1 (10 Oct 2026; mirror updated 19 Nov 2026), Android 10+, bundled custom Adreno Vulkan driver, AI-assisted. Several forks exist; avoid any that bake game data into the APK. |
| **ReXGlue ports** (X360) | ReXGlue SDK (PowerPC→C++ via Clang; early ports used Xenia's GPU backend as a "rendering service") | SDK began at 0.1.1; ports cite forks up to v0.10.0. Each port versions separately. | Mostly Windows; many also Linux and Steam Deck; some macOS | Varies: Xenia-derived D3D12/Vulkan, native D3D11 (`rexglue-ports`: D3D11, Vulkan via DXVK), native Vulkan 1.2 (WWE '12) | SDK baseline is SSE4.1 (*corrected per report 04*); individual ports may add flags | Own disc/ISO or extracted `default.xex` | Varies | re:Blue (Blue Dragon) has builds since Aug 2026 for Windows, Linux, Steam Deck and macOS, plus a separate Android port. The Gears of War 2 APK lead was not verified. |
| **Ship of Harkinian** (OoT), HarbourMasters/Shipwright | Decomp + libultraship | 9.3.0 "Dewey Alpha" (5 Oct 2026); 9.3.1 hotfix (Oct 2026) | Windows, Linux, macOS, Switch, Wii U (homebrew) | OpenGL / D3D11 (libultraship) | x86-64 baseline (no AVX requirement stated) | Own OoT ROM (.z64/.n64/.v64) → generates `oot.o2r` locally | See repo | **`linkzenic/Shipwright-Ports` v9.3.1-ports.2 (30 Oct 2026)**, Android 7+, GLES 3.0. **`Darkaxt/…-Dual-Screen` 9.3.1.1 (25 Oct 2026)**, which publishes provenance and APK SHA-256 and has a secondary-display layer relevant to the Fold. |
| **2 Ship 2 Harkinian** (MM) | Decomp + libultraship | **5.0.1 (25 Aug 2026)** | Win64, Linux, macOS (universal) | OpenGL / D3D11 | x86-64 baseline | Own US MM ROM (N64 or GameCube) | CC0-1.0 | 2ship2harkinian-Android v5.0.1-android.2 (8 Sep 2026) |
| **sm64coopdx** | Decomp | **v1.5.1 (31 May 2026)** | Windows, Linux, macOS | OpenGL / DirectX | x86-64 baseline | Own SM64 ROM | See repo | **`ManIsCat2/sm64coopdx` Android v1.5.1 (1 Jun 2026)**. Maintained by a coopdx contributor; public CoopNet is Android-only, so cross-play needs Direct Connect or private CoopNet. |
| Starship, SpaghettiKart, Perfect Dark port, OpenGOAL, RSDK decomps, zelda3, DevilutionX, fallout2-ce | Decomp | Not re-verified this round | — | — | — | Own ROM/disc/game files | — | DevilutionX and fallout2-ce historically publish official Android builds (not re-verified) |

**Gaps called out honestly.** These items were **not verified this round**: Goemon/Dr. Mario/Banjo/Star Fox/Mario Kart 64 recomp release status (a MarioKart64Recomp repo exists), the PS2Recomp/ps3recomp/GekkoAOT/XRecomp release status, and the latest versions of OpenGOAL, Starship, SpaghettiKart and the Perfect Dark port. They should be filled in by the harness's inventory scraper (§4.2) rather than guessed.

### 2.2 Comparing the four runtime paths

| | Path 1: Win x64 in GameNative | Path 2: Win ARM64 in ARM64EC Wine | Path 3: Linux ARM64 in Termux/proot | Path 4: Native Android APK |
|---|---|---|---|---|
| CPU translation | FEX/Box64 for all game code (mostly SSE-class, *corrected per report 04*; previously listed as AVX → NEON) | None in theory | None | None |
| GPU path | Vulkan → winevulkan (ARM64) → Turnip/Qualcomm; D3D12 adds VKD3D-Proton | Same | Turnip KGSL via Termux Mesa | Direct: system driver, or adrenotools Turnip if the app supports it |
| Availability | Every port | A few ports (*corrected per report 05*); otherwise self-built | Zelda64Recomp has a Linux ARM64 zip; few others | SoH, 2S2H, Zelda64Recomp, Unleashed, sm64coopdx, re:Blue |
| Integration (touch, Fold screens, lifecycle) | Poor | Poor | Poor (X11 window) | Best |
| Main risk | x86 translation cost, thermals | Needs ARM64 or ARM64X graphics DLLs (*corrected per report 05:* the loader crash is fixed) | A830 Turnip artefacts in Termux-X11 (lfdevs/termux-packages #24) | Unofficial maintainers, sideload trust |
| Verdict | Fallback | Second choice when self-built (*corrected per report 05*) | Experiment only | **Primary** |

### 2.3 Path 1 details: Windows x64 port inside GameNative

**Adding a local executable in GameNative (verified from a third-party guide plus source references; UI wording may differ in 1.4.1):**

1. Library → **Add Custom Game** → pick the port's folder. On modern Android, GameNative imports a copy into its own storage via SAF (copy, verify, optionally delete the source), then exposes it as drive **A:** through a symlink. Each custom game gets its own C: drive.
2. If the folder holds a single `.exe`, it is auto-selected. Otherwise go to **Edit container → General → Executable Path** and pick it; for installs on C:, use **Custom path…** (added in v1.2.1, PR #1918).
3. Put ROMs or disc dumps **inside the imported folder** (e.g. `A:\roms\`), or add a drive under **Edit container → Drives**. The ports' first-run file pickers are Windows common dialogs and should then see A:/D: under Wine. *Unverified for each port.*
4. Winlator 11.x / Ludashi: create a desktop shortcut to the `.exe` inside a drive mapped to shared storage. GameHub: "Import local game". *Steps for Winlator and GameHub were not re-verified this round.*

**Graphics.** Pick **Vulkan** in RT64 (Zelda64Recomp) and Plume (Unleashed). The D3D12 path stacks VKD3D-Proton (DXIL→SPIR-V, extra descriptor indirection) on top of the same Vulkan driver. With Vulkan, the game's own Vulkan calls go through winevulkan, which runs as native ARM64 in an ARM64EC container, directly to Turnip. This is a design inference, not a measured result. Requirements are "Vulkan 1.2" for RT64 and Plume and for the WWE '12 ReXGlue port. Turnip A8xx and Qualcomm 0800.x both expose Vulkan 1.3+ on A830, but the specific extension lists of RT64/Plume were **not** checked against vulkan.gpuinfo.org this round. The harness's `vkreq` check (§4.2) automates that.

**CPU.**

- *Corrected per report 04:* only Unleashed Recompiled requires AVX, as a compiler-baseline choice. Zelda64Recomp and the ReXGlue SDK need SSE4.1, and XenonRecomp's emitted code is 128-bit.
- **FEX** has implemented AVX, AVX2, FMA3, F16C, BMI1/2, VAES and VPCLMULQDQ since FEX-2407, announced on the FEX-Emu blog in July 2024. Phoronix (4 Jul 2024) noted that without 256-bit SVE, "256-bit instructions are decomposed into two 128-bit instructions." FEXCore's README lists SSE4.x, AVX, AVX2, F16C and AVX-VNNI as goals. No AVX-512.
- In FEX-2611.1, ARM64EC supports AVX, but WoW64 (32-bit) rejected AVX. Upstream main after 2611.1 added AVX support for 32-bit Windows programs under WOW64, per a downstream package built from upstream commit d663eb8 on 27 Nov 2026. It is not in a tagged release yet.
- **Box64**: `BOX64_AVX` defaults to **2 on ARM64** (AVX, AVX2, BMI1/2, F16C, FMA, ADX, VAES, VPCLMULQDQ, RDRAND), "using only NEON, so available on all ARM64 CPU". This arrived in Box64 v0.3.0; Phoronix (9 Jul 2024) reported that the AVX/AVX2 support relies on NEON.
- **Oryon (SM8750) has no SVE**, so every 256-bit YMM operation becomes two 128-bit NEON operations plus register-file pressure. *Corrected per report 04:* these ports do little or no 256-bit work, so this cost is small. No measured cost exists for these ports. Experiment E-A4 (§4.2) measures it with `BOX64_AVX=0/1/2` (expect the port to refuse to start at 0) and FEX's host-feature override.

**Results on 8 Elite / 8 Gen 3 phones under Wine:** no settings-on-screen reports were found for any recomp port running under GameNative/Winlator. Treat Path 1 for recomps as **unverified**.

### 2.4 Path 2: Windows ARM64 builds

None of the inventoried ports publish a Windows ARM64 build. Aarch64 Wine can in principle load ARM64 PE images natively, since ARM64EC Wine is an ARM64 Wine with x64 emulation hooks. However, no report of running a Windows ARM64 game this way on Android was found. FEX-2611's notes mention a pending kernel patch so that ARM64 Windows games get correct CPU-index results, which shows the developers expect this path but that it is still maturing. **Verdict: watch, don't build on it.** *Corrected per [report 05](05-day-one-system-for-new-recompilations.md), §4a:* the loader crash seen with native ARM64 executables was traced to Wine's ARM64 syscall thunks and fixed in GameNative's Proton 11 (proton-wine PR #122, merged November 9, 2026). A few ports ship Windows ARM64 builds, and a self-built Windows ARM64 binary is now the second-choice path, as long as it gets ARM64 or ARM64X graphics DLLs.

### 2.5 Path 3: Linux ARM64 builds on Android

- Termux main ships `mesa-vulkan-icd-freedreno` **26.2.5** built with the KGSL backend (confirmed in a project issue on 26 Oct 2026). That postdates the Mesa 26.1.0 A830 enablement.
- `lfdevs/mesa-for-android-container` lists Adreno 810/829/830/840 as supported for GL, GLES and Vulkan, with a REDMI K80 Pro (8 Elite, A830) scoring vkmark 1153 in PRoot.
- A Nov 2026 issue reports **severe Vulkan rendering artefacts on Adreno 830 under Termux-X11**. Older 24.1 KGSL builds fail outright with "unknown UBWC version 0x5".
- Zelda64Recomp publishes `Linux-ARM64` zips. No report was found of running one with Vulkan acceleration on an 8 Elite phone.
- **Verdict:** a research path only. It bypasses translation but loses touch, Fold, power and lifecycle integration, and it inherits X11 presentation overhead.

### 2.6 Path 4: native Android APKs: trust and file handling

| APK | Trust signals | File handling |
|---|---|---|
| SoH Android (linkzenic `Shipwright-Ports`; Darkaxt dual-screen) | Open source. Darkaxt publishes upstream commit, libultraship commit and APK SHA-256, and verified the `soh.o2r` against the official release. | System file picker on first start → builds `oot.o2r` locally |
| 2S2H Android | Open source, tracks 5.0.1 | Picks the user's US `.z64` on first launch |
| Zelda64Recomp-Android (linkzenic) | Open-source fork of an official repo, early beta | Public device storage; native-code mods need Android ARM64 `.so` builds |
| Unleashed Recompiled Android (SansNope) | Open source, AI-assisted; its README warns that artefacts, freezes and audio issues are possible | Install from ZIP or folder via the Files app, or `Android/media/com.sega.sonicunr/UnleashedRecomp/` |
| sm64coopdx Android (ManIsCat2) | Upstream-adjacent maintainer | Requests the user's ROM at startup |

Only download from the GitHub release pages. Mirrors such as Uptodown can lag or be tampered with. A fork that offers to "bake" game data into the APK is a red flag both legally and for security.

### 2.7 Legal notes (general information, not legal advice)

- **How the projects stay clean.** Every major project ships **no game assets** and extracts them from the user's own ROM or disc at first run. Zelda64Recomp, Unleashed and SoH/2S2H all state this in their READMEs.
  - Static recomps are a grey area: the shipped executable contains code mechanically translated from the copyrighted original.
  - Decomps contain human-readable reimplementations of that code.
- **Publisher reactions.** No takedown of Zelda64Recomp, Unleashed, SoH or 2S2H was found through November 2026. Search coverage here was limited, so treat this as "none found", not "none happened".
  - SoH has existed since 2022 with no takedown found.
  - Separately, a leaked GTA VI build was taken down in late November 2026. Never touch it.
- **What the user should do:**
  - Own the original.
  - Dump it yourself, with a cartridge dumper or an Xbox 360 HDD/USB per hedge-dev's instructions.
  - Use only official project releases.
  - Never use pre-patched images or game data from elsewhere.

### 2.8 Per-port guides for the Fold 7 (V = verified from a primary source, U = unverified)

Common Fold 7 settings:

- On the inner screen (2184×1968), run native ports at **native resolution** with a **60 FPS cap**, or **1440×1296** (~0.66×) when thermals bite.
- In Path 1, use 1280×720 borderless as in report 02.
- Enable the Fold's "Full screen" app-aspect option per app (U).

**Zelda 64: Recompiled**

1. (V) Dump your own MM cartridge (US).
2. (V) Install `linkzenic/Zelda64Recomp-Android` from its Releases page (Android 7+).
3. (U) Grant storage, select the ROM, and choose Vulkan (RT64). Start with the system driver; if you see artefacts, try a Banners-Turnip A8xx ≥ v27.0.0-20261129 build through the app's driver option, if the app exposes one. *Corrected 3 Dec 2026 (chain C12.6, S12.10):* not Banners' A8xx zip, which raises compute shared memory to 64 KiB, and Banners writes that conformance tests above 32 KiB fail on an Adreno 830; try a Banners-AIO of Mesa main dated 24 Nov 2026 or later, which keeps Mesa's 32 KiB.
4. (U) Set a 60 FPS cap and native inner-screen resolution.
5. Fallback (U): `Zelda64Recompiled-v1.2.2-Windows.zip` → GameNative Add Custom Game, renderer Vulkan, FEX INTERMEDIATE, AVX left enabled, 1280×720.

**Unleashed Recompiled**

1. (V) Dump the US/EU disc **plus the title update** (and optionally the DLC) from your own Xbox 360.
2. (V) Install SansNope v0.6.1 (Android 10+).
3. (V) "Install game files (.zip / folder)", or copy to `Android/media/com.sega.sonicunr/UnleashedRecomp/`.
4. (U) Use the bundled Adreno driver first, then the system driver; 60 FPS cap.
5. Fallback (U): Windows v1.0.3 in GameNative, Plume set to **Vulkan**.

**A well-supported ReXGlue port, re:Blue (Blue Dragon)**

1. (V) Builds exist since Aug 2026 for Windows, Linux, Deck and macOS, plus a separate Android port.
2. (U) Prefer the Android port. Otherwise use the Windows build in GameNative with the Vulkan path. Supply your own disc image.

**Ship of Harkinian / 2 Ship 2 Harkinian**

1. (V) Install linkzenic SoH 9.3.1, or Darkaxt 9.3.1.1 (dual-screen HUD/touch), or 2S2H 5.0.1-android.2.
2. (V) Pick your ROM; the `.o2r` is generated locally.
3. (U) Use the built-in interpolation for 60 FPS.

**sm64coopdx**

1. (V) Install ManIsCat2 Android v1.5.1 and supply your ROM.
2. (V) For play with PC friends, use Direct Connect or private CoopNet.

---

## 3. Pending questions B1–B14

### B1. Qualcomm driver on the Fold 7

**Answer.** The only public Fold 7 datapoint is **0800.64.8** (bug report, 4 Nov 2026). No public mapping of One UI 8 vs 8.5 firmware build numbers to driver versions was found.

- Samsung's **GameDriver** app (Dec 2020) was shipped as a GPU driver update for selected games on the S20 and Note20, per Samsung Mobile as quoted on Arm's Community blog. Lowyat.NET (14 Dec 2020) lists those games as Call of Duty: Mobile, Black Desert and Fortnite, delivered via Google Play (package `com.samsung.gamedriver.S11Adreno650`). No current Samsung or Qualcomm updatable driver for S25/Fold 7 was found.
- "Newer" Qualcomm drivers circulating for 8 Elite state that they were obtained from the GameHub application's CDN. Do not redistribute them.

**Confidence:** medium.

**Experiment E-B1 (no root):**

```sh
adb shell getprop ro.build.display.id          # firmware build, e.g. F966BXXU…
adb shell getprop ro.build.version.incremental
adb shell dumpsys SurfaceFlinger | grep -i "GLES"   # "…OpenGL ES 3.2 V@0800.xx…"
adb shell cat /sys/class/kgsl/kgsl-3d0/gpu_model
# Vulkan: run vulkaninfo --summary inside Termux (vulkan-tools) WITHOUT a Turnip ICD,
# or use a Vulkan info app; record driverVersion + driverInfo.
```

Record one row per firmware update in `data/drivers.csv`. Decision rule: if the driver changes on a firmware update, rerun the B3 baseline. Automated by the harness's `probe` module.

### B2. Mesa MR !46551

**Answer.** Merged as Mesa main commit **901c006e**, "freedreno/common: fix A8XX VPC position cache size typos", on **20 Nov 2026**. That was one day after d6007622 (19 Nov) introduced the 65×1024 / 48×102 typos.

- Banners-Turnip's v27.0.0-20261120-r4 automated build is built *from* commit 901c006, and its newer release notes say the fix has been in Mesa since 2026-11-20, so its build script now only checks that Mesa has it.
- The README line and the v27.0.0-20261123-r2 note (which says it is not merged yet) are stale.
- `airidosas252/turnip-patches` still says to apply !46551 until it lands, because its base, 6c2135ab766, may predate the merge.
- **First release:** the fix is on main (27.0.0-devel) only, so it will be in the next Mesa feature release branched from main. It was not found in any tagged stable release.

**Confidence:** medium-high. gitlab.freedesktop.org blocks automated reads, so verify locally:

```sh
git fetch origin && git branch -r --contains 901c006e && git tag --contains 901c006e
```

### B3. Controlled GTA V run on Fold 7

**Answer.** None found. **Protocol E-B3:**

- **Fixed:** GameNative 1.4.1, Proton 11 ARM64EC, FEX 2611 INTERMEDIATE, DXVK 3.1.1, Turnip Gen8 V38, 1280×720 borderless, in-game VSync **off**, Normal preset, battery 60–80%, not charging (also run a bypass-charging arm), 25 °C room, phone flat on a wooden surface, inner screen, airplane mode. *Corrected 3 Dec 2026 (chain C14.4, C12.3):* keep GameNative's default DXVK 2.4.1-gplasync for the first runs, then one version per session from cool starts (gplasync 2.7.1-1, then 3.1.1, then 3.2); the driver is Turnip Gen8 V30, as the matrix's correction says.
- **Launch:** `GTA5.exe -benchmark -benchmarkFrameTimes` (the game writes results to `Documents\Rockstar Games\GTA V\Benchmarks\`). Copy them out via GameNative export.
- **Matrix:** 3 drivers (Turnip V38 / Banners ≥ 20261129 / system 0800.64.8 Wrapper) × 2 translators (FEX / Box64 0.4.4) × 2 GPU-floor settings (default / level 8). That is 12 cells × **5 repetitions**, with a 10-minute cool-down to a battery temperature ≤ 32 °C between runs. *Corrected 3 Dec 2026 (chain C5.7, C5.10):* cool with the game closed until the start check passes, never for a fixed time; its battery mark is 35 °C or less, with thermal status 0 and headroom 0.70 or less (`f7 heat check`). Randomize cell order. *Corrected 3 Dec 2026 (chain C12.3, O12.2, C12.6, D11.14, D17.35):* the baseline driver is Turnip Gen8 V30, GameNative's default on this phone, not V38; the one driver A/B is V30 against a Banners-AIO of Mesa main dated 24 Nov 2026 or later (not the A8xx zip), with `nolrz` the same on both and StevenMXZ's R3 optional, A, B, A, B from cool starts ([turnip-adreno830/06](turnip-adreno830/06-test-plan.md)). The phone's own driver is 512.800.39; 0800.64.8 is One UI 9's. It is Legacy's DirectX 11 fallback only.
- **Logging (1 Hz):**

```sh
adb shell 'while true; do date +%s; cat /sys/class/kgsl/kgsl-3d0/devfreq/cur_freq \
 /sys/class/kgsl/kgsl-3d0/gpu_busy_percentage \
 /sys/devices/system/cpu/cpufreq/policy*/scaling_cur_freq; \
 dumpsys thermalservice | grep -A12 "Current temperatures"; sleep 1; done' > run.log
```

- **Metrics:** per-pass average FPS, 1% low, 0.1% low, p99 frame time, FPS at minutes 1/5/10, skin and battery temperature, GPU frequency residency.
- **Decision rule:** a configuration wins if its median pass-4 FPS beats the others by more than both 5% and the inter-run IQR.

### B4. Box64 vs FEX head-to-head

**Answer.** No methodology-documented 8 Elite comparison was found. **Design E-B4:**

- **Workloads:** GTA V benchmark (CPU-bound at 640×360), plus synthetics run under each translator in the same container:
  - 7-Zip `7z b` (integer)
  - an x86-64 AVX2 build of `sysbench cpu`
  - Zelda64Recomp Windows at an uncapped frame rate, with a scripted title loop
  - a shader-compile-heavy first run versus a cached second run
- **Fixed:** same container, driver and resolution; pin to cpu0–7; GPU floor set; disk caches cleared, then measured cold and warm.
- **Repetitions:** 7 per cell. Report the median, 95% bootstrap confidence interval, and crash count.
- **Variants:** FEX (`TSOENABLED` 1/0) vs Box64 (`BOX64_DYNAREC_STRONGMEM` 0/1).

### B5. Oryon features and TSO

**Answer.** From the hrw `arm-socs-table` entry for SM8750, built from submitted `/proc/cpuinfo`:

- **Present:** fp asimd aes pmull sha1/2/3/512 sm3/4 crc32 **atomics** (LSE) fphp asimdhp asimdrdm jscvt fcma **lrcpc** dcpop **ilrcpc** (LRCPC2) asimddp asimdfhm dit **uscat** (LSE2) **flagm** ssbs sb paca pacg dcpodp **flagm2** **frint** (FRINTTS) **i8mm bf16 rng** bti **ecv afp rpres**.
- **Absent:** **sve, sve2** and all SVE sub-features, sme, **lrcpc3**, **wfxt**, dgh, mte. CSSC is not listed.
- The first-gen Oryon in the Snapdragon X Elite reports exactly this flag set. By contrast, the 8 Elite Gen 5 (SM8850) adds SVE2/SME, though at a 128-bit vector length, which doesn't help AVX translation (report 04).
- **Translator use (from source knowledge; medium confidence):**
  - Both FEX and Box64 use LSE atomics for `LOCK` operations.
  - FEX uses LRCPC/LRCPC2 (`LDAPR`/`LDAPUR`) to implement TSO-ordered loads cheaply.
  - LSE2 for unaligned atomics within 16 bytes.
  - FlagM/FlagM2 for x86 flag conversion (`CFINV`, `AXFLAG`).
  - FRINTTS for `CVT*` rounding.
  - AFP for SSE/x87 scalar semantics (the "lazy AFP" fork work).
  - RPRES for `RCPPS`/`RSQRTPS` precision.
  - RNG for `RDRAND`.
  - With no SVE, FEX's 256-bit SVE path is unused.
  - Box64 prints its detected extensions at start (`BOX64_LOG=1`).
- **TSO:** no documented Oryon TSO mode reachable from Android was found. Apple's TSO bit is used by FEX on Asahi through a kernel prctl; Prism on Snapdragon X documents no hardware TSO use.

**Confidence:** medium.

**Experiment E-B5:** `adb shell cat /proc/cpuinfo | grep -m1 Features`, plus `adb shell cat /proc/self/auxv | xxd` (decode HWCAP/HWCAP2). Run FEX with `FEX_HOSTFEATURES` set to disable LRCPC/FlagM one at a time and measure E-B4's synthetics.

### B6. NFL Street Reborn 3.0 and its Dolphin fork

**Answer.**

- Reborn's FAQ lists Windows 10/11 64-bit, Apple-silicon Macs, Steam Deck and 64-bit Linux; Android is not listed. The launcher is 3.0.40.
- The project's 27 Nov 2026 "Thanksgiving Roster Update" post says its launcher and Dolphin fork have features that Xbox Dev Mode cannot support. Frequent updates are delivered through the launcher, which installs them itself.
- Online play (Discord sign-in, Quick/Ranked, Elo, box scores) runs through the launcher.
- **No published source for the fork was found.** Because Dolphin is GPL-2.0-or-later, distributing a modified binary obliges the distributor to offer the corresponding source. Ask them politely via Discord; don't assume bad faith.
- No confirmed report of **3.0** running in Dolphin for Android was found. Pre-3.0 texture/roster packs did work in stock Android Dolphin.
- **If the source were released:** building it for Android would mainly gain auto-updating rosters and online play. It is not worth doing before they publish.

**Confidence:** medium.

**Experiment E-B6:**

1. On a PC, use the 3.0 launcher to produce the patched image from your own disc and copy the `GN7E69` texture folder.
2. Load both in Dolphin for Android 2609b.
3. Record which work: rosters, HD textures, widescreen, menus, a full game. Online is expected to fail.

### B7. Device reliability spread in GameNative data

**Answer.** It can't be settled from public data. No per-session export or public API exposing app version, driver, container or firmware was found, and no developer statement was found.

- **Plausible explanations, untested:** the Fold 7's weak sustained thermals (HotHardware's review measured a drop to 45.4% of the initial score after 20 iterations of 3DMark Wild Life stress, while SlashGear recorded a 64.3% stability score); different default launchers and drivers per user cohort; small samples (S25 Edge n = 51).

**Analysis design (if exportable):** a mixed-effects logistic model, playable ~ device + driver + app_version + preset + (1 | user), with month as a covariate. Report odds ratios with 95% confidence intervals and drop cells with n < 30.

**Controlled design:** borrow or rent an S25 Edge. Run the B3 matrix's best cell on both phones with 10 × 15-minute sessions each, then compare the proportion of sessions ≥ 15 FPS for > 60 s using Fisher's exact test.

### B8. Samsung throttling, coolers, bypass charging

**Answer.** The DroidDeck "~300 MHz after ~10 min" claim was not corroborated by a primary source.

**Protocol E-B8:**

- **Five arms:** (a) app not in Game Booster; (b) app added to Game Booster; (c) (b) + "pause USB power delivery" while charging; (d) (c) + clip-on Peltier cooler; (e) Good Lock Game Booster+ performance profile.
- **Workload:** each arm runs a 30-minute GTA V free-roam loop (or Dolphin NFL Street) with the 1 Hz logger from B3.
- **Primary metric:** GPU frequency residency above 600 MHz in minutes 20–30, plus `dumpsys thermalservice` throttling status and `dumpsys game` / `cmd game` mode.
- **Repetitions and decision rule:** 3 repetitions per arm. GOS throttling is "confirmed" if arm (a) shows a step drop to ≤ 350 MHz at skin temperatures where arm (b) does not.

### B9. Steam GTA V Legacy in GameNative

**Answer.**

- Report 01's claim (download and launch of the Steam copy) and tarikbc's failure (Rockstar would not activate the copy) are compatible. The Steam DRM layer and the **Rockstar Games Launcher sign-in/activation** are separate steps.
- Working flow (U): sign in to Steam in GameNative → install → first launch runs the Rockstar Launcher → sign in to the **Rockstar account already linked to that Steam account** (link it first on a PC or the web) → let it activate. Epic copies follow the same pattern via the Epic integration.
- **Confidence:** medium-low.
- **Test:** three cold launches; log success or failure plus the Rockstar Launcher error code.

### B10. CPU topology and pinning

**Answer.** The 8 Elite for Galaxy (SM8750-AC) runs 2 prime cores at **4.47 GHz** (Android Authority's test notes this is 150 MHz above the standard 4.32 GHz) and 6 performance cores at **3.53 GHz**. GSMArena's Fold7 review adds that its Adreno GPU runs at 1200 MHz rather than about 1100 MHz on the regular variant. The cpufreq layout is *inferred*: policy0 = cpu0–5, policy6 = cpu6–7.

**Masks:**

| Target | Mask |
|---|---|
| Primes | `0xC0` / `6,7` |
| Performance cores | `0x3F` |
| All cores | `0xFF` |
| Wine | `WINE_CPU_TOPOLOGY=8:0,1,2,3,4,5,6,7`, or `6:2,3,4,5,6,7` to keep cpu0–1 free for Android |

- Don't pin GTA V to only the two primes; it is heavily multithreaded.
- adb's shell UID generally cannot change the affinity of another app's process. Instead, pin from inside the container:
  - `start /affinity FC GTA5.exe` in Wine's cmd, or
  - a `taskset -c 2-7` wrapper, or
  - environment variables, which child processes started by Steam or the Rockstar Launcher inherit.
- Whether GameNative's own pinning UI follows launcher-spawned children is **unverified**.

**Verify:**

```sh
adb shell 'for p in /sys/devices/system/cpu/cpufreq/policy*; do echo $p $(cat $p/related_cpus $p/cpuinfo_max_freq); done'
adb shell ps -A -o PID,PSR,NAME | grep -i gta5    # PSR column shows the current core
```

### B11. Dolphin for Android on the A830

**Answer (medium):**

- Custom textures go in the Dolphin user directory's `Load/Textures/GN7E69/`. On Android 16, use Dolphin's own **"Import User Data"** or a SAF-capable file manager rather than `adb push` into `Android/data`.
- **Settings:**
  - Vulkan backend, 2× internal resolution, shader compilation "Asynchronous (Ubershaders)", widescreen hack per Reborn's notes, **Texture Replacement on**, prefetch custom textures on.
  - Driver: the system driver first. If you see glitches, a Turnip A8xx build through Dolphin's driver manager, with `TU_DEBUG=sysmem` behaviour if it is exposed. *Corrected 3 Dec 2026 (chain S19.3, C12.6, S12.10, D19.54, C19.3):* the Turnip is a Banners-AIO of Mesa main dated 24 Nov 2026 or later, or StevenMXZ's Turnip v27.0.0-R3; both say minApi 28, which this phone's Android 16 passes. Install it through Settings › Graphics Settings › GPU Driver › Install driver, with no game running. Not Banners' zip named 'A8xx', whose 64 KiB compute shared memory fails conformance on an Adreno 830. Run it as the last A/B: on Turnip Dolphin drops its Qualcomm colour fix and depth substitute.
- **Verify:** run 3 × 10-minute matches per driver, logging frame times via `dumpsys gfxinfo org.dolphinemu.dolphinemu framestats`. *Corrected 3 Dec 2026 (chain O19.2, D7.14, C7.8):* a 10-minute run is void in the kit's floor test, which judges minutes 2 to the end and needs 20 judged minutes. Run each arm at least 21 minutes from a cool start, unplugged, phone open (`f7 bench --package org.dolphinemu.dolphinemu --target 60 --minutes 21`); one run per arm is a hint, and three alternated runs per arm decide.

### B12. Licences

| Project | Licence | Note |
|---|---|---|
| GameNative | GPL-3.0 | Forks must ship source under GPL-3.0, keep notices, and state changes |
| Zelda64Recomp | GPL-3.0 | Android forks must publish source (linkzenic does) |
| 2 Ship 2 Harkinian | CC0-1.0 | Permissive |
| Dolphin | GPL-2.0-or-later | Affects Reborn's fork |
| Winlator (brunodev85), Ludashi, Unleashed, N64Recomp, ReXGlue, SoH | **Read each repo's LICENSE file**; not re-verified this round | — |

Redistributing a modified launcher requires releasing your source, keeping the licence, and **not** bundling proprietary Qualcomm drivers or game data.

### B13. Status re-checks

- **GTA VI** launched **19 Nov 2026 on PS5 and Xbox Series X|S only**. As of 20–25 Nov, Rockstar had published no PC version, date or requirements.
  - GamesBeat reported on 13 Oct 2026, citing four anonymous sources and updated 18 Nov, a Q1 2027 PC target. That remains a report, not an announcement.
  - On 9 Nov, Take-Two's CEO deferred platform news to Rockstar.
- **Cloud:**
  - Rockstar and Xbox Wire (10 Nov 2026) confirmed day-one Xbox Cloud Gaming for GTA VI on **Xbox One and Xbox Series consoles**. Phones and PC browsers were not named.
  - From 11 Nov 2026, cloud playtime can be bought without Game Pass.
  - PS Plus Premium streaming does not target Android phones.
- **GTA V:** its latest Game Pass run ended **15 Apr 2026**. Official Xbox Cloud Gaming pages exist for GTA V (Xbox One and Series X|S). With an Xbox licence and cloud playtime, it streams in a browser on Android, **including GTA Online**, which the Wine path cannot run. (U: Android-phone playability not personally confirmed.)

### B14. Translation caches

**Answer.**

- FEX's disk cache exists (2609+; `FEX_DISKCACHE=1`). FEX-2611.1 moved SVE/AVX detection from `HostFeatureHash` to `ProcessHash`, so Linux, WoW64 and ARM64EC entries bucket correctly.
- Box64's DynaCache has been available since v0.3.8 and is default-on in 0.4.4.
- Whether GameNative 1.4.1's "shared FEX caching" sets `FEX_DISKCACHE=1`, and where it stores the cache, is **unverified**. No stutter or load-time measurements were found.

**Experiment E-B14:**

1. Inspect the container's environment (`adb shell run-as app.gamenative env`, if debuggable, or the container's env screen).
2. List the cache directory size before and after a run.
3. Run five cold-versus-warm GTA V launches, measuring time-to-menu and the count of frames over 50 ms in the first 60 s.
4. Keep caches on-device. Hash them with the FEX/GameNative version and **never distribute** them: they contain translated game code.

---

## 4. Designs

### 4.1 Runtime-selection architecture

**Decision tree** (*superseded by the ranked ladder in [report 05](05-day-one-system-for-new-recompilations.md), §1*):

1. Is there an **official or reputable open-source Android ARM64 build** of the port? → **Path 4**.
2. Else, is it a **console game** with a mature Android emulator? → **Emulator** (Dolphin, etc.).
3. Else, does a **Windows ARM64 build** exist *and* has a smoke test passed? → **Path 2**.
4. Else, is it a **Windows x64** game or port? → **Path 1** (GameNative). If the port needs AVX, check that the translator exposes it; prefer the Vulkan renderer.
5. Else, if only a **Linux ARM64** build exists → **Path 3**, as an experiment.
6. If it needs anti-cheat or online that Wine can't do → **Cloud** (Xbox Cloud Gaming), if licensed.

**Manifest schema (YAML):**

```yaml
schema: compiler/manifest@1
id: string
title: string
category: [store_pc, recomp_port, decomp_port, win_arm64, android_native, linux_arm64, emulated]
runtime_path: [android_native, gamenative, arm64ec_native, termux_linux, emulator, cloud]
launcher: {name: string, version: string}
container: {wine: string, translator: {name: fex|box64|none, version: string, preset: string}, dxvk: string?, vkd3d: string?}
driver_order: [string]            # tried in order
renderer: string                  # vulkan|d3d12|d3d11|opengl|gles
env: {KEY: value}
resolution: {w: int, h: int}
frame_cap: int
user_supplied: [{kind: rom|disc|install|title_update|dlc, note: string}]
known_issues: [string]
expected: [{metric: string, value: string, source: string, verified: bool}]
```

**Examples:**

```yaml
- id: gtav-legacy
  category: store_pc
  runtime_path: gamenative
  launcher: {name: GameNative, version: "1.4.1"}
  container: {wine: proton-11.0-x-arm64ec, translator: {name: fex, version: "2611-gn-8", preset: INTERMEDIATE}, dxvk: "3.1.1"}
  driver_order: ["Turnip Gen8 V38", "Banners-Turnip A8xx v27.0.0-20261130", "Qualcomm 0800.64.8 (Wrapper)"]
  renderer: d3d11
  env: {WINEESYNC: "1", WINE_CPU_TOPOLOGY: "6:2,3,4,5,6,7"}
  resolution: {w: 1280, h: 720}
  frame_cap: 60
  user_supplied: [{kind: install, note: "own Steam/Epic copy, Rockstar account linked"}]
  known_issues: ["GTA Online blocked (BattlEye)", "in-game VSync Half locks 30 FPS"]
  expected: [{metric: "median FPS (crowd)", value: "32", source: "GameNative Will-it-run, Fold 7, 217 sessions", verified: false}]
- id: zelda64recomp
  category: recomp_port
  runtime_path: android_native
  launcher: {name: "Zelda64Recomp-Android (linkzenic)", version: "0.6.10"}
  driver_order: ["system", "Banners-Turnip A8xx"]
  renderer: vulkan
  resolution: {w: 2184, h: 1968}
  frame_cap: 60
  user_supplied: [{kind: rom, note: "own Majora's Mask US cartridge dump"}]
  known_issues: ["early beta"]
  fallback: {runtime_path: gamenative, build: "v1.2.2 Windows", renderer: vulkan, translator: fex, note: "needs SSE4.1 only (corrected per report 04)"}
- id: unleashed-recomp
  category: recomp_port
  runtime_path: android_native
  launcher: {name: "UnleashedRecomp-Android (SansNope)", version: "0.6.1"}
  driver_order: ["bundled Adreno driver", "system"]
  renderer: vulkan
  frame_cap: 60
  user_supplied: [{kind: disc, note: "US/EU X360"}, {kind: title_update, note: required}, {kind: dlc, note: optional}]
  known_issues: ["possible artefacts, freezes and audio problems"]
  fallback: {runtime_path: gamenative, build: "v1.0.3 Windows", renderer: vulkan, note: "AVX required"}
- id: nfl-street-reborn
  category: emulated
  runtime_path: emulator
  launcher: {name: "Dolphin for Android", version: "2609b"}
  driver_order: ["system", "Turnip A8xx via driver manager"]
  renderer: vulkan
  user_supplied: [{kind: disc, note: "own US NFL Street 2 (GN7E69), patched on PC with the official Reborn launcher"}]
  known_issues: ["online is PC-only", "3.0 on Android unconfirmed"]
```

*Corrected 3 Dec 2026 (GameNative's `DefaultVersion.java` at v1.4.1, `14c5905`; chain D1.28, C12.3, C12.6, D17.35, D11.14, S19.3):* in the `gtav-legacy` example the FEX version is `"2611-gn-7"`, v1.4.1's default for new containers; gn-8 is no longer offered. Its `driver_order` is `["Turnip Gen8 V30", "Banners-AIO of Mesa main, 24 Nov 2026 or later", "System (DirectX 11 fallback only)"]`: never Banners' A8xx zip, and 0800.64.8 is One UI 9's driver, not this phone's 512.800.39. In the `zelda64recomp` example the Turnip entry is a Banners-AIO of 24 Nov 2026 or later, and in the `nfl-street-reborn` example a Banners-AIO of that date or StevenMXZ's R3, run last; not Banners' zip named 'A8xx'. The kit's real manifests are in [`kit/manifests/`](../kit/manifests/). *Corrected 3 Dec 2026 (chain C14.4, C7.3, L7.21, D7.8, D13.56):* in the `gtav-legacy` example `dxvk` is `"2.4.1-gplasync"`, GameNative's default, kept for the first runs before one version per session; `frame_cap` is 30, set with GameNative's FPS limiter from the first minute; and the known issue "in-game VSync Half locks 30 FPS" does not hold as written: Half presents each frame twice, so it gives 30 only on a 60 Hz path and may give 60 under Gamescope, so turn the game's VSync off. `WINEESYNC: "1"` finds no esync in GameNative's Proton 11.0-2, so it does nothing; leave ntsync on.

### 4.2 Extended harness

**Architecture.** A host-side Python CLI (`compiler-bench`) drives adb:

- `probe`: device, firmware, driver, cpufreq, cpuinfo.
- `deploy`: manifest → launcher configuration.
- `run`: launch via `am start` or the launcher's intents; benchmark arguments.
- `sample`: a 1 Hz sampler.
- `collect`: pulls benchmark files.
- `report`: produces outputs.
- Plug-ins: `gtav`, `recomp` (title-loop timers, `vkreq` extension check against `vulkaninfo` JSON), `dolphin`, `inventory` (scrapes GitHub release APIs for versions and dates).

**Data sources (root needed?):**

| Source | Root needed? |
|---|---|
| `dumpsys SurfaceFlinger --latency <layer>` | No |
| `dumpsys gfxinfo <pkg> framestats` | No |
| `dumpsys thermalservice` | No |
| `/sys/class/kgsl/kgsl-3d0/{devfreq/cur_freq,gpu_busy_percentage}` | Usually readable without root; verify per firmware |
| `/sys/devices/system/cpu/cpufreq/policy*/scaling_cur_freq` | No |
| `logcat -b main,system`, filtered for `lmkd`, `PhantomProcess` and `Killing` | No |
| Phantom-process limits (`settings put global settings_enable_monitor_phantom_procs false`, Android 14+ developer option) | No |

**Outputs:** JSONL samples, CSV per run, a Markdown summary per experiment, and a `results/index.json` used to update manifests' `expected` fields.

**Pass/fail:**

- **Pass:** median FPS ≥ target, 1% low ≥ 0.5 × median, no crash, and no lmkd/phantom kill in 30 min.
- **Thermal fail:** GPU frequency below 50% of the minute-1 level at minute 20.

**Experiments wired in:** E-B1, B3, B4, B5, B7, B8, B10, B14, A4 (`BOX64_AVX` / FEX feature sweep) and B6/B11 (Dolphin).

### 4.3 Updated roadmap

*Superseded:* the phased roadmap in [report 05](05-day-one-system-for-new-recompilations.md), §6.4 replaces this list, and report 04 dropped item 8.

1. **Config pack + harness** (unchanged #1), now with the manifest schema and Path 4 APK support.
2. **NEW: a recomp/decomp port catalogue with native-APK-first selection.** This is the cheapest big win for "run recompiled".
3. GameNative patches: launcher-aware pinning via `WINE_CPU_TOPOLOGY` inheritance, thermal-aware pacing, Samsung fixes.
4. A830 Turnip testing and upstreaming (B2 is resolved; next, track the 27.0 release).
5. Local translation-cache tooling (B14 experiments first).
6. **NEW: AVX-on-NEON cost study for recompiled ports** (E-A4). It feeds FEX/Box64 upstream issues.
7. FEX ARM64EC micro-optimisations (lazy AFP).
8. Profile-guided AOT translator on FEX (moved down: recomp ports already deliver AOT-native code via Path 4).
9. GameCube static-recomp experiment (moved down; NFL Street Reborn is served by Dolphin).

---

## 5. Remaining open questions and risks

**Open (needs on-device testing):**

- Fold 7 driver per firmware (E-B1).
- GTA V controlled numbers (E-B3).
- Box64 vs FEX (E-B4).
- GOS throttling (E-B8).
- cpufreq numbering (B10).
- Whether GameNative's shared cache enables `FEX_DISKCACHE` (E-B14).
- AVX translation cost for recomps (E-A4).
- Reborn 3.0 offline in Android Dolphin (E-B6).

**Risks:**

- Unofficial APKs are trust-sensitive and some are AI-assisted. Prefer forks that publish provenance and hashes.
- A8xx Turnip remains experimental.
- Static recompilations sit in a legal grey area.
- GTA VI PC timing is rumour.
- Never use leaked GTA builds or the circulating "GTA 6 PC" downloads.

**Key primary sources used (by repository or publisher):**

- Project repos and release pages: Zelda64Recomp/Zelda64Recomp releases and README; hedge-dev/UnleashedRecomp README and releases; HarbourMasters/2ship2harkinian; coop-deluxe/sm64coopdx releases.
- FEX-Emu release notes FEX-2611 / 2611.1 and the FEXCore README; ptitSeb/box64 USAGE and CHANGELOG.
- The412Banner/Banners-Turnip README and releases (v27.0.0-20261120-r4, -20261123-r2, -20261130).
- hrw/arm-socs-table; lfdevs/mesa-for-android-container and termux-packages issue #24.
- Android ports: linkzenic/Shipwright-Ports; Darkaxt Shipwright dual-screen; linkzenic/Zelda64Recomp-Android; SansNope/UnleashedRecomp-Android; ManIsCat2/sm64coopdx.
- nflstreetreborn.com FAQ and its 27 Nov 2026 blog post.
- Rockstar Newswire and Xbox Wire (10 Nov 2026); GamesBeat (13 Oct 2026, reported).

---

## Sources

**Drivers, Mesa and Termux**
- [Banners-Turnip (repository)](https://github.com/The412Banner/Banners-Turnip)
- [Banners-Turnip releases](https://github.com/The412Banner/Banners-Turnip/releases)
- [Banners-Turnip release v27.0.0-20261120-r4](https://github.com/The412Banner/Banners-Turnip/releases/tag/v27.0.0-20261120-r4)
- [Banners-Turnip release v27.0.0-20261123-r2](https://github.com/The412Banner/Banners-Turnip/releases/tag/v27.0.0-20261123-r2)
- [Banners-Turnip release v27.0.0-20261129](https://github.com/The412Banner/Banners-Turnip/releases/tag/v27.0.0-20261129)
- [airidosas252/turnip-patches](https://github.com/airidosas252/turnip-patches)
- [lfdevs/mesa-for-android-container](https://github.com/lfdevs/mesa-for-android-container)
- [lfdevs/termux-packages issue #24 (A830 artefacts under Termux-X11)](https://github.com/lfdevs/termux-packages/issues/24)
- [sabamdarif/termux-desktop issue #244](https://github.com/sabamdarif/termux-desktop/issues/244)
- [PickleHik3/tlstore issue #16](https://github.com/PickleHik3/tlstore/issues/16)

**CPU features and SoC documentation**
- [Qualcomm: Snapdragon 8 Elite Mobile Platform product brief (PDF)](https://docs.qualcomm.com/doc/87-83196-1/87-83196-1_REV_D_Snapdragon_8_Elite_Mobile_Platform_Product_Brief.pdf)
- [OpenBenchmarking: Snapdragon X Elite (Oryon)](https://openbenchmarking.org/s/Snapdragon+X+Elite+X1E78100+Qualcomm+Oryon)
- [Tecnobits: Snapdragon 8 Elite Gen 5](https://tecnobits.com/en/Snapdragon-8-Elite-Gen-5:-This-is-the-new-high-end-brain./)

**Translators (FEX, Box64)**
- [FEX-2611 release](https://github.com/FEX-Emu/FEX/releases/tag/FEX-2611)
- [FEX-2611.1 release](https://github.com/FEX-Emu/FEX/releases/tag/FEX-2611.1)
- [FEX-2611.1 release coverage](https://www.linuxcompatible.org/story/fex26111-stable-patch-ships-with-codecache-rework-and-steam-frame-crash-fix)
- [sebsth/FEX downstream build (FEX-2611 + upstream main)](https://github.com/sebsth/FEX/releases/tag/FEX-2611-pidfd-73cf0bc32)
- [Box64 releases](https://github.com/ptitSeb/box64/releases)
- [Box64 manual page (Debian)](https://manpages.debian.org/testing/box64/box64.1.en.html)
- [Box64 v0.3.8 release](https://box86.org/2025/10/new-box64-v0-3-8-released/)

**GameNative**
- [arda.pw: installing non-Steam games in GameNative](https://arda.pw/posts/installing-non-steam-games-android-gamenative/)

**Ports (official repositories and references)**
- [hedge-dev/UnleashedRecomp](https://github.com/hedge-dev/UnleashedRecomp)
- [hedge-dev/UnleashedRecomp releases](https://github.com/hedge-dev/UnleashedRecomp/releases)
- [DeepWiki: UnleashedRecomp](https://deepwiki.com/hedge-dev/UnleashedRecomp)
- [PCGamingWiki: Unleashed Recompiled](https://www.pcgamingwiki.com/wiki/Unleashed_Recompiled)
- [coop-deluxe/sm64coopdx releases](https://github.com/coop-deluxe/sm64coopdx/releases)
- [Wikipedia: Ship of Harkinian](https://en.wikipedia.org/wiki/Ship_of_Harkinian)

**Android builds named in this report**
- [linkzenic/Zelda64Recomp-Android](https://github.com/linkzenic/Zelda64Recomp-Android)
- [SansNope/UnleashedRecomp-Android](https://github.com/SansNope/UnleashedRecomp-Android)
- [linkzenic/Shipwright-Ports](https://github.com/linkzenic/Shipwright-Ports)
- [linkzenic/Shipwright-Ports releases](https://github.com/linkzenic/Shipwright-Ports/releases)
- [Darkaxt: Shipwright Android dual-screen 9.3.1.1](https://github.com/Darkaxt/Shipwright-Android-Dual-Screen-Bleeding-Edge/releases/tag/9.3.1.1)
- [ManIsCat2/sm64coopdx releases](https://github.com/ManIsCat2/sm64coopdx/releases)
- [ManIsCat2/sm64coopdx Android v1.5.1](https://github.com/ManIsCat2/sm64coopdx/releases/tag/Av1.5.1)

**ReXGlue and port trackers (information only; download ports from the projects' own GitHub releases)**
- [daily.dev: interview on ReXGlue](https://daily.dev/posts/interview-how-rexglue-is-bringing-the-xbox-360-into-the-static-recompilation-era-wr2cw38f6)
- [abit.ee: ReXGlue Xbox 360 static recompilation](https://abit.ee/en/games/rexglue-xbox-360-static-recompilation-emulation-pc-port-powerpc-c-en)
- [Recompendium: ReXGlue](https://recompendium.com/en/tool/rexglue/)
- [AllRecomps: Xbox 360](https://allrecomps.com/consoles/xbox-360/)
- [HeldGames: Xbox 360 recompiled games list](https://heldgames.com/guides/xbox-360-recompiled-games-list)
- [IsItPorted: Sonic Unleashed on PC](https://isitported.com/games/sonic-unleashed/pc/)
- [RecompHub: Majora's Mask](https://recomphub.com/games/the-legend-of-zelda-majora-s-mask)
- [Mac Games List: 2 Ship 2 Harkinian](https://www.macgameslist.com/decompiled-games-mac/2-ship-2-harkinian)

**GTA status and cloud**
- [Xbox: GTA V cloud gaming page](https://www.xbox.com/en-us/play/games/bpj686w6s0nh)
- [Xbox: GTA V (Xbox Series X/S) cloud gaming page](https://www.xbox.com/en-us/play/games/grand-theft-auto-v-xbox-series-x%7Cs/9nxmbtb02zsf)
- [Hone: GTA 6 PC release date](https://hone.gg/blog/gta-6-pc-release-date)
