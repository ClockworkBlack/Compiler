# Running Windows PC Games on a Galaxy Z Fold 7: Recompile, Translate, Emulate or Stream? (GTA V, GTA VI, "NFL Street 2026")

> **Status on 3 December 2026.** [STATE.md](STATE.md) has what is true now; where it and this report disagree, STATE.md wins. Later work overturned these claims made here; the [corrections log](../README.md#corrections-log) gives the current position for each:
> - Expect clocks to fall within about 10 to 15 minutes (10 to 20 in report 01) (corrected by report 12)
> - In-game "VSync Half" locks 30 fps (corrected by FPS research 04, 05)
> - Clocks fall after about 10–15 (or 10–20) minutes (corrected by FPS research 02)
> - Test a clip-on cooler on the cover side; a cooler helps a lot (corrected by FPS research 02)
> - Bypass charging needs the app in Gaming Hub and belongs in the best setup (corrected by FPS research 02)
> - GameNative's crowd data is self-reported (corrected 3 December 2026: play sessions the app records)
> - Samsung's GOS may throttle sideloaded apps (unverified) (corrected by FPS research 02)
> - Population Variety and Texture Quality are frame-rate levers in GTA V (corrected by FPS research 04)
> - GTA V Enhanced is experimental (and, in the kit notes, the edition that may start) (corrected by FPS research 04)
> - On black screens or corruption, switch from Turnip to the system (Qualcomm) driver: for DirectX 11 games only, not for DirectX 12 games that need 12_0 (corrected by the Adreno 830 report)

> Research report compiled on November 30, 2026. Lightly edited for this repository: a few long quotations were shortened or paraphrased, and the source list was appended at the end. General information, not legal advice.

> **Corrections applied on November 30, 2026.** Later reports showed that several assumptions in this one were wrong or out of date. They are fixed in place below, and each fix is marked "Corrected". The main changes:
> - GTA V's "~30 FPS ceiling" is mostly a configuration artefact (the game's default "VSync Half" setting), not a hard limit of x86-to-ARM translation ([report 02](02-cutting-edge-fixes-build-vs-use-roadmap.md), §3.2 and §4.7).
> - The recommended GTA V stack is now GameNative v1.4.1 with an ARM64EC Proton 11 container and FEX, with the game's VSync off (report 02, §1).
> - Adreno 830 driver support has improved since XDA's May 2026 test, and the Vortek wrapper is now a last resort (report 02, §2).
> - NFL Street Reborn's pre-3.0 release has been shown running in official Dolphin for Android (report 02, §5; [report 03](03-running-recompiled-ports-and-open-questions.md), B6).
> - The GTA V notes on Xbox Cloud Gaming and on signing in with a Steam copy are updated (report 03, B9 and B13).

You can't legally recompile a closed-source Windows game like GTA V into a native Android APK. Running your own PC copy of GTA V on a Galaxy Z Fold 7 through a Winlator-style compatibility app (GameNative is the best choice right now) does work: expect story mode only, sometimes unstable, and no GTA Online. *Corrected:* the crowd-sourced median is about 30 FPS, but [report 02](02-cutting-edge-fixes-build-vs-use-roadmap.md) found that much of that figure comes from the game's default "VSync Half" setting. With the right configuration, plan for 40–50 FPS bursts and a 30–40 FPS sustained cap (an estimate; no controlled Fold 7 run exists yet). GTA VI has no Windows build to translate at all. "NFL Street 2026" doesn't exist as an EA game, but the NFL Street series plays well on the Fold 7 through console emulators.

## TL;DR

- **GTA V: partly feasible.** Use GameNative 1.4.x with the Steam copy of GTA V *Legacy*. On its compatibility database the Fold 7 shows a median of 32 FPS, and 67% of 217 sessions were "playable" (a low bar: 15+ FPS for 60+ seconds). *Corrected:* that median partly reflects the game's default 30 FPS VSync lock, and the best-known stack is now GameNative v1.4.1 with an ARM64EC Proton 11 container and FEX (see [report 02](02-cutting-edge-fixes-build-vs-use-roadmap.md)). Story mode only, because BattlEye blocks GTA Online under Wine. You need the 512 GB or 1 TB model, since Legacy needs 125 GB (Enhanced needs 105 GB on an SSD).
- **GTA VI: not feasible locally.** It launched on November 19, 2026 for PS5 and Xbox Series X|S only. There's no PC version, and a PC release in Q1 2027 is only a GamesBeat report from anonymous sources. Xbox Cloud Gaming streams it only to Xbox consoles, not phones. On the Fold 7 the only legitimate route is PS Remote Play or Xbox Remote Play from a console you own.
- **"NFL Street 2026": no such EA game.** The closest thing is *NFL Street Reborn*, a free fan mod of NFL Street 2 (version 3.0 released September 12, 2026, for PC via the Dolphin emulator). The original NFL Street 1–3 (2004–2006) were never released on PC. They run well on the Fold 7 through NetherSX2/ARMSX2 (PS2), Dolphin (GameCube) or PPSSPP (PSP) using discs you dump yourself.

---

## Key Findings

### Verdict per game

| Game | Windows build exists? | Feasible on Fold 7? | Best route | Expected result |
|---|---|---|---|---|
| **GTA V** (2013/2025) | Yes: Legacy (DX11) and Enhanced (DX12, March 4, 2025) | **Partly** | GameNative v1.4.1 with an ARM64EC Proton 11 container and FEX; GTA V Legacy at low settings and 720p; in-game VSync off; a 30–40 FPS cap set in the launcher (*corrected per report 02*) | ~30 FPS crowd median, partly a VSync artefact; 40–50 FPS bursts are plausible; sessions often unstable; story mode only |
| **GTA VI** (Nov 19, 2026) | **No** (PS5/Xbox Series only) | **Not locally** | PS Remote Play / Xbox Remote Play from your own console | Console-quality picture streamed over Wi-Fi; latency depends on your network |
| **"NFL Street 2026"** | No such game. NFL Street 1–3 were console-only | **Yes (via emulation)** | NetherSX2/ARMSX2 (PS2) or Dolphin (GameCube) with your own disc dumps; NFL Street Reborn officially targets PC/Dolphin | Full speed with upscaling headroom on Snapdragon 8 Elite |

### Comparison of approaches

| Approach | Feasibility for GTA V | Expected performance | Effort | Legality |
|---|---|---|---|---|
| **True static recompile / native port to ARM64 APK** | Not realistic | Would be best, if it existed | Years of expert reverse engineering | Violates Rockstar ToS §2.3; Take-Two DMCA'd every recent attempt |
| **Winlator-style layer (GameNative, GameHub Lite, Winlator)** | **Works, with caveats** | ~30 FPS crowd median at low settings, partly a VSync artefact (*corrected per report 02*); throttles after a few minutes in the thin Fold 7 | Moderate (GameNative) to high (Winlator forks) | Legal for a copy you own; story mode only |
| **Single-APK bundle (game + preconfigured container)** | Technically possible for personal use | Same as above | High | Personal backup is a grey area; **distributing it is copyright infringement** |
| **Console emulation (NFL Street)** | N/A for GTA V | Full speed for PS2/GC/PSP-era games | Low | Legal only with self-dumped discs/BIOS |
| **Streaming (Remote Play, Steam Link/Moonlight, cloud)** | **Best quality** if you own a PC or console | Native quality, adds network latency | Low | Fully legal |
| **Official mobile port** | **Doesn't exist** for GTA V or GTA VI | N/A | N/A | N/A |

---

## Details

### 1. Status of each game (verified late November 2026)

**GTA VI**
- **Launch:** GTA VI came out on **November 19, 2026, on PS5 and Xbox Series X|S only**. Rockstar's support page gave a midnight-local-time release on that date in every region, for both consoles.
- **Sales:** Take-Two and Rockstar reported **$3.79 billion in first-day sales** and **32.5 million copies** sold by launch day. Alinea Analytics estimated **44.9 million** copies after launch weekend; that figure is a third-party estimate.
- **PC version:**
  - **None has been announced.** GamesBeat reported a **Q1 2027** PC target, citing four unnamed industry sources, and Rockstar has not commented.
  - Take-Two CEO Strauss Zelnick explained the console-only launch by saying Rockstar wanted to serve its core audience first.
  - For context, GTA V reached PC on April 14, 2015, about 19 months after its September 17, 2013 console launch and after three delays, and Red Dead Redemption 2 about 13 months after.
- **What this means for recompiling:** there's no Windows executable to translate, recompile or run in Winlator. Any "GTA 6 PC/APK download" is a scam or malware.
- **The leaked-build "ports":**
  - Leaked Xbox Series files circulated on November 20, 2026.
  - Project Leonida, which presented itself as a native PC recompilation of the game's Xbox version, appeared on GitHub the next day.
  - On **November 24, 2026** a Take-Two DMCA notice removed it along with its entire fork network: **3,007 repositories**.
  - Take-Two called the "bring your own files" disclaimer "intentionally misleading," because installed Xbox games stay encrypted and only the leaked files could be used.
  - Don't touch these projects. They depend entirely on stolen files.
- **Cloud and remote options:**
  - **Xbox Cloud Gaming** carries GTA VI from launch (the stream uses Xbox Series S graphics settings), but Rockstar and Xbox limit it to **Xbox One and Xbox Series X|S consoles**. Phones and PC browsers are excluded.
  - Rockstar confirmed **Remote Play on both PlayStation and Xbox**. That's the legitimate way to play on a Fold 7, from a console you own on your home network.
  - One secondary guide (cloudloadout.com) says PS Plus Premium streaming works for GTA VI on PS5 and PlayStation Portal only. This could not be confirmed with Sony, and either way it doesn't include Android phones.

**"NFL Street 2026"**
- **No EA product by that name exists.** EA's 2026 football games are:
  - **Madden NFL 27**: August 13, 2026, on PS5, Xbox Series X|S, Nintendo Switch 2 and PC.
  - **EA Sports College Football 27**: July 9, 2026, on PS5, Xbox Series X|S and, for the first time, PC.
  - Neither is an arcade-style "Street" game, and neither has a native Android version. Running Madden 27 PC through a Winlator-style app would be far harder than GTA V: it's a Frostbite game with online modes and EA's account and anti-cheat stack.
- **What you probably mean is NFL Street Reborn.**
  - It describes itself as a free mod of the EA Big classic NFL Street 2, with updated rosters, remastered graphics and online play.
  - Version 3.0 was announced for **September 12, 2026**, for PC through the Dolphin emulator.
  - It has a Windows download, macOS and Steam Deck install guides (October 12, 2026), and kept updating rosters through a Thanksgiving update on November 27, 2026.
  - It's an unofficial fan project and states that it isn't affiliated with or endorsed by the NFL, the NFLPA or Electronic Arts.
  - No Android build is officially documented. *Corrected:* a community guide shows the pre-3.0 release running in official Dolphin for Android, using the patched image and texture folder produced by the PC launcher ([report 02](02-cutting-edge-fixes-build-vs-use-roadmap.md), §5). Version 3.0 on Android is still unconfirmed, and online play stays PC-only ([report 03](03-running-recompiled-ports-and-open-questions.md), B6).
- **The original series (all console-only; none ever came to PC):**

| Game | Release | Platforms |
|---|---|---|
| NFL Street | Jan 13, 2004 | PS2, Xbox, GameCube |
| NFL Street 2 (PSP: *Unleashed*) | Dec 2004 / PSP Mar 2005 | PS2, Xbox, GameCube, PSP |
| NFL Street 3 | Nov 2006 | PS2, PSP only |

**GTA V on PC**

| | **Legacy** | **Enhanced** (released March 4, 2025) |
|---|---|---|
| Graphics API | DirectX 11 (also DX10/10.1) | DirectX 12, ray tracing, DLSS/FSR, DirectStorage |
| Storage (Steam, Nov 2026) | 125 GB | 105 GB, **SSD required** |
| Min RAM | 4 GB | 8 GB |
| Min GPU | GeForce 9800 GT / Radeon HD 4870 | GTX 1630 / RX 6400 (4 GB) |
| Min CPU | Older quad-core | Core i7-4770 / FX-9590 |
| Translation path on Android | DXVK (DX11→Vulkan), the most mature path | VKD3D-Proton (DX12→Vulkan), heavier and less mature on Adreno 830 |

- **Account and launcher:** both editions need a Rockstar Games account, the Rockstar Games Launcher and periodic online entitlement checks, even when bought on Steam or Epic.
- **GTA Online on Linux and Wine:** BattlEye arrived on PC on September 17, 2024. Rockstar's FAQ says "Steam Deck does not support BattlEye for GTA Online"; story mode still works there, GTA Online doesn't.
  - BattlEye supports Proton/Linux on an opt-in basis, and Rockstar has not opted in.
  - The same restriction applies to every Wine/Box64 stack on Android. **Plan for story mode only.**

### 2. Can a closed-source x86-64 Windows game be "recompiled" into an ARM64 APK?

**How the four techniques differ**

| Technique | What it does | Examples | Applies to GTA V? |
|---|---|---|---|
| **Static recompilation** | Translates the whole shipped machine code into C/C++ once, ahead of time, then compiles it natively with a hand-built runtime that replaces the original OS and hardware | N64Recomp (Zelda 64: Recompiled), XenonRecomp/XenosRecomp (Unleashed Recompiled), ReXGlue | No practical tool exists for a large, protected x86-64 Windows game |
| **Dynamic binary translation** | Translates x86-64 to ARM64 while the game runs and caches the result; Wine supplies the Windows API, DXVK/VKD3D-Proton translate Direct3D to Vulkan | Box64, FEX-Emu, used inside Winlator, GameNative, GameHub, DroidDeck | **Yes, this is the working route** |
| **Decompilation / reimplementation** | Rebuilds readable source code by hand, then ports it | re3/reVC (GTA III/VC), Super Mario 64 PC port | Not realistic for GTA V; legally fatal for GTA projects |
| **Official port** | The rights holder recompiles from real source | GTA III/VC/SA/LCS/Chinatown Wars mobile, Trilogy DE | No GTA V/VI mobile version exists |

**Why static recompilation works for console games but not for GTA V**
- **The targets are different.** N64Recomp and XenonRecomp target fixed console hardware with a small, known OS and hardware interface.
  - Unleashed Recompiled needed its own recompiler, a separate shader recompiler (Xenos→HLSL), an Xbox 360 kernel translation layer and a graphics abstraction layer just for **one** game.
  - XenonRecomp's own README says its output is "not very human-readable" and won't work correctly without a runtime behind it.
- **GTA V is a far bigger target.** It's a huge x86-64 Windows binary on Rockstar's RAGE engine and depends on a wide Windows/DirectX API surface: D3D11 or D3D12, XAudio, networking, the Rockstar launcher and Social Club.
  - It's also widely reported to ship with commercial anti-tamper obfuscation (Arxan), which deliberately defeats static analysis.
  - A static recompiler would have to rebuild all of that and still need Wine-equivalent runtime layers. The dynamic-translation stack already does that job and is maintained by large communities.
- **The legal exposure is severe.** Rockstar's terms of service §2.3 bar decompiling, reverse engineering, deriving source code from or making derivative works of its games. Take-Two enforces this:
  - **re3/reVC (GTA III/Vice City):** DMCA'd in 2021, restored after a counter-notice, then Take-Two sued the developers in September 2021. On April 3, 2023 a stipulation dismissed the claims against the four named developers with prejudice after a settlement whose terms were not disclosed, and the projects never returned to GitHub.
  - **Native GTA V Android port by "Paralympics Productions":** shut down by a Take-Two cease-and-desist in September 2026. The developer confirmed it also ended their Nintendo Switch build.
  - **November 18, 2026:** four Take-Two DMCA notices hit unofficial GTA V ports built from a mysterious WebAssembly build of the game that surfaced in October 2026 (its origin was never confirmed):
    - *Muguet* (iOS/macOS, 263 forks)
    - *glue5* (iOS/macOS/Android/Windows runtime, 349 forks)
    - *gta5mobile-android* (APK downloads, 14–16 forks)
    - *PlayGTA5* (whose October 9 release allegedly held the full 21.2 GB game)
  - Take-Two's position, repeated in every notice: "bring your own files" disclaimers "do not automatically shield developers from secondary copyright liability."
  - **November 24, 2026:** Leonida (the GTA VI recompilation) and 3,007 repositories were removed.

**Bottom line:** you can't produce a "recompiled GTA V APK" yourself. The only ones that have existed came from unauthorized builds and were taken down.

**Official mobile GTA games**
- **GTA III, Vice City, San Andreas, Liberty City Stories and Chinatown Wars** have official Android releases.
- **GTA: The Trilogy – Definitive Edition** came to mobile through Netflix Games on December 14, 2023.
  - GTA III and Vice City left Netflix on December 13, 2024.
  - San Andreas DE followed in December 2025, when Netflix added Red Dead Redemption.
  - They remain available as paid Play Store purchases, and reportedly in Rockstar's GTA+ catalog.
- **There is no official GTA V or GTA VI mobile version, and none has been announced.**
- **Scam warning:** treat any "GTA 5 APK," "GTA 6 APK," "GTA 6 PC download," "early access key" or "highly compressed/lite GTA 5" as piracy, malware or both. Several SEO guide sites that rank for "GTA 5 Android" push repacked "24 GB/43 GB lite" builds; avoid them.

### 3. Winlator-style compatibility layers in late 2026

**How they work.** Every app below layers the same pieces:
- **Wine/Proton** for the Windows API
- **Box64 or FEX-Emu** for x86-64→ARM64 CPU translation
- **DXVK** (D3D9–11→Vulkan) and **VKD3D-Proton** (D3D12→Vulkan), or WineD3D/OpenGL wrappers
- **A Vulkan driver:** Mesa **Turnip** (open source, for Adreno), Qualcomm's system driver, or wrappers such as Vortek

| App | What it is | Status (Nov 2026) | Trust / privacy | Fit for Fold 7 (Adreno 830) |
|---|---|---|---|---|
| **GameNative** (formerly a fork of Pluvia) | Open-source (GPL-3.0) Steam/Epic/GOG/Amazon front end running games through a Winlator-based container; auto-applies community configs | **v1.4.0 (Nov 5, 2026)**; v1.4.1 followed on Nov 25, 2026 (*corrected per report 02*); gamescope is now the default on Adreno; default Proton 11.0-2; v1.3.0 added headless Steam plus Rockstar and EA support | Open source; sends anonymous PostHog analytics (launches, session length, average FPS, container settings), and feature analytics can be switched off | **Top pick.** Bundles Turnip, has Fold 7–specific GTA V data, and supports Rockstar titles owned on Steam |
| **Winlator (official, brunodev85)** | The original Wine + Box64 container app | **v11.2.0 beta (Aug 19, 2026)**: Steam memory-saving option, run-as-foreground-service option, updated Turnip | Open source; get it only from the official GitHub | Works, but a YouTube test on an S25 Ultra called GTA V "completely unplayable" on official Winlator 11 |
| **Winlator Ludashi** (StevenMXZ, from Pipetto-crypto's Bionic fork) | Bionic-libc fork with Unity/Unreal fixes and experimental VKD3D | Active; passed ~1.1k GitHub stars by Aug 31, 2026 | Open source | The community's usual recommendation for 8 Elite among the forks; for tinkerers |
| **Winlator Cmod** (coffincolors; Stredohori builds) | Fork with controller and renderer tweaks plus package-name spoofing variants | Stredohori's build repo was **archived May 12, 2026**; the activity pattern is bursty | Open source | Use only if a guide calls for it |
| **GameHub** (GameSir) | Closed-source launcher with built-in Steam and its own "GameFusion" layer | v6.3.2 (Oct 21, 2026); on Google Play; 5 million users (70–80% in China) as of November 2025, per The Memory Core | **Concerns:** the original APK requested location, mic, camera and contacts and bundled Firebase, Umeng and JPush trackers; developers accuse GameSir of reusing open-source code without attribution | Fast on 8 Elite in some tests, but a privacy trade-off |
| **GameHub Lite** (community rebuild, now maintained by Producdevity) | GameHub reverse-engineered with trackers and extra permissions removed, plus offline support | Community-maintained | Legally murky: it's a patched proprietary app | The only thing that worked in XDA's May 2026 test, though on a Fold 5 (8 Gen 2) |
| **DroidDeck** | Runs Valve's real Steam client (Big Picture) with ARM64 Proton plus FEX | New (first coverage Oct 2026), 0.x releases; v0.7.11 added EA, Ubisoft and Rockstar launchers | Open source (GPL-3.0) | Supports Adreno 8xx; promising but less mature |
| **Mobox / Box64Droid** | Older Termux-based setups | Overtaken by the apps above; their status was not re-checked | Open source | Not recommended for a new setup |

**GPU drivers on the Adreno 830 (Snapdragon 8 Elite for Galaxy)**
- **This is the weak point.** In May 2026, XDA's Adam Conway found that mature Turnip builds "don't cover the Elite's Adreno 830 in the same reliable way," so upstream Winlator doesn't work out of the box.
  - His recommended workaround was the Vortek wrapper. *Corrected:* that finding is out of date. Adreno 830 support landed in upstream Mesa 26.1.0 on May 6, 2026, community A8xx Turnip builds now carry A830-tested fixes, and Vortek is a last resort ([report 02](02-cutting-edge-fixes-build-vs-use-roadmap.md), §2).
  - He described GameHub, Eden and Winlator as very inconsistent on Snapdragon 8 Elite–series chips. He also noted that devices with the same SoC can behave differently on different OEM software.
- **By November 2026 Adreno 8xx support is still labelled experimental.**
  - Rob Clark (Qualcomm engineer, long-time Mesa contributor) has been landing a8xx work upstream.
  - Automated community builds such as *Banners-Turnip* ship a separate **"A8xx (experimental)"** package for Adreno 810–840, reporting Vulkan 1.4.368 on recent builds.
  - Their notes list A830-specific bugs, for example compute-shader subgroup math returning wrong results with one config change, and a VPC cache-size typo that hung apps on Adreno 8xx and was fixed around November 20, 2026.
- **What this means for you:**
  - Prefer an app that bundles a tested A8xx Turnip (GameNative does).
  - Fall back to the Qualcomm system driver if Turnip glitches.
  - Expect to try several drivers. One AYN Odin 3 (8 Elite) owner tried 20+ Turnip versions for GTA V, and some raised FPS but added graphical glitches.
  - XDA's Fold 5 tester hit a One UI 8.5 problem that was fixed by switching to `turnip_v26.2.0_b3`. Samsung firmware updates can break a working setup.

**Can you package GTA V plus a preconfigured container into one APK for personal use?**
- **Technically, yes.** Winlator (listed as LGPL-2.1 by third-party guides; check the license file in the official repository) and GameNative (GPL-3.0) are open source. You can fork one, preconfigure a container (Box64 preset, DXVK version, Turnip driver, launch arguments) and set it to auto-launch a game EXE.
- **Don't embed 105–125 GB of game data in the APK itself.** The practical design is a small launcher APK plus game files in app-specific or shared storage, installed by Steam inside the container or copied over from your PC, the same way Android games handle large OBB/asset packs.
- **Legally, distribution is the line.**
  - Rebuilding GPL/LGPL code is allowed if you comply with the license (source availability, notices).
  - Any package containing Rockstar's files that you share with anyone is copyright infringement. Take-Two's November 2026 notices targeted projects that shipped *no* game files.
  - A private build for your own phone that uses your purchased copy, launched through Steam and Rockstar's own launcher, is the defensible version. It also brings no performance benefit over simply installing GameNative.

### 4. Real-world GTA V performance on Snapdragon 8 Elite phones

**GameNative's "Will it run" database** (sessions from the 180 days to November 29, 2026) is the most useful source. *Corrected (3 Dec 2026):* its figures are play sessions the app records, each with its frame rate, not players' own reports; players' ratings are used separately (gamenative.app). On 3 Dec 2026 it listed GTA V Legacy on the Galaxy Z Fold7 as Unreliable, 147 of 219 sessions playable (67%). A session counts as "playable" at ≥15 FPS for >60 seconds, and GameNative itself says that does not mean smooth.

| GTA V edition | Device | Sessions | Playable | Median FPS | Verdict |
|---|---|---|---|---|---|
| **Legacy** | **Galaxy Z Fold 7** | 217 | 67% | **32** | Unreliable |
| Legacy | Galaxy S25 Ultra | 450 | 62% | 31 | Unreliable |
| Legacy | Galaxy S25 Edge | 51 | 90% | 46 | Great |
| Legacy | AYN Odin 3 (actively cooled 8 Elite) | 2,225 | 70% | 38 | Works |
| Legacy | HONOR Magic V5 (foldable, 8 Elite) | 161 | 83% | 31 | Great |
| **Enhanced** | **Galaxy Z Fold 7** | 57 | 56% | 148* | Works |
| Enhanced | Galaxy S25 Ultra | 194 | 56% | 59 | Unreliable |
| Enhanced | AYN Odin 3 | 412 | 58% | 57 | Unreliable |

\*The Fold 7's 148 FPS Enhanced median comes from a small sample and very likely reflects frame generation, menus or minimum settings. Don't plan around it.

**How to read this:**
- On a Fold 7, Legacy's crowd median is about **30 FPS**. *Corrected:* GTA V's default "VSync Half" setting locks 30 FPS, which probably explains part of this figure ([report 02](02-cutting-edge-fixes-build-vs-use-roadmap.md), §3.2).
- **One in three sessions fails** the minimal playability bar (crashes, black screens, <15 FPS). Try more than one driver and config.
- A foldable or handheld with better cooling (Magic V5, Odin 3) is no faster at the median but is more reliable.

**Other reports (weaker evidence):**
- A Facebook post claimed "GTA V a 90fps estables en Galaxy Z Fold7" on GameHub 6.0.9 with GTA V Legacy (June 21, 2026). It's unverified, and figures like this usually mean minimum settings at low resolution with uncapped frame rates in light scenes.
- Samsung's own Levant account showed GTA V running on a Fold 7 through GameHub with Steam integration (around September 2025). That proves it boots, not how well it plays.
- Notebookcheck (September 2025) cited a user reporting nearly double the GTA V FPS after GameHub 5.0.
- Benchmark-style sites claim "1080p 60 FPS" for GTA V on 8 Elite. They don't name the device, driver or method, and they conflict with the crowd data above. **Treat them as marketing.**

**Thermal reality on the Fold 7**
- The Fold 7's 4.2 mm-thin unfolded chassis throttles hard:
  - HotHardware measured **45.4% stability** after 20 iterations of 3DMark Wild Life Stress ("among the lowest sustained performance we've ever recorded on this benchmark"), worse than the Galaxy Z Fold 6 and Galaxy S25 Edge.
  - Android Headlines measured **55.3%** in Wild Life Extreme.
  - IGN saw performance fall **nearly 60%** over a Steel Nomad Lite stress run.
- In practice, the frame rate you see in the first five minutes isn't what you'll get after twenty. A frame cap with headroom is the stable target. *Corrected:* [report 02](02-cutting-edge-fixes-build-vs-use-roadmap.md) recommends a 30 or 40 FPS cap set in the launcher's limiter, with the game's own VSync off.

**Launching a legitimately owned copy**
- **GameNative v1.3.0 (October 2026)** added a **headless Steam client** and **Rockstar game support** (tested with RDR2, **GTA V Legacy**, GTA IV and L.A. Noire). It includes a Rockstar launcher stub, Social Club messages, and saves kept in `Documents\Rockstar Games`. A later build added "Rockstar: launch without internet."
  - Workflow: sign in to Steam → install GTA V Legacy → enable headless Steam → launch → link or sign in to your Rockstar account on first launch. *Corrected:* Rockstar account linking and activation is a separate step that can fail for Steam copies, so link your Rockstar account to Steam on a PC or the web first. The one fully measured configuration used an Epic copy with FEX and an ARM64EC Proton container ([report 02](02-cutting-edge-fixes-build-vs-use-roadmap.md), §3; [report 03](03-running-recompiled-ports-and-open-questions.md), B9).
  - Enhanced isn't on the officially tested list, although the database shows Enhanced sessions.
- **GameHub:** built-in Steam download. No documented Rockstar launcher handling was found.
- **Winlator:** install Steam, Epic or the Rockstar Games Launcher manually inside the container. This is the most work and the least reliable.
- **Epic copies:** GameNative supports Epic libraries, but its Rockstar support was documented and tested for Steam-owned games. An Epic copy of GTA V may need more troubleshooting.

### 5. "Massively downgrading": what you can and can't cut

**What downgrading can and can't fix in GTA V under translation**

| Lever | Helps? | Why |
|---|---|---|
| Render resolution (e.g., 1280×720, or less, letterboxed on the 2184×1968 inner screen) | **Large GPU gain** | The Adreno 830 also carries the DXVK translation overhead |
| Texture quality Normal, shaders/shadows/reflections/grass/post-FX lowest, MSAA off, FXAA off | **Large GPU/VRAM gain** | Shared memory: the 12 GB model is tight once Android, Wine and Box64 take their share |
| Frame cap at 30 FPS | **Big stability and thermal gain** | Keeps the SoC out of the worst throttling |
| Population density/variety, distance scaling, extended distance scaling sliders | **Moderate CPU gain** | Fewer peds/cars to simulate and fewer draw calls to translate |
| Box64/FEX translation preset (speed-oriented, e.g., GameHub's "Extreme") | **Moderate CPU gain** | Less accurate x86 memory-ordering emulation; can cause crashes |
| DirectX version: Legacy's DX11 (or DX10) via DXVK vs Enhanced DX12 via VKD3D-Proton | **Stability gain** | DXVK is the more mature path on Adreno |
| Texture-downscaling mods (OpenIV) | Small to moderate VRAM gain | Single-player only; Rockstar's policy says Take-Two "generally will not take legal action" against single-player, non-commercial mods |
| Core simulation (world streaming, AI, physics, script) | **Can't be removed** | CPU-bound work that has to run through x86→ARM translation. *Corrected:* this does not set a ~30 FPS ceiling. With VSync off, a raised GPU clock floor and thread pinning, an 8 Gen 2 handheld measured 42–57 FPS in the built-in benchmark's long pass (report 02, §3.2) |

**Practical expectation:** going from "Normal" to everything-minimum at 720p mostly cuts GPU-bound stutter and heat. *Corrected:* an earlier version of this paragraph said translation of the simulation was "the real limit". That was too strong. As [report 02](02-cutting-edge-fixes-build-vs-use-roadmap.md) found, configuration matters more: the game's default VSync Half setting, the GPU clock governor and thread placement accounted for most of the gap in the one controlled test.

**Launch options for GTA V Legacy (`commandline.txt` in the game folder, one per line).** These are long-standing Legacy switches. Check each against your build, and back up `settings.xml` (`Documents\Rockstar Games\GTA V`) before editing:

```
-width 1280
-height 720
-ignoreDifferentVideoCard
```

- **`-frameLimit`:** *Corrected:* an earlier version of this list included `-frameLimit 2`. With V-Sync on, that option caps the frame rate at a fraction of the refresh rate, which is the kind of lock [report 02](02-cutting-edge-fixes-build-vs-use-roadmap.md) found behind the 30 FPS figure, so it has been removed. Leave the game's VSync off and set a frame cap in the launcher instead.
- **`-DX10`:** Legacy can also be forced into DX10 mode for lighter rendering, at a visual cost. Test it against DX11.
- **Enhanced:** doesn't use the same DX10/DX11 options, and its ray tracing must stay off.

**Equivalent levers for NFL Street (console emulators)**
- **NetherSX2/ARMSX2 (PS2):**
  - Use Vulkan; Retro Game Corps recommends it on Snapdragon 8 Gen 2/Gen 3/8 Elite.
  - Internal resolution 2×–3× is easy on an 8 Elite; drop to 1× native if a scene slows.
  - Change blending accuracy only if a game warns you to.
  - Retro Game Corps treats ARMSX2 as its main PS2 emulator but keeps NetherSX2 for games that run better there.
- **Dolphin (GameCube):** set internal resolution (1×–3×), use Vulkan, enable shader compilation "asynchronous/ubershaders" to cut stutter, and turn off the texture-cache accuracy slider. Use Dolphin for NFL Street Reborn too, if its build supports Android.
- **PPSSPP (PSP: NFL Street 2 Unleashed, NFL Street 3):** run at 2×–4× rendering resolution. PSP games are trivial for this chip.
- **Legal requirements:** dump your own discs and console BIOS (PS2). Don't download ROMs.

### 6. Galaxy Z Fold 7 specifics (verified)

| Spec | Value |
|---|---|
| SoC | Snapdragon 8 Elite for Galaxy (SM8750-AC, 3 nm), 2× ~4.47 GHz + 6× 3.53 GHz Oryon |
| GPU | Adreno 830 |
| RAM | **12 GB** (256/512 GB models), **16 GB** (1 TB model), LPDDR5X |
| Storage | 256 GB / 512 GB / 1 TB UFS 4.0, **no microSD** |
| Main (inner) display | 8.0" Dynamic AMOLED 2X, **2184×1968 (~1.11:1, nearly square)**, 1–120 Hz |
| Cover display | 6.5", 2520×1080, 21:9, 120 Hz |
| Battery / charging | 4,400 mAh, 25 W wired |
| Thickness / weight | 4.2 mm unfolded, 215 g |
| Software | Launched on Android 16 / One UI 8; One UI 8.5 (Android 16 QPR2) beta March 2026, stable rollout followed; 7 years of OS updates promised |
| Successor | Galaxy Z Fold 8 (launched July 22, 2026) |

**What this means for GTA V:**
- **Storage:** Legacy (125 GB) plus Android, the container and Steam's download staging won't fit comfortably on a 256 GB unit. Buy 512 GB or 1 TB, or keep the phone very lean.
- **Memory:** the 16 GB (1 TB) model has meaningfully more headroom for Wine, Box64 and GTA V.
- **Screen shape:** the inner screen's nearly square shape means 16:9 games are letterboxed. Rendering at 1280×720 into a ~2184×1229 letterbox wastes little.

**Samsung-specific problems and fixes**
- **Phantom process killer (Android 12+):** limits apps to 32 child processes and can kill Wine's background processes. Samsung doesn't expose the setting, so disable it via ADB: `adb shell "settings put global settings_enable_monitor_phantom_procs false"`. *Corrected 3 Dec 2026 (chain D13.32, D17.31):* One UI does expose it: Developer options › **Disable child process restrictions**. On the owner's phone its state is unread: the `f7 doctor` of 2 Dec read only the global setting, which the switch may not write (*corrected 6 Dec 2026*, chain L17.16). Winlator 11.2's "run as foreground service" option also helps.
- **Game Optimizing Service / Game Booster:**
  - The DroidDeck project says Samsung GOS can downclock the GPU (to ~300 MHz) after about 10 minutes for apps it doesn't recognize. This is a third-party claim. It's the reason some forks spoof benchmark or game package names.
  - Separately, Game Booster's resolution scaling has broken some games' layouts. Set the app to 100% resolution / high-quality mode.
  - Bypass ("pause USB power delivery") charging, which reduces heat while playing plugged in, needs the app to be added to Samsung's Gaming Hub.
- **Controllers:** Bluetooth Xbox, DualSense and DualSense Edge controllers work on the Fold 7. Samsung community posts show a DualSense Edge in use. All the apps above map XInput controllers.

### 7. Alternatives that are usually better

| Option | GTA V | GTA VI | Notes on a Fold 7 |
|---|---|---|---|
| **Steam Link / Moonlight + Sunshine (or Apollo)** from your own Windows PC | **Yes: full PC quality, GTA Online works** | No PC version yet | The best GTA V experience on the phone. Use 5 GHz/6 GHz Wi-Fi or a wired PC. In Moonlight, set a custom resolution matching the inner screen to avoid letterboxing |
| **PS Remote Play / Xbox Remote Play** from your own console | Yes (PS5/Xbox versions) | **Yes, the only legitimate way** | Rockstar confirmed Remote Play support for GTA VI on both platforms |
| **Xbox Cloud Gaming** | GTA V left Game Pass on April 15, 2026, per a secondary source; *corrected:* official Xbox Cloud Gaming pages now exist for the console versions of GTA V, and with an Xbox licence and cloud playtime it should stream in a browser on Android, GTA Online included (not confirmed on a phone; report 03, B13) | **Xbox consoles only** | Re-check before you subscribe |
| **GeForce NOW** | **No.** Rockstar pulled its games in August 2019, during the beta, and hasn't opted in since NVIDIA moved to publisher opt-in in May 2020 | No | None of Rockstar's games are on the service |
| **Boosteroid** (third-party cloud PC) | Listed with Enhanced/Legacy, per a secondary guide | No | Third-party service; verify it in your region |

---

## Recommendations

### Step-by-step "best route" for GTA V on a Galaxy Z Fold 7 (GameNative, most aggressive downgrade)

1. **Check your hardware.** You need the 512 GB or 1 TB Fold 7 with 150+ GB free. On the 12 GB RAM models, close everything else before playing.
2. **Buy or own GTA V on Steam.** GameNative's Rockstar support was tested with Steam-owned Legacy. Choose **GTA V Legacy**: DX11 runs through mature DXVK, and it has the most Fold 7 data. *Corrected:* Steam copies can fail at Rockstar activation, and the one fully measured configuration used an Epic copy (report 02, §3.2; report 03, B9).
3. **Prepare Android:**
   - Disable the phantom process killer (ADB command above).
   - Turn off Battery Optimization for GameNative.
   - Set Game Booster to 100% resolution.
   - If you play while charging, enable pause-USB-power-delivery.
4. **Install GameNative** only from its GitHub releases (github.com/utkarshdalal/GameNative), its site (gamenative.app) or Google Play. Use v1.4.1 or later and the plain APK, not the "legacy-xr" Quest build.
5. **Sign in to Steam** (QR code supported), install GTA V Legacy, and **enable headless Steam** for the game. On first launch, link or sign in to your Rockstar account.
6. **Container settings (start from GameNative's auto-applied community config, then adjust):**
   - **Graphics driver:** the bundled Turnip for Adreno 8xx. If you get black screens or corruption, switch to the system (Qualcomm) driver. Note what works, because One UI updates can change it.
   - **DX wrapper:** DXVK (an async/gplasync build if offered) for Legacy.
   - **Container and translator** (*corrected per report 02*): a bionic container with ARM64EC Proton 11 and FEX on the INTERMEDIATE preset. The Rockstar launcher failed to start the game under the Box64 + x86-64 Proton path. Keep FEX's TSO emulation on for long sessions.
   - **Container resolution:** 1280×720. Drop to 960×540 if still GPU-bound.
   - **FPS cap:** 30 or 40, set in the launcher's limiter. Also raise the GPU clock floor in GameNative's Power Control (report 02, §3.2).
7. **In-game:**
   - Everything Low/Normal: MSAA off, FXAA off, grass lowest, shadows lowest, reflections off, post-FX Normal.
   - All density and distance sliders at minimum.
   - *Corrected:* in-game VSync **off** (the default "VSync Half" locks 30 FPS) and Windowed Borderless. Use the launcher's frame cap instead (report 02, §3.2).
   - Add the `commandline.txt` entries above.
8. **Optional single-player mods:** texture-downscale packs via OpenIV on your PC copy, copied over, single-player only. Keep a clean backup, because modded files can break Rockstar's integrity checks.
9. **Play in short sessions.** Expect throttling after about 10–20 minutes. *Corrected:* a clip-on phone cooler is a plausible help, but no measurements on the Fold 7 were found (report 02, §3.4; report 03, B8).
10. **If it's still unreliable:** stream GTA V from your own PC with Moonlight/Sunshine or Steam Link. You'll get full settings and GTA Online access, at roughly the same effort.

### For GTA VI
- Play on your console, or use PS/Xbox Remote Play to the Fold 7.
- Ignore every "GTA 6 PC/APK" download and every leaked-build "port."
- Wait for the official PC release (rumored for Q1 2027 but unconfirmed). Even then, a 2026 DX12 game is unlikely to be playable through translation on an 8 Elite phone.

### For "NFL Street"
- Dump your own PS2 or GameCube discs. Use ARMSX2 or NetherSX2 for PS2 (NFL Street 3 is PS2/PSP only) and Dolphin for GameCube (NFL Street 1/2).
- For NFL Street Reborn, build the patched image on a PC with the official launcher from your own disc, then copy the image and texture folder into official Dolphin for Android (*corrected per report 02, §5.3*). That route was shown working for the pre-3.0 release. Version 3.0 on Android is unconfirmed, and online play is PC-only (report 03, B6).
- For current NFL rosters with full licensing, Madden NFL 27 on PC is best streamed from a PC via Moonlight.

### For this repository (ClockworkBlack/Compiler)
- Commit only original documentation, configs and scripts: container presets, ADB commands, launch-option templates.
- **Never commit Rockstar, EA or other proprietary binaries, assets, decompiled code or APKs that bundle them.** That's exactly the pattern Take-Two's November 2026 DMCA notices targeted, and their "bring your own files" argument was rejected.

---

## Caveats

- **Fast-moving software:** GameNative, the Winlator forks and the A8xx Turnip builds changed weekly through November 2026. Version-specific advice may age within weeks.
- **Crowd data:** GameNative's database is built from play sessions the app records on players' phones (Corrected (3 Dec 2026): this said "self-reported"). It doesn't publish per-session resolution, driver or Box64 settings, and its "playable" threshold is deliberately low. YouTube, Reddit and Facebook claims couldn't be independently checked.
- **Low-quality benchmark sites:** several sites claiming "1080p 60 FPS GTA V" on 8 Elite give no methodology. They are treated as unreliable here.
- **Reports, not announcements:** the GTA VI PC date (Q1 2027) is a GamesBeat report, not a Rockstar announcement. GTA VI on PS Plus Premium cloud and GTA V's Game Pass exit come from secondary sources.
- **Samsung GOS:** the ~300 MHz GPU downclock claim comes from a third-party project, not from Samsung.
- **Winlator's license:** taken from third-party guides; confirm it in the official repository before redistributing a fork.
- **Legal notes:** this is general information, not legal advice. Reverse engineering for interoperability is treated differently across jurisdictions, but Rockstar's terms prohibit it outright, and Take-Two has repeatedly enforced them through DMCA notices, cease-and-desist letters and lawsuits.

---

## Sources

**GTA VI: release, takedowns, cloud and remote play**
- [heise: Take-Two gets unofficial GTA 6 PC port removed from GitHub](https://www.heise.de/en/news/GTA-6-Take-Two-gets-unofficial-PC-port-removed-from-GitHub-11537104.html)
- [heise: GTA 6 unofficial PC port coverage](https://www.heise.de/en/news/GTA-6-Unofficial-PC-port-makes-major-progress-11540120.html)
- [Crypto Briefing: Take-Two GitHub takedown](https://cryptobriefing.com/take-two-github-takedown-gta-vi-leak/)
- [ShiftDelete: Take-Two DMCA against Leonida](https://shiftdelete.net/en/take-two-dmca-gta-6-pc-port-leonida-github)
- [dev.to: why GitHub took down 3,007 repos](https://dev.to/alanwest/gta-6-running-on-windows-isnt-really-a-recomp-why-github-took-down-3007-repos-34g)
- [RetroBroker: GTA 6 PC port GitHub takedowns status](https://retrobroker.com/en-US/us/blog/gta-6-pc-port-github-takedowns-status)
- [PC Games Hardware: project Leonida taken offline](https://www.pcgameshardware.de/GTA-6-Spiel-55239/News/GTA-6-for-PC-AI-project-Leonida-taken-offline-1560943/)
- [Yahoo Tech: GTA 6 Remote Play explained](https://tech.yahoo.com/gaming/articles/gta-6-remote-play-explained-230000883.html)
- [Xbox Wire: GTA 6 comes to Xbox Cloud Gaming](https://news.xbox.com/en-us/2026/11/10/grand-theft-auto-6-comes-to-xbox-cloud-gaming-november-19/)
- [Dexerto: GTA 6 Xbox Cloud Gaming support and the PC catch](https://www.dexerto.com/gta/gta-6-confirms-xbox-cloud-gaming-support-but-pc-players-face-a-catch-3427015/)
- [CloudLoadout: GTA VI cloud gaming guide](https://cloudloadout.com/grand-theft-auto-vi-cloud-gaming-guide/)

**NFL Street and EA football**
- [NFL Street Reborn (official site)](https://www.nflstreetreborn.com/)
- [NFL Street Reborn on X](https://x.com/NFLStreetReborn?lang=en)
- [Retro Handhelds: NFL Street Reborn](https://retrohandhelds.gg/nfl-street-reborn-taking-it-to-the-streets/)
- [Wikipedia: NFL Street](https://en.wikipedia.org/wiki/NFL_Street)
- [Wikipedia: NFL Street 2](https://en.wikipedia.org/wiki/NFL_Street_2)
- [Wikipedia: NFL Street (video game series)](https://en.wikipedia.org/wiki/NFL_Street_(video_game_series))
- [MobyGames: NFL Street 2](https://www.mobygames.com/game/26246/nfl-street-2/)
- [Nerds Chalk: Madden NFL 27 release, platforms and editions](https://nerdschalk.com/madden-nfl-27-release-time-platforms-editions-and-early-access/)
- [G2A News: Madden NFL 27 guide](https://g2a.com/news/upcoming-game-releases/ea-sports-madden-nfl-27-guide)
- [Tech Times: College Football 27 reaches PC](https://www.techtimes.com/articles/317787/20260604/ea-sports-college-football-27-reaches-pc-series-first-full-reveal-tonight-beta-now-live.htm)
- [Wikipedia: EA Sports College Football](https://en.wikipedia.org/wiki/EA_Sports_College_Football)
- [EA: College Football 27](https://www.ea.com/games/ea-sports-college-football/college-football-27)

**GTA V on PC, BattlEye and mods**
- [Hone: GTA V Enhanced system requirements](https://hone.gg/system-requirements/grand-theft-auto-v-enhanced)
- [dor.gg: GTA 5 system requirements](https://clip.dor.gg/en/blog/gta-5-system-requirements)
- [MacMyths: Rockstar's free GTA V upgrade for PC](https://macmyths.com/rockstar-games-releases-a-free-grand-theft-auto-v-upgrade-for-pc/)
- [Rockstar Intel: GTA Online update removes Steam Deck support](https://rockstarintel.com/new-gta-online-update-removes-steam-deck-support/)
- [Sportskeeda: GTA Online unplayable on Steam Deck after BattlEye](https://sportskeeda.com/gta/news-gta-online-steam-deck-unplayable-due-battleye-anti-cheat-update)
- [Steam Community discussion (GTA V)](https://steamcommunity.com/app/271590/discussions/0/733658398226309921)
- [Forbes: Steam Deck rating for GTA V](https://www.forbes.com/sites/jasonevangelho/2025/03/18/valve-is-misleading-millions-of-steam-deck-users-with-strange-rating/)
- [PC Gamer: Rockstar's statement on mods and OpenIV](https://www.pcgamer.com/rockstar-is-talking-with-openiv-developer-issues-new-statement-on-mods/)
- [TweakTown: Take-Two relents on single-player GTA mods](https://www.tweaktown.com/news/58157/take-two-relents-singleplayer-gta-mods/index.html)

**Recompilation, decompilation and legal history**
- [HeldGames: Xbox 360 recompilation with ReXGlue](https://heldgames.com/guides/xbox-360-recompilation-rexglue)
- [IsItPorted: recomp vs decomp vs emulator](https://isitported.com/guides/recomp-vs-decomp-vs-emulator/)
- [James F. Mackenzie: disassembly vs decomp vs recomp vs port](https://www.jamesfmackenzie.com/2026/10/03/disassembly-vs-decomp-vs-recomp-vs-port/)
- [PC Gamer: Take-Two dismisses lawsuit against GTA modders](https://www.pcgamer.com/take-two-dismisses-lawsuit-against-grand-theft-auto-modders/)
- [TorrentFreak: Take-Two targets GTA V mobile ports on GitHub](https://torrentfreak.com/take-two-targets-hundreds-of-gta-v-mobile-ports-on-github-ahead-of-gta-vi-launch/)
- [Android Authority: GTA V Android port shut down](https://www.androidauthority.com/gta-v-android-port-shut-down-3716766/)

**Official mobile GTA releases**
- [GTA Zone: Trilogy Definitive Edition review](https://gta-zone.com/news/gta-trilogy-definitive-edition-review/)
- [What's on Netflix: GTA III and Vice City leaving Netflix Games](https://www.whats-on-netflix.com/leaving-soon/grand-theft-auto-iii-and-vice-city-leaving-netflix-games-in-december-2024/)
- [GTA BOOM: Netflix pulls GTA San Andreas](https://www.gtaboom.com/netflix-pulls-gta-san-andreas-73ae)
- [gta.com.ua: San Andreas Definitive Edition leaves Netflix](https://gta.com.ua/en/news/gta-trilogy/gta-san-andreas-definitive-edition-leaves-netflix)
- [Engadget: GTA III and Vice City leaving Netflix's games catalog](https://www.engadget.com/gaming/gta-iii-and-vice-city-are-leaving-netflixs-mobile-games-catalog-next-month-193106378.html)
- [GameSpot: two GTA games leaving Netflix's game library](https://www.gamespot.com/articles/two-grand-theft-auto-games-are-leaving-netflixs-game-library-soon/1100-6527923/)

**Compatibility layers, drivers and performance**
- [XDA: playing PC games on Android, and the community rebuild that worked](https://www.xda-developers.com/tried-playing-pc-games-only-thing-worked-was-community-rebuild-controversial-app/)
- [Android Central: GameHub appears on the Play Store](https://www.androidcentral.com/gaming/android-games/gamehub-makes-surprise-play-store-appearance-making-it-easier-than-ever-to-play-windows-games-on-android)
- [Banners-Turnip release v27.0.0-20261120-r4](https://github.com/The412Banner/Banners-Turnip/releases/tag/v27.0.0-20261120-r4)
- [Banners-Turnip release v27.0.0-20261121](https://github.com/The412Banner/Banners-Turnip/releases/tag/v27.0.0-20261121)
- [Banners-Turnip release v27.0.0-20261123](https://github.com/The412Banner/Banners-Turnip/releases/tag/v27.0.0-20261123)
- [Pocket Gaming: guide to Android Turnip drivers and hardware compatibility (2026)](https://pocket-gaming.org/2026/06/15/the-definitive-guide-to-android-turnip-drivers-hardware-compatibility-2026/)
- [Notebookcheck: GameSir's Windows game emulator update](https://www.notebookcheck.net/GameSir-s-Windows-game-emulator-for-Android-updated-with-Hollow-Knight-Silksong-optimizations.1110715.0.html)
- [Geeky Gadgets: ARMSX2 PS2 emulator Android setup](https://www.geeky-gadgets.com/armsx2-ps2-emulator-android-setup/)
- [itch.io post](https://itch.io/post/15057287)
- [MultiCorePerformance: Snapdragon 8 Elite Gen 5 spec sheet](https://multicoreperformance.com/snapdragon-8-elite-gen-5-sm8850-for-dedicated-gaming-spec-sheet-4-0-tflops-extreme-pc-emulation/) (benchmark-style site; treated as unreliable above)
- [Haunty's Tech: Snapdragon 8 Elite gaming emulation benchmarks](https://hauntystech.com/blog/snapdragon-8-elite-gaming-emulation-benchmarks/) (benchmark-style site; treated as unreliable above)

**Galaxy Z Fold 7 hardware**
- [Wikipedia: Samsung Galaxy Z Fold 7](https://en.wikipedia.org/wiki/Samsung_Galaxy_Z_Fold_7)
- [DeviceSpecifications: Galaxy Z Fold 7](https://www.devicespecifications.com/en/model/43b46434)
- [SamFlux: Galaxy Z Fold 7 review (2026)](https://www.samflux.com/2026/04/samsung-galaxy-z-fold-7-review-2026.html)
- [InfoZme: Galaxy Z Fold 7](https://infozme.com/phone/samsung-galaxy-z-fold-7/)
- [PC Guide: Galaxy Z Fold 7](https://www.pcguide.com/smartphone/samsung-galaxy-z-fold-7/)
- [EverySamsung: Galaxy Z Fold7](https://www.everysamsung.com/2811/samsung-galaxy-z-fold7/)
- [Samsung Community: Galaxy Z Fold7 gaming overview](https://r2.community.samsung.com/t5/Tech-Talk/Galaxy-Z-Fold7-Gaming-Overview-Ultra-Performance/td-p/20750033/page/2)

**Cloud services**
- [CloudPlay: GTA 5 on GeForce NOW](https://cloudplay.now/guides/gta-5-geforce-now)
