# research/adreno-830, link 10: platform inventory and questions, the 830's KGSL features, the update path and the loader check

> **Slice:** `research-adreno-830-link10-02` · **Prefix:** `UM` · **Sections:** 9 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 2 data lines (as staged: 4 of 6) (marked `src` or `repo`)

The newest facts here come from Qualcomm's own KGSL tree, read again at its source. Both Adreno 830 entries carry the same 14 features, among them LPAC, the AQE, IFPC, ACD, BCL, CLX, hardware fences and GMU thermal mitigation. The Adreno 750 already had an AQE but no CLX and no GMU thermal mitigation. Qualcomm's own pages disagree on the frame-generation version: the product page says AFME 2.0, both briefs 2.1. The inventory, the update path, the silicon inferences and the loader verification restate chain lines: link 11 took in the loader finding on 3 Dec (D11.29, D11.31). Three of the platform note's open questions have no chain item yet and are staged as open items. Two lines could be checked only in the notes: Android 17's Vulkan flags and how FauxVkDB builds its lists.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| Inventory table | [adreno-830/notes/platform-vendor-features](../../research/adreno-830/notes/platform-vendor-features.md), "Inventory table" | nothing new: each row restates a claims-table line (staged as ULD13 to ULD23) or a chain line | S11.4, S11.3, D11.20, D18.30, O11.12, D18.28, D7.27, D7.28, D10.36, D11.28, C11.9, D18.41, D19.24, D5.47, D5.45, D10.24, D19.48, D10.37, D12.51 |
| Contradictions with the repository | [adreno-830/notes/platform-vendor-features](../../research/adreno-830/notes/platform-vendor-features.md), "Contradictions with the repository" | UMD1; the game category, hint sessions, the 60 Hz default and Game Booster+'s PreTransform are chain lines or staged (TSD46, TAD26) | D11.44, D18.29, D7.27, L19.8 |
| Open questions | [adreno-830/notes/platform-vendor-features](../../research/adreno-830/notes/platform-vendor-features.md), "Open questions" | UMO1, UMO2, UMO3; questions 1, 9 and 12 are O11.5, 2 is O11.4, 3 is D7.27's unread value, 5 is O19.6, 6 is O11.12, 8 is O18.1, 11 is O19.5 | O11.4, O11.5, O11.12, O18.1, O19.5, O19.6, D7.27 |
| Takeaway | [adreno-830/notes/silicon-architecture](../../research/adreno-830/notes/silicon-architecture.md), "3. Command processor, AQE, GMU and power features", under Takeaway | UMD2, UMD3, UMD4 | D11.36, D11.9, D11.35 |
| Inferences | [adreno-830/notes/silicon-architecture](../../research/adreno-830/notes/silicon-architecture.md), "3. Command processor, AQE, GMU and power features", under Inferences | nothing new: the AQE most likely on, not a mesh engine, the danger of the 0009 and 0014 patches and the host-picked clock are chain lines | D11.36, D12.15, B12.6, L11.23, D11.9 |
| The update path | [adreno-830/notes/stock-driver](../../research/adreno-830/notes/stock-driver.md), "The update path" | nothing new: every route is a chain line | D11.33, D12.49, S12.14, D11.14, D12.3, S19.13 |
| 1. Does Android's Vulkan loader, not Qualcomm's driver, supply the six presentation extensions? | [adreno-830/notes/verification/platform-vendor-features.verify](../../research/adreno-830/notes/verification/platform-vendor-features.verify.md), section 1 | UMD5, UMD6; the loader's 13 entries and another owner's Fold 7 on One UI 9 are chain lines | D11.29, D11.31, D11.14, D14.28, D11.28 |
| 3. What this changes in the stock-driver note | [adreno-830/notes/verification/platform-vendor-features.verify](../../research/adreno-830/notes/verification/platform-vendor-features.verify.md), section 3 | nothing new: the six credited to Android 17's loader (D11.29, D11.31), the mutable-format extension among Android 16's loader's eight (D11.28) | D11.28, D11.29, D11.31 |
| Method and limits | [adreno-830/notes/verification/platform-vendor-features.verify](../../research/adreno-830/notes/verification/platform-vendor-features.verify.md), "Method and limits" | nothing new: method only (mirrors read, Banana Native's host refused, no command run on the phone) | D18.29 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| UMD5 | In Android 17's release configuration (`cp2a`, GrapheneOS `platform_build_release` branch `17`, commit ae3ffb8 of 17 Nov 2026), the `com.android.graphics.libvulkan.flags` behind the loader's new extensions read "state: ENABLED permission: READ_ONLY": `khr_swapchain_maintenance1`, `present_id2_khr`, `present_mode_fifo_latest_ready_ext2`, `present_timing_ext` and `vk_khr_present_wait2_gpu`. `swapchain_mutable_format_ext` is already enabled in Android 16's `bp2a`. | [doc] | report | [adreno-830/notes/verification/platform-vendor-features.verify](../../research/adreno-830/notes/verification/platform-vendor-features.verify.md), section 1 | link 11; adds the flags to D11.29 (the loader's six); Samsung's own flag values are unread |
| UMD6 | FauxVkDB takes each driver build's extension list from a single report: the May 2025 build's from #264 (nubia NX789J, Android 15), the March 2026 build's from #829 (Galaxy S25 Ultra, Android 16), and Qualcomm 891.14's from #2436 (OnePlus 13, Android 16, loaded through adrenotools). So 891.14's "−6" against One UI 9's build and the mutable format "absent May 2025" compare Android loaders, not drivers. | [doc] | report | [adreno-830/notes/verification/platform-vendor-features.verify](../../research/adreno-830/notes/verification/platform-vendor-features.verify.md), section 1 | link 11; adds to D11.31 (the driver adds one extension by One UI 9) and D12.47 (891.14) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| UMO1 | Which panel rate a 20 fps vote gives on this phone: 20, 40, 60 or 120 Hz. Expected: 60 or 120 Hz, as 20 Hz is not among the doctor's modes (120, 80, 60, 48, 30, 24, 10) [inferred] | One Banana Native F7 session at the 20 cap, cool start; read patch 0010's live panel line, or Developer options › Show refresh rate | the phone, a 20 cap session | whether a 20 cap frame waits on an even refresh; with YFD19 and D18.28 |
| UMO2 | SGSR 1's GPU time on the Adreno 830 (Qualcomm's figures are for Snapdragon 888 to 8 Gen 2 only, S11.4). Expected: under 0.5 ms a frame, as on 8 Gen 2 at top clock; more at the clocks a warm phone runs [inferred] | One logged Banana Native session with Upscaler sgsr1 against bilinear, same scene and cap, from a cool start | the phone, two cool sessions | whether SGSR 1 stays the default under heat (S11.4, S18.4) |
| UMO3 | Whether adding Dolphin in Gaming Hub, or in Game Booster+ › Game category settings, makes Android's `cmd game` accept it (a category override, ULD23). Expected: no, as Samsung's game list need not set Android's category [inferred] | Add Dolphin there, then `adb shell cmd game list-modes org.dolphinemu.dolphinemu` | adb, the phone | whether Game Mode can reach Dolphin at all (L19.16, O11.4) |

## Corrections found

- The platform note's contradiction 1 cites the brief's Rev D for "Adreno Frame Motion Engine 2.1"; the fact-check confirms 2.1 in both briefs, but finds the brief's "additional fee" sentence only in Rev A (ULD15).
- The platform note's open question 3 asks whether the `game_default_frame_rate` flag is on in Android 16; the fact-check finds it enabled in AOSP's Android 15 to 17 release configurations, so only Samsung's value is open (D7.27).
