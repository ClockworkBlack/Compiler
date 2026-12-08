# ---------- slice 07 logic and open items ----------
fold("WQL1", 12, "L", {"from": "WQD1, WQD2, WQD4, D12.155, D15.15, L15.17, D12.35",
     "therefore": "Under DXVK and VKD3D-Proton, on every build that carries the prefer_sysmem rule (V30 and later), nearly every pass renders direct: hard rules first (tessellation, attachments that do not fit, feedback loops through disable_gmem), then passes with fewer than 5 draws by 'Too few draws to tune', the rest by prefer_sysmem; only single-prim mode, a fragment density map or MSRTSS force GMEM. Tile counts, binning, concurrent binning and conditional loads therefore barely touch GTA V, and the A830's GMEM glitch reports (D12.35) can bite it only in those forced passes or when GMEM is asked for by hand (TU_AUTOTUNE_ALGO, TU_DEBUG=gmem) [inferred]."},
     "follows from WQD1 (hard rules; tessellation and TU_DEBUG order), WQD2 (disable_gmem), WQD4 (autotuner order), D12.155 (env before drirc; held twin WQD3), D15.15, L15.17 and D12.35. Corrected from the staged text: GMEM can also come from TU_DEBUG=gmem and from the forced passes, not only a typed TU_AUTOTUNE_ALGO; 'every build the chain names' narrowed to those with the rule (D15.15 lists them).")
fold("WQL2", 12, "L", {"from": "WQD12, D12.111, D12.60, D12.59, D17.40, D12.20",
     "therefore": T("WQL2")},
     "follows from D12.111 (5529f15f31b, 14 May 2026; held twin WQD12), D12.60 (V30's base), D12.59, D17.40 and D12.20. Staged text as is; WQD12 is held as D12.111, named beside it.")
fold("WQL3", 12, "L", {"from": "D17.41, WQD19, L12.37, L12.10, L17.2, D12.60, O17.7",
     "therefore": T("WQL3")},
     "follows from D17.41 (use_lrz read once at device creation; held twin WQD18), WQD19 (August's LRZ fixes, in V38 by ancestry, not in V30 by date), L12.37 (the file cannot clear a TU_DEBUG flag), L12.10, L17.2, D12.60 and O17.7. Staged text as is; its From re-grounded on D17.41 for the held WQD18.")
fold("WQL4", 15, "L", {"from": "WQD14, WQD16, D14.6, WQD22, S15.11",
     "therefore": "If `TU_AUTOTUNE_ALGO=prefer_gmem` is tried for a DXVK game (S15.11), the A830 loads and stores every attachment in every tile (no conditional loads), its in-pass clears become draws, and trimmed render areas can force slow stores; with DXVK 3.1 or later, which records each pass as a secondary in tiler mode (D14.6), every pass also starts at `LOAD_OP_LOAD` until a clear or discard changes it. The experiment is expected to cost bandwidth, not save it [inferred]."},
     "follows from WQD14, WQD16, D14.6 (held twin WQD21: tiler mode and secondaries hold from DXVK 3.1), WQD22 and S15.11. Qualified from the staged text: the secondary and LOAD_OP_LOAD steps hold only for DXVK 3.1 and later (D14.6); GameNative's default DXVK is 2.4.1-gplasync (C14.1).")
fold("WQL5", 15, "L", {"from": "D12.155, D15.15, D17.40",
     "therefore": "D15.15's 'whether V30 does is unchecked' is answered: upstream reads `TU_AUTOTUNE_ALGO` before drirc at the source (D12.155), and D17.40, from V30's own source, says a typed value replaces the built-in profile."},
     "follows from D12.155 (held twin WQD3) and D17.40 (V30's source, d185f62a24). S15.11 ('TU_AUTOTUNE_ALGO') rests on D15.15 and stands; its note on V30 is answered the same way (left to the session).",
     marks=[{"id": "D15.15", "how": "refined", "note": "its last sentence is answered: V30 also reads TU_AUTOTUNE_ALGO first (D17.40)"}])
fold("WQO1", 11, "O", {
     "the missing data": "The GMEM size the phone's kernel reports to Turnip, on which every tile count (D11.52, WQD10) rests.",
     "how to get it": "Run a Turnip build of Mesa main from 25 Nov 2026 or later (one with `a959556e649`, WQD8) and look in logcat for 'kernel reports … bytes of GMEM': no line means the kernel agrees with the table's 12 MiB; or read KGSL's GMEM size property over adb if the device exposes it.",
     "needs": "build, phone",
     "we expect": "12 MiB, so no warning: `3c1e29e0609` fills each part's table entry from what the kernel reports for it, and Samsung's kernel source gives both A830 entries 12 MiB of GMEM (D11.46) [inferred].",
     "it decides": "Whether D11.52's 10,032 KiB holds on the Fold 7"},
     "from WQD8, D11.46, D11.52. 'We expect' added (the staged table had no column), from 3c1e29e0609's message and D11.46.")
fold("WQO2", 12, "O", {
     "the missing data": "How many of GTA V's passes Turnip renders tiled, and why (WQL1 is from the code, not a capture).",
     "how to get it": "One short `MESA_GPU_TRACES=print` capture in a GameNative container at a cool start, counting `tiledRender` and `forceRenderModeReason` per pass; `forceRenderModeReason` exists only from Mesa main of 28 Aug 2026 (WQD24), so not on V30, and without `MESA_GPU_TRACEFILE` the print goes to stdout (WTD30): set a trace file the owner can pull (WTO2).",
     "needs": "game running, cool start",
     "we expect": "Nearly every pass in sysmem, by prefer_sysmem or 'Too few draws to tune' (WQL1) [inferred].",
     "it decides": "Whether L15.17 and WQL1 hold for GTA V, and whether S15.11 is worth a run"},
     "from WQL1, WQD24, WTD30, WTO2. 'We expect' added; the how corrected: V30 lacks forceRenderModeReason (df96a4daa7, 28 Aug 2026), and the print needs a trace file.")
