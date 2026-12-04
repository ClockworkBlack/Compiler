# Second Gemini research round (4 December 2026), fact-checked and staged for the chain

The owner asked Gemini Deep Research three questions: how Samsung computes the SKIN temperature, how to design repeat runs that can be trusted, and what one read-only adb sitting can read on this phone. Its report is in [source/](source/gemini-deep-research.md), transcribed from the owner's paste. Five independent checkers each took one slice of it, opened every source they could reach, read the quoted lines, recomputed every number and checked every claim about our phone against our own logs. This folder keeps only what they established, in the inbox's form, so a session on the chain's branch can fold it in line by line.

The report is context, never evidence. Every line of [data.md](data.md) traces to a row of a verify file in [verification/](verification/verify-V1.md) or to our stored logs. Lines resting on our logs were re-derived from the files; the status steps and the cap counts I recomputed myself from `timeline.tsv`.

## Counts

A row counts by the first word of its verdict ("confirmed with a caveat" is confirmed; "partly confirmed" and "refuted in part" are corrected and refuted). "Answered" means the question is settled by our own logs.

| Slice | Verify file | Confirmed | Corrected | Refuted | Unverifiable | Answered | Rows | Tests usable / with changes / not usable |
|---|---|---|---|---|---|---|---|---|
| V1 Part 1: K1–K8, the architecture text, the cooler claim | [verify-V1.md](verification/verify-V1.md) | 12 | 17 | 3 | 6 | 0 | 38 | — |
| V2 Part 1: K9–K16, the skin model, the status rule | [verify-V2.md](verification/verify-V2.md) | 8 | 10 | 5 | 2 | 0 | 25 | 1 / 4 / 0 |
| V3 Part 2: repeat-run design and statistics | [verify-V3.md](verification/verify-V3.md) | 15 | 23 | 2 | 1 | 4 | 45 | 0 / 2 / 1 |
| V4 Part 3: SELinux text, S1–S8 | [verify-V4.md](verification/verify-V4.md) | 16 | 5 | 1 | 2 | 0 | 24 | 3 / 1 / 1 |
| V5 Part 3: S9–S16, the command table, the script | [verify-V5.md](verification/verify-V5.md) | 5 | 3 | 2 | 0 | 0 | 10 | 11 / 8 / 1 |
| **All** | | **56** | **58** | **13** | **11** | **4** | **142** | |

V4 left the Game Optimizing Service sentence to V5 (not counted twice). V5 also reviewed the report's script line by line (17 items: 1 high, 8 medium, 7 low, 1 already right) and wrote the corrected [f7_sitting.sh](f7_sitting.sh).

Compared with the first round (38 confirmed of 129), this report is much better sourced: every AOSP blob ID it gave matches android16-release, and all 75 cells of its sample-size table recompute exactly. Its errors are about our phone: where the cooler sat, a heat model fitted to a cached value, and analysis rules that do not fit our runs.

## Where the checkers disagree

I kept the wording that our own data support in each case.

1. **Where CPU cuts start.** V3 (P7) says every clock is at its top at headroom 0.73 and below. V2 counted cuts below the top pair from 0.64. I recounted `timeline.tsv`: cuts appear from 0.64 (1 of 5 rows), 4 of 54 at 0.70, 13 of 53 at 0.73, 23 of 28 at 0.74. HD17 uses that count; V3's sentence is not carried.
2. **The cooler on the chip half.** V5's note on Gemini's plan-changing list calls "cooler on the AP half" worth testing, reading run E as having chilled only the battery cell. V1 and V2 show the cooler already sat on the chip half, and AP cooled. HD10–HD12 and HX1 follow V1 and V2.
3. **Whether GPU ms includes the VSync wait.** V5 says to check it at 20 fps; V3 answered it from our logs (house view: 29–30 fps at a 30 cap with GPU 21–29 ms). HD43 follows V3.
4. **Cool-down time constants.** V2 gives about 250 s toward 30 °C or 550 s toward the room; V3 gives 4.9 min toward 29 °C, 9.2 min toward the room, and a free fit of 30.3 °C and 4.2 ± 2.5 min. They agree; HD15 gives the range.
5. **pa2q.** The first round's verify-T1 called it the Galaxy S25 Ultra; V1, V4 and V5 call it the S25+, from a model list (HD30). The SM8750 conclusions do not depend on it.

## Sites that could not be reached

| Site | What it cost |
|---|---|
| android.googlesource.com, cs.android.com | Nothing: frameworks/base came from aosp-mirror android16-release. aosp-mirror no longer serves system/sepolicy or frameworks/native (404); Microsoft's mirror (`msft-mirror-aosp/platform.system.sepolicy`, `platform.compatibility.cdd`) and LineageOS lineage-23.0 (Android 16) did. aosp-mirror's `main` of frameworks/base is stale (no `cao` argument); use android16-release |
| opensource.samsung.com | Whether Samsung lists a Fold 7 kernel stays unknown (HX45) |
| xdaforums.com posts | HX41, HX46 |
| scribd.com | HX42 (summary only) |
| github.com/microsoft/onnxruntime #28899 | HX40, HX48 |
| support.benchmarks.ul.com, proceedings.mlsys.org, arxiv.org, par.nsf.gov, community.samsung.com | Read through the OpenResearch fetcher instead; nothing lost |

## Before folding in: privacy

The inbox rules forbid local clock times. My files here (README, data, logic, open, rejected) give run times as minutes after the save loaded. The five verify files cite rows of `timeline.tsv` by their clock times, as the runs folder and the first round already do. That is the same open question the owner has not yet decided (scrub the clock times from the stored logs and staged folders, and whether to purge history); this folder adds no new kind of personal detail. The corrected script writes only seconds from its start.

## How to merge into the chain

IDs carry an H prefix so they cannot collide with the chain's, the run data's (R) or the first round's (G): HD data, HL logic, HC conclusions, HO open items, HX rejected. Merge in this order: the run data ([../2026-12-04-fold7-runs/](../2026-12-04-fold7-runs/README.md)), then the first round ([../2026-12-04-gemini-research/](../2026-12-04-gemini-research/README.md)), then this folder, because several HD lines refine RD and GD lines. Each HD line becomes a D line, HL an L line, HC a C line and HO an O line of the chain link named in "Belongs to" and in the "What this changes" tables of [logic-and-conclusions.md](logic-and-conclusions.md), with a new ID of that link. Never renumber an existing chain ID. HX lines are not merged; they stay here so the same claims are not picked up again.

## Labels

[F7] measured on the owner's Fold 7. [8E] another Snapdragon 8 Elite device (named). [other] different hardware (named). [doc] official documentation or source code (AOSP, the CDD, Linux, Samsung's public kernel source, Perfetto). [vendor] a maker's own material. [report] a user report, a review site, a community tool or list, or press coverage (device named). [inferred] reasoning, naming the lines it follows from. [lead] a pointer not yet confirmed.

## Files

| File | What | For |
|---|---|---|
| [data.md](data.md) | HD1–HD74: what the checkers established, with label, source, "Belongs to" and the verify row | reading and merging |
| [logic-and-conclusions.md](logic-and-conclusions.md) | HL1–HL14, HC1–HC5, and the tables of chain lines, run data and first-round lines each one changes | merging |
| [open.md](open.md) | HO1–HO9: the next read-only sitting and runs, with corrected commands | planning |
| [rejected.md](rejected.md) | HX1–HX55: refuted and unverifiable claims, refuted parts of corrected claims, unusable tests | keeping them out of the chain |
| [f7_sitting.sh](f7_sitting.sh) | The report's script, corrected by checker V5: reads the current HAL block, default package `dev.nxnative.android.f7`, operator prompts, logcat streamed and filtered on the computer, the SIOP and SELinux-policy steps, `--usage` instead of `--model`, `dumpsys gpu --gpuwork`. Passes `bash -n` and a dry run with a fake adb; **not yet run on the phone** | the next sitting (HO1) |
| [verification/](verification/verify-V1.md) | verify-V1.md … verify-V5.md, the five checkers' files, unchanged | auditing every line |
| [source/](source/gemini-deep-research.md) | The report as pasted | context only |

## The five things that matter most

1. **The cooler was already over the chip, and SKIN still did not follow it.** The camera-side back is the half with the main board and the BAT cell. In run E the chip cooled from 43.0 to 29.8 °C, yet SKIN stayed at 31.7 °C, above every sensor Android shows. Gemini's top recommendation is void; the open test is the cooler on the other half (HD10–HD12, HC1, HO3).
2. **Samsung's status clears one threshold late.** It trips at 40, 42 and 45 °C. Run E measured MODERATE clearing at about 40 °C, twice, and run A had SEVERE still set at 42.0 °C. Judge "cool enough" by headroom and caps, never status (HD21–HD23, HC3).
3. **The SIOP decryption is fully specified; only the file's place is missing.** AES-256-CBC, key = SHA-256 of the policy name from `floating_feature.xml`, IV = first 16 bytes, PKCS7 as a built-in check. Three read-only adb steps can find the file (HD24–HD28, HO2).
4. **Gemini's statistics are right, but its numbers for our phone are not.** All 75 table cells, ρ*, Wilcoxon's floor and Fieller recompute exactly. But σ between runs is unmeasured, GPU ms already excludes the VSync wait, the porch never reaches its 20 cap, and "minutes 10–30" straddles the scene change. HO5 is a corrected protocol (HD38–HD47).
5. **One sitting can settle most access questions at once.** The shell may pull the loaded SELinux policy. A shell-started Perfetto trace of the GPU clock is allowed on retail Android 16, and Samsung's same-chip driver emits it (in kHz). `--model power-profile` is dead; use `--usage` and `dumpsys gpu --gpuwork`. ntsync needs a 6.14+ kernel (HD49–HD74, HO1).
