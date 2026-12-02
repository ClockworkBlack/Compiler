# Handoff: report 12, fixing heat on the Fold 7

Finished on 2 December 2026, except what only the phone can settle. The work is on branch `ccr-61bde192-5ivz6k`, together with the Banana Native F7 build (`banana/`).

## Done

| Item | Where it is |
|---|---|
| Research, report files 01 to 08, `banana-f7/` | This folder. Reviewed as described in [README.md](README.md), section 10 |
| Independent check of the kit's heat tool (repro on the three 1 December logs, 47 new synthetic logs, synthetic phone readings) | Its findings are applied in `kit/f7kit/heatlog.py`, `heat.py`, `cli.py`, `doctor.py` and `bench.py`; 139 tests pass (`cd kit/tests && F7_LOG_DIR=/tmp/f7-logs python3 -m unittest`). Result in README.md section 10 |
| The F7 build items | Settled against F7 build 3 in [04-build-changes.md](04-build-changes.md), "State on 2 December": the start notice is the build's patch 0014; PR 710, the governor's host part, the boot hold and PR 655 are not taken, each with its reason |
| The 22:23 and 23:20 sessions of 1 December | Read from their logs with the heat tool: [01-log-analysis.md](01-log-analysis.md) section 8 and `kit/manifests/oot-switch2.json`. Those two logs are the owner's and are not stored here |

## Still open: things only the phone can settle

No session has started cool yet. The runs are in [08-proof-plan.md](08-proof-plan.md): A (a cool start), B (the GPU clock floor: on F7 build 3, `DM_VK_GPU_FLOOR_AUTO=0` against no line), C (the cool profile outdoors). One `adb shell dumpsys thermalservice` gives this phone's own thresholds (08, section 2). README.md section 8 lists the open questions.

When a log comes:

1. `python3 kit/f7.py heat log <file> --table`
2. Add the result with its start state to `kit/manifests/oot-switch2.json` ("results").
3. Correct this report where a measurement replaces an estimate.

## Rules to keep

- Push to the branch the session is given; no pull request unless the owner asks.
- No game binaries, assets or decompiled code in the repository.
- Every claim about the Fold 7 that is not from its own logs says which device it comes from.
- The owner reads on the phone: plain words, exact menu paths as the build has them, the result first.
