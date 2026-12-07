# expert/dolphin, link 19: VideoCommon's config latching, batching, shader caches, copies and presentation; the Vulkan back end's shape

> A frozen copy of the rows below, taken on 6 Dec 2026 so that folds running at the same time do not move them. The slice's meta block and notes are in `chain-inbox/2026-12-04-queue/expert-dolphin-link19-05.md`.

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| QUD29 | Fixes in VideoCommon with their first release: `ec36fce7` (queries put back around the draw after a Mali driver broke) in 2509; `21ac489d` (`FinishedRendering()` after `BeginUtilityDrawing()`, wrong Vulkan layout) and `700abd68` (AsyncRequests passthrough set once) in 2512; `f5438ce0` (save-state FIFO offsets checked) not in 2609. | [doc] | src | [expert/dolphin/05](../../../../../expert/dolphin/05-videocommon.md), "Pitfalls" | link 19; new |
