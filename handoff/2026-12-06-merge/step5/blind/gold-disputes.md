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

Each disputed line's score is reported both ways; neither reading is preferred here.
