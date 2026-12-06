# p1-models: folding notes (sonnet village/encoder SD/SL/SC/SO, expert measurement gaps XD/XL/XC/XO, predictive models KD/KL/KC/KO)

Decisions: /tmp/claude-0/s/413540291416/scratchpad/fold/decisions/p1-models.jsonl (made by gen-p1-models.py in the same folder).
140 listed: **100 fold, 29 held, 11 hold, 0 edits, 8 marks (all "refined")**.
Dry run alone (5 Dec): 87 would fold, 22 held already in the chain, 31 held back (11 deliberate holds + 20 waiting on other lists), 0 problems.

Placement: link 20 (method, error bars, sampling, models, fitted parameters, scores): KD1–KD8, KD11, KD12, XD4–XD6, XD12, XD21–XD24, XD29, SD3, KL1–KL11, KL15, KL16, SL3, XL10–XL15, XL18, KC1–KC4, KC7, KC8, XC4–XC6, KO1–KO5, KO8, KO9, SO1, XO4, XO6, XO9, XO10. Link 5 (heat readings): KD13–KD18, XD27, SD8, SL5, KL12–KL14, SC3, KC5, KC6. Link 10 (CPU platform, RAM): KD9, KD10, XD16–XD20, XD31, SD9, SD10, XL16, SL6. Link 11 (GPU clock law): XD1–XD3, XL3, SL2, XC1, XO8. Link 18: XD7, XO3. Link 9: KO6, KO7 (link 5 has no open-item table; both are run plans).

## 1. What STATE.md and its topic pages should say (after p1-phone is applied)

- **Ocarina's outdoor floor is the CPU chain, not heat or the GPU** (KC1, KC2, KL1, KL3, KD4): period = max(1000/cap, R + E − V, G + 3.7 ms); cool and at full clocks the chain is 6.0 + 0.0253 ms a draw, so the porch's ~3,080 draws give ~84 ms (~12 fps) even with every cap at its top. 20 fps needs about 1,740 draws or fewer (1,450–2,050) or a faster chain. Above ~650 MHz the GPU does not hold the porch. Ocarina row "Next step": run C's arm with fewer draws is the test (KO3, naming RO1); the forecasts are [inferred], fitted on runs A and E of 4 Dec only.
- **More CPU clock does help inside a run** (KL6, KC3): the encoder follows its cluster's clock (exponent 0.5–0.7; replay 0.95); the cooled run left cpu6–7 mostly idle and cpu0–5 at 2,745 of 3,532 MHz. Where the threads run is a lever (Use fast cores, `DM_VK_AFF_*`), untested on the phone (KO1, KO2). This replaces the "more clock did not shorten it" reading in the inbox (XL6, XL7, SL4 held).
- **GPU time follows clock as about f^−0.83**, not 1/f (XC1, refines L11.3).
- **Heat:** the thermal model (KL9, KC4): headroom = base 0.69–0.71 + fast part (10–15 s) + slow part (190–265 s), fitted on the bare open phone (3 Dec title warm-up, run A, its cool-down); describes it to 0.7–0.8 °C, forecasts time to status 2 only tied to run A. The first 15 s of play add ~0.13 headroom whatever the cooling, so **a start at 0.70 reaches status 1 within 15 s: 0.70 is the line, not a margin** (KL12, KC5, refines L5.9). Under the cooler judge by clocks and battery temperature, not headroom (KC6). Clock caps differ by scene at the same headroom (SC3).
- **The CPU cap pairs** are the top 17 rows of the S25+ limiter table, every one seen (SD10; refines D10.51, D5.49): fix STATE's "seven pairs of 1–2 Dec (17 by 4 Dec)" only to cite SD10.
- **Measurement method** (link 20 opens with these): intervals on five-second windows use a block bootstrap (acf 0.82–0.95; naive intervals 3–6× too narrow), late-frame shares cluster by minute, 6 pairs is the least an A/B can show (XC5, XL10–XL13); battery percent gives only a whole-run watt figure (~8 W run E), scene watts need the charge counter at 1 s (XC4, KO4); the panel rate moved between 30, 60 and 120 Hz within each run (XD7, refines D18.27), so a refresh-count reading of fps is unsafe (KC8).
- **Record of predictions** (KL15, KC7): 52 predictions scored by score.py; link 9's 12 desk reads 4 held, 2 partly, 3 failed, 3 undecided; chain predictions that met the phone 7 held, 2 partly, 5 failed. STATE's Housekeeping "all are desk reads so far" and link 9's "no prediction has yet met a new measurement" are now stale (prose, not chain lines: the session's edit; add a STALE-FIXED row).
- **Open items** (STATE.open-items.md): item 2 gains KO3 (run C sized by KC2), KO5 (two more bare heating runs), KO6 (title-screen settled level, link 9), KO7 (what moves the caps, link 9); item 5 gains KO9 (frame/thermal model in `f7 heat log`); item 8 gains KO1/KO2 (thread placement trace), KO4/XO6 (watts), XO8 (GPU clock vs DDR vote); item 1 gains XO4/XO9/XO10 (sensor and sampling checks).
- A STATE line on RAM: SD9 (run E house swap 21–5,167 MiB) and KD9/KD10 go to link 10; RAM Plus's nature is still unread.

## 2. Chain lines marked (all "refined", append-only), and why

- D18.27 (XD7): the panel rate moved within each run among 30, 60 and 120 Hz.
- D5.8 (XD27): the 22 % stability run was Tech Advisor's same 52 % review unit, at a higher room temperature. Also refined by p1-gemini1 GD77: two notes append; check they agree.
- D10.51 (SD10): 17 pairs seen, the table's top 17 rows.
- D5.49 (SD10): same, every pair on the table.
- L5.9 (KL12): a 0.70 start is at status 1 within 15 s.
- D5.34 (KL9): slow part 190–265 s on the bare open phone. Also refined by p1-gemini1 GD86.
- C7.1 (KC2): the CPU chain holds the porch at ~12 fps; 20 fps needs ≤1,740 draws.
- L11.3 (XC1): dense view 48.6 ms, 8 % over 38–45; GPU time ∝ clock^0.83. (`chain verify` V2 names L11.3 and C11.6 as contradicted; p1-phone may mark them too.)
No edits.

## 3. Holds (11)

- XD13: misread, the "4 % steps" are gaps between sparse overlay readings (log lines 1602→5322, 8167→9891), GRD6 times them at 0.83 pts/min.
- XD30: a bibliography; nothing reasons from it.
- XL4: contradicted by KL8 and KD12 (same logs): periods are not whole refreshes.
- XL5: overruled by KL1, KL3, KD4: frame is replay + encoder drain, porch held by CPU chain and GPU together.
- XL6: overruled by KL6: cross-run artefact of threads moving clusters.
- XL7: overruled by KL6 as a cross-run reading.
- XL8: superseded by KL2, KL4 (716 windows, with the CPU chain).
- XL17: contested by p1-gemini2's GMD7 (same DPC values in Qualcomm's sun.dtsi): **session decides**.
- XC2: rests on XL5–XL7.
- SL4: overruled by KL6.
- SC4: rests on SL4; its advice is KO1.

## 4. Cross-list dependencies (held back in my dry run; expected)

- On p1-phone (applied first): KL11, KL13, KO5, KO6 name RO2; KO3 names RO1 → KC1, KC2, KO9 (via KC1), XO2 (twin of KO3), KC4 (KL11, KO5), KC5 (KL13, KO6). Twins on p1-phone: SC1 = GRL4, XD14 = GRD6.
- On p1-gemini2 (which itself waits for p1-phone's RD14, RD21, RD23, RD31, RD36, RD37, RO2): SL2 names HD47; XC4 names HD48; XC6 names HO5. Twins: SD2 = HD47, SC2 = HL6, XL9 = HD48, XO7 = HO5. Run my file with p1-gemini2's (tested together: 0 problems).
- Twins already in the chain (22 of 29 held) resolve now.
- If p1-phone folds RO1/RO2 under other final IDs nothing changes (the tool rewrites staged IDs); if it holds them, KO3/KO5/KO6/KL11/KL13 and their cascade stay out: then remove the RO names.

## 5. Source errors, contradictions, session decisions

- Corrected against the logs/scripts (re-run, byte-identical): XD7 counts (run E also 24 lines at 120 Hz; run A 225/176/91); XD12 acf 0.82–0.95; XL10 (107–191 windows, 3–6× too narrow); SD9 range; XD27 label [F7-other], not [8E] (it is a Fold 7 review unit); XD26 is the same review unit (held as D5.8); XL12 written as normal approximation with exact-test floors; XC4's 6.8–9.5 W interval dropped (rested on XD13's misread steps).
- Session: **XL17 vs GMD7** (hold or fold XL17 with GMD7's reading).
- Session: **HC5** (p1-gemini2, "until a model is fitted to the logs") is answered by KL9 once both are in; mark HC5 "answered by KL9" or reword.
- Session: **GML1** ("1/f within 4 % once", 734 MHz) vs XL3/XC1 (exponent 0.83; 1/f with the harmonic-mean clock just outside): consistent only as "within 4 % at one point"; check the wording.
- Session: D5.8 and D5.34 get two refined notes each (mine and p1-gemini1's).
- Session: link 9's prose "record of predictions" and STATE Housekeeping per KL15 (not chain lines).
- Forecast IDs KPnn in O lines' "We expect" cells point at rows of chain-inbox/2026-12-05-predictive-models/predictions.tsv; keep that file (or move it beside link 20) when the inbox is cleared.
