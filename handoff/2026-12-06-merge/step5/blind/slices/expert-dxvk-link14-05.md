# expert/dxvk, link 14: DXVK's compile workers on a tiler, its pipeline checks, and dxbc-spirv's options and shader math on Turnip

> A frozen copy of the rows below, taken on 6 Dec 2026 so that folds running at the same time do not move them. The slice's meta block and notes are in `chain-inbox/2026-12-04-queue/expert-dxvk-link14-05.md`.

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| VID6 | DXVK's pipeline and cache log lines (pin 736e80bedeb4): 'Graphics pipeline libraries supported' or 'not supported'; 'DXVK: Using N compiler threads'; 'Found cache file:' or 'Created cache file:' and 'Cache: N shaders (… MB)' at info level; 'Shader cache hit:' and 'Shader cache miss:' at debug level; 'DxvkGraphicsPipeline: Failed to compile pipeline:' with the state. DXVK_HUD's `pipelines` item shows graphics pipelines, graphics shaders and compute shaders; 'Compiling shaders...' shows a percentage after 300 s. | [doc] | src | [expert/dxvk/04](../../../../../expert/dxvk/04-pipelines-and-shaders.md), "How to check" | link 14; adds the cache lines to D14.32's list: the second run's 'Cache: N shaders' tells whether 3.x's IR cache survived (VHO1 of `expert-dxvk-link14-04`) |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| VIO1 | Whether Turnip V30 and Qualcomm's .39 keep DXVK's pipelines across runs (their disk caches and module identifiers), and how long GTA V's first pass of an area compiles on each; no DXVK pipeline compile time has been measured on the phone. | Two runs of the same pass on one driver: DXVK_HUD `compiler,pipelines` and the late-frame verdict on the first and second pass; repeat on the other driver. | phone, game running | VIL4 in numbers; whether L14.6's 'second run' is enough on each driver |
