# expert, link 14: DXVK's rules for AI help, what DXVK at the pin needs from a driver, and the stack's invariants

> **Slice:** `expert-link14` · **Prefix:** `QF` · **Sections:** 3 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 3 of 4 data lines (as staged: 10 of 12) (src)

DXVK's own rules for AI help, re-read in the pinned tree, and the precise form of DXVK's driver gate. The point that matters on the Fold 7: the gate asks for Vulkan 1.3, but three of its required extensions (`VK_KHR_maintenance5`, `VK_KHR_maintenance6`, `VK_KHR_load_store_op_none`) sit at Android API level 35 in Mesa's allow list, and Mesa's `android-strict` option is on by default, so a strict Turnip built for level 34 or lower hides them and cannot run DXVK at the pin (or any DXVK since 2.7, which made maintenance5 required). The invariants section restates facts staged in `expert-link12` or held in the chain.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| DXVK | [expert/00-ai-rules](../../expert/00-ai-rules.md), "DXVK" | QFD1–QFD5 | D14.34 (AGENTS.md bars agents from issues and pull requests) |
| 7. What DXVK at the pin needs from the driver | [expert/01](../../expert/01-stack-on-the-fold7.md), section 7 | QFD6–QFD12 | D14.1, D14.2 (the 1.3 gate and the 53 rows), D14.3 (Qualcomm's side; the Wrapper's 1.3.284), D17.10 (`WRAPPER_VK_VERSION`) |
| Invariants | [expert/01](../../expert/01-stack-on-the-fold7.md), "Invariants" | nothing new: I1–I5 restate sections 4 and 6 (staged in `expert-link12` as QDD1, QDD4, QDD6, QDD7, QDD12, QDD13) | D8.16, D14.5, D14.30, D19.13, D19.14 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| QFD4 | History of those rules: the pull-request template `a9bdb298` (5 May 2026), the LLM tick box `23b07e9b` (31 Oct 2026), `AGENTS.md` `626ca91f` (1 Dec 2026), whose message says "Stolen from vkd3d-proton" | [doc] | src | [expert/00-ai-rules](../../expert/00-ai-rules.md), "DXVK" | link 15: vkd3d-proton most likely carries the same `AGENTS.md` (QFO1) |
| QFD5 | The expert rule for this repository: a session may triage, reproduce, bisect and write a patch the owner understands for DXVK, keeping commit messages short and about why; it must not open or draft an upstream issue or pull request | [inferred] | report | [expert/00-ai-rules](../../expert/00-ai-rules.md), "DXVK" | link 14: governs any DXVK patch for GameNative's packages |
| QFD6 | DXVK at the pin refuses a device below Vulkan 1.3 in `DxvkDeviceCapabilities::checkDeviceCompatibility()` with "Device does not support Vulkan 1.3" (`DxvkVulkanApiVersion` is `VK_API_VERSION_1_3`, `src/dxvk/dxvk_instance.h`), then one without a graphics queue, then one missing a required row of `getFeatureList()` (53 rows end in `true` in `src/dxvk/dxvk_device_info.cpp`) | [doc] | src | [expert/01](../../expert/01-stack-on-the-fold7.md), section 7 | link 14: held as D14.1, D14.2; the count of 53 re-read at the pin |
| QFD9 | Mesa's meson option `android-strict` defaults to true (`meson.options`); with it, each KHR extension is exposed only when `ANDROID_API_LEVEL` (set from `-Dplatform-sdk-version`) reaches its entry in `ALLOWED_ANDROID_VERSION` (`src/vulkan/util/vk_extensions.py`, `c_android_condition()`); `VK_KHR_maintenance5`, `VK_KHR_maintenance6` and `VK_KHR_load_store_op_none` are at 35 | [doc] | src | [expert/01](../../expert/01-stack-on-the-fold7.md), section 7 | link 12: a Turnip built strict for SDK 34 or lower fails DXVK's gate on the Fold 7; most fork builds turn strict off or target a newer SDK [inferred] |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| QFO1 | Whether vkd3d-proton's `AGENTS.md` carries the same rules | Read `AGENTS.md` in vkd3d-proton at v3.1 and at master | a PC | link 15: how a VKD3D fault from Enhanced may be reported |
| QFO2 | Whether GameNative's Wrapper filters device extensions by its reported 1.3.284 | Read the Wrapper's source in GameNative, or a DXVK 2.7+ log on the phone (`Enabled extensions:` and any `Skipping:` line) | a PC, or phone with GTA V | QFD12, QFL1 |

## Corrections found

None.
