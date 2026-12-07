# research/fps, link 3: sibling Ocarina runners on the Adreno 830, and the memory check

> **Slice:** `research-fps-link3` · **Prefix:** `UB` · **Sections:** 4 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 1 of 5 data lines (as staged: 3 of 12) (marked `src` or `repo`)

The most important finding, re-read in Banana Native v0.3.54's own memory notes: on Turnip three or four long shader compiles running at once hold about 27,000 allocator blocks (4.1 GB, 54,000 memory maps) and push free memory under 1 GB, which brings up to 2,500 major page faults a frame; on a Galaxy S25 the fix (one long prewarm build at a time) cut frame time p95 from 30–38 ms to 17.7–19.4 ms. This hits Turnip, not the system driver the owner's Ocarina runs on. New sibling-runner figures: Swap2-Native's Mesh geometry switch on a POCO F7 Ultra (20 to 30 fps at Link's porch), Swap2-Turnip's Castle Town gain, and DroidPlay Core 0.8.14's Kokiri figures on a warm Galaxy S25 Edge. The device ledger's memory section is all held (D3.11, D3.4, D1.10, D7.23) or staged (TRD23, YRD11). The verification's memory rows were mostly staged by earlier slices (TQD2, TQD3, TSD1, TSD6, TSD18, YAD3, YAD5, YPD4, YFD6, XZD10, XZD14, XZD16, XYD2, YAD16).

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| C. Sibling runners on Adreno 830 | [fps/notes/ocarina-banana-state](../../research/fps/notes/ocarina-banana-state.md), "C. Sibling runners on Adreno 830" | UBD1, UBD2, UBD3, UBD4; Swap2-Native's README and 0.2.0 rows are staged as TRD22 and TRD17, the nx2android row as TRD18 | D3.10, D7.4, D3.20 |
| H. Memory on 12 GB and 16 GB | [fps/notes/prior-device](../../research/fps/notes/prior-device.md), "H. Memory on 12 GB and 16 GB" | nothing new: held in D3.11, D3.4, D1.10, D7.23; the POCO F7 Ultra swap event is staged as TRD23, the map marks as YRD11 | D3.11, D3.4, D1.10, D7.23, D7.11 |
| Verdict table | [fps/notes/verification/cross-memory-stability.verify](../../research/fps/notes/verification/cross-memory-stability.verify.md), "Verdict table" | UBD5, UBD6; the rest staged (TQD2, TSD1, TSD6, TSD18, YAD3, YAD5, YPD4, YFD6, XZD10, XZD16, XYD1) or held (D7.11, D14.43) | D7.11, D14.43, D7.23, D7.29 |
| New findings (not in the researcher's notes, or correcting them) | [fps/notes/verification/cross-memory-stability.verify](../../research/fps/notes/verification/cross-memory-stability.verify.md), "New findings (not in the researcher's notes, or correcting them)" | UBD7, UBD8, UBD9, UBD10, UBD11, UBD12; findings 1–3, 6 (the not-visible tier), 7, 8, 9 and 14 are staged as YFD6, TQD3, XZD16, XYD2, XZD14, YPD12, finding 10's #626 as YAD16 | D7.11, D18.4, B18.8 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| UBD5 | Banana Native's memory notes (v0.3.54 = `41b24b42ee`, public mirror Kaoz625/BananaNative, `docs/reference/memory.md` lines 511–513, read 4 Dec 2026): on Turnip some vertex and mesh shaders take 8–22 s to compile every run, and three or four such compiles at once held 27,000 blocks, 4.1 GB and 54,000 memory maps and took free memory under 1 GB (up to 2,500 major page faults a frame); on a Galaxy S25 with Turnip Gen8 V39-patched, one long prewarm build at a time brought frame time p95 to 17.7–19.4 ms against 30–38 ms before. | [8E] (Galaxy S25, Turnip) | src | [fps/notes/verification/cross-memory-stability.verify](../../research/fps/notes/verification/cross-memory-stability.verify.md), "Verdict table" | link 18; adds to TKD6 (staged: the 50 % map gate) and D7.23; overlaps XZD11 (the Galaxy S25 on Turnip: free memory under 1 GB, up to 2,500 major page faults a frame, 17.7–19.4 ms after the fix), re-read here at the source |
| UBD8 | AOSP's Memory Limiter page (undated, read 2 Dec 2026): limits apply to app UIDs of 10000 and up; "Production builds must not ship allowlists, per-app overrides, or global switches that disable platform memory limits"; `am memory-limiter manual` can only lower a limit and `ignore` is temporary. | [doc] | report | [fps/notes/verification/cross-memory-stability.verify](../../research/fps/notes/verification/cross-memory-stability.verify.md), "New findings (not in the researcher's notes, or correcting them)" | link 10; adds to D7.29 and TSD1 (staged): no lasting adb way round the limiter |
| UBD10 | Two Banana Native items read by title only (bodies unread, need opening): issue #627, Prepare (`:pack`) died 9 times in 32 minutes during gameplay on a 16 GB AYN Thor (23 Nov 2026); PR #777 (opened 1 Dec 2026), a foreground service so that a suspended game is not the first one the low-memory killer ends. | [lead] | report | [fps/notes/verification/cross-memory-stability.verify](../../research/fps/notes/verification/cross-memory-stability.verify.md), "New findings (not in the researcher's notes, or correcting them)" | link 18; adds to TQD3 (staged: a foreground-service process counts as not visible under Android 17's limiter) |
| UBD11 | — No Fold 7 issue was found in Banana Native's tracker (search "Fold", 2 Dec 2026), and GameNative's tracker had no issue on Android 17's memory limiter (two unrelated pull requests). | [report] | report | [fps/notes/verification/cross-memory-stability.verify](../../research/fps/notes/verification/cross-memory-stability.verify.md), "New findings (not in the researcher's notes, or correcting them)" | link 18; adds to D18.16 (the nearest phones) |
| UBD12 | Banana Native's development branch was 696 commits ahead of v0.3.54 on 2 Dec 2026; its merges of 30 Nov–1 Dec include #700 (texture-cache give-back), #576 (prewarm before play behind a compiling-shaders screen), #655 (pause Prepare while a game runs) and #602; no release holds them. | [doc] | report | [fps/notes/verification/cross-memory-stability.verify](../../research/fps/notes/verification/cross-memory-stability.verify.md), "New findings (not in the researcher's notes, or correcting them)" | link 18; adds to D18.4 and B18.8 (#655 left out of the F7 build) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| UBL1 | A Turnip A/B for Ocarina in Banana Native risks the compile-storm stutter and map crash in its first minutes, which the owner's system-driver runs do not meet; such an arm's first session is a warm-up, not a test, as for a new cache. | UBD5, C3.1, C18.3 | link 18 (C18.3) |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

- The memory track's note listed #700's six kill runs as the "every released lever on" case; the verification shows they ran on test builds from v0.3.51 without #524's 12 GB caps (UBD6). Already reflected in D7.11's "debugging sequence".
