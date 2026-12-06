# expert/dxvk, link 14: DXVK's descriptors, shader cache and pipeline paths, and where a draw still stalls

> A frozen copy of the rows below, taken on 6 Dec 2026 so that folds running at the same time do not move them. The slice's meta block and notes are in `chain-inbox/2026-12-04-queue/expert-dxvk-link14-04.md`.

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| VHD15 | DXVK's push-data limits (`src/dxvk/dxvk_limits.h`, pin 736e80bedeb4): 256 bytes in total (`MaxTotalPushDataSize`), 32 shared by all graphics stages, 40 per stage, 16 reserved; in an Independent (GPL library) layout each stage's block is reserved at its maximum, in a Merged (optimised) layout the blocks are packed; samplers become 16-bit indices in push data when 8- and 16-bit push constants are supported. | [doc] | src | [expert/dxvk/04](../../../../../expert/dxvk/04-pipelines-and-shaders.md), section 5 | link 14; why D14.1's 256-byte push-constant floor exists; both A830 drivers report 256 (D14.3) |
| VHD5 | DXVK_HUD's memory items (pin 736e80bedeb4): `memory` (each heap as Vidmem or Sysmem with MB and percent of budget; one Vidmem heap on a phone), `allocations` (every chunk and its used pages: fragmentation and dead chunks), `descriptors` (legacy pools and sets). One-fault switches: `dxvk.enableMemoryDefrag = False`, `dxvk.zeroMappedMemory = True`, `dxvk.enableUnifiedImageLayouts = False`. A `DXVK_DEBUG=capture` capture labels defragmentation copies 'Memory defrag'. | [doc] | src | [expert/dxvk/03](../../../../../expert/dxvk/03-memory-and-resources.md), "How to check" | link 14; adds to S14.2 and S14.6: a memory HUD string and three switches for a memory or corruption fault |
