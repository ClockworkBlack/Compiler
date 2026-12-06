# research/adreno-830, link 5: the GPU clock machinery, the kit's next reads and the panel's frame-rate vote

> **Slice:** `research-adreno-830-link5-01` · **Prefix:** `UR` · **Sections:** 3 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 1 of 1 data lines (marked `src` or `repo`)

The clock governor, the heat caps and the kit's planned GPU reads are already in link 11 (D11.9 to D11.11, D11.49, B11.1, L11.5), and the panel's moves between 30 and 120 Hz on 1 Dec are D18.27. The seamless-only frame-rate vote is staged by a sibling slice (UHD1, UHL2). What is new here comes from Android's NDK reference: Android 17 adds a call (API 37) that stops `vkQueuePresentKHR` stalling the CPU, which this phone on Android 16 does not have. It was read in the platform note's fact-check, which quotes the page with its date.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| Takeaway | [adreno-830/notes/performance-power-observability](../../research/adreno-830/notes/performance-power-observability.md), "DCVS and the power machinery that sets the clock", under Takeaway | nothing new: the host-side governor (10 ms, TrustZone), the 50 ms memory governor, the PM QoS cap path and the battery current-limit steps are D11.9, D11.10 and D11.49 | D11.9, D11.10, D11.49 |
| What the kit could add | [adreno-830/notes/performance-power-observability](../../research/adreno-830/notes/performance-power-observability.md), "What the kit could add" | nothing new: a plan for the kit, held as B11.1, with its reading rules in L11.5 and the busy-node facts in D11.11 | B11.1, L11.5, D11.11 |
| Cited Findings | [adreno-830/notes/platform-vendor-features](../../research/adreno-830/notes/platform-vendor-features.md), "Q5c. Frame rate and refresh: setFrameRate, adaptive refresh rate, Swappy, display timing, present timing", under Cited Findings | URD1; the seamless-only vote, its ALWAYS alternative and the inner-panel reading are staged by a sibling slice as UHD1 and UHL2; the panel readings of the 1 Dec log are D18.27 (and HAD7), the vote's code and switches D18.28 and TAD25, touch boost D7.28 and D18.28, display timing and the loader D11.28 and L11.13, Swappy D18.30, adaptive refresh TSO3 | D18.27, D18.28, D7.28, D11.28, L11.13, D18.30 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| URD1 | Android 17's NDK adds `ANativeWindow_setProducerThrottlingEnabled` (API 37): by default Vulkan and EGL producers are CPU-throttled, so `vkQueuePresentKHR` stalls the CPU until the GPU has finished the previous frame, and Google recommends turning throttling off; Android 16 (API 36) lacks the call. | [doc] | repo | [adreno-830/notes/platform-vendor-features](../../research/adreno-830/notes/platform-vendor-features.md), "Q5c. Frame rate and refresh: setFrameRate, adaptive refresh rate, Swappy, display timing, present timing", under Cited Findings | link 10; adds to D7.29 (what Android 17 would bring), no reason to update (C10.1); quote read in the platform fact-check, pv-17 (page read 1 Dec 2026) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

- Platform note, Q5c Cited Findings: the NDK's FIXED_SOURCE text reads "content with an inherently fixed frame rate, e.g. a video", not the note's "should be used for video content" (a paraphrase; the platform fact-check, pv-15). No staged figure changes.
