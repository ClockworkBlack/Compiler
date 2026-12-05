# Link 15, page 2: VKD3D-Proton and DirectX 12: GTA V Enhanced's path, continued

Page 2 of [link 15](15-vkd3d-proton.md), whose first page holds the question, what the link rests on and the earlier lines. Lines here continue link 15's numbering (`python3 kit/f7.py chain next 15` gives the next free IDs) and are never moved to another page.

## Data

| ID | Fact | Label | Source |
|---|---|---|---|
| D15.45 | VKD3D-Proton v3.2 (tag `16ff748b`, 4 Dec 2026) makes descriptor heaps the default "across the board", but only where the driver reports `VK_EXT_descriptor_heap`'s `descriptorHeap` feature: without it the heap path returns E_NOTIMPL and the older path runs (`VKD3D_CONFIG=no_descriptor_heap` forces that). No Adreno driver lists the extension, Turnip on Mesa main of 5 Dec included, so on the Fold 7 3.2 should bind as 3.1 does (D15.25). 3.2 also rewrites dxil-spirv's control-flow structurizer, changes how `WRITE_BACK` memory is allocated, and fixes how per-sample shading is enabled ("Massively improved performance on Turnip in some edge cases"). GameNative ships 3.1. | [doc]; [inferred] (that 3.2 binds as 3.1 on Adreno) | HansKristian-Work/vkd3d-proton at v3.2: `CHANGELOG.md`, section 3.2; `libs/vkd3d/state.c` lines 7957–7958 and 8305–8307; `libs/vkd3d/device.c` line 145; Mesa main `a3951e61ed`, `src/freedreno/vulkan` (no `EXT_descriptor_heap`); read 5 Dec 2026 |

## Logic

| ID | From | Therefore |
|---|---|---|

## Conclusions

| ID | From | Conclusion | Status |
|---|---|---|---|

## Settings: what can be changed without building anything

| ID | Setting | Where | Effect | State | From |
|---|---|---|---|---|---|

## Builds: what could be made, and what would prove it

| ID | Build | Rests on | Proof | Status |
|---|---|---|---|---|

## Open items: the data still missing

| ID | The missing data | How to get it | Needs | We expect | It decides |
|---|---|---|---|---|---|

## Where the detail is

| ID | Topic | Read | What is there |
|---|---|---|---|
