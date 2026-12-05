# research/objects, link 12: Turnip's own faults in Ocarina, and loading a custom driver in Banana Native

> **Slice:** `research-objects-link12` · **Prefix:** `KX` · **Sections:** 2 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 4 of 4 data lines (marked `src` or `repo`)

The most important finding for any Turnip A/B in Banana Native: a custom driver can fail to load without a word from adrenotools, and the run then uses the phone's own driver while the log still says `custom`; on an AYN Odin 3 on Android 15, Qualcomm 891.14 silently ran the system driver until a hook fix of 11 Nov 2026, and the host now prints `[RED] custom GPU driver … did not take` when the library is not mapped (KXD4). The one literal "gold" report (#285) came from a Galaxy S24 Ultra (Adreno 750) on Banners Turnip v27.0.0-20261113-r4, whose log shows Background pipelines held to one compile at a time by memory, 386–390 draws skipped waiting and a longest wait of 4.3 s (KXD2, KXD3). Section 5 of objects/03 is otherwise held: the driver pick (D18.12), Turnip's 20 % gap (L3.15), Castle Town on Turnip (TPD3), the compile slots (TKD1, with a difference noted under Corrections).

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 3.7 Turnip only: white screen and green glow (V39), gold surfaces (#285) | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 3.7 | KXD1, KXD2, KXD3 | D6.6 |
| 5. Driver: System first, Turnip only as a test | [objects/03](../../research/objects/03-settings-profile.md), section 5 | KXD4; the rest is held or staged: D18.12, L3.15, TPD3 (Castle Town 8.4 against 18.8 fps), TKD1 and KRD5 (compile slots, Turnip one), KPD12 to KPD14 (the lightmap layer) | D18.12, L3.15, D6.16 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| KXD1 | Banana's Ocarina game note (entry of 16 Nov 2026, at `f885e9e7`; device not named): on Turnip V39 only, the whole screen is white for about 40 s after loading at the Castle Town gate, then fades, and Link and some stalls glow green for a while, with or without the Speedhack, while graphics pipelines grow from 405 to 607 and Background pipelines skip each draw until its pipeline is made; the system driver does not show it; not fixed | [doc] | src | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 3.7 | link 12; adds to D6.30 |
| KXD2 | Banana issue #285 (14 Nov 2026, closed into the crash tracker #409): a Galaxy S24 Ultra SM-S928U (Snapdragon 8 Gen 3, Adreno 750, 12 GB, Android 17) crashed at the title on its system driver; on Banners Turnip v27.0.0-20261113-r4 the game ran but "shaders will turn gold"; the folder adds an r3 build (20261114) turning the floor gold or yellow once | [other] (Galaxy S24 Ultra, Adreno 750) | src | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 3.7 | link 12; adds to D6.6 |
| KXD3 | #285's attached Turnip log (Mesa 27.0.0-devel `26a390213a`, driver ID 18, Adreno 750): background compiles 1 at once (by memory), 386 draws skipped waiting by frame 4,500 and 390 by frame 4,800, longest wait from the miss 4,262 ms, and about 3,008 MiB of the game's memory in file-backed pools (RAM saver) | [other] (Galaxy S24 Ultra, Adreno 750) | src | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 3.7 | link 6; adds to D6.30, D6.16 (rank 1: a skipped draw shows the sky) |
| KXD4 | Banana's `rendering.md` at `f885e9e7`, "A Qualcomm custom driver silently falls back on Android 15": on an AYN Odin 3 (Adreno 830, Android 15) a selected Qualcomm 891.14 ran the system driver (Vulkan 1.3.284, `0x80320048`) while the log named the custom one, because a Binder annotation stub was not visible in the vendor driver's linker namespace; after the fix (11 Nov 2026) the same driver loads as Vulkan 1.3.351, `0x8037b00e`, and neither lists `VK_EXT_mesh_shader`. The host now checks that the custom driver's library is mapped and otherwise logs `[RED] custom GPU driver <name> did not take`; on an AYN Thor Max (Android 13) Qualcomm 842.8, 849 and 891.7 still fall back (open) | [8E] (AYN Odin 3) | src | [objects/03](../../research/objects/03-settings-profile.md), section 5 | link 12; adds to D12.1, D18.18 |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| KXL1 | Any Turnip or custom-driver arm in Banana Native on this phone is valid only if its log shows the custom driver's own version and driver ID (18 for Turnip) and no `did not take` line; a run that fell back measures the system driver twice | KXD4, D18.18 | link 12 (C12.1) |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

- objects/03, section 5 says four background compiles "need about 3.5 GiB free"; v0.3.54's gate, read at its source (TKD1), admits the fourth only from 5,632 MiB available, and three from 5,120. Nothing staged for the 3.5 GiB.
