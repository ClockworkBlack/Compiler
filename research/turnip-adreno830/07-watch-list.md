# 07 Watch list: what will change the answers

What to check, in date order, and what each item would change on the Fold 7. The kit's release watcher (`f7 watch`) now also follows StevenMXZ's and DroidDeck's driver releases, next to Banners-Turnip and GameNative (`kit/watch/projects.json`, updated with this folder).

## Dated

| When | What | Why it matters on the Fold 7 |
|---|---|---|
| From 2 Dec 2026, every two weeks | Mesa 26.3.2 (planned 2 Dec, not yet tagged when checked), then 26.3.3 on 16 Dec | A backport of the A8xx indirect-draw split (!45525) would be the first November A8xx fix in a stable release. Release-based builds (26.3.x) stay behind `main` for the A830 otherwise |
| Next GameNative stable after v1.4.1 | v1.4.2, after the prerelease of 2 Dec | Brings PR #2520, the Android 17 libadrenotools fix, out of prerelease. Also check whether `WRAPPER_ADRENO_8ELITE` in `ContainerUtils.kt` still says "Turnip Gen8 V30" |
| 13 Jan 2027 | Mesa 27.0.0-rc1 | Every A830 fix in [01](01-upstream-mesa.md) enters a release branch. Expect builders to move from "27.0.0-devel" to release-candidate bases |
| 3 Feb 2027 | Mesa 27.0.0 (rc4 "or 27.0.0 final") | The first release to carry the A830 private-memory fix and the November KGSL fixes. A natural point for GameNative to update its Adreno 83x default **[inferred]** |
| Each One UI update for SM-F966U1 | Samsung firmware with a new KGSL and Qualcomm driver | Could carry Qualcomm's KGSL fix for the A8xx alpha bits ([02](02-the-fold-7-as-a-turnip-target.md#32-the-kgsl-alpha-bug-on-every-a8xx-phone)). On Android 17 bases, it also raises the libadrenotools risk. The "do not update" decision in [STATE](../STATE.md) comes first |

## Upstream merge requests to follow

| MR | Lands → effect |
|---|---|
| !44464 SnapAlloc UBWC detection | Upstream Turnip stops corrupting window output on 8 Elite phones; builders can drop their gralloc hacks |
| !45973 A8xx 10:10:10:2 alpha workaround, or the KGSL fix | War Thunder- and RE3-type material errors gone. Either path; upstream leans to the kernel fix |
| !47485 mesh shaders through the AQE (in review since 15 Dec; its first step, !46687, merged 18 Dec), then the ray-tracing-pipeline series | Native mesh shaders for A8xx in upstream Turnip once it merges; a build of the branch can be tried before that. DirectX 12 ray tracing has no upstream request yet **[doc]** (read 21 Dec) |
| !46729 GMEM rendering with tessellation | Tessellated games could stop falling back to direct rendering |
| !46400 `VK_KHR_pipeline_binary`; !45146 `VK_EXT_descriptor_heap`; !46204 device-generated commands | Better vkd3d-proton (DirectX 12) support |
| !39751 KGSL timeline-based queue and sync | Linked by a builder to DXVK 2.5+ speed on KGSL |
| !47010, !47011 (2 Dec) | Large-image overflows; clean shutdown with VM_BIND |

## Community builders

- **StevenMXZ:** the first R-build based on Mesa `main` after 24 November. Also any change to the "Gen8" naming, which decides whether GameNative adds `nolrz` ([02](02-the-fold-7-as-a-turnip-target.md#34-two-gamenative-switches-that-do-less-or-more-than-they-say)).
- **Banners-Turnip:** daily. Watch for changes to the A8xx notes, especially the 64 KiB shared-memory and wave-size choices.
- **DroidDeck:** weekly, Wednesdays 12:00 UTC.
- **airidosas252:** any report of the native AQE mesh path or ray-tracing pipelines working on an Android KGSL phone with an A830. So far only an X2-90 laptop and an A840 phone.

## Vendor side

- **Qualcomm:** official Adreno 830 driver releases for Android. None were found from September to December 2026 ([fps notes](../fps/notes/ocarina-adreno830-driver-mesh.md)).
- **Qualcomm in upstream:** 274 of 899 freedreno commits since June came from Qualcomm addresses ([01](01-upstream-mesa.md#5-who-does-the-work)). *Corrected 3 Dec 2026 ([01](01-upstream-mesa.md#5-who-does-the-work)):* the data file's domain rows add up to 889, not 899, and its header gives 897 unique IDs; the gap was not recounted. Either way the share is about 30 % (274 of 889).
- **Linux kernel:** Qualcomm posted Adreno 830 support for Linux in August 2026. That matters for Linux handhelds (AYN Odin 3), where most A830 bugs are now found, not for the Fold 7's Samsung kernel.
