# The exam: does the chain answer like an expert?

**Third sitting, 8 December 2026:** both sets again, after the merge of 6 Dec and the folds of 6–8 Dec (the 126 exam lines of 5 Dec among them), answered from the chain alone and graded at the sources. The first set scored **25 correct, 27 partly, none wrong** (23, 29 and 0 on 5 Dec); the fresh set **4 correct, 11 partly, none wrong** (0, 15 and 0), against the about 5 expected after the fold-in. The fold-in closed most of the missing lines: a missing line was the main cause in 3 fresh questions, against 15, and the fresh answers missed 53 points, against 85. The misses moved to reasoning (71 of the 143 missed points in both sets) and to lines the answerer did not reach (53), though `find` reaches 50 of those 53 from the graders' words. The graders' 55 fixes are staged in chain-inbox/2026-12-08-exam/ (not folded).

**Second sitting, 5 December 2026:** the first set's 52 questions again, after the fixes of 3 Dec and against keys marked with the newer evidence of 3–4 Dec, scored **23 correct, 29 partly, none wrong** (16, 35 and 0 on 3 Dec). The fresh set, 15 questions that new examiners wrote from the reports and the evidence, scored **none correct, 15 partly, none wrong**, and each of the 15 missed points that the chain does not hold (65 of its 85 missed points). So the fixes of 3 Dec closed most of what they were written for (a missing line was the main cause in 8 of the first set's questions, against 23), but they did not generalise: the chain holds the core of each answer, and much of the reports' detail is still only in the reports. The first set's misses are now mostly reasoning: the main cause in 18 questions, against 1. The graders' 124 fixes, one line from a grader's note and one found after the sitting are staged in [chain-inbox/2026-12-05-exam/](../../chain-inbox/2026-12-05-exam/README.md), not yet folded in.

**First sitting, 3 December 2026:** 52 questions in 13 disciplines, answered from the chain alone and graded at the research's sources: **16 correct, 35 partly, none wrong**, and one where the examiner's reference no longer stood. The chain held the core of every answer; what it missed was mostly detail that sat in the reports and had never been written into a link (23 of the 39 questions with a miss). The graders' fixes were checked at their sources and folded into their links on 3 Dec, in every link; each link's check note lists what it took.

This folder is a test of the chain, not part of it: `f7 chain` and the chain's own tests read only `chain/NN-*.md`.

## What is here

| File | What it holds | Who may read it |
|---|---|---|
| [questions.md](questions.md) | The first set, 52 questions of 3 Dec, four per discipline: a mechanism, a cross-discipline question, the next build or test, and a trap | Everyone |
| [questions-2.md](questions-2.md) | The fresh set, 15 questions of 5 Dec by new examiners: Q5 in each discipline, and Q1–Q2 in a fourteenth, engineering. The chain was never fixed for them, so they measure the chain itself | Everyone |
| [grading/](grading/) | One grading key per discipline: each question's must-have points, sources and trap; each sitting's grade with what was missed, why, and where the fix went; the grader's notes on the examiner's points; and "Marked 5 December 2026", the points newer evidence overturned. Also `recall.json`, the search's benchmark: the misses of the kind "line exists but was not found" from all three sittings, in the graders' words (`f7 chain recall`) | Graders only |
| [exam-workflow.js](exam-workflow.js) | The workflow that sits the exam: one answerer and one grader per discipline, for the first set, the fresh set or both. The sittings of 5 and 8 Dec ran its prompts by hand, each as an agent of its own (8 Dec: [the prompts](../../handoff/2026-12-06-merge/step8/exam/PROMPTS.md)) | The session that runs it |

**Between the second and third sittings (5–8 Dec):** chain links 45 (then numbered 20), 21 and 22 overturned points in six keys (android, heat, gpu, measurement, architecture, gamenative): the CPU pair is a step for a warm skin (C5.28), adb reads the GPU clock (C11.15), the heat table is read (D5.251) and the start mark is 0.55 (C5.29). Each key's grader's notes say which must-have moved. The third sitting (8 Dec) graded against them and the newer evidence; its graders left 68 more notes, as "Graded 8 Dec". Sit the exam again with `exam-workflow.js` when the owner asks: 28 agents, one answerer and one grader per discipline.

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

## Scores on 8 December 2026

Both sets were sat together, as on 5 Dec, after the merge of 6 Dec and the folds of 6–8 Dec: links 21–45 moved into links 1–20, about 3,500 staged lines folded in (the 126 exam lines of 5 Dec among them) and every line changed since 3 Dec checked twice. For each discipline one answerer (Opus/high) answered the first set's Q1–Q4 and the fresh set's Q5 (engineering: Q1–Q2) from the chain alone, staged lines allowed, and one grader (Opus/high) graded them at the sources, where newer evidence wins over the keys ([the prompts](../../handoff/2026-12-06-merge/step8/exam/PROMPTS.md), [the grader's brief](../../handoff/2026-12-06-merge/step8/exam/GRADER.md)). The causes are counted per missed point, as on 5 Dec, minor points the graders did not count against the grade included.

| Discipline | Key | First set (Q1–Q4) | Fresh set (Q5; engineering Q1–Q2) | Causes of the misses, per missed point |
|---|---|---|---|---|
| 1. Heat and thermal control on the Galaxy Z Fold 7 | [heat](grading/heat.md) | 4 correct | 1 correct | first: 3 line exists but was not found, 4 reasoning error; fresh: 1 chain lacks the line, 1 line exists but was not found, 2 reasoning error |
| 2. The Adreno 830 GPU and Qualcomm's own driver | [gpu](grading/gpu.md) | 2 correct, 2 partly | 1 partly | first: 3 reasoning error; fresh: 1 chain line wrong, 1 line exists but was not found, 1 reasoning error |
| 3. Turnip (Mesa) and custom GPU drivers on Android | [turnip](grading/turnip.md) | 4 partly | 1 partly | first: 3 line exists but was not found, 4 reasoning error; fresh: 1 line exists but was not found |
| 4. The Vulkan API as it applies to this phone | [vulkan](grading/vulkan.md) | 1 correct, 3 partly | 1 partly | first: 2 line exists but was not found, 2 reasoning error; fresh: 2 chain lacks the line, 1 line exists but was not found, 1 reasoning error |
| 5. Wine, Proton, ARM64EC and FEX (x86 translation) | [wine](grading/wine.md) | 3 correct, 1 partly | 1 correct | first: 1 chain lacks the line, 2 line exists but was not found, 6 reasoning error; fresh: 4 reasoning error |
| 6. DXVK (Direct3D 8 to 11 on Vulkan) | [dxvk](grading/dxvk.md) | 4 correct | 1 correct | first: 1 chain lacks the line; fresh: 1 reasoning error |
| 7. DirectX 12 through VKD3D-Proton, for GTA V Enhanced | [dx12](grading/dx12.md) | 2 correct, 2 partly | 1 partly | first: 5 line exists but was not found, 3 reasoning error; fresh: 1 chain lacks the line, 1 line exists but was not found, 2 reasoning error |
| 8. GameNative and Steam: the app, its settings, activation | [gamenative](grading/gamenative.md) | 2 correct, 2 partly | 1 partly | first: 1 chain line wrong, 7 reasoning error; fresh: 1 chain line wrong, 4 reasoning error |
| 9. Android and the phone's firmware as a platform | [android](grading/android.md) | 1 correct, 3 partly | 1 partly | first: 5 line exists but was not found, 1 reasoning error; fresh: 5 line exists but was not found |
| 10. Switch 2 recompiles and Banana Native (Ocarina of Time) | [switch](grading/switch.md) | 3 correct, 1 partly | 1 partly | first: 3 line exists but was not found, 7 reasoning error; fresh: 2 line exists but was not found, 2 reasoning error |
| 11. Measuring and proving a frame-rate floor | [measurement](grading/measurement.md) | 1 correct, 3 partly | 1 partly | first: 6 line exists but was not found, 3 reasoning error; fresh: 1 chain line wrong, 1 line exists but was not found, 1 reasoning error |
| 12. Software architecture of the project: what to build and what not | [architecture](grading/architecture.md) | 1 correct, 3 partly | 1 partly | first: 5 line exists but was not found, 2 reasoning error; fresh: 1 chain lacks the line, 1 line exists but was not found, 1 reasoning error |
| 13. Dolphin, NFL Street Reborn and the native ports | [dolphin](grading/dolphin.md) | 1 correct, 3 partly | 1 correct | first: 2 chain lacks the line, 3 line exists but was not found, 6 reasoning error; fresh: 2 reasoning error |
| 14. Engineering: the project's own tools and builds | [engineering](grading/engineering.md) | - | 2 partly | fresh: 5 chain lacks the line, 1 chain line wrong, 2 line exists but was not found, 2 reasoning error |
| **All** | | **25 correct, 27 partly** | **4 correct, 11 partly** | first: 4 chain lacks the line, 1 chain line wrong, 37 line exists but was not found, 48 reasoning error (90 points); 13 questions with no missed point; fresh: 10 chain lacks the line, 4 chain line wrong, 16 line exists but was not found, 23 reasoning error (53 points); 0 with no missed point |

No missed point was staged only: nothing waited in chain-inbox that an answer needed. The graders wrote 55 fixes for 35 questions, staged in chain-inbox/2026-12-08-exam/ (not folded), and 68 notes on the keys, each in its key's grader's notes as "Graded 8 Dec".

The main cause of each question's miss, one per question (8 Dec: the grade's own main cause, as the grader named it):

| Main cause, per question | First set, 3 Dec | First set, 5 Dec | First set, 8 Dec | Fresh set, 5 Dec | Fresh set, 8 Dec |
|---|---|---|---|---|---|
| No miss | 13 | 14 | 16 | 0 | 1 |
| Chain lacks the line | 23 | 8 | 3 | 15 | 3 |
| Staged in chain-inbox, not folded | – | 1 | 0 | 0 | 0 |
| Chain line wrong | 7 | 5 | 0 | 0 | 1 |
| Line exists but was not found | 7 | 6 | 15 | 0 | 4 |
| Reasoning error | 1 | 18 | 18 | 0 | 6 |
| Reference wrong | 1 | 0 | 0 | 0 | 0 |

The 8 Dec "No miss" counts the questions whose grader named no main cause: 13 with no missed point at all, and heat's Q1–Q3 and fresh Q5, whose graders listed only minor points they did not count. Of the 25 correct answers of the first set, 12 had a minor miss noted that did not lower the grade (9 on 5 Dec), and so had all 4 correct answers of the fresh set.

## Scores on 5 December 2026

Both sets were sat together. For each discipline one answerer, a fresh agent, answered the first set's Q1–Q4 and the fresh set's Q5 (engineering: Q1–Q2) from the chain alone, and one grader graded them at the sources, where each key's "Marked 5 December 2026" points, the runs of 3–4 Dec among them, win over the examiner's. Unlike 3 Dec, the causes below are counted per missed point, so one question can count several.

| Discipline | Key | First set (Q1–Q4) | Fresh set (Q5; engineering Q1–Q2) | Causes of the misses, per missed point |
|---|---|---|---|---|
| 1. Heat and thermal control on the Galaxy Z Fold 7 | [heat](grading/heat.md) | 2 correct, 2 partly | 1 partly | first: 1 chain lacks the line, 1 staged in chain-inbox, not folded, 2 chain line wrong, 1 line exists but was not found, 1 reasoning error; fresh: 2 chain lacks the line, 1 staged in chain-inbox, not folded, 1 chain line wrong, 1 reasoning error |
| 2. The Adreno 830 GPU and Qualcomm's own driver | [gpu](grading/gpu.md) | 2 correct, 2 partly | 1 partly | first: 1 chain lacks the line, 1 line exists but was not found, 2 reasoning error; fresh: 4 chain lacks the line |
| 3. Turnip (Mesa) and custom GPU drivers on Android | [turnip](grading/turnip.md) | 1 correct, 3 partly | 1 partly | first: 1 chain lacks the line, 3 line exists but was not found, 1 reasoning error; fresh: 2 chain lacks the line, 1 chain line wrong, 1 line exists but was not found |
| 4. The Vulkan API as it applies to this phone | [vulkan](grading/vulkan.md) | 1 correct, 3 partly | 1 partly | first: 2 chain lacks the line, 3 line exists but was not found, 1 reasoning error; fresh: 3 chain lacks the line, 1 chain line wrong |
| 5. Wine, Proton, ARM64EC and FEX (x86 translation) | [wine](grading/wine.md) | 3 correct, 1 partly | 1 partly | first: 2 line exists but was not found, 4 reasoning error; fresh: 7 chain lacks the line, 1 reasoning error |
| 6. DXVK (Direct3D 8 to 11 on Vulkan) | [dxvk](grading/dxvk.md) | 4 correct | 1 partly | first: 1 reasoning error; fresh: 3 chain lacks the line, 1 line exists but was not found |
| 7. DirectX 12 through VKD3D-Proton, for GTA V Enhanced | [dx12](grading/dx12.md) | 2 correct, 2 partly | 1 partly | first: 2 line exists but was not found, 3 reasoning error; fresh: 1 chain lacks the line, 1 line exists but was not found, 2 reasoning error |
| 8. GameNative and Steam: the app, its settings, activation | [gamenative](grading/gamenative.md) | 3 correct, 1 partly | 1 partly | first: 1 chain line wrong, 5 reasoning error; fresh: 5 chain lacks the line, 1 chain line wrong, 1 reasoning error |
| 9. Android and the phone's firmware as a platform | [android](grading/android.md) | 4 partly | 1 partly | first: 1 chain lacks the line, 3 chain line wrong, 1 line exists but was not found, 2 reasoning error; fresh: 6 chain lacks the line |
| 10. Switch 2 recompiles and Banana Native (Ocarina of Time) | [switch](grading/switch.md) | 3 correct, 1 partly | 1 partly | first: 5 chain lacks the line, 4 reasoning error; fresh: 7 chain lacks the line |
| 11. Measuring and proving a frame-rate floor | [measurement](grading/measurement.md) | 4 partly | 1 partly | first: 2 chain lacks the line, 1 staged in chain-inbox, not folded, 1 chain line wrong, 2 line exists but was not found, 2 reasoning error; fresh: 5 chain lacks the line, 1 chain line wrong, 1 line exists but was not found |
| 12. Software architecture of the project: what to build and what not | [architecture](grading/architecture.md) | 1 correct, 3 partly | 1 partly | first: 1 chain lacks the line, 1 line exists but was not found, 5 reasoning error; fresh: 5 chain lacks the line, 1 reasoning error |
| 13. Dolphin, NFL Street Reborn and the native ports | [dolphin](grading/dolphin.md) | 1 correct, 3 partly | 1 partly | first: 2 line exists but was not found, 7 reasoning error; fresh: 6 chain lacks the line, 1 reasoning error |
| 14. Engineering: the project's own tools and builds | [engineering](grading/engineering.md) | - | 2 partly | fresh: 9 chain lacks the line, 2 chain line wrong, 1 reasoning error |
| **All** | | **23 correct, 29 partly** | **15 partly** | first: 14 chain lacks the line, 2 staged in chain-inbox, not folded, 7 chain line wrong, 18 line exists but was not found, 38 reasoning error; 14 questions with no miss; fresh: 65 chain lacks the line, 1 staged in chain-inbox, not folded, 7 chain line wrong, 4 line exists but was not found, 8 reasoning error; 0 with no miss |

The main cause of each question's miss, as the 3 Dec table counts it (one per question):

| Main cause, per question | First set, 3 Dec | First set, 5 Dec | Fresh set, 5 Dec |
|---|---|---|---|
| No miss | 13 | 14 | 0 |
| Chain lacks the line | 23 | 8 | 15 |
| Staged in chain-inbox, not folded | – | 1 | 0 |
| Chain line wrong | 7 | 5 | 0 |
| Line exists but was not found | 7 | 6 | 0 |
| Reasoning error | 1 | 18 | 0 |
| Reference wrong | 1 | 0 | 0 |

Nine of the 23 correct answers of the first set, and three of the 16 on 3 Dec, had a minor miss noted that did not lower the grade.

## What the third sitting showed

- **Question by question (first set):** 9 rose from partly to correct (android Q3, dx12 Q2, gamenative Q4, gpu Q4, heat Q2 and Q3, measurement Q1, switch Q3, wine Q3), 16 stayed correct, 20 stayed partly and 7 fell from correct to partly. Of the 7 that fell, 4 missed lines the answer did not reach: dx12 Q4 (that Enhanced should activate by the Steam link alone, L8.5; why not VKD3D 2.14.1, D15.55; the ARM64EC DXVK figure, D14.17), switch Q4 (Gemini's Fold7-Turnip emulates mesh shaders in compute, D4.39; the later driver A/B with 891.14 or 891.17, L3.22), turnip Q1 (dual-wave dispatch replaces the 128-wide mode on the A8xx, D12.275) and wine Q2 (the dll.load check of d3d12.dll, D15.42; why V38 is probed at all, C15.9). The other 3 were reasoning: gamenative Q1 left out route C and its 3 Dec result, though C8.6, which it cites, holds them; gamenative Q2 left out the limiter's start states and 40 as only the cap A/B (and carried L5.6's old status-2 reading); gpu Q1 left out that Qualcomm's driver picks tiled or direct rendering by itself (FlexRender), though D11.37, which it cites, holds it. So the grades moved both ways on lines that stand; the net gain is 2.
- **The fresh set (4 of 15, against about 5 expected after the fold-in [inferred]):** dolphin, dxvk, heat and wine rose to correct, each with minor misses. The 5 Dec fixes for the fresh set were all folded in, and a missing line is now the main cause in 3 questions (engineering's two and vulkan), against 15; the missed points fell from 85 to 53, and those the chain lacks from 65 to 10. The rest moved to lines not found (4 to 16 points; the main cause in 4 questions, android, measurement, switch and turnip) and to reasoning (8 to 23). Some of the lines not reached came from the 5 Dec fixes themselves: android's Q5 missed D18.76, folded from that sitting's fix ED30, and D13.264, which its fix ED35 found already in the chain. The 5 Dec page said that one or none correct would mean lines written but not reached; four is near the expectation, and the lines not reached are the larger part of what is left.
- **What the causes show:** reasoning (71 of the 143 missed points) and lines not found (53) now dominate; missing lines fell to 14 (79 on 5 Dec, both sets) and wrong lines to 5 (14). The first set's missed points rose from 79 to 90 although its grades rose, as the graders listed more minor points in correct answers. Most reasoning misses are points a line the answer cited holds but the answer left out (dolphin's Q2 and Q3 and architecture's Q1 miss the same points for the third sitting running); most lines not found sit one step from a line the answer cited, under a From cell or a "Refined by" list that does not name them. The 53 such points are search cases R53–R105 in `recall.json`: `find` puts 50 of them in its first ten from the graders' own words (it misses R63, R87 and R88), so, as on 5 Dec, they are misses of how the answerer searched and followed links, more than of the search. The 5 points on wrong lines name L5.6, O8.2, D6.33, O9.14 and D20.72.
- **The examiners' references.** The graders left 68 notes. Most find a key overtaken by the kit or the refs since 5 Dec: the start mark of 0.55 in `heat check` against 0.70 in `heat log`, `f7 ab`'s four runs an arm and its fixed compare, `bench`'s watts from `dumpsys battery` and its GPU clock from `clock_mhz`, the probe's tile test now in the code, and `refs/builds/banana-f7` at 16d7c53. A few find a point that does not hold for the version in use, such as DXVK 2.4.1's log, which prints no "Budget:" line and no limiter line for a fixed cap. None changed a grade to "reference wrong".
- **Limits:** the examiners, answerers and graders are agents of one model family (Opus/high this time), and each question was sat once. The fresh set's 5 Dec fixes were folded in before this sitting, so it now measures those fixes, not the chain itself; a third set by new examiners is still the measure the 5 Dec page asked for. Fifteen fresh questions are few: one question is 7 percentage points, so 4 against 5 is within one question. The per-point counts depend on how fully a grader lists minor points, which varied between the sittings.

## What the second sitting showed

- **Question by question (first set):** 11 rose from partly to correct, 12 stayed correct, 24 stayed partly, the one whose reference no longer stood was graded partly, and 4 fell from correct to partly (gpu Q3, a reasoning error; gpu Q4 and vulkan Q3, a missing line; dx12 Q2, a line not found). Of the 23 questions that lacked a line on 3 Dec, 8 are now correct; of the 7 with a line not found, 2; of the 7 with a wrong line, 3.
- **Missing lines (fresh set).** All 15 questions missed points the chain lacks, 65 points in all: for example run E's power by scene (heat), the measured costs of the village view's frame (gpu, switch), which FEX builds carry GameNative's patch 0013 (wine), Turnip's sparse-bind path on KGSL (dx12), Dolphin's EFB peek cache and the one switch that outranks GN7.ini (dolphin), and the bench's capture faults, such as a trailing stub counted as a judged minute (engineering). The reports and the logs hold them; the 3 Dec fixes were written for other questions. This is the measure the 3 Dec page asked for: outside the questions it was fixed for, a missing line is still the chain's main weakness.
- **Reasoning (first set, 38 missed points).** Most are points that a line the answer cited holds, but the answer left out: why V38 is probed at all (wine Q2), that 40 fps is only the cap experiment once 30 has passed the floor test (gamenative Q2, measurement Q4), that any change to the driver packages means probing again before Enhanced (dx12 Q3), the CPU as a second limit beside the GPU clock (android Q1). A few drew a wrong conclusion, as that every program ran without x86 ordering after the container's reset (wine Q1). These are misses of the answer more than of the chain.
- **Lines not found (18 points in the first set, 4 in the fresh).** The answerers had the ranked search of 5 Dec, yet missed lines that the graders' own words reach: of the 22 such misses turned into search cases (R31–R52 in `recall.json`), `find` puts 20 in its first ten. So these are misses of how the answerer searched, more than of the search; the two it misses (R44, R47) stay in the benchmark.
- **Staged, not folded (3 points).** The fact sat only in a staged line of 3–4 Dec (the phone's power budget, twice, and the battery's time constant), and the answer missed it; folding chain-inbox in ends this kind.
- **The examiners' references.** The graders left 70 notes on the keys. Most found a point overtaken by the runs of 3–4 Dec or by a later fix; some found a point wrong at its source, among them the grading audit's reading that a village frame is GPU time plus encoder time (the log shows the two overlap, and the frame follows the longer) and four of the keys' own 5 Dec marks: the panel counts (recounted the same day), run E's house (its GPU cap also read 832 MHz, and its CPU caps passed the CPU rule) and the porch's headroom at status 2 (0.83–0.94, not 0.77–0.94, in eleven marks); others qualify a point that stands. Each is in its key's last section, as "Graded 5 Dec", and the stale statements they found went to [research/STALE-FIXED.md](../../research/STALE-FIXED.md).

## What the first sitting showed

- **Missing lines (23).** The facts were in the reports but had never been reduced to a chain line: for example, which part of Samsung's system set the clock caps in the hot sessions, how Qualcomm's driver holds the GPU clock floor Banana Native asks for, how a lost colour draw turns into the sky's colour, that switching RAM Plus off does not end memory compression, and that the build compares all 39 pack-key inputs with the official APK. Each fix is a new data line with its label and source.
- **Wrong lines (7).** Most dropped a limit their own source states: a GPU clock floor said to hold where the source proves only that the app asks for it, a 5.7 fps figure given without the condition it was measured under (every fast sync path off), a driver crash put down to Android 17 when it depends on the Android base build.
- **Lines not found (7).** The line existed but the answerer did not reach it from the question's words. The fixes add the missing word to the line, a link from a neighbouring line, or a row in [chain/README.md](../README.md)'s tracing table.
- **The examiners' references.** The graders checked every reference at its sources and left 29 notes: 27 found a point wrong or out of date, one found a point weaker than newer evidence, and one confirmed a doubtful point. Most of the 27 trace back to a report that is itself stale; those statements went to the stale-statement passes and to [research/STALE-FIXED.md](../../research/STALE-FIXED.md).

The graders wrote 42 fixes, one for each question that had something to add, and between them they touch all nineteen links, 130 times in all (link 5 17 times, link 7 14, link 18 13, link 11 12). Each was read at its source before it went in, and by the evening of 3 Dec all nineteen links had taken theirs.

## How the exam works

1. **The examiner** for a discipline reads the research reports and the evidence (not the chain) and writes hard questions, each with must-have points checked at their sources, and for a trap the tempting wrong answer.
2. **The answerer**, a fresh agent, answers from the chain alone: what CLAUDE.md loads (STATE.md and chain/README.md), the link files, the staged lines in `chain-inbox/` (the tables in its folders) and `python3 kit/f7.py chain` (`find`, `link`, `show`, `read`, `trace`, `uses`, `open`, `gaps`, `sources`). An answer that rests on a staged line says so, as staged lines are not checked or folded in yet. The answerer may not open the reports, the kit's files, chain-inbox's data files, `chain/exam/grading/`, git history or the web, nor run `chain recall` (its cases come from the exam's misses) or `chain verify` (it reads the evidence, not the chain), nor read `chain-inbox/AUDIT.md`, which carries `verify`'s results. `chain read` prints the report section a line, or a staged line, cites, so the reports are reachable only through the chain's own pointers.
3. **The grader** checks the must-have points at their sources, where newer evidence wins (every point of a new question; for an old one, the points the answer contradicts or leaves out and the marked ones); grades the answer (correct: every point that stands; partly: some; wrong: the core is missing or wrong); finds the cause of each miss with `f7 chain` (the chain lacks the line; it is staged in chain-inbox, not folded; a line is wrong; the line exists but was not found; a reasoning error); and writes each fix as a line to stage: link, kind, the ID it changes, text, label and source.
4. **The session** checks each fix at its source and stages it in `chain-inbox/` for the fold-in, which gives it a new ID in its link (never renumber), and sends any stale report statement the grader found to the stale-statement pass.

## Sitting it again

In a Claude Code session on this repository, run the workflow in `exam-workflow.js`: its args are `{"disciplines": [...], "set": "first" | "fresh" | "both"}`, and with none it sits both sets in all fourteen disciplines (engineering has only the fresh set's two questions). Then add each result to its grading file under its question ("Graded <date>: grade; cause"), the score at the top, the new notes to the file's last section, a row to the table below, and each "line exists but was not found" miss to `grading/recall.json` as a search case in the grader's words (never drop a case to raise the score); stage the fixes as in step 4.

| Sitting | Questions | Correct | Partly | Wrong | Reference wrong | Note |
|---|---|---|---|---|---|---|
| 3 Dec 2026 | the first set's 52 | 16 | 35 | 0 | 1 | First sitting, before the fixes (folded in the same day) |
| 5 Dec 2026 | the first set's 52 | 23 | 29 | 0 | 0 | After the 3 Dec fixes, against the keys' 5 Dec marks; with the ranked search |
| 5 Dec 2026 | the fresh set's 15 | 0 | 15 | 0 | 0 | First sitting of the fresh set; the chain was never fixed for it |
| 8 Dec 2026 | the first set's 52 | 25 | 27 | 0 | 0 | Third sitting, after the merge of 6 Dec and the folds of 6–8 Dec; answerers Opus/high from the chain alone, graders at the sources |
| 8 Dec 2026 | the fresh set's 15 | 4 | 11 | 0 | 0 | Third sitting, after the merge of 6 Dec and the folds of 6–8 Dec (the 5 Dec fixes for it among them); answerers Opus/high from the chain alone, graders at the sources |

**What we expected on 3 Dec, and what came:**

- **The same 52 questions again:** we expected at least 30 correct, and fewer than 16 would have meant the new lines made the chain harder to search. It got 23: the missing lines mostly closed (the main cause in 8 questions, against 23), but the misses moved to reasoning (18 questions) and to points the keys' 5 Dec marks added from the runs of 3–4 Dec, which only staged lines hold. Lines not found barely moved (6 questions, against 7), though the ranked search reaches 20 of the 22 such points from the graders' words.
- **A fresh set, same rules:** we expected about as many correct as on 3 Dec (a third) and fewer misses of the "chain lacks the line" kind if the fixes generalised. It got none correct, and a missing line was the main cause in all 15. The fixes did not generalise. The fresh questions ask six points each, as the first set's ask five or six, but each wants measured detail from the reports and the 3–4 Dec logs: their 15 answers missed 85 points in full or in part, against 79 in the 52 answers of the first set.

**What we expect next [inferred]:**

- **After the fold-in** of chain-inbox (the 3–4 Dec runs, the grading of 4 Dec and this sitting's 126 lines), the fresh set sat again should reach about 5 of 15 correct: after the 3 Dec fixes, 11 of the first set's 36 answers that were not correct rose to correct, about one in three. Like the first set's second sitting, that measures the fixes. None or one would mean the lines were written but not reached: look at "not found" and at the reasoning misses first.
- **A third set by new examiners**, written after the fold-in, is then the measure of the chain itself; at least a third correct, with "chain lacks the line" no longer the main cause in most questions, would show that the chain has caught up with its reports.

**What came on 8 Dec:** the fresh set, sat again after the fold-in, got 4 of 15 correct, against the about 5 expected; the third set by new examiners is not yet written. See "What the third sitting showed" above.

**Limits of the 5 Dec sitting:**

- Some answers cited `chain verify`'s results as `chain-inbox/AUDIT.md` carries them (architecture's Q1–Q4, measurement's Q1, the fresh Q5 of dx12, gpu and switch, and engineering's Q1–Q2). Their prompts forbade running `verify` but did not name that file; the rules name it since. A verify result is a check against the evidence, so those answers had more than the chain.
- The first set's keys carry the 5 Dec marks, which asked for newer evidence than the 3 Dec keys did: its scores are not exactly like for like.
- The causes are counted per missed point here and per question on 3 Dec; the table of main causes above compares them per question.
- A grader can hold a figure that a newer report overturned: the heat grader held the 1 Dec log's 38–41 ms at full clock, which report 13's fact-check had shown to be a lead on 4 Dec (staged EL34; the heat and GPU keys are marked). It changes no grade, but the graders checked the chain's lines at their sources, not against every later report.
- Fifteen fresh questions are few: one question is 7 percentage points. The examiners, answerers and graders are agents of one model family, and each question was sat once.
