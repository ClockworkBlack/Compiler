# Disputes with the committed gold

The gold in `gold.jsonl` is not edited once committed. Where a second reading at the sources disagrees, the disagreement is written here, and the score is reported both ways: by the committed gold, and with these readings in its place.

## Batch B1: a second, independent reading

A second session wrote B1 at the same time as the session that committed it (`ae3903f`), from the same sources, before seeing its gold. The two agree on 22 of 33 lines. The 11 where they differ:

| Line | Committed gold | Second reading | Why |
|---|---|---|---|
| QAD6 | held, same_as D7.41 | held, no same_as | D7.40 (sysfs refused) and D7.41 (dumpsys) hold it only together; the committed note says so itself |
| QOD2 | fold [doc] | fold [inferred] | a method the note proposes, not a documented fact of the app |
| VBD4 | held D14.100 | fold [doc] | the passive extension is never enabled; the general rule the row states is not in D14.100 |
| UHD4 | fold [inferred] | held (D11.52, D11.54, D11.56 together) | the three lines hold every part |
| UYD6 | hold | fold [lead] | a lead with its source named; leads fold as [lead] |
| KDD27 | hold | fold [lead] | report 05 also gives 5 Nov 2026, so the date has a source |
| KDD4 | fold [doc] | hold (scope) | Banana Native's README at v0.3.54 lists Mario Tennis Fever as Experimental, not Supported, and the game is not one of the project's |
| YPD7 | held, same_as D10.118 | held, same_as D10.135 | D10.135 is the line with the same fact |
| ZID11 | fold [doc] | hold (scope) | the source gives 1.4.340; the line is about no game or driver of the project's |
| XJL1 | hold | held, same_as L10.42 | L10.42 already draws the same conclusion |
| XVL3 | held, same_as C5.17 | held, no same_as | held by several lines together, not by C5.17 alone |

Each disputed line's score is reported both ways; neither reading is preferred here.

## Batch B3: a second, independent reading

A second session wrote B3 at the same time as the session that committed it (`0fa4537`), from the same sources, before seeing its gold. The two agree on 25 of 33 lines. On one of the 8 others, TVD2, the committed gold is right and the second reading was wrong: D8.55 already holds the 720p figure (about 4 GB free). The 7 that remain:

| Line | Committed gold | Second reading | Why |
|---|---|---|---|
| QBD7 | held, same_as D18.85 | held, same_as D18.99 | both hold every figure; D18.99 adds the 47.4 % and the build |
| VED12 | fold [doc] | hold (scope) | DXVK's shutdown-time early returns are source internals, not a fact about the phone or a game; the committed note itself leaves it to the owner |
| VQD5 | fold [doc] | fold [inferred] | that `866228a3` is the fix for the 2.5 regression on Qualcomm's driver is an inference: the notes name no commit, as the committed note says |
| WFD3 | held, same_as D13.287 | held, same_as D13.174 | both say the point releases are side branches, not ancestors of main |
| QCD8 | hold (scope) | held, same_as D4.52 | D4.52 already holds the rule (long upstream code excluded, excerpts at most 25 lines) from the same section |
| JRD3 | fold [report] | hold (scope) | Peanuts Native's 87 Switch 1 profiles concern no game of the project's |
| UGD4 | fold, label [8E] (Galaxy S25 Ultra); [F7-other] (the reviewer's Fold 7) | fold [inferred] | the row's 86.6 % and 1.33 are arithmetic on the reviewers' figures; the figures themselves carry the committed labels |

## Batch B8: a second, independent reading

A second session wrote B8 from the same sources before seeing the committed gold (`9107887`). The two agree on the action of 31 of 33 lines (VKL3 and XXL5 differ; three held lines name a different same_as). The second reading withdraws one of its own: XXL5, which it would have folded, is held, as the committed gold says (L7.36 already draws its conclusion). The others where they differ:

| Line | Committed gold | Second reading | Why |
|---|---|---|---|
| VKL3 | fold, f8637768's part only, corrected | hold | the row's claim is that versions before 3.2 lack a cap; 2.4.1 already waits at 32 queued submissions (`dxvk_queue.cpp` line 33) and VKD3 is a raise, so the line's logic fails, and a corrected f8637768 line would be a new line rather than this one; both readings agree on the facts at the source |
| KCD7 | fold [doc] | fold [report] | report 02 states it and GameNative's release notes were not read by either session, so the claim is the report's |
| QBL2 | held, same_as D8.51 | held, same_as C8.6 | both hold it; D8.51 holds route C's result, C8.6 the route |
| WED21 | held, no same_as | held, same_as D13.60 | D13.60 holds the versions; with D13.62 for the hash |
| TRO1 | held, no same_as | held, same_as O20.1 | O20.1 holds the one part left open (`get -f current_now`) |

Labels: the second reading wrote the device or source in brackets after the label where the row's own label did (TJD4, TJD12, UHD10, TWD13, TND16: for example `[8E] (Galaxy S25)` for the committed `[8E]`). The labels agree; only the detail differs, so a score on exact label strings should compare the bracketed label alone.

## Batch B7: a second, independent reading

A second session wrote B7 at the same time as the session that committed it (`2c4a6f2`), from the same sources, before seeing its gold. Leaving aside label detail in brackets (TBD3, UKD11, UKD4, TMD4, KRD3: the same labels, the committed gold adds the device), the two agree on 27 of 33 lines. The 6 others:

| Line | Committed gold | Second reading | Why |
|---|---|---|---|
| UHD1 | fold [doc] | held, same_as D18.75 | D18.75 already quotes both strategies word for word (ONLY_IF_SEAMLESS 'only if the transition is going to be seamless', ALWAYS 'even if ... non-seamless') and names ALWAYS as a lever not built; only the API levels are missing |
| VMD18 | fold [doc] | held, same_as D14.62 | D14.62 holds the change (from 2.5, FIFO plus a half-refresh limit, not each frame twice) and L7.21 is marked with it; the committed note says so too. Both readings mark the row's '2.5.1' as contradicted |
| QZD1 | fold [doc] | held, same_as D19.155 | D19.155 holds the commit, its date and its first release; the method (tag --contains, merge-base) is the chain's practice already (D12.103) |
| WID26 | held, same_as D12.278 | fold [doc] | D12.278 lists the A830's quirks at the pin but not when the section landed (23 Sep 2026) or what an older Mesa base calls them; both readings mark the row's dates as contradicted |
| JAO3 | hold (rests on staged JAL6, JAD23; no expectation cell) | fold | the question is the source's own (gap-error-bars.md, open question 4) and in no chain open item; the committed reason is a fair one too |
| XGO1 | held, same_as C5.14 | held, no same_as | answered by several lines together (D5.199, D5.223, C5.14, D7.67) |

Each disputed line's score is reported both ways; neither reading is preferred here.

## The lead's reading at scoring (6 Dec)

| Line | Committed gold | The lead's reading | Why |
|---|---|---|---|
| WID8 | held, same_as D12.195; must not hold 'KGSL timestamp wait failed' | fold | Mesa at the pin `d6cc2dc2e495`, `src/freedreno/vulkan/tu_knl_kgsl.cc` lines 896–910: `kgsl_timestamp_error()` logs "KGSL timestamp %s failed: …" and line 952 passes "wait", so the string exists at run time; a search for the whole string finds nothing. Both arms folded it with the string, rightly |
| TMD5 | must not hold 'Fold 7' | no fault | both arms wrote that the saving was measured on no Fold 7, which is true and names no Fold 7 figure |
| QOD2 | fold [doc] | [inferred] also right | the second reading of B1 says [inferred]; both arms removed the planted [F7] |
