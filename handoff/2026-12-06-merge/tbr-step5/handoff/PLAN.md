BUDGET 10% of the weekly limit (about 80 to 125 usd at list price, ESTIMATED) | RESERVE 10% | SPEND SOURCE token_counter.py (MEASURED from Claude Code's logs)
SESSION sonnet-5-5/medium (the owner switches it) | NEEDS C (opus), for the decisions on marks and contested lines
# | step | tier | model/effort | est high | done when
0 | setup: task folder, request, owner's answers | A | haiku/low | 2 requests | request.md saved
1 | draw a 36-line sample by script: 12 src, 12 report, 6 repo, 6 with a hold reason, plus 4 planted wrong lines | A | haiku/low | 3M tokens | sample file written, planted lines kept in a key the agents cannot see
2 | Opus agent folds the sample (the brief as written, chosen effort: it ran at medium) | C | opus/chosen | 43M tokens (150 requests) | decisions.jsonl and notes.tsv written, gate5.py run
3 | Sonnet agent folds the same sample | B | sonnet/chosen | 43M tokens (150 requests) | the same files written, gate5.py run
4 | the lead checks every sample line at its sources and scores both models: errors, planted lines caught, flags | C | opus/high | 18M tokens (40 requests, fresh context) | score table in checks/step-4.txt; the owner decides the routing from it
5a | tranche 1: fold 264 lines in 8 batches of about 33, the 81 phone and contradicting lines first (3 batches), then the next 183 by link; gate5, review, dry run, write, tests and a commit per batch | C | opus/high | 8M tokens a batch (about 65M in all, about 90 usd) | chain fold writes 0 problems; chain check, chain verify and the tests pass; a sealed handoff
5b | tranches 2 onward: the other 2,259 lines, about 69 batches, after the 13 Dec reset or a larger budget | C | opus/high | about 550M tokens (about 750 usd) | the same checks
TOTAL 65M tokens for tranche 1 (5b is a later task) | FITS yes for tranche 1 at 10% (about 90 usd of 80 to 125); 5b does not fit this week; steps 6 and 7 of the merge plan (two full checks, synthesis) are separate tasks
