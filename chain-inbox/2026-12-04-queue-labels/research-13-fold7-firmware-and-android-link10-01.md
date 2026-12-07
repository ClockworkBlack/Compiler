# research/13-fold7-firmware-and-android, link 10: the stack map, firmware upkeep and the source list

> **Slice:** `research-13-fold7-firmware-and-android-link10-01` · **Prefix:** `NN` · **Sections:** 8 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 2 data lines (as staged: 2 of 17) (marked `src` or `repo`)

The most useful new fact is how to tell Qualcomm's two 2026 Fold 7 drivers apart from the GLES renderer string: V@0800.64.7 is the One UI 8.5 build and V@0800.64.8 the One UI 9 build, while Vulkan reports 512.800.64 for both; section 3.4 writes these as driver versions, which they are not. The rest is firmware background the chain lacks: One UI 9's dates outside the US, the support window to 31 July 2032, the caches, Gunyah, and a few press items from the source list. Most of the source list's facts are already in links 10, 11 and 12. Only two lines could be re-read at an origin in this repository (the evidence file W12, which quotes the issues and Samsung's page); the rest come from outside pages, some with no URL kept, and stay `report`.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 2.9 Stack map | [firmware 02](../../research/13-fold7-firmware-and-android/02-android-architecture.md), section 2.9 | NND1, NND2 | D5.1, D10.8, D10.9, D10.19, D12.49, D16.29 |
| 3.4 How Samsung maintains the firmware | [firmware 03](../../research/13-fold7-firmware-and-android/03-how-it-is-programmed.md), section 3.4 | NND3 | D11.14, D11.15, L10.19 |
| 4. What the owner can do with this | [firmware README](../../research/13-fold7-firmware-and-android/README.md), section 4 | nothing new: advice resting on chain facts | D10.4, D10.52, D10.53, L10.3 |
| The phone's own data, in this repository | [firmware sources](../../research/13-fold7-firmware-and-android/sources.md), "The phone's own data, in this repository" | nothing new: the log's driver and the probe's figures are held | D5.1, D2.9, D8.23, D11.14 |
| Samsung | [firmware sources](../../research/13-fold7-firmware-and-android/sources.md), "Samsung" | NND4, NND5, NND6, NND7, NND8 | D10.4, D10.26, D10.42, D10.45 |
| Firmware trackers and device databases | [firmware sources](../../research/13-fold7-firmware-and-android/sources.md), "Firmware trackers and device databases" | NND9, NND10 | D10.5, D10.8, D10.9, D10.19, D12.49 |
| News and community reports | [firmware sources](../../research/13-fold7-firmware-and-android/sources.md), "News and community reports" | NND11, NND12, NND13, NND14, NND15, NND16, NND17 | D10.6, D10.16, D10.39, D10.43, D10.47, D11.33 |
| Documentation | [firmware sources](../../research/13-fold7-firmware-and-android/sources.md), "Documentation" | nothing new: a list of documentation pages; their facts sit in chapters 02 to 04 | — |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| NND8 | Samsung's Galaxy Performance SDK is version 1.0.0 of May 2020, package `com.samsung.sdk.sperf`: `PerformanceManager` starts and stops requests built with `CustomParams` (levels 1 to 4), `SPerfListener` reports thermal status, and the native library is `libperfsdk.performance.samsung.so` (Samsung Developers' API reference); GameNative's `SamsungPerformanceDriver` calls it | [doc] | report | [firmware sources](../../research/13-fold7-firmware-and-android/sources.md), "Samsung" | link 16; adds to D4.13 (the SDK's start failing on a Galaxy S24) |
| NND15 | Google's Pixel 11 makes ANGLE its default OpenGL ES driver (Android Authority, 28 Sep 2026; URL not kept); a Pixel, not a Fold 7, whose system GLES is Qualcomm's | [report] | report | [firmware sources](../../research/13-fold7-firmware-and-android/sources.md), "News and community reports" | link 19; adds to D19.47, D19.48 |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

- Section 3.4 gives "512.800.39 on One UI 8.0, 800.64.7 on 8.5 and 800.64.8 on 9" as the driver versions. Only the first is a Vulkan driver version; evidence W12's quotes show `.64.7` and `.64.8` are the GLES renderer string's `V@0800.64.x` numbers, and both builds report Vulkan 512.800.64 (chain D11.14). Staged as NND3.
