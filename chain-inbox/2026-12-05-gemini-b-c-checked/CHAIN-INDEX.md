# Chain index: chain-inbox/2026-12-05-gemini-b-c-checked

Written by `python3 kit/f7.py chain index --write`; do not edit by hand. It maps this folder's research onto the chain of thought (`chain/`): for each file its sections and the chain lines that cite them. "not cited yet" marks a section no line cites, itself, above it or inside it: what is left to check and fold in (a fact may still be in the chain through another section or file). Look a line up with `python3 kit/f7.py chain show ID`; read a cited section with `chain read ID`; list a file's lines with `chain sources FILE [SECTION]`.

- Files: 6; cited by the chain: 0; not cited: 6.
- Sections: 52; in the chain: 0; not cited yet: 52.
- The same list for a program, `CHAIN-QUEUE.json` (`python3 kit/f7.py chain queue chain-inbox/2026-12-05-gemini-b-c-checked`): 0 ready to fold in, 0 need a label first, 0 staged in `chain-inbox/` (read, waiting to be folded in), 52 hold nothing to fold in.
- Labels: [F7] this phone's own logs, [F7-other] another person's Fold 7 (saying whose), [8E] another Snapdragon 8 Elite device (not a Fold 7), [other] other hardware, [doc] source or documentation, [vendor], [report], [inferred], [lead].

## Files no chain line cites

- `README.md`: 5 Dec: Gemini reports B and C, checked at their real sources
- `checks/banana.md`: Banana Native: Gemini's claims BN1–BN11 checked at their sources (5 Dec 2026)
- `checks/driver-package.md`: P3 (Qualcomm pre-release GPU driver package): Gemini's G1–G34 checked at the sources
- `checks/dxvk.md`: DXVK claims DX1–DX13: checked at the source
- `checks/fex.md`: FEX claims FX1–FX10: checked at the sources (5 Dec 2026)
- `checks/turnip.md`: Fact-check: Gemini P2 runner source lines, Turnip and Mesa (TU1–TU12)

## Files

### README.md

- **Title:** 5 Dec: Gemini reports B and C, checked at their real sources
- **Labels used:** [F7] [8E] [doc] [report] [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Data | **not cited yet** |
| Logic | **not cited yet** |
| Open items | **not cited yet** |

### checks/banana.md

- **Title:** Banana Native: Gemini's claims BN1–BN11 checked at their sources (5 Dec 2026)
- **Labels used:** [doc] [vendor] [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Verdicts | **not cited yet** |
| Found while checking (not claimed by Gemini) | **not cited yet** |
| Staged lines | **not cited yet** |

### checks/driver-package.md

- **Title:** P3 (Qualcomm pre-release GPU driver package): Gemini's G1–G34 checked at the sources
- **Labels used:** [doc] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Pins I resolved myself | **not cited yet** |
| Verdicts, G1–G34 | **not cited yet** |
| · What the source adds that Gemini missed or got wrong | **not cited yet** |
| Corrected read-only phone checks (none changes anything; no root) | **not cited yet** |
| · Changes state (not for the read-only list) | **not cited yet** |
| Staged lines | **not cited yet** |

### checks/dxvk.md

- **Title:** DXVK claims DX1–DX13: checked at the source
- **Labels used:** [8E] [doc] [report] [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| DX1: the adapter gate (priority) | **not cited yet** |
| DX2: tiler mode and driver-specific behaviour (priority) | **not cited yet** |
| DX3: frame limiting (priority) | **not cited yet** |
| DX4: shader cache and gplasync | **not cited yet** |
| DX5: DXGI vendor hiding and memory clamps | **not cited yet** |
| DX6: DXVK 2.5 timeline semaphores and staging throttle | **not cited yet** |
| DX7: GTA V app profile and cachedDynamicResources | **not cited yet** |
| DX8: sparse resources and the feature level | **not cited yet** |
| DX9: ARM64EC and ARM64X | **not cited yet** |
| DX10: 256 bytes of push constants | **not cited yet** |
| DX11: "a Vulkan 1.4 driver is needed in practice" | **not cited yet** |
| DX12: QueryVideoMemoryInfo on unified memory | **not cited yet** |
| DX13: the CI artifact of the 3.2 commit | **not cited yet** |
| Staged lines | **not cited yet** |

### checks/fex.md

- **Title:** FEX claims FX1–FX10: checked at the sources (5 Dec 2026)
- **Labels used:** [doc] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Verdicts | **not cited yet** |
| · FX10 (priority). GameNative master moved past f674209 on 4 Dec with #2562 (27468b6) and #2358 (bfc724a) | **not cited yet** |
| · FX1. VectorTSOEnabled false, MemcpySetTSOEnabled false, HalfBarrierTSOEnabled true | **not cited yet** |
| · FX2. GameNative's default preset is Intermediate, via FEXCorePresetManager.getEnvVars | **not cited yet** |
| · FX3. At bfc724a neither FEX_ENABLECODECACHINGWIP nor FEXOfflineCompiler64 appears in BionicProgramLauncherComponent.java | **not cited yet** |
| · FX4. GameNative/FEX main has no gamenative/UPSTREAM, gamenative/series or patches | **not cited yet** |
| · FX5. FEX's 39-bit vs 47-bit address-space handling not found | **not cited yet** |
| · FX6. TPIDRRO_EL0 for RDPID/RDTSCP, from the FEX-2611 release notes | **not cited yet** |
| · FX7. FEX-2611.1 is the newest release; #6123 merged on main; FEX 2612 seen only on third-party pages | **not cited yet** |
| · FX8. StrictInProcessSplitLocks default false | **not cited yet** |
| · FX9. MemStoreTSO emits stlrb/stlrh/stlr | **not cited yet** |
| Staged lines | **not cited yet** |

### checks/turnip.md

- **Title:** Fact-check: Gemini P2 runner source lines, Turnip and Mesa (TU1–TU12)
- **Labels used:** [8E] [doc] [report] [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Verdicts per claim | **not cited yet** |
| · TU1: V30's 128-wide waves (priority) | **not cited yet** |
| · TU2: KGSL zero-timeout wait | **not cited yet** |
| · TU3: concurrent binning, nolrz, nocb, TU_DEBUG table | **not cited yet** |
| · TU4: LRZ commits | **not cited yet** |
| · TU5: prefer_sysmem | **not cited yet** |
| · TU6: run-time controls | **not cited yet** |
| · TU7: ray-tracing fuse and name | **not cited yet** |
| · TU8: release facts | **not cited yet** |
| · TU9: open MRs | **not cited yet** |
| · TU10: Banners' 660-test result | **not cited yet** |
| · TU11: nocb/forcecb | **not cited yet** |
| · TU12: repositories | **not cited yet** |
| Staged lines | **not cited yet** |
