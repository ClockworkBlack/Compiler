# research/objects, link 12: Turnip's own faults in Ocarina, and loading a custom driver in Banana Native

> **Slice:** `research-objects-link12` · **Prefix:** `KX` · **Sections:** 2 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 0 data lines (as staged: 4 of 4) (marked `src` or `repo`)

The most important finding for any Turnip A/B in Banana Native: a custom driver can fail to load without a word from adrenotools, and the run then uses the phone's own driver while the log still says `custom`; on an AYN Odin 3 on Android 15, Qualcomm 891.14 silently ran the system driver until a hook fix of 11 Nov 2026, and the host now prints `[RED] custom GPU driver … did not take` when the library is not mapped (KXD4). The one literal "gold" report (#285) came from a Galaxy S24 Ultra (Adreno 750) on Banners Turnip v27.0.0-20261113-r4, whose log shows Background pipelines held to one compile at a time by memory, 386–390 draws skipped waiting and a longest wait of 4.3 s (KXD2, KXD3). Section 5 of objects/03 is otherwise held: the driver pick (D18.12), Turnip's 20 % gap (L3.15), Castle Town on Turnip (TPD3), the compile slots (TKD1, with a difference noted under Corrections).

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 3.7 Turnip only: white screen and green glow (V39), gold surfaces (#285) | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 3.7 | KXD1, KXD2, KXD3 | D6.6 |
| 5. Driver: System first, Turnip only as a test | [objects/03](../../research/objects/03-settings-profile.md), section 5 | KXD4; the rest is held or staged: D18.12, L3.15, TPD3 (Castle Town 8.4 against 18.8 fps), TKD1 and KRD5 (compile slots, Turnip one), KPD12 to KPD14 (the lightmap layer) | D18.12, L3.15, D6.16 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

- objects/03, section 5 says four background compiles "need about 3.5 GiB free"; v0.3.54's gate, read at its source (TKD1), admits the fourth only from 5,632 MiB available, and three from 5,120. Nothing staged for the 3.5 GiB.
