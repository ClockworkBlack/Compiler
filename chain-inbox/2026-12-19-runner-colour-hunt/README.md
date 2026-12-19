# 19 Dec: the runner's colour speckle, the fourth f7.34 run, and runner builds f7.35 to f7.37

Facts from the owner's f7.34 run of 19 Dec (the fourth that day; logs and screenshots uploaded, never committed) and from the runner's patches 0084–0088 ([kit/xbox-series/runner/README.md](../../kit/xbox-series/runner/README.md)), in the chain's form. Staged, not in the chain. IDs use a CH prefix. The title's programs are named by label only (their hashes stay in the private repository).

**Result first.**
- The speckle and blotches are still there on f7.34. The frame-rate figures from this run come from a hot, swapping phone, so they are void.
- The bright texels the reflections' spatial filter writes do not come from the filter's own arithmetic, which cannot raise them beyond its inputs. They come from something earlier in the frame.
- The census never counted the filter's colour input. Its look stopped at the first 16 views a program binds, and f7.37 widens it to 64.
- f7.37 adds a frame graph, a record of every pass in a few frames, to find the first pass that makes the bad values. None of f7.35, f7.36 or f7.37 has run yet.

## Data

| ID | Data | Label | Source | Belongs to |
|---|---|---|---|---|
| CHD1 | On f7.34, warm: the shader cache gave 7,070 translations and made 30 afresh. | [F7] | the run's log, shader cache minute line | runner; the warm start works |
| CHD2 | In the world: about 0.7–2 fps, 99th-percentile frame 1.0 s. Thermal status 3, CPU capped at about 1.36/1.40 GHz. 883 MB available, 5.3 GB of the game in swap, about 6,159 major faults a second. | [F7] | the run's ai-summary and f7-run | link 5 (C5.1: a hot start voids a run); link 7 |
| CHD3 | The luminance source (853x480, RGBA16F) held over a thousand texels above 1,000 in several frames; its last writer varied between five programs (the heat-haze pass among them). | [F7] | the run's census rows | runner colour hunt |
| CHD4 | The reflections' spatial filter's output (R11G11B10) held 3,730 to 15,273 texels above 1,000 per sample. | [F7] | the run's census rows | runner colour hunt |
| CHD5 | No store-guard line appeared, although the guard variable was set: f7.32 wired the line only on the mesh stand-in's path. Fixed in f7.36. | [F7] | the run's log; runner patch 0085 | runner |
| CHD6 | The filter's 32-bit integer input holds bit fields (two of 12 bits, one of 8; all ones means none), not a packed colour. f7.35's decode of it as a colour was wrong and was taken back in f7.36. | [doc] | the filter's translated code, read in the private repository; patch 0085 | runner; withdraws patch 0084's decode |
| CHD7 | With its compression factor not negative, the filter's output is bounded by its inputs. Its exposure texel's first value (2 to a power) is never negative. | [doc] | the gpu session's reading of the filter's code | runner colour hunt |
| CHD8 | The census read only the first 16 table views of a program; the filter's colour input sits past them. | [doc] | runner draw code (`f7_census_views`); patch 0088 | runner colour hunt |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| CHL1 | The bright values the filter writes were already in what it reads, so the fix lies upstream of it: in the scene image before bloom, or in the filter's colour input. | CHD4, CHD7 | runner colour hunt |
| CHL2 | No run so far has counted the filter's colour input, so patch 0085's "none of its inputs can hold a value over 1,000" holds only for the inputs the census saw. | CHD8 | runner; corrects patch 0085's last paragraph |
| CHL3 | One whole frame's passes, each with its inputs' and outputs' counts and ranges, can name the first pass whose output goes bad; this is f7.37's frame graph. | CHL1, CHD3 | runner colour hunt |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| CHO1 | Whether the store guard changes the speckle, and what it guards. | The owner's runs 2 and 3 on f7.36 (the driver session's sheet). | f7.36 on the phone | Whether the guard stays. Expected: it says its map; the speckle stays if the source is upstream (CHL1). |
| CHO2 | The first pass whose output carries the bad values. | One f7.37 run with `LARP_F7_FRAME_GRAPH=2`, read by the gpu session's `tools/framegraph`. | f7.37 on the phone, after CHO1 | Where the fix goes. Expected: a pass before bloom, most likely one of the luminance source's writers. |
