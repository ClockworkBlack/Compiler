# 02 · Every open question, answered

> *Corrected 3 Dec 2026:* 17 statements below were overturned by later work; each is marked where it stands.

> Checked on 2 December 2026 against primary sources: the projects' own git history (tags, commits, pull-request heads and submodule pointers, read with `git`), release pages, and vendor or press pages where no code exists. *Corrected 3 Dec 2026 (questions 8 and 10 below):* the readings span 2–3 December 2026 (UTC); the YurNLator tag and Mesa main at `a41b0ca` are dated 3 Dec. Nothing here was measured on the owner's Fold 7. Where this file and the raw report ([01](01-deep-research-report.md)) disagree, this file wins; where it and [STATE.md](../STATE.md) disagree, STATE.md wins.
>
> Labels: **[F7]** measured on the owner's Fold 7 · **[F7-other]** another Galaxy Z Fold 7, named in the text · **[8E]** another Snapdragon 8 Elite / Adreno 830 device, not a Fold 7 · **[other]** other hardware · **[doc]** source code, commit, tag, release notes or documentation · **[vendor]** vendor statement · **[report]** user or press report · **[inferred]** reasoning from sourced facts · **[lead]** unverified.
>
> Dates of git tags and commits are the dates recorded in git. A GitHub release page can show a slightly later date.

## Answers at a glance

| # | Question | Short answer |
|---|---|---|
| 1 | Is there a vkd3d-proton `hybrid_patchable` fix for GTA V Enhanced? | **Yes, since 19 Aug 2026, in VKD3D-Proton 3.1**, which GameNative offers. *Corrected 3 Dec 2026 (question 1 below):* merged on 19 Aug 2026; the v3.1 tag that contains it is dated 28 Oct 2026. Valve's Proton 11.0-3 does not carry it; Proton Experimental and bleeding-edge do |
| 2 | What changed in FEX 2611-gn-13? | Only "code map" recording on top of gn-8's patch series. No change to speed or compatibility while code maps are off |
| 3 | Does the Fold 7's kernel have `/dev/ntsync`? | **No** (expected). The Fold 7 runs Android's 6.6 kernel; the driver was only finished in Linux 6.14. GameNative uses its userspace ntsync instead |
| 4 | Do Wine apps work on Android 17 with custom Adreno drivers? | GameNative's fix (#2520) is only in the 1.4.2 prerelease tag, with no APK yet (*corrected 3 Dec 2026:* its APK came on 3 Dec). The shared library's own fix is unmerged. DroidDeck runs on Android 17 Adreno phones. No GameNative report found |
| 5 | Can the Fold 7 run Proton in Android's Linux Terminal with GPU acceleration? | **No.** The Terminal is not available on the 8 Elite; Snapdragon support starts with the 8 Elite Gen 6. GPU acceleration exists only on the Pixel 10 |
| 6 | Does the Oryon CPU have a hardware TSO mode? | **No evidence of one.** Only Apple's chips have it. FEX uses ARM's LRCPC instructions instead |
| 7 | Official Qualcomm drivers newer than 512.800.39? | Only inside Samsung firmware: One UI 8.5 (V@0800.64.7) and One UI 9 (V@0800.64.8). There is no official standalone driver channel for phones |
| 8 | Current GameHub, MiceWine, YurNLator and WinNative versions? | GameHub 6.3.2; GameHub Lite 5.1.8; MiceWine's app repository is no longer public; YurNLator 1.2.0 (2 Dec) *Corrected 3 Dec 2026 (question 8 below):* its tag is dated 3 Dec 2026 (UTC); WinNative 0.8.0-beta (11 Oct) |
| 9 | Status of proton-wine PRs #142 and #122? | Both merged. #122 is in F7 Wine. **#142 is not**: F7 Wine is built from `a23e5548d1`, GameNative's own release from `63a44331fa`. GameNative's default `proton-11.0-2-arm64ec-13` is that release and contains #142 (confirmed inside the package, [03](03-error-433-upstream-and-default-build.md)) |
| 10 | Mesa A8xx state, and the newest Turnip builds? | Mesa 26.3.0 (9 Nov) has the 8 October KGSL wait fixes; most A8xx fixes since mid-October are only on Mesa main. Newest builds: StevenMXZ v40 (23 Nov), Banners-Turnip 20261202 (2 Dec) |
| 11 | Any FEX-vs-Box64 benchmark on a Snapdragon 8 Elite? | **Still none** |
| 12 | Wine 12.0 schedule? | *Corrected 3 Dec 2026:* announced on wine-devel on 4 Nov: 12.0-rc1 and the code freeze on Friday 4 Dec, a release candidate every week, the final "likely around mid-January" 2027 (chain D13.46). Was: no freeze announced by 2 Dec; by precedent 4 or 11 Dec |
| 13 | Is the error-433 bug (F7 patch 0001) fixed upstream? | **No.** Wine master of 2 Dec still rejects lowercase drive letters. It has never been reported to WineHQ, and no merge request, wine-staging patch or Valve Proton branch fixes it ([03](03-error-433-upstream-and-default-build.md)) |
| 14 | What is the state of Wine's own Android driver? | Active again in 2026. The Android front-ends do not use it |
| 15 | Is lazy AFP upstream? Can FEX use TPIDRRO_EL0 for RDTSCP? | Lazy AFP is still only in K1r0h's `xla` branch. FEX uses TPIDRRO_EL0 only when the kernel fills it, which Android kernels do not |
| 16 | Which of Valve's ARM64 Proton DLLs are ARM64EC, which ARM64X? | Wine's own DLLs are ARM64X; DXVK, dxvk-nvapi and vkd3d-proton are ARM64EC. *Corrected 3 Dec 2026 (question 16 below; chain D15.43):* Wine's own DLLs, DXVK and vkd3d-proton are ARM64X; dxvk-nvapi is ARM64EC |
| 17 | Is FEX-2612 out? | **No.** 149 commits are waiting on FEX main. *Corrected 5 Dec 2026 (chain D13.18):* true of 2 Dec only; FEX-2612 was tagged on 4 Dec; the count was 349, which no range reproduces |
| 18 | What is in GameNative 1.4.2? | A prerelease tag of 2 Dec with 42 merged changes. No APK found. *Corrected 3 Dec 2026:* the APK was published on 3 Dec (13:29 UTC), built from `f674209`, five commits after the tag's first target (chain O16.2). *Corrected again 3 Dec 2026 (chain D16.46, D16.49):* five commits after `645da3f`, where the tag pointed on 2 Dec; its first target was `0c0650e`, one commit before that. The release has two APKs, the standard one and a Quest build (question 18) |
| 19 | Kernel version and page size? | A European Fold 7 on One UI 8.5 reports kernel 6.6.98 and 4 KB pages. The owner's phone has not been read |
| 20 | Samsung DeX with Wine apps? | Works with GameNative on a Galaxy S25 Ultra. One UI 8.0's DeX loses controller sticks when the phone's screen turns off (fixed in 8.5) |

---

## 1. The `hybrid_patchable` fix for GTA V Enhanced

**Answer: it exists, has been in VKD3D-Proton 3.1 since it was released (28 Oct 2026), and GameNative already offers 3.1.** The raw report said the fix "has not appeared in any vkd3d-proton release". That was wrong.

- **The fix.** vkd3d-proton PR #3217, "Support hybrid_patchable on the command queue vtable", by Ryan Houdek (FEX developer, author of the FEX wiki page). Merged as commit `20c0ab2` on 19 Aug 2026; tag `v3.1` (`4522cc1`, 28 Oct 2026) contains it [doc].
- **What it does, per its commit message** [doc]:
  - GTA V Enhanced hooks D3D12 vtable entries as part of its anti-tamper checks.
  - When those entries are ARM64EC or ARM64X code, the x86 game writes x86 instructions into ARM64 code and crashes.
  - The fix gives each entry a small x86 "fast-forward" trampoline that the game can patch safely. The author says it should cost nothing unless the code is actually modified.
  - It covers only the command-queue vtable, which the commit calls the only one GTA V Enhanced needs. The author reports the game then gets in-game "on ARM hosts" (no device named).
- **Nothing newer.** VKD3D-Proton master has 111 commits after v3.1 (to `55efc53`, 2 Dec 2026), and none extends `hybrid_patchable` [doc].
- **Valve's own Proton differs by branch** [doc]:
  - **Proton 11.0-3** (tag = `proton_11.0` head `e78e123`) pins vkd3d-proton `b5cecb2`, the head of vkd3d-proton's `proton-11` branch. That branch is built on v3.0a and **does not** contain the fix.
  - **Proton Experimental** (`experimental_11.0` head `7d2df86`, 25 Nov) pins `30b0eb9`, which **does**.
  - **Proton bleeding-edge** (head `1d3a63c`, 2 Dec) pins `f8c1cae`, which **does**.
- **GameNative.** Its "VKD3D 3.1" component (`vkd3d-proton-3.1-gn1`) is built from 3.1, so the fix is in its source either way. The repo's earlier reading found it is the x64 build, which runs under FEX inside the ARM64EC container, where the game's hook writes x86 code over x86 code [doc, earlier reading in `research/fps/notes/gap-gtav-enhanced.md`]. Either way the hook should not crash [inferred]. *Settled 3 Dec 2026 (chain D15.37–D15.39, L15.9):* it is the x64 build [doc]: the gn-3.1 workflow packs `vkd3d-proton-3.1-gn1.wcp` from the x64 build (versionName 3.1-gn1), and the manifest's id 3.1-gn1-0 is that package's. The fix applies only under `#ifdef __arm64ec__`, so the x64 build compiles none of it and needs none. Only the hosted file's own header is unread (chain O15.2).

**What it means for the Fold 7.** Follow [`kit/wine/ENHANCED.md`](../../kit/wine/ENHANCED.md) as written: VKD3D 3.1 in the normal ARM64EC container first. The raw report's "cheapest first" list (x86-64 `dxgi`/`d3d12` first) is not needed as a first step. *Corrected 3 Dec 2026 (chain D15.40, D15.41, L15.11):* its first item is GameNative's normal container already, since DXVK's `dxgi.dll` and VKD3D 3.1 are both x64 builds. GameNative's x86-64 process switch (#2548, the Enable Anti-Cheat mode) and a fully x86-64 container stay as fallbacks [inferred]. Other start-up blockers are still possible (the `d3d12core` load check, NVAPI paths when an NVIDIA GPU is reported); see `research/fps/notes/gap-gtav-enhanced.md`. If Enhanced is ever tried in DroidDeck or another Valve-Proton app, pick **Proton Experimental or bleeding-edge**, not 11.0-3 [inferred].

## 2. What changed in FEX 2611-gn-13

**Answer: gn-9 to gn-13 add only "code map" recording. Translation behaves exactly as in gn-8 while code maps are off.**

- **How the builds are made** [doc: `GameNative/FEX`, `gamenative/README.md`]. The `gamenative` branch holds no FEX source. CI takes upstream FEX at the release named in `gamenative/UPSTREAM` (`FEX-2611.1`), applies the patches listed in `series` in order, and packages a FEXCore `.wcp`. `SERIES_VERSION` is 13.
- **Tags:** gn-5 (29 Oct), gn-6 (6 Nov), gn-7 (15 Nov), gn-8 (22 Nov), gn-9 (26 Nov), gn-10 and gn-11 (1 Dec), gn-13 (2 Dec); there is no gn-12 tag [doc].
- **Patches 0001–0013, already in gn-8** [doc]:
  - fixes for protected launchers and anti-tamper stepping (from Dmage22's FEX-D2 and tarikbc's series);
  - ARM64EC reporting of non-image views;
  - volatile code regions turned opt-in (`FEX_EXP_VOLATILE=1`);
  - a load fence that restores x86 load order next to volatile metadata (it fixed a Counter-Strike 2 crash);
  - offline code-cache and WoW64 exception fixes;
  - honouring `FEX_EXTENDEDVOLATILEMETADATA` ranges.
- **Patches 0014–0024, added in gn-9 to gn-13, all "code map"** (13 commits in `gn-8..gn-13`) [doc]:

  | Patch | Records |
  |---|---|
  | 0014 | targets of indirect jumps and calls |
  | 0015 | the map's last part, flushed at process exit |
  | 0016 | extension records (a container for the kinds below) |
  | 0017 | code pages that changed after translation |
  | 0018 | entries reached after a context restore |
  | 0019, 0020 | guest blocks that ran, with run counts and time to first run |
  | 0021 | instruction families decoded (x87, AVX, AVX2 and so on) |
  | 0022 | unaligned atomic and acquire/release instructions |
  | 0023 | a summary of translated code |
  | 0024 | `FEX_ENABLECODEMAP` (default 0): writes code maps without turning on code caching |
- **Where the maps go.** GameNative 1.4.2-prerelease uploads them through its "Upload FEX code data" feature (#2549, #2550, #2552). In the official app that feature is on by default; it also sends pages of a game's own executable code and a list of its program files (see `kit/gamenative/patches/0003`, which turns it off by default in the F7 build) [doc].

**What it means.** Moving from gn-8 to gn-13 brings nothing for GTA V's frame rate or compatibility [inferred from the patch scope]. If GameNative moves an existing container to gn-13 (new containers default to it on master), check that "Upload FEX code data" is off.

## 3. `/dev/ntsync` on the Fold 7's kernel

**Answer: no, as expected. Userspace ntsync stays the fast path on this phone.**

- **Kernel.** A European Fold 7 (SM-F966B, One UI 8.5, 5 June 2026 security patch) reports kernel `6.6.98-android15-8-…-4k`, 4 KB pages [report: another Fold 7 model, GitHub issue of 19 Jul 2026]. The US SM-F966U1 uses the same chip and kernel line [inferred]; the owner's phone has not been read.
- **ntsync.** The driver was merged in Linux 6.10 but marked broken; the finished version went into Linux 6.14 (early 2025) [report: Phoronix; *corrected 3 Dec 2026:* press is [report], not [doc]]. A 6.6 kernel has no ntsync driver [inferred]. Hobbyist custom kernels backport it for rooted phones [report], which a locked SM-F966U1 cannot use.
- **What GameNative's Wine does about it** [doc: `GameNative/proton-wine`, `android/ntsync_android/README.md`]:
  1. It opens `/dev/ntsync` and tests it with a real ioctl, because the node can exist and still be blocked, for example by SELinux.
  2. If that fails, it switches to the userspace library ntsync-android and logs `ntsync: no usable /dev/ntsync, using userspace ntsync.`
  3. `PROTON_NO_KERNEL_NTSYNC=1` forces userspace; `PROTON_NO_NTSYNC=1` turns ntsync off entirely (which cost 62 % on the one phone that tried it, FPS research 04).

**Confirm on the phone** (wireless adb, 1 minute): `adb shell uname -r`; `adb shell ls -l /dev/ntsync` (expect "No such file or directory"); and while a game starts, `adb logcat | grep -i ntsync`.

## 4. Android 17 / One UI 9 with custom Adreno drivers

**Answer: still unproven for GameNative. Keep the "do not update" decision.**

- **GameNative #2520** fixes a start-up crash in adrenotools' linker-namespace bypass under Android 17 [doc]. Its author tested on a Pixel 10 Pro XL beta and says custom drivers on an Adreno phone with Android 17 are unverified (raw report, topic 8). *Corrected 3 Dec 2026 ([the Adreno 830 horizon fact-check](../adreno-830/notes/verification/horizon.verify.md), horizon-21 and finding 10):* read in the PR itself, the crash was seen on a Pixel 10 Pro XL with an Android 17 beta; the fix was tested on an AYN Odin 3 (Android 15, Adreno 830) and, as a small test program, on a Retroid Pocket 6 (Android 13). The PR says "Custom drivers on an Adreno device with Android 17 are unverified."
  - It was merged on 27 Nov 2026 (`7a79381`). It is in the `v1.4.2-prerelease` tag of 2 Dec, not in v1.4.1 [doc].
  - No APK is attached to that prerelease [doc, see question 18]. *Corrected 3 Dec 2026 (chain O16.2, D16.4):* true on 2 Dec, when the release run on `645da3f` (#72) was cancelled before its release job; since 3 Dec, 13:29 UTC, the release has `gamenative-v1.4.2-prerelease.apk` (and a Quest build), built from `f674209`, where the tag now points.
- **The shared library is still unfixed upstream** [doc]:
  - bylaws/liblinkernsbypass PR #6, "Resolve linker symbols on first use, not from a constructor", is by Henrik Rydgård (the PPSSPP developer); its commit is dated 9 Nov 2026.
  - It is not merged; the library's master is unchanged since 10 Sep 2024.
  - So every app that bundles the library needs its own copy of the fix [inferred].
- **Field reports on Android 17 Adreno phones** come only from DroidDeck:
  - Galaxy S25 (Adreno 830, One UI 9) ran Portal 2 through DroidDeck 0.6.7 on 31 Oct [8E report, FPS 08 ledger];
  - Xiaomi 18 Pro (Adreno 845, Android 17) runs DroidDeck 0.6.7 with its own Turnip on both driver slots [report, DroidDeck issue #2041].

  DroidDeck loads Turnip inside its own Linux runtime, so this does not prove GameNative's path [inferred]. GameNative's GitHub issues return nothing for "Android 17" (its support is on Discord) [doc].
- **Platform rules.** Android 17's other changes for apps (memory limiter and so on) are covered in `research/12-fold7-heat-fix/evidence/W12-…` (item W12-10) and FPS 06. Nothing new was found.

**What it means.** The repo already says not to update (one-way update; a new driver empties Banana Native's pipeline cache). Add: wait until a GameNative release (not prerelease) with #2520 is reported working with custom drivers on an Adreno phone on Android 17.

## 5. Android's Linux Terminal (AVF) with GPU acceleration

**Answer: not on the Fold 7, so there is no "Proton in a Linux VM" route.**

- Samsung's Linux Terminal works on its Exynos phones. Galaxy S25 owners on One UI 8 found it greyed out, and the Fold 7 was reported as not making the cut while the Exynos Flip 7 did [report: Samsung Community Sept 2025; SammyGuru].
- Snapdragon support appears first on the newest chips. The REDMAGIC 12 Pro (Snapdragon 8 Elite Extreme Gen 6) was confirmed on 4–5 Nov 2026; older Snapdragons are still out [report: Android Authority, 5 Nov 2026].
- GPU acceleration in the Terminal (gfxstream) was first seen only on the Pixel 10, in an Android 16 QPR2 beta, exposing 47 of 142 Vulkan extensions [report: June 2026].

## 6. A hardware TSO mode on Oryon

**Answer: no evidence of one. Keep per-program TSO in FEX, as F7 Wine already does.**

- FEX's own long article on emulating the x86 memory model (September 2026) [doc]:
  - Apple's chips have a hardware TSO toggle, which FEX uses on Asahi Linux.
  - On other ARM CPUs FEX relies on the LRCPC instruction family (LRCPC, LRCPC2, LRCPC3).
  - It measured Qualcomm's third-generation Oryon (Snapdragon X2 Elite): fast aligned LRCPC loads, and "coherent cachelines" that make unaligned atomics inside one 64-byte line cheap. It found no TSO toggle.
- The Fold 7's Snapdragon 8 Elite uses the second-generation Oryon, which the article did not test [inferred].
- The Linux interface for switching a thread to TSO (`PR_SET_MEM_MODEL`, proposed in 2024) was written for Apple chips and lives in the Asahi kernel [doc: LWN, linux-arm-kernel]. Android kernels do not have it [inferred].
- Report 03 (B5) already lists the Fold 7 CPU's features: LSE, LRCPC/LRCPC2, LSE2, FlagM, AFP; no SVE.

## 7. Official Qualcomm drivers newer than the phone's 512.800.39

**Answer: newer official drivers come only with Samsung firmware. There is no official standalone channel for phones.**

- **The phone** reports Vulkan 512.800.39, which is V@0800.39 (build `4316f069ec`), the One UI 8.0 driver [F7; W12-4].
- **Newer official builds** sit inside newer firmware [report: device logs collected in W12-2, W12-4]:
  - V@0800.64.7 with One UI 8.5 (seen on an SM-F966U on 20 Aug 2026);
  - V@0800.64.8 (build `0603ba43d2`, Vulkan 512.800.64) with One UI 9.
- **Qualcomm's updatable drivers are for Windows laptops only** (Snapdragon Control Panel; Adreno 32.0.181.0 in October 2026) [vendor/report].
- **A possible future channel.** On 23 Sep 2026 Android Authority, relaying Geekerwan, reported that Qualcomm plans better official GPU-driver support for PC games on Android and is considering DirectX 12 support. It did not say whether chips older than the 8 Elite Gen 6 would get it [report].
- **Community packages** [doc]:
  - StevenMXZ's driver repository posts Qualcomm A8xx drivers v891.7 (5 Oct, marked as extracted from Honor firmware), v891.11 (23 Oct, from Xiaomi sources), v891.14 (6 Nov) and v891.17 (24 Nov).
  - These are other phones' proprietary drivers with no clear licence. This repository neither stores nor links them (the same policy as report 02, which lists the 800.51 and 842.6 packages taken from GameHub).
- **Cost of any driver change.** It also empties Banana Native's pipeline cache (W12-7). *Corrected 3 Dec 2026 (Banana Native v0.3.54 (41b24b42ee, public mirror github.com/Kaoz625/BananaNative), `dm/gfx/vk_android/vka_pso.c` lines 141–238, read 3 Dec 2026; chain D3.21):* that holds for a new build of the phone's own driver, as a firmware update brings (W12-7): Banana Native's cache for the system driver then starts empty. A custom driver keeps a cache file of its own, so trying one starts that driver's cache empty and leaves the system driver's alone; switching back starts warm [doc].

## 8. Current versions of the other Android front-ends

| App | Newest | Date | Notes |
|---|---|---|---|
| GameHub (GameSir) | 6.3.2 | Oct 2026 | Third-party mirror's "latest version" listing [report]; report 01 dates 6.3.2 to 21 Oct |
| GameHub Lite (Producdevity) | v5.1.8 | 2 Jul 2026 | git tag [doc]; still on the GameHub 5.x base |
| MiceWine | — | — | The app repository `KreitinnSoftware/MiceWine-Application` is no longer public (git asks for a login); its RootFS generator was archived on 16 Jan 2026; the remaining `KreitinnSoftware/MiceWine` repo's last commit is 1 Oct 2026 ("Upload logo") [doc]. A third-party store lists an app update on 3 Sep 2026 [report] |
| YurNLator | v1.2.0 | 3 Dec 2026 (UTC) | git tag [doc]; v1.1.4 was 21 Nov |
| WinNative | v0.8.0-beta | 11 Oct 2026 | git tag [doc]. Its Drivers repository reached v1.19 on 29 Sep. Its Components repository publishes weekly packs (`Weekly-2026-11-20`) with Box64/WowBox64 0.4.5 nightlies, ARM64EC DXVK and VKD3D nightlies, and FEX nightlies |
| DroidDeck | 0.7.11 | 25 Nov 2026 | git tag [doc] |
| Winlator (official) | v11.2.0 | tag commit 12 Jun 2026 | report 01 dates the release to 19 Aug [doc] |
| Winlator Ludashi | v5.1-h / v5-0-h | 11 Nov 2026 | git tags [doc] |
| Bannerlator | 3.3.1 | 1 Dec 2026 | git tag [doc] |
| Winlator Cmod (coffincolors) | cmod_v13.1 | Aug 2025 | dormant [doc] |

None of these changes the choice of GameNative for the Fold 7. DroidDeck remains the one way to run Valve's own ARM64 Steam client and Proton for an A/B test (see question 1 for which Proton to pick).

## 9. proton-wine PRs #142 and #122, and what F7 Wine is built from

**Answer: both are merged. #122 is in F7 Wine; #142 is not, because F7 Wine is built from the commit the tag points at, while GameNative built its release one commit later.**

- **#142**, "ntdll: recycle private unnamed semaphores without a server round trip", was squash-merged into `proton_11.0-2` as `63a44331fa` on 20 Nov 2026 [doc].
  - It adds seven build-time patch files (ntdll's file, process, security, server and sync code; the server's handle and process code) and the build-script lines that apply them.
  - `WINE_SEMAPHORE_RECYCLE=0` turns it off.
  - Its author measured a Unity game on an AYN Odin 3 (8 Elite, fan): 30–31 → 40–44 fps; wineserver fell from about 20 % to 1 % of a core [8E; FPS 08 ledger, `translation-stack-13`].
- **#122**, "Native ARM64 WoW Forever and Battle.net GPU drawing on Android", was squash-merged as `4967fba42` on 9 Nov 2026 [doc]. It brings copyable ARM64 syscall thunks, stops exception dispatch that makes no progress, zeroes debug registers in ARM64 exception contexts, adds an NLS fallback, reads Vulkan images back from other processes, and changes winex11 start-up. **#119** (the `Sleep(0)` throttle and the receive fast path, for DOOM 2016) was merged as `03e3e34f9` the same day [doc].
- **The finding** [doc]:
  - The tag `proton-11.0-2-20261120` points at `a23e5548d1` (15 Nov), the same commit as the tag `proton-11.0-2-20261115`.
  - The release page of 20 Nov says it was "Built from commit: 63a4433". So GameNative's own 20261120 build has #142.
  - The F7 workflow's default `base_ref` is `a23e5548d1`. So F7 Wine 7001–7014 have #119 and #122 but **not #142**.
  - *Confirmed later the same night ([03](03-error-433-upstream-and-default-build.md), part B):* GameNative's in-app default `proton-11.0-2-arm64ec-13` is this 20261120 build. It is identical file for file except its version number, and its `ntdll.so` contains #142's switch `WINE_SEMAPHORE_RECYCLE`; F7 7014's does not [doc].
- **The 11.0-3 builds** (`proton-11.0-3-20261126` to `-20261201`) carry #142's and #122's patch files and apply them in the ARM64EC build script [doc].
- **Dry run in this session** (no compile) [doc]:
  1. Checked out `63a44331fa`.
  2. Applied the 12 F7 patches with `git am`: clean.
  3. Applied the build script's 93 patches in its own order with `git apply`, as the script does: 92 apply.
  4. The one failure, `arm64ec/dlls_wow64_syscall_c.patch`, fails the same way without the F7 patches. It also fails at `a23e5548d1` (86 patches), so it is in GameNative's own list and present in today's builds too.
  5. All seven semaphore patches apply cleanly on top of the F7 patches.
- **A trap worth knowing.** The build script applies its patches in a loop with no check, so a patch that stops applying silently drops out of the build [doc: `build-scripts/build-step-arm64ec.sh`]. The F7 workflow could fail the job on any `git apply` error except that one known failure [lead].

**To get #142 into F7 Wine.** GitHub › **Actions** › **F7 proton-wine build** › **Run workflow**, with `base_ref` = `63a44331fa731813d55cea5f5e914c5995e4033b` and everything else as before. Then run Rockstar's launcher once on it before trusting it with the game.

## 10. Mesa's A8xx state and the newest Turnip builds

**Answer: Mesa 26.3.0 has the 8 October KGSL fixes for how Turnip waits on the GPU. Most A8xx fixes since mid-October are only on Mesa main and in community builds. For DirectX 12 on the Fold 7, prefer Turnip Gen8 V38 or newer over V30.** *Corrected 3 Dec 2026 (chain C12.3):* not "prefer". V38 is probed beside V30 before Enhanced's first start and gets its own game A/B later, but V30 starts the game: a passing probe makes a driver eligible, not better. The whole order is under "What it means for the Fold 7" below.

**Releases.** The 26.3 branch point was 15 Oct; 26.3.0 was tagged on 9 Nov and 26.3.1 on 18 Nov; 26.2.8 on 25 Nov. Main (27.0-devel) was at `a41b0ca` on 3 Dec 00:54 UTC [doc: gitlab.freedesktop.org].

**In Mesa 26.3.0** [doc]:
- Adreno 830v1 chip ID (`2061a5e`, 19 Aug);
- gen8 multi-plane descriptor fix (`d286f87`, 25 Aug);
- gen8 `TEX_LINE_OFFSET` fix (`7ea5e51`, 2 Sep);
- Adreno X2-85 chip ID (`d09fa96`);
- a two-slice Adreno 840 chip ID (`07ea979`, 13 Oct, by GameNative's developer);
- Danylo Piliaiev's series of `tu/kgsl` fixes of 8 Oct, for example "Correctly merge timestamps and sync files" (`1da50a1`), "Always round up the wait timeout" (`6cb65e6`) and "Correctly interpret poll result in wait_any" (`9dea49d`). Banners-Turnip credits this series (Mesa MR 44838) with the fix that stopped DirectX 12 waiting on the GPU every frame: a DX12 demo went from 378 to 1,422 fps on an Adreno 750 under X11 [doc; other].

**Backported to 26.3.0** (*corrected 3 Dec 2026*: Mesa's 26.3.0 notes list it, and 26.3.1's have no A8xx line; chain D12.10): A8XX buffer descriptors use `NUM_ELEMENTS` (`25248e6`, !45930), so buffers of 1 GiB and more keep their size [doc].

**Only on main (27.0-devel)** [doc]:
- splitting very large indirect draws and indirect-count draws on A8xx (`14656ce`, `7638039`, 22 Oct, from a Qualcomm engineer);
- Adreno 829 chip ID (22 Oct);
- LRZ fast-clear and pitch fixes on A8XX (`2ce86ee`, `e1852a3`, 4 Nov);
- the gen8 VPC GMEM cache rework (`d600762`, 19 Nov) and its typo fix (MR 46551, `901c006`, 20 Nov);
- Adreno 831 chip ID (20 Nov) and gen8 crash-dump decoding (20 Nov);
- the gen8 `fibers_per_sp` fix and the QCTDD10982019 hardware workaround (`f6e1717`, `791d6d0`, 24 Nov, Rob Clark);
- Adreno 812 (25 Nov) and Adreno 825 (27 Nov).

**Builds** [doc]:

| Build | Date | What it is |
|---|---|---|
| StevenMXZ Turnip Gen8 **V38** / v27.0.0-R1 | 19 Oct 2026 | whitebelyash's `turnip/gen8` stack plus Mesa main (27.0.0) and WinNative patches; for A840, A830, A829, A825, A810; Vulkan 1.4.363. *Corrected 3 Dec 2026 (chain D12.62, D12.63):* the release holds two A8xx zips from two build recipes, both on Mesa main's `f28352d117` (19 Oct). The plain one adds five common KGSL and A8XX fixes (a zero-timeout poll among them), the `turnip/gen8` stack and 64 KiB compute shared memory; the Patched one is the recipe behind the release note's "Winnative patchs/hacks", with gralloc and mesh-shader emulation and no gen8 stack [doc]. GameNative's V38 zip is 2,765,405 bytes, the plain zip's size, not the Patched one's (2,805,553), so it is most likely the plain build [inferred] |
| StevenMXZ Gen8 **V39** / v27.0.0-R2 | 7 Nov 2026 | Adds unmerged patches for AAA games and speed (the author suggests the unpatched build if it misbehaves); Vulkan 1.4.367 |
| StevenMXZ **v40** / v27.0.0-R3 | 23 Nov 2026 | One driver for A6xx, A7xx and A8xx with all patches built in; Vulkan 1.4.368 |
| Banners-Turnip **v27.0.0-20261202**, A8xx zip | 2 Dec 2026 | Mesa main `3d0986d`; the gen8 stack, WinNative's mesh-shader emulation and wave32, and three GPU-hang fixes; CI-checked, not device-tested |

StevenMXZ's repository is now called `Adreno-Tools-Drivers`. whitebelyash's own CI tags stop at `tu_v30`–`tu_v32` (commits of 29 Jul 2026); his gen8 stack now lives in `whitebelyash/mesa-unified`.

**What it means for the Fold 7** [inferred]:
- GameNative's "Turnip Gen8 V38" is StevenMXZ's V38. Built after 8 Oct from Mesa main, it carries the KGSL wait fixes. *Corrected 3 Dec 2026 (chain D12.63, D12.69):* its base, Mesa main `f28352d117` of 19 Oct, has the 8 October KGSL wait-any change, and its build recipe adds a zero-timeout poll; it lacks the 21 Nov repair of that change (`baa85bd`, !46332) and the 24 Nov private-memory fix (`791d6d0`) [doc].
- "Turnip Gen8 V30", GameNative's default for Adreno 8xx, is a build of about 1 May 2026 (FPS research 04). It predates those fixes and Mesa 26.1's A830 enablement. *Corrected 3 Dec 2026 ([the Adreno 830 report](../adreno-830/README.md), section 3.2):* V30 is the default for the Adreno 830–839 only, and its source already has the Adreno 830 entry (UBWC 5 and 6, LRZ on). It does lack the 8 October KGSL wait fix, which V38 has.
- The DirectX 12 probe passed on V30 [F7]. *Corrected 3 Dec 2026 (chain D8.27):* the probe passed [F7], on V30 as the set-up was recorded. The file names no driver: its `TU_DEBUG=noconform,nolrz`, which GameNative sets for a "gen8" driver name, is the only mark of one.
- Before Enhanced's first start, run the probe once on V38 (ENHANCED.md step 5); if it passes, use V38 for Enhanced. *Corrected 3 Dec 2026 ([ENHANCED.md](../../kit/wine/ENHANCED.md), step 2):* that run is item 5 of its step 2, "run the probe"; its step 5 is "play". Keep the A/B for Legacy (DX11) as FPS research 04 describes. *Corrected again 3 Dec 2026 (chain C12.3, O12.1, O12.2, O17.6):* a pass does not make V38 Enhanced's driver. GTA V follows one driver order. Before Enhanced's first start, run the probe on V30, V38 and a Banners-AIO build of 24 Nov 2026 or later (R3 optional; the probe list also has System and V30 with `FD_DEV_FEATURES=supports_double_threadsize=0`); a driver that fails a must line (12_0, tiled buffer and texture lines ok) is out. V30 starts the game, since a pass makes a driver eligible, not better. Then one A/B, V30 against that Banners-AIO with `nolrz` set the same on both; V38's own game A/B follows. System is only Legacy's DirectX 11 fallback. V38's later Mesa (the 8 October KGSL wait fixes) is why it is in the probe list and gets its own game A/B; it does not make it the first driver.

## 11. FEX against Box64 on a Snapdragon 8 Elite

**Answer: still no controlled comparison.** The nearest are both off-target:
- a Reddit comparison on a Snapdragon 8 Gen 2 (Witcher 3: Box64 0.3.6 and 0.3.7 against FEXCore 2511), which could not be read;
- a non-game test on a Cortex-A53 (January 2026), where each translator won one of two workloads [other].

FEX stays the choice for GTA V because Rockstar's launcher works under FEX with ARM64EC and failed under GameNative's Box64 path (report 02).

## 12. Wine 12.0 schedule

**Answer (corrected 3 Dec 2026): announced. Wine 12.0-rc1 and the code freeze are set for Friday 4 Dec 2026, with a release candidate every week and the final release "likely around mid-January" 2027** [vendor: wine-devel, "Code freeze", 4 Nov 2026; chain D13.46]. *Confirmed 5 Dec 2026 (chain D13.58):* the tag `wine-12.0-rc1` was made on Friday 4 Dec. *Was: "not announced; expect 12.0-rc1 on Friday 4 or 11 Dec" [inferred from precedent]. This check had looked at GitLab, Bugzilla and the news pages, not at the mailing list.*

- The latest development releases are `wine-11.22` (13 Nov) and `wine-11.23` (27 Nov). Master was still taking changes on 2 Dec (`7736055`) [doc].
- **Last year's pattern** [doc: WineHQ news]: 10.20 came on 28 Nov 2025, 11.0-rc1 a week later on 5 Dec, weekly release candidates after that, and 11.0 on 13 Jan 2026. *Added 3 Dec 2026 (chain D13.47):* the announced rc1 day held every year from 2022 to 2025, and 11.0's candidates paused for two weeks over New Year [doc: the wine-mirror tags; vendor: wine-devel].
- WineHQ's GitLab and Bugzilla web pages sit behind an anti-bot check, but their APIs answer plain clients ([03](03-error-433-upstream-and-default-build.md)). Neither showed a 12.0 freeze announcement here; it was on the wine-devel list (corrected 3 Dec 2026).
- **The freeze rule** [vendor: wine-devel, "Welcome to code freeze!", 5 Dec 2025; chain D13.48]: during last year's freeze only small, targeted fixes that mention their bug or app were taken; the changes held back went into 11.1 (23 Jan 2026). If this year's rule is the same [inferred], 0001 can go in during the freeze.

## 13. The error-433 bug upstream (F7 patch 0001)

**Answer: still present in upstream Wine.**
- In Wine master `7736055` (2 Dec 2026), `QueryFullProcessImageNameW` in `dlls/kernelbase/debug.c` still fails with `STATUS_NO_SUCH_DEVICE` unless the first character is `'A'`–`'Z'` [doc].
- No 2026 commit touched that code [doc: Wine's 2026 history].
- *Settled later the same night ([03](03-error-433-upstream-and-default-build.md), part A):* WineHQ's Bugzilla and GitLab APIs answer plain clients. No bug report and no merge request in any state covers it; all 773 open merge requests still carry the check; wine-staging and Valve's three Proton Wine branches do too [doc].

Patch 0001 already carries a conformance test, so it can go upstream as it is. Filing it is the owner's call (STATE.md, open item 4). *Corrected 3 Dec 2026 (chain C13.3):* during the 12.0 freeze, from Friday 4 Dec, its merge request's description must name what it fixes, error 433 in Rockstar's launcher; otherwise it waits for 12.0, about mid-January 2027. Was: "before 12.0-rc1 is the natural moment".

## 14. Wine's own Android driver

**Answer: active again in 2026, but not used by any of the Android front-ends.**
- 51 commits in 2026 touched `dlls/wineandroid.drv` [doc].
- Twaik Yont's series of May–June 2026 runs the Android driver and Wine as separate processes, moves the driver's calls to a socket and raises the minimum to Android 9 (SDK 28). Rémi Bernon's graphics refactors continued through 17 Nov.
- GameNative, Winlator and their forks draw through X11 or Gamescope instead [doc/inferred].

This is a lead for the future, nothing to act on.

## 15. Lazy AFP, and RDTSCP through `TPIDRRO_EL0`

**Lazy AFP is still out of tree** [doc]:
- `K1r0h/FEX`, tag `FEX-2611.1-xla` (27 Nov 2026), is FEX-2611.1 plus "lazy AFP" for ARM64EC (FPCR writes cut from 7.3 % to 0.75 % of process CPU in FFXIV), two SSE shuffle optimisations and a perf map. *Corrected 3 Dec 2026 (the tag's commit `56435ea`, read with git; chain D13.19, D4.14):* the commit is dated 28 Nov 2026, 03:36 UTC, and the fork's repository is now named FEX-xla [doc].
- It is built for XIVLauncher-Android and imports there as a zip. It is not a GameNative `.wcp`.
- Upstream FEX main has no lazy-AFP commit.
- K1r0h's SHUFPS→PSHUFD lowering *was* merged upstream as FEX PR #6169 on 26 Nov, so it will be in FEX-2612.

**RDTSCP and RDPID** [doc: FEX commit `2d4f40b`, 2 Nov 2026]:
- FEX can use `TPIDRRO_EL0` as the CPU core index on Linux when a `prctl` says the kernel fills it. That takes RDPID from about 127 cycles (a system call) to about 1.
- Windows always fills that register; upstream Linux has other plans for it.

Android kernels do not fill it [inferred], so on the Fold 7 these instructions keep the slow path.

*Corrected 5 Dec 2026 (chain L13.41, replacing L13.17):* under Wine there is no slow path. FEX's Windows build, without the kernel's CPU index, hides RDTSCP and RDPID in CPUID and treats both as unimplemented instructions; the system-call path exists only in FEX's Linux build (FEX `efe2bb7`).

## 16. Which of Valve's ARM64 Proton DLLs are ARM64EC or ARM64X

From Valve's Proton 11 `Makefile.in` (branch `proton_11.0`, which is tag `proton-11.0-3`) [doc]:
- The ARM64 build adds `aarch64-unix`, `aarch64-windows` and `arm64ec-windows`. Wine is configured with `--enable-archs=arm64ec,aarch64,…`, so Wine's own DLLs are ARM64X (ARM64EC and ARM64 code in one file).
- DXVK, dxvk-nvapi and vkd3d-proton are built for `i386`, `x86_64` and `arm64ec`. On ARM64 they are **ARM64EC, not ARM64X**. *Corrected 3 Dec 2026 (https://github.com/ValveSoftware/Proton at `e78e123`, tag `proton-11.0-3`: `Makefile.in` lines 736–737, 764–769 and 861–862; commits `784ab1c` and `d5b5b76`; read 3 Dec 2026; chain D15.43):* DXVK (since `784ab1c`, 23 Jul 2026, "makefile: Build DXVK as ARM64X modules on ARM64.") and vkd3d-proton (since `d5b5b76`, 6 Aug 2026) get `-marm64x` in their arm64ec target's CFLAGS and LDFLAGS, so both are ARM64X: ARM64 and ARM64EC code in one file. Only dxvk-nvapi stays plain ARM64EC [doc].
- Compiler flags: `-march=armv8.2-a -mtune=cortex-x3`.

A pure ARM64 Windows program cannot load ARM64EC graphics DLLs (report 05). *Corrected 3 Dec 2026 (chain L2.12, L15.18, L13.24):* that holds for dxvk-nvapi only. By format such a program could load Valve's DXVK and vkd3d-proton; no run has checked this [inferred]. Valve's Proton reaches the phone only through DroidDeck, and 11.0-3's vkd3d-proton (`b5cecb2`) still lacks the hook fix of question 1, so GTA V Enhanced's hook still crashes in its ARM64X code there [inferred].

## 17. FEX-2612

**Answer: not out on 2 Dec 2026.** Upstream tags stop at `FEX-2611.1` (11 Nov) [doc]. Main has 149 commits since then (96 without merges; `git rev-list --count FEX-2611.1..efe2bb7`; *corrected 5 Dec 2026:* this said 349, which no range reproduces) [doc], including:
- AVX-IFMA and AVX-VNNI-INT8/16 support;
- "WOW64: Enable AVX support" (Jacek Caban, 21 Nov), the FEX side of Wine 11.23's 32-bit AVX change;
- `int 0x81` and fault-free synchronous signals on WOW64;
- a disk-cache format bump;
- no more tracking of reserve-only allocations on WOW64/ARM64EC;
- K1r0h's SHUFPS lowering.

GameNative's gn series has to be rebased before the app can offer it [inferred].

*Corrected 5 Dec 2026 (chain D13.18; `git ls-remote` and the tag object of github.com/FEX-Emu/FEX, read 5 Dec 2026):* true of 2 Dec only. **FEX-2612 was tagged on 4 Dec 2026 at 22:23 UTC**: an annotated tag, "FEX Release FEX-2612", on commit `76adaa0f69` ("Docs: Update for release FEX-2612"), 154 commits after FEX-2611. FEX-2611.1 (11 Nov) is a point release on its own branch, not an ancestor of FEX-2612. The tag holds "WOW64: Enable AVX support" (`5009290f7`), "Bump disk cache version" (`a5de9ccab`), K1r0h's SHUFPS lowering (#6169), AVX-IFMA and AVX-VNNI-INT8/16, and the WOW64 `int 0x81` and synchronous-signal changes [doc]. GitHub's release page could not be opened here. The rebase above still stands: no GameNative FEX build was checked for FEX-2612 [inferred].

## 18. GameNative 1.4.2

**Answer: a prerelease tag only.** *Corrected 3 Dec 2026 (chain D16.4, D16.46, D16.49; the release page, GameNative's release runs #72 and #73, the downloaded APK and `git log 645da3f..f674209`, read 3 Dec 2026):* true of 2 Dec only: the release run on `645da3f` (#72) was cancelled before its release job, so the page was the bare tag. Since 3 Dec the tag points at `f674209`, five commits on (#2554, #2555, #2558, #2560, #2561; 47 after v1.4.1). The release has two APKs, built there by run #73 at 13:29 UTC: `gamenative-v1.4.2-prerelease.apk` (SHA-256 `3ad48ad9831e4e49c1de856ed9d9e463856d030825f3f26b442e93c7fd7ed12b`) and the Quest headsets' `-legacy-xr` build [doc].
- `v1.4.2-prerelease` is commit `645da3f`, tagged on 2 Dec 2026 at 15:24 UTC [doc].
- It has 42 merged changes after v1.4.1, counting the version bump [doc], including:
  - #2520 (Android 17);
  - #2548 (x86-64 Wine processes in an ARM64EC container);
  - #2549, #2550 and #2552 (FEX gn-10, gn-11 and gn-13 as defaults, with the code-map uploads of question 2);
  - #2537, #2538 and #2540 (code pages and program-file lists uploaded);
  - #2515 (the bundled `lsteamclient` detected by Proton 11.0-2/11.0-3 prefix);
  - #2519 (Rockstar helper for Epic copies);
  - #2476 (GNAudio, a lower-CPU audio option);
  - #2551 (.NET Framework installed from a game's own installer).
- The release page lists two assets. On GitHub those are the automatic source archives; no APK was seen [doc/inferred].
- The kit's GameNative patches apply to `c1dc119` (30 Nov), which is inside this prerelease [doc].

## 19. Kernel version and page size

- A European Fold 7 (SM-F966B, One UI 8.5) reports kernel 6.6.98 and 4 KB pages [report].
- GameNative's proton-wine builds work with both 4 KB and 16 KB pages [doc], so page size is not a concern here.
- **Read the owner's phone:** `adb shell uname -r` and `adb shell getconf PAGE_SIZE`.

## 20. Samsung DeX with Wine apps

- On a Galaxy S25 Ultra in DeX, GameNative with Turnip ran older and lighter PC games well [8E report: Android Authority, 14 Aug 2026].
- One UI 8's rebuilt DeX stops a controller's analog sticks as soon as the phone's own screen turns off; keyboard and mouse keep working. Samsung fixed this in One UI 8.5 [8E report].
- The owner's phone is on One UI 8.0 (W12-4), so expect that bug in DeX [inferred].

## Added 3 Dec 2026 (chain link 15)

Where the desk read behind chain link 15's [D15.38, D15.40 and D15.41](../../chain/15-vkd3d-proton.md) was made: the files, lines, blobs and hashes, moved here so that the link stays within its size. All were read on 3 December 2026; nothing was run.

- **GameNative's manifest and package names (D15.38)** [doc]. `manifest.json` at `7db6dde` (PR #2343's merge, 4 Nov 2026), `645da3f` and `f674209` (git). At `f674209`, under `app/src/main/java/`: `com/winlator/contents/ContentsManager.java` lines 582–584 (an installed package is named type-versionName-versionCode) and 613–641; `app/gamenative/utils/ManifestComponentHelper.kt` lines 81–89; `app/gamenative/ui/screen/xserver/XServerScreen.kt` lines 6244–6248 and 6605–6631. https://github.com/utkarshdalal/GameNative/pull/2343: its title change and an outdated review thread, read through the research fetch tool.
- **Where the container's DXGI comes from (D15.40)** [doc]. GameNative `f674209`, under `app/src/main/java/app/gamenative/`: `ui/screen/xserver/XServerScreen.kt` lines 6529–6555 and 6605–6631 (the first range is lines 6524–6550 at `14c5905`); `utils/downloader/DXWrapperDownloader.kt` lines 46–66.
- **The header reads (D15.41)** [doc]. GameNative `f674209` and `14c5905`, `app/src/main/assets/dxwrapper/`: `dxvk-2.4.1-gplasync.tzst` (blob `8dee4f2`), `dxvk-2.6.1-gplasync.tzst` (`f69e96a`) and `vkd3d-2.14.1.tzst` (`c5f61b1`), the same blobs at both commits. From https://github.com/Arihany/WinlatorWCPHub/releases/download/: `DXVK/dxvk-3.1.1.wcp` (sha256 `c6ef2fc8…`), `DXVK-GPLASYNC/dxvk-gplasync-2.7.1-1.wcp` (`e905591a…`) and, as the control, `DXVK-ARM64EC/dxvk-arm64ec-3.1.1.wcp` (`f3765e35…`). Read with a Python PE reader and llvm-readobj 18.1.3. The control, which is not in GameNative's list, also says machine 0x8664, but it has a CHPE metadata pointer and `.hexpthk` and `.a64xrm` sections, and llvm-readobj 18 prints it as ARM64EC (0xA641).
