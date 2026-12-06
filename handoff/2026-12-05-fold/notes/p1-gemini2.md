# p1-gemini2: notes (Gemini's second round and report 14, as checked)

126 staged lines: 121 fold, 5 held, 0 hold; 2 marks, 2 edits. Dry run alone: 92 written, 29 held back. The held-back lines are all waiting on staged lines in p1-phone, directly or through my own lines. Dry run with stand-ins for those phone lines: 0 held back, 0 problems.

Where the lines go:
- link 5: SIOP logs from other Samsung phones, SKIN, the status rule, the cool-down.
- link 9: four open items, because link 5 has no open-items table.
- link 10: what the shell can read.
- link 11: the GPU trace and clock nodes.
- link 20: the repeat-run design, the statistics and the metrics.
- links 4, 18, 13, 7: one topic each (broadcasts; GPL and the runner's threads; ntsync; the CPU-cap share).

## 1. What STATE.md (and its topic pages) should now say

- **Heat, in "The phone" and "Read on 3 Dec":** Samsung's status trips at 40 / 42 / 45 °C and clears one threshold late (about 42 / 40 / 38 °C). So judge "cool enough" by headroom, not by status. Chain: HD21, HD22, HL2, HC3.
  - SKIN is not AP plus a margin. With the cooler over the chip half, AP fell to 29.8 °C and SKIN stayed 31.7 °C. Chain: HD10–HD12, HL1.
  - The open cooler test has three arms: none, chip half, cover-screen half. This goes in STATE.open-items.md, item 2 or 8 (HC1, HO3 → link 9).
- **Open item 1 (STATE.open-items.md).** Add the one-sitting reads:
  - the SELinux policy pull (HO1, HD59);
  - `graphics.gpu.profiler.support` and a 20 s gpu_frequency trace in kHz (HO6, HD51, HD52);
  - `dumpsys batterystats --usage`, not `--model` (HD63);
  - `/proc/vmstat` (HD60);
  - `dumpsys activity cao` (HD70);
  - `cmd gpu vkjson`, which has no permission check (HD71);
  - the CPU cap and per-thread stats (GMO1).

  The corrected script is `chain-inbox/2026-12-04-gemini-research-2/f7_sitting.sh` (HC2). It has never run on the phone.
- **"Not read yet," `/dev/ntsync`:** the expectation is now grounded. The Android common kernels android15-6.6 and android16-6.12 have no working ntsync (HD74, HL13).
- **Measurement (link 20):**
  - The spread between runs is unmeasured. Only within-run spreads exist (HD37).
  - An A/B needs at least 4 runs per arm or 6 pairs (GMD13, HD40, GML4).
  - Use the paired-night protocol (HO5, HC4): per-scene windows (house minutes 4–14, porch 16–30) and GPU cycles a frame as the code-change readout (HL6, HL7, HD47).
  - GPU ms excludes the VSync wait (HD43).
- **Open item 11 (GPL):** under 6(d) the duty lasts as long as the APK is offered. A third-party host is allowed, but the project stays responsible (GMD10, GMD11, GML7). The grading's error 2 (GRD2) makes this a present duty.

## 2. Chain lines marked or edited

- **D4.27, partly replaced by GMD8:** an explicit broadcast also works between apps signed with different keys (Android's broadcast pages). C4.8 (from) and B4.1 (rests on) are re-grounded as "D4.27, GMD8". Both still hold; neither rests on the one-key clause.
- **D13.33, refined by HD74:** the Android common kernels. android16-6.12 carries the BROKEN stub, and android15-6.6 has no ntsync.

Deliberately not marked, because the phone list's lines move them:
- S5.1: its "untested" state moves with RD28.
- C5.13: the phone list rewrites it, and my HD17 and GML2 support that rewrite.
- C11.5: moves with RD4, beside HD54 and HD55.
- O9.1: answered by RD1, with HD21 and HD22 adding the clear points.
- C5.4: HD44 bears on a metric, not a target.

## 3. Holds and helds

There are no holds. The five lines held as the same fact:
- HD34, same as D5.8: BandicootLab's 48.1 % and GSMArena's 5,952 are already among D5.8's ten reviewer runs (FPS 02, table 1.1).
- GMD5, same as HD61, which I fold: the path is in HD61 and the file in D5.49.
- GMD14, same as D11.27: 891.14 has Vulkan 1.3.351 and no mesh shaders on the A830.
- HO7, same as O11.3: the same `--gpuwork` read.
- HO8, same as O11.4: the same `list-modes` read on dev.nxnative.android.f7.

## 4. Cross-list dependencies

Every one is in p1-phone:
- RD4, RD5, RD6, RD8, RD14, RD17, RD18, RD20, RD21, RD22, RD23, RD30, RD31, RD32, RD34, RD36, RD37;
- RO2, RO5.

If the phone agent holds any of them, the lines that name it stay held back:
- HD14 (RD18);
- HD16, HD48 (RD14);
- HD42, HL9 (RD34);
- HD44, HD46, GML1 (RD22, RD32);
- HD47 (RD23, RD37);
- HD55, HD58, HD72 (RD4);
- HD57 (RD5);
- HD62 (RD6);
- GML2 (RD8, RD32);
- HL8, HO5 (RD21, RD31; HO5 also RO2);
- GMO2 (RO5).

Their dependents follow: HL3, HL4, HL6, HL11, HL14, HC1, HC2, HC4, HC5, HO1, HO4, GMO1.

I deliberately removed RL2, RL5 and GRL3 from From cells: the grading of 4 Dec says not to fold RL2 as written. I also removed GD references from Source cells (GD29, GD57, GD115, GD116).

**Possible duplicates for the session to resolve.** I folded all of these:
- with p1-gemini1:
  - HD1 ≈ GD19; HD9 ≈ GD8; HD12 ≈ GD10, GD85; HD19 ≈ GD42; HD24 ≈ GD20;
  - HD29 ≈ GD15, GD16; HD31 ≈ GD12; HD54 ≈ GD34 (in part);
  - HD52 upgrades GD58 ([lead] to [doc]);
  - HD62 ≈ GD59–GD63 and GD67; HD67 ≈ GD48 (in part); HD37 ≈ GD115, GD116; HD48 ≈ GD68.
- with p1-phone: HD21 ≈ RD3 (corrected); HD48 ≈ GRL2, GRD6.
- with p1-models: GMD13, HD40 and GML4 ≈ XL12, XC5; GMD7 ≈ XD31 (in part).
- with p1-exam: GMD2 ≈ ED68; also the queue's XVD10 and XVD11.

## 5. Wrong at a source, contradictions, and what the session must decide

- **HD46 (corrected).** The staged line said headroom fell to 0.68–0.74 "within about 2 min of the AC starting". The timeline and the run E notes show otherwise: headroom eased from 0.89 to 0.82 while the AC blew (minutes 18–23), and fell to 0.68–0.74 as the AC went off. The same mistake is in verify-V3 P-proto-4 and V3 §4. KL14 (p1-models) agrees with the corrected reading.
- **HD47 (corrected).** Checker V3's porch figure at 900 MHz (66.8 ms ≈ 60.1 k cycles) does not reproduce: run A's porch never ran at 900 MHz, and run E's three windows at 900 give 58.4 k. I folded my re-derived medians. Cycles a frame fall about 5–8 % at lower clocks, consistent with α 0.83–0.86 (XL1, KL2).
- **HD44 (corrected).** "The porch never reaches its cap" is not quite right. In run E the porch's first minute ran 16–19.9 fps at its 20 cap. I folded it as "stays under its cap once settled".
- **GMD12.** report 13's verify note says the thread figures are "six samples, all at 1,996 / 1,958". The log has seven, three of them at 1,785 / 1,689. The ledger's corrected form is right; the session should fix the verify note at `research/13-measurement-gaps/notes/verification/gap-cpu-heat-budget.verify.md`, row cpu-heat-24, its "inferred" table.
- **HL2 and HC3.** I dropped "and the caps" from "use headroom and the caps, never status". With the game open no cap indicates heat (HD17; CPC1 and the grading of 4 Dec).
- **GMO2.** I replaced its expectation ("cap follows headroom alone") with "headroom and the app's load". The old one predates the grading of 4 Dec.
- **GML2.** I rewrote it without RL2 and without its instruction to edit `chain/01-routes.md`. That page's "Changed by later links" still calls the 1,996 / 1,958 pair "Samsung's ceiling for the app, not heat". **The session should change it** together with C5.13's rewrite.
- **GMD2 against the grading.** The grading of 4 Dec (file 05) proposes Perfetto FrameTimeline as the kit's frame source. Perfetto's own docs (GMD2) and D10.33 say FrameTimeline does not cover SurfaceViews, which all three game apps use. **The session should correct the grading's proposal**: SurfaceFlinger `--latency` and `--timestats` instead (GML5).
- **HD38 not recomputed here.** There is no scipy in this session. I recomputed HD39's ρ* values by Monte Carlo (0.558, 0.375, 0.216 at 3, 4, 6 nights) and GMD13's and HD40's floors exactly. The 75 table cells rest on checker V3 alone.
- **AOSP, kernel and web lines are report only.** That is HD1–HD8, HD13, HD19–HD20, HD24–HD33, HD35–HD36, HD49–HD54, HD56, HD59–HD61, HD63–HD65, HD67, HD70–HD71, HD73–HD74, and GMD1, GMD6, GMD8–GMD11. They rest on the checkers' verify files: no AOSP, pa2q or Linux tree is local.
- **Lines re-derived from the phone's files:**
  - from timeline.tsv: HD14, HD17, HD21, HD22, HD43–HD47;
  - from readings.tsv: HD15, HD16;
  - from the dumps: HD9, HD11, HD12, HD69;
  - from the logs: HD57, HD66, GMD12;
  - from the kit: HD68, HD69.
- **Placement.** Link 5 has no open-items table, so GMO2, HO2, HO3 and HO4 went to link 9, where link 5's open items live. If the session wants link 5 to have its own O table, it must open one first.
