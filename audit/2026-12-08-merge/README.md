# The merge of 8 December 2026: two lines of work made one

**Result:** branch `ccr-c51c927a-rdkhdg-merge` now holds everything. It is the larger line of work (`ccr-5de7fa6e-ud0c6z`, which already held the default branch `claude/fold7-research` and about 1,050 commits of the 4–8 Dec work) with the 39 commits of the other line (`ccr-c51c927a-rdkhdg`, up to `c7e9806c`) ported onto it. No other branch holds anything this one lacks ([branches.md](branches.md)). The chain check, `chain verify` (20 of 23 checks; 3 need the network), the kit's 418 tests and the source pool's 31 tests all pass. Nothing was force-pushed, no branch was deleted, and no branch from before the 2 Dec privacy rewrite was merged. Which branch becomes the default is the owner's call.

## Why this base
Both lines grew from the same commit, `95fce4bb` (7 Dec). The larger line had folded most of the same evidence (the 3–4 Dec phone runs, the expert notes, the pool digest) and newer evidence besides: the phone's adb reads and run A2 of 5 Dec, Banana Native build 5, the owner's decisions of 8 Dec, the owner's testing guide. Its chain has 20 links on numbered pages (`chain/05-heat.2.md` …); ours had 19 with continuation files (`chain/05b-heat-continued.md`). The two had given **the same IDs to different facts** (343 of our 358 new IDs exist there with another meaning), so our lines were re-numbered into its next free IDs, never the other way round.

## What came across from our line

| Part | What happened | Record |
|---|---|---|
| Chain, links 1–6 and 9 | 10 new lines, 94 edits; 98 already there; 11 conflicts, all to the base | [report](report-links-1-6-9.md), [map](map-links-1-6-9.tsv) |
| Chain, links 7, 8, 10, 16–18 | 32 new lines, 54 edits; 109 already there; 7 conflicts, all to the base | [report](report-links-7-8-10-16-17-18.md), [map](map-links-7-8-10-16-17-18.tsv) |
| Chain, links 11, 12, 15 | 25 new lines, 27 edits; 64 already there; 17 conflicts, all to the base | [report](report-links-11-12-15.md), [map](map-links-11-12-15.tsv) |
| Chain, links 13, 14, 19 | 19 new lines, 27 edits; 108 already there; 8 conflicts, 5 to ours | [report](report-links-13-14-19.md), [map](map-links-13-14-19.tsv) |
| STATE.md and its topic pages | One page under its 32 KB budget; 29 facts from our line added; phone and GPU reads moved to the new [STATE.phone.md](../../research/STATE.phone.md); STALE-FIXED.md and the corrections log joined | [state-compare.md](state-compare.md) |
| Kit, research and audit files | 18 files added, 20 merged by content; the kit's start check before `f7 ab` and `f7 repeat`, `f7 report FILE`, the Enhanced manifest and `winediag`, the source pool's new code; our continuation-file scheme dropped | [files-and-kit.md](files-and-kit.md) |
| The Gemini fact-check (old branch, after `c7e9806c`, to `1b697777`) | 44 new lines, 25 edits; 6 already there; 2 conflicts to the base (the owner's pointer route) | [report](report-gemini-fact-check.md), [map](map-gemini-fact-check.tsv) |
| Other branches | None holds unique content; the 8 Dec code reads (`chain-inbox/2026-12-08-code-reads/`) staged, not folded | [branches.md](branches.md) |

The maps have one row per changed line of ours: `same` (the base held the fact; the ID it has there), `new` (the ID it took), `edit`, `conflict-*`, `dropped` (with the reason, mostly a full page or a wording change only). Every mark of ours in the moved documents (the fold-in record, the staged measurement gaps, the 3 Dec audit) was rewritten to the merged IDs from these maps.

## The conflicts that matter to the owner
- **When a run may start:** headroom 0.55 (the base, run A2 of 5 Dec), not our 0.70.
- **What moves Samsung's CPU caps:** the skin heat *and* the app's load, different by scene (the base, 5 Dec), not the skin alone (ours).
- **The swap after a restart:** zram is memory, so a restart empties it and it refills in minutes (the base), not "a restart does not empty it" (ours).
- **GPU time against the clock:** exponent 0.83 from all 716 play windows (the base), not 0.86 from the expert pass (ours).
- **Patch 0001 to WineHQ:** withdrawn, as Wine's rules refuse AI-written code (the base); our "send it in the code freeze" is gone.
- **The F7 source for Banana Native:** the owner's pointer route of 8 Dec (the base), not the whole upstream tree in our release (ours).
- **Ours won:** the DXVK order, one change a step with its bisect (C14.12, L14.80–L14.83), and Dolphin's picture direction coming from its Screen Orientation setting, not the grip (L19.72).

## Still to do
- `chain-inbox/2026-12-08-code-reads/` is staged, not folded; its prefixes `GD` and `TD` clash with staged IDs in `FOLDED.tsv` and need new ones first. Two of its lines touch the DXVK ladder (gplasync's async default; DXVK 3.2.1 tagged 8 Dec).
- B13.1's "a blank version_code builds 7015" was not ported, as the base's Wine workflow lacks that change; see [files-and-kit.md](files-and-kit.md) for the workflow's state.
