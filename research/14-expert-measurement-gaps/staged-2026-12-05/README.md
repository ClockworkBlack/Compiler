# 5 Dec: expert pass on the measurement gaps

The three gaps the [3 Dec audit](../../../audit/2026-12-03/README.md) named (error bars on derived numbers, the CPU side of the heat budget, measuring on the phone), applied to the runs of 3–4 Dec. Staged in `chain-inbox/` on 5 Dec with an X prefix; folded into the chain on 8 Dec 2026 (the table "Folded into the chain" at the end). The files here are the long form the chain cites.

**Result first.**
- GPU time follows the clock more slowly than 1/f: α = 0.86 (95 % 0.83–0.98) at the porch. RL5's "confirms" is too strong.
- With the cooler and every clock at its top, the porch is held by the encoder thread, about 60 ms on a core a frame against the 50 ms a 20 cap allows. More CPU clock did not shorten it (58 ms at about 2.0 GHz, 61 ms at 2.7 GHz).
- Frame rates sit on whole refreshes (12 fps = 5 refreshes at 60 Hz), so fps alone hid a 36 % fall in GPU time.
- Battery percent gives about 8.2 W (6.8–9.5) for run E, and nothing for run A.

## Files

| File | Holds |
|---|---|
| [data.md](data.md) | XD1–XD30: the phone's figures, checked again in the logs, and the outside sources |
| [logic-and-conclusions.md](logic-and-conclusions.md) | XL1–XL18, XC1–XC6, and what each changes when folded in |
| [open.md](open.md) | XO1–XO10, each with what we expect |
| [derive.py](derive.py) | Computes every interval from [the runs' windows](../../12-fold7-heat-fix/runs-2026-12-04/timeline.tsv) (stationary bootstrap, automatic block length, fixed seed). Run from the repository root |
| [derived.tsv](derived.tsv) | Its output |

The long form is the [research report](../README.md). Where it and these lines disagree, these win: the report worked from summaries and could not open the repository.

## Where this overrules the report

- α: the report's 0.91 (0.77–1.05) came from summary IQRs and an assumed autocorrelation; the windows give 0.86 (0.83–0.98) and, per draw, 0.76.
- The encoder: the report expected 45.8 ms at the top cap and proposed raising its clock (its XL6, XC2). Run A against run E shows no fall with clock (XL6 here).
- RD8's 3,840 MHz: the report called it suspect; the warm-up log prints it, and the Galaxy part's top prime steps are its own (XL16).
- The cooler's house gain: 7.0 fps, 95 % 5.3–8.1 (the report had 4.9–9.1).
- Outside sources, read again at each source on 5 Dec:
  - **Corrected:** the per-core watts. The SM8750 patch's values equal the SM8650's Cortex-X4 and A720 entries and are unexplained, and the forum post gives no clock or phone, so no prime-core heat cost stands (XL17, XD31).
  - **Corrected:** "power rails only on Pixels" was not found in Perfetto's docs; they say the hardware is not on most production phones, and Android Studio says ODPM is Pixel 6 and later (XD22).
  - **Dropped:** Wattson picking its model from `ro.soc.model`, and the Linux Plumbers 2026 talk; neither was found. SM8750 on the AOSP Wattson page holds (XD23).
  - **Kept, with a contradiction:** Perfetto's proto calls positive battery current a drain, while its own battery page shows negative current while discharging (XD24).
  - **Dated:** Tech Advisor's review is 25 Jul 2025; HotHardware's page shows no date (XD26, XD27).
  - **Confirmed:** schedutil's 1.25 margin, the Android 16 headroom calls, Perfetto v59.1, Samsung's bypass-charging conditions, Ariadne's zram energy, the ISPASS unit spread and the two BIPM documents.

## Checks

`python3 kit/f7.py chain audit` (the inbox audit) and `chain index --write`, 5 Dec.

## Folded into the chain

On 8 December 2026. `python3 kit/f7.py chain show ID` prints each chain line.

| Staged | Chain |
|---|---|
| XD1, XD2, XD3 | D11.53 |
| XD4, XD6, XD7 | D7.40 |
| XD5 | D5.81 |
| XD8, XD9 | D7.41 (with the encoder's pass and submit medians, read 8 Dec) |
| XD10 | D10.61 |
| XD11 | D5.82 |
| XD12 | D7.42 |
| XD13, XD14 | D5.83 |
| XD15 | D10.62 |
| XD16 | D10.63 |
| XD17, XD18, XD31 | D5.84 (with report 13's per-core watts) |
| XD19 | D10.64 |
| XD20 | D10.65 |
| XD21, XD22 | D10.66 |
| XD23 | D10.67 |
| XD24 | D7.44 |
| XD25 | dropped: D5.53 already holds Samsung's conditions for the pause |
| XD26, XD27 | dropped: D5.8 and D1.11 already hold both reviews (HotHardware's page shows no date; D1.11's 4 Aug is FPS 02's) |
| XD28 | D5.85 |
| XD29 | D5.86 |
| XD30 | dropped: method references; no chain line rests on them |
| XL1, XL2, XL3 | L11.28; L11.27, L11.3 and C11.6 marked partly replaced |
| XL4 | L7.29 |
| XL5 | L7.30 |
| XL6 | L5.37 |
| XL7 | L5.38; C5.17's status |
| XL8 | L11.29; O9.13's expectation |
| XL9 | L5.39 |
| XL10 | L7.32 |
| XL11 | L7.33 |
| XL12, XL13 | L7.34; O9.5's margin |
| XL14 | L5.40 |
| XL15 | L5.41 |
| XL16 | L10.24 |
| XL17 | L5.42 |
| XL18 | L7.35 |
| XC1 | C11.13 |
| XC2 | C5.19; C5.16 and C5.4 refined |
| XC3 | C7.10 |
| XC4 | C5.20 |
| XC5 | C7.11 |
| XC6 | C5.21 |
| XO1 | O9.19 |
| XO2 | O9.20 (with the encoder's passes) |
| XO3 | O18.9 |
| XO4 | O10.11 |
| XO5, XO6 | O9.21 |
| XO7 | O9.22 |
| XO8 | O11.14 |
| XO9 | O9.23 |
| XO10 | O9.24 |
| New at the fold | L7.31 (the encoder's time is mostly render passes, which Keep cave walls drives), L5.43 (zram's energy), L10.25 (measuring the CPU side without root) |
