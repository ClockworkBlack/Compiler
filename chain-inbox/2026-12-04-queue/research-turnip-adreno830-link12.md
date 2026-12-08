# research/turnip-adreno830, link 12: the A830 in Mesa, Mesa's open A830 issues, Termux, and the probe's driver checks

> **Slice:** `research-turnip-adreno830-link12` · **Prefix:** `YV` · **Sections:** 12 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 1 of 5 data lines (as staged: 8 of 16)

Link 12 already holds almost all of the Turnip track's driver facts; what these sections add is Mesa's open and newly fixed A830 and A840 issues, the A830's entry in Mesa's device table, the Termux path, and one finding for O12.5: in Mesa's code a runtime option set in `TU_DEBUG` can never be changed through `TU_DEBUG_FILE`, so GameNative's forced `nolrz` cannot be switched off mid-run that way. One correction: the track's README says v1.4.2-prerelease was tagged at `645da3f`, where link 12 and 13 (newer) put the published prerelease at `f674209`.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| In short | [turnip-adreno830/02](../../research/turnip-adreno830/02-the-fold-7-as-a-turnip-target.md), "In short" | YVD1, YVD2 | D12.2, D12.3, D12.38, D12.40, D12.41, D12.56, D11.36, D11.37 |
| In short | [turnip-adreno830/03](../../research/turnip-adreno830/03-community-builds.md), "In short" | nothing new: every bullet is a chain line | D12.11, D12.24, D12.25, D12.26, D12.29, D12.31, D12.39, D17.6, D12.74 |
| 6. Which build to try, for what | [turnip-adreno830/03](../../research/turnip-adreno830/03-community-builds.md), section 6 | nothing new: the picks and the three "not for the Fold 7" builds are chain lines | C12.3, D12.25, D12.26, D12.32, D12.33, L3.15, C19.1 |
| In short | [turnip-adreno830/04](../../research/turnip-adreno830/04-what-to-use-in-each-app.md), "In short" | nothing new: the per-app table is C12.2; its Termux row is staged from section 5 | C12.2, C12.3, L3.15, C19.3 |
| 5. Termux and Linux builds (report 03's Linux path) | [turnip-adreno830/04](../../research/turnip-adreno830/04-what-to-use-in-each-app.md), section 5 | YVD3, YVD4, YVD5 | D12.30 |
| 6. Other apps, for reference | [turnip-adreno830/04](../../research/turnip-adreno830/04-what-to-use-in-each-app.md), section 6 | YVD6 | D12.3 |
| In short | [turnip-adreno830/05](../../research/turnip-adreno830/05-known-issues-and-measurements.md), "In short" | nothing new beyond section 1: the closed fixes and the unmeasured items are chain lines | D12.11, D12.17, D12.53, D12.67 |
| 1. A830 issues in Mesa's tracker | [turnip-adreno830/05](../../research/turnip-adreno830/05-known-issues-and-measurements.md), section 1 | YVD7, YVD8, YVD9, YVD10, YVD11, YVD12 | D12.11, D12.17, D12.38, D12.40, D12.67 |
| 1. Probe each driver first (2 minutes each, no game needed) | [turnip-adreno830/06](../../research/turnip-adreno830/06-test-plan.md), section 1 | YVD13, YVD14 | O12.1, D12.18, D12.56, D12.72, D12.73, D12.74, D8.27 |
| 3. What would change the default | [turnip-adreno830/06](../../research/turnip-adreno830/06-test-plan.md), section 3 | nothing new: the switch rule is C12.3 and O12.2's B2 arm | C12.3, O12.2 |
| 4. Smaller checks worth one run each | [turnip-adreno830/06](../../research/turnip-adreno830/06-test-plan.md), section 4 | YVD15, YVL1 | D12.73, D12.42, O12.5, O12.6 |
| What this changes in earlier reports | [turnip-adreno830/README](../../research/turnip-adreno830/README.md), "What this changes in earlier reports" | YVD16 | D12.41, D12.68, D12.7, D13.50 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| YVD2 | Samsung's SM8750 kernel source lists for the A830 sparse "virtual buffers" and GPU preemption beside the 12 MiB GMEM, the ray-tracing fuse and the AQE, as the track reads it. | [doc] | report | [turnip-adreno830/02](../../research/turnip-adreno830/02-the-fold-7-as-a-turnip-target.md), "In short" | link 12; adds to D11.36, D12.16 (kernel features Turnip can use); the virtual buffers are what Turnip's tiled resources rest on (D15.8, D8.27) |
| YVD3 | For Termux and Linux containers the track names lfdevs' mesa-for-android-container 27.0.0-devel-20261129 (or the matching Termux packages), with A830 support for OpenGL, OpenGL ES and Vulkan, started with `MESA_LOADER_DRIVER_OVERRIDE=kgsl`; lfdevs: "for Adreno 7XX and 8XX GPUs, installing the unpatched Turnip driver should no longer be necessary". | [doc] | report | [turnip-adreno830/04](../../research/turnip-adreno830/04-what-to-use-in-each-app.md), section 5 | link 12; adds to D12.30; the only driver path for report 03's Linux route, not adrenotools |
| YVD4 | lfdevs' builds since 25 Oct 2026 turn on a present-wait fence for X11 by default (against tearing); `MESA_DRI3_DISABLE_PRESENT_WAIT_FENCE=1` trades it for speed. The variable is not in Mesa main (d6cc2dc: no match under `src/`), nor is the 29 Nov build's "tu/kgsl, wsi/x11: wait for rendering before presenting in every mode" in main's log since 1 Nov, so both are lfdevs' own patches. | [doc] | src | [turnip-adreno830/04](../../research/turnip-adreno830/04-what-to-use-in-each-app.md), section 5 | link 12; adds to D12.30: a Termux-only pacing switch, absent from every adrenotools Turnip built from plain Mesa main |
| YVD5 | Report 03 recorded severe Vulkan artefacts on an A830 under Termux-X11 in November; whether lfdevs' 29 Nov wait-before-present change clears them is unconfirmed on any A830. A REDMI K80 Pro (A830) in PRoot scored glmark2 2,211 and vkmark 1,153. | [8E] (REDMI K80 Pro); the fix [lead] | report | [turnip-adreno830/04](../../research/turnip-adreno830/04-what-to-use-in-each-app.md), section 5 | link 12; the only Termux figure on the Fold 7's chip; no Fold 7 reading |
| YVD6 | Eden and other emulators with a "GPU driver manager" take the same adrenotools zips; Eden's loader needs KGSL, which the Fold 7 has. Winlator forks ship their own Turnip, unused in this repository. | [doc] | report | [turnip-adreno830/04](../../research/turnip-adreno830/04-what-to-use-in-each-app.md), section 6 | link 12; adds to D12.2 (one zip format across apps) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

- `research/turnip-adreno830/README.md`, "What this changes in earlier reports", first row: says GameNative's v1.4.2-prerelease was "tagged 2 Dec 2026 at `645da3f`". GameNative's release and Actions runs (D13.50, read 3 Dec) show that run was cancelled and the published prerelease was built on 3 Dec from `f674209` (D12.68). Staged as YVD16 against D12.68 and D13.50.
