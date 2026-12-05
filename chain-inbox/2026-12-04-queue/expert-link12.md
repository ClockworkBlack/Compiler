# expert, link 12: how settings reach each layer, how each project names the Adreno 830, and Turnip's flags in the container

> **Slice:** `expert-link12` · **Prefix:** `QD` · **Sections:** 3 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 0 data lines (as staged: 16 of 17) (src)

Three sections of the expert stack note, each re-read at the pinned Mesa, DXVK, FEX and Dolphin trees. The finding that matters most for the phone: the commit that removed Turnip's `noconform` (`82b868960e`) was authored on 10 April 2026 but committed on 23 September, after the 26.2 branch point, so it first ships in Mesa 26.3 and GameNative's Turnip Gen8 V30 (Mesa main of 25 April) still parses the flag; the expert note's "10 Apr 2026" is the author date. Also new to the chain: Mesa's Android property route builds `debug.mesa.<name>` in a `PROP_NAME_MAX` buffer, and the full precedence of DXVK's config sources.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 4. How a setting reaches each layer | [expert/01](../../expert/01-stack-on-the-fold7.md), section 4 | QDD1–QDD8 | D8.16 (services.exe keeps three FEX variables), D12.42 (debug.mesa.tu.debug may work without root), D14.30 (a user's dxvk.conf beats a profile), D14.32 (the log lines) |
| 6. The GPU, as each project sees it | [expert/01](../../expert/01-stack-on-the-fold7.md), section 6 | QDD9–QDD14 | D11.35 (12 MiB GMEM), D11.47 (vendor 0x5143, device 0x0001), D14.5 (tiler mode for Turnip and Qualcomm), D19.13, D19.14 (Dolphin's Qualcomm table), D19.10 (custom driver needs API 28) |
| 8. Turnip's debug flags in the container | [expert/01](../../expert/01-stack-on-the-fold7.md), section 8 | QDD15–QDD17 | D17.10 (`TU_DEBUG=noconform,nolrz` in the probe), L12.14 (noconform removed in 26.3), L12.10 (GameNative's nolrz on gen8 names), D12.42 (`TU_DEBUG_FILE`) |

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

- `expert/01-stack-on-the-fold7.md`, section 8, dates the `noconform` removal `82b868960e0` "10 Apr 2026". That is the author date; Mesa's history has it committed on 23 Sep 2026, after the 26.2 branch point, so it is in 26.3 and not in a Turnip built from Mesa main of April or May (V30). Staged as QDD15.
