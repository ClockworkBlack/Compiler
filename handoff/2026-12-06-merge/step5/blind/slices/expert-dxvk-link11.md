# expert/dxvk, link 11: how DXVK negotiates with a driver, and what it does differently on Qualcomm's own driver

> A frozen copy of the rows below, taken on 6 Dec 2026 so that folds running at the same time do not move them. The slice's meta block and notes are in `chain-inbox/2026-12-04-queue/expert-dxvk-link11.md`.

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| VBD4 | DXVK enables an extension only if one of its features is enabled; the one passive extension, enabled without a feature, is `VK_EXT_memory_budget` (`s_passiveExtensions`). | [doc] | src | [expert/dxvk/09](../../../../../expert/dxvk/09-vulkan-requirements-and-drivers.md), section 3 | link 11, link 14; adds to D14.13 |
