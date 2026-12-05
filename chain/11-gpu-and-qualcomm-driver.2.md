# Link 11, page 2: The GPU and Qualcomm's own driver, continued

Page 2 of [link 11](11-gpu-and-qualcomm-driver.md), whose first page holds the question, what the link rests on and the earlier lines. Lines here continue link 11's numbering (`python3 kit/f7.py chain next 11` gives the next free IDs) and are never moved to another page.

## Data

| ID | Fact | Label | Source |
|---|---|---|---|
| D11.53 | In GMEM mode Mesa's A8XX code (main at `d6cc2dc2e495`) carves 6 × (32 + 48 + 24 + 16 + 256) KiB, that is 6 × 376 KiB, of caches from the top of the Adreno 830's 12 MiB of GMEM, leaving 10,272,768 bytes (10,032 KiB) for tiles: 418 allocation units of 8 × 96 × 32 bytes (`a8xx_gen1` and `a8xx_vpc_cache_lg` in `freedreno_devices.py`). The VPC cache rework of 19–20 Nov 2026 left these A830 values as they were. Refines D11.52: the 10,032 KiB checked at Mesa's source, from the per-CCU cache sizes. | [doc] | [expert/mesa/07](../expert/mesa/07-turnip-tiled-rendering.md), section 6 |
| D11.54 | Worked tile counts for the Adreno 830 at 1920×1080 in Mesa Turnip (the code re-run on the table values, not measured): RGBA8 with D24S8 gives 2 tiles of 1056×1088, so no binning; RGBA16F with D24S8 3; four RGBA8 with D24S8 5; RGBA8 with D24S8 at 4× MSAA 7. A pass with a 1-byte attachment doubles the tile width step to 192. | [inferred] | [expert/mesa/07](../expert/mesa/07-turnip-tiled-rendering.md), section 6 |
| D11.55 | Pixels per GMEM tile under upstream Turnip on the A830 (10,032 KiB usable, blocks of 24,576 B): 1,284,096 at 8 bytes per pixel (RGBA8 + D24S8), 854,016 at 12 (RGBA16F + D32), 509,952 at 20 (four RGBA8 targets + D24S8), 319,488 at 32 (4x MSAA RGBA8 + D24S8) and 211,968 at 48 (4x MSAA RGBA16F + D32); computed from Mesa main's tables, not measured. | [inferred] | [adreno-830/notes/silicon-architecture](../research/adreno-830/notes/silicon-architecture.md), "Table 4. Tiles (bins) per frame under Turnip on the A830 (inferred: a script mirroring Turnip's code, using Mesa main's A830 values)" |
| D11.56 | Tiles per frame under upstream Turnip on the A830 in GMEM mode, by the same script: 1280×720 is 1 tile at 8 bytes per pixel, 2 at 12 and at 20 (a four-target G-buffer), 4 with 4x MSAA; 1600×900 is 2, 2, 4 and 5; a 20-byte G-buffer is 5 tiles at 1920×1080 and 9 (1×9 tiles of 2208×224) at the inner screen; at 2 tiles or fewer Turnip runs no binning pass. The counts apply only where Turnip renders in GMEM, not to DXVK or VKD3D-Proton passes, which go direct by default (D15.15, L15.17). | [inferred] | [adreno-830/notes/silicon-architecture](../research/adreno-830/notes/silicon-architecture.md), "Table 4. Tiles (bins) per frame under Turnip on the A830 (inferred: a script mirroring Turnip's code, using Mesa main's A830 values)" |
| D11.57 | With D32S8 depth in place of D24S8, upstream Turnip stores stencil separately at 1 byte per pixel, the A830's tile width then steps by 192 px and a tile holds 1,136,640 px: the inner screen takes 5 tiles, 1920×1080 2 and 1280×720 1 (computed from Mesa main's tables, not measured). | [inferred] | [adreno-830/notes/silicon-architecture](../research/adreno-830/notes/silicon-architecture.md), "Table 4. Tiles (bins) per frame under Turnip on the A830 (inferred: a script mirroring Turnip's code, using Mesa main's A830 values)" |
| D11.58 | Mesa models the A830 as 6 shader processors, two per slice: its entry in `freedreno_devices.py` has `num_ccu = 6` and `num_slices = 3`, and `freedreno_dev_info.py` sets `num_sp_cores = num_ccu` ('The # of SP cores seems to always match # of CCU'). Mesa's model (pin `d6cc2dc2e4`), not a die figure. | [doc] | [adreno-830/notes/silicon-architecture](../research/adreno-830/notes/silicon-architecture.md), "2. Organization: slices, shader processors, waves, registers, ALUs", under Inferences |
| D11.59 | Qualcomm's Adreno best-practices page (dated 22 Sep 2026, as quoted in the Adreno 830 silicon note): in binning mode a triangle that spans several tiles is rasterized in full for each tile, with no added vertices at tile edges, and 'MSAAx2 is likely to be practically free'. | [vendor] | [adreno-830/notes/silicon-architecture](../research/adreno-830/notes/silicon-architecture.md), "4. Tile rendering: GMEM, FlexRender, concurrent binning, LRZ", under Cited Findings |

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
| O11.14 | The GMEM size the phone's kernel reports to Turnip, on which every tile count (D11.52, D11.54) rests. | Run a Turnip build of Mesa main from 25 Nov 2026 or later (one with `a959556e649`, D12.226) and look in logcat for 'kernel reports … bytes of GMEM': no line means the kernel agrees with the table's 12 MiB; or read KGSL's GMEM size property over adb if the device exposes it. | build, phone | 12 MiB, so no warning: `3c1e29e0609` fills each part's table entry from what the kernel reports for it, and Samsung's kernel source gives both A830 entries 12 MiB of GMEM (D11.46) [inferred]. | Whether D11.52's 10,032 KiB holds on the Fold 7 |

## Where the detail is

| ID | Topic | Read | What is there |
|---|---|---|---|
