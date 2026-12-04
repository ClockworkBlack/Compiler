# FEX

<!-- Written by kit/pool (python -m sourcepool). Edits here are overwritten; change research/pool/registry/ instead. -->

[doc] GitHub · https://github.com/FEX-Emu/FEX · checked weekly · followed because in the registry

**Why it matters:** GameNative bundles its own FEX builds: a FEX release reaches the phone through a GameNative release. A/B items for GTA V (kit manifest gtav-legacy).

**What the research learned:**
- FEX_DISKCACHE is real since FEX 2609 but untested on GameNative's FEX builds (report 11, FPS 04).

**The research is built on:** FEX-2611. Nothing newer has been released.

## Releases

- [**FEX-2611.1**](https://github.com/FEX-Emu/FEX/releases/tag/FEX-2611.1) “FEX Release FEX-2611.1” · 11 Nov 2026
  - This is just a minor stable release bump. Raw changes 5e18ae0dd FEXRootFSFetcher: Fixes Config setting 0ec72ac1a ImageTracker: Actually wire up config option for Volatile Metadata 16233b3b6 Windows: Fixes forced assert 01bcd23c8 CPUID: Fixes crash in CPUID 8f8c19f00 InstcountCI: Update 6c0dcff0c …
- [**FEX-2611**](https://github.com/FEX-Emu/FEX/releases/tag/FEX-2611) “FEX Release FEX-2611” · 5 Nov 2026
  - Read the blog post at FEX-Emu's Site! You know the drill, it's been around a month so that means we have a new release landing. A smattering of changes all over the codebase this time. Let's see what's interesting! CPU core index through TPIDRRO\_EL0 This is a fun feature that has come about …
- [**FEX-2610**](https://github.com/FEX-Emu/FEX/releases/tag/FEX-2610) “FEX Release FEX-2610” · 7 Oct 2026
  - Read the blog post at FEX-Emu's Site! We were a bit distracted this month with the X.Org Developer's Conference happening but we still managed to get some work done. Let's jump in and see what has changed. JIT changes This month brought some improvements to the JIT although less than typical. We …
- [**FEX-2609**](https://github.com/FEX-Emu/FEX/releases/tag/FEX-2609) “FEX Release FEX-2609” · 8 Sep 2026
  - Read the blog post at FEX-Emu's Site! "Kept you waiting, huh?" - Solid Snake, professional sneaky man. We're not going to sugar coat it, this last month was very busy and time just kept moving faster than expected. A ton of work landed this month so we're going to just need to pick some of the …
- [**FEX-2608**](https://github.com/FEX-Emu/FEX/releases/tag/FEX-2608) “FEX Release FEX-2608” · 5 Aug 2026
  - Read the blog post at FEX-Emu's Site! After what felt like a very quick month, it's time for another FEX release. We're busy writing improvements for next month's release already, so let's not distract for too long and smash through these changes! Removal of deprecated FEXInterpreter binary Back in …
- [**FEX-2607**](https://github.com/FEX-Emu/FEX/releases/tag/FEX-2607) “FEX Release FEX-2607” · 4 Jul 2026
  - Read the blog post at FEX-Emu's Site! Time certainly goes by quicker than you'd expect. We even managed to skip last months release because we were busy doing other things. Let's take that as an example and fly through the changes that we did over these past two months! Optimizations and fixes for …
- [**FEX-2605**](https://github.com/FEX-Emu/FEX/releases/tag/FEX-2605) “FEX Release FEX-2605” · 9 May 2026
  - Read the blog post at FEX-Emu's Site! We're not even going to do an intro this month, we got ourselves some new hardware this month to play with let's go! Various JIT fixes and performance improvements We can't keep getting away with it. An emulator optimizing and fixing bugs in its JIT? Unheard …
- [**FEX-2604**](https://github.com/FEX-Emu/FEX/releases/tag/FEX-2604) “FEX Release FEX-2604” · 9 Apr 2026
  - Read the blog post at FEX-Emu's Site! We were a little bit late this month for this release. Turns out getting distracted trying to hunt bugs for a week does that. Let's jump in to what has changed! More memory savings This month we have had some memory saving changes land, which is vitally …
- [**FEX-2603**](https://github.com/FEX-Emu/FEX/releases/tag/FEX-2603) “FEX Release FEX-2603” · 4 Mar 2026
  - Read the blog post at FEX-Emu's Site! Welcome back, take off your shoes and relax, it's been a while since our last release. With all of the regression hunting sorted out, we now have around two months worth of changes to go over. Let's jump in to some of the changes that happened! Steamwebhelper …
- [**FEX-2601**](https://github.com/FEX-Emu/FEX/releases/tag/FEX-2601) “FEX Release FEX-2601” · 7 Jan 2026
  - Read the blog post at FEX-Emu's Site! As the developers awaken from their holiday induced hiberation, another release is upon us in the new year! Let's see what we managed to implement before hibernation snuck up on us. Update thunks for Vulkan 1.4.337 This update is fairly important as Proton and …

## Pull requests and issues the research follows

- [#4484](https://github.com/FEX-Emu/FEX/issues/4484) issue: **open** 8 May 2025 · “Track stack accesses through register moves to remove more TSO accesses” · cited in research/13-fold7-firmware-and-android/sources.md
- [#5504](https://github.com/FEX-Emu/FEX/issues/5504) issue: **closed** 1 Jul 2026 · “\[arm64ec/proton\] dxgi.dll null dereference on start” · cited in research/fps/notes/gap-gtav-enhanced.md, research/fps/notes/verification/gap-gtav-enhanced.verify.md
- [#5833](https://github.com/FEX-Emu/FEX/issues/5833) issue: **open** 19 Oct 2026 · “STATUS\_ILLEGAL\_INSTRUCTION in emulated x86-64 mod DLL (Monster Hunter Rise + REFramework, ARM64EC)” · cited in research/09-gemini-fact-check-of-report-08.md, research/10-gemini-fact-check-of-research-archive.md
- [#6048](https://github.com/FEX-Emu/FEX/pull/6048) pull request: **merged** 21 Oct 2026 · “Implement support for AVX\_NE\_Convert” · cited in research/04-native-arm64-builds-vs-avx-translation.md
- [#6118](https://github.com/FEX-Emu/FEX/issues/6118) issue: **open** 10 Nov 2026 · “\[gta v\]: \[scripthockvdotnet\]” · cited in research/fps/notes/gap-gtav-enhanced.md, research/fps/notes/gtav-measurements.md
- [#6150](https://github.com/FEX-Emu/FEX/pull/6150) pull request: **open** 22 Nov 2026 · “Windows: Make ExtendedVolatileMetadata ranges take effect without listed instructions” · cited in expert/fex/09-wine-arm64ec-and-wow64.md, expert/fex/11-bleeding-edge-2026.md

## Merged in the last 30 days that match our words

- [#6195](https://github.com/FEX-Emu/FEX/pull/6195) “Misc: Use software fallback on Oryon only for RDSEED” · 3 Dec 2026 · matches adreno-830, "Oryon"
- [#6193](https://github.com/FEX-Emu/FEX/pull/6193) “InstcountCI: Fixes AVX-IFMA operations” · 1 Dec 2026 · matches "AVX"
- [#6190](https://github.com/FEX-Emu/FEX/pull/6190) “AVX-IFMA support” · 1 Dec 2026 · matches "AVX"
- [#6183](https://github.com/FEX-Emu/FEX/pull/6183) “github: Set up new ARMv9.0 runner” · 30 Nov 2026 · matches "Snapdragon"
- [#6058](https://github.com/FEX-Emu/FEX/pull/6058) “AVX-VNNI-INT(8/16) support” · 30 Nov 2026 · matches "AVX"
- [#6158](https://github.com/FEX-Emu/FEX/pull/6158) “HostFeatures: Move AVX feature flag” · 24 Nov 2026 · matches "AVX"
- [#6154](https://github.com/FEX-Emu/FEX/pull/6154) “Wow64: Implement fault-free synchronous signals” · 23 Nov 2026 · matches "arm64ec"
- [#6148](https://github.com/FEX-Emu/FEX/pull/6148) “FEXMingwTests: Adds AVX fault test” · 21 Nov 2026 · matches windows-arm, "arm64ec", "AVX"
- [#6147](https://github.com/FEX-Emu/FEX/pull/6147) “WOW64: Enable AVX support” · 21 Nov 2026 · matches "AVX"
- [#6143](https://github.com/FEX-Emu/FEX/pull/6143) “FEXGetConfig: Use new LSE2Size field to see unaligned granulrity” · 20 Nov 2026 · matches adreno-830, "Oryon"
- [#6139](https://github.com/FEX-Emu/FEX/pull/6139) “wow64/arm64ec: Stop tracking reserve only allocations” · 17 Nov 2026 · matches "arm64ec"
- [#6125](https://github.com/FEX-Emu/FEX/pull/6125) “FEXMingwTests: Adds a synchronous fault test” · 11 Nov 2026 · matches windows-arm, "arm64ec"
- [#6123](https://github.com/FEX-Emu/FEX/pull/6123) “ARM64EC: Remove no longer needed CONTEXT\_ARM64\_FEX\_YMMSTATE flag” · 11 Nov 2026 · matches windows-arm, "arm64ec", "AVX"
- [#6105](https://github.com/FEX-Emu/FEX/pull/6105) “DiskCache: Moves SVE/AVX from HostFeatureHash to ProcessHash” · 5 Nov 2026 · matches "arm64ec", "AVX"

## Issues and pull requests that match our questions

Reports, not facts: what users or developers say, unchecked.

- [#5948](https://github.com/FEX-Emu/FEX/issues/5948) “Upgrade x86 CI machine to Zen 6 when a suitable platform is available” · open 1 Dec 2026 · matches "AVX"
- [#6188](https://github.com/FEX-Emu/FEX/pull/6188) “Misc: Split RDRAND and RDSEED CPU features” · closed 30 Nov 2026 · matches adreno-830, "Oryon"
- [#5993](https://github.com/FEX-Emu/FEX/issues/5993) “Implement AVX for Wow64 wine” · closed 30 Nov 2026 · matches windows-arm, "arm64ec", "AVX"
- [#6180](https://github.com/FEX-Emu/FEX/issues/6180) “\[GTA San Andreas\]: hangs at end of intro cutscene with X87ReducedPrecision” · open 28 Nov 2026 · matches "GTA"
- [#6014](https://github.com/FEX-Emu/FEX/issues/6014) “.NET 6 (x64) CoreCLR JIT code hits "Invalid instruction in entry block" under ARM64EC FEX (Proton Experimental ARM64)” · open 26 Nov 2026 · matches windows-arm, "arm64ec", "Snapdragon"
- [#6164](https://github.com/FEX-Emu/FEX/issues/6164) “ARM64EC: x64 debug-register (hardware execute breakpoint) support is disabled — breaks PACE License Services (LDSvc.exe)” · open 25 Nov 2026 · matches windows-arm, "arm64ec"
- [#6137](https://github.com/FEX-Emu/FEX/issues/6137) “FEX x86 WOW64 support and x64 ARM64EC startup on Windows 11 23H2 (Cortex-A57)” · closed 24 Nov 2026 · matches windows-arm, "arm64ec"
- [#5901](https://github.com/FEX-Emu/FEX/issues/5901) “rt\_sigreturn leaves InSyscallInfo stale, causing later signal frames to overwrite the guest stack” · open 24 Nov 2026 · matches "Snapdragon"
- [#6133](https://github.com/FEX-Emu/FEX/issues/6133) “ARM64EC/WOW64 builds with ENABLE\_FEXCORE\_PROFILER: CompileBlock's ProfilerBlock costs ~18% CPU under Wine, even with tracing off” · closed 16 Nov 2026 · matches windows-arm, "arm64ec"
- [#6132](https://github.com/FEX-Emu/FEX/pull/6132) “Arm64EC: Process cross-process work inside a syscall callback” · closed 15 Nov 2026 · matches windows-arm, "arm64ec"
- [#6127](https://github.com/FEX-Emu/FEX/issues/6127) “ARM64EC: MonoHacks breaks Harmony/MonoMod-modded Unity Mono games, stale code runs after detours are (re)written (wrong call targets / …” · closed 13 Nov 2026 · matches windows-arm, "arm64ec"
- [#6107](https://github.com/FEX-Emu/FEX/issues/6107) “Dark Souls II: Scholar of the First Sin: stutter from code invalidation on VirtualProtect of unchanged code (ARM64EC)” · open 7 Nov 2026 · matches "arm64ec"
- [#6099](https://github.com/FEX-Emu/FEX/issues/6099) “\[Overwatch\] Loader fails on ARM64EC and x86-64 under FEX” · closed 4 Nov 2026 · matches windows-arm, "arm64ec"
- [#6098](https://github.com/FEX-Emu/FEX/issues/6098) “\[PGA TOUR 2K25\]: ARM64EC: access violation on an invalid managed pointer, or hang at course load (FEX-2607)” · open 4 Nov 2026 · matches windows-arm, "arm64ec"

## Code the research quotes

The latest commit that touched each file on its branch.

- [`FEXCore/Source/Interface/Config/Config.json.in` on main](https://github.com/FEX-Emu/FEX/blob/main/FEXCore/Source/Interface/Config/Config.json.in): 30 Nov 2026 “Use SVE{,2.1} SDOT for PMADDWD” · quoted in research/fps/notes/gtav-translation-stack.md, research/fps/notes/verification/gtav-translation-stack.verify.md
