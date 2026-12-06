# research/13-measurement-gaps, link 11: reading the GPU clock and its cap without root

> A frozen copy of the rows below, taken on 6 Dec 2026 so that folds running at the same time do not move them. The slice's meta block and notes are in `chain-inbox/2026-12-04-queue/research-13-measurement-gaps-link11.md`.

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| XJL1 | adb can read `thermal_pwrlevel` on the owner's phone (RD4: 0 on 3 Dec) and the S25+ source makes it the index of the slower of the thermal and PM-QoS caps, so with the bin-5 table of 15 steps (D11.3, D11.6) the cap in MHz can be logged for any app without root, GameNative and Dolphin included [inferred]; only the clock now still needs Perfetto. | XJD2, XJD5, D11.12, D11.3, B11.1 | link 11 |
