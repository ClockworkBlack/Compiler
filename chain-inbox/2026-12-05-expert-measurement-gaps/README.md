# 5 Dec: expert pass on the measurement gaps

The three gaps the [3 Dec audit](../../audit/2026-12-03/README.md) named (error bars on derived numbers, the CPU side of the heat budget, measuring on the phone), applied to the runs of 3–4 Dec. Staged, not in the chain.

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
| [derive.py](derive.py) | Computes every interval from [the runs' windows](../2026-12-04-fold7-runs/timeline.tsv) (stationary bootstrap, automatic block length, fixed seed). Run from the repository root |
| [derived.tsv](derived.tsv) | Its output |

The long form is the [research report](../../research/14-expert-measurement-gaps/README.md). Where it and these lines disagree, these win: the report worked from summaries and could not open the repository.

## Where this overrules the report

- α: the report's 0.91 (0.77–1.05) came from summary IQRs and an assumed autocorrelation; the windows give 0.86 (0.83–0.98) and, per draw, 0.76.
- The encoder: the report expected 45.8 ms at the top cap and proposed raising its clock (its XL6, XC2). Run A against run E shows no fall with clock (XL6 here).
- RD8's 3,840 MHz: the report called it suspect; the warm-up log prints it, and the Galaxy part's top prime steps are its own (XL16).
- The cooler's house gain: 7.0 fps, 95 % 5.3–8.1 (the report had 4.9–9.1).
- Wattson on SM8750 and the BIPM documents are taken from the report and not read again.

## Checks

`python3 kit/f7.py chain audit` (the inbox audit) and `chain index --write`, 5 Dec.
