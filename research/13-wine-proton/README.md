# Report 13: Wine and Proton for the Galaxy Z Fold 7, December 2026

> *Corrected 3 Dec 2026:* 17 of this page's own statements below were overturned by later work; each is marked where it stands. The table in section 3 records what 02 overturned in the raw report; its rows count here only where the check itself was corrected.

> Compiled on 2 December 2026 for the owner's Galaxy Z Fold 7 (SM-F966U1, Snapdragon 8 Elite for Galaxy, Adreno 830, 16 GB, Android 16 / One UI 8.0, no root).
>
> The folder has two parts:
> - a deep-research report on the newest Wine and Proton work ([01](01-deep-research-report.md), raw);
> - a check of every question that report left open, done against the projects' own git history ([02](02-open-questions-answered.md)).
>
> Where 01 and 02 disagree, 02 wins. Where this folder and [STATE.md](../STATE.md) disagree, STATE.md wins. Nothing here was measured on the phone.
>
> Labels: **[F7]** measured on the owner's Fold 7 · **[F7-other]** another Galaxy Z Fold 7, named in the text · **[8E]** another Snapdragon 8 Elite / Adreno 830 device, not a Fold 7 · **[other]** other hardware · **[doc]** source code, commit, tag, release notes or documentation · **[vendor]** vendor statement · **[report]** user or press report · **[inferred]** reasoning from sourced facts · **[lead]** unverified.

## 1. Bottom line

- **Keep the current stack for playing.** Nothing released since 25 November beats it on paper:
  - GameNative v1.4.1;
  - F7 Wine 7014; *Corrected 3 Dec 2026 ([STATE.md](../STATE.md), "Fixes, and whether they work"):* Rockstar's launcher has worked on 7013; 7014 has run only the DirectX 12 probe, and its launcher run is still open (open item 6);
  - FEX 2611-gn;
  - DXVK 2.4.1-gplasync for Legacy, VKD3D-Proton 3.1 for Enhanced;
  - Turnip Gen8 through **Wrapper**.
- **F7 Wine is missing one of GameNative's speed patches.**
  - The F7 builds start at `a23e5548d1`, the commit the tag `proton-11.0-2-20261120` points at. GameNative built its own 20261120 release one commit later, from `63a44331fa`.
  - That commit adds PR #142, which recycles semaphores without a trip to wineserver. Its author measured +29 to +47 % in one Unity game on an 8 Elite handheld, one launch per arm, the device at about 100 °C [8E] (*corrected 4 Dec 2026: it said +35 %; chain D13.3*).
  - Changing one field in the build workflow brings it back. A dry run shows every patch still applies [doc]. *Corrected 3 Dec 2026 ([02](02-open-questions-answered.md), question 9):* all 12 F7 patches and the seven semaphore patches apply; of the build script's 93 patches 92 apply, and the one failure is in GameNative's own list and fails the same way without the F7 patches.
  - Confirmed inside the packages ([03](03-error-433-upstream-and-default-build.md)). GameNative's default `proton-11.0-2-arm64ec-13`, which GTA V's container ran until 1 December, has #142's switch in its `ntdll.so`; F7 7014 does not. Moving the container to F7 Wine therefore also removed semaphore recycling [doc].
- **Nobody upstream knows about the error-433 bug.** It has never been reported to WineHQ, and no merge request, wine-staging patch or Valve Proton branch fixes it. F7 patch 0001 is the only fix [doc; 03].
- **GTA V Enhanced's ARM64EC hook problem has a fix, and GameNative's build cannot hit the problem.**
  - The fix is VKD3D-Proton 3.1 (PR #3217, merged 19 Aug 2026) [doc]. The deep-research report missed it.
  - *Corrected 3 Dec 2026 (chain D15.37–D15.39, L15.9):* the fix is compiled only into ARM64EC builds. GameNative ships 3.1 as an x64 build (its build recipe and version id), run by FEX, which neither has the fix nor needs it. Only the hosted file's own header is unread (chain O15.2).
  - Valve's own Proton 11.0-3 lacks it; Proton Experimental and bleeding-edge have it [doc]. That matters only for a DroidDeck test.
- **For DirectX 12, prefer Turnip Gen8 V38 or newer over V30.** V30 is from about May 2026 and predates Mesa's 8 October fixes to how Turnip waits on the GPU. With those fixes, a DirectX 12 demo went from 378 to 1,422 fps on an Adreno 750 [other; inferred for the dates]. *Corrected 3 Dec 2026 (chain C12.3, O12.1, O12.2, O17.6):* not "prefer". GTA V follows one driver order: before Enhanced's first start, run the DirectX 12 probe on V30, V38 and a Banners-AIO build of 24 Nov 2026 or later (R3 optional; the probe list also has System and V30 with `FD_DEV_FEATURES=supports_double_threadsize=0`); a driver that fails a must line (12_0, tiled buffer and texture lines ok) is out. V30 starts the game, since a pass makes a driver eligible, not better. Then one A/B, V30 against that Banners-AIO with `nolrz` set the same on both; V38's own game A/B follows. System is only Legacy's DirectX 11 fallback. V38's later Mesa (the 8 October KGSL wait fixes) is why it is in the probe list and gets its own game A/B; it does not make it the first driver.
- **Still do not install One UI 9.** GameNative's Android 17 fix (#2520) is only in the 1.4.2 prerelease (its APK came on 3 Dec; corrected 3 Dec 2026, chain O16.2), nobody has reported custom drivers on an Adreno phone with Android 17, and the shared library's own fix is still unmerged [doc].
- **No hidden wins on this phone:**
  - no kernel ntsync, so userspace ntsync stays;
  - no hardware TSO mode;
  - no GPU-accelerated Linux VM;
  - no official driver update outside Samsung firmware [doc; report; inferred].

## 2. What to do, in order

1. **Nothing new before the next session.** STATE.md's open items 1 to 3 stand: read the phone cool, Ocarina run A, then the GTA V steps.
2. **Before Enhanced's first start**, run the DirectX 12 probe once more on **Turnip Gen8 V38** ([`kit/wine/ENHANCED.md`](../../kit/wine/ENHANCED.md), step 5). *Corrected 3 Dec 2026 ([ENHANCED.md](../../kit/wine/ENHANCED.md), step 2):* that run is item 5 of its step 2, "run the probe"; its step 5 is "play". If it passes, use V38 for Enhanced. *Corrected again 3 Dec 2026 (chain C12.3, O12.1):* not V38 alone, and not "use it if it passes". Probe V30, V38 and a Banners-AIO build of 24 Nov 2026 or later (R3 optional; the list also has System and V30 with `FD_DEV_FEATURES=supports_double_threadsize=0`), about 2 minutes each, one change per run in the same container; heat does not void it. A driver that fails a must line is out, and V30 starts the game (section 1).
3. **Rebuild F7 Wine with GameNative's semaphore patch.**
   - GitHub › **Actions** › **F7 proton-wine build** › **Run workflow**.
   - Set `base_ref` = `63a44331fa731813d55cea5f5e914c5995e4033b` and leave the rest as before.
   - It adds PR #142 and nothing else. Run Rockstar's launcher once on it before using it for the game.
   - It pairs well with STATE.md's open item 6, the lean F7 build without the diagnostics.
4. **When GameNative 1.4.2 ships as an APK**, read its notes. It brings #2520 (Android 17), #2548 (x86-64 Wine processes, needs Proton 11.0-3) and a much larger "Upload FEX code data" feature. Keep that switch off; the F7 GameNative build already defaults it off. *Corrected 3 Dec 2026 (chain D16.46, D16.48, D16.49):* its APKs came on 3 Dec, built from `f674209`, where the tag moved that day. That build also adds in-game upscaling (#2554, off by default) and a code-map recorder for Mono and .NET games (#2560, downloaded only while Upload FEX code data is on). Installing it over 1.4.1 is one-way (database version 30 to 31; STATE.md, open item 12).
5. **Upstream, the owner's call:** send F7 patch 0001 (the error-433 fix) to WineHQ. *Corrected 3 Dec 2026 (chain D13.46–D13.48, C13.3):* Wine 12.0-rc1 and its code freeze are set for Friday 4 Dec (wine-devel, 4 Nov). Last year's freeze took small fixes that name their bug or app, so 0001 can go in during the freeze with a description that names error 433 in Rockstar's launcher, or after 12.0, about mid-January 2027. Nobody else has reported or fixed it; [03](03-error-433-upstream-and-default-build.md) has a draft summary and what to include.
6. **Watch for:**
   - FEX-2612 (*came 4 Dec 2026*, chain D13.18): watch for GameNative's gn series rebased onto it;
   - the tag `wine-12.0` (*`wine-12.0-rc1` came on 4 Dec 2026*, chain D13.58): Wine's GitHub mirror has tags but no releases, and the kit's release watch reads only releases (chain B13.12);
   - Proton 11.0-4 or a new Experimental;
   - VKD3D-Proton 3.2 (*came 4 Dec 2026*, chain D15.45: its descriptor heaps need a driver that lists them, which no Adreno driver does);
   - the GameNative 1.4.2 APK (*corrected 3 Dec 2026*, chain D16.46: it came on 3 Dec; watch now for a full release, and check an APK's SHA-256 before installing, since each push of the tag rebuilds it under the same name);
   - Mesa main's newer A8xx fixes reaching a Turnip build that GameNative offers.

## 3. Corrections to the deep-research report

| The report said | Checked | Where |
|---|---|---|
| The `hybrid_patchable` fix "has not appeared in any vkd3d-proton release" | It is in v3.1 (commit `20c0ab2`, merged 19 Aug 2026) | 02, question 1 |
| GTA V Enhanced workarounds, cheapest first: x86-64 `dxgi`/`d3d12` | Already GameNative's normal container: its DXVK `dxgi.dll` and VKD3D 3.1 are x64 builds, run by FEX (*corrected 3 Dec 2026*, chain D15.37–D15.41, L15.11). Follow ENHANCED.md; the fallbacks are Enable Anti-Cheat (x86-64 processes), then a fully x86-64 container | 02, question 1 |
| Proton 11.0-3 uses "the Proton 11 branches" of DXVK and VKD3D-Proton | True, and that vkd3d-proton branch (`proton-11`) is built on v3.0a without the fix | 02, question 1 |
| Move new containers to FEX 2611-gn-13 | gn-9 to gn-13 only add code-map recording; nothing to gain for play | 02, question 2 |
| v1.4.1 "shipped 2611-gn-8" | #2489 added gn-8 to the manifest on 22 Nov, before the v1.4.1 tag, and #2518 took it out on 26 Nov. The released app reads the manifest from GameNative's master branch, so v1.4.1, once it has fetched the list since 26 Nov, offers gn-9, gn-10, gn-11 and gn-13 and no gn-8, unless gn-8 was downloaded before (list read 3 Dec; gn-12 was never listed). The default for new containers stayed gn-7 (#2454; FPS research 04) (*corrected 3 Dec 2026*, GameNative commits `52f0f22` and `0fe3d65`, `ManifestRepository.kt` at `14c5905`; chain D1.28) | 02, question 2 |
| Build an F7 Wine on 11.0-3 now | The smaller step is to rebuild on `63a44331fa` (11.0-2 plus #142). The 11.0-3 builds are still marked "for testing purposes only" and are needed only for #2548 | 02, question 9 |
| Open questions (driver builds, Mesa A8xx, PRs #142 and #122, ntsync, AVF, TSO, app versions, FEX vs Box64) | All answered | 02, questions 2–11 |

## 4. Newest versions on 2 December 2026

*Corrected 3 Dec 2026 ([02](02-open-questions-answered.md), questions 8 and 10):* the readings span 2–3 December 2026 (UTC); Mesa main at `a41b0ca` and the YurNLator tag are dated 3 Dec.

| Component | Newest | Date | For the Fold 7 |
|---|---|---|---|
| Wine, development | 11.23 | 27 Nov | GameNative's Proton 11 is based on Wine 11.0. Features from 11.2x arrive only through a rebase or a backport [inferred] |
| Valve Proton | 11.0-3; Experimental; bleeding-edge | 24 Nov; 25 Nov; 2 Dec | On Android only through DroidDeck |
| GameNative proton-wine | `proton-11.0-3-20261201` (testing only) | 1 Dec | 11.0-2 stays GameNative's default |
| GameNative app | v1.4.1; `v1.4.2-prerelease` (its APKs since 3 Dec, built from `f674209`; *corrected 3 Dec 2026*, chain D16.46: this said "tag only") | 25 Nov; 2 Dec (tag) | Stay on v1.4.1 for the GTA V tests; the move is one-way (STATE.md, open item 12) |
| FEX | FEX-2611.1 | 11 Nov | FEX-2612 not out |
| GameNative FEX | 2611-gn-13 | 2 Dec | Code maps only since gn-8 |
| Box64 | v0.4.4 (a v0.4.5-1 tag exists, 7 Aug) | 2 Aug | Fallback only |
| DXVK | 3.2 | 26 Nov | Keep 2.4.1-gplasync for Legacy until 3.x is tested on this phone |
| VKD3D-Proton | 3.1 (master `55efc53`, 2 Dec) | 28 Oct | Has the Enhanced hook fix (ARM64EC builds only; GameNative's 3.1 is x64; *corrected 3 Dec 2026*, chain D15.37–D15.39) |
| Mesa | 26.3.1; main is 27.0-devel | 18 Nov; 3 Dec | A8xx fixes made after mid-October are only on main |
| Turnip builds | StevenMXZ v40; Banners-Turnip 20261202 | 23 Nov; 2 Dec | GameNative offers Gen8 V30 and V38 |
| Qualcomm driver | phone 512.800.39 (V@0800.39); One UI 9 V@0800.64.8 | — | Newer only with firmware |
| Wine 12.0 | rc1 not tagged on 3 Dec | rc1 and the code freeze Fri 4 Dec (wine-devel, 4 Nov); final about mid-January 2027 | *Corrected 3 Dec 2026* (chain D13.46, D13.47) |

## 5. Files in this folder

| File | What it is |
|---|---|
| [01-deep-research-report.md](01-deep-research-report.md) | The deep-research report as delivered on 2 December 2026, raw, with a note of what 02 overturned |
| [02-open-questions-answered.md](02-open-questions-answered.md) | Twenty questions answered from primary sources, each with labels, sources and what it means for the Fold 7 |
| [03-error-433-upstream-and-default-build.md](03-error-433-upstream-and-default-build.md) | The two checks 02 left open. The error-433 bug was never reported to WineHQ and nothing fixes it upstream, with a draft for filing it. GameNative's default `proton-11.0-2-arm64ec-13` contains PR #142 and F7 7014 does not, shown inside the packages |
| [sources.md](sources.md) | Every source: git objects read (repository, commit or tag, date), release pages, vendor pages, news and user reports |

## 6. How this was checked

- **Git:** tags, commits, pull-request heads and submodule pointers were read directly, with `git`, from these repositories:
  - Wine (GitHub mirror), Valve's Proton, VKD3D-Proton, DXVK;
  - FEX, GameNative's FEX series, K1r0h's FEX fork;
  - GameNative's proton-wine and app, Box64;
  - Mesa (gitlab.freedesktop.org);
  - the Turnip build repositories, the Android front-ends, and bylaws/liblinkernsbypass.
- **One dry run:** the 12 F7 patches plus the build's 93 patches applied at `63a44331fa`. *Corrected 3 Dec 2026 ([02](02-open-questions-answered.md), question 9):* 92 of the 93 applied; the one failure, `arm64ec/dlls_wow64_syscall_c.patch`, fails the same way without the F7 patches. The patches were applied but not compiled.
- **WineHQ:** the Bugzilla and GitLab web pages sit behind an anti-bot check, but their APIs answer plain clients. Bug summaries and comments, and merge requests in every state, were searched through them. The heads of all 773 open merge requests were also fetched with git and checked by content ([03](03-error-433-upstream-and-default-build.md)).
- **Packages:** GameNative's default `proton-11.0-2-arm64ec-13`, its GitHub twin and F7 7014 were downloaded, opened as archives and searched for text. Nothing in them was run, and they are not stored here.
- **Web:** release pages, vendor pages and news. Reddit and YouTube could not be read.
- **Not done:** anything on the phone.
