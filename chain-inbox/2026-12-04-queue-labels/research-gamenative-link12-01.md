# research/gamenative, link 12: the drivers' source list

> **Slice:** `research-gamenative-link12-01` · **Prefix:** `NE` · **Sections:** 1 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 2 of 3 data lines (marked `src` or `repo`)

Most important: Banners-Turnip's A8xx variant already carried whitebelyash's mesa-tu8 commits in June 2026; its README at tag `v26.2.0-20260611-r7` describes an "Experimental" A8xx build of Mesa main plus a 9-commit patch from mesa-tu8 with the A830 GPU configs, and reads the same at `v26.3.0-20260916`, so the "gen8 stack" the section ties to that September tag is not visible in the README (only in release notes this container cannot open). StevenMXZ's v40 README adds the build's NDK (r29) and KGSL. The rest is held or staged: v40 (D12.29), v886.6 and v891.17 (YJD2), Banners' daily builds (D12.24), the A830 sysmem tip (D12.35), `tu_v32` and WinNative's 800.72 (YJD3, YJD2), Mesa's own A830 properties (staged ZJD4, WTD8).

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| Drivers | [gamenative/sources](../../research/gamenative/sources.md), "Drivers" | NED1, NED2, NED3; the rest held or staged (YJD2, YJD3, ZJD4, KED5, XPD19) | D12.24, D12.26, D12.28, D12.29, D12.35, D12.63 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| NED1 | Banners-Turnip's README at tag `v26.2.0-20260611-r7` (and the same text at `v26.3.0-20260916`) lists an "A8xx — Experimental" variant for the A810, A825, A829 and A830: Mesa main plus `tu8_kgsl_26.patch`, "9 commits from whitebelyash/mesa-tu8" (UBWC gralloc detection, a `disable_gmem` GPU property, A8xx magic registers, A810/A825/A829/A830 GPU configs, gmem cache fixes), and two scripts that re-add those hunks if Mesa main drifts; "Use at your own risk" (raw README of The412Banner/Banners-Turnip at both tags, read 5 Dec 2026). | [doc] | src | [gamenative/sources](../../research/gamenative/sources.md), "Drivers" | link 12; adds a June 2026 date to D12.26 (Banners' A8xx driver is whitebelyash's work) |
| NED2 | Per the section's source list, Banners-Turnip's release `v26.3.0-20260916` (16 Sep 2026) is the one with "the gen8 stack", and `v26.3.0-20260809-r3` the one whose notes give the A830 `TU_DEBUG=sysmem` tip; both come from release-note mirrors this container cannot open, and the README at the September tag does not show the change (NED1). | [report] | report | [gamenative/sources](../../research/gamenative/sources.md), "Drivers" | link 12; adds a date to D12.26 and D12.64 (the gen8 stack); the sysmem tip is D12.35 |
| NED3 | StevenMXZ/Adreno-Tools-Drivers' README at tag `v40` says: "One AdrenoTools package for A6xx, A7xx and A8xx, built with NDK r29 and KGSL", built by `build_turnip.sh` or the Actions job "Build Turnip Unified Android" (raw README read 5 Dec 2026). | [doc] | src | [gamenative/sources](../../research/gamenative/sources.md), "Drivers" | link 12; adds the NDK and kernel back end to D12.29 and YJD2 (staged) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

- The section dates StevenMXZ's tag `v39` by "the commit of 30 Sep 2026"; D12.28 gives Turnip Gen8 V39 as 7 Nov 2026 (base `2648b205`), and gamenative/03's own table was corrected to 7 Nov on 3 Dec. The source list was not: either the tag points at an older commit than the release, or 30 Sep is wrong; D12.28 is the newer reading.
