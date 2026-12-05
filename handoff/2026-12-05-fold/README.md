# Handoff: the fold-in of 5 Dec 2026, what remains

Written in a hurry when the session ran out of room. Read `chain-inbox/FOLDING.md` and `AGENT-BRIEF.md` (here) first.

## Done and committed
- Fold tool (`f7 chain fold`): all-or-nothing writes, LINK_RESERVE, the chain-check gate, staged-ID matching, "—" labels.
- Phase 2 lists already written: p2-13, p2-14, p2-15, p2-16, p2-17, p2-19, p2-20.
- **Phase 1 written in this commit:** p1-phone, p1-gemini1, p1-gemini2, p1-models, p1-exam, p1-sources (643 folds, 81 edits). `chain check` holds and `chain verify` passes 20 (3 skipped).
- `verify.py`: its guards now name chain IDs, and a contradicted line that a fold has marked is no longer listed as "wrong as written" (`_standing`).
- Tests: recall R7 and R26, the search test (RL9 is now L5.35) and the audit-section test were updated; a new test for `_standing` was added.
- STATE.md, STATE.open-items.md and STATE.fixes.md now cite chain IDs, with no inbox IDs left. Link 9's prediction prose is updated, the README corrections log points at chain IDs, and STALE-FIXED has eight new rows.

## Not verified before the commit (do first)
1. `for c in "index --write" prep "inbox --write" "plan --write"; do python3 kit/f7.py chain $c; done`, then `chain inbox --check`, `chain check` and `chain verify`.
2. `cd kit/tests && F7_LOG_DIR=/tmp/f7-logs python3 -m unittest`. The count is now 362 tests (57 check the chain): update "361 tests pass (56 check the chain)" in `research/STATE.fixes.md`, which check V30 compares. Fix any failure, then commit.

## Phase 2: decisions in `decisions/`, decided but not written
- **Ready (dry run clean when made):** p2-12, p2-18, p2-21, p2-22, p2-23, p2-29.
- **Needs a redo:** p2-11 held about 45 lines only because they belong to another link, which the brief forbids. Its re-decide was killed mid-run.
- **Killed before finishing (no usable file, or a partial one):** p2-24 (link 14) and p2-26 (links 16–17).
- **Never launched:** p2-01 to p2-10, p2-25, p2-27, p2-28, p2-30 and p2-31. Their staged-ID lists are in `lists/`; p2-01 holds the pool and link 0.
- **How to write them:**
  1. Run `python3 integrate.py NAMES` (fix its paths to this folder), then a dry run of `python3 kit/f7.py chain fold decisions/X.jsonl ...`.
  2. Then `--write --date 2026-12-05`, regenerate the generated files, run the tests, commit and push.
  - Phase 1 is now in the chain, so re-check every decision that compared against FK/RD/GR/K/X staged lines; FOLDED.tsv maps them.
- **Twins to keep once:**
  - KED15/KGD8 and UYD1/KBD22;
  - VUD10/WGD8 and TVD9/WED8;
  - XGD2 with EL34/MD11, and XGD3/MD12;
  - VED6/VPD7, VGD4/WID5/QED9, VID1/VFD31/YXD4, VHD18/YXD6, VMD28/VPD5, VMD26/ZAD10/VED2 and VHD11/XOD14;
  - TUD14/TTD7 and TUD15/TTD5;
  - YRD8/YQD4, YRD5/YQD3 and YRD3-4-7/YPD1;
  - XOD1/GD49, XOD11/QFD11, XOD15/UHD17, YYD1/QFD6, ZJD5/VBD8/VND8, ZJL1/VBL1 and WJL1/WKL4;
  - p2-26's QB lines with MD1–MD12 and MO1–MO4.
- **Cross-list holds that free up once their grounds fold:** p2-12's XJD2, XJD3, XJD9 and XJL1 (FKD16, FKD18 and FKL8 are now folded); VDD5 waits on YZD1 (p2-21).

## Points the agents raised for the session (see `notes/p2-*.md`, section 5)
- **p2-12:** D12.67 is partly replaced (four edits). Report fixes for expert/mesa/12 §4 and 13 §5, and for "moving the folder resets DXVK's cache".
- **p2-23:** add STALE-FIXED rows for expert/dxvk/04 §12 and 09 "Extensions". Decide whether to mark D14.36 and S14.2 (link 14's page 1 is 30 bytes into its reserve).
- **p2-22:** decide whether D14.3 is refined or partly replaced. Update the pool registry's citations of moved repositories.
- **p2-29:** `kit/nfl.py` lines 116–117 should say Import User Data wipes the user folder (now verified). Add STALE-FIXED rows for reports 02 §5.3 and 03 B11. Add STATE lines on save states across 2603a→2609b and the boot hang.
- **p2-18:** correct the Winlator Ludashi dates in the horizon note (11 and 14 Nov, per the pool).
- **p2-17:** the present-wait part of D12.55 and the V30 storage-buffer wording in L12.4, S12.1 and C12.5.

## Then the synthesis (task 16)
- Re-read the moved C lines, the spine rows, STATE and its topic pages.
- Re-sit the exam for the changed disciplines.
- The default-branch merge waits for the owner's word "merge".
