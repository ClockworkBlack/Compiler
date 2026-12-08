# 03 Community builds of Turnip for the Adreno 830

> *Corrected 3 Dec 2026:* 4 statements below were overturned by later work; each is marked where it stands.

Every A8xx Turnip build that an app on the Fold 7 is likely to offer or accept, as of 2 December 2026. Read from each project's release notes, README and patch list on 2–3 December 2026, and from GameNative's source (`master`, `645da3f`). Base dates come from Mesa's GitLab. Release notes are **[doc]**. Speed and correctness results name the device they came from.

## In short

- **GameNative's default for the Fold 7, "Turnip Gen8 V30", is a 1 May 2026 build** of an out-of-tree fork. It is older than every A830 fix of the last six months **[doc]**.
- **Four builds track Mesa `main` closely:**
  - **Banners-Turnip** (hourly to daily);
  - **DroidDeck DD-Turnip** (weekly);
  - **StevenMXZ "Turnip v27.0.0-R3"** (23 Nov);
  - **faux123** (an older base plus picked fixes).
- **Only builds from 24 November or later carry the A830 private-memory fix.**
- **Most A8xx builds now carry their own fix for Samsung's SnapAlloc allocator**, through UBWC detection or an IMapper 5 backend. Upstream does not yet **[doc]**.
- **Mesh shaders on the A830 come only from compute emulation** in some builds. Patched builds also differ from Mesa on compute shared memory (64 KiB) and wave size (128). Upstream keeps 32 KiB and 64, and one builder documents why ([section 4](#4-patches-that-differ-from-mesa-on-purpose)).

## 1. The builds that matter

| Build | Latest | Mesa base | What it adds for the A830 | Tested on an A830? |
|---|---|---|---|---|
| **StevenMXZ "Turnip v27.0.0-R3"** (tag `v40`) | 23 Nov 2026 | `main` `c5ef4bdf`, 23 Nov | One driver for A6xx to A8xx. Mesh-shader emulation limited to A8xx; A8xx chip IDs; LRZ colour mask and resolve register values taken from Qualcomm's driver; a category-4 repeat workaround; IMapper 5 ("AIMapper") gralloc; compressed swapchain buffers; Vauzi's mutable UBWC. Vulkan 1.4.368 | Yes, by Banana Native's team on an AYN Odin 3 (26 Nov) **[8E]**. Base predates the 24 Nov A830 private-memory fix **[inferred]** |
| **StevenMXZ "Turnip Gen8 V39"** (= v27.0.0-R2) | 7 Nov 2026 | `main` `2648b205`, 7 Nov | Plain and "Patched" variants: "patched with extra patches unmerged for AAA games/performance, use unpatched if you have issues". The patched one adds mesh shaders. Vulkan 1.4.367 | Yes: Swap2-Native and Banana Native measurements **[8E]** ([05](05-known-issues-and-measurements.md)) |
| **StevenMXZ "Turnip Gen8 V30"** | 1 May 2026 | whitebelyash's `mesa-tu8` fork | "Experimental support for A8xx GPUs"; "Disable DXVK_HUD if you see weird black artifacts" | **Your DirectX 12 probe passed on it [F7]**. GameNative's default for any "Adreno 83x" |
| **Banners-Turnip v27.0.0-20261202** | 2 Dec 2026 (new builds most days) | `main` `3d0986d1`, 2 Dec | Five drivers per release (below). All carry the KGSL sync fix and the VPC cache typo fix, and are "built for KGSL". Vulkan 1.4.368 | "Automated build from Mesa `main`: checked by CI, **not tested on a device**". The AIO recipe "was tested on an Adreno 830, 750 and 722 before it joined these builds" |
| **DroidDeck DD-Turnip v1.1.0** | 2 Dec 2026 (weekly, Wednesdays) | `main` `15c6fd61`, 2 Dec | Android and Linux drivers from one commit. Android patches: UBWC gralloc detection, IMapper 5 gralloc, compressed swapchain usage, A8xx chip IDs and register values, A8xx LRZ flush before the next pass, UE5 fixes (SSBO offset wrap, render-pass chain flush), oversized command buffers released. Emulators get the separate "DD-Turnip-Emu" zip. GPL-3.0 | Not stated per release |
| **faux123 v1.2.10** | 10 Nov 2026 | Mesa 26.3.0-devel `dd45fd0b`, 4 Sep, plus 11 fixes taken from upstream | For "Adreno 8xx (Odin 3, Adreno 825, 829, 830)": buffers over 1 GiB, partial LRZ fast clears, stale shader-stage addresses, register read-back wait | Yes: an AYN Odin 3 among seven devices (the others: Galaxy S10 to S23 and a Retroid Pocket Duo); "All 103 FauxVkTest checks give the same result" as v1.2.9, speed within 1% **[8E]** |
| **Swap2-Turnip 0.1.1** | 28 Nov 2026 | `2648b205` (V39's base) plus four patches | Spiller memory cut (Zelda's largest shader 4.24 GB to 0.80 GB of compile memory), IMapper 5 swapchain images, compressed swapchain usage, faster subgroup shuffles. "For: Swap2-Native on Adreno 8xx phones with Android 16". MIT | Yes, a POCO F7 Ultra (A830) **[8E]** |
| **WinNative WN-Turnip 1.19** (`-b` Balanced, `-p` Performance) | 30 Sep 2026 | Mesa 26.3-devel `30da3918` | "A830 / A840 / X2-85 use the upstream profiles unchanged". The Performance variant "forces `KGSL_PROP_PWR_CONSTRAINT = PWR_MAX`… to keep the GPU at top clocks". The README's current recipe adds IMapper 5 gralloc and compressed swapchain buffers | FauxVkDB has a 1.19-p report from an A830 device **[8E]**. Last release predates the KGSL sync fix |
| **airidosas252/turnip-patches** (a patch set, not a build) | base 20 Nov 2026 | `main` `6c2135ab` | Mesh shaders (emulated, and native "only when the kernel enabled the AQE"), barycentrics, 64-bit shared atomics, experimental ray-tracing pipelines (`TU_EXPERIMENTAL=rt_pipeline`) | No: "Developed and tested on a Snapdragon X2 Elite Extreme laptop (Adreno X2-90), partly also on an Adreno 840 phone" |
| **lfdevs mesa-for-android-container** | 27.0.0-devel-20261129 | `main` | Mesa (Turnip, Freedreno, Zink) for Termux and Linux containers. Lists the A810/825/829/830/840 as supported, and enables a present-wait fence on X11 by default | Its benchmark table lists a REDMI K80 Pro (A830) in PRoot: glmark2 2,211, glmark2-es2 2,206, vkmark 1,153 **[8E]** |

Older or quiet builders, with no release in the 40 days to 2 December:
- **MrPurple666 "T30"** (17 Aug 2026, 26.3.0-devel). GameNative's default for the Adreno 84x is his "T26".
- **K11MCH1** (26.0-era builds with an "a830v2" and UBWC 0x5 hack).
- **Weab-chan**.
- **whitebelyash's AdrenoToolsDrivers**. He now writes: "Nowadays (as A8XX support is fine except gralloc) this repo just contains a package builder." His `mesa-unified` `turnip/gen8` branch is still the A8xx stack that Banners' A8xx driver and StevenMXZ's V-series build on **[doc]**.

### Banners-Turnip's five drivers (2 Dec 2026)

| Driver | For | What differs |
|---|---|---|
| **Standard** | "Adreno 6xx / 7xx (8 Gen 3 and older)" | Mesa `main` plus the common fixes; "no GPU-specific patches, no mesh shaders, no wave32". Mesa's own A830 profile is in it, but none of the A8xx gralloc patches |
| **A8xx** (experimental) | Adreno 810 / 812 / 825 / 829 / 830 / 840 | whitebelyash's `turnip/gen8` stack. It brings "HACK: u_gralloc: always use ubwc detection path", a `disable_gmem` property, the Steam Deck spoof `TU_DEBUG=deck_emu`, and "HACK: tu: enforce TU_DEBUG=nocb (disable concurrent binning)". Also compute shared memory 32 → 64 KiB, Max's WinNative series (mesh shaders and wave32 emulated with compute, three A8xx hang fixes) and DroidDeck's shuffle-broadcast fix |
| **Banners-AIO** | Every Adreno | One driver; A8xx changes only on A8xx chips. Keeps 32 KiB and Mesa's 64-lane waves. Adds IMapper 5 gralloc and compressed swapchain buffers (Leb-Sun), LRZ controls reset after the end-of-pass flush, Qualcomm's resolve and LRZ colour-mask values, UE5 fixes. The recipe was tested on an Adreno 830 |
| 710/720/722 Test, 8 Gen 2 One UI | Other chips | Not for the Fold 7. The One UI one turns on the UBWC flag hint for the Adreno 740 only |

Banners' tips: "A8xx: `TU_DEBUG=sysmem` if an A830 looks glitchy, `TU_DEBUG=deck_emu` if a game won't start."

## 2. What each app offers or ships

| App | Turnip on an Adreno 830 | Source |
|---|---|---|
| **GameNative** (master of 2 Dec 2026) | Default **"Turnip Gen8 V30"** for any renderer matching "Adreno 83x", with DXVK `2.4.1-gplasync`, VKD3D `2.14.1` and Proton `proton-11.0-2-arm64ec-13`. Adreno 84x gets "Turnip Adreno Driver T26 (@Mr_Purple_666)", 85x "Rutabaga-26.10.10", 6xx/7xx "Turnip v26.2.0 R4". Any adrenotools zip can be imported. Drivers whose name contains "gen8" also get `TU_DEBUG=nolrz` | `ContainerUtils.kt`, `XServerScreen.kt` **[doc]** |
| **Banana Native** | A picker that downloads from MrPurple666, K11MCH1, whitebelyash, Weab-chan, crueter/GameHub-8Elite-Drivers and StevenMXZ, which it labels "Qualcomm 891.14 (recommended) and Turnip". For Ocarina it recommends the system driver on Qualcomm builds from `0x80320000` | [fps notes](../fps/notes/ocarina-adreno830-driver-mesh.md) **[doc]** |
| **Dolphin** | Graphics settings › GPU Driver, used with the Vulkan backend only | heldgames.com guide, Nov 2026 **[doc]** |
| **Eden** (Switch) | A GPU driver manager with a built-in fetcher. Its loader "needs a Qualcomm kernel feature" (KGSL), which the Fold 7 has | heldgames.com **[doc]** |
| **Termux / Linux containers** | A system Mesa in the container (Termux packages or lfdevs builds), not adrenotools | lfdevs README **[doc]** |

## 3. What each driver offers on an A830

From FauxVkDB, a community database of Vulkan reports. These rows come from other A830 devices **[8E]**, except that Samsung's June 2026 build is the one a Galaxy Z Fold7 (SM-F966U, One UI 9) reported **[F7-other]**. The owner's phone runs an older Samsung build, 512.800.39 **[F7]**, which FauxVkDB does not list. The full list is in [data/a830-vulkan-extensions-by-driver.tsv](data/a830-vulkan-extensions-by-driver.tsv).

| | Samsung stock, Jun 2026 | Qualcomm 891.14 | Gen8 V29 / V32 | Gen8 V39 | V39 Patched | WN 1.19-p | faux123 1.2.10 |
|---|---|---|---|---|---|---|---|
| Vulkan | 1.3.284 | 1.3.351 | 1.4.348 / 1.4.352 | 1.4.367 | 1.4.367 | 1.4.363 | 1.4.359 |
| Extensions | 171 | 189 | 172 / 173 | 180 | 181 | 179 | 173 |
| Mesh shaders | – | – | – | – | **yes** (emulated) | – | – |
| Ray queries | yes | yes | yes | yes | yes | yes | yes |
| Ray-tracing pipelines | – | **yes** | – | – | – | – | – |
| Placed memory maps | – | yes | yes | yes | yes | yes | yes |
| Graphics pipeline library | – | yes | yes | yes | yes | yes | yes |
| Extended dynamic state 3 | – | – | yes | yes | yes | yes | yes |
| Memory budget | – | – | yes | yes | yes | yes | yes |
| Fragment shader interlock | – | yes | – | – | – | – | – |
| Present wait 2 / present timing | yes | – | – | – | – | – | – |

What the table means for the Fold 7:

- **Turnip adds what translation layers lean on.** The graphics pipeline library lets DXVK compile in the background. Placed memory maps are what Anka Native requires. Extended dynamic state 3 and the memory budget cut pipeline variants and help apps stay inside memory. Samsung's driver lacks all four **[doc]**.
- **Samsung's driver has what Turnip lacks on Android:** present-wait and present-timing extensions, and Qualcomm's own tile and render-pass extensions **[doc]**.
- **The extracted Qualcomm 891.14 driver** is the only one here with ray-tracing pipelines and fragment shader interlock on an A830. It still has no mesh shaders on this chip **[8E]**.

FauxVkDB's own speed scenes compare custom drivers with a stock build of February 2026 (`3967b80d3b`) on other A830 phones **[8E]**:
- **Gen8 V39 Patched:** "5% faster overall". 2160p HDR was +121%, pipeline barriers −42%, compute n-body −14%.
- **R3:** "68% slower overall". Pipeline barriers were −86% and subpasses −78%, over three scenes.

These are synthetic scenes, not games.

## 4. Patches that differ from Mesa on purpose

- **Compute shared memory 64 KiB** (whitebelyash, in Banners' A8xx driver). Banners: "Vulkan conformance tests above 32 KiB fail on an Adreno 830; Banners-AIO keeps 32 KiB" **[doc]**.
- **128-lane waves.** DVD's "update a8xx family configs" commit turns `supports_double_threadsize` on. Banners: "subgroup math in compute shaders (subgroupAdd, shuffle, ballot, …) returns wrong results on an Adreno 830; with Mesa's value the same tests pass and speed is unchanged" (5 Nov 2026) **[doc]**. *Added 5 Dec 2026:* the device was an AYANEO Pocket FIT Elite, and with Mesa's value 629 of the 660 passed, 20 failed (as on Mesa's own driver) and 11 were not supported (Banners' `docs/A8XX_DOUBLE_THREADSIZE.md`; [Silicon check](../adreno-830/notes/verification/silicon-architecture.verify.md), "Re-read 5 Dec 2026") **[8E]**. Your probe saw 64–128 lanes on V30 **[F7]**, so V30 most likely has it on **[inferred]**.
- **Concurrent binning forced off** (`nocb`) in whitebelyash's stack. Upstream leaves it to the driver **[doc]**.
- **Mesh shaders emulated with compute** (Max's WinNative series; StevenMXZ R3; V39 Patched). Banana Native measured R3's driver path against its own compute lowering on an Odin 3: 46.2 against 46.45 ms of GPU time at one Kokiri spot. That is no real gain **[8E]**.
- **`TU_DEBUG=deck_emu`** reports a Steam Deck GPU to games that refuse unknown GPUs (Karmjit Mahil's patch, not upstream) **[doc]**.
- **WinNative "-p"** holds the GPU at its top clock. On the Fold 7 that means more heat, which this repository's decisions avoid ([STATE](../STATE.md)) **[inferred]**.

## 5. How old is V30, in fixes

Upstream fixes for the A830 or for KGSL merged after V30 was built (1 May 2026), from [01](01-upstream-mesa.md). V30 is a fork, so it may carry some of these as its own patches. This list is what it cannot have from upstream **[inferred]**:

1. The forced `flushall` removed for A8xx (merged 20 Apr, but in no release until 26.2.0; whether the fork had it on 1 May is unknown). *Corrected 3 Dec 2026 ([01](01-upstream-mesa.md), section 1; [the Adreno 830 report](../adreno-830/README.md), section 3.2; `tu_device.cc` in Mesa 26.0.0 and in `mesa-tu8` at `d185f62a24`, read 3 Dec):* the removal is in Mesa **26.1.0** (6 May 2026), whose release notes list it. V30's source (`mesa-tu8` at `d185f62a24`) forces no flushing either: Mesa 26.0.0 forced it for gen 8 in `tu_device.cc`, and V30's `tu_device.cc` has no such line, so only `TU_DEBUG=flushall` turns it on **[doc]**. This is no gap.
2. A830v1 chip ID (19 Aug).
3. **KGSL sync fixes (8 Oct).** Banners-Turnip measured a DirectX 12 demo on an Adreno 750 going "from 378 to 1422 fps on X11 and from 588 to 3449 fps on Wayland" once the zero-timeout wait was fixed **[other]**. *Corrected 3 Dec 2026 ([the Adreno 830 report](../adreno-830/README.md), section 3.2):* this one was read in V30's source, not only inferred from its date: its KGSL wait still hands the kernel a 0 ms timeout, the fault that !44838 fixed, so V30 lacks the fix **[doc]**.
4. A8xx indirect-draw split (22 Oct).
5. 1 GiB buffer descriptors and the partial LRZ fast-clear fix (4 Nov).
6. Register read-back wait and stale shader-stage addresses (9 Nov).
7. KGSL 32-bit address rollover and the address-space fallback (12–20 Nov).
8. VPC cache rework, all descriptor sets for vkd3d-proton (19–20 Nov). *Corrected 3 Dec 2026 ([the Adreno 830 report](../adreno-830/README.md), section 3.2):* V30's A830 vertex-cache (VPC) sizes already equal Mesa main's after the rework, and the typo that lived from 19 to 20 Nov never reached it, so the cache change is no gap **[doc]**. The descriptor-set change remains a gap by date.
9. **The A830 private-memory fix for UE5 games (24 Nov).**

## 6. Which build to try, for what

- **GTA V in GameNative, as a test arm against V30:** a **Banners-Turnip "Banners-AIO"** zip dated 24 November or later. It has every upstream A830 fix, Mesa's 32 KiB and 64-lane settings, a SnapAlloc-safe gralloc path, and a recipe tested on an A830. Second choice: **StevenMXZ "Turnip v27.0.0-R3"**, which is from the same builder as V30 and was tested on an A830, but has a 23 Nov base **[inferred]**. *Corrected 3 Dec 2026 (section 1, the R3 row):* that test was Banana Native's team on an AYN Odin 3 (26 Nov), a fan-cooled handheld with the same chip, not a Fold 7 **[8E: AYN Odin 3]**.
- **Ocarina in Banana Native:** no Turnip as the default. R3 is the Turnip that Banana Native measured on an A830 ([04](04-what-to-use-in-each-app.md)) **[8E]**.
- **Dolphin:** the system driver. If a game glitches, try a current A8xx build, the same AIO or R3 **[inferred]**.
- **Not for the Fold 7:**
  - WinNative's `-p` (heat);
  - Banners' "A8xx" driver for compute-heavy games (64 KiB shared memory fails conformance on the A830);
  - any 26.0-era build (UBWC 0x5 problems, no KGSL sync fix) **[inferred]**.
