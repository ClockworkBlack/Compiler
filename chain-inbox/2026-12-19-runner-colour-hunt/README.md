# 19 Dec: the runner's colour speckle, the fourth f7.34 run, run 2 on f7.36, and runner builds f7.35 to f7.38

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
| CHD9 | Run 2 on f7.36 with the store guard on four programs: the guard said its map for every named program. The scene image's worst count of texels over 1,000 fell from 34,747 to 3,850, and the filter output's from 16,331 to 3,389. NaN and infinity appeared only in the first world frame after a 15 s stall, written by a pass that is guarded, so an earlier pass made them. | [F7] | run 2's log, read by the gpu session | runner colour hunt; CHO1 |
| CHD10 | The card-time line over world frames and `LARP_F7_GPU_TIMES` agree over the same frames (run 2, one minute: 194 frames, compute 27.0 against 27.4 ms). A settled world window gives the mesh stand-in about 165 ms a frame, against 73 for the minute that includes the entry into the world. | [F7] | run 2's log | link 7; the fps session's arms |
| CHD11 | f7.38 adds the fps session's one-pass compaction (`LARP_F7_MESH_ONEPASS`) to f7.37; it has not run. | [doc] | runner patch 0089 | the fps session's arms |
| CHD12 | Turnip's ir3 takes the type of an image or texel-buffer access from the declared component type (`ir3_get_type_for_image_intrinsic`), so a float-declared access to a view of an integer format converts the number on the Adreno 830; desktop drivers move the bits. | [doc] | Mesa source, read by the gpu session (private notes, view-class) | runner colour hunt; link 12 |
| CHD13 | Every world run since 18 Dec filled the view-mismatch log's 4,096 pairs by minute 2 to 3; in run 3's minute 3, 165,739 binds had such a place. Every logged place was declared float with an integer view bound, textures as well as typed buffers. | [F7] | the 18–19 Dec run logs, read by the gpu session | runner colour hunt |
| CHD14 | f7.39 (patch 0090) runs several A/B arms in one session on a timer (`LARP_F7_PHASES`); f7.40 (patch 0091) makes every plain image load and store, 32-bit image atomic and typed buffer access take the bound view's class at run time (`LARP_F7_VIEW_CLASS=1`) and writes every remaining mismatch to a file. Neither has run. | [doc] | runner patches 0090, 0091 | runner colour hunt |
| CHD15 | f7.40 changes the translator's source, which the shader cache's key hashes, so it translates every program again even with `LARP_F7_VIEW_CLASS` unset (patch 0091's README said otherwise; corrected 19 Dec). f7.41 (patch 0092; the owner accepted one warm-up) keeps 0091 whole and adds float twins at the bind: a place declared float alone, not adapting, bound to a 32-bit integer view, is shown the view's float twin (`LARP_F7_FLOAT_TWINS=1`, runtime only), after a start self-test that moves eight bit patterns, denormals and NaN payloads among them, through float views. With view class on, the twins reach the samples and gathers it leaves out. It has not run. | [doc] | runner patches 0091, 0092 | runner colour hunt |
| CHD16 | The vodka patch's own replacement folder already holds the gather program and its no-ray copy (folder read: 95 usable, 8 no-ray), and on 18 Dec at 01:03 (f7.2x) the no-ray copy was used and the run kept drawing frames; later runs skip the program by `LARP_SKIP_PIPELINES`. | [F7] | the 18 Dec 01:02 run's log (not committed) | the gather test |
| CHD17 | f7.41 (run 144: patches 0091, 0092, 0093) translates offline every saved program that translated before (14,445 of 14,450; the same 5 no-ray programs fail), and Turnip compiles every changed compute and pixel program with no failure. The added card time is about 2 to 3.5 ms a frame at worst, weighted by the 16:00 to 19:00 runs. | [other] | the gpu session's offline batch (dxil-spirv and Turnip's compiler for chip 0x44050001, on a desktop) | f7.41's warm-up |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| CHL1 | The bright values the filter writes were already in what it reads, so the fix lies upstream of it: in the scene image before bloom, or in the filter's colour input. | CHD4, CHD7 | runner colour hunt |
| CHL2 | No run so far has counted the filter's colour input, so patch 0085's "none of its inputs can hold a value over 1,000" holds only for the inputs the census saw. | CHD8 | runner; corrects patch 0085's last paragraph |
| CHL3 | One whole frame's passes, each with its inputs' and outputs' counts and ranges, can name the first pass whose output goes bad; this is f7.37's frame graph. | CHL1, CHD3 | runner colour hunt |
| CHL4 | Integer data read and written through float declarations comes out converted on this GPU, so counts, flags, compressed blocks and stencil marks are wrong wherever the translation declares float. This alone can explain haze, decal streaks and part of the speckle, upstream of every pass the census watched. | CHD12, CHD13 | runner colour hunt; CHO3 |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| CHO1 | Whether the store guard changes the speckle, and what it guards (partly answered by CHD9: fewer bright texels; whether the screen looks better is the owner's to say). | The owner's runs 2 and 3 on f7.36 (the driver session's sheet). | f7.36 on the phone | Whether the guard stays. Expected: it says its map; the speckle stays if the source is upstream (CHL1). |
| CHO2 | The first pass whose output carries the bad values. | One f7.37 run with `LARP_F7_FRAME_GRAPH=2`, read by the gpu session's `tools/framegraph`. | f7.37 on the phone, after CHO1 | Where the fix goes. Expected: a pass before bloom, most likely one of the luminance source's writers. |
| CHO3 | Whether taking the view's class at run time removes the colour faults. | One warm-up run on f7.40 with `LARP_F7_VIEW_CLASS=1` and `LARP_F7_VIEW_MISMATCH=1`, then a session compared against one with it off, at the same place. | f7.40 on the phone | Whether the variable becomes the default. Expected: the mismatch pairs fall from thousands to a few; the haze and decal streaks change; the speckle left is the gather program's and the rays'. |
| CHO4 | Whether float twins add to view class at the samples and gathers. | After f7.41's warm-up with `LARP_F7_VIEW_CLASS=1` and `LARP_F7_FLOAT_TWINS=1`, a `LARP_F7_PHASES` session that alternates phases with and without `twins`, pictures from each. | f7.41 on the phone | Whether twins become the default. Expected: the start line says the self-test passed; the pictures differ between twin and plain phases where 32-bit integer views are sampled; the speckle left is the gather program's and the rays'. |
