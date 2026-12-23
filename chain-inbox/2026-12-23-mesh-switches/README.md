# How the runner chooses mesh and barycentrics emulation

Staged 23 December. Not yet part of the chain.

| ID | Data | Label | Source | Belongs to |
|---|---|---|---|---|
| MCD38 | **The runner turns its mesh stand-in on by itself whenever the graphics driver reports no mesh shaders, and drops barycentrics whenever the driver reports none.** `LARP_MESH_EMULATION` and `LARP_NO_BARYCENTRICS` only force these on, when set to exactly `1`; neither was set in the run of 22 Dec, 22:35 UTC, so a driver that reports both gets native shaders with no switch to remove. It emulates barycentrics only when the driver lacks them and mesh shaders and `LARP_EMULATE_BARYCENTRICS` is `1` (the container types that; with both native it has no effect). The log's "automatic GPU compatibility profile" line says which was taken | [inferred] from the runner's source (before the F7 patches, which leave this part alone); [F7] the 22:35 run's log and environment | The runner source, read in the private workbench; that run's logs there | link 9, the native mesh try |
