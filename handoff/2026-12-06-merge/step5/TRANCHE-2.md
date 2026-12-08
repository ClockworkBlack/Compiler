# Step 5, tranche 2: the plan (7 Dec 2026)

The owner's answers, 7 Dec: **the whole queue** as the budget (about 28 plan points, about 510 usd at the calibrated 18.1 usd a point, ESTIMATED; [CALIBRATION.md](CALIBRATION.md)); **Interactive mode** (I ask before changing the plan or the budget, and report after each wave); **the lead's checks on Opus** (the fold agents stay Opus at high effort, as in tranche 1).

## The queue

2,325 staged lines: the 2,360 left after tranche 1 less the 35 it decided or deferred (24 kept staged, 11 deferred). They include the 264 lines of the blind test (their gold is in `blind/`), the 70 lines of the pilot batch P and 28 of the sample S that were never folded.

`batch-V01.tsv` to `batch-V69.tsv` (listed in `batches-V.json`): 69 batches of 34 lines (1,963 data, 215 logic, 147 open items). Ordered by link, then by the first source file each line cites, then data before logic, conclusions and open items. Staged copies of one fact usually cite one source, so twins now land in the same batch (tranche 1's lesson).

## The run

- **Waves of seven batches**, ten waves in all (V01–V07, V08–V14, ...), each batch one Opus agent at high effort with [BRIEF.md](BRIEF.md) as it stands.
- **After each wave:** the lead's checks as in tranche 1 (`gate5.py`, `review.py`, every flag and every unsure line at its sources, `dupcheck.py` against the chain as it stands, `merge5.py`, dry run, write, regenerate, tests, one commit a batch), then a report to the owner with the weekly reading before the next wave.
- **Twin lines in a later batch** (the tranche 1 record names two in L05a, now in V batches) are held or cut to what is new.
- **Deferred lines** (11, in `deferred-T*.jsonl`) run with the batch that folds their premises.
- **Stop rule:** the budget is the weekly limit's reading, not the estimate. Before each wave, `token_counter.py limits --probe`; stop and ask if a wave takes more than 4 points, or if the reading would pass 80 % before the queue ends.

## Wave 1 (V01–V07), 7 Dec

- **202 folded, 24 held, 15 kept staged** (226 rows added to `FOLDED.tsv`); 2,134 staged lines are left. `chain check`, `chain verify` (20 pass, 3 need the network) and the 376 tests pass after every batch; one commit a batch.
- **Budget:** weekly 49 % (03:27 UTC) to 51 % (04:02 UTC), MEASURED by `token_counter.py limits --probe`: about 2 points, under the wave's 4. The seven agents used 2.15 M tokens (MEASURED by the harness: 262K–356K each).

| Batch | Folded | Held | Kept staged | Deferred | Lead's changes |
|---|---|---|---|---|---|
| V01 | 31 | 1 | 1 | 1 (UZL1) | TVD1's source names PERFORMANCE.md |
| V02 | 28 | 2 | 4 | 0 | none |
| V03 | 31 | 2 | 1 | 1 (UQL1) | UZL1 folded; THD11's source names DroidPlay Core's game note; KDD16 partly replaces D2.77 (report 06 names no device for the 12–13 fps) |
| V04 | 21 | 8 | 4 | 1 (KKL1) | TXD10 held as D3.53 (twin); TRD22 refines D3.60 |
| V05 | 32 | 5 | 1 | 1 (TGL2) | TBL3, TBL6, TGL1, KKL1 folded; TBL3's heat spreads within the ten minutes; TGL1's ratio 1.4–2.3 |
| V06 | 25 | 6 | 3 | 1 (LCL1) | JAL3 folded; KCD10 held as D3.62 (twin); TGD6 refines D3.74 |
| V07 | 34 | 0 | 1 | 0 | KTL2 folded from PR #661's ranges; TKD12 cut to what D6.36 lacks |

- **Corrections to standing lines:** D2.77 (STALE-FIXED records it). *Corrected 8 Dec 2026 (step 7; chain D6.89):* this said KPD6 corrects `research/objects/01` section 1.3 (issue #183's log running a downloaded Qualcomm 842.8); it does not: the driver that ran reports `0x80320040`, Samsung's 512.800.64 (build `0603ba43d2`, Vulkan 1.3.284), so the 842.8 asked for did not load and the report was right.
- **Agents' reads on the web:** the READMEs of RaymanOriginsRecomp, quiver-launcher, oot-recompiled-web, tarikbc/gtav-android, Anka Native and Recompia, DroidPlay Core's game note, the tuner's file and Banana Native's forge. The lead read again the ones behind every gate flag; each matched.
- **Shared scratch:** the agents shared one scratch folder and one overwrote another's helper; every batch's decision file was checked to hold only its own 34 lines (none foreign, none missing).

### What waits

- **Deferred lines and the batch that folds their premises:** TWL1 (deferred-T14, TWD5 folded in V07: runs with V08), LCL1 and JAL5 (V13; deferred-V06, -T13), TFL3 (V17; deferred-T04), TGL2 and TKL1 (V52; deferred-V05, -T04), UQL1 (V53; deferred-V03), UCL1 (V54; deferred-T14).
- **Kept staged for a premise in a later batch** (`waiting-V.tsv`): KPL1 (V08, V22), TCL5 (V52), KVL1 (V55). The lead decides each when its premise folds.
- **Twins in later batches** (`twins-V.tsv`): TCD9 (V52, twin of TDD8), TYD1 (V53, twin of D3.62).

## Wave 2 (V08–V14), 7 Dec

- **176 folded, 45 held, 18 kept staged** (221 rows added to `FOLDED.tsv`, 874 dated 7 Dec in all); 1,913 staged lines are left. `chain check`, `chain verify` (20 pass, 3 need the network) and the 376 tests pass after every batch; one commit a batch. Link 10 opened its fourth page.
- **Budget:** weekly 51 % (04:02 UTC) to 52 % (04:28 UTC), MEASURED; the reading may lag the agents' use, so wave 3's reading is the check. The seven agents used 2.10 M tokens (MEASURED by the harness: 266K–349K each).

| Batch | Folded | Held | Kept staged | Lead's changes |
|---|---|---|---|---|
| V08 | 24 | 6 | 5 | TWL1 folded (deferred in T14); five logic lines kept staged for premises in later batches |
| V09 | 24 | 7 | 4 | TNL3 folded on TRD1 (without the kit's 'minutes 2–5', which the kit lacks); TQD3 drops D10.14's MemTotal |
| V10 | 22 | 7 | 6 | TRL2 folded on the corrected 4 W budget (3.5–15 %, not 4–17 %); TRD10 held as D7.181; TPL1 stays staged (premise overturned by C11.15) |
| V11 | 19 | 7 | 3 | TUD28 cut to what D1.45 and D1.29 lack; 5 logic lines deferred |
| V12 | 28 | 6 | 1 | TJL3 folded (deferred in V11) |
| V13 | 31 | 6 | 1 | JCL2, JBL2, LCL1, JAL5 folded; JAD12 held as D10.206 (twin of V12's KZD1); LCD1: the event is untested on the phone, its kernel version is read |
| V14 | 28 | 6 | 0 | TSD8 held as D7.169 (twin of V09's TQD4) |

- **The agents' web reads:** the proxy refused Banana Native's forge for V08 and V10 (V07 had read it), web.archive.org, SamFW and Rockstar's support pages; each line whose figures only those pages hold was cut to its report's version or kept staged, and `checked` names the drop. The lead re-read the KYD1 mirror line, the Mesa KGSL header and DroidPlay's notes behind the gate's flags; each matched.

### What waits after wave 2

- **Deferred lines:** TQL2 (V15; deferred-V13), TFL3 (V17; deferred-T04), TGL2 and TKL1 (V52; deferred-V05, -T04), WEL3 (V33; deferred-V13), UQL1 (V53; deferred-V03), UCL1 (V54; deferred-T14 again in deferred-V08).
- **Kept staged for later premises** (`waiting-V.tsv`): KPL1 (V22), TQL1 (V66), QOL2 (V60, V61), NUL1 (V48), WFL2 (V33), WGL1 (V34), TCL5 (V52), KVL1 (V55).
- **Twins in later batches** (`twins-V.tsv`): TCD9 (V52), TYD1 (V53), JAD7 and JBD7 (V18), UGD36 (V53).

## Wave 3 (V15–V21), 7 Dec

- **189 folded, 41 held, 6 kept staged** (230 rows added to `FOLDED.tsv`, 1,104 dated 7 Dec in all); 1,683 staged lines are left. `chain check`, `chain verify` (20 pass, 3 need the network) and the 376 tests pass after every batch; one commit a batch. Link 11 opened a new page.
- **Budget:** weekly 52 % (04:28 UTC) to 54 % (04:55 UTC), MEASURED: about 2 points. Waves 1–3 together: 49 % to 54 %, about 5 points for 567 folded and 110 held (MEASURED), so about 0.75 points a hundred lines; the 1,683 left need about 12–13 more (ESTIMATED), inside the 28. The seven agents used 2.15 M tokens (MEASURED: 287K–324K each).

| Batch | Folded | Held | Kept staged | Lead's changes |
|---|---|---|---|---|
| V15 | 24 | 10 | 1 | TQL2 folded (deferred in V11) |
| V16 | 16 | 3 | 2 | 13 logic lines deferred to V17–V29 |
| V17 | 27 | 8 | 0 | TFL3 (T04) and NNL1 folded; the flagged lines read again in DXVK and Mesa at their pins |
| V18 | 29 | 3 | 2 | JAD27 folds as its own line marking D5.374 refined, instead of an unmarked edit of D5.374 |
| V19 | 28 | 8 | 2 | **`gpu_clock_stats` is busy time per step**, not time at each step (KGSL read again): D11.107, C11.15 and L11.44 partly replaced, O11.9 edited, STATE.md, `kit/f7kit/heat.py` (its output now `GPU busy time per step`), `kit/README.md` and a test corrected, STALE-FIXED row; UGD21 and UGD1 held as V18's twins, UGD23 cut |
| V20 | 32 | 5 | 0 | UQD3–UQD5 held as D11.174, D11.175, D11.177 |
| V21 | 33 | 4 | 0 | UJD14, UJD15, UJD23 held as V20's twins; UJD17 cut to the aggregators and its 'A8xx lacks 128-wide waves' corrected (upstream uses dual-wave dispatch; V30's fork turns them on) |

### What waits after wave 3

- **Deferred** (`deferred-V21.jsonl`, the newest): ZKL1 (V22), UHL7 and UKL1 (V28), TKL1 (V52); and TGL2 (V52; deferred-V05), WEL3 (V33; deferred-V15), UQL1 (V53; deferred-V03), UCL1 (V54; deferred-V08). Pass each file with the batch that folds its premise.
- **Kept staged for later premises** (`waiting-V.tsv`): KPL1 (V22), TQL1 (V66), QOL2 (V60, V61), NUL1 (V48), WFL2 (V33), WGL1 (V34), TCL5 (V52), KVL1 (V55); UFD6 and UFD8, checkable at the S25+ kernel mirror's raw files (path in the file).
- **Twins in later batches** (`twins-V.tsv`): TCD9 (V52), TYD1 and UGD36 (V53), TSD6, and any the duplicate check finds.

## Wave 4 (V22–V28), 7 Dec

- **Result:** 120 folded, 29 held as standing lines, 93 kept staged, one commit a batch; `chain check`, `chain verify` (20 pass, 3 need the network) and the 376 tests pass after each. V22, V24, V25 and V27 were folded in the first session, V26, V28 and V23 in the next (resume 5), whose fix to `lead-commit.sh` moved the session-link check out of the commit message's heredoc (an apostrophe there had stopped the commit).
- **Budget:** weekly 54 % (start of the session) to 56 % after all seven agents and four folds, and still 56 % after the last three folds (resume 5), MEASURED by `token_counter.py limits --probe`: about 2 points, under the wave's 4. The owner chose Make It Go for waves 4–10 with the whole-queue budget (28 points).
- **The lead's scripts** are now kept here: `lead-fold.sh` (`dry B [deferred files]`, then `write B`) and `lead-commit.sh B` (message on stdin; set `CLAUDE_SESSION_URL` first).

| Batch | Folded | Held | Kept staged | Lead's changes |
|---|---|---|---|---|
| V22 | 29 | 4 | 3 | ZKL1 folded (deferred in V21); KPL1 folded from waiting-V (written with D6.54's figures); KTD8 cut to the fault and the default, marking D3.20 refined; TKL1, UHL7, UKL1 deferred again (deferred-V22) |
| V24 | 2 | 0 | 32 | none (31 Mesa process and compiler lines out of scope, B12.5) |
| V25 | 11 | 4 | 19 | WHD6 and WID9 kept staged as out of scope (they add only code names to D12.339, D12.199); WID10 folds as D12.399 refining D12.201 |
| V27 | 13 | 3 | 18 | WJD19 folds only its statistics sentence; WJD28 kept staged as out of scope |
| V26 | 19 | 4 | 11 | WJD9 kept staged as wrong in part (26.1.0 already dropped the forced flushall: D12.8, D12.210); WJD16 kept staged as out of scope (as WUD20); WJD13's seven commits recomputed at the pin |
| V28 | 29 | 4 | 3 | UHD12 folds as a refinement of D11.226 (the GMEM-mode 16 KiB colour cache was in the chain only as an unnamed term of D11.53); UHL7 and UKL1 folded from deferred-V22; TKL1 deferred again (deferred-V28, waits for TKD1 in V52) |
| V23 | 17 | 10 | 7 | QFD9 kept staged as out of scope (it adds only `c_android_condition()` to D12.136); UFL2, UHL5 and WKL4 fold now that UED5, UHD30, UHD31, WJD10 and WJD12 are in |

## Wave 5 (V29–V35), 7 Dec

- **Result:** 109 folded, 30 held as standing lines, 101 kept staged, in the seven batches' commits (the counts include waiting and deferred lines of earlier batches folded with them); `chain check`, `chain verify` (20 pass, 3 need the network) and the 376 tests pass after each.
- **Budget:** weekly 56 % to 57 % for the whole wave, agents and folds, MEASURED by `token_counter.py limits --probe`.
- Seven Opus/high agents, launched by resume 5 after wave 4 closed (weekly 56 %, MEASURED), with the waves' lessons added to the prompt (held needs every name; a code name that only spells a stated effect is kept staged; fold only what twins lack).

| Batch | Folded | Held | Kept staged | Lead's changes |
|---|---|---|---|---|
| V31 | 2 | 2 | 30 | VVD15 kept staged as out of scope (a FEX decoder invariant no program here meets); VVD5 kept staged also as wrong (its 0x10000 counts decoded instructions, not bytes) |
| V32 | 8 | 0 | 26 | VTD1 and VTD4 kept staged as out of scope (SVE256 and FEAT_MOPS paths the phone's CPU cannot take; as VXD30); WED8's reduced x87 sentence corrected: the merges are titled "JIT-inline", but at the pin F64SIN calls a JIT-generated dispatcher routine, as D13.221 says |
| V30 | 9 | 13 | 8 | VTL1 kept staged (rests on VTD1, kept staged in V32; its effect is L13.45); UYL1, WEL1, WFL1 and YZL1 deferred (deferred-V30) until their premises in V33–V35 are decided |
| V29 | 15 | 1 | 15 | none; JFL1 kept staged as wrong (its Sleep(0) lever is 0.1–0.2 W, not a tenth or less); TUL1, TUL2 and UXL2 deferred (deferred-V29) until V34 and V35 |
| V33 | 25 | 4 | 9 | WED30 kept staged as out of scope (authorship counts, as WUD20); WFD9 kept staged as out of scope (an SHLD flag fix in every shipped FEX); WEL1 and WFL1 (deferred-V30) folded with standing premises in place of WED21 and WFD1, which stay staged; WEL3 (deferred-V15) folded; WFL2 decided from waiting-V (From cut to WFD7 and WFD8, 'only from FEX-2612'); UYL1 and YZL1 deferred again (deferred-V33) |
| V34 | 20 | 5 | 11 | WFD17, WFD18, WFD19 kept staged as out of scope (FEX test internals and code names for D13.118's effect); WGD1 kept staged (the project note's own classification of FEX fixes); WGL1 decided from waiting-V, cut to 'can show' (one documented case); UXL2 (deferred-V29) folded; TUL1 and TUL2 deferred again until V35 |
| V35 | 30 | 5 | 2 | none to its own lines; TUL1, TUL2 (deferred-V34) and UYL1 (deferred-V33) folded, and the doubled D17.50 the tool wrote in TUL1's and TUL2's From (both premises held as D17.50) removed by hand (L13.76, L13.77); YZL1 deferred again (deferred-V35, waits for YZD3 in V36) |

## Wave 6 (V36–V42), 7 Dec

- **Result:** 164 folded, 14 held as standing lines, 51 kept staged, 10 deferred (deferred-V36, deferred-V37), in the seven batches' commits, folded in the order V40, V39, V38, V41, V42, V37, V36 so that each batch's premises stood first (V36 with deferred-V35's YZL1); `chain check`, `chain verify` (20 pass, 3 need the network) and the 376 tests pass after each.
- **Budget:** weekly 57 % to 59 % for the whole wave, agents and folds, MEASURED by `token_counter.py limits --probe` (06:58 UTC).
- Seven Opus/high agents, launched by resume 6 (weekly 57 %, MEASURED), with wave 5's prompt and lessons.
- **Lessons:** Direct3D 9- and 8-only lines are kept staged as out of scope in every batch (VCD4–VCD6, VKD17–VLD6, VID10, VID14); the wave's seven DXVK batches overlap one another, so each batch after the first is checked against the lines the earlier ones folded and cut to what they lack (VND1, VND3, VND6, VND18, VND22, VND24, QFD3) or held (VHD9, VND19, VND23, VED2); a logic line whose premise was kept staged gets a standing premise in its From (VEL2, VHL1, VJL1); a mechanism of GameNative's limiter not shown at a source is not written (VML3, VML5).

| Batch | Folded | Held | Kept staged | Lead's changes |
|---|---|---|---|---|
| V40 | 23 | 0 | 11 | none; the 11 Direct3D 9 and 8 lines (VKD17–VKD21, VLD1–VLD6) kept staged as out of scope, as VCD4–VCD6; D14.107 partly replaced (the option `d3d11.ignoreExplicitFlush` came with 6fd968e9, 3.2, not c276b56b; checked with `git log -S`), STALE-FIXED row |
| V39 | 30 | 0 | 4 | VID10 and VID14 kept staged as out of scope (Direct3D 9 only, as V40's); VJD2 and VJD8 cut by the agent against V40's D14.223, D14.220 and D14.227 |
| V38 | 17 | 1 | 16 | VHD9 held as D14.249 (V39's VID16: the same two flags; VHD9 adds only a function name); twins in V42, V45 and V47 added to twins-V.tsv |
| V41 | 30 | 0 | 4 | none; commit dates and first tags of 85d52ccb, c678e8c8, 89ebabd8, 99f11793 and 86a2a2ed checked with git |
| V42 | 27 | 3 | 4 | twins of lines folded earlier in the wave: VND19 held as D14.276 and VND23 as D14.266; VND1, VND3, VND6, VND18, VND22 and VND24 cut to what D14.249, D14.257, D14.227, D14.261, D14.292 and D14.245 lack; VND12 kept staged as code names for D14.262's rule (as VED16); D14.158 partly replaced (124 Direct3D 9 profiles and 261 in all, recounted by block), STALE-FIXED row |
| V37 | 12 | 9 | 6 | QFD3 cut to the pull-request template (the bug form's tick box is D14.263); VED2 held as D14.313 (with D14.333); seven logic lines deferred (deferred-V37) until their premises in V43, V45 and V47; a STALE-FIXED path corrected (D14.158 is on link 14's third page) |
| V36 | 25 | 1 | 6 | VEL2, VHL1 and VJL1 given standing premises for VED16, VHD7 and VJD3 (kept staged); VML3's and VML5's mechanism of GameNative's limiter written from D7.64 and VMD16 (gating acquire is unread); VHL3's 'the one DXVK switch' cut; YZL1 (deferred-V35) folded as L14.70; UUL2, JHL1 and VIL2 deferred (deferred-V36: UUD9, JHD2, VIO2) |

## Wave 7 (V43–V49), 7 Dec

- Seven Opus/high agents, launched by resume 7 (weekly 59 %, MEASURED at 07:01 UTC), with wave 6's prompt and lessons.
- **Result:** 145 folded, 29 held as standing lines, 71 kept staged, in the seven batches' commits, folded in the order V46, V44, V47, V45, V43, V48, V49 so that each batch's premises stood first (counts from `chain fold`'s own last lines); 8 lines wait in `deferred-V49.jsonl` and earlier files (UQL1, TGL2, UCL1, TKL1, VIL2, UAL1, TZL1, TZL2) and 6 in `waiting-V.tsv` (NUL1 was decided in V48); 1,043 staged lines are left in the inbox (STAGED.json); `chain check`, `chain verify` (20 pass, 3 need the network) and the 376 tests pass after each.
- **Budget:** weekly 59 % (07:01 UTC) to 61 % (07:34 UTC) for the whole wave, agents and folds, MEASURED by `token_counter.py limits --probe`: 2 points, under the wave's 4. Tranche 2 has used 49 % to 61 %, 12 of its 28 points; waves 8-10 (V50-V69) need about 6 more (ESTIMATED).
- **Lessons:** link 14's first page (`14-dxvk.md`) is full with no reserve left, so a mark on one of its old lines cannot be written there: `oneway.py B 14-dxvk.md` moves such marks onto the new line only ('Refines ID: note.'), adding rows to `lead-B.jsonl`; run it after `lead-fold.sh dry` whenever a batch marks a line of a full page (`chain plan` shows them), then dry again. The write prints 'written:' on its first line: read it before recording the batch (V45's first write stopped and wrote nothing, and e4723ff recorded it as folded before 4e3d68c did). A statement taken from a note is checked against the code: ZAD22's DXGI_ERROR_DEVICE_REMOVED is DXGI_ERROR_DEVICE_RESET in every source file; ZDD19's 1999.99 is the code's own 999.99; ZDD21's 'sorted by refresh rate since 2.5' is Direct3D 9's change; XOL2 rests on a misreading of the shader-cache name. A count from a clone fetched later than the line's date is not written under that date (YZD6). An agent's hold of a line that a later line rests on goes to the later line as a standing premise (ZBL2 on D14.251).

| Batch | Folded | Held | Kept staged | Lead's changes |
|---|---|---|---|---|
| V46 | 17 | 3 | 14 | ZDD18's second part (the phone's two heaps reported unedited) cut, as its figures are not in its source; ZDD21's mark note corrected (DXGI sorts modes by width, height, then refresh rate: `dxgi_output.cpp` at the pin); the 11 Direct3D 9 and 8 lines kept staged as out of scope; commits 29425878, 4277b7e, 116d488f, deed3379, ab005912, acb57492 and 5868b067 checked with git |
| V44 | 10 | 13 | 11 | none; YBD17's acquire gate and X11 route checked in GameNative's `XServerScreen.kt` at 9b6794910 (the shim and the vblank grid are PR #2327's and #2484's words, in its verification file); ZAD22 written with the code's DXGI_ERROR_DEVICE_RESET (the report's DEVICE_REMOVED is in no source file); commits 2f39ae79, 343eba69, e8f3d9b0 and 51569944 and the six relaxed-barrier profiles checked with git |
| V47 | 24 | 1 | 9 | YZD6's branch count cut (it came from a clone fetched on 7 Dec, not 2 Dec; report 16 names the four branches); ZFL1 (deferred-V37) folded with its premise ZFD12; UUL1 deferred to V48 and the rest of deferred-V36 and deferred-V37 carried in deferred-V47; commits 05fb634f, 3a57d414, 5d62622c, 27539fc8, c72c6ec6, 8c1063b5, a16c8613, 8b67ef72, 1015c599, 626ca91f, a9bdb298 and 23b07e9b, the history counts and Proton 11's pin 4ea31ab2 checked with git; GameNative's manifest (updated 25 Nov) read for ZFD10 and ZFD12 |
| V45 | 22 | 2 | 12 | written in a second pass (the first write stopped: link 14's first page had no reserve left for seven marks, so nothing went in, though e4723ff recorded the batch); the seven marks on that page (D14.10, D14.41, D14.32, S14.6, D14.7, L14.3, L14.15) are written one way, as 'Refines ID: note.' on the new lines only, so the full page takes no bytes. ZBD7's tier-rules part cut (V46's ZDD5 folded the same rules first); ZBD18 given the `dxvk.lowerSinCos` override the code applies; ZBL1 and ZBL2 (deferred-V37) folded with their premises, ZBL2 resting on D14.251 in place of ZBD13 (kept staged: compiler pass order); commits 619b9b12, 565ec7e0, c100d30b, f1718839, 9c0dec9f, fcc91dc8, aeb0f217, bf06654a, 1b16af97, 60e04503 and ed9ffa65 and the dxbc-spirv pin ffb2ce3 checked with git |
| V43 | 21 | 5 | 12 | VOL1, VOL3 and VQL2 (deferred-V37) folded with their premises; XOL2 kept staged (it rests on a misreading: the shader-cache name hashes only the executable's name, D14.273 and D14.55, checked in `dxvk_shader_cache.cpp`); eight marks on link 14's full first page written one way; link 14's page 6 opened; commits 7b2c3c2d, 02d97846, bdf4cb76, d4f25c81, 4a92b92f, ac17d5f9, 60bf1f9e, 57d5a1e4, 552470de, 0e9efa51, 3902edbe, 43178ea8, a248e216, 736e80be, 7e03c549, 866228a3, 0cfe0898, 9157dcc0, c42bd323, d6e0e947 and 3200bb10 and the v2.5 to v2.7 tagged commits checked with git; `findProfile()` catches only `std::bad_alloc` (D14.159 partly replaced) |
| V48 | 23 | 3 | 9 | NUL1 (waiting since V10) folded by the lead with its premise NUD3, its 'only logged' made exact (the title validation's answer also decides whether the activation marker is deleted: `PluviaMain.kt` at v1.4.1; a refusal shows the user nothing); UUL1 (deferred) folded with UUD2 and UUD3; JVD2's date set to the commit's (ea4ffc95b, 12 Mar 2026 UTC); UAL1 deferred to V50 (UAD1); GameNative commits 38e7181fe, 1913701e9, b66eb999d (not on master), f8f8182bb, 0352ca8, 8cfa78c37, 973d31f1f, 44dced02b and the five of v1.4.1's pull requests checked with git, and Mesa's 825523d2ea and 64adb6a1bf |
| V49 | 28 | 2 | 4 | UUL2 and JHL1 (deferred-V36) folded with their premise UUD9; UGD18 cut to what V48's UFD11 lacks (the per-bucket headroom and status fields, `0352ca8`); KMD5's 'run 18' cut (in neither source); TZL1, TZL2 and UAL1 deferred to V50 (TZD1, TZD2, TZD5, UAD1); the four OpenGL lines kept staged as out of scope; GameNative's `ContainerUtils.kt`, `XServerScreen.kt` and `manifest.json` (7db6dde3a) read at v1.4.1 |

## Wave 8 (V50–V56), 7 Dec

- Seven Opus/high agents, first launched by resume 7 at about 07:40 UTC and stopped before they finished (the owner interrupted that session; V50 had decided 9 of its 34 lines, V51 10, V52 6, V53 9, V54–V56 none, each file ending on a whole line); relaunched by resume 8 (weekly 62 %, MEASURED at 07:42 UTC) with wave 7's prompt and lessons, each carrying on from the first undecided line.
- **Result:** 181 folded, 25 held as standing lines, 29 kept staged, in the seven batches' commits, folded in the order V51, V53, V54, V50 (resume 8), V55, V52, V56 (resume 9) so that each batch's premises stood first (counts from `chain fold`'s own last lines); 15 lines wait in `deferred-V56.jsonl` (14 Dolphin and GameNative logic lines for V57–V64, VIL2 for V67), and TQL1, QOL2, UFD6 and UFD8 in `waiting-V.tsv` (KVL1 and TCL5 were decided in V55 and V52); 837 staged lines are left in the inbox (STAGED.json); `chain check`, `chain verify` (20 pass, 3 need the network) and the 376 tests pass after each.
- **Budget:** weekly 62 % (07:42 UTC) to 64 % (08:27 UTC) for the relaunched agents and all seven folds, MEASURED by `token_counter.py limits --probe`: 2 points, under the wave's 4. Tranche 2 has used 49 % to 64 %, 15 of its 28 points; waves 9 and 10 (V57–V69) need about 4 more (ESTIMATED at 2 a wave).
- **Lessons:** a fold can push an older line out of the search's top 10 (V55's flicker lines moved L6.3 to rank 11 for 'flickering', recall case R23, which the tests require): read the test output, not only its last line, and fix the ranking, never the case; the search now raises a line by the lines that rest on it (`SEARCH_RESTING`, kit/f7kit/chain.py). A hash quoted from an outside repository's moving branch goes stale (nxnative's `main` moved on from JRD1's `8efc673d`): cite the branch and read date. A list of logs needs each log and line in its source cell, not the folder, and each log's own date (TCD5). A waiting logic line whose premises have since folded is written on the standing IDs (TCL5 on D18.222, D18.223, D18.200, L6.14), not on staged IDs alone.

| Batch | Folded | Held | Kept staged | Lead's changes |
|---|---|---|---|---|
| V51 | 19 | 4 | 10 | KCD16 kept staged (Banana Native's alias internals: D3.9 holds the fallback; reports 07 and 11 disagree on the header and neither read the code); KCD19 kept staged (two outside readings of the licence, unchecked, add nothing to D18.37); KBD12 and KBD13 wait as twins of TXD3 (V54) and TSD9 (V53), in `twins-V.tsv`; XTL2 deferred to V53 (XTD4, XTD6); Dolphin 847ac88a (27 Nov, in no tag; tag 2609 only declares `forceMaxGpuClocks`) checked with git |
| V53 | 34 | 2 | 0 | XTL2 (deferred-V51) and UQL1 (deferred-V03) folded with their premises XTD4 and XTD6 (D18.261, D18.262); three source cells corrected (the verification files' rows sit under 'Claims' or under no heading, not 'Verdict table'): the first write stopped on them and wrote nothing, so `lead-fold.sh` now prints the fold's problem lines; TYD1 cut to the Balanced preset (its Full vegetation part is D3.62); TSD6 and TQD24 written from their verification rows (the later #338 log's 54,322 maps; the frame-rate hold is already in v0.3.54); TMD3's span default written from v0.3.54's switch table (100 with the ADPF clock floor, else 0) |
| V54 | 30 | 5 | 1 | UCL1 (deferred-V08) folded with its premise UCD1; TXD5 held as D18.247 (KBD17, V51) and KBD13 (V51) held as D18.279 (TSD9, V53); YPD5 folded, not held (D18.99 lacks the arena's 418.5 MiB, 2,889 carved and 144,582 reused); TXD19's commits 56c96aa5 and bbad2c10 read in v0.3.54's own `frame-rate.md` (the public mirror); link 18's page 5 opened |
| V50 | 30 | 2 | 5 | TZL1, TZL2 and UAL1 (deferred-V49) folded with their premises; KBD12 (V51) held as D18.299 (TXD3, V54; its image and heap figures are D18.300); KQL1 kept staged (its premise KQD14 is kept staged in V55); TCL7 names B18.7 as rejected (its first write stopped on it and wrote nothing); KSL1 deferred to V55 (KSD1, KSD2) and VIL2 carried on (V67's VIO2) in `deferred-V50.jsonl`; TSD47 marks D16.88's levels 1 to 4 partly replaced (0 to 4: GameNative's driver constants and Samsung's quoted reference); GameNative's #2297 (payload 20261031.2), #2313, `PowerManager.kt`, `Container.java` and `PresentExtension.java` read at v1.4.1 |
| V55 | 28 | 3 | 4 | KVL1 (waiting since V06) folded to link 6 with its premise KVD8; KQD7 held as D18.325 (KUD2, V54); KRD15 written from Banana Native's memory.md at v0.3.54 (lines 681–692, read by the lead): the fixed limit was 512, then 1,536, then 3,072 MiB, and `DM_VK_IMG_PSI=0` makes the eighth-of-RAM reserve permanent again on phones of 12 GB or less, not v0.3.1's whole rule; fps/06 section 1 added to its source (D18.105's figures); KTD22's 62.2 s cited to dossiers.json U19; KSL1 carried to V56 (KSD2 is there) with VIL2 in `deferred-V55.jsonl`; the new flicker lines pushed L6.3 to rank 11 for 'flickering' (recall case R23, required), so the search now raises a line a little by the lines that rest on it (`SEARCH_RESTING` 0.06; 0.05–0.08 reach 47 of 52 cases, none lost) |
| V52 | 32 | 0 | 5 | TKL1 (deferred-V28) folded with its premise TKD1; TCL5 (waiting since V06) folded on TCD9 and the lines now standing for its other grounds (D18.222, D18.223, D18.200, D7.85, D7.86, L6.14); TCD9 folded with only what its twin TDD8 (D18.222, D18.223) lacks; TGL2 (deferred-V05) kept staged with TGD12 (the governor's variant fits no current build; B18.7 rejected); TCD5's five prewarm end lines read in the logs (190 under M, 7 left out in each) and cited by log and line, the 3 Dec list named as the title warm-up's, not run A's; JRD1's hash dropped (nxnative's `main` is now `abf383b4`) and JRD1, JRD2 cite the READMEs the lead read again; THD7 folded as dated snapshots of the commit count D18.95 gives newer |
| V56 | 8 | 9 | 4 | KSL1 (deferred-V50, carried by V55) folded with its premise KSD2; KSD2's v0.2.0 date cited to report 13/01 section 1.2; 14 of the agent's logic lines and VIL2 wait in `deferred-V56.jsonl` for their premises in V57–V64 (VIL2: V67's VIO2); QTL1 held as L19.23, whose text is right (the staged opening 'every CPU-side wait off by default' is not: `SyncOnSkipIdle` defaults to true); QJD7 read in Dolphin's `Mixer.cpp` lines 609–621 at the pin; KQD16's kit files and NTD1's pool rule read at their lines |

## Wave 9 (V57–V63), 7 Dec

- Seven Opus/high agents, launched by resume 9 (weekly 64 %, MEASURED at 08:27 UTC), with wave 8's prompt and lessons; all seven batches are Dolphin lines (link 19).
- **Result:** 117 folded, 23 held as standing lines, 111 kept staged (most as Dolphin internals out of scope), folded in the order V61, V58, V59, V60, V57, V62, V63 so that each batch's premises stood first (counts from `chain fold`'s own last lines); every waiting Dolphin logic line of V56 is folded but for the four whose premises are in V64; QOL2, UFD6 and UFD8 left `waiting-V.tsv` (TQL1 waits for V66); 697 staged lines are left in the inbox; `chain check`, `chain verify` (20 pass, 3 need the network) and the 376 tests pass after each.
- **Budget:** weekly 64 % (08:27 UTC) to 66 % (08:52 UTC) for the seven agents and seven folds, MEASURED by `token_counter.py limits --probe`: 2 points, under the wave's 4. Tranche 2 has used 49 % to 66 %, 17 of its 28 points; wave 10 (V64–V69) needs about 2 more (ESTIMATED).
- **Lessons:** batches of one note's lines restate each other across batches (QTD27 and QUD25, QVD22 and QOD7, QZD3 and QWD20, QZD8 and QOD14, QZD10 and QWD19): fold the batches in the order that lets the later twin be held as, or cut to what it adds to, the earlier one, and fold a batch whose line is held as a staged twin after that twin's batch. On Android Dolphin's cache folder is the app's external cache folder (`SetCacheDirectory`), not the user folder's Cache/ (QUD15, QVD20). The Dolphin clone has both a tag and a branch named 2609: read versions at `refs/tags/2609`. A waiting logic line can be overtaken by its own batch's data (QYL1 against QYD18): read it again before it folds.

| Batch | Folded | Held | Kept staged | Lead's changes |
|---|---|---|---|---|
| V61 | 29 | 4 | 4 | QWL2, QWL3 and QYL2 (deferred-V56) folded with their premises QWD12, QWD13, QWD15 (here) and QYD10 (D19.254); the other 12 carried on in `deferred-V61.jsonl`; checked by the lead in the Dolphin clone: neither hotkey commit (`98c229ef`, `f0ef8001`) is in tag 2609, so QWD6 writes the opposite of its staged line (2609b most likely has no hotkey wake-ups); QWD20's merges 6b78bcf3 (PR 15071, 2 Dec) and 1c5badad (PR 15050, 29 Nov); QOD21's 0x80320027 decodes to 0.800.39 and the dialog shows only name and version (`SettingsFragment.kt` line 323); QWL3's launch route only on a newly created `MainActivity` (line 80); link 19's next page opened |
| V58 | 21 | 2 | 13 | QUL1 and QWL1 (deferred-V61) folded with their premises QUD9, QUD13, QUD14 (here) and QWD7, QWD8 (V61); 10 carried on in `deferred-V58.jsonl`; QUD15's `.uidcache` corrected to the cache folder (on Android the app's external cache folder, `SetCacheDirectory`, `MainAndroid.cpp` line 376), not the user folder; read by the lead in the clone: `GX_PIPELINE_UID_VERSION` 8 at `refs/tags/2603` and 9 at `refs/tags/2609` (the clone also has a branch named 2609: use the tag ref), 4fb368cf and 8c1f30bb not in tag 2609, the EFB access, bounding-box, perf-query and clear-byte defaults |
| V59 | 11 | 6 | 18 | QUL2 (deferred-V58) folded on QUD35 and D19.142 (its QUD2 is held as D19.142 and its QUD39 kept staged, out of scope); 9 carried on in `deferred-V59.jsonl`; QUD25 cut to what QTD27 (V58) lacks (the swap mutex, the 'now' case, the pacing commits authored 27 Oct 2025 and first in 2512); read by the lead: `NUM_COMMAND_BUFFERS` 8 and `NUM_FRAMES_IN_FLIGHT` 2 (`Constants.h`) |
| V60 | 19 | 1 | 16 | QOL2 (waiting since V08) folded on QOD11, QVD16 (here) and QOD23 (V61), its staged 'C5 cool-start rules' left out (a fold breaks the timing, not the heat); QVL1 (deferred-V59) folded with QVD18 and QVD19; 8 carried on in `deferred-V60.jsonl`; QVD22 held as QOD7 (V59); QVD20's cache path corrected for Android; QVD21 cut to what QUD14 (V58) lacks |
| V57 | 11 | 3 | 22 | UFD6 (waiting since V19) folded to link 11 as D11.275 from the S25+ kernel mirror read by the lead (`kgsl_pwrscale.c` lines 491–507: the AB vote drops at the lowest step under either the heat cap or the PM QoS cap); UFD8 held as D11.87 (its send condition, the GMU thermal-mitigation flag, is set from the A830 entries' own feature list, `adreno_gen8_hwsched.c` lines 713–714, so the profile is always sent); QGD8 held as QOD18 (V60); QGD6 kept staged out of scope, as QUD37 (V59); QTD2's gate flag '-1447' is the cpu log's file name, not a UTC offset; 8 carried on in `deferred-V57.jsonl` |
| V62 | 17 | 3 | 14 | read by the lead in the clone: c73dde21 is in tags 2606 and 2609, not 2603 (QYD12); tag 2609 builds with compileSdk and targetSdk 37, minSdk 24, NDK 30.0.15729638 (QYD9); GNN.ini and GN7.ini as QWD26 quotes them; QYD5 kept staged (its 934 and 132 do not reproduce at the pin); QPD5 kept staged with QTD14 (V57, out of scope); 8 carried on in `deferred-V62.jsonl` |
| V63 | 9 | 4 | 24 | QYL1, QYL3 and QZL1 (deferred-V62) folded with QYD18, QYD20, QZD9 and QZD10; QYL1 rewritten on standing lines (it named QYD2, kept staged in V62, and called `a95137ad` master-only, which QYD18's reading of the 2609 progress report contradicts: 2609b carries the save-state LZO and FIFO-log bounds, most likely not `f5438ce0`); QZD3 held as D19.283 (QWD20); QZD8 held as QOD14, its menu-pause clause unconfirmed in `MenuFragment.kt`; QZD10 cut to what QWD19 lacks (read in `EmulationActivity.kt` line 262 and `EmulationFragment.kt` lines 191–197); link 19's next page opened; 5 lines carried on in `deferred-V63.jsonl` (UTL1, UPL1, KGL1, XTL1 for V64; VIL2 for V67) |

## Wave 10 (V64–V69), 7 Dec

- Six Opus/high agents, launched by resume 9 (weekly 66 %, MEASURED at 08:52 UTC), with wave 9's lessons in a general form, as the batches mix the heat logs, the GPU and kernel, DXVK, FEX, Mesa and the source pool.
- **Result:** 115 folded (most of them open items: 272 to 361), 34 held as standing lines, 40 kept staged, folded in the order V69, V64, V66, V65, V67, V68; every deferred and waiting line of tranche 2 is decided (`waiting-V.tsv` is empty, and no deferred file holds a line still to fold); 548 staged lines are left in the inbox, each kept staged with its reason; `chain check`, `chain verify` (20 pass, 3 need the network) and the 376 tests pass after each.
- **Budget:** weekly 66 % (08:52 UTC) to 67 % (09:15 UTC) for the six agents and six folds, MEASURED by `token_counter.py limits --probe`: 1 point.
- **Lessons:** an open item whose twin is a chain line but whose expectation differs keeps the other expectation as an edit of the chain line's We expect cell, attributed to its real source (KTO1 into O9.36; the stager's inference, not the report's). A staged open item the stored logs already answer is a data line waiting to be staged, not a fold (YRO1). Links 2 and 5 have no open-item table: their open items go to link 9.

| Batch | Folded | Held | Kept staged | Lead's changes |
|---|---|---|---|---|
| V69 | 1 | 0 | 12 | ZBO1 folded to link 14 as an open item, narrowed to Turnip V30's storage-buffer alignment and the extension (the phone's 1 Dec log already reads 'storage alignment 64' on .39, line 164; read by the lead with Mesa's `5b50f229f0` of 15 Jun 2025 and D11.248); the 12 kept staged are about the repository's own notes, an unchecked Gemini claim (KLD3) and Mesa internals of a laptop GPU (UJD24) |
| V64 | 29 | 3 | 6 | UTL1, KGL1 and XTL1 (deferred-V63) folded with their premises UTD1, UTD2, KGD5 and XTD1; UPL1 folded on D10.259 in place of UPD7, which V64 keeps staged as D10.259's twin; NND15 kept staged (an unread headline about Google's Pixel 11 bears on nothing on this phone); UPD6's line range read by the lead at AOSP's android16-release (`updateUseAngle`, lines 1681–1684); KGL1's texture path checked against report 02 and D19.37 (Reborn's `User/Textures/GN7E69` goes to Dolphin's `Load/Textures/GN7E69`); VIL2 carried on in `deferred-V64.jsonl` for V67 |
| V66 | 18 | 8 | 9 | TQL1 (waiting since V08) folded to link 7 with TQO1 (here) on D7.168's 16 GB tier; KTO1 held as O9.36, whose expectation now also names the reason for the opposite one (`0x80320027` is an earlier build of the 512.800 branch whose `0x80320048` has the fault, with the same 32 push descriptors: D6.70, D6.52), as a lead edit; UFO2, UGO2, UGO5 and KCO1 kept staged as answered at the desk (their answers are in the hold reasons, for data lines later); four open items moved to link 9 (links 2 and 5 have no open-item table) |
| V65 | 24 | 5 | 5 | all open items (295 to 319); folded as the agent decided, its four held twins folded in the same run (JDO1 as JAO3, JDO2 as KZO3, JCO5 as JBO1, JAO7 as KZO2) and its staged references written as their chain IDs (QAD39 as D18.55, QAD36 as D5.104, HD62 as D20.11); five kept staged as answered by the phone's own reads (D11.107, C11.14, D20.13, D18.95, D20.67); three pages opened (links 7, 10 and 20 each continue on a new page) |
| V67 | 25 | 9 | 1 | VIL2 (carried in the deferred files since wave 6, V36) folded with its premise VIO2, whose It decides cell names chain lines, not VIL2, so the two do not wait on each other; staged texts corrected at their sources by the agent (QUO1's menu path Graphics Settings › Advanced › Show Statistics; VMO1's log line in every DXVK release from v2.0, not 2.5; exact log strings for KRO1, JHO1, VKO1); VLO1 kept staged (Direct3D 9); a page opened (chain/18-banana-native.6.md); every deferred and waiting line of tranche 2 is now decided |
| V68 | 18 | 9 | 7 | folded as the agent decided, with its source corrections (QEO2: the machine field cannot tell ARM64EC from x86-64; QEO1: the fork is whitebelyash/mesa-tu8; VNO1: DXVK logs no trace route; VNO2: the GiB format is DXVK 2.7 and later); YRO1 kept staged as answered by the stored logs, which the lead read again with `f7 maps log`: runs A, E and A2 peaked at 33,247, 32,858 and 32,887 real maps (50.7, 50.1 and 50.2 % of the assumed 65,530), just past Banana Native's 50 % step, though none of the three logs has the hold's line (it logs only when a speculative compile is held, and the warm-up had ended); no chain line holds these peaks, so a data line from the three logs waits to be staged (it refines D18.72, whose 'hold not reached in a log' is about the warm-up) |

## Tranche 2 closed, 7 Dec

- **Result:** all 69 batches (V01–V69) folded in ten waves: 1,518 folded, 294 held as standing lines, 538 kept staged with their reasons (the sums of the batch rows above); 548 staged lines are left in `chain-inbox/` (STAGED.json), none of them waiting on a premise.
- **Budget:** weekly 49 % (03:27 UTC) to 67 % (09:15 UTC), MEASURED: 18 of the tranche's 28 points.
- **Found on the way, not yet in the chain:** (1) the stored logs of runs A, E and A2 peak at 33,247, 32,858 and 32,887 real memory maps, 50.1–50.7 % of the assumed 65,530 (`f7 maps log`; V68's YRO1): a data line to stage, refining D18.72; (2) four open items answered at the desk, whose answers sit in their hold reasons for data lines later (V66: UFO2, UGO2, UGO5, KCO1).
- **Next:** steps 6 and 7 of the merge plan (two full checks of each folded link, then the synthesis) are separate tasks.
