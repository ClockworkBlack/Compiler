# expert/mesa, link 12: how a Turnip package reaches the phone, what its build hides, and the folder's index

> **Slice:** `expert-mesa-link12-14` · **Prefix:** `WX` · **Sections:** 19 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 1 data lines (as staged: 10 of 18)

> **Folded into the chain on 6 Dec 2026:** WXD1 to WXD14 are chain D12.133–D12.146; WXD15 is held by D12.136 and the README row is cited from M30.4; WXD16 to WXD18 are D12.147–D12.149; WXL1 is L12.32 and WXL2 is L12.33; WXO1 is O12.13 and WXO2 is O12.14. The two corrections found are used in D12.360 (landing dates) and cited from M30.4. Sections that staged nothing new are cited from M30.4.

These sections describe the Android path from GameNative to Turnip: a HAL module loaded by libadrenotools, an Android-only build with no swapchain of its own, logcat tags, a compiled-in drirc, and a build-time extension filter. The most important finding: Mesa's `android-strict` filter (on by default) hides `VK_KHR_maintenance5`, `maintenance6` and `load_store_op_none` from any package built for an SDK level below 35, and DXVK requires all three (D14.3), so a Turnip zip's build level decides whether DXVK games can start on it at all (WXD4, WXL1). The probe's 11,327 MB heap is Mesa's 75 % heuristic, read at the source (WXD17), and the README and file 15 repeat author dates as landing dates (corrections below).

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| In flux at the pin | [expert/mesa/14](../../expert/mesa/14-pitfalls-and-review-checklist.md), "In flux at the pin" | nothing new: the four fixes of 1–2 Dec are WUD15, WWD3, WSD7 | — |
| Terms | [expert/mesa/14](../../expert/mesa/14-pitfalls-and-review-checklist.md), "Terms" | nothing new: definitions only | — |
| Not covered | [expert/mesa/14](../../expert/mesa/14-pitfalls-and-review-checklist.md), "Not covered" | nothing new: lists what the count leaves out | — |
| 1. The model in one screen | [expert/mesa/15](../../expert/mesa/15-turnip-on-android.md), section 1 | WXD1 | D12.2 (adrenotools loads the package) |
| 2. Map | [expert/mesa/15](../../expert/mesa/15-turnip-on-android.md), section 2 | nothing new: a file map | — |
| 3. Building for Android with the NDK | [expert/mesa/15](../../expert/mesa/15-turnip-on-android.md), section 3 | WXD2, WXD3 | — |
| 6. Window-system integration and buffers on Android | [expert/mesa/15](../../expert/mesa/15-turnip-on-android.md), section 6 | WXD5, WXD6 | D12.38, D12.39 (SnapAlloc and gralloc fixes) |
| 7. libadrenotools: how a package is loaded without root [web] | [expert/mesa/15](../../expert/mesa/15-turnip-on-android.md), section 7 | WXD7 | D12.1 (fallback to System), D12.5, L12.2 (Android 17 and the BTI crash, #2520) |
| 8. Options, logs and caches on a phone | [expert/mesa/15](../../expert/mesa/15-turnip-on-android.md), section 8 | WXD8, WXD9 | D12.42; WTD12, WTD14, WTD21 (staged in `expert-mesa-link12-10`) |
| 9. The Adreno 830 at the pin, and this phone | [expert/mesa/15](../../expert/mesa/15-turnip-on-android.md), section 9 | WXD10 | D11.47, D12.18, D12.72 (the probe's adapter name and id); WSD30 (the table entry) |
| 10. Who builds packages, and what cannot be verified [web] | [expert/mesa/15](../../expert/mesa/15-turnip-on-android.md), section 10 | WXD11, WXD12 | D12.60 (V30 is mesa-tu8), D12.35 (GMEM glitches on A830), D12.26 (deck_emu) |
| Pitfalls | [expert/mesa/15](../../expert/mesa/15-turnip-on-android.md), "Pitfalls" | WXD4, WXD13 | — |
| How to check | [expert/mesa/15](../../expert/mesa/15-turnip-on-android.md), "How to check" | WXD14 | — |
| Terms | [expert/mesa/15](../../expert/mesa/15-turnip-on-android.md), "Terms" | nothing new: definitions only | — |
| Not covered | [expert/mesa/15](../../expert/mesa/15-turnip-on-android.md), "Not covered" | nothing new: GameNative's wrapper is unread (WXO2) | — |
| The files | [expert/mesa/README](../../expert/mesa/README.md), "The files" | nothing new: an index of the folder | — |
| By symptom on the phone | [expert/mesa/README](../../expert/mesa/README.md), "By symptom on the phone" | WXD15 | WTD15 (unknown TU_DEBUG names ignored) |
| Facts that hold across the folder | [expert/mesa/README](../../expert/mesa/README.md), "Facts that hold across the folder" | WXD16, WXD17, WXD18 | WUD1 (no A8xx or KGSL CI) |
| How these files were checked | [expert/mesa/README](../../expert/mesa/README.md), "How these files were checked" | nothing new: method; every file had a second reader | — |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| WXD15 | The README's symptom table sends "a driver package fails to load, or DXVK says a feature is missing" to the Android allow list (an SDK-34 build hides extensions) and "a TU_DEBUG flag seems to do nothing" to the silent parser. | [doc] | report | [expert/mesa/README](../../expert/mesa/README.md), "By symptom on the phone" | link 12; with WXD4 and WTD15 |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

- [expert/mesa/README](../../expert/mesa/README.md), "By symptom on the phone": "the container's `noconform` was removed in April 2026". Mesa's history shows the removal (`82b868960e0`) was written 10 Apr but landed on main on 23 Sep 2026, first in 26.3 (WTD20, slice `expert-mesa-link12-10`).
- [expert/mesa/15](../../expert/mesa/15-turnip-on-android.md), section 9: `2061a5ee618` "(13 Aug 2026)", `712e23c1b30` "(13 Nov 2026)", `f6e1717e242` and `791d6d0fafe` "(23 Nov 2026)". Those are author dates; they landed on 19 Aug, 25 Nov and 24 Nov 2026 (WTD8, WVD8). File 12's own rule is to date by landing.
