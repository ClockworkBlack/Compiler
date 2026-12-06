# research/vulkan, link 12: Mesa release by release, tiler rules, and the short list for translated games

> A frozen copy of the rows below, taken on 6 Dec 2026 so that folds running at the same time do not move them. The slice's meta block and notes are in `chain-inbox/2026-12-04-queue/research-vulkan-link12.md`.

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| ZLD2 | The 26.2.0 notes (line 88) read "VK_EXT_descriptor_heap enabled by default on anv, RADV"; ANV's commit 247afa047e, "anv: enable VK_EXT_descriptor_heap by default" (26 Jun 2026), is first in the 26.2 branch point, and `anv_physical_device.c` line 494 sets `.EXT_descriptor_heap = true` at main. | [doc] | src | [vulkan/06-drivers-2026](../../../../../research/vulkan/06-drivers-2026.md), section 1 | link 11 and link 14; contradicts the report's "ANV experimental" (see Corrections); no effect on the phone, whose drivers have no heaps (D12.54) |
