# research/adreno-830, link 11: observability nodes, power points, the wrapper's variables and DXVK 3's cache path

> **Slice:** `research-adreno-830-link11` · **Prefix:** `XO` · **Sections:** 15 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 2 data lines (as staged: 2 of 16)

Most of the Adreno 830 report's summaries, grades and corrections are already in links 10–12; what is new here is a set of same-chip power points (Honkai Impact 3 about 60 fps at 6.2 W, Wuthering Waves 58.4 fps at 5.3 W on Qualcomm's reference phone), the Galaxy S25's KGSL node values, the GameNative wrapper's BCn and placed-memory variables with their defaults, and, read in DXVK's pinned source, where DXVK 3.x keeps its shader cache when `DXVK_SHADER_CACHE_PATH` is unset (the note's open question 8): `%LOCALAPPDATA%\dxvk` under Wine, one `.dxvk.lut` and `.dxvk.bin` pair per executable path. No section is contradicted by its source; the power note's own corrected statements (statement 25, the perf-mode bit) are staged in slices `research-adreno-830-link10` and `-link5`.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| The five things that matter most | [research/adreno-830/README](../../research/adreno-830/README.md), "The five things that matter most" | nothing new: the driver build, the probe on Turnip, V30's three differences, the "Found no drivers" check and the adb gap are held | D11.14, D8.27, D12.9, D12.19, D15.20, D16.23, D11.12, D11.10 |
| 10.4 Measuring | [research/adreno-830/README](../../research/adreno-830/README.md), section 10.4 | XOD1; the Wild Life Extreme row is staged in slice `research-adreno-830-link5` (XMD1) | D11.11, D18.29, D10.34, D11.6 |
| 11. How this was checked | [research/adreno-830/README](../../research/adreno-830/README.md), section 11 | nothing new: the study's method and verdict counts, no fact about the phone | — |
| Grades | [research/adreno-830/notes/README](../../research/adreno-830/notes/README.md), "Grades" | nothing new: the grade-to-label table is the chain's own label set | — |
| Inferences | [research/adreno-830/notes/custom-drivers](../../research/adreno-830/notes/custom-drivers.md), "Q5. How loading works on Android 16 / One UI 8.0" | XOD16 | D11.47, D12.4 |
| Power and efficiency table | [research/adreno-830/notes/performance-power-observability](../../research/adreno-830/notes/performance-power-observability.md), "Power and efficiency table" | XOD2, XOD3 | D11.41, D5.9 |
| Observability table | [research/adreno-830/notes/performance-power-observability](../../research/adreno-830/notes/performance-power-observability.md), "Observability table" | XOD6, XOD7 | D10.28, D10.30, D10.31, D11.10, D11.11, D11.42, B11.1 |
| Inferences | [research/adreno-830/notes/silicon-architecture](../../research/adreno-830/notes/silicon-architecture.md), "Inferences" | nothing new: the chip ID, the FC_AC bin and 0x5143 are held; the 831 chip ID is staged in slice `research-link13` (XAD5) | D11.46, L11.26, D11.47 |
| Gaps | [research/adreno-830/notes/silicon-architecture](../../research/adreno-830/notes/silicon-architecture.md), "Gaps" | XOD15 | D11.46 |
| Open questions | [research/adreno-830/notes/silicon-architecture](../../research/adreno-830/notes/silicon-architecture.md), "Open questions" | XOO1, XOO2 | D11.46, D12.73, D12.9, D12.19, D11.39, O11.10 |
| WRAPPER_ variables | [research/adreno-830/notes/translation-layers](../../research/adreno-830/notes/translation-layers.md), "WRAPPER_ variables" | XOD8, XOD9, XOD10, XOD11 | D17.1, D17.8, D17.10, D17.16, D16.14, D14.15 |
| OpenGL games (not GTA V) | [research/adreno-830/notes/translation-layers](../../research/adreno-830/notes/translation-layers.md), "OpenGL games (not GTA V)" | XOD12, XOD13 | — |
| Open questions | [research/adreno-830/notes/translation-layers](../../research/adreno-830/notes/translation-layers.md), "Open questions" | XOD14 (answers question 8) | D16.23, D14.19, D16.16, O12.2 |
| 2. UBWC 6 (this note) against UBWC 5.0 (silicon-architecture.md) | [research/adreno-830/notes/verification/custom-drivers.verify](../../research/adreno-830/notes/verification/custom-drivers.verify.md), section 2 | nothing new: UBWC 5 on the 830 is held | D11.39, D11.35 |
| Corrected statements for the final report | [research/adreno-830/notes/verification/performance-power-observability.verify](../../research/adreno-830/notes/verification/performance-power-observability.verify.md), "Corrected statements for the final report" | XOD1, XOD2, XOD4, XOD5, XOD7 | D11.40, D11.45, D11.41, D11.9, D11.10, D11.8, D10.31, D10.33 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| XOD12 | GameNative's OpenGL defaults use Zink with `ZINK_DESCRIPTORS=lazy`, `ZINK_DEBUG=compact` and `mesa_glthread=true`; under Gamescope, Edit container › Graphics › OpenGL Driver picks Zink or Kopper. | [doc] | report | [research/adreno-830/notes/translation-layers](../../research/adreno-830/notes/translation-layers.md), "OpenGL games (not GTA V)" | link 17; OpenGL games only |
| XOD13 | Per GameNative's own text, Kopper lets the frame limiter and frame generation reach OpenGL games. | [vendor] | report | [research/adreno-830/notes/translation-layers](../../research/adreno-830/notes/translation-layers.md), "OpenGL games (not GTA V)" | link 16; with Zink, a GL game's cap may not apply |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| XOL2 | DXVK 3.x's own shader cache sits in the prefix under the executable's hashed path, so a DXVK 3.x A/B on GTA V must keep the game's folder fixed and discard each version's first run, as D14.19 already asks. | XOD14, D14.19 | link 14 |
| XOL3 | Same-chip games at about 60 fps draw 5.3–6.2 W, against the Fold 7's estimated 3–4 W sustained, so a 30 cap (about 3.3–4.1 W by the reference-phone figures) is the only frame rate near the budget for long sessions [inferred]. | XOD2, D5.9 | link 5 |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| XOO1 | The real FP32 and FP16 throughput of the Fold 7's GPU at 1,200 MHz on a cool phone | vkpeak or clpeak once, cool, unplugged | A Vulkan or OpenCL benchmark app on the phone | The 1,536-lane question (XOD15) and any throughput-based estimate |
| XOO2 | The Fold 7's memory part and speed grade (LPDDR5X-9600 or -10667) | A teardown or the phone's own memory properties | A source not yet found | The memory-bandwidth side of D11.6's votes |

## Corrections found

None.
