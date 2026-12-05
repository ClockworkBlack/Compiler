# The DirectX 12 probe's tile test, 5 December 2026, staged for the chain

The grading of 4 Dec found that the probe only created reserved resources (GRD7, GRL5) and asked for a build that maps a tile (GRO3; its fix queue, item 8). The session of 5 Dec added that test to the probe and made Enhanced's driver stop rule use it. It has not run on the phone: the line below says what the code does, and what a run decides. Links 8, 12 and 15 are at or near their byte limits, so it waits here; fold it in with GRD7, GRL5 and GRO3, and replace it by the run's result once there is one. The session compiled the probe with the workflow's flags (`-Wall -Wextra -Werror`) and checked each method index against the D3D12 headers; it did not run it.

IDs use a T prefix (TD data) so they cannot collide with the chain's.

## Data

| ID | Data | Label | Source | Belongs to |
|---|---|---|---|---|
| TD1 | From 5 Dec the probe's tile test, on a device made as the container configures it, maps one 64 KB tile of a reserved buffer and one of a reserved RGBA8 texture to a 64 KB heap each (`CreateHeap`, `UpdateTileMappings`), leaves the tile beside each unmapped (a NULL range), copies a known pattern over both tiles, reads both back and checks that the mapped tile holds the pattern and the unmapped one reads zeros (tier 2's rule); then it maps the buffer's second tile to the first one's page and checks it reads the same data (aliasing). Every GPU wait gives up after 5 s. The summary prints "Tile mapping: works", "FAILS at" a step, or "FAILS" with the reads that were wrong; "aliasing FAILS" is a note. `kit/wine/ENHANCED.md` step 2 now makes "Tile mapping: works" the tiled must line for a driver, in place of the creation lines. No run is recorded | [doc] (the kit's code) | [f7d3d12probe.c](../../kit/wine/tools/d3d12probe/f7d3d12probe.c), `tile_test` and the summary; [ENHANCED.md](../../kit/wine/ENHANCED.md), step 2; `chain verify` V15 | links 15 and 12: answers GRO3's build half; changes C15.5's and O12.1's tiled must line; C15.1 and L14.18 wait for a run |
