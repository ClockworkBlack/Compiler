# research/adreno-830, link 11: the units of the GMU thermal profile, answered at the source

> **Slice:** `research-adreno-830-link11` · **Prefix:** `MY` · **Sections:** 2 · **Prepared:** 7 Dec 2026, by the lead from the V66 fold agent's read of the Galaxy S25+ kernel source (7 Dec 2026), which answered the staged open items UFO2 and UGO2 · **Checked at the source:** 0 of 0 data lines (as staged: 1 of 1) (marked `src` or `repo`)

The Galaxy S25+ kernel source defines the GMU thermal profile's fields, with their units, in `adreno_gen8_hwsched_hfi.h`, not in the two headers UGO2 named. The sensor limits and margins are tenths of a degree, like `tj_limit`, so `limit_u` 1130 is 113.0 °C; the hysteresis 250 is microseconds between throttle levels. D11.87 already reads `tj_limit` 900 as 90.0 °C; D11.158 says the sensor limits' units were not found.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| Open items | [research-adreno-830-link11-02](../2026-12-04-queue-labels/research-adreno-830-link11-02.md), "Open items" (UFO2) | MYD1 | D11.87, D11.158 |
| Open items | [research-adreno-830-link11-03](../2026-12-04-queue-labels/research-adreno-830-link11-03.md), "Open items" (UGO2) | MYD1 | D11.87, D11.158 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|

## Logic

None.

## Open items

None.

## Corrections found

None.
