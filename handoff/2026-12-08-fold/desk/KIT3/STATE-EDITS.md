# KIT3: STATE edits for the orchestrator (not applied here)

Child KIT3 changed the kit only (commit `86a0d97`). These edits are for the orchestrator to apply in the commit that writes `decisions.jsonl`'s chain edits. Kit tests: 394 before this change, **403** after (MEASURED: `cd kit/tests && F7_LOG_DIR=/tmp/f7-logs python3 -m unittest` ran 403; the 9 new ones are `test_frame_steps.py`, all 9 failing on the old kit). 402 pass; the one failure is `test_verify`'s V30, the test count STATE gives, which passes once the edit below is applied (MEASURED: `chain verify` 19 pass, 1 fail (V30), 3 skipped for the network).

## research/STATE.fixes.md, Kit (needed: `chain verify` V30)

Old: `**Kit** (\`kit/\`): 394 tests pass (59 check the chain;`

New: `**Kit** (\`kit/\`): 403 tests pass (59 check the chain;`

## research/STATE.open-items.md, item 5

Old: `and 7 (\`ab\` and \`compare\` lead with the late-frame share, lower wins for late frames and spread, and no winner below four runs an arm: chain D7.50; step counts and minutes to the first step are still open)`

New: `and 7 (\`ab\` and \`compare\` lead with the late-frame share, lower wins for late frames and spread, and no winner below four runs an arm: chain D7.50; since 8 Dec, commit `86a0d97`, they also give each run's frame step-downs and the minutes to the first, from the game's Share log copied into the run folder, "no app log" where there is none: chain D7.51, D7.53)`

## research/STATE.md, open item 5

Old: `**Kit floor test:** done but for what needs the phone, the battery current's sign and unit (FPS 07's gap 5; \`next-reads.sh\` reads it), and step counts in \`ab\` (gap 7);`

New: `**Kit floor test:** done but for what needs the phone, the battery current's sign and unit (FPS 07's gap 5; \`next-reads.sh\` reads it);`

And after "Fixed on 8 Dec: ..." add: `\`ab\` and \`compare\` give each run's frame step-downs and minutes to the first, from the game's Share log in the run folder (gap 7; chain D7.51).`

## research/fps/07-proving-a-30-fps-floor.md, section 3, gap 7 (a report: the orchestrator's call)

Gap 7 can be marked closed: the late-frame share leads (D7.50) and the step counts and the minutes to the first step are reported (D7.51). What the owner does: after each `ab` run, share the game's log (the game's menu › Share log) and save it into that run's folder (any file name; the kit finds it by its `[nxlaunch]`/`[dm]` lines), then run `f7 compare --a A-FOLDERS --b B-FOLDERS`.

## A caution for the reading

At a 30 cap Banana Native v0.3.54 writes no `frame step: hold` line at all (chain D7.33, D7.34), so a 0 there is expected and says nothing: the late frames are that test. The count tells most at a 60 cap, and in an F7 build whose patch 0015 holds 20 fps (chain D18.199, D18.200; its line is `main: automatic settings: ...`, which the kit counts apart, in `heat log`'s Automatic settings note, not as a step-down).
