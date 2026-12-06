BUDGET to be set by `tbr.py budget estimate` | RESERVE 10% | SPEND SOURCE token_counter.py (MEASURED from Claude Code's logs)
SESSION sonnet-5-5/medium (the owner switches it) | NEEDS C (opus), for the decisions on marks and contested lines
# | step | tier | model/effort | est high | done when
0 | setup: task folder, request, owner's answers | A | haiku/low | 2 requests | request.md saved
1 | draw a 36-line sample by script: 12 src, 12 report, 6 repo, 6 with a hold reason, plus 4 planted wrong lines | A | haiku/low | 3M tokens | sample file written, planted lines kept in a key the agents cannot see
2 | Opus agent folds the sample (the brief as written, chosen effort: it ran at medium) | C | opus/chosen | 43M tokens (150 requests) | decisions.jsonl and notes.tsv written, gate5.py run
3 | Sonnet agent folds the same sample | B | sonnet/chosen | 43M tokens (150 requests) | the same files written, gate5.py run
4 | the lead checks every sample line at its sources and scores both models: errors, planted lines caught, flags | C | opus/high | 18M tokens (40 requests, fresh context) | score table in checks/step-4.txt; the owner decides the routing from it
5 | fold the other 2,751 lines in about 76 agents of about 36 lines, the phone and contradicting lines first; gate5, review, dry run, write, tests and a commit per batch | C | opus/chosen | 43M tokens a batch (about 3.3G in all) | chain fold writes 0 problems; chain check, chain verify and 376 tests pass
TOTAL 3.5G tokens high | FITS to be settled once the budget is set; steps 6 and 7 of the merge plan (two full checks, synthesis) are separate tasks
