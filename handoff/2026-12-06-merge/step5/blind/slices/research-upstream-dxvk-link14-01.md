# research/upstream-dxvk, link 14 (part 1): DXVK's project, layers, threads, queues, command stream, render passes, barriers, submission and allocator

> A frozen copy of the rows below, taken on 6 Dec 2026 so that folds running at the same time do not move them. The slice's meta block and notes are in `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-01.md`.

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| ZAD9 | DXVK's GPU choice: `DXVK_FILTER_DEVICE_NAME` (a substring, falling back to `dxvk.deviceFilter`) and `DXVK_FILTER_DEVICE_UUID` (since 2.7.2); a filter that matches nothing leaves the game with no adapter. `dxvk.hideIntegratedGraphics` (default false) hides integrated GPUs when a discrete one exists; an integrated GPU beside a discrete one reports only 512 MiB of dedicated memory to DXGI. | [doc] | src | [upstream-dxvk/03](../../../../../research/upstream-dxvk/03-vulkan-requirements-and-device-selection.md), section 6 | link 14; on the phone there is one Vulkan device, so none of these is a lever; a mistyped filter would show as "no adapter" |
