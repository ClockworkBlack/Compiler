# Turnip on the Adreno 830: what the Galaxy Z Fold 7 can use

> *Corrected 3 Dec 2026:* 6 statements below were overturned by later work; each is marked where it stands.

Research compiled on 2 December 2026 (sources read up to 3 December 01:40 UTC) for the owner's **Galaxy Z Fold 7, SM-F966U1** (Snapdragon 8 Elite for Galaxy, **Adreno 830**, 16 GB, Android 16, Qualcomm driver 512.800.39, no root). Turnip is Mesa's open-source Vulkan driver for Adreno GPUs. On this phone it runs inside apps, loaded through adrenotools, in place of Samsung's Qualcomm driver.

What is new here, compared with the earlier reports: this folder reads **Mesa's own source and merge requests** (the device table, the KGSL backend, 341 recent merge requests, the 26.3 stable branch), **Samsung's SM8750 kernel GPU driver source**, **GameNative's source** (what it does on an Adreno 830 by default), and the **release notes of every active A8xx Turnip builder**, as of 2 December 2026.

## The short answer

1. **The Adreno 830 is supported upstream, but the fixes that matter live in Mesa `main`.** Mesa 26.1.0 (6 May 2026) was the first release with the A830 **[doc]**. Most of the A830 fixes of October and November 2026 are only in `main` (27.0-devel): the UE5 private-memory fix for the A830 (24 Nov), the depth-buffer (LRZ) fast-clear fix, the split of large indirect draws, the GPU cache rework and others **[doc]**. Mesa 27.0 is planned for about 3 February 2027, with the first candidate on 13 January **[doc]**. Until then, "27.0.0-devel" community builds are the only way to get them ([01](01-upstream-mesa.md)).
2. **GameNative's default driver for your phone is seven months old.** For an "Adreno 83x" GameNative picks **Turnip Gen8 V30**, a 1 May 2026 build of an out-of-tree fork **[doc]**. Your DirectX 12 probe passed on it **[F7]**. It predates the KGSL sync fix of 8 October, which a builder measured lifting a DirectX 12 demo from 378 to 1,422 fps on an Adreno 750 **[other]**. *Corrected 3 Dec 2026 ([the Adreno 830 report](../adreno-830/README.md), section 3.2; [03](03-community-builds.md), section 5):* V30 is built from a fork of Mesa, not from Mesa itself, so its date alone does not show which fixes it lacks: the fork may carry some as its own patches. For this fix V30's source was read (whitebelyash's `mesa-tu8` at `d185f62a24`, the commit V30 was built from): it still hands the kernel a 0 ms wait, the fault that !44838 fixed, so it lacks the fix **[doc]**. For most other upstream fixes since May the gap is by date only **[inferred]**. It reports 128-wide waves, which upstream turned off for the A8xx and which another builder found to give wrong subgroup results on an A830 **[inferred]**. *Corrected 3 Dec 2026 ([STATE.md](../STATE.md), "The GPU and its drivers"; [the Adreno 830 report](../adreno-830/README.md), section 1):* that finding is a third-party builder's own compute-test report (Banners-Turnip), so the label is **[report]**. One A/B against a current build is worth doing for GTA V once the game runs ([03](03-community-builds.md), [06](06-test-plan.md)).
3. **Which driver, app by app:**
   - **GTA V (GameNative):** keep V30 as the baseline. The test arm is a **Banners-Turnip "Banners-AIO"** build dated 24 November or later. The second choice is StevenMXZ's **Turnip v27.0.0-R3**.
   - **Ocarina (Banana Native):** keep the **system driver**. The best Turnip is still about 20% slower on the same chip **[8E]**. *Corrected 3 Dec 2026 ([05](05-known-issues-and-measurements.md), section 2):* the figure is from an AYN Odin 3, a fan-cooled handheld, not a Fold 7: Turnip R3 needed about 46 ms of GPU time at Kokiri against about 38 ms on Qualcomm's driver **[8E: AYN Odin 3]**.
   - **NFL Street (Dolphin):** **system driver** first. Use Turnip only to clear a glitch **[other]**. *Corrected 3 Dec 2026 (chain C12.2, C19.3, O19.2):* Turnip is also the last arm of NFL Street's driver A/B; keep it only if it clears a glitch or clearly wins.
   - **Ship of Harkinian:** no driver choice to make.

   Details and exact menu paths are in [04](04-what-to-use-in-each-app.md).
4. **Per app only, never system-wide.** System-wide Turnip needs root (Magisk). US Samsung phones have not offered an OEM unlock for years, and since One UI 8 the toggle is missing on non-US Fold 7 units too **[doc]**. adrenotools inside each app is the only route **[inferred]**.
5. **Four Samsung and Android traps, all from source:**
   - **Picture corruption.** Snapdragon 8 Elite phones use a new gralloc (SnapAlloc) that upstream Mesa cannot yet read, so window output can be corrupted. The fix is still an open merge request; community builds carry their own **[doc]**.
   - **A KGSL bug on every A8xx phone.** The kernel driver leaves out two texture-unit bits, so 10:10:10:2 alpha comes back slightly wrong (War Thunder terrain, RE3 specular). A Mesa reviewer is "not inclined to merge" the 500-line workaround. Qualcomm has a kernel fix internally, with no date for phones **[doc]**.
   - **The "One UI" UBWC flag hint is an Adreno 740 switch.** On the A830 it does nothing in builds that use Mesa's A830 profile **[doc]**.
   - **GameNative's default `TU_DEBUG=noconform` does nothing on your phone.** Mesa removed the flag in 26.3, and before that it only mattered on GPUs without hardware multiview, such as the low-end A702 **[doc]**.

   Details in [02](02-the-fold-7-as-a-turnip-target.md).
6. **Mesh shaders and ray tracing.**
   - **Mesh shaders:** upstream Turnip has none. Some community A8xx builds emulate them with compute.
   - **Native mesh path:** Samsung's kernel lists the GPU's queue engine (AQE) for the A830, which a native path would use. Upstream work towards it began on 24 November **[doc]**. It will not arrive soon, and it would not lift Ocarina outdoors **[inferred]**. *Corrected 3 Dec 2026 ([02](02-the-fold-7-as-a-turnip-target.md), section 4):* that rested on mesh work being at most a tenth of Hyrule Field's GPU time; with the grass drawn it is about 22 % (8.0 of 35.6 ms on Qualcomm 891.14) **[8E: POCO F7 Ultra]**, so whether a native path would help outdoors is open.
   - **Ray queries:** Turnip offers them where the kernel's fuse allows. A Galaxy Z TriFold (A830, Samsung Android 16) ran them, and the hang it hit was fixed in Mesa `main` by 19 November **[report]**.
   - **DirectX 12 ray tracing:** it needs ray-tracing pipelines, which upstream Turnip lacks. Your probe shows tier 0 **[F7]**.
7. **Android 17 risk is smaller now.** GameNative **v1.4.2-prerelease** (2 December) is the first build with the libadrenotools Android 17 fix (#2520) **[doc]**. Keep the "do not update" decision anyway ([STATE](../STATE.md)).
8. **Qualcomm now co-maintains upstream freedreno.**
   - **Who writes it:** of 899 commits to Mesa's freedreno tree from 1 June to 2 December 2026, 349 came from Igalia addresses and 274 from Qualcomm addresses **[doc]**. *Corrected 3 Dec 2026 ([01](01-upstream-mesa.md), section 5; [data](data/freedreno-commits-by-domain.tsv)):* the data file's 20 domain rows add up to 889, not 899, and its header gives 897 unique IDs; the gap was not recounted. Either way Qualcomm's share is about 30 % (274 of 889 is 30.8 %).
   - **The kernel side:** Qualcomm posted Linux support for the A830 in August 2026 **[doc]**.
   - **What that means:** with the chip's maker writing a third of the code, A8xx fixes should keep landing upstream at about this pace. The open question is how fast they reach releases and the builds apps ship **[inferred]**.

## Files

| File | What it answers |
|---|---|
| [01 Upstream Mesa](01-upstream-mesa.md) | The A830's history in Mesa, its device entry line by line, what upstream Turnip offers on it, what is in which release, what is in flight, and who does the work |
| [02 The Fold 7 as a Turnip target](02-the-fold-7-as-a-turnip-target.md) | Samsung's kernel GPU driver, chip ID, how Turnip is loaded without root, gralloc and UBWC, the KGSL alpha bug, ray tracing and AQE, Android 17, and what your own probe shows |
| [03 Community builds](03-community-builds.md) | Every A8xx Turnip build that matters on 2 December 2026: base, date, A830 content, testing; which apps ship which; what Samsung's driver has that Turnip lacks and the reverse |
| [04 What to use in each app](04-what-to-use-in-each-app.md) | GameNative, Banana Native, Dolphin, Ship of Harkinian, Termux and Winlator on the Fold 7, with menu paths and every switch that matters |
| [05 Known issues and measurements](05-known-issues-and-measurements.md) | A830 bugs in Mesa's tracker and their status; every same-chip measurement found; what is unmeasured |
| [06 Test plan](06-test-plan.md) | A safe, no-root A/B of drivers on the Fold 7, in the repository's start-cool rules |
| [07 Watch list](07-watch-list.md) | What will change the answers in the next three months, with dates |
| [Sources](sources.md) | Everything read, grouped |
| [data/](data) | Extension lists per driver and the commit-count table, as plain text |

## Labels

The repository's labels, as in the FPS research:

| Label | Meaning |
|---|---|
| **[F7]** | Measured on the owner's Galaxy Z Fold 7 |
| **[F7-other]** | Measured on another Galaxy Z Fold 7, which the text names |
| **[8E]** | Measured on another Snapdragon 8 Elite / Adreno 830 device that is not a Fold 7, which the text names |
| **[other]** | Measured on different hardware, which the text names |
| **[doc]** | Read in source code, merge requests, release notes or official documentation |
| **[vendor]** | A vendor's statement about its own product |
| **[report]** | A user report without a stated method |
| **[inferred]** | Reasoning from sourced facts, with the working shown |
| **[lead]** | Unverified |

## What this changes in earlier reports

| Earlier statement | Where | Now |
|---|---|---|
| GameNative PR #2520 (Android 17 adrenotools fix) "is still not in a release" | `fps/notes/cross-android17-platform.md` | In **v1.4.2-prerelease** **[doc]**: the 2 Dec release run on `645da3f` (which contains merge `7a79381`) was cancelled, and the published prerelease was built on 3 Dec from `f674209` (chain D12.68, D13.50). Still not in a stable release |
| Open question: does `FD_DEV_FEATURES=enable_tp_ubwc_flag_hint=1` matter with Turnip on the Adreno 830? | `fps/notes/cross-android17-platform.md`, question 9 | No, for builds that use Mesa's A830 profile. On the A8xx that register belongs to the kernel and is not in the driver's list, so the switch changes nothing. The builders ship it for the Adreno 740 only **[doc]** |
| "Turnip Gen8 V30 (GameNative's default)" | `kit/manifests/gtav-legacy.json`, `kit/wine/ENHANCED.md` | Still true on GameNative `master` of 2 Dec 2026 **[doc]**. The new facts are its age (1 May 2026) and that GameNative adds `TU_DEBUG=nolrz` only to drivers whose name contains "gen8" |
| Mesa 26.1.0 enabled the A830 | report 03 | Confirmed: the A830 properties commit (17 Feb 2026) is in 26.1.0 and later **[doc]** |

No game files, drivers, firmware or packages were downloaded for this folder. Mesa's and GameNative's source trees were read in a scratch directory outside the repository. Nothing was posted to any project.
