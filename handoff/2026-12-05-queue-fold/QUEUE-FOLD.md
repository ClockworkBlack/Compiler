# The queue fold of 6 Dec: where it stopped

**Stopped at 99 % usage while agents were still writing.** Everything below was committed as it stood, so some of it is unfinished and unchecked.

## Model and effort (decided 6 Dec, measured: [MODEL-EVAL.md](MODEL-EVAL.md))
- **The owner's decision (6 Dec): zero errors.** Folds run on Opus; each link gets two full checks, Opus then Sonnet. Staging runs on Opus; the exam's graders run on Opus. The lead is Opus. (The measurement alone pointed to Sonnet for both; see MODEL-EVAL.md.)
- Estimate for what is left, under that decision: the queue fold without links 31–33 and 35–37 is 7–11 M tokens, about 75 % of it checking. Staging the 853 sections is 8.6–10.8 M, or up to twice that on Opus. The exam is 3.3–4.8 M.
- Links 31–33 and 35–37 repeat 442 lines the branch `ccr-ecf8ad58-30ngeg` already folded: the owner's call (MODEL-EVAL.md, last section).
- The check trial found three real errors in link 42 that its first check passed (D42.7, D42.15, D42.16): fixed on 6 Dec.

## Status, link by link (links 23–44, `chain/NN-q-*.md`)

| Link | Folded | Second check |
|---|---|---|
| 22 (pilot, D22.32–D22.75) | done | spot-checked by the lead; committed `5abf270` |
| 23 routes | done (57 D) | **stopped partway** (about D23.6–D23.9) when usage hit 99 %; any edits it made are in the commit: redo the full check |
| 24 heat | done (70 D) | not started |
| 25 phone | done (83 D; its folder finished after the commit, same size) | not started |
| 26 Banana A | done (57 D) | **stopped partway** (in the Dolphin VideoCommon rows): redo the full check |
| 30 Turnip A | done (95 D) | **mostly done**: a script checked every hash, date and code token. The checker fixed 14 rows, removed none and confirmed none of the dropped facts. D30.49–D30.88 were only partly read by hand, and logic rows were read but not re-derived: finish those |
| 42 Dolphin A | done (102 D) | **done** except the duplicate search over links 1–22 (5 rows fixed, none removed) |
| 34 Wine A | done (87 D, 54.9 KB). 8 staged lines were left in the inbox for lack of room: VUD9, VZD9, VZD18, VZD19, WCD33, WCD40, WCD45, WCD46 | not started |
| 38 DXVK A | done (81 D, 54.6 KB). 17 staged lines left out for room, sections cited from M38.1, M38.3, M38.4: VFD9, ZCD7, ZCD11, ZCD20–22, ZED1, ZED4, ZED5, ZED7, ZED8, ZED13, ZED17, ZED19–21. Fold them into a later DXVK link if they matter | not started |
| 28 GPU A | done (85 D, 55.1 KB); QKD9 and QKD26 left out as minor | not started |
| 27 Banana B, 31 Turnip B, 43 Dolphin B | folders **stopped** at 99 % before writing anything: the links are empty skeletons and no slice of theirs is marked folded. Fold them from scratch | not started |
| 29, 32, 33, 35–37, 39–41, 44 | not started (empty skeletons) | not started |

The link headers say every line "was checked again by a second reader": that is true only once that link's check is done. Slices whose note says "Folded into the chain on 6 Dec 2026" are folded (into a link above); the rest are not.

## Found by link 24, to settle first (it touches STATE.md and link 20)
Its folder recounted the stored run logs and found errors in standing lines. Its "What this link changes in earlier links" section gives the detail. Once its check confirms them, fix link 20, STATE.md (the Ocarina row and "The phone") and STALE-FIXED.md:
- **D20.4:** the status-3 caps are wrong. The GPU range is 525–1,100 MHz and the CPU caps go down to 960 MHz.
- **D20.5 and STATE:** run E's "from 0.47" is the rested read; the game's own start check read 0.60.
- **Run E porch:** 78 status-0 lines, with the top CPU clocks on 64.
- **Run E battery overlay:** it reads 15–24 °C.
- **S5.1, S18.16 and STATE:** the cooler mounts on a magnetic sheet, not a "ring plate", and its mode names differ.

## Exactly what is left, in order
1. **Settle the partial links (27, 31, 43).** For each, list the staged IDs of its slices (`plan.json`) against the rows in the link (each Fact ends with its staged ID). Fold what is missing with `fold-brief.md`, and add each slice's fold note.
2. **Fold the links not started:** 29 (GPU B), 32 and 33 (Turnip C and D), 35–37 (Wine B–D), 39–41 (DXVK B–D) and 44 (Dolphin C). Run the parts of one topic one after another.
3. **Left-out lines:**
   - Link 34 left 8 staged lines for room, and link 38 left 17 (listed in their rows above).
   - Link 28 left 2 as minor.
   - Fold them into a later link of the same topic, or record each as not worth a line in that link's map row.
4. **Second check of every link, 23–44, every row,** with `verify-brief.md`. Link 42's duplicate search over links 1–22 and link 30's rows D30.49–D30.88 remain.
5. **Then the earlier links.** Fold each link's "What this link changes in earlier links" into links 1–22: mark old lines replaced, never renumber. The corrections to link 20 and STATE (below) come first. Update STATE.md, STALE-FIXED.md, and the README corrections log where a report is overturned.
   - Known so far: link 24 corrects D20.4, D20.5, S5.1 and S18.16. Link 34 says D8.40 and `kit/wine/README.md` wrongly say `FEX_SMCCHECKS=full` avoids the write faults. Link 25 says D17.31 is unsettled until O22.4's read.
6. **Housekeeping:**
   - Run `chain index --write` and `chain inbox --write`. The agents ran neither, so `CHAIN-INDEX.md`, `CHAIN-QUEUE.json` and `STAGED.json` are stale for links 23–44.
   - Run the tests.
   - Update STATE.md's "Last updated", the chain's state in CLAUDE.md (now 44 links) and the spine row.
7. **Then:** staging the 853 unread sections, and the exam.

## How to continue
1. For links 24, 25, 27, 28, 31, 34, 38, 43: compare each link with its slices (`plan.json` here lists the slices per link). Finish folding what is not folded, with `fold-brief.md`.
2. Run `verify-brief.md` on every link 23–44 (and 22's pilot lines if wanted). Checkers must check every row; extra flagged items come on top.
3. Topics in order, parts of a topic one after another (no two agents on the same topic at once, to avoid duplicates); different topics in parallel.
4. After each verified link: `python3 kit/f7.py chain check`, `chain index --write`, `chain inbox --write`, the tests, a spot-check, commit, push.
5. At the end: fold each link's "What this link changes in earlier links" into the earlier links (marking lines replaced, never renumbering), update STATE.md where a fact changes, and STALE-FIXED.md.

## Upstream clones
The folders used read-only clones of Dolphin (`44f6a703`), DXVK (`736e80be`), FEX (`efe2bb7c6`) and Mesa (`d6cc2dc2e4`) in the old session's scratchpad. A new session must clone them again at those commits, outside the repository.

## Evidence for the model choice
- **Link 30:** the Sonnet folder carried 12 or more exact dates and commit hashes that no repository file holds (taken over from the staged lines), and the checker cut them. So a fold without a second check is not safe at Sonnet default effort.
- **Link 42:** its checker fixed 5 rows.

The model evaluation should weigh this.

## Measured cost (Sonnet, default effort)
Tokens per agent:

| Agent | Tokens |
|---|---|
| Pilot (63 staged lines) | 237,527 |
| Fold 42 | 177,442 |
| Fold 30 | 210,910 |
| Fold 26 | 225,248 |
| Fold 23 | 246,981 |
| Fold 25 | 266,593 |
| Fold 24 | 262,388 |
| Check 42, full (part 2) | 146,974 |
| Check 30 | 172,801 |
| Fold 34 | 261,758 |
| Fold 38 | 265,695 |
| Fold 28 | 293,977 |
| Check 42, part 1 | 90,696 |

A fold of about 120 staged lines costs about 180–250 K tokens. A full check is expected to cost about 100–150 K tokens.

See [MODEL-EFFORT-PROMPT.md](MODEL-EFFORT-PROMPT.md) for choosing the model and effort.
