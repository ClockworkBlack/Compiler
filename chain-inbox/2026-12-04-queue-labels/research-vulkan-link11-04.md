# research/vulkan, link 11: the watch list, the method and three source lists

> **Slice:** `research-vulkan-link11-04` · **Prefix:** `NH` · **Sections:** 5 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 2 data lines (marked `src` or `repo`)

The watch list is already partly overtaken: its "cross-vendor cooperative vector, 2027 or later" arrived as `VK_EXT_cooperative_vector` in the Vulkan 1.4.370 spec update of 4 Dec 2026 (staged as UED39, re-read in Vulkan-Docs' change log for this slice). Two facts are new to the chain: the Steam Frame's launch was still pending ("later this year", after a delay for the 2026 memory shortage) and unchecked after August, and Samsung's Sokatoa profiler, launched in March 2026 and built on GFXReconstruct, was promised as open source later in 2026; both rest on vendor statements this container cannot open. The rest is held: Mesa 27.0 (D12.67), Qualcomm's drivers only through Samsung firmware (D11.33), `VK_QCOM_queue_perf_hint` only on Adreno 840 drivers (D11.35), vkd3d-proton's next release (D15.26).

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 6. Watch list | [vulkan/11](../../research/vulkan/11-what-it-means-for-the-fold-7.md), section 6 | NHD1, NHD2; the cooperative vector is staged as UED39 (it came on 4 Dec 2026) | D12.66, D12.67, D11.33, D15.26, D13.16, C10.1 |
| How this was done | [vulkan/README](../../research/vulkan/README.md), "How this was done" | nothing new: method (which sources were read first; dates from release pages) | — |
| Khronos and LunarG | [vulkan/sources](../../research/vulkan/sources.md), "Khronos and LunarG" | nothing new: a source list of dated posts; Samsung's profiler post goes into NHD2, the rest concern no driver or app of this phone or are staged (ZID3, ZID11, ZHD1) | D11.26 |
| Android and Qualcomm | [vulkan/sources](../../research/vulkan/sources.md), "Android and Qualcomm" | nothing new: a source list; Qualcomm's Play Store promise of 2019 is D11.33, the 8 Elite Gen 6 and the briefs are held or staged | D11.33, D11.35 |
| The repository's own evidence | [vulkan/sources](../../research/vulkan/sources.md), "The repository's own evidence" | nothing new: the repository's own files, each already a chain source | D8.27, D11.35, D11.14 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| NHD1 | Valve delayed its Steam Frame headset (Snapdragon 8 Gen 3, Adreno 750; Proton with FEX, Turnip, Zink) because of the 2026 memory shortage and said it would ship "later this year"; whether it had shipped by December 2026 was not checked after the August 2026 reports (vulkan claims ledger L-05). | [vendor] | report | [vulkan/11](../../research/vulkan/11-what-it-means-for-the-fold-7.md), section 6 | link 13; beside D13.15 ([lead], which dates the Steam Frame 14 Sep 2026): neither is checked; adds to D15.26 |
| NHD2 | Samsung's Sokatoa, a free multi-frame GPU profiler and debugger for Vulkan on Android (Xclipse, Qualcomm and Arm GPUs), launched in March 2026, built on LunarG's GFXReconstruct and Eclipse Theia; Samsung promised to open its source later in 2026 (Samsung's and LunarG's posts per the claims ledger, H-07). Whether it profiles a retail, non-debuggable app is not stated. | [vendor] | report | [vulkan/11](../../research/vulkan/11-what-it-means-for-the-fold-7.md), section 6 | link 10; adds to B10.6 and M10.15; D10.34 holds which profilers need a debuggable app |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

- The watch list expects "a cross-vendor cooperative vector" in "2027 or later"; Vulkan-Docs' `ChangeLog.adoc` on main lists `VK_EXT_cooperative_vector` among the new extensions of the 1.4.370 spec update of 4 Dec 2026 (raw file read 5 Dec 2026; staged as UED39). The KHR descriptor heap is still not there.
