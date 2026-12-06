# The exam: does the chain answer like an expert?

**Result of the first sitting, 3 December 2026:** 52 questions in 13 disciplines, answered from the chain alone and graded at the research's sources: **16 correct, 35 partly, none wrong**, and one where the examiner's reference no longer stood. The chain held the core of every answer; what it missed was mostly detail that sat in the reports and had never been written into a link (23 of the 39 questions with a miss). The graders' fixes were checked at their sources and folded into their links on 3 Dec, in every link; each link's check note lists what it took.

This folder is a test of the chain, not part of it: `f7 chain` and the chain's own tests read only `chain/NN-*.md`.

## What is here

| File | What it holds | Who may read it |
|---|---|---|
| [questions.md](questions.md) | The 52 questions, four per discipline: a mechanism, a cross-discipline question, the next build or test, and a trap | Everyone |
| [grading/](grading/) | One grading key per discipline: each question's must-have points, sources and trap; the grade of 3 Dec with what was missed, why, and which link took the fix; the grader's notes on the examiner's points | Graders only |
| [exam-workflow.js](exam-workflow.js) | The workflow that sits the exam: one answerer and one grader per discipline | The session that runs it |

**Since the sitting (5 Dec):** chain links 45 (then numbered 20), 21 and 22 overturned points in six keys (android, heat, gpu, measurement, architecture, gamenative): the CPU pair is a step for a warm skin (C22.1), adb reads the GPU clock (C45.3), the heat table is read (D45.1) and the start mark is 0.55 (C45.1). Each key's grader's notes say which must-have moved. Sit the exam again with `exam-workflow.js` when the owner asks: 26 agents, one answerer and one grader per discipline.

## Scores on 3 December 2026

| Discipline | Key | Correct | Partly | Wrong | Reference wrong | Causes of the misses |
|---|---|---|---|---|---|---|
| 1. Heat and thermal control on the Galaxy Z Fold 7 | [heat](grading/heat.md) | 1 | 3 | 0 | 0 | 3 chain lacks the line, 1 line exists but was not found |
| 2. The Adreno 830 GPU and Qualcomm's own driver | [gpu](grading/gpu.md) | 3 | 1 | 0 | 0 | 1 chain line wrong |
| 3. Turnip (Mesa) and custom GPU drivers on Android | [turnip](grading/turnip.md) | 1 | 3 | 0 | 0 | 1 chain line wrong, 1 chain lacks the line, 1 line exists but was not found |
| 4. The Vulkan API as it applies to this phone | [vulkan](grading/vulkan.md) | 2 | 2 | 0 | 0 | 1 chain lacks the line, 1 line exists but was not found |
| 5. Wine, Proton, ARM64EC and FEX (x86 translation) | [wine](grading/wine.md) | 1 | 3 | 0 | 0 | 2 chain lacks the line, 1 line exists but was not found, 1 chain line wrong |
| 6. DXVK (Direct3D 8 to 11 on Vulkan) | [dxvk](grading/dxvk.md) | 3 | 1 | 0 | 0 | 1 chain line wrong, 1 chain lacks the line |
| 7. DirectX 12 through VKD3D-Proton, for GTA V Enhanced | [dx12](grading/dx12.md) | 3 | 1 | 0 | 0 | 1 chain lacks the line |
| 8. GameNative and Steam: the app, its settings, activation | [gamenative](grading/gamenative.md) | 1 | 3 | 0 | 0 | 1 reasoning error, 1 line exists but was not found, 1 chain line wrong |
| 9. Android and the phone's firmware as a platform | [android](grading/android.md) | 0 | 3 | 0 | 1 | 2 chain lacks the line, 1 line exists but was not found, 1 reference wrong |
| 10. Switch 2 recompiles and Banana Native (Ocarina of Time) | [switch](grading/switch.md) | 0 | 4 | 0 | 0 | 4 chain lacks the line |
| 11. Measuring and proving a frame-rate floor | [measurement](grading/measurement.md) | 0 | 4 | 0 | 0 | 3 chain lacks the line, 1 line exists but was not found |
| 12. Software architecture of the project: what to build and what not | [architecture](grading/architecture.md) | 0 | 4 | 0 | 0 | 3 chain lacks the line, 1 chain line wrong |
| 13. Dolphin, NFL Street Reborn and the native ports | [dolphin](grading/dolphin.md) | 1 | 3 | 0 | 0 | 2 chain lacks the line, 1 chain line wrong |
| **All** | | **16** | **35** | **0** | **1** | **23 chain lacks the line, 7 chain line wrong, 7 line exists but was not found, 1 reasoning error, 1 reference wrong; 13 questions with no miss** |

## What it showed

- **Missing lines (23).** The facts were in the reports but had never been reduced to a chain line: for example, which part of Samsung's system set the clock caps in the hot sessions, how Qualcomm's driver holds the GPU clock floor Banana Native asks for, how a lost colour draw turns into the sky's colour, that switching RAM Plus off does not end memory compression, and that the build compares all 39 pack-key inputs with the official APK. Each fix is a new data line with its label and source.
- **Wrong lines (7).** Most dropped a limit their own source states: a GPU clock floor said to hold where the source proves only that the app asks for it, a 5.7 fps figure given without the condition it was measured under (every fast sync path off), a driver crash put down to Android 17 when it depends on the Android base build.
- **Lines not found (7).** The line existed but the answerer did not reach it from the question's words. The fixes add the missing word to the line, a link from a neighbouring line, or a row in [chain/README.md](../README.md)'s tracing table.
- **The examiners' references.** The graders checked every reference at its sources and left 29 notes: 27 found a point wrong or out of date, one found a point weaker than newer evidence, and one confirmed a doubtful point. Most of the 27 trace back to a report that is itself stale; those statements went to the stale-statement passes and to [research/STALE-FIXED.md](../../research/STALE-FIXED.md).

The graders wrote 42 fixes, one for each question that had something to add, and between them they touch all nineteen links, 130 times in all (link 5 17 times, link 7 14, link 18 13, link 11 12). Each was read at its source before it went in, and by the evening of 3 Dec all nineteen links had taken theirs.

## How the exam works

1. **The examiner** for a discipline reads the research reports (not the chain) and writes four hard questions, each with a reference answer, must-have points, sources and a trap: the tempting wrong answer.
2. **The answerer**, a fresh agent, answers from the chain alone: what CLAUDE.md loads (STATE.md and chain/README.md), the link files and `python3 kit/f7.py chain` (`find`, `link`, `show`, `read`, `trace`, `uses`, `open`, `gaps`, `sources`). It may not open the reports, the kit's files, `chain/exam/grading/`, git history or the web. `chain read` prints the report section a line cites, so the reports are reachable only through the chain's own pointers.
3. **The grader** first checks each must-have point at its sources, where newer evidence wins; then grades the answer (correct: every point that stands; partly: some; wrong: the core is missing or wrong); then finds the cause of each miss with `f7 chain` and writes the fix: the line to add or change, with its label and source.
4. **The session** checks each fix at its source, folds it into its link (new IDs only; never renumber) and sends any stale report statement the grader found to the stale-statement pass.

## Sitting it again

In a Claude Code session on this repository, run the workflow in `exam-workflow.js` (pass `{"disciplines": ["heat", "gpu"]}` as its args for a subset; leave them out for all thirteen). Then add each result to its grading file under its question ("Graded <date>: grade; cause"), the new notes to the file's last section, and a row to the table below; fold the fixes in as in step 4.

| Sitting | Questions | Correct | Partly | Wrong | Reference wrong | Note |
|---|---|---|---|---|---|---|
| 3 Dec 2026 | these 52 | 16 | 35 | 0 | 1 | First sitting, before the fixes (folded in the same day) |

**What we expect next [inferred]:**

- **The same 52 questions again:** most of the 30 misses from missing or wrong lines should close, since each fix went in at its source: at least 30 correct. This measures the fixes, not the chain, because the fixes were written for these questions. Fewer than 16 correct would mean the new lines made the chain harder to search: look at the "not found" causes first.
- **A fresh set from a new examiner, same rules:** this measures the chain itself. About as many correct as on 3 Dec, with fewer misses of the "chain lacks the line" kind, would show that the fixes generalised.
