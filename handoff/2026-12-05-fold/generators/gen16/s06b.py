# ---------- slice 06 logic and open items ----------
fold("WPL1", 12, "L", {"from": "WPD9, WPD11, D12.127, D12.29, D12.24, L12.30, L12.6",
     "therefore": "Three Turnip fault fixes separate the builds L12.6 compares: the A8xx indirect-draw split (Mesa main from 22 Oct 2026), the writes of unused stages' base addresses (9 Nov) and the empty-fragment-shader constant fix (2 Dec). V30 and V38 have none, V39 only the first (by ancestry), R3 (base 23 Nov) the first two and only a Banners-AIO of 2 Dec or later all three (by date); so a GTA V fault seen on V30 or V38 and gone on that AIO cannot be pinned on one change [inferred]."},
     "follows from WPD9 (split; V38 no, V39 yes by ancestry), WPD11 (78fd465cef8, 9 Nov; not in V38 or V39), D12.127 (5de9701e081, 2 Dec; held twin WPD12), D12.29 (R3's base a day before 24 Nov) and D12.24 (Banners-Turnip 20261202). Corrected from the staged text: 'three A8xx fault fixes' became 'three Turnip fault fixes', as 78fd465cef8 is generic and 5de9701e081 fixed a game on an A660, not A8xx-only code; WPD12 (held) replaced by D12.127; L12.30 (the 2 Dec query and FS fixes) added.",
     marks=[{"id": "L12.6", "how": "refined", "note": "three fault fixes by build; the AIO arm changes more than the A830 fixes it lists"}])
fold("WPL2", 12, "L", {"from": "WPD13, WPD15, WPD18, D12.42, D7.5",
     "therefore": "Under GameNative Turnip always takes the debug-flag path in its per-draw render-pass flush, as GameNative always sets TU_DEBUG, and it runs D3D games direct by the prefer_sysmem rule, so transient attachments and GMEM-only savings give GTA V little; the debug path's per-draw CPU cost adds to a frame that was CPU-bound on the one profiled handheld (D7.5), and its size is unmeasured [inferred]."},
     "follows from WPD13 (fast path skipped whenever TU_DEBUG is set), WPD15 and WPD18 (prefer_sysmem; transient memory saved only in GMEM), D12.42 (GameNative always sets TU_DEBUG) and D7.5. Softened from the staged text: 'give GTA V nothing' became 'little' (passes the autotuner or a hard rule sends to GMEM still exist), and the CPU-bound frame is named as D7.5's handheld, not this phone.")
fold("WPO1", 12, "O", {
     "the missing data": "Whether GTA V Legacy or Enhanced issues indirect multi-draws large enough to need WPD9's split, which would make V30 and V38 fault where V39 and later builds do not.",
     "how to get it": "A short `MESA_GPU_TRACES` capture on the phone once the game runs (if WTO2 shows the trace file can be written), or a capture tool that shows indirect draw counts; or the first GPU fault on V30 compared with a Banners-AIO arm (O12.2).",
     "needs": "game running, phone",
     "we expect": "No basis to expect either way: Legacy is a Direct3D 11 game through DXVK, which issues multi-draw indirect only where the game uses indirect draws, and Enhanced's use of ExecuteIndirect is unread [inferred].",
     "it decides": "Whether V30 is safe as GTA V's baseline driver (C12.3)"},
     "from WPD9, O12.2, C12.3. 'We expect' added (the staged table had no column); 'RenderDoc-style' dropped (Turnip has no RenderDoc integration, D12.102); V39 named as the first build with the split (WPD9, by ancestry).")
fold("WPO2", 12, "O", {
     "the missing data": "The CPU cost per frame of GameNative's always-set `TU_DEBUG` (WPD13).",
     "how to get it": "Two cool runs of one scene, f7 bench's verdict per run: one with GameNative's TU_DEBUG and one with it cleared. GameNative adds nolrz to drivers named with 'gen8' (L12.10), so on V30 the line cannot be emptied; the A/B needs a driver named without 'gen8' (AIO or R3), with nolrz typed by hand on the other arm to keep LRZ equal.",
     "needs": "game running, cool start",
     "we expect": "A small difference, likely within run-to-run noise: without flushall or syncdraw the debug path emits no packets and costs only CPU branches per draw (WPD13) [inferred].",
     "it decides": "Whether GameNative's default TU_DEBUG line should be emptied for play"},
     "from WPD13, L12.10. 'We expect' added; the how corrected: on gen8 names GameNative itself adds nolrz (L12.10), so TU_DEBUG cannot be emptied on V30.")
