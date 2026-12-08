# Staging report, exam part 2 (8 Dec 2026)

The slice: [chain-inbox/2026-12-08-exam/exam-part2.md](../../../../chain-inbox/2026-12-08-exam/exam-part2.md), the graders' 27 fixes from gamenative, gpu, heat, measurement, switch, turnip, vulkan and wine.

## Result

- **Staged:** 27 of 27, as 2 data lines (EYD1, EYD2) and 26 logic rows (EYL1–EYL26). One fix was split into a fact and its inference, so there are 28 rows. 16 rows change an existing line's text, From or marks: L5.6, O8.2, D6.33, D5.53, O17.2, L5.31, O9.14, L10.35, L5.37, O17.6, C12.7, L5.12, O11.1, C8.4, C12.3 and S13.4. 12 rows are new lines.
- **Left out:** 0. Every fix held at its source. No standing or staged line already held a fix's text. Where the fact itself was already in the chain (cause "line exists but was not found"), the staged row adds the missing link, mark or From entry, not the fact a second time.
- **Corrected before staging:** 4.
  - switch Q4: the grader listed "R3, Banners-AIO, V39 Patched" as Turnips that list `VK_EXT_mesh_shader`. The sources show it for R3 and V39 Patched only; for Banners it is a compute mesh path (EYL13).
  - vulkan Q5 fix 2: split into the fact (EYD1, [doc]) and the inference about GameNative's 60 Hz (EYL23).
  - measurement Q5 fix 1 (EYL11) and switch Q5 fix 1 (EYL14): the clock times are now durations, because the form allows no clock times.
  - Two smaller wording changes: EYL18 says "sysmem unless GMEM is clearly better" (D12.61's words) instead of "mostly sysmem"; EYL6 says "near run A's 21.9 fps".
- **How each was checked:**
  - src 1: EYD1, re-read in AOSP android16-release `GameManagerService.java` and LineageOS `FrameRateOverrideMappings.cpp`.
  - repo 25: the logs and `timeline.tsv` recomputed (run E's status-2 medians; the house windows by CPU cap; the 1 Dec prewarm lines; the `panel` values), the kit's code, reports and audits, the chain lines through `chain show` and `find`, and `git ls-remote` plus the tree of `refs/builds/gamenative-f7`.
  - report 1: EYD2. The builder's release page could not be reached from this session, so it rests on the research note and report 11.
  - The meta block counts data lines only: 1 of 2.
- **The form check:** `python3 kit/f7.py chain inbox --check chain-inbox/2026-12-08-exam/exam-part2.md` passes ("every one is in form"). As asked, no `--write`, no index, no tests, no commit.

## For the lead

- **The prefix is `EY`, not `TB`.** `TB` is the prefix of `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-02.md`, and TBD1 and later IDs are in `FOLDED.tsv`, so the check would fail on a second `TB` slice. `TA` is taken the same way, by `research-12-fold7-heat-fix-link5-01.md`, with 32 rows in `FOLDED.tsv`. Part 1 needs another prefix too.
- **`chain-inbox/2026-12-08-exam/README.md` still names `TB` (and `TA`).** It needs the new prefixes. I did not edit it.
- **Corrections found** (in the slice):
  - Build 3's section 14 still says +12–24 %, against its own 3 Dec correction.
  - FPS 07, section 1 still lists report 12's cap rows that were withdrawn on 5 Dec.
  - O8.2 tells a session to sign a build the hand-over ref does not hold.
