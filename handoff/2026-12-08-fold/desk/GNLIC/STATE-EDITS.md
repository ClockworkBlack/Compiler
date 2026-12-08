# GNLIC: the STATE and chain edits for the orchestrator (not applied here)

The workflow change is committed (869034a, then 8585827 with the verifier's findings) and pushed; `.github/workflows/gamenative-f7.yml` runs only on `workflow_dispatch`, so no build ran and `refs/builds/gamenative-f7` is unchanged. Apply these with the chain edits in `decisions.jsonl` (dry run: 4 edits, 0 problems) and, once staged, the two lines in `new-line.jsonl`.

## research/STATE.md, open item 11

Replace the last sentence, "GameNative F7's hand-over is not covered yet." (in `STATE.open-items.md`) with:

> **GameNative F7, in the workflow since 8 Dec (869034a, 8585827), not yet run:** each dispatched build puts GameNative's `LICENSE` (also as `COPYING`), `THIRD_PARTY_NOTICES`, a filled-in `SOURCE.md` and `source/` (a reproducible archive of the tree as built, legacy flavours left out as they hold GPU driver packages: 154.1 MB in 4 parts on `c1dc119`, MEASURED on a stand-in run) into `refs/builds/gamenative-f7` and the `gamenative-f7-apk` artifact ([GNLIC](../handoff/2026-12-08-fold/desk/GNLIC/SUMMARY.md)). GameNative's `LICENSE` notice makes it GPL-3.0-or-later; its `THIRD_PARTY_NOTICES` lists four closed parts with no source (owner's call: chain GNLIC-D1 once folded).

In `STATE.md`'s item 11 summary, after "not pushed: its one push under `banana/` starts a build, so it waits for the owner's word", add: "GameNative F7's half is in its dispatch-only workflow since 8 Dec, not yet run (chain B18.14)."

## STATE.md, "Fixes, and whether they work", GameNative F7 patches

Add: "Its workflow now hands each APK over with its licence, notices and source (8 Dec; `kit/gamenative/README.md`)."

## Owner's calls this raises (for `STATE.open-items.md` item 11)

- **Four closed parts** ride in every GameNative APK and in the source archive as upstream ships them: `libredirect.so` (proprietary), `libsteambootstrap.so`, `libkgslshim.so` (source withheld) and Samsung's `perfsdk-v1.0.0.jar` (its notice: "verify your right to redistribute the SDK"). The F7 APK already carries them; whether a public F7 hand-over may (the study's reading, not legal advice) is the owner's call, as is moving the hand-over off the public repository (B18.14's alternative).
- **Size:** about 155 MB more in the public ref and the artifact for each run (ESTIMATED from the stand-in run); `apk-inspect` downloads the whole artifact within its 15-minute limit.

## After the first dispatched run

- `chain verify --refs` V41 (`kit/f7kit/verify.py`) expects no licence, notice or source file in either ref and will fail for `refs/builds/gamenative-f7`: change its claim in the same commit as D18.63's new state. V40 (the ref holds `GameNative-F7-c0115b2`) fails on any new run, as before.
- D18.63's fact ("neither ref holds a COPYING ...") becomes stale for GameNative F7: mark it Replaced by a D line that reads the ref with `git ls-tree` (B18.14's proof).

## Test count

The kit's tests are unchanged by this work (no code under `kit/f7kit/`); the last line of `cd kit/tests && F7_LOG_DIR=/tmp/f7-logs python3 -m unittest` is in `SUMMARY.md`.
