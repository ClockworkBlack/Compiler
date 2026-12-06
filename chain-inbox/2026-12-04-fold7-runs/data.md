# Data: the Fold 7 sittings of 3 and 4 December 2026

Staged for the chain (see [README.md](README.md)). Every line is [F7]: measured on the owner's Galaxy Z Fold 7, SM-F966U1, F7 build `3924821`, Ocarina of Time, Qualcomm system driver 512.800.39. A dash in the Source column marks a line that records missing data. Times are local.

The **Belongs to** column was added on 4 Dec, after the tables were staged: each line's link, the chain lines it adds to, contradicts or answers (from this folder's own table of chain changes in [logic-and-conclusions.md](logic-and-conclusions.md)), and the QA line that stages the same fact again in [the queue's slice](../2026-12-04-queue/chain-inbox-2026-12-04-fold7-runs-link5.md). Figures in RD8, RD9, RD31 and RD32 were set to what [timeline.tsv](timeline.tsv) holds on the same day ([README.md](README.md), "Staged twice").

Short source names: **A** = `research/12-fold7-heat-fix/logs/2026-12-04-013335-fold7-oot-run-a.log`, **E** = `…/2026-12-04-030731-fold7-oot-run-e-cooler.log`, **W** = `…/2026-12-03-204735-fold7-oot-title-warmup.log`, **T** = [timeline.tsv](timeline.tsv) (one row a five-second pace line of W, A and E), **R** = [readings.tsv](readings.tsv), **C** = [charging-events.tsv](charging-events.tsv), **notes A / E** = the owner's run notes in that logs folder.

## The phone's own heat table and platform

| ID | Data | Label | Source | Belongs to |
|---|---|---|---|---|

## The clocks against headroom, at thermal status 0

| ID | Data | Label | Source | Belongs to |
|---|---|---|---|---|

## Warm-up, charging and rest

| ID | Data | Label | Source | Belongs to |
|---|---|---|---|---|

## Run A: bare phone, 1 December settings (Draw distance Auto, Keep cave walls on, cap 30 then 20)

| ID | Data | Label | Source | Belongs to |
|---|---|---|---|---|

## Run E: as run A, plus the Black Shark Magnetic Cooler 6 Pro

| ID | Data | Label | Source | Belongs to |
|---|---|---|---|---|

## Other

| ID | Data | Label | Source | Belongs to |
|---|---|---|---|---|
| RD39 | Shark Arsenal (`com.blackshark.flutter_toolbox`, Google Play, developer MYGT): install-time grants include `AD_ID`, `ACCESS_ADSERVICES_AD_ID`, `ACCESS_ADSERVICES_ATTRIBUTION`, `freemme.permission.msa`, `RECEIVE_BOOT_COMPLETED`, `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`; no runtime permission granted when read | [F7] | owner's `dumpsys package` output (chat, 4 Dec) | link 5; beside S5.1 (the cooler's companion app, not needed to run the cooler); staged again as QAD37 |
| RD40 | The cooler's manual: modes Overclocking (the default when unconfigured), Intelligent, Silent, Custom; one press cycles, double press switches lighting, long press turns off; needs a charger of 40 W or more; for phones without magnets, stick the included plate on the hot area | [vendor] | the printed manual (owner's photos, 4 Dec) | link 5; corrects S5.1 (the manual's mode names, its charger and its plate); staged again as QAD38 |
| RD43 | — Not measured: room humidity; the room temperature at the phone during the AC minutes; battery watts during play, other than from the overlay's whole percents (the kit's bench was not run; those give about 6.0–6.8 W in run A's play and 8.1–8.9 W in run E: GRD6, `chain verify` V3; *corrected 5 Dec:* this said battery watts were not measured at all); the fully rested values after hours | — | — | link 5; what the two runs did not measure |
