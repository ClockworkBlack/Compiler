# research/adreno-830, link 11: the stock-driver note's tables and open questions, the fact-check files' method, and the silicon note's dead ends

> **Slice:** `research-adreno-830-link11-06` · **Prefix:** `UK` · **Sections:** 14 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 2 of 3 data lines (as staged: 10 of 15) (marked `src` or `repo`)

The stock-driver note's tables add detail to link 11 rather than new conclusions: FauxVkDB's ten stock Adreno 830 builds by date, extension counts that mix Android versions, the One UI 9 build's memory heaps (heap 0 follows the phone's RAM, as this phone's 15,103 MiB heap does) and its format table, which lists BC natively but no ASTC HDR format, though Turnip and Qualcomm's own documents give the hardware ASTC HDR. Most of these were re-read in the stock-driver fact-check, which quotes FauxVkDB and the issue pages with dates; Android 17's loader additions were re-read in LineageOS's copy. The fact-check README and both "Method" sections are method only, and the silicon note's dead ends leave three unchecked leads.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| Dead ends | [adreno-830/notes/silicon-architecture](../../research/adreno-830/notes/silicon-architecture.md), "Dead ends" | UKD1, UKD2, UKD3; the blocked hosts and the unread patent are method | — |
| Stock driver builds on Adreno 830 phones, oldest first | [adreno-830/notes/stock-driver](../../research/adreno-830/notes/stock-driver.md), "Stock driver builds on Adreno 830 phones, oldest first" | UKD4, UKD5, UKD6; the three named builds are D11.14, the patch numbers D11.16, the 840 driver's queue hint D11.35 | D11.14, D11.16, D11.17, D11.27, D11.30, D11.35, D12.47 |
| Memory | [adreno-830/notes/stock-driver](../../research/adreno-830/notes/stock-driver.md), "Other tables", under Memory | UKD7, UKD8; the probe's 11,327 MB and 4,805 MB are Turnip's (D14.15) | D11.21, L11.10, D14.15 |
| Formats (.64.8; .39 inferred the same, claim 17) | [adreno-830/notes/stock-driver](../../research/adreno-830/notes/stock-driver.md), "Formats (.64.8; .39 inferred the same, claim 17)" | UKD9, UKL1 | D11.25, D11.39 |
| Driver defects reported in 2026 on Samsung's newer builds | [adreno-830/notes/stock-driver](../../research/adreno-830/notes/stock-driver.md), "Driver defects reported in 2026 on Samsung's newer builds" | UKD10, UKD11 | D11.32, O11.11 |
| What the Fold 7 can use | [adreno-830/notes/stock-driver](../../research/adreno-830/notes/stock-driver.md), "What the Fold 7 can use" | nothing new: the adb reads are O11.1 and O10.1, the readiness check D18.12's route, Wrapper with V30 for Enhanced L11.22 and C11.4, DXVK's multi_draw D14.4, VKD3D_CONFIG S17.11, Dolphin's work-arounds D19.2 and staged QVD2, Banana Native's switches D11.43, the Odin 3 pair L3.15, no clock floor D11.19, no update C11.2, FauxVkTest O11.7, ANGLE D10.37 and S10.10 | O11.1, O10.1, L11.22, C11.4, D14.4, S17.11, D19.2, D11.43, L3.15, D11.19, C11.2, O11.7, D10.37, S10.10 |
| Contradictions with the repository | [adreno-830/notes/stock-driver](../../research/adreno-830/notes/stock-driver.md), "Contradictions with the repository" | nothing new: the probe ran on Turnip, and the stock driver lacks sparse aliasing (D15.8, L11.22); the six extensions are Android 17's loader's (D11.29, D11.30) | D15.8, L11.22, D11.29, D11.30, D8.27 |
| Dead ends | [adreno-830/notes/stock-driver](../../research/adreno-830/notes/stock-driver.md), "Dead ends" | nothing new: no public profile of 4316f069ec is D11.17; Qualcomm's unnamed Vulkan 1.4 conformance entries are near staged ZID12; blocked hosts are method | D11.17 |
| Open questions | [adreno-830/notes/stock-driver](../../research/adreno-830/notes/stock-driver.md), "Open questions" | UKD12, UKD13, UKO1; questions 1, 2, 4, 5, 6 and 8 are O11.1, D11.30 (answered), O10.1, ENHANCED's stop rules and O11.11 | O11.1, D11.30, O10.1, O11.11 |
| What "checked" counts in each file | [adreno-830/notes/verification/README](../../research/adreno-830/notes/verification/README.md), "counts in each file" | nothing new: how the eight fact-checks counted their rows (method only) | — |
| What each check changed most | [adreno-830/notes/verification/README](../../research/adreno-830/notes/verification/README.md), "What each check changed most" | nothing new: each finding is held (V30's 128-wide waves L12.4, direct rendering D12.8, the loader's extensions D11.29, two heat paths D11.10, `cmd game set` D7.28, Dolphin's colour fix D19.2, no public profile D11.17, the wrapper archives D16.10) or staged (the probe's singleton XPD2) | L12.4, D12.8, D11.29, D11.10, D7.28, D19.2, D11.17, D16.10 |
| How the checks were made | [adreno-830/notes/verification/README](../../research/adreno-830/notes/verification/README.md), "How the checks were made" | nothing new: method only | — |
| 2. What would an update to One UI 9 really add for apps? | [adreno-830/notes/verification/platform-vendor-features.verify](../../research/adreno-830/notes/verification/platform-vendor-features.verify.md), section 2 | UKD14, UKD15; the six extensions, present timing's conditions and the unchanged present modes and pre-rotation are D11.28, D11.29 | D11.28, D11.29, L11.12, C11.9 |
| Method and limits | [adreno-830/notes/verification/stock-driver.verify](../../research/adreno-830/notes/verification/stock-driver.verify.md), "Method and limits" | nothing new: what the fact-check could and could not open (method only) | — |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| UKD6 | Qualcomm's 891.14 (build bb2281a779) carries the build date 12 Oct 2026, compiler E17.52.10.13, Vulkan 1.3.351, conformance 1.4.1.0 and 189 extensions, and passed 65 of FauxVkDB's 66 checks, loaded through adrenotools on a OnePlus CPH2655 (Android 16); 849 has 177 extensions (Vulkan 1.4.295) and 891.7 and 891.11 have 189 (quotes read in the stock-driver fact-check, row stock-driver-43). | [8E] (OnePlus CPH2655) | repo | [adreno-830/notes/stock-driver](../../research/adreno-830/notes/stock-driver.md), "Stock driver builds on Adreno 830 phones, oldest first" | link 12; adds to D11.27 and D12.47 (whose 6 Nov 2026 is most likely the package's posting; the driver itself is dated 12 Oct) |
| UKD14 | Android 17's Vulkan loader (LineageOS `android_frameworks_native`, lineage-24.0, `driver.cpp`, read 4 Dec 2026) also adds the instance extension `VK_KHR_surface_maintenance1` (behind the `khr_swapchain_maintenance1` flag) and `VK_EXT_hdr_metadata` with no condition, where Android 16's (lineage-23.0) adds `VK_EXT_hdr_metadata` only if `has_HDR_display` is set. | [doc] | src | [adreno-830/notes/verification/platform-vendor-features.verify](../../research/adreno-830/notes/verification/platform-vendor-features.verify.md), section 2 | link 11; adds to D11.29 (Android 17's loader entries) |
| UKD15 | Android 17's NDK adds `ANativeWindow_setProducerThrottlingEnabled` (API 37), which lets a Vulkan app stop `vkQueuePresentKHR` from stalling the CPU; no app of the owner's is shown to use it. | [doc] | report | [adreno-830/notes/verification/platform-vendor-features.verify](../../research/adreno-830/notes/verification/platform-vendor-features.verify.md), section 2 | link 11; adds to C11.9 (pacing on Android 17), no reason to update |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| UKL1 | ASTC HDR is in the Adreno 830's hardware (Qualcomm's overview, and Turnip offers it on the 830: staged as UJD9 and UJD8 in slice `research-adreno-830-link11-05`), but the stock driver's 2026 format table lists only ASTC LDR. So ASTC HDR textures are safe on Turnip and unconfirmed on the system driver: a runner on the phone's own driver should not rely on them until .39's format list is read. | UKD9, D11.39, D11.25 | link 11 (L11.20) and link 18 |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| UKO1 | Whether the phone's 512.800.39 lists any ASTC HDR (SFLOAT) format, though the Vulkan 1.3 feature reads "yes" on the 2026 builds. We expect no ASTC HDR format, as FauxVkDB's June table has none and formats did not change across builds. | `adb shell cmd gpu vkjson` (O11.1) and look for `ASTC_*_SFLOAT_BLOCK` format properties, or a FauxVkTest report (O11.7) | phone, adb, no game running | whether ASTC HDR textures are usable on the system driver (UKL1) |

## Corrections found

- The stock-driver note's build table leaves the version of 0fd63a2c96, e4a2ccdb56 and a97e8c1cc4 as "?"; its fact-check decodes them from FauxVkDB's report JSONs as 512.800.40, 512.800.1 and 512.800.74 (UKD4; D11.16 and D11.30 hold the last two).
- Chain D12.47 dates 891.14 to 6 Nov 2026; the driver's own build date in FauxVkDB is 12 Oct 2026 (UKD6). Both can hold: one is the posting of the extracted package, the other the build.
