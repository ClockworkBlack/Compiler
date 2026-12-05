# research/gamenative, link 12: Samsung-only driver rules that do not reach the Fold 7

> **Slice:** `research-gamenative-link12` · **Prefix:** `YK` · **Sections:** 1 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 1 of 2 data lines
>
> **Folded into the chain on 5 Dec 2026:** YKD1 and YKD2 are chain D22.27.

The chain already holds that the UBWC flag hint does nothing with Mesa's A830 profile (D12.41) and that the One UI Turnip builds target the Adreno 740 (D12.27). New: GameNative's known configs carry the hint between Samsung phones (#2379), so a config shared from a Galaxy S23 can put it on the Fold 7, harmlessly; and the source read confirms where Mesa sets it.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 5. Samsung-only rules that do not reach the Fold 7 | [gamenative/02](../../research/gamenative/02-what-gamenative-sets-on-a-fold-7.md), section 5 | YKD1, YKD2 | D12.41, D12.27, D17.9, D1.24 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| YKD1 | GameNative adds `FD_DEV_FEATURES=enable_tp_ubwc_flag_hint=1` by itself only on Samsung phones with an Adreno 740 (Galaxy S23 family); a known config shared from a Samsung phone keeps the hint on other Samsung phones, the Fold 7 included, and drops it on other brands (#2379). | [doc] | report | [gamenative/02](../../research/gamenative/02-what-gamenative-sets-on-a-fold-7.md), section 5 | link 17; a config applied by Auto-apply known config (D17.29) can add the hint; by D12.41 it does nothing here, but it is a changed variable in a driver A/B |
| YKD2 | In Mesa at `d6cc2dc`, `enable_tp_ubwc_flag_hint` is a per-GPU property (`src/freedreno/common/freedreno_devices.py`): true in the `a7xx_gen1` base (line 828), false in the `a7xx_gen2` base (line 841, "Most devices with a740 have blob v6xx which doesn't have this hint set"), and turned back on for two gen2 entries, the Adreno 735 group and FD740v3 (lines 1192 and 1338); no A8xx entry sets it. It is read in `src/freedreno/vulkan/tu_cmd_buffer.cc` line 2271. GameNative's driver list also has a "Turnip v26.2.0_R4_OneUI" build from the Adreno 6xx/7xx line, and StevenMXZ keeps its One UI UBWC patch in the Adreno 7xx folder. | [doc] | src | [gamenative/02](../../research/gamenative/02-what-gamenative-sets-on-a-fold-7.md), section 5; Mesa at `d6cc2dc` | link 12; confirms D12.41 in source: the A830's profile leaves the hint at its default (false) |

## Logic

None new.

## Open items

None.

## Corrections found

None.
