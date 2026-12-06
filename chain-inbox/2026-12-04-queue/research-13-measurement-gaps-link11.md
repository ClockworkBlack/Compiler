# research/13-measurement-gaps, link 11: reading the GPU clock and its cap without root

> **Slice:** `research-13-measurement-gaps-link11` · **Prefix:** `XJ` · **Sections:** 2 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 0 data lines (as staged: 6 of 10)

> **Folded into the chain on 6 Dec 2026:** XJD1 is chain D11.67, XJD2 D11.101, XJD3 D10.129, XJD4 D11.102, XJD5 D11.103, XJD9 D11.104, XJD6 D10.169, XJD7 D11.68, XJD8 D10.170, XJD10 D10.171; XJL1 is L10.42 (with the note that D11.107 now has adb reading `max_gpuclk` and `clock_mhz`), XJL2 is L11.42; XJO1 is O11.27. Chain link 28 (`chain/28-q-gpu-a.md`).

Read in the same-chip Galaxy S25+ kernel source (KGSL's `kgsl_pwrctrl.c` and `kgsl_trace.h`, from the GoRhanHee/android_kernel_samsung_sm8750_pa2q mirror's main branch, fetched 4 Dec outside the four pinned trees), the study's claims hold: KGSL sends `power/gpu_frequency` in kHz at every level change and 0 on sleep, `max_gpuclk` and `thermal_pwrlevel` both give the slower of the thermal and PM-QoS levels, and Samsung's own utilisation and limit events are compiled out of shipping builds. Since the phone's adb shell can read `thermal_pwrlevel` (RD4, 3 Dec) but not `gpuclk`, the cap is readable without root as a level index; the section's "adb has never been tried" is contradicted by the phone (correction below).

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 4. Reading the GPU clock | [research/13-measurement-gaps/README](../../research/13-measurement-gaps/README.md), section 4 | XJD1, XJD2, XJD5, XJD10 | D10.32, D10.33, D10.34, D11.10, D11.11, D11.12, C11.5, O11.2, O11.3, B11.1 |
| Other ways to read the GPU clock | [research/13-measurement-gaps/claims-ledger](../../research/13-measurement-gaps/claims-ledger.md), "Other ways to read the GPU clock" | XJD1, XJD2, XJD3, XJD4, XJD6, XJD7, XJD8, XJD9 | D10.32, D10.33, D11.10, D11.12 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| XJL1 | adb can read `thermal_pwrlevel` on the owner's phone (RD4: 0 on 3 Dec) and the S25+ source makes it the index of the slower of the thermal and PM-QoS caps, so with the bin-5 table of 15 steps (D11.3, D11.6) the cap in MHz can be logged for any app without root, GameNative and Dolphin included [inferred]; only the clock now still needs Perfetto. | XJD2, XJD5, D11.12, D11.3, B11.1 | link 11 |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

- `research/13-measurement-gaps/README.md`, section 4, the driver's-files row: says "adb is a separate user and has never been tried". The phone's `f7 doctor` tried it on 2 Dec (chain D11.12: `gpuclk` unreadable) and on 3 Dec (RD4, `chain-inbox/2026-12-04-fold7-runs/data.md`: `gpuclk` Permission denied; `max_pwrlevel` 0 and `thermal_pwrlevel` 0 readable). Staged in slice `research-13-measurement-gaps-link7` as XHD1; XJL1 uses the readable cap.
