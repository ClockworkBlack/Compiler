# expert/fex, link 13: what to watch on the phone's FEX path, and how FEX's developers make changes

> A frozen copy of the rows below, taken on 6 Dec 2026 so that folds running at the same time do not move them. The slice's meta block and notes are in `chain-inbox/2026-12-04-queue/expert-fex-link13-12.md`.

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| WFD10 | FEX's `HideHybrid` (`8bfa6b817`, 1 Feb 2026, message "Required for Denuvo?"; FEX-2603) defaults to true from its first commit; when set, `CPUIDEmu::SetupHostHybridFlag()` clears the hybrid flag and gives every core core 0's MIDR. At the pin it is marked `"AffectsCodeGen": "false"`. | [doc] | src | [expert/fex/12](../../../../../expert/fex/12-recipes-and-pitfalls.md), section 3.4 | link 13 (link 10); Denuvo-protected x86 code on the phone sees one uniform core type |
| WFD3 | A FEX monthly tag is a main commit and a point release is not: `git describe` on main never shows a `.1` release, and a fix in a `.1` has a different hash on main (for example `0ec72ac1a` in FEX-2611.1 is `feee41a76` on main). | [doc] | src | [expert/fex/11](../../../../../expert/fex/11-bleeding-edge-2026.md), "Invariants" | link 13; a gn build's `git describe` (WDD14) names its base only if read against the right branch |
| WFD2 | No FEX-2612 tag existed at FEX's pin (2 Dec 2026); the newest tags were FEX-2611 (5 Nov) and FEX-2611.1 (11 Nov). | [doc] | src | [expert/fex/11](../../../../../expert/fex/11-bleeding-edge-2026.md), section 9 | link 13; agrees with D13.18 (FEX-2612 not out on 2 Dec) |
| WFD8 | FEX `059a623b4` (11 Nov 2026, main only) decodes `repne bsf` and `repne bsr` as BSF and BSR; before it they decoded as invalid. Its message: "Turns out this is used in the wild by SecuROM. Helps get #6124 further, but doesn't quite fix the game." | [doc] | src | [expert/fex/12](../../../../../expert/fex/12-recipes-and-pitfalls.md), section 3.2 | link 13; copy-protection code paths a 2611-gn build still faults on |
