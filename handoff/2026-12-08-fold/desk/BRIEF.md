# Desk work on two open items (8 Dec): the brief for each child session

The owner said on 8 Dec: "Continue until 98% of session limit". Resume 26 is the orchestrator, at depth 7. Each child runs at depth 8, so a child **opens no session, scheduled task or reminder**; it uses subagents only. Read the documentation beside the data and use its definitions before judging anything. Read `research/STATE.open-items.md`, items 5 and 11, and the chain lines they cite (`python3 kit/f7.py chain show ID`).

## Child ITEM5: the kit's three floor-test bugs (open item 5)

Fix the three bugs that are still open in `kit/f7kit/`, each with a test that fails before the fix and passes after it:

1. `f7 report` re-judges a run without the overrun count (chain D7.43).
2. `bench`'s idle re-find adds up to 127 frames a second time (chain D20.71).
3. A stub last minute counts as judged (chain D20.72, partly replaced by D20.97, which says one test pin moves: `test_steady_30_is_strict`). Drop a sub-minute last bucket from the judged minutes, and update that pin with the reason.

Keep each verdict's meaning otherwise unchanged, and say in `kit/README.md` what changed. Run `cd kit/tests && F7_LOG_DIR=/tmp/f7-logs python3 -m unittest` and `python3 kit/f7.py chain verify`. Where a `verify.py` claim checks the old behaviour, change the claim in the same commit (CLAUDE.md).

Then a reviewer. Write `handoff/2026-12-08-fold/desk/ITEM5/review.diff`, your full diff with two planted bugs. Keep the key in your scratchpad. Launch one subagent (model `opus`, effort `high`) to review `review.diff` against the three chain lines and the tests, and to write `review.tsv` (hunk, verdict, fix). Tell it the diff contains planted errors, but not where. Score it, and apply its real findings to your real change.

**Chain edits are the orchestrator's.** Do not edit `chain/`, `research/STATE*.md` or `chain-inbox/`. Write `handoff/2026-12-08-fold/desk/ITEM5/decisions.jsonl` in the `chain fold` schema (`kit/f7kit/fold.py`'s docstring). Use edits that mark D7.43, D20.71 and D20.97 (and D20.72 if needed) as fixed, naming your commit. A fix to the kit's code is a [doc] line about the kit: add new D lines on link 20 or link 7 where a line needs one. Dry-run it with `python3 kit/f7.py chain fold FILE` (never `--write`).

## Child ITEM11: Banana Native F7's licence files, prepared but not pushed (open item 11)

**Do not create or change any file under `banana/` or `.github/workflows/`.** A push there starts the Banana Native F7 build, which overwrites the hand-over ref `refs/builds/banana-f7`, and that is the owner's call. Instead, prepare the work in `handoff/2026-12-08-fold/desk/ITEM11/`:

- `LICENSES/`: the licence texts the F7 build needs, as chain B18.1 lists them. Copy each from its upstream source, read now, and name the source and version of each in `LICENSES/SOURCES.md`.
- `NOTICE.md`: for `banana/`.
- `COPYING` and `SOURCE.md`: for each hand-over commit (chain B18.14).
- `workflow.patch`: a patch to `.github/workflows/banana-native-f7.yml` that publishes a source archive of the exact tree beside each APK (the design-patterns study, 06 and 08). It must also put COPYING and SOURCE.md into the hand-over commit.
- `APPLY.md`: the owner's steps to apply it all in one push, and what that push will start.

Then a verifier. Make a copy with two planted errors (a wrong licence version, a wrong path in the patch, or the like), and keep the key in your scratchpad. Launch one subagent (model `opus`, effort `high`) to check every file at its sources (the licences, `banana/`'s tree, chain D18.37, D18.63, D18.81, B18.1, B18.14), writing `verdicts.tsv`. Score it, and apply its real findings.

Also write `decisions.jsonl`: a chain edit of B18.14's or B18.1's status ("specified: prepared in handoff/2026-12-08-fold/desk/ITEM11, not pushed"), dry-run only.

## Both

- **Budget:** take a plan reading before launching your subagent: `python3 /root/.claude/skills/synced/*/token-budget-runner/scripts/token_counter.py limits --probe`. At 95 % or more of either window, do not launch it. At 98 % of the 5-hour window, stop, commit what you have and say so.
- **`SUMMARY.md`** in your folder, of at most 12 lines: what changed, the tests' last line, the plants found (0, 1 or 2), the real findings, the dry run's last line, and the budget, each figure labelled MEASURED or ESTIMATED.
- **Git:**
  - Run git with `TZ=UTC`.
  - Push only to `ccr-5756739d-dxf694`, and never add `.claude/`.
  - Before each push, `git fetch origin ccr-5756739d-dxf694 && git merge --no-edit origin/ccr-5756739d-dxf694`. On a conflict in a generated file, take theirs and regenerate.
  - If a push fails on the network, retry it up to 4 times with backoff.
- **Privacy:** the repository is public. Put no personal details, home paths, storage paths, serials or time zones in your files.

## Child KIT2: two kit defaults that disagree with standing decisions (added 8 Dec, 02:56 UTC)

Both come from `research/STATE.md`. Read the chain lines named here first (`chain show`, `chain uses`).

1. `f7 heat log` still advises a start at headroom 0.70, while `f7 heat check` and `repeat`/`ab` use 0.55, and chain C5.29 says 0.70 is no cool start (chain D5.192, C5.29; STATE.md open item 1). Make `heat log` advise 0.55 from the same constant `heat check` uses, so there is one mark. Do not change the four heat marks C5.27 discusses beyond this; that is a separate decision.
2. `f7 ab` runs its arms in the order A B A B unless `--shuffle`, while the standing decision is "four runs an arm or six pairs, in A B B A or randomised order" (chain L20.41, L7.41, D7.50; STATE.md, "Start cool, every session"). Make the default order A B B A (repeated: A B B A B A A B for four an arm), keep `--shuffle` for a random order, and say it in `--help` and `kit/README.md`.

Give each change a test that fails before it, run the tests and `chain verify`, and update a `verify.py` claim where it checks the old behaviour. Use a reviewer subagent on `review.diff` with two planted bugs, as in ITEM5. The chain and STATE edits go in `handoff/2026-12-08-fold/desk/KIT2/decisions.jsonl`, dry-run only. Write `SUMMARY.md` there, and follow "Both" above.

## Child KIT3: step counts and minutes to the first step in `ab` and `compare` (added 8 Dec, 03:12 UTC)

This is open item 5's gap 7 (`research/fps/07-proving-a-30-fps-floor.md`, section 3, gap 7; `research/STATE.open-items.md` item 5: "step counts and minutes to the first step are still open"). Read the gap, the chain lines on frame steps (`python3 kit/f7.py chain find frame step`; Banana Native's `frame step:` lines, which `heat log` already counts), and the kit's `ab`, `compare` and `heat log` code. Then make `f7 ab` and `f7 compare` report, for each arm, the step-downs a run took and the minutes to its first one, read from the app's log when the run folder holds it. When no log is there, say "no app log", never 0. Give each change a test that fails before it. Use the reviewer method of ITEM5 (`review.diff` with two planted bugs). Put the chain and STATE edits in `handoff/2026-12-08-fold/desk/KIT3/` (`decisions.jsonl`, dry-run only, plus `STATE-EDITS.md`), with `SUMMARY.md`, and follow "Both" above. The kit had 394 tests before this change: say the new count in `STATE-EDITS.md`.

## Child GNLIC: GameNative F7's hand-over with its licence and source (added 8 Dec, 03:31 UTC)

This is open item 11's uncovered half (`handoff/2026-12-08-fold/desk/ITEM11/SUMMARY.md`: "GameNative F7's hand-over not yet"; chain B18.14, D18.63, D18.81). `.github/workflows/gamenative-f7.yml` runs only on `workflow_dispatch`, so a push of it starts no build. Check that first. If anything would start it on a push, stop and prepare a patch file instead, as ITEM11 did.

Make the workflow put these beside the APK, both in the hand-over ref (`refs/builds/gamenative-f7`) and in the run artifact:
- GameNative's licence text, copied from the pinned upstream tree, with its SPDX name checked at the source;
- a `COPYING`;
- a `SOURCE.md` naming the exact upstream commit and the F7 patches applied;
- a source archive of the exact tree that was built.

Reuse ITEM11's `workflow.patch` approach and its `SOURCE.md` template where they fit. Do not dispatch the workflow, and do not touch `refs/builds/*`. Test the new steps locally, as ITEM11 did (`git apply --check`, the YAML parses, the archive step on the pinned tree, or on a small stand-in if the tree is too large; say which, MEASURED). Use a verifier subagent on a copy with two planted errors, as in ITEM11. Put the chain edits (B18.14's status, and the GameNative lines that D18.63 and D18.81 name) in `handoff/2026-12-08-fold/desk/GNLIC/decisions.jsonl`, dry-run only, with `STATE-EDITS.md` and `SUMMARY.md`, and follow "Both" above. The owner's limits: stop at 97 % of the 5-hour window, and launch no agent at 95 % or more.
