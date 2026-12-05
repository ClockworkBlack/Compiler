# 01: The Fold 7 runs of 3–4 Dec (RD, RL, RC, RO lines) and the village-encoder analysis (SD, SL, SC, SO lines)

*The reviewer's report of 5 December 2026, as written, kept as the evidence behind the fixes. Only its scratch paths were shortened. This session read each finding again at its source before changing anything; the [README](README.md) says what changed and which findings were not taken up, and why.*

Reviewed 5 Dec 2026.

**Sources read**
- **Logs.** All in `research/12-fold7-heat-fix/logs/`, written `logs/` below:
  - **W:** `2026-12-03-204735-fold7-oot-title-warmup.log`.
  - **A:** `2026-12-04-013335-fold7-oot-run-a.log`.
  - **E:** `2026-12-04-030731-fold7-oot-run-e-cooler.log`.
  - **The three dumps:** `2026-12-03-thermalservice.txt`, `2026-12-04-0214-thermalservice-after-run-a.txt` and `2026-12-04-0342-thermalservice-after-run-e.txt`.
  - **Other files there:** `2026-12-03-meminfo.txt`; the run A and run E notes; the 2 Dec 16:24 hot-start log and its digest.
- **The inbox folder,** written `inbox/` below: `chain-inbox/2026-12-04-fold7-runs/` (README.md, data.md, logic-and-conclusions.md, open.md, timeline.tsv, readings.tsv, charging-events.tsv, make_timeline.py).
- **The Sonnet folder:** `chain-inbox/2026-12-04-sonnet-max-research-village-encoder/` (README.md, village_analysis.py). I ran the script on a copy with `python3 -I -B`.
- **The queue slice,** written "queue slice" below: `chain-inbox/2026-12-04-queue/chain-inbox-2026-12-04-fold7-runs-link5.md`. It holds the QA twins.
- **Other repository files:**
  - `audit/2026-12-04-grading/03-platform-heat-measurement.md`;
  - `research/12-fold7-heat-fix/` 01-log-analysis.md §7 and 07-power-budget.md;
  - the evidence files W5 and L2;
  - `research/13-banana-native/06-bleeding-edge.md`;
  - `banana/withdrawn/README.md` and patch 0005;
  - `banana/research/2026-12-02-build3/README.md`;
  - `kit/f7kit/heatlog.py`.
- **Banana Native clone at v0.3.54:**
  - `dm/gfx/vk_android/vka_enc.c` and `vka_perf.c`;
  - `android/app/src/main/java/dev/nxnative/android/MainActivity.java` and `LogProvider.java`.
- **Web:**
  - Samsung's S25+ device tree: `raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/main/kernel_platform/msm-kernel/arch/arm64/boot/dts/samsung/pa/pa2q/pa2q_kor_singlex_w00_r10.dts`;
  - Banana Native issue #683, read through the Gitea API on git.eden-emu.dev.
- **My own parser of the raw lines.** It is independent of the kit, in a scratch file (`myparse.py`), not kept.
  - It checked **all 976 rows of timeline.tsv field by field**: 18 value fields, the cap and the clock.
  - It found **0 mismatches**. The clock is a rebuilt value: see F8.

## Counts

| Verdict | Data lines |
|---|---|
| primary-ok | 30 |
| repo-ok | 11 |
| drift | 2 |
| wrong | 6 |
| stale | 0 |
| unverifiable | 4 |

These are 53 data lines: RD1–RD43 and SD1–SD10. Five of the six "wrong" lines are right in every figure but one clause.

## Every data line

| ID | Verdict | Checked at | Note |
|---|---|---|---|
| RD1 | primary-ok | `logs/2026-12-03-thermalservice.txt`:33, 35 | Thresholds and headroom list exact; (T − 15)/30 fits every step; the same in both later dumps |
| RD2 | primary-ok | same file:32 | BAT NaN ×5, 55.0, 85.0 |
| RD3 | wrong | same file:10, 18, 27, 33; pace lines of W, A, E | Readings right, rule wrong: rising, status 1 came at 40 °C (headroom 0.84); 38.7 °C at status 1 is the cooling side (F2) |
| RD4 | unverifiable | — | The doctor bundle of 3 Dec 20:45 is not in the repository |
| RD5 | primary-ok | `logs/2026-12-03-meminfo.txt`:1, 3, 15, 16, 53 | All figures match; 4,330,752 kB = 4.13 GiB. The `/proc/swaps` refusal is not in this file |
| RD6 | repo-ok | `inbox/charging-events.tsv` note | 4,032,812 µA as stated; the owner's terminal is not stored |
| RD7 | repo-ok | `inbox/readings.tsv` RR3 | 4,706 MiB at 01:28 as stated; "left" (swap surviving a restart) is an inference (Leads 1) |
| RD8 | primary-ok | 500 status-0 pace lines of W, A, E | Every count and range reproduced (234, 32, 29, 25 lines). W also shows 2,918 / 3,283, 3,321 / 4,089 and 3,532 / 4,281 on 1–3 lines |
| RD9 | primary-ok | E lines 4767–10618 (03:14:34–03:24:59) | 355 (314 of 322), 19 and 126 lines (900 ×93, 967 ×21, 832 ×12 at 0.77–0.79) all reproduced |
| RD10 | primary-ok | title rows of W, A, E | 160 / 1,200 MHz with the floor at 0 % on 82 of 84, 124 of 126 and 39 of 41 title rows |
| RD11 | primary-ok | W:501; A:460; E:465 | As quoted; E also 3,288 of 3,478 in 3.5 s; no "(prewarm)" compile line in any of the three |
| RD12 | repo-ok | `inbox/charging-events.tsv` 02:42–02:43 | 3.9–4.0 A at 4.17–4.20 V, 33.1–34.1 °C, `hvc:true` |
| RD13 | repo-ok | `inbox/charging-events.tsv` | 8 drops from 02:41:00 to 02:41:38 |
| RD14 | repo-ok | `inbox/charging-events.tsv` | 34.1 → 25.2 °C as stated; the rest draw also read 117 mA (02:44:18), above the line's 63–90 |
| RD15 | repo-ok | `inbox/readings.tsv` RR6 | Headroom fits (29.1 − 15)/30. Unplugged at 02:43:47, so about 17 min of rest, not 15 |
| RD16 | repo-ok | `inbox/readings.tsv` RR2 | (34.3 − 15)/30 = 0.64 |
| RD17 | drift | A lines 540–2280 | The log reads 0.76–0.80 first, 0.71–0.74 from 01:35:38 and its first 0.70 at 01:41:18; "0.72–0.74" is the overlay's figure (F7) |
| RD18 | primary-ok | A line 2249 (01:43:23) | 0.70 at 01:43:23. The 21.1 °C room figure is from 21:18 on 3 Dec |
| RD19 | primary-ok | A lines 2608, 2745, 2905, 4428 | 0.71 at 01:44:13; status 1 at 0.84 (+10 s), status 2 at 0.92 (+35 s), status 3 at 1.00 (01:47:08) |
| RD20 | primary-ok | A pace lines 01:47:08–02:14:46 | 331 lines at 0.94–1.03; GPU cap 607–734 on 287. 1,996 / 1,958 on 175 lines, 1,785 / 1,689 on 106. The run A notes give narrower ranges |
| RD21 | wrong | A rows at status 3 with 1,000–1,100 draws (126) | Every median reproduced. "576 render passes" are pass calls; the log's own replay lines read 286 render passes (F1) |
| RD22 | wrong | A rows at status 3 with 3,200–3,400 draws (191) | Every median reproduced. "1,869 render passes" are pass calls; the replay lines read 933 (F1) |
| RD23 | primary-ok | floor field: 366 play rows of A, 359 of E | `KGSL 100 % (0)` on every play row |
| RD24 | primary-ok | A lines 412, 2827, 11521, 17355 | 1,090; 5,190; 3,610 → 6,878 as stated. The swap-in-use peak, 8,876 (line 2827), is not mentioned |
| RD25 | primary-ok | `logs/2026-12-04-0214-thermalservice-after-run-a.txt`:10–27 | Status 3; skin 45.0 cached / 42.0 now; AP 50.3 / 43.0; battery 32.7 / 36.4 |
| RD26 | repo-ok | `inbox/readings.tsv` RR5 | As stated; the twin table's 28 % vs 40 % arithmetic holds |
| RD27 | primary-ok | `logs/2026-12-04-run-a-notes.md` | The owner's note at 1:57 as quoted |
| RD28 | repo-ok | `logs/2026-12-04-run-e-notes.md` | As in the notes; the model name "BR62" and the manual are not stored |
| RD29 | primary-ok | E line 244 | Headroom 0.60, battery 27 °C, 51 %; about 21 min of rest after the charge |
| RD30 | primary-ok | `logs/2026-12-04-run-e-notes.md` | Times as noted; one re-seat was "moved for a clearer air path" |
| RD31 | wrong | E lines 1735–10589 (03:11:29–03:24:54) | 162 lines; 28.8 / 29.7 fps; 27.0, 34.6, 26.1, 8.0, 0.6, 17.8 ms all reproduced. "565 render passes" are pass calls: 281 (F1) |
| RD32 | wrong | E lines 10647–14549 | 89 + 78 lines; 11.95 fps; 48.6, 83.7, 42.9, 41.3, 61.1, 94.0 ms reproduced. "1,820 render passes" are calls (909); "clocks at their top" overreaches (F1, F3) |
| RD33 | wrong | E overlay lines 979–13509 | During play the overlay's log lines read 15–24 °C (15 from 03:34), not 18–20 (F5) |
| RD34 | primary-ok | `logs/2026-12-04-0342-thermalservice-after-run-e.txt`:10, 23, 24, 27, 28 | Status 0; SKIN 31.7, AP 29.8, BAT 16.1, SUBBAT 25.6. "Under the cooler" is the notes' reading |
| RD35 | repo-ok | `inbox/readings.tsv` RR8 | As stated |
| RD36 | repo-ok | E line 244; RR7, RR8 | 51 % at 03:07 matches. 24 % comes from the 03:41:15 log, which is not stored; this log's last overlay line (13509) reads 28 % |
| RD37 | drift | E lines 407, 1244, 9555, 10432, 14454 | MemAvailable's low was 922 MiB (line 1244); 1,289 is the low of the `[mem] rss` lines only (F6) |
| RD38 | primary-ok | `logs/2026-12-02-162444-…log`:47; its digest | Start state, notice and out-of-memory close as stated; the last long frame at 84.15 s |
| RD39 | unverifiable | — | The owner's `dumpsys package` output (chat) is not stored |
| RD40 | unverifiable | — | The printed manual (the owner's photos) is not stored |
| RD41 | unverifiable | — | The owner's terminal (chat) is not stored |
| RD42 | primary-ok | v0.3.54 `MainActivity.java:1850`, `LogProvider.java:17` | Share log sends `home_this_game_s_newest_log`; logs live in `<external files>/logs/*.log` |
| RD43 | primary-ok | — | A line that records missing data; nothing in the folder measures those quantities |
| SD1 | primary-ok | script table 1; my parser | All seven period / recording pairs reproduced |
| SD2 | primary-ok | script table 2; my parser | Cycles a frame reproduced; they rise 4–8 % with the clock |
| SD3 | primary-ok | script output | Bins and line fit as stated |
| SD4 | primary-ok | script table 3; my parser | 83.7 = 16.4 + 0.7 + 10.2 + 43.1 + 12.5; encoder 61.0, `passes` 33.2 ms |
| SD5 | primary-ok | script table 3; my parser | Run A breakdown as stated; rightly says "1,868 calls" |
| SD6 | primary-ok | script output | 58.1 → 61.0, 40.9 → 43.0, 17.0 → 18.3 µs, 76.0 → 48.6 ms |
| SD7 | primary-ok | script output; my parser | Sampled clocks as stated (run E village: prime cores at 1,017 of 4,473) |
| SD8 | primary-ok | script table 8; my parser | Pairs per headroom bin as stated |
| SD9 | primary-ok | script output; E `[mem]` lines | Holds. Minor: run E's house swap ran from 21 MiB, with three windows under 3.4 GiB |
| SD10 | primary-ok | S25+ dts lines 756–763 (`limit,max_table`); all 976 windows | 17 distinct pairs, rows 1–17 of the table, none off it; run A alone shows all 17 |

## Findings

### F1. RD21, RD22, RD31, RD32, RL11: wrong: the "render passes" figures count pass calls, about twice the render passes the logs themselves report

- **Says:**
  - RD21 "13.9 of it in 576 render passes"
  - RD22 "31.8 of it in 1,869 render passes"
  - RD31 "10.8 of it in about 565 render passes"
  - RD32 "33.2 of it in about 1,820 render passes"
  - RL11 "more than half of it in render passes (1,822–1,869 a frame)"
- **Source (code).** Banana Native v0.3.54, `dm/gfx/vk_android/vka_enc.c:573`, puts five calls into the counted group: "i == E_vkCmdBeginRendering || i == E_vkCmdEndRendering || i == E_vkCmdBeginRenderPass || i == E_vkCmdEndRenderPass || i == E_vkCmdClearAttachments ? G_PASS".
- **Source (logs).** The logs count render passes themselves every 300 frames:
  - E line 12976 (03:34:33): "per frame 3082 draws, 908 render passes, 63 clears / copies (56 in a pass)";
  - A line 4472 (the house, status 3): "per frame 1046 draws, 291 render passes".
- **Medians of those replay lines:**

  | Stretch | Render passes | Range | Replay lines |
  |---|---|---|---|
  | A house, status 3 | 286 | 286–291 | 47 |
  | A porch, status 3 | 933 | 926–957 | 38 |
  | E house | 281 | 280–287 | 76 |
  | E porch, status 0 | 909 | 907–912 | 16 |

- **Source (earlier re-check).** The repository found the same for 1 Dec, in `research/12-fold7-heat-fix/evidence/W5-chip-power-and-the-thermal-budget.md:42`: "'1,379 render passes' is wrong: vka_enc.c:573 groups … so it counts begin, end and clear calls".
- **Fix:**
  - RD21: `13.9 of it in 576 render passes` → `13.9 of it in 576 pass calls (286 render passes)`
  - RD22: `31.8 of it in 1,869 render passes` → `31.8 of it in 1,869 pass calls (933 render passes)`
  - RD31: `10.8 of it in about 565 render passes` → `10.8 of it in about 565 pass calls (281 render passes)`
  - RD32: `33.2 of it in about 1,820 render passes` → `33.2 of it in about 1,820 pass calls (909 render passes)`
  - RL11: `in render passes (1,822–1,869 a frame)` → `in pass calls (1,822–1,869 a frame; 909–933 render passes)`
- **Also stated in:**
  - `research/12-fold7-heat-fix/logs/2026-12-04-run-e-notes.md:45` ("33 ms of it in 1,822 render passes");
  - `chain-inbox/2026-12-05-predictive-models/data.md:21` (KD11, "render passes 33.2 ms (1,822 a frame)");
  - `chain-inbox/2026-12-04-gemini-research/README.md:72` ("some 1,820 render passes");
  - `kit/f7kit/heatlog.py:217`, a comment ("passes_ms went to render passes");
  - the generated `chain-inbox/STAGED.json` and `audit.json`.
  - The sibling SD5 already says "1,868 calls" correctly.

### F2. RD3 (with RL1, the O9.1 row and README line 1): wrong: status 1 does not start near 38 °C; rising, it starts at the table's 40 °C

- **Says:**
  - RD3 (`inbox/data.md:15`): "The skin sensor reports status 1 from about 38 °C (38.7 °C current, 39.8 cached, `mStatus=1`)"
  - the O9.1 row (`inbox/logic-and-conclusions.md:35`): "Samsung's sensor status 1 from about 38 °C"
- **Source, the dump.** It does read status 1 at 38.7 °C: "Temperature{mValue=38.7, mType=3, mName=SKIN, mStatus=1}" (`logs/2026-12-03-thermalservice.txt:27`). But cached 39.8 against 38.7 current shows a cooling phone.
- **Source, rising edges.** Every rising edge in the logs comes at the table's 40 °C:
  - run A line 2698 (01:44:18) "thermal 0, headroom 0.77", then line 2745 "thermal 1, headroom 0.84";
  - run E line 10647 (03:25:04) "thermal 0, headroom 0.77", then line 10665 "thermal 2, headroom 0.91".
- **Source, status 0.** Status 0 is logged at headroom 0.79–0.80 (38.7–39 °C) on 15 lines: 5 in W, 2 in A, 8 in E.
- **Source, falling edge.** Status 1 held down to 0.78 (E line 12958, 03:34:28) and cleared at 0.74 (line 12994).
- **Already raised.** The grading of 4 Dec found this as P2 (`audit/2026-12-04-grading/03-platform-heat-measurement.md:120`). The staged lines are still uncorrected.
- **Fix:**
  - RD3: ``The skin sensor reports status 1 from about 38 °C (38.7 °C current, 39.8 cached, `mStatus=1`)`` → ``The skin sensor still read status 1 at 38.7 °C (39.8 cached, `mStatus=1`) while cooling; rising, status 1 came at 40 °C (headroom 0.84)``
  - O9.1 row: `Samsung's sensor status 1 from about 38 °C` → `status 1 from 40 °C rising, held to about 38 °C cooling`
- **Also stated in:**
  - `inbox/data.md:15` (its Belongs-to cell);
  - `inbox/logic-and-conclusions.md:9` (RL1, "begin at about 38 °C skin");
  - `inbox/README.md:56`;
  - the queue slice, line 24 (QAD3);
  - `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link7.md:41` (TGL2);
  - `chain-inbox/2026-12-04-gemini-research/README.md:45`.

### F3. RD32, RL5, the O9.8 row and STATE.md: overreach: "every clock at its top": the caps and the GPU were at the top, the CPU cores were not

- **Says:**
  - RD32 "CPU caps 3,532 / 4,473 on 64 (the clocks at their top; …)"
  - RL5 "at status 0 with every clock at its top it still ran 12 fps"
  - `research/STATE.md:37` "the dense village view ran about 12 fps with every clock at its top"
- **Source.** The same 78 lines (E lines 12994–14549) log each clock as now / cap, e.g. line 13042 (03:34:53): "thermal 0, headroom 0.70; CPU MHz 2745/3532 1017/4473; GPU MHz 1200/1200".
  - The GPU ran at 1,200 MHz on 76 of the 78 lines.
  - Policy 0 ran a median 2,745 MHz against its 3,532 cap, and reached 3,532 on 2 lines.
  - Policy 6 ran at 1,017 MHz on 43 of 78 lines, and reached 4,473 on 2.
- **Already raised.** The grading of 4 Dec found this as P4 (`audit/2026-12-04-grading/03-platform-heat-measurement.md:142`).
- **Fix:**
  - STATE.md:37: `with every clock at its top` → `with every cap at its top` (2 bytes shorter)
  - RD32: `(the clocks at their top;` → `(the caps at their top; the prime cores ran 1,017 MHz on 43;`
  - RL5: `every clock at its top` → `every cap at its top`
  - the O9.8 row: `with top clocks` → `with top caps`
- **Also stated in:**
  - in this folder: `inbox/README.md:43`, `:59`;
  - in the queue: the queue slice, line 70 (QAL5);
  - in `research/`:
    - `research/12-fold7-heat-fix/logs/2026-12-04-run-e-notes.md:41`;
    - `research/14-gemini-measurement-gaps/02-verification.md:84`, `:154`;
  - in the exam: `chain/exam/grading/measurement.md:248` ("at the top clocks");
  - in other inbox folders:
    - `chain-inbox/2026-12-04-gemini-research/data.md:78` (GD45), `:168` (GD115);
    - `chain-inbox/2026-12-05-predictive-models/data.md:30` (KD15);
    - `chain-inbox/2026-12-05-expert-measurement-gaps/data.md:8` (XD2), `README.md:7`;
    - `chain-inbox/2026-12-04-sonnet-max-research-village-encoder/README.md:9`.

### F4. The inbox README's fold-in rule: missing: it says to fold in the QA twins, which still carry errors the RD lines have corrected

- **Says:** "**Fold in one of each pair**: the QA line (it carries its check and the chain lines it touches), with this folder's files as its origin" (`inbox/README.md:25`).
- **Source.** The twins in the queue slice still carry the old errors:
  - **"Host CPU", which the RD lines corrected:**
    - QAD21 (line 42): "host CPU 33.0 ms";
    - QAD30 (line 51): "(161 lines) … host CPU 26.1 ms";
    - QAD31 (line 52): "host CPU 42.9 ms".
    - RD21, RD31 and RD32 corrected these: "*Corrected 4 Dec:* the 33.0 ms was called 'host CPU'; it is the replay thread's CPU alone".
  - **"Confirms L11.3", which the L11.3 row overturned:** QAL5 (line 70) says "Run A's 76 ms at a 734 MHz cap scales to about 46.5 ms … so GPU time follows the clock", and its Belongs-to cell says "confirms L11.3". The L11.3 row reads "**Close, not confirmed** (corrected 4 Dec)".
  - **The errors of F2, F5 and F6:** QAD3; QAD32 "17–21 °C"; QAD35 "1,289 MiB"; QAL6 "1.1–1.3 GiB".
- **The README's own twin table** (`:42–43`) also still says "Status 2 on 87 lines" and "host CPU". RD32 itself reads "status 2 held 89 lines, not 87".
- **Fix:**
  - README:25: `the QA line (it carries its check and the chain lines it touches)` → `the RD line's text (corrected 4–5 Dec) under the QA line's check and chain lines`
  - README:43: `Status 2 on 87 lines` → `Status 2 on 89 lines`
  - README:42–43: `host CPU` → `replay-thread CPU`
- **Also stated in:** the QA lines listed above.

### F5. RD33 and RL9: wrong: during run E the overlay's log lines read 15–24 °C, not 18–20, and the cell reached 15 °C

- **Says:**
  - RD33 "18–20 °C in the overlay's log lines; room 20.6 °C"
  - RL9 "chilled the battery cell under it to 16–19 °C, 1–5 °C below the room"
- **Source.** The run E overlay lines, by battery temperature:

  | Battery | E lines | Time | Note |
  |---|---|---|---|
  | 20 °C | 1365, 1602 | 03:11 | |
  | 18 °C | 5322–8167 | 03:15–03:19 | |
  | 20 °C | 9891–10274 | | |
  | 18 °C | 10650, 10678 | | |
  | 22 °C | 10753 | | |
  | 24 °C | 11738–11858 | | e.g. "throttle red: thermal status 2, headroom 0.88, … battery 24 C, 34 %" |
  | 17 °C | 12007, 12605 | | |
  | 15 °C | 12964–13509 | 03:34–03:36 | "throttle green: thermal status 0, headroom 0.77, … battery 15 C, 30 %" |

- **The end dump** read BAT 16.1 (RD34).
- **Fix:**
  - RD33: `18–20 °C in the overlay's log lines` → `15–24 °C in the overlay's log lines (15 from 03:34)`
  - RL9: `16–19 °C, 1–5 °C below the room` → `15–19 °C, up to about 5.5 °C below the room`
- **Also stated in:**
  - the queue slice, line 53 (QAD32, "17–21 °C");
  - `chain-inbox/2026-12-05-expert-measurement-gaps/data.md:19` (XD13, "the cell under the cooler read 18–20 °C").
- **Why it matters.** The dew-point margin of RO8 and S5.1 rests on the coldest reading.

### F6. RD37 and RL7: drift: run E's MemAvailable fell to 922 MiB, not 1,289, and the kit's log reader cannot see the lower figure

- **Says:**
  - RD37 "MemAvailable fell to 1,289 MiB"
  - RL7 "Memory runs short in every session: … MemAvailable falls to 1.1–1.3 GiB"
- **Source, the low.** E line 1244 reads "[dm] [vk] background pipeline compiles: 1 at once (was 4): MemAvailable 922 MiB, memory maps 29815 of 65530". The 1,289 is the lowest of the `[mem] rss` lines only (line 9555).
- **Source, the kit.** `kit/f7kit/heatlog.py:298` tests `"background pipeline compiles:"` before `:321` tests `"MemAvailable" in line or "[mem] rss:" in line`. So `f7 heat log` never reads MemAvailable from a compiles line.
- **Source, "every session".** The 3 Dec warm-up's low was 2,671 MiB (W line 960), with 4 MiB of the game in swap. "Every session" therefore holds only for the two play runs.
- **RD37's other figures are right:** 5,167 (line 10432), and 2,898 (line 407) → 8,829 (line 14454). The swap-in-use peak was 8,995 (line 9946).
- **Fix:**
  - RD37: `MemAvailable fell to 1,289 MiB` → `MemAvailable fell to 922 MiB (1,289 in the [mem] lines)`
  - RL7: `in every session` → `in both play runs`, and `1.1–1.3 GiB` → `0.9–1.1 GiB`
  - kit: read MemAvailable in the compiles branch of `heatlog.parse` too.
- **Also stated in:**
  - `research/12-fold7-heat-fix/logs/2026-12-04-run-e-notes.md:47`;
  - the queue slice, lines 56 (QAD35) and 71 (QAL6);
  - `chain-inbox/2026-12-04-queue/research-fps-link7-02.md:40` (XXL1, "1,090 and 1,289 MiB");
  - `chain-inbox/2026-12-05-exam/README.md:123` (EL23, "1.1–1.3 GiB").
  - The staged TKD1's Belongs-to cell (`chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link18.md:18`) already cites the 922 MiB.

### F7. RD17: drift: the log's title-screen headroom is 0.71–0.80; "0.72–0.74" is the overlay's figure

- **Says:** "0.69 idle (01:28) rose to 0.72–0.74 at the title screen and took about 8 min to fall back to 0.70"
- **Source.** Run A's pace lines read:
  - 0.80 at 01:33:48 (line 540);
  - 0.76 at the first title line, 01:34:08 (line 597);
  - 0.71–0.74 from 01:35:38 (line 838);
  - the first 0.70 at 01:41:18 (line 1925).
- **The overlay** is a 10 s forecast. Its first lines read 0.73 and then "headroom 0.86" (A line 518).
- **Fix:** `rose to 0.72–0.74 at the title screen and took about 8 min to fall back to 0.70` → `rose to 0.76–0.80 at the start, then 0.71–0.74, and first read 0.70 at 01:41, 8 min in`
- **Also stated in:** its twin QAD17 in the queue slice.

### F8. timeline.tsv: drift: its clock is rebuilt, not logged, and runs up to 8 s early

- **Says:** The clock column, and every time quoted to the second in RD9, RD31 and RD32 (e.g. "03:14:34–03:24:59").
- **Source.** The clock is the file name's start plus the first long frame plus the sum of the five-second windows (`inbox/make_timeline.py`, via `heatlog.parse`).
- **Measured against the log's own times.** Compared with each window's nearest `[longframe] frame N (T s)` line, the rebuilt clock is early:
  - by up to 8.0 s in run A (median 4.9 s);
  - by up to 5.6 s in run E.
- **Effect.** No conclusion moves. A quoted second can be one window off.
- **Fix:** in the timeline's column note, `clock` → `clock (rebuilt from the windows; up to 8 s early)`.
- **Also stated in:** —

## Logic, conclusions, settings, builds and open items with a problem

| ID | Problem | Evidence | Proposed fix |
|---|---|---|---|
| RL8 | Wrong cause. The frames did not "always miss their slot" | Run E's house held 29.7 fps at a 30 cap from 03:16 (107 lines), with the floor at `KGSL 100 % (0)` on all 107. The span (recording start to GPU end) p50 was 46.0–54.2 ms against a 33.3 ms period. `banana/withdrawn/README.md:7`: "because the span it judges includes the CPU's recording" | `because these frames always miss their slot` → `because the span it judges (46–54 ms in the cooled house) includes the CPU's recording` |
| RL1 | Rests on RD3's wrong onset (F2). "900–967" is stale (RD9 now reads 832–967). Overreach: on run E's porch at status 2 (headroom 0.83–0.94) the GPU cap was 1,200 MHz on 73 of 89 lines, and the CPU caps were at the top pair on 59 | E lines 10665–12609; SD8; SL5; the grading's P1 | `begin at about 38 °C skin (headroom 0.77), inside` → `begin inside`. And `900–967 MHz by 0.80. Thermal status lags the cuts; it says less about the clocks than headroom does` → `832–967 MHz by 0.80 in the house, but stayed at the top at 0.83–0.94 on the porch: the scene's load moves them too` |
| RL2, and the C5.13 row | Overreach. 1,996 / 1,958 is no step at "headroom about 0.80" | Its 25 lines spread over 0.73–0.80 (0.73 ×2, 0.74 ×2, 0.75 ×3, 0.76 ×5, 0.77 ×1, 0.78 ×7, 0.79 ×3, 0.80 ×2), all in run E's house. The top pair came at status 1–2 on 78 run E lines (0.78–0.92). STATE.md:21 already says the caps "follow the app's load as well as heat" | RL2: `is the step of a warm skin (headroom about 0.80), not` → `came only in run E's house (0.73–0.80), and is not`. C5.13 row: `the 2.0 GHz pair is the warm-skin step (headroom about 0.80); a rested phone gets the top clocks` → `the caps follow the scene's load as well as the skin` |
| RC4 | Contradicted. 3.5 on the overlay showed at status 2 | E overlay line 11738: "thermal status 2, headroom 0.88, CPU caps (MHz) 3532/3532 4473/4473" | `Read the start check's CPU rule as "a first number of 3.5 on the overlay means a rested skin; 2.0 means a warm one", and gate` → `Gate`; keep "on headroom, not the CPU pair" |
| RL3 | 45 °C was the cached skin, and the start bought 10–35 s, not "about a minute" | RD25 (45.0 cached, 42.0 now); RD26 (42.0 → 36.0 in 3.0 min); RD19 (status 1 at +10 s, status 2 at +35 s) | `45 to 36 °C within 3 min` → `42 to 36 °C within 3 min`; `buys about a minute` → `buys 10–35 s` |
| RL6 | "Truly rested" overreaches one reading after about 17 min at rest (unplugged 02:43:47, read 03:01). RO3 and RD43 say the rested values are unmeasured | RD14, RD15, RO3 | `Truly rested, the phone sits near headroom 0.47` → `After about 17 min at rest it read headroom 0.47` |
| RL7 | "Every session" and "1.1–1.3 GiB": see F6. "A restart does not empty the swap (4.7 GiB stayed)" reads a reboot as keeping zram: Leads 1 and the grading's P3 | W line 960; E line 1244 | See F6; `a restart does not empty the swap (4.7 GiB stayed)` → `4.7 GiB was in swap minutes after a restart` |
| RL9 | Range: see F5 | E overlay lines | See F5 |
| RL11 | Pass calls, not render passes: see F1. Otherwise it holds: 161 of 191 lines; 16.4 fps; item 20's condition matches `banana/research/2026-12-02-build3/README.md:806` | | See F1 |
| RL5 | "Every clock at its top": see F3. Its numbers check | Run A's porch GPU ms by cap: 607 → 89.15, 660 → 81.4, 734 → 75.2, 832 → 68.7, 900 → 64.45 ms. Scaled to 1,200 MHz that is 44.8–48.3 ms. Run E measured 48.6 ms (n = 170 at 1,200). L11.3's 45 ms top figure is 8 % low | See F3 |
| RC3 | Holds for this build only. Item 20, a build change, may move it | RL11 | `on this phone however cool it is` → `on this build however cool the phone is` |
| RC5 | The "heat source" is not shown. SD9 and SL6 find that the wait does not follow swap | SD9, SL6 | `Treat memory as a standing heat source` → `Treat memory as a possible heat source (unmeasured)` |
| O9.1 row | See F2 | | See F2 |
| O9.8 row | "With top clocks": see F3 | | `with top clocks` → `with top caps` |
| README:56, "the evening in five lines" | Unsourced: "The phone's heat table is the Galaxy S25 Ultra's". Report 12 only supposed it, for the severe line alone | `research/12-fold7-heat-fix/01-log-analysis.md:121`: "If the Fold 7 uses the Galaxy S25 Ultra's thresholds (severe 45 °C)"; `:127`: "The Fold 7's own thresholds are not public" | `The phone's heat table is the Galaxy S25 Ultra's: severe at 45 °C skin, and Samsung starts cutting clocks near 38 °C, inside thermal status 0` → `The phone's heat table: light 40, severe 45 °C skin; Samsung trims caps inside status 0` |
| RO1 | "41–46 %" mixes a GPU-time cut with a draw cut, and the device is named only as "an Adreno 840 phone" | `research/12-fold7-heat-fix/07-power-budget.md:68`: "On an Adreno 840 phone Draw distance 100 cut GPU time by 41 % in Hyrule Field; Medium (150) cut the draws by nearly half but the frame time by only about 18 %". `research/13-banana-native/06-bleeding-edge.md:15`: "cuts draws by about 46%". Its arithmetic checks: 33.4 / 17.0 ms from 03:16; 50 ms at 1,707 draws; cuts of 30 % → 16.4 fps and 40 % → 18.7 fps | `cut GPU time 41–46 %` → `cut GPU time 41 % at Draw distance 100, Hyrule Field` |
| RO4 | Label. The device is unnamed, and its figure came from Turnip V39 in another game | Issue #683 (git.eden-emu.dev, opened 26 Nov 2026): "REDMAGIC Astra (NP05J), Snapdragon 8 Elite (Adreno 830), 16 GB, Android 16; … Turnip Gen8 V39"; "832 MHz in Xenoblade X at a 30 fps cap"; "342-443 MHz at 30.1 fps". `evidence/L2-the-runners-gpu-clock-floor.md:12` names it too | `on another Adreno 830 phone` → `[8E: REDMAGIC Astra, Turnip Gen8 V39, Xenoblade Chronicles X]` |
| RO6 | Partly answered beforehand. SD9 and SL6 show the replay thread's wait does not follow swap within a scene | SD9 | Add SD9 to its "Decides" cell; expect no change in the wait |
| SC2 | "Clock-free" contradicts SD2, which says the cycles rise 4–8 % with the clock | SD2: "it is not constant: it rises a little with the clock" | `a clock-free number` → `a nearly clock-free number (+4–8 % at 1,200 MHz)` |
| SO4 | "C11.5 failed" overreaches. C11.5 is provisional, and the runs repeat its premise (RD4: `gpuclk` Permission denied) | `chain/11-gpu-and-qualcomm-driver.md:123` | `(C5.12, C5.13, C11.5)` → `(C5.12, C5.13)` |
| Sonnet README:85 | Stale fold-in note. STATE.md no longer says "All seven cap pairs logged here"; it says "The seven pairs of 1–2 Dec (17 by 4 Dec)" (STATE.md:21) | STATE.md:21 | Drop STATE.md from that list |

Checked with no problem found: RL4, RL10, RC1, RC2, RO2, RO3 (its "after 15 min" was about 17), RO5, RO8 and RO9 (its step table matches the kit's `GPU_STEPS_MHZ`, `heatlog.py:47`), SL1–SL6 (SL5 quotes RL1's old "900–967" as a quote), SC1, SC3, SC4 and SO1–SO3.

## Could not verify

- **RD4.** The `f7 doctor` bundle of 3 Dec 20:45 is not in the repository. Its raw files (`f7 logs` on the Chromebook) would verify it.
- **RD39.** The owner's `dumpsys package` output is not stored. An excerpt of `dumpsys package com.blackshark.flutter_toolbox` would verify it.
- **RD40.** The manual photos are not stored. The maker's manual page would verify it.
- **RD41.** The owner's terminal output is not stored.
- **RD36, the 24 %.** The 03:41:15 log is not stored. That log, or its last overlay line, would verify it.
- **RD6, RD12–RD16, RD26 and RD35.** They rest on readings.tsv and charging-events.tsv, which copy terminal output that is not stored raw. I checked them only for internal consistency: headroom = (skin − 15)/30 everywhere.
- **RR1's time ("~20:45").** The 3 Dec dump is called "after the warm-up", but the W log runs 20:47:35–20:54:45. The dump's own capture time would place it.

## Not reached

None. RO7's kit claims were checked only in passing: `thermal_pwrlevel` and `max_pwrlevel` are read, and the swap message no longer says restart.

## Leads (from my own knowledge; not facts)

1. **zram is compressed RAM and is reset at every boot** (confidence: high).
   - If so, a restart cannot leave 4,706 MiB in it. The 01:28 reading would be swap refilled after boot.
   - That changes RD7's "left", RL7's "does not empty" and C10.5's reason to restart. The grading's P3 says the same.
   - Check: read `/proc/meminfo` SwapFree 1, 5 and 15 min after a reboot.
2. **Samsung's thermal HAL holds a status until the skin falls about 2 °C under its threshold** (confidence: medium).
   - That would make the 38.0 °C in the first slot of `mHotThrottlingThresholds` the point where light clears.
   - Check: log `dumpsys thermalservice` every 5 s while the skin cools through 40–37 °C.
3. **AOSP's ThermalManagerService normalises headroom linearly, 1.0 at SEVERE over a 30 °C span** (confidence: medium-high).
   - That gives (T − 15)/30 for a 45 °C severe line.
   - The overlay's `getThermalHeadroom(10)` is a 10 s forecast. That explains 0.86 on the overlay beside 0.80 in the pace line (F7).
   - Check: `getThermalHeadroom` in an AOSP mirror's ThermalManagerService.java.
4. **The REDMAGIC Astra is sold as an 8-inch gaming tablet, not a phone** (confidence: medium).
   - Check: the maker's product page. It changes RO4's wording only.
5. **The overlay's battery °C may be truncated to whole degrees** (confidence: low).
   - The overlay read 15 °C at 03:34–03:36; the end dump read 16.1 at 03:42.
   - Check: the overlay's format string in the F7 build's patch 0011.
