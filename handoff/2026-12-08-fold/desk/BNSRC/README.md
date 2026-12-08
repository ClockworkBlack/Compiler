# BNSRC: Banana Native F7's hand-over on the pointer route (8 Dec 2026)

**The owner's decision, 8 Dec:** asked whether Banana Native F7 should take the same route as GameNative F7 (GNSRC), the owner said "Yes".

**What changed, in the prepared work only** (`desk/ITEM11`; nothing under `banana/` and no workflow was pushed, since a push there starts a build):
- `workflow.patch` was reworked. The Banana Native workflow gains a **source_archive** input, which can only be set when the build is run by hand; a push never makes the tree's archive. Every build now puts `banana-native-f7-changes.tar.gz` in `source/`: every commit on top of `v0.3.54` (the picks and our patches) as `git format-patch` files. The picks therefore need no upstream pull-request ref. Any files outside git and the recipe archive go in too, as before.
- `SOURCE.md` (the template) has a version for each mode. In pointer mode it names upstream's tag, its commit and its repository, plus the git tree id that `git am` of the patches on that tag must give. `NOTICE.md` and `APPLY.md` say the same.
- Chain: B18.1's proof and status and B18.14's status were edited (`decisions.jsonl`).

**Checked here:** the patch applies to the live workflow (`git apply --check`), and every shell step passes `bash -n`. Both new steps ran on a stand-in checkout in both modes, and `SOURCE.md` filled with no marker left. `git am` of the produced patches on the base gave the built tree's id exactly, a binary change included. Every pick and patch is an ordinary commit (`banana/scripts/apply-picks.sh`), so `format-patch` misses none. Not run on GitHub.

**The risk the pointer takes:** upstream is changing hands (STATE item 9), so `git.eden-emu.dev` could move or drop `v0.3.54`. If the tag stops being reachable while an F7 APK is offered, run one build by hand with **source_archive** on. The same commit gives the same archive.
