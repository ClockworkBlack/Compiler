# research/fps, link 14: DXVK's memory values in GameNative, and the DXVK and VKD3D versions

> **Slice:** `research-fps-link14` · **Prefix:** `YC` · **Sections:** 2 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 0 data lines (as staged: 3 of 5)

> **Folded into the chain on 6 Dec 2026:** YCD1 is chain D17.66; YCD2 is chain D14.163; YCD3 is held by D14.65 and D14.40; YCD4 is held by D14.28 (code line read: M38.5); YCD5 is held by D14.28; YCL1 is held by L14.11, C14.6 and C14.5 (M38.5); section 6 of fps/notes/prior-gtav is cited from M38.5. Chain link 38 (`chain/38-q-dxvk-a.md`).

The chain already holds the corrected reading of these sections (no container field reaches DXVK, D17.16; the `dxgi` pair changes only what games are told, D14.13; ARM64X builds, D14.29, D2.34). New: why GameNative's own value never takes effect (DXVK splits `DXVK_CONFIG` on `;` only, read in source, and GameNative's fix PR #2170 is still open), DXVK 3.2's date, and that its present-timing pacing needs `VK_EXT_present_timing` with `presentId2`, which this phone's Android 16 driver does not offer. FPS 06 calls the `dxgi` pair "the DXVK memory budget"; in DXVK's own words it is the memory reported to the game, "not a hard cap".

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 4.1 The DXVK memory budget | [fps/06](../../research/fps/06-memory-and-platform-stability.md), section 4.1 | YCD1, YCD2 | D17.16, D14.13, D14.14, D14.43, S14.4, S17.23, D14.32 |
| 6. DXVK, VKD3D-Proton and presentation | [fps/notes/prior-gtav](../../research/fps/notes/prior-gtav.md), section 6 | YCD3, YCD4, YCD5, YCL1 | D14.29, D2.33, D2.34, D14.42, D15.37, D8.12, D7.29 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

None.

## Corrections found

- `research/fps/06-memory-and-platform-stability.md`, section 4.1, names `dxgi.maxDeviceMemory` and `dxgi.maxSharedMemory` "the DXVK memory budget" and says DXVK calls "the budget" not a hard cap. DXVK's `dxvk.conf` (at `736e80b`) describes them as the "maximum amount of device memory and shared system memory reported to the application … not a hard cap and applications can choose to ignore it"; DXVK's own budget is `dxvk.maxMemoryBudget`, a debug option. Chain D14.13 and D14.14 already state this correctly; the report's wording is older.
