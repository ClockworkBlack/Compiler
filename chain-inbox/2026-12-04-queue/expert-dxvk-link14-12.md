# expert/dxvk, link 14: reading DXVK 2.4.1 against the pin, the gplasync fork, and upstream's change recipes

> **Slice:** `expert-dxvk-link14-12` · **Prefix:** `VP` · **Sections:** 20 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 1 data lines (as staged: 12 of 15)
>
> **Folded into the chain on 5 Dec 2026:** VPD1 is chain D14.67 (the commit counts of dxbc-spirv were not re-read and are left out), VPD2 D14.68, VPD3 D14.69, VPD4 D14.70 (the count of 90 keys is left out: a count here found a different number), VPD5 D14.71, VPD6 D14.72, VPD7 D14.73, VPD8 D14.74, VPD9 D14.75, VPD11 D14.76, VPD12 D12.335, VPD13 D14.77 (the claim of a device-creation failure was not found in the commits or the code, so only the commits, the release and the code's own comment are folded), VPD14 D14.78 and VPD15 D14.79. VPL1 is L14.28, VPL2 L14.29, VPL3 L14.30 (its `DXVK_SHADER_CACHE=0` alternative is dropped, as 2.4.1 does not read it) and VPO1 is O14.14. Not folded: VPD10 (the profile patterns' regex mode; D14.30 already holds that GTA5.exe matches and Enhanced's executable has none). The sections "Invariants", "Pitfalls", "In flux at the pin", "Terms", "Not covered" (its open item is O14.14) and dxvk/12 sections 2, 4 and 5 are cited from M22.4.

These sections say what of today's DXVK does not hold for GameNative's 2.4.1-gplasync, what the gplasync fork adds, and how upstream lands options, profiles, feature uses and driver workarounds. The finding that matters most for runs: DXVK 2.4.1 reads none of `dxvk.maxFrameRate`, `dxvk.tilerMode` or `dxvk.maxMemoryBudget`, and an unknown key is ignored silently, so a DXVK_CONFIG must use keys the running version reads (`dxgi.maxFrameRate` works in both). Second: DXVK's shader cache is discarded only when the version string changes, so two different builds of one version (O14.8's ARM64EC and x86-64 3.1.1) share a cache. The section on the owner's notes repeats that GameNative's DXVK frame-rate field sets `DXVK_FRAME_RATE`, which the chain's D17.42 overturned.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 8. The shader compiler's own history | [expert/dxvk/11](../../expert/dxvk/11-bleeding-edge-2026.md), section 8 | VPD1 | D14.20 |
| 10. Reading this folder for an older DXVK | [expert/dxvk/11](../../expert/dxvk/11-bleeding-edge-2026.md), section 10 | VPD2 | D14.22 |
| Per area | [expert/dxvk/11](../../expert/dxvk/11-bleeding-edge-2026.md), "Per area" | VPD3, VPD4 | D14.19, D14.21 |
| Two settings the owner's notes use, read against 2.4.1 | [expert/dxvk/11](../../expert/dxvk/11-bleeding-edge-2026.md), "Two settings the owner's notes use, read against 2.4.1" | VPD5 | D14.13, D14.14, D17.42, L14.13 |
| The gplasync fork [web] | [expert/dxvk/11](../../expert/dxvk/11-bleeding-edge-2026.md), "The gplasync fork [web]" | VPD6 | D17.19, D14.19 |
| Invariants | [expert/dxvk/11](../../expert/dxvk/11-bleeding-edge-2026.md), "Invariants" | nothing new: release placement by `git describe --contains`, silent removed options, tiler mode needing 2.6+; held by D14.21 and staged in sibling slices | D14.21 |
| Pitfalls | [expert/dxvk/11](../../expert/dxvk/11-bleeding-edge-2026.md), "Pitfalls" | nothing new: repeats section 10 (pre-3.0 guides, `DXVK_ASYNC` a fork's variable, `dxgi.maxDeviceMemory` a reported number) and process notes on v2.6.2 being off the main line | D17.19 |
| How to check | [expert/dxvk/11](../../expert/dxvk/11-bleeding-edge-2026.md), "How to check" | VPD7 | D14.32 |
| In flux at the pin | [expert/dxvk/11](../../expert/dxvk/11-bleeding-edge-2026.md), "In flux at the pin" | nothing new: pointers to other files' "In flux" sections; the tiler flag fix `94c9033e` and `AGENTS.md` are staged in a sibling slice | — |
| Terms | [expert/dxvk/11](../../expert/dxvk/11-bleeding-edge-2026.md), "Terms" | nothing new: definitions only | — |
| Not covered | [expert/dxvk/11](../../expert/dxvk/11-bleeding-edge-2026.md), "Not covered" | VPO1 | — |
| 1. The model in one screen | [expert/dxvk/12](../../expert/dxvk/12-recipes-and-pitfalls.md), section 1 | VPD8 | D14.34 |
| 2. Map of the recipes | [expert/dxvk/12](../../expert/dxvk/12-recipes-and-pitfalls.md), section 2 | nothing new: an index of exemplar commits | — |
| 3. Adding a configuration option | [expert/dxvk/12](../../expert/dxvk/12-recipes-and-pitfalls.md), section 3 | VPD9 | D14.19 |
| 4. Adding a per-game profile entry | [expert/dxvk/12](../../expert/dxvk/12-recipes-and-pitfalls.md), section 4 | VPD10 | D14.30 |
| 5. A game workaround in a front end | [expert/dxvk/12](../../expert/dxvk/12-recipes-and-pitfalls.md), section 5 | nothing new: its exemplar `02e2028c` (the fake non-local heap on unified memory, v3.2) is staged in slice `expert-dxvk-link14-11` | D14.13 |
| 6. A mapping or lifetime bug | [expert/dxvk/12](../../expert/dxvk/12-recipes-and-pitfalls.md), section 6 | VPD11 | — |
| 7. Using an optional Vulkan feature | [expert/dxvk/12](../../expert/dxvk/12-recipes-and-pitfalls.md), section 7 | VPD12 | — |
| 8. A driver workaround | [expert/dxvk/12](../../expert/dxvk/12-recipes-and-pitfalls.md), section 8 | VPD13 | D14.4 |
| 9. A shader-compiler fix | [expert/dxvk/12](../../expert/dxvk/12-recipes-and-pitfalls.md), section 9 | VPD14, VPD15 | D14.20 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| VPD10 | Every one of DXVK's 261 profile patterns compiles under libstdc++'s `std::regex` in extended, case-insensitive mode at the pin; the patterns anchor on `\\` and end in `\.exe$`, so `GTA5.exe` in any folder matches and `GTA5_Enhanced.exe` does not. | [doc] | report | [expert/dxvk/12](../../expert/dxvk/12-recipes-and-pitfalls.md), section 4 | link 14; matches D14.30 |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

- **expert/dxvk/11, "Two settings the owner's notes use, read against 2.4.1"** says "The container's DXVK frame-rate field sets `DXVK_FRAME_RATE`" (from report 04). The chain's D17.42 (GameNative 1.4.1 and f674209 read in code) says no screen sets the frame-rate key and GameNative removes `DXVK_FRAME_RATE` before launch (D16.15). The section is older; the chain lines stand.
