# WINE/Proton for the Galaxy Z Fold 7: state of play on 2 December 2026

> **Status on 2 December 2026.** This is the raw deep-research report. Every question it left open was checked the same evening in [02](02-open-questions-answered.md); where the two disagree, 02 wins, and [STATE.md](../STATE.md) wins over both. The check overturned these claims made here:
> - The `hybrid_patchable` fix for GTA V Enhanced "has not appeared in any vkd3d-proton release". It is in VKD3D-Proton 3.1 (02, question 1).
> - The workarounds for Enhanced, "cheapest first", start with x86-64 `dxgi`/`d3d12`. That is GameNative's normal container already: its DXVK `dxgi.dll` and VKD3D 3.1 are x64 builds, which cannot hit the hook crash (corrected 3 Dec 2026, chain L15.9, L15.11); follow `kit/wine/ENHANCED.md` first (02, question 1).
> - Wine 12.0-rc1 "around early-to-mid December". It was announced on wine-devel on 4 Nov for Friday 4 Dec 2026, with the code freeze (02, question 12; chain D13.46).
> - v1.4.1 "shipped 2611-gn-8". gn-8 was added to the manifest; the default for new containers stayed gn-7 (02, question 2).
> - Move new containers to 2611-gn-13. gn-9 to gn-13 only add code-map recording (02, question 2).
> - Build an F7 Wine on 11.0-3 now. Rebuilding 11.0-2 on `63a44331fa`, which adds PR #142, is the smaller step (02, question 9).
> - Nothing released since 25 November changes GTA V Enhanced's basic problem, and the FEX wiki's "Unplayable" stands. The fix was released in VKD3D-Proton 3.1 on 28 Oct 2026, and the wiki entry predates it; it covers only the command-queue vtable, the one the game needs, and nothing newer extends it (02, question 1; added 3 Dec 2026).
> - Rebase "F7 Wine's four fixes". F7 Wine has 12 patches, and all of them apply on `63a44331fa` (02, question 9; added 3 Dec 2026).
> - Turnip Gen8 V30 and V38 as equals. GTA V follows one driver order (chain C12.3): before Enhanced's first start, the DirectX 12 probe on V30, V38 and a Banners-AIO build of 24 Nov 2026 or later (R3 optional), and a driver that fails a must line is out; V30 starts the game, since a pass makes a driver eligible, not better; then one A/B of V30 against that AIO with `nolrz` the same on both, and V38's own game A/B after it; System only as Legacy's DirectX 11 fallback (added 3 Dec 2026; *corrected 3 Dec 2026*: this entry said this folder's README prefers V38 or newer and that a probe on each settles it).
> - PR #2548's switch "turns NTSYNC off for that launch". That held only for GameNative's master code of 1–2 Dec (`645da3f`, built only as its CI test APKs). The prerelease's APKs, built from `f674209` on 3 Dec, keep Wine's userspace ntsync in that mode (#2555, #2558); esync and fsync are off in both (chain D13.49, D13.50; added 3 Dec 2026).
> - The front-end versions in Details 7 (Bannerlator 3.2.2, Ludashi 5.0, Cmod 13.1.1, GameHub "not verified"), DroidDeck's site "droid-deck.com", and ShineeX1's "Mesa 26.3.0-based" build of Sep–Oct 2026. Each is marked in place (02, questions 8 and 10; added 3 Dec 2026).
> - "[F7] Rockstar's launcher already works". The owner supplied that; nothing here was measured on the phone. The phone's runs show the launcher working on F7 Wine 7013, not yet on 7014 ([STATE.md](../STATE.md); added 3 Dec 2026).
>
> The report was produced by an automated deep-research run on 2 December 2026 at the owner's request. It is lightly edited for this repository: a few long quotations were shortened or paraphrased. The source list returned with the report is at the end.

**Bottom line: stay on GameNative v1.4.1 with your own F7 Wine (proton-11.0-2-arm64ec-7014), FEX 2611-gn builds, DXVK 2.4.1-gplasync, VKD3D-Proton 3.1 and the Turnip Gen8 wrapper driver for daily play. Start a second, test-only F7 Wine rebased on GameNative's Proton 11.0-3 builds, because the most useful new tool for GTA V Enhanced (GameNative's x86-64 process switch, PR #2548, merged 1 Dec 2026) only works with Proton 11.0-3.** *Corrected 3 Dec 2026 ([02](02-open-questions-answered.md), question 9):* the smaller step is to rebuild 11.0-2 on `63a44331fa`, which adds PR #142; the 11.0-3 builds are test-only and needed only for #2548. Nothing released since 25 November changes the basic problem with GTA V Enhanced on ARM64EC Wine. The game patches DXGI/D3D12 code in memory, and that breaks when those DLLs are ARM64EC code. The workarounds all run more code through the x86 emulator, which costs CPU time. *Corrected 3 Dec 2026 ([02](02-open-questions-answered.md), question 1):* the problem was fixed before 25 November, in VKD3D-Proton 3.1 (tagged 28 Oct 2026), which GameNative already offers, so no workaround is the first step. The fix covers only the command-queue vtable, which its commit calls the only one GTA V Enhanced needs.

## TL;DR

- **Use now:** GameNative v1.4.1 (25 Nov 2026), Bionic container, F7 Wine 11.0-2-7014, FEX 2611-gn (move new containers to 2611-gn-13, the master default since 2 Dec 2026), per-program TSO only for Rockstar's launcher and services, DXVK 2.4.1-gplasync for GTA V Legacy, VKD3D-Proton 3.1, Turnip Gen8 V30/V38 through the Wrapper driver. Do not install One UI 9 / Android 17 yet. *Corrected 3 Dec 2026 ([02](02-open-questions-answered.md), questions 2 and 10):* moving to gn-13 brings nothing for play (gn-9 to gn-13 only add code-map recording). For DirectX 12 this folder prefers V38 or newer over V30, which lacks Mesa's 8 October fix to how Turnip waits on the GPU; the Adreno 830 report keeps V30, the set-up the probe passed on ([STATE.md](../STATE.md), GTA V Enhanced row). *Corrected again 3 Dec 2026 (chain C12.3):* the order is settled. V30 starts the game; V38 and a Banners-AIO build of 24 Nov 2026 or later are probed with it before Enhanced's first start, a pass makes a driver eligible, not better, and V38 gets its own game A/B later (the status note above).
- **Changes since 25 Nov 2026:** Wine 11.23 (27 Nov) added AVX in 32-bit x86 emulation on ARM64; 11.22 (13 Nov) had added it for 64-bit. Proton 11.0-3 (24 Nov) bundles FEX 2610. GameNative/proton-wine published Proton 11.0-3 test builds on 26, 27 and 30 Nov, plus a 20261201 build that PR #2548 pins. DXVK 3.2 came out 26 Nov. GameNative merged PRs #2520 (Android 17 crash, 27 Nov), #2548 (x86-64 processes, 1 Dec), #2552 (FEX 2611-gn-13 default, 2 Dec) and started 1.4.2-prerelease (PR #2553, 2 Dec). There is no FEX-2612 yet; FEX-2611.1 (11 Nov) is still the newest.
- **Top five to try or watch:** (1) GTA V Enhanced with x86-64 builds of dxgi/d3d12 (cheapest workaround), then with PR #2548's switch once 1.4.2-prerelease ships; *Corrected 3 Dec 2026 ([02](02-open-questions-answered.md), question 1):* first follow `kit/wine/ENHANCED.md` with VKD3D 3.1 in the normal ARM64EC container; these are fallbacks; (2) rebase F7 Wine's four fixes onto proton-11.0-3-20261201; *Corrected 3 Dec 2026 ([02](02-open-questions-answered.md), question 9):* F7 Wine has 12 patches, and the smaller step is to rebuild 11.0-2 on `63a44331fa`, which adds PR #142; (3) FEX-2612, expected early December; (4) Wine 12.0-rc1, expected around early-to-mid December if it follows the 11.0 precedent (code freeze and rc1 on 5 Dec 2025), and file the QueryFullProcessImageNameW lowercase-drive bug upstream; (5) keep One UI 9 off until a GameNative release with PR #2520 is reported working on an Adreno phone running Android 17.

## Key Findings

1. **Upstream Wine's ARM64 work is real, but it will not reach your phone for months.** [doc] Wine 11.22 (13 Nov 2026) added "AVX support in x86 emulation on ARM64" and address-space randomisation. Wine 11.23 (27 Nov 2026) added ARM64 macOS (needs macOS 27), vkd3d 2.2, "AVX support in 32-bit emulation on ARM64" and 40 bug fixes. [inferred] GameNative's Wine is Valve's Proton 11 branch, which is based on Wine 11.0. Upstream 11.2x features therefore arrive only when Valve rebases Proton (Proton 12, probably in 2027) or when someone backports them. Note also that the user-supplied date for 11.23 ("~28–30 Nov") was wrong: WineHQ dates it 27 November 2026.
2. **Valve's ARM64 Proton is shipping, but on different hardware.** [doc] Proton 11.0-3 (24 Nov 2026) updated FEX to 2610, Wine Mono to 11.3.0, and DXVK/VKD3D-Proton to their Proton 11 branches. It also fixed the Final Fantasy XIV launcher on Steam Frame. Proton 11's first beta "Added FEX-2604 for ARM64EC builds", and later 11.0 builds moved through FEX-2605 and FEX-2607 to 2610. [report] Steam Frame launched 14 September 2026 on a Snapdragon 8 Gen 3 (Adreno 750); Wikipedia describes it as a "Qualcomm Snapdragon 8 Gen 3 AArch64 system-on-chip with 16 GB of LPDDR5X memory". [inferred] Valve's Qualcomm fixes target A7xx Turnip on SteamOS, not the A8xx (Adreno 830) path your phone uses. They help, but they are not a guarantee.
3. **GameNative is moving to Proton 11.0-3 right now.** [doc] proton-wine builds proton-11.0-3-20261126, -20261127 (commit db338ed) and -20261130 are all labelled "for testing purposes only". They are single SDK 28 builds with 16 KB page support and ship ntsync-android v0.2.0. One new environment variable, PROTON_NO_KERNEL_NTSYNC=1, forces the userspace backend. The release notes also warn that the shared-memory layout changed between ntsync-android v9 and v10, so a prefix that still has an old ntsync shm file needs that file removed. PR #2548 pins the 20261201 assets.
4. **GTA V Enhanced is still officially "Unplayable" on ARM64EC Wine.** *Corrected 3 Dec 2026 ([02](02-open-questions-answered.md), question 1):* the wiki entry predates the fix; the wiki page's author wrote that fix (PR #3217) and reports the game in-game "on ARM hosts" (no device named). [doc] The FEX wiki says the game hooks and patches DXGI vtable functions, which needs vkd3d-proton changes and does not work in ARM64EC Wine; it names fully emulating Wine as the workaround. The fix it names is `__attribute__((hybrid_patchable))` on the D3D12 functions in vkd3d-proton. That fix has not appeared in any vkd3d-proton release or changelog found for this report. *(Overturned in 02, question 1: the fix is in VKD3D-Proton 3.1.)*
5. **DXVK and VKD3D-Proton both moved.** [doc] DXVK 3.2 (26 Nov 2026) adds VK_EXT_present_timing, a Reflex fix, better VRAM eviction, and expects Vulkan 1.4-class drivers. VKD3D-Proton 3.1 (28 Oct 2026) makes Steam Frame a supported platform, adds "various fixes catering to QCOM hardware" and aarch64 builds, and will "Use push descriptor path on Qualcomm GPUs over BDA for speed". It is billed as the last "stable" release before a large 3.2.

## Details

### 1. Upstream Wine

| Release | Date | What's new | Relevance to Fold 7 |
|---|---|---|---|
| Wine 11.21 | 30 Oct 2026 | Better WoW64 OpenGL performance [report] | Low; you use Vulkan |
| Wine 11.22 | 13 Nov 2026 | AVX in x86 emulation on ARM64 (64-bit), address-space randomisation, Unicode CLDR 49, 34 bugs [doc] | Medium later; not in Proton 11 [inferred] |
| Wine 11.23 | 27 Nov 2026 | ARM64 macOS (macOS 27), vkd3d 2.2, AVX in 32-bit emulation on ARM64, WIDL C++ headers, 40 bugs; also "ntdll: Skip missing page protection tables in get_vprot_range_size" [doc] | Same; watch for backports |
| Wine 12.0 | Not announced | — | See schedule below |

- **What "AVX in x86 emulation" means here.** [inferred] Wine does not translate CPU instructions itself; FEX does. FEX already runs AVX/AVX2 in its JIT. The Wine-side work is the plumbing between Wine and the emulator, such as AVX register state in thread contexts and exception handling for ARM64EC/WoW64 emulators. It should make AVX games more robust under FEX, but do not expect a speed-up from it.
- **Wine 12.0 schedule.** [inferred from precedent] Phoronix reported that Alexandre Julliard's WineConf 2025 keynote said "Wine 11.0 will begin its code freeze on 5 December", and WineHQ's 11.0-rc1 announcement (5 Dec 2025) said it "marks the beginning of the yearly code freeze period". Weekly release candidates followed: rc2 on 12 Dec, rc3 on 19 Dec, rc4 on 26 Dec and rc5 on 9 Jan 2026 (WineHQ: "Bug fixes only, we are in code freeze"). Wine 11.0 shipped on 13 Jan 2026. If 12.0 follows the same pattern, expect 12.0-rc1 around early-to-mid December 2026 and the final release in mid-January 2027. No 12.0 freeze announcement was found. *Corrected 3 Dec 2026 (chain D13.46):* it was on the wine-devel list on 4 Nov: rc1 and the freeze on Friday 4 Dec 2026.
- **NTSYNC.** [doc] Upstream Wine 11.0 shipped NTSYNC support, and Proton 11 is described as "the first release to leverage the benefits of Wine 11.0 with NTSYNC support". On Android this needs a /dev/ntsync kernel device, which is why GameNative uses a userspace fallback (topic 8).
- **Wine's Android driver.** Not checked in this round. No 2026 changes were found. Android front-ends use X11 (winex11) with their own X servers or Gamescope, not Wine's Android driver. *(02, question 14: the driver had substantial 2026 work.)*
- **QueryFullProcessImageNameW with a lowercase drive letter (error 433).** No upstream WineHQ bug or merge request was found, so treat the bug as still unreported. [inferred] That makes it worth filing upstream with a minimal test case, since an upstream fix would eventually remove one patch from F7 Wine.

### 2. Valve Proton

| Build | Date | What's new | Relevance |
|---|---|---|---|
| Proton 11.0 beta 1 | 2026 | First release with x64 and ARM64 builds; "Added FEX-2604 for ARM64EC builds" [doc] | Start of Valve's ARM64EC Proton |
| Proton 11.0-3 | 24 Nov 2026 | FEX 2610; Wine Mono 11.3.0; Xalia 0.5.0.1; dxvk/vkd3d-proton Proton 11 branches; FFXIV launcher fixed on Steam Frame; early 32-bit OpenXR [doc] | Base of GameNative's 11.0-3 builds |
| Proton Experimental | as of 27 Nov 2026 | All 11.0-3 changes; more games playable; F1 22/23 VR HUD fix [doc] | Watch for the next ARM64 fixes |

- **Steam Frame.** [report] It launched 14 September 2026. Wikipedia gives the "Introductory price: US$1,059 (256 GB) / US$1,299 (1 TB)". It ships to reservation holders in waves. On 9 October Valve said remaining reservation holders would hear "by December or in 2027". Wikipedia describes a "Qualcomm Snapdragon 8 Gen 3 AArch64 system-on-chip with 16 GB of LPDDR5X memory" and names "Lepton and FEX" as Steam Frame's new layers next to Proton, which runs x86 games together with FEX. [report] One tracker (vr.org) says that on 10 August 2026 Valve's compatibility-tool registry moved "Proton 11.0 (ARM64)" into the stable slot and added Steam Linux Runtime 4.0 for arm64. That is a secondary source; Valve has not published it.
- **Which DLLs are ARM64EC.** [report] A HedgeModManager issue (#153) states that "Proton ARM64 uses an ARM64EC DXVK by default". No full ARM64EC vs ARM64X DLL list was found. *(02, question 16 has the list from Proton's build files.)* *Corrected 3 Dec 2026 (chain D15.43):* question 16 first listed DXVK, dxvk-nvapi and vkd3d-proton as ARM64EC. Valve's Proton 11, 11.0-3 included, builds DXVK and vkd3d-proton as ARM64X (`-marm64x`, since 23 Jul and 6 Aug 2026) and only dxvk-nvapi as ARM64EC; question 16 now carries the correction.
- **Using Valve's ARM64 work on Android.** [doc] DroidDeck runs Valve's ARM64 Linux Steam client and Valve's ARM64 Proton with FEX on Android (topic 7). That is the only route found that uses Valve's own ARM64 Proton binaries on a phone.
- **Other Proton forks.** [doc] No official GE-Proton ARM64 build was found. The412Banner/proton-wine publishes Android (bionic) arm64ec ports of GE-Proton 11.0-3, 11.0-5, 11.0-6, 11.0-7 and 11.0-7.1, plus Proton-CachyOS 11 (release "versionCode 12", 3 Oct 2026). Vauzi-17/proton-wine ships proton-cachyos 11 with userspace ntsync (26 Sep 2026), which fixes a wait-lifetime bug in the userspace backend.

### 3. GameNative's Wine/Proton line and the app

**proton-wine tags after proton-11.0-2-20261120**

| Tag | Date | Notes |
|---|---|---|
| proton-11.0-3-20261126 | 26 Nov 2026 | First 11.0-3; ntsync-android v0.2.0; PROTON_NO_KERNEL_NTSYNC=1; v9→v10 shm layout break [doc] |
| proton-11.0-3-20261127 | 27 Nov 2026 | Built from commit db338ed; x86_64 + arm64ec; SDK 28, 16 KB pages [doc] |
| proton-11.0-3-20261130 | 30 Nov 2026 | Marked "Latest" when checked; same file layout [doc] |
| proton-11.0-3-20261201 | 1 Dec 2026 | Assets pinned by GameNative PR #2548 as proton-11.0-3-arm64ec-1 / x86_64-1; the default Proton does not change [doc] |

- **Features carried from 11.0-2** [doc]:
  - runtime choice between kernel /dev/ntsync and userspace ntsync (probed with a real NTSYNC_IOC_CREATE_EVENT ioctl, so devices where SELinux blocks the node fall back cleanly);
  - the WINE_FAST_YIELD hook in NtYieldExecution;
  - the FEX unixlib loader (MemoryWineLoadUnixLibByName, with a $PREFIX/lib/wine fallback);
  - the WINEVMEMMAXSIZE virtual-address cap for FEX;
  - bylaws' ARM64EC FEX integration patches;
  - an integrated lsteamclient for GameNative's bionic Steam.
  Much of this was adopted from The412Banner/proton-wine.
- **Not verified this round:** semaphore recycling (PR #142), the ARM64 PE fix (PR #122) and WINE_SLEEP0_THROTTLE. [doc] Bannerlator's notes do credit a "Sleep(0) idle-thread throttle" to GameNative/proton-wine #119. *(02, question 9.)*

**GameNative app**

| Item | Date | What it does |
|---|---|---|
| v1.4.1 | 25 Nov 2026 | Shared shader and FEX caching (#2356), "Optimize" (#2363), FEX overrides applied correctly (#2430), Gamescope fixes (#2393), Rockstar launch without internet (#2491) [doc] |
| PR #2515 | late Nov 2026 | Bionic Steam detects the bundled lsteamclient by "proton-11.0-2 / 11.0-3" prefix, so new rebuilds need no app update [doc] |
| PR #2520 | merged 27 Nov 2026 | Fixes an Android 17 crash in the adrenotools linker-namespace bypass (details in topic 8) [doc] |
| PR #2548 | merged 1 Dec 2026 | Experimental switch: a Steam game's 64-bit programs start as x86-64 Wine processes under FEX inside the ARM64EC container [doc] |
| PR #2552 | merged 2 Dec 2026 | "FEX 2611-gn-13 in the manifest and the default for new containers", plus code-map/code-cache upload changes [doc] |
| PR #2553 | merged 2 Dec 2026 | Version bumped to 1.4.2-prerelease; no APK was found yet [doc]. *Corrected 3 Dec 2026 (chain D16.46):* the release's two APKs, the standard one and a Quest build, came on 3 Dec, built from `f674209`, where the tag moved that day |

- **FEX default history.** [doc] PR #2454 set 2611-gn-7 (built on FEX-2611.1). v1.4.1 shipped 2611-gn-8. PR #2518 (26 Nov) moved to gn-9 and PR #2552 to gn-13. No changelog for gn-13 itself was found. [inferred] Existing containers probably keep their FEX version, so switch it by hand. *(02, question 2: v1.4.1 added gn-8 to the manifest but kept gn-7 as the default; gn-9 to gn-13 add only code-map recording.)*
- **PR #2548 details.** [doc]
  - The switch needs Proton 11.0-3, turns NTSYNC off for that launch, and always runs with the Steam client. *Corrected 3 Dec 2026 (GameNative `LinuxFexHybrid.java`, lines 386–394 at `645da3f` and lines 83–89, 189–196, 324–326 and 408–417 at `f674209`, read 3 Dec 2026; chain D13.49, D13.50):* ntsync off held only for GameNative's master code of 1–2 Dec (`645da3f`, built only as its CI test APKs). The prerelease's APKs, built from `f674209` on 3 Dec (#2555, #2558), keep Wine's userspace ntsync, with `PROTON_NO_KERNEL_NTSYNC=1`; esync and fsync are off in both [doc].
  - About 65 MB of x86-64 files download on first use.
  - The PR shows a warning once per game.
  - It was tested on an AYN Odin 3 [8E].
  - The auto-generated summary says it is "meant for anti-cheat games" (config key enableAnticheat).
  - It does not mention GTA V, DXGI or any performance cost.
  - [inferred] It fits the FEX wiki's "fully emulating Wine" workaround, but no one has reported it working for GTA V Enhanced.

### 4. x86-64 to ARM64 translation

| Project | Newest | Date | What's new | Relevance |
|---|---|---|---|---|
| FEX | FEX-2611.1 | 11 Nov 2026 | Point release after FEX-2611 (5 Nov) [doc] | Base of GameNative 2611-gn |
| FEX | FEX-2612 | Not out | [inferred] FEX ships monthly (2609 on 8 Sep, 2610 on 7 Oct, 2611 on 5 Nov), so early December is likely | Watch |
| FEX main | — | Nov 2026 | Disk cache work: several entries per lookup key, "initial anon caching", SMC regression fixes, a validation-only mode, branch patching for a better anon hit rate [doc] | Less stutter once the cache is on by default |
| Box64 | v0.4.4 | 2 Aug 2026 | DynaCache on by default (up to 2 GB), box64-configurator, wowbox64.dll for Hangover/WoW64, Volatile Metadata use, x87/SSE/AVX accuracy [doc] | GameNative offers 0.4.4 (bionic and WowBox64) as an option; 0.3.7 stays the default (PR #2178) |
| Box64 | v0.4.6 (preview) | blog, 7 Aug 2026 | "Improved non-4K pagesize handling" [doc] | Relevant to 16 KB-page Android; not released |

- **Disk cache.** [doc] FEX-2611 kept FEX_DISKCACHE off by default (per your notes). GameNative v1.4.1 adds its own "shared shader and FEX caching" (#2356). [inferred] Use GameNative's cache first, and test FEX_DISKCACHE only per game.
- **WinNative-Emu/Components** publishes automated FEXCore nightlies, for example fex-nightly-2610-e9c103412 (13 Oct 2026) [doc]. This is a source of bleeding-edge FEX builds.
- **Not found:** the status of "lazy AFP" upstreaming from the K1r0h fork; the RDTSCP/TPIDRRO_EL0 kernel dependency; any FEX-vs-Box64 benchmark on a Snapdragon 8 Elite; and any hardware TSO mode on Oryon that Android apps can reach. [inferred] Assume there is none. Keep TSO emulation per program (Rockstar launcher and services), because TSO everywhere is the most expensive FEX setting. *(02, questions 6, 11 and 15.)*

### 5. GTA V Enhanced (DX12) and GTA V Legacy on ARM64EC

**The cause, in plain words.** [doc] GTA V Enhanced (with Rockstar's Social Club) finds DXGI/D3D12 functions through their COM tables and rewrites the start of those functions to hook them. In ARM64EC Wine those functions are ARM64 code, so the x86 patch lands in ARM code and fails. The FEX wiki names the missing piece: vkd3d-proton's D3D12 functions need `hybrid_patchable`, which gives each function an x86-shaped entry point that can be patched safely. The same pattern breaks HedgeModManager's Detours hooks on ARM64EC DXVK (issue #153). *(02, question 1: this is in VKD3D-Proton 3.1 since 19 Aug 2026.)* *Corrected 3 Dec 2026 ([02](02-open-questions-answered.md), question 1):* merged on 19 Aug 2026 and released in 3.1 on 28 Oct 2026. It covers only the command-queue vtable, which its commit calls the only one GTA V Enhanced needs.

**Other blockers you may hit after that one** [report, other hardware]:
- athei/mach9 issue #260: GTA5_Enhanced.exe 1.0.1158.16 stops with ERR_GFX_D3D_NOD3D12 because "d3d12.dll loads d3d12core.dll only on the first device".
- MetalSharp-Wine PR #112: when the game is shown an NVIDIA RTX 4080, it takes the NVAPI/Streamline/DLSS paths under VKD3D-Proton + FEX and crashes. Their fix was to report an AMD Radeon RX 6800 XT. [inferred] Do not spoof an NVIDIA GPU on the Fold 7.
- frankea/Whisky #408 (macOS, D3DMetal): story mode runs once "vtable thunks and a dxgi.dll shim" are added, which confirms the hook is the main obstacle.
- thebcd69/bcd-games (iOS/Madeira, FEX ARM64EC) ships Rockstar launcher and GTA V Enhanced fixes, which shows the problem is solvable in an ARM64EC stack.

**Workarounds, cheapest first** [inferred unless labelled]: *(02, question 1: follow `kit/wine/ENHANCED.md` first; these are fallbacks.)*
1. **x86-64 dxgi.dll + d3d12.dll/d3d12core.dll (VKD3D-Proton x86_64 build) for GTA5_Enhanced.exe only.** *(Corrected 3 Dec 2026, chain L15.11: in GameNative this is already the normal container, since DXVK's `dxgi.dll` and VKD3D 3.1 are x64 builds.)* ARM64EC processes can load x64 DLLs, and the HedgeModManager reporter fixed the same kind of hook by using "Proton's x86-64 DXVK build for the game" [report]. Cost: D3D12 translation runs under FEX, so expect a noticeable CPU-side drop. The game, Wine and the rest of the process stay as they are.
2. **GameNative PR #2548 switch** (needs 1.4.2-prerelease or a master build, plus Proton 11.0-3). All of the game's 64-bit programs become x86-64 Wine processes, so every Wine DLL they load is emulated and NTSYNC is off. *Corrected 3 Dec 2026 (chain D13.49):* NTSYNC is off only in builds from before #2555 (`645da3f` and earlier); the prerelease's APKs of 3 Dec keep userspace ntsync in this mode (corrected under "PR #2548 details" above). Expect the largest CPU cost of the in-app options. Untested on GTA V.
3. **A fully x86-64 Proton container under FEX or Box64.** This is the FEX wiki's "fully emulating Wine" route. It is the most compatible and the slowest.

**GTA V Legacy (DX11).** [F7] Rockstar's launcher already works with per-program TSO, and only the activation code blocks it. *Corrected 3 Dec 2026 ([STATE.md](../STATE.md), "Fixes, and whether they work"):* a fact the owner supplied (see Caveats), not measured for this report; the phone's runs show the launcher working on F7 Wine 7013, and 7014 has not run it. No new ARM64EC blockers were found. [report] FEX-Emu issue #6118 concerns ScriptHookVDotNet under Proton 11 ARM64EC, so script mods may break even when the game runs.

### 6. Graphics layers for the Adreno 830

| Component | Newest | Date | What's new | Fold 7 advice |
|---|---|---|---|---|
| DXVK | 3.2 | 26 Nov 2026 | VK_EXT_present_timing, Reflex fix, VRAM eviction, D3D11 upload work, game fixes [doc] | Test only; keep 2.4.1-gplasync for Legacy until 3.x is proven on Turnip Gen8 |
| VKD3D-Proton | 3.1 | 28 Oct 2026 | QCOM fixes, aarch64 builds, push descriptors on Qualcomm, Wave32 workarounds, descriptor heap opt-in [doc] | Keep; it is your proven DX12 probe base |
| VKD3D-Proton master | 3.1-30b0eb9b (SeaNaxxx build) | 24 Nov 2026 | Post-3.1 master; the arm64ec build 3.1-bfdb811c is from 17 Nov [doc] | Try only for GTA V Enhanced testing |
| VKD3D-Proton fork | 3.0b-arm64ec-fex (weltenaichaos/FEX-D2-reforged) | Oct 2026 | ARM64EC build with frame pacing and latency patches for GameNative [doc] | Ideas, not daily use |
| Turnip A8xx | ShineeX1/A8xx-Mesa-Turnip "A830 Tuned" | Sep–Oct 2026 | Mesa 26.3.0-based, Vulkan 1.4.363, marked "EXPERIMENTAL" [doc]. *Corrected 3 Dec 2026 ([02](02-open-questions-answered.md), question 10):* 26.3 branched on 15 Oct and 26.3.0 was tagged on 9 Nov 2026, so a Sep–Oct build can only be a development snapshot [inferred] | Optional test against Gen8 V30/V38 |

- **Not verified this round:** the Mesa 26.3.x release dates, Mesa 27.0-devel A8xx changes, the newest Banners-Turnip / whitebelyash / StevenMXZ (v27.0.0-R3, Gen8 V39) builds, and WinNative mesh-shader emulation. [doc] Winlator 11.0's notes list Mesa Turnip 26.1.0 "with whitebelyash patches" for Adreno 8-series. *(02, question 10.)*
- **Qualcomm proprietary drivers newer than 512.800.39.** None were found from an official source. Unofficial driver blobs circulate in Android emulator communities, but their provenance is unclear; do not use them without knowing where they came from. *(02, question 7.)*
- **Frame generation.** [doc] GameNative 1.4.0 made Gamescope the default renderer, with Lossless Scaling frame generation (lsfg-vk) if you own Lossless Scaling. DroidDeck and Bannerlator also offer lsfg-vk.

### 7. Other Android front-ends

| App | Newest found | Date | Stack | What stands out |
|---|---|---|---|---|
| Winlator (brunodev85) | 11.2 | 19 Aug 2026 | Wine + Box64 (11.0 notes: Box64 0.4.0) | No 11.3 as of 12 Nov 2026 [report] |
| Winlator Bionic / Ludashi (StevenMXZ) | 5.0 | 11 Nov 2026 | Bionic, takes proton-wine .wcp.xz | "first release with Steam/FG Support" [report]. *Corrected 3 Dec 2026 ([02](02-open-questions-answered.md), question 8):* the git tags of 11 Nov 2026 are v5.1-h and v5-0-h |
| Winlator Cmod (coffincolors) | 13.1.1 | before 12 Nov 2026 | Wine/Proton .wcp.xz | [report]. *Corrected 3 Dec 2026 ([02](02-open-questions-answered.md), question 8):* the newest tag is `cmod_v13.1`, of Aug 2025; the project is dormant |
| Bannerlator (The412Banner) | 3.2.2 | 2026 | Proton bionic layers from GameNative; Box64 | Sleep(0) throttle switches; lsfg-vk [doc]. *Corrected 3 Dec 2026 ([02](02-open-questions-answered.md), question 8):* the newest is 3.3.1 (1 Dec 2026) |
| DroidDeck | 0.7.11 (25 Nov 2026, per the official droid-deck.com site); first Droid-Deck organisation release was 0.2.0 (28 Sep 2026) | Sep–Nov 2026 | Valve's ARM64 Steam client in proot + Gamescope; Valve's ARM64 Proton + FEX; per droid-deck.com, DroidDeck-Proton now updates itself to "GE-Proton11-12, DXVK 3.1.1, VKD3D-Proton 3.1" | FEX presets "Stability to Extreme + TSO"; components manager for FEX/DXVK/VKD3D; GE-Proton and proton-cachyos options; Decky Loader [doc/report]. *Corrected 3 Dec 2026 ([02](02-open-questions-answered.md), question 8; [DroidDeck's README](https://github.com/Droid-Deck/DroidDeck)):* 0.7.11 of 25 Nov 2026 is confirmed from the git tag. DroidDeck's README names droid-deck.dev as its official website, not droid-deck.com, and the report's own source list gives droiddeck.org. The details credited to the site were not re-checked |
| GameHub / GameHub Lite | Not verified | — | Older reports: "Proton9.0-arm64x-2", "dxvk-2.3.1-arm64ec-async", an "8Elite" profile [report, low-quality source] | Nothing current found. *Corrected 3 Dec 2026 ([02](02-open-questions-answered.md), question 8):* GameHub 6.3.2 (Oct 2026, from a third-party mirror's listing); GameHub Lite v5.1.8 (2 Jul 2026, git tag) |
| mihsian77/wine-proton-builder | proton-11.0-3-auto-20261130 | 30 Nov 2026 | Automatic bionic builds of GameNative proton_11.0-3, arm64ec including xtajit64 | A second, independent 11.0-3 build to compare against [doc] |

[inferred] DroidDeck is the most interesting comparison for the Fold 7. It is the only route found that runs Valve's own ARM64 Proton and Steam client, which makes it a good A/B test for any game that fails in GameNative. Costs: proot overhead; storage, which the official droid-deck.com site puts at about 3 GB for the runtime plus 1.1 GB for the desktop and emulators, before games (AndroidSage's install guide says roughly 4 GB for the first Proton and Steam download); and no custom Wine patches such as your F7 fixes. Not checked: MiceWine, YurNLator and WinNative app versions. *(02, question 8.)*

### 8. Android and Samsung platform factors

- **Android 17 / One UI 9.** [doc] GameNative PR #2520 documents an Android 17 beta crash on a Pixel 10 Pro XL: "SIGILL / ILL_ILLOPC at libdl.so+0x1058". adrenotools' linker-namespace bypass jumped into a page that still had ARM branch protection (BTI) turned on. The fix loads it lazily, clears BTI on the correct page, and refuses the call if it cannot. The same fix is pending upstream as bylaws/liblinkernsbypass#6. The PR itself warns that Android 17 is not tested and that custom drivers on an Adreno device with Android 17 are unverified, and libvortekrenderer.so still has the old code. **Advice:** do not install One UI 9 until a GameNative release that contains #2520 is reported working on an Adreno phone with Android 17.
- **16 KB pages.** [doc] GameNative's proton-wine builds are single SDK 28 builds with 16 KB page support that work on Android 9 and later. The Box64 0.4.6 preview targets non-4K pages.
- **/dev/ntsync on Samsung/Qualcomm GKI kernels.** No source was found. [inferred] The Debian wiki says the ntsync kernel module "has been merged to the mainline in Linux 6.14" (kernels from 6.10 had only part of the code), and phones of this generation ship older GKI kernels, so expect it to be missing. Check with `adb shell ls -l /dev/ntsync` and `adb shell uname -r`. GameNative's Wine log will say which backend it chose. *(02, question 3.)*
- **Not found:** Android 17 changes to phantom/child-process limits, SELinux, W^X/JIT or the low-memory killer that specifically hit Wine apps; GPU-accelerated Android Linux Terminal (AVF) on Samsung phones; and Samsung DeX behaviour with Wine apps. *(02, questions 4, 5 and 20.)*

### 9. Watch list, December 2026 to February 2027

| Item | Expected | Why it matters |
|---|---|---|
| GameNative 1.4.2-prerelease APK | Days (version bump merged 2 Dec 2026) | Ships #2520, #2548 and FEX 2611-gn-13 [doc/inferred] |
| FEX-2612 | Early Dec 2026 [inferred] | Disk cache and ARM64EC fixes; GameNative gn rebuilds follow |
| Wine 12.0-rc1 → 12.0 | Mid-Dec 2026 → mid-Jan 2027 [inferred] | Freeze; a chance to get the QueryFullProcessImageNameW fix in for 12.x. *Corrected 3 Dec 2026 (chain D13.46, D13.48):* rc1 and the freeze are set for Fri 4 Dec 2026 (wine-devel, 4 Nov); the freeze takes small fixes that name their bug or app, so 0001 can go in during it or after 12.0 |
| VKD3D-Proton 3.2 | Unknown; "A ton of important changes" promised [doc] | Descriptor heaps on by default; possible Qualcomm changes; watch for hybrid_patchable. *Corrected 3 Dec 2026 ([02](02-open-questions-answered.md), question 1):* the fix is already in 3.1, and none of master's 111 later commits extends it |
| Proton 11.0-4 / Experimental | Unknown | Next FEX bump for ARM64EC |
| Box64 0.4.6 | Unknown | Better 16 KB-page handling |
| Steam Frame waves | "by December or in 2027" [report] | More Qualcomm users testing Valve's ARM64 Proton |

## Recommendations

1. **Daily setup (no change needed):** GameNative v1.4.1, F7 Wine 11.0-2-7014, FEX 2611-gn-8 or newer, DXVK 2.4.1-gplasync, VKD3D-Proton 3.1, Turnip Gen8 V30/V38. *Corrected 3 Dec 2026 ([02](02-open-questions-answered.md), questions 2 and 10):* gn-9 to gn-13 only add code-map recording, so moving brings nothing for play. For DirectX 12 this folder prefers V38 or newer over V30; the Adreno 830 report keeps V30, the set-up the probe passed on ([STATE.md](../STATE.md), GTA V Enhanced row). *Corrected again 3 Dec 2026 (chain C12.3):* V30 starts the game; V38 is probed with it and a Banners-AIO build before Enhanced's first start and gets its own game A/B later (the status note above). Use TSO only for Rockstar's launcher and services.
2. **Build "F7 Wine 11.0-3" now.** Rebase your four fixes onto GameNative/proton-wine proton-11.0-3-20261201, or 20261130 (commit db338ed lineage). In any old prefix, delete the ntsync shm file before first launch. Compare the kernel and userspace ntsync log lines using PROTON_NO_KERNEL_NTSYNC=1. *(02, question 9: rebuilding 11.0-2 on `63a44331fa` is the smaller step.)* *Corrected 3 Dec 2026 ([02](02-open-questions-answered.md), question 9):* F7 Wine has 12 patches, not four; all 12 apply on `63a44331fa`.
3. **GTA V Enhanced test plan (after the 105 GB download):** first try x86-64 dxgi/d3d12/d3d12core (VKD3D-Proton x86_64) placed only for GTA5_Enhanced.exe. Then try PR #2548's switch on 1.4.2-prerelease. Keep a fully x86-64 container as the last resort. Report the GPU as Adreno, never NVIDIA. Record FPS and CPU load for each route. *(02, question 1: follow `kit/wine/ENHANCED.md` first.)*
4. **Upstream your fix.** File the QueryFullProcessImageNameW(PROCESS_NAME_NATIVE) lowercase-drive bug on WineHQ before 12.0-rc1. *Corrected 3 Dec 2026 (chain C13.3):* rc1 and the freeze are set for Friday 4 Dec 2026; during the freeze the merge request's description must name error 433 in Rockstar's launcher, or it waits for 12.0, about mid-January 2027.
5. **Stay on Android 16 / One UI 8** until #2520 ships and someone confirms it on an Adreno phone.

## Caveats

- Several 2026 news items come from aggregator sites (linuxcompatible.org, vr.org, tech-insider.org). Each core fact here was checked against a primary page (WineHQ, GitHub releases or PRs) where possible. The Steam Frame registry detail rests on a secondary source; the DroidDeck 0.7.11 version comes from the project's own droid-deck.com site. *Corrected 3 Dec 2026 ([02](02-open-questions-answered.md), question 8):* the version is confirmed from the git tag; DroidDeck's README names droid-deck.dev as its official website, not droid-deck.com (see the DroidDeck row in Details 7).
- Sources disagree on Winlator 11.0's date: one says 26 Sep 2025, while Android Authority covered it in April 2026 with Mesa 26.1. This does not change any advice above.
- GitHub pages sometimes returned stale cached copies, so the newest GameNative proton-wine tag may be later than 20261201.
- Nothing in this report was measured on your Fold 7 except the facts you supplied. All performance-cost statements for the GTA V workarounds are reasoning, not measurements.
- **Open questions not answered:** a vkd3d-proton hybrid_patchable patch or MR; what changed in FEX 2611-gn-13; whether Samsung's kernel has /dev/ntsync; Android 17 behaviour on Adreno; AVF Linux Terminal GPU support on Samsung; a hardware TSO mode on Oryon; official Qualcomm drivers newer than 512.800.39; the current GameHub, MiceWine, YurNLator and WinNative versions; the status of proton-wine PRs #142 and #122; Mesa 26.3/27.0 A8xx changes and the newest StevenMXZ/whitebelyash Turnip builds; any FEX-vs-Box64 benchmark on a Snapdragon 8 Elite. **All are answered in [02](02-open-questions-answered.md).**

## Sources returned with the report

- Wikipedia, Proton (software): https://en.wikipedia.org/wiki/Proton_(software)
- GameNative/proton-wine releases: https://github.com/GameNative/proton-wine/releases
- pro-gamer.gg, DXVK 3.2: https://pro-gamer.gg/dxvk-3-2-frame-pacing-wayland-gamescope-nvidia-reflex-gpu-linux/
- GameNative PR #2553: https://github.com/utkarshdalal/GameNative/pull/2553
- linuxcompatible.org, Wine 11.22: https://www.linuxcompatible.org/story/wine-1122-released-avx-for-arm64-addressspace-randomization-and-34-bug-fixes
- WineHQ wine-announce thread: https://list.winehq.org/hyperkitty/list/wine-announce@list.winehq.org/thread/36BODPMFN3URWTJ3BN5G23UBYHNI5X5M/
- WineHQ announcements: https://www.winehq.org/?announce=latest+
- Proton 11.0-3 release: https://github.com/ValveSoftware/Proton/releases/tag/proton-11.0-3
- Proton releases: https://github.com/ValveSoftware/Proton/releases
- NeoGAF, Proton 11 ARM64: https://www.neogaf.com/threads/proton-11-finally-adds-arm64-support-for-linux-arm.1695928/
- VKD3D-Proton changelog: https://github.com/HansKristian-Work/vkd3d-proton/blob/master/CHANGELOG.md
- proton-wine proton-11.0-3-20261127: https://github.com/GameNative/proton-wine/releases/tag/proton-11.0-3-20261127
- proton-wine proton-11.0-3-20261126: https://github.com/GameNative/proton-wine/releases/tag/proton-11.0-3-20261126
- Wikipedia, DXVK: https://en.wikipedia.org/wiki/DXVK
- linuxcompatible.org, DXVK 3.2: https://www.linuxcompatible.org/story/dxvk-32-released-presenttiming-for-smoother-frame-pacing-on-linux/
- VKD3D-Proton releases: https://github.com/HansKristian-Work/vkd3d-proton/releases
- Hacker News thread: https://news.ycombinator.com/item?id=45905850
- Linux Adictos, Wine 11.1: https://en.linuxadictos.com/Wine-11.1-arrives--marking-the-start-of-development-for-the-next-major-update-planned-for-2027..html
- Linux Adictos, Wine 11.5: https://en.linuxadictos.com/Wine-11.5-arrives-with-improvements-in-support-for-cy--almost-200-total-changes.html
- VGTimes, Proton 11 with NTSYNC: https://vgtimes.com/tech-and-hardware/153970-goodbye-micro-stutters-proton-110-with-ntsync-promises-fps-boost-where-only-overclocking-used-to-help.html
- proton-wine proton-11.0-2-20260928: https://github.com/GameNative/proton-wine/releases/tag/proton-11.0-2-20260928
- HedgeModManager issue #153: https://github.com/hedge-dev/HedgeModManager/issues/153
- DroidDeck 0.2.0: https://github.com/Droid-Deck/DroidDeck/releases/tag/0.2.0
- droiddeck.org: https://droiddeck.org/
- The412Banner/proton-wine build-bionic-layers-20261003-v12: https://github.com/The412Banner/proton-wine/releases/tag/build-bionic-layers-20261003-v12
- Vauzi-17/proton-wine proton-cachyos-11.0-ntsync-20260926-3: https://github.com/Vauzi-17/proton-wine/releases/tag/proton-cachyos-11.0-ntsync-20260926-3
- Bannerlator: https://github.com/The412Banner/Bannerlator
- GameNative PR #2520: https://github.com/utkarshdalal/GameNative/pull/2520
- GameNative: https://github.com/utkarshdalal/GameNative
- GameNative PR #2454: https://github.com/utkarshdalal/GameNative/pull/2454
- ProDanTe69/GameNative67 PR #28: https://github.com/ProDanTe69/GameNative67/pull/28
- FEX mirror on SourceForge: https://sourceforge.net/projects/fex.mirror/files/
- FEX releases: https://github.com/FEX-Emu/FEX/releases
- GameNative releases: https://github.com/utkarshdalal/GameNative/releases
- WinNative-Emu/Components fex-nightly-2610-e9c103412: https://github.com/WinNative-Emu/Components/releases/tag/fex-nightly-2610-e9c103412
- athei/mach9 issue #260: https://github.com/athei/mach9/issues/260
- MetalSharp-Wine PR #112: https://github.com/metalsharp/MetalSharp-Wine/pull/112
- frankea/Whisky issue #408: https://github.com/frankea/Whisky/issues/408
- thebcd69/bcd-games releases: https://github.com/thebcd69/bcd-games/releases
- Phoronix, DXVK 3.2: https://www.phoronix.com/news/DXVK-3.2-Released
- Android Authority, Winlator 11: https://www.androidauthority.com/winlator-v11-stable-release-android-pc-emulator-3657643/
- OverclockedHQ guide: https://overclockedhq.com/guides/winlator-gamehub-gamenative
- GameHub GTA V post (low-quality source): https://retroarchemu.gitlab.io/home/ngl-gamehub-cooked-this-is-the-best-gta-v-experience-that-ive-had-amongst-all-x86-emulators/
- mihsian77/wine-proton-builder proton-11.0-3-auto-20261130: https://github.com/mihsian77/wine-proton-builder/releases/tag/proton-11.0-3-auto-20261130
- box86.org: https://box86.org/
- OutputLag, Steam Frame: https://outputlag.com/hardware/steam-frame/
