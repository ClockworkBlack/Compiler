# research/memory-maps, link 3: the map-limit probe on two Linux test machines

> **Slice:** `research-memory-maps-link3-01` · **Prefix:** `NG` · **Sections:** 1 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 2 of 2 data lines (marked `src` or `repo`)

The probe the kit gives the owner for the Fold 7's map limit, f7-maplimit, finds a raised limit exactly, not only the default: on two Linux x86-64 machines it read 65,530 and, with the limit set to 70,001, 70,001, and 40 repeated runs all gave 65,530. Its Android build, the one the owner downloads, targets Android 29 and was built with NDK r30. That the probe refuses at the limit and allows one more new map on both machines is already staged (YPD2), as is the Android artifact's name (YPD14). The facts belong to link 10 (the phone as a platform), not link 3.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| Test machines [other] | [memory-maps/sources](../../research/memory-maps/sources.md), "Test machines [other]" | NGD1, NGD2; the refusal at the limit and the artifact's name are staged as YPD2 and YPD14 | — |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| NGD1 | f7-maplimit on two Linux x86-64 machines, 3 Dec 2026 (the repository's cloud test VM, kernel 6.18; GitHub's runner, kernel 7.0, run 47126711369): with `vm.max_map_count` 65,530 it printed `limit=65530`, with 70,001 `limit=70001`, so it measures the limit rather than assuming the default; on the VM 40 runs at 65,530 all gave 65530, and `--max 5000` stopped at the cap with `limit=at_least_5000` (result files read 5 Dec 2026). | [other] | repo | [memory-maps/sources](../../research/memory-maps/sources.md), "Test machines [other]" | link 10; adds to YPD2 and YPD14 (staged): a Fold 7 limit other than 65,530 would show (YPD7) |
| NGD2 | The Android build of f7-maplimit from the Kit tests workflow (run 47126711369, 3 Dec 2026) is an ARM aarch64 PIE "for Android 29, built by NDK r30 (16248370)", uploaded as `f7-maplimit-android-arm64`, 5,039 bytes zipped, kept by GitHub until 3 Mar 2027 (`results/2026-12-03-maplimit-github-runner.txt`). | [doc] | repo | [memory-maps/sources](../../research/memory-maps/sources.md), "Test machines [other]" | link 10; adds to YPD14 (staged); NDK r30 is the release D10.53 names |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

None.
