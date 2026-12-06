# research/fps, link 14: DXVK's memory values in GameNative, and the DXVK and VKD3D versions

> **Slice:** `research-fps-link14` · **Prefix:** `YC` · **Sections:** 2 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 3 of 5 data lines

> **Folded into the chain on 6 Dec 2026:** YCD1 is chain D38.76; YCD2 is chain D38.77; YCD3 is held by D22.35 and D14.40; YCD4 is held by D14.28 (code line read: M38.5); YCD5 is held by D14.28; YCL1 is held by L14.11, C14.6 and C14.5 (M38.5); section 6 of fps/notes/prior-gtav is cited from M38.5. Chain link 38 (`chain/38-q-dxvk-a.md`).

The chain already holds the corrected reading of these sections (no container field reaches DXVK, D17.16; the `dxgi` pair changes only what games are told, D14.13; ARM64X builds, D14.29, D2.34). New: why GameNative's own value never takes effect (DXVK splits `DXVK_CONFIG` on `;` only, read in source, and GameNative's fix PR #2170 is still open), DXVK 3.2's date, and that its present-timing pacing needs `VK_EXT_present_timing` with `presentId2`, which this phone's Android 16 driver does not offer. FPS 06 calls the `dxgi` pair "the DXVK memory budget"; in DXVK's own words it is the memory reported to the game, "not a hard cap".

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 4.1 The DXVK memory budget | [fps/06](../../research/fps/06-memory-and-platform-stability.md), section 4.1 | YCD1, YCD2 | D17.16, D14.13, D14.14, D14.43, S14.4, S17.23, D14.32 |
| 6. DXVK, VKD3D-Proton and presentation | [fps/notes/prior-gtav](../../research/fps/notes/prior-gtav.md), section 6 | YCD3, YCD4, YCD5, YCL1 | D14.29, D2.33, D2.34, D14.42, D15.37, D8.12, D7.29 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| YCD1 | GameNative writes its own DXVK memory value into `DXVK_CONFIG` with a leading quote and line breaks, while DXVK reads that variable by splitting it on `;` only (upstream DXVK at `736e80b`, `src/util/config/config.cpp`: `str::split(confLine, ";")`, after logging `Found config env:`), so GameNative's value is not parsed as an option; GameNative's fix, PR #2170, has been open since 17 Oct 2026. Only a typed `DXVK_CONFIG` line reaches DXVK. | [doc] | src | [fps/06](../../research/fps/06-memory-and-platform-stability.md), section 4.1; DXVK at `736e80b`, `src/util/config/config.cpp` | link 14; the mechanism behind D17.16 and S17.23 ("GameNative's unreadable value"); DXVK side read upstream, not in GameNative's DXVK builds |
| YCD2 | The one Adreno set-up on record for GTA V's DXVK memory (AYN Thor, Adreno 740, Turnip) lists a device-memory value of 2,048. | [other] (AYN Thor) | report | [fps/06](../../research/fps/06-memory-and-platform-stability.md), section 4.1 | link 14; the basis of S14.4's first value; nothing measured on an Adreno 830 |
| YCD3 | DXVK 3.2 is tagged at `1011dd97` (26 Nov 2026); GameNative offers DXVK only up to 3.1.1 and the gplasync 2.4.1 default, so 3.2 cannot be picked in the app. | [doc] | src | [fps/notes/prior-gtav](../../research/fps/notes/prior-gtav.md), section 6, row prior-gtav-54; DXVK clone, `git log -1 v3.2` | link 14; adds the date to C14.1 (one version per session) |
| YCD4 | DXVK's presenter (main at `736e80b`, the v3.2 line) uses present timing only when the surface reports `presentTimingSupported` (`VK_EXT_present_timing`) and `presentId2Supported`, then picks a present stage it can query (`src/dxvk/dxvk_presenter.cpp`, lines 829–855); otherwise it presents as before. | [doc] | src | [fps/notes/prior-gtav](../../research/fps/notes/prior-gtav.md), section 6, row prior-gtav-56; DXVK at `736e80b`, `src/dxvk/dxvk_presenter.cpp` | link 14; with D7.29 (present timing comes with Android 17's API 37): no DXVK 3.2 pacing on this phone's Android 16 driver |
| YCD5 | The earlier reports' claim that DXVK 3.2's present-timing pacing gives no gain for GTA V's VSync-off set-up, since it needs VSync plus Gamescope's WSI or Wayland. | [doc] | report | [fps/notes/prior-gtav](../../research/fps/notes/prior-gtav.md), section 6, row prior-gtav-56 | link 14; consistent with YCD4; the Gamescope condition is not read in source |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| YCL1 | DXVK 3.2 brings GTA V nothing on this phone today: GameNative cannot select it, and its present-timing path needs an extension the Android 16 driver lacks; frame pacing stays with GameNative's limiter (C14.5). | YCD3, YCD4, D7.29, C14.5 | link 14 |

## Open items

None.

## Corrections found

- `research/fps/06-memory-and-platform-stability.md`, section 4.1, names `dxgi.maxDeviceMemory` and `dxgi.maxSharedMemory` "the DXVK memory budget" and says DXVK calls "the budget" not a hard cap. DXVK's `dxvk.conf` (at `736e80b`) describes them as the "maximum amount of device memory and shared system memory reported to the application … not a hard cap and applications can choose to ignore it"; DXVK's own budget is `dxvk.maxMemoryBudget`, a debug option. Chain D14.13 and D14.14 already state this correctly; the report's wording is older.
