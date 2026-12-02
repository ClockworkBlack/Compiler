# Handoff: report 12, fixing heat on the Fold 7

Written 2 December 2026 for the next session. The session that wrote this folder stopped at the user's request when its usage ran out. This file says what is finished, what is pending, and how to pick it up.

## Where the work is

- Repository `ClockworkBlack/Compiler`, branch `ccr-8e486208-ohvg1t`. Everything is committed and pushed; the last commit before this file is `650ec27`. No pull request exists: the user has not asked for one.
- The report: this folder. Start with [README.md](README.md).
- The tool: `kit/f7kit/heatlog.py`, `heat.py`, `thermal.py`, the `heat` command in `cli.py`, tests in `kit/tests/test_heat.py`.
- The Banana Native F7 build lives on another branch, `ccr-61bde192-5ivz6k` (`banana/`, workflow `banana-native-f7.yml`). Its patched source is published on `refs/builds/banana-f7-review`. Nothing on that branch was changed by this work.

## Finished

| Item | State |
|---|---|
| Research: 17 angles, 204 findings | Every finding re-checked by a skeptic: 114 confirmed, 90 corrected, none refuted. See [evidence/](evidence/README.md) |
| Report files 01 to 08, banana-f7/ | Reviewed by two fact-checkers and a reader (71 points, applied), then re-read against those points (2 partly applied, 16 new small points, applied) |
| Patches for the F7 build | `banana-f7/0004…` and `0005…` apply in that order on the F7 tree (`git apply --check`, `git am`). Not built for Android, not run on a phone |
| Kit heat tool | Reworked for an 18-point code review. 116 tests pass (`cd kit/tests && F7_LOG_DIR=/tmp/f7-logs python3 -m unittest`). On the 1 December log it prints HOT with 26 windows |

## Pending, in order

### 1. Finish the independent check of the reworked kit tool

A three-reviewer check was started and stopped before it reported. Nothing from it was saved. Run it again; each reviewer reports and does not edit.

| Lens | What to do |
|---|---|
| Repro | Re-run the original 18 code-review points against the tool (list below). Run it on the real session log (`research/12-fold7-heat-fix/logs/2026-12-01-233021-fold7-oot-banana-f7.log`) with `--table` and `--json` and recount every printed number by hand: pace lines, medians per kind of scene, windows cut, first line of each finding, headroom range and rate, compile count and seconds, memory. Check each new test asserts what its name says |
| New inputs for `heat log` | Synthetic logs modelled on `kit/tests/fixtures/runner-cool.log`: a clean cool 30-minute session (must be COOL, no `[SLOW]`); cut after 10 minutes; cut in one window; exactly half cut; status 1 throughout; headroom rising to 0.80, 0.86, 0.92; only menu windows; the cap changing from 30 to 20; an unknown GPU; one and three CPU clusters; duplicated overlay lines; thermal -1 first, then readings; CRLF; BOM; no trailing newline on a complete last line; empty file; folder; UTF-16; two files with different verdicts. No output may contain `None`, `nan`, `0 of 0` or `1 windows` |
| Phone check | Drive `heat.parse`, `heat.judge`, `heat.render`, `heat.wait` with synthetic adb output (helpers in `test_heat.py`): the pair 1996800/1958400 at status 0, at status 1 and with no status; a lower pair; caps of 0; GPU caps of 1100, 1020, 1019 of 1200; two skin sensors; NaN thresholds; no skin sensor; an empty reading once and three times in a row; a status override; each charger state. Check headers and exit codes, the bench sampler's per-sensor headroom, and the `heat` rows of `kit/README.md` |

The 18 original points, briefly: a slow cool session read HOT; cuts after the start read COOL; the Samsung ceiling exemption stopped at headroom 0.70; `heat check` had no ceiling allowance; an empty adb reading counted as cool; `GPU MHz 160/0` crashed; the compile warning fired on cache hits; a late overlay line was taken as the start; a cut-off last line was read; thermal -1 and NaN counted as cool; a rate was fitted from three windows; pass marks differed from the report; the cooling note's wording; whole-number division in the clock factor; a stale 1,100 MHz; the fallback headroom mixed sensors; a status override was not flagged; a folder or a non-log file crashed.

Known and left as they are (judge them, do not assume they are right):

- An overridden thermal status gives the header `NOT READ: fix this first`. The FIX line explains it; the header could be clearer.
- A complete last line without a trailing newline is skipped with a note.
- With no pace reading but a later overlay line, that overlay line is used as the start.
- `kit/f7kit/doctor.py` still shows the lowest skin SEVERE threshold of any skin sensor (display only).
- `WARM` is also printed for a heat maker in the log (GPU floor at 100 %, long compiles, short memory), not only for throttling.

When the check is done, apply what it finds, run the suite, and replace the last sentence of the fourth-pass paragraph in README.md section 10 with the result.

### 2. Things only the phone can settle

Nothing in this folder has been measured on the Fold 7 from a cool start. The runs are in [08-proof-plan.md](08-proof-plan.md). The first three need no computer: A (cool start, old settings), B (`DM_VK_GPU_FLOOR=0` against no line), C (the cool profile outdoors). When the user shares a log, run `python3 kit/f7.py heat log <file> --table`, add the result with its start state to `kit/manifests/oot-switch2.json`, and correct this report where a measurement replaces an estimate.

One adb reading answers the largest open question: `adb shell dumpsys thermalservice` gives this phone's own heat thresholds (08, section 2). README.md section 8 lists the ten open questions.

### 3. The F7 build

Not started; it belongs on the build's branch and needs the user's go-ahead. Steps are in [banana-f7/README.md](banana-f7/README.md) and [04-build-changes.md](04-build-changes.md), section 7: the pick line for upstream pull request 710 and patch 0005 first; then a pick for pull request 655 (still to be written), upstream's "Update shaders automatically" switch and heat pause for the packer, and the new log lines; upstream's compile hold last.

## What is not in the repository

| Thing | How to get it again |
|---|---|
| The runner's patched source and upstream's docs | `git fetch origin refs/builds/banana-f7-review` and read that tree (`src/`, `upstream/`) |
| A tree to test the patches on | A scratch copy of that `src/`, `git init`, commit, then `git apply --check` and `git am` with 0004 and then 0005 |
| The script that generated `evidence/` and `sources.md` | Lost with the session's scratch space. The files are final; edit them by hand |
| The research notes and reviewers' reports | Lost. Their content is in `evidence/` and in the corrections already applied |

## Rules the next session should keep

- Commit on the branch that session is given; push to no other branch and open no pull request unless the user asks. This work is on `ccr-8e486208-ohvg1t`, so fetch it first.
- Commit messages start with `[Claude] `.
- No game binaries, assets or decompiled code in the repository. The 1 December log is stored at `logs/2026-12-01-233021-fold7-oot-banana-f7.log` (line numbers in 01 refer to it).
- Every claim about the Fold 7 that is not from its own logs must say which device it comes from.
- The user reads on the phone: plain words, exact menu paths as this build has them, and the result first.
