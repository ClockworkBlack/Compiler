# Staging report 1: the exam graders' fixes, android to engineering (8 Dec)

Slice: [chain-inbox/2026-12-08-exam/exam-part1.md](../../../../chain-inbox/2026-12-08-exam/exam-part1.md), prefix `EX` (the lead's change from `TA`, which was taken).

**Fixes read:** 28 (android 6, architecture 4, dolphin 5, dx12 4, dxvk 1, engineering 8).

**Staged: 26.** 27 rows: 8 data lines (EXD1-EXD8) and 19 logic lines (EXL1-EXL19); dolphin Q1 fix 2 gave two rows, its quotes as EXD2 and the inference split off them as EXL11. Changes to the open items O12.1 and O19.2 sit in the Logic table (EXL14, EXL13), as they change standing lines' text; the Open items table is empty.

**Left out: 2.**
- dolphin Q4 fix 1 (append to L19.17 that Reborn's PC launcher in GameNative puts Dolphin's JIT under FEX): L1.14 holds it word for word, and L19.17 is L1.14's ground, so the append would be circular.
- engineering Q1 fix 5 (keep `--latency`, FrameTimeline cannot see the SurfaceView, `--timestats` a cross-check): D20.74 holds both halves.

**Corrected: 6.**
- architecture Q1 fix 1 (EXL7): the local clock time dropped; "a cold or emptied cache" dropped (on 1 Dec part of the list was cached, L10.32); the 29 % and 45 % windows noted as not like for like.
- architecture Q2 fix 1 (EXL8): the cited heading 'If you stay on official GameNative' does not exist; the paragraph is under "Before installing".
- dolphin Q3 fix 2 (EXL13): O19.2 has no 'Open items that would move it' field (that is a conclusion's computed field); placed in 'How to get it'.
- dx12 Q3 fix 1 (EXL14): V38 "as V30 ... Tile mapping works" implied a measured tile mapping; no driver has mapped a tile (D15.49), so it is written as expected and unmeasured.
- dx12 Q4 fix 2 (EXL16): D14.54 (5-12 % over the whole benchmark, 1.5-2.3 times the long frames) added beside the 4 %.
- engineering Q1 fix 3 (EXD4): V13 fails once `f7 report` reads the overruns, not merely when they are persisted.

**Checked (data lines):** src 2 (EXD1: Dolphin `DriverDetails.h` at 2609b `3a5b3743`, lines 347-353; EXD3: DXVK at tags v2.4.1 and v2.7, fetched 8 Dec), repo 5 (EXD4-EXD8: the kit's code and tests, EXD5 by running V11's runs through `stats.floor_test`), report 1 (EXD2: Dolphin PR #14899's page and GitHub's API were refused from this session; read in the repository's verification note). Every logic line's chain IDs were read with `chain show`; the reports and logs each fix names were read at the cited section or line.

**Corrections found in a report:** [DXVK 20](../../../../research/upstream-dxvk/20-dxvk-on-the-fold-7.md), section 9, says 'Enabled extensions:' shows whether `VK_EXT_memory_budget` was enabled; it never does (passive), and 2.4.1 has neither that heading nor a 'Memory:' block.

**Check:** `python3 kit/f7.py chain inbox --check chain-inbox/2026-12-08-exam/exam-part1.md`: "1 slice file(s); every one is in form." Not run, as asked: `chain inbox --write`, `chain index --write`, the tests.
