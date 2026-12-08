# expert/dxvk, link 14: DXVK's tree, build, shared utility code and how changes are made

> A frozen copy of the rows below, taken on 6 Dec 2026 so that folds running at the same time do not move them. The slice's meta block and notes are in `chain-inbox/2026-12-04-queue/expert-dxvk-link14-01.md`.

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| VED12 | DXVK's device, Direct3D 11 immediate context, swap chain and Direct3D 9 device destructors return early when `RtlDllShutdownInProgress` says the process is exiting, because their worker threads are already gone. | [doc] | src | [expert/dxvk/01](../../../../../expert/dxvk/01-tree-build-contributing.md), "Threads and locks" | link 14; new |
| VED1 | DXVK (pin `736e80be`) is one Meson project that builds up to five DLLs, `d3d8`, `d3d9`, `d3d10core`, `d3d11` and `dxgi`, from front ends over one static core library, `libdxvk` (`src/dxvk/`); it is C++17, and its tree has no unit tests. | [doc] | src | [expert/dxvk/01](../../../../../expert/dxvk/01-tree-build-contributing.md), section 1 | link 14; agrees with D14.39 |
| VED20 | A DXVK app profile is an entry in `g_profiles` in `src/util/config/config.cpp`, committed as `[util] …` with a comment naming the game; an info-level log then shows 'Found built-in config:' and its options. | [doc] | report | [expert/dxvk/01](../../../../../expert/dxvk/01-tree-build-contributing.md), "How to change it" | link 14; adds to D14.30: the way to propose an Enhanced profile, if one is ever found needed |
