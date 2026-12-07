# Changes to the expert files

Newest first. Add a line whenever a pin moves or a statement is corrected, so a reader can tell how fresh a file is and what was once wrong.

| Date | File | What changed |
|---|---|---|
| 7 Dec 2026 | mesa/04, mesa/11, dxvk/03 | mesa/04 section 12: `vk_xwayland_wait_ready` was Mesa's own option until `41c9070e3a` (landed 4 Jul 2026) and V30's base `642bed9eba` still reads it, so V30's Mesa may read it on the phone [inferred], replacing "read by something other than this Mesa". mesa/11 section 4: `mesa_logd` lines compile to nothing without `MESA_DEBUG` (`buildtype=debug` only), so no `MESA_LOG_LEVEL` brings them on a release build. dxvk/03 section 3.2: Turnip withholds its cached non-coherent type only on 32-bit ARM, so a 64-bit build offers it; DXVK does not use it. Step 6's wave 4 (chain D12.193, D12.298, D12.366) |
| 5 Dec 2026 | fex/01 | Section 6 and "Not covered": the Fold 7's CPU part 0x001 is read from the phone's `/proc/cpuinfo` (implementer 0x51, part 0x001) [F7], no longer inferred from the probe's "Oryon-1" |
| 5 Dec 2026 | mesa/04 | Section 8, stage hash: what changed after the pin, `00b0242200` (landed 4 Dec, not in 26.3): the unaligned-dispatch flag is an internal shader flag (`VK_SHADER_CREATE_UNALIGNED_DISPATCH_BIT_MESA`), hashed whole; the pin's text stands for the pin |
| 4 Dec 2026 | 01-stack-on-the-fold7.md | Sections 5 and 8: landing dates for `103887766cb` (8 May), `aa26be6ea94` (2 Jun) and `82b868960e0` (23 Sep 2026); V30's base (`642bed9eba`, 25 Apr) placed against both: it lacks `103887766cb` and still accepts `noconform` (no effect on the A830) [inferred] |
| 4 Dec 2026 | mesa/01, 02, 03, 04, 05, 06, 09, 10, 15 | Commit dates given as the date each landed on main (committer date), where author dates had stood: `2b0901be020`, `1b93a4b7787`, `d6767255ce2`, `36c632c5303`, `db5503a26f7`, `358c9e045a6`, `a22d259f797`, `3a8ab87f927`, `515a6b045b3`, `d0d6612b58e`, `f5bf54ac837`, `584a0997c8e` (landed 12 Jul, not 28 May), `481a0c40f7d`, `9931034dca0`, `14656cee8c3`, `7638039f12d`, `789e7651610`, `07f3b0b45d3`, the `046f0aea54f` group, `8d91b02391e`, `cd6564aba7d`, `a3c6dff67a6`, `a4a7807c0c5`, `7e40a350598`, `75fad9e2c4e` (landed 2 Apr, first in 26.1), `85dea57e567`, `2061a5ee618`, `712e23c1b30`, `f6e1717e242`, `791d6d0fafe`, `e4415d24616` |
| 4 Dec 2026 | mesa/11, mesa/README | `noconform` left main on 23 Sep 2026 (`82b868960e0`, written 10 Apr), first in 26.3, not in April; V30 still accepts it, with no effect on the A830, replacing a [lead]. mesa/11 also dates `b101aecb03e` and `f0db87c0a43` by landing |
| 4 Dec 2026 | mesa/12 | `9931034dca0` landed on main 20 Apr 2026 (26.2) and was also picked into 26.1.0 (its release notes) |
| 4 Dec 2026 | dxvk/06, dxvk/07, dxvk/09, dxvk/README | D3D9's masking of other vendors as AMD (RX 6700 XT) is from v2.7 (`d121ec5d`, landed 30 Apr 2025); GameNative's default 2.4.1-gplasync passes Qualcomm's own vendor ID |
| 4 Dec 2026 | dxvk/08, dxvk/11 | GameNative 1.4.1 sets no `DXVK_FRAME_RATE` and removes it before launch: the cap is the FPS limiter, `DXVK_CONFIG=dxgi.maxFrameRate=30` the fallback (chain C14.5). dxvk/08 section 11: XCB, not only Wayland, returns the dummy 1920x1080 at 60 Hz |
| 4 Dec 2026 | dxvk/09 | Extensions table and P8: `dxvk.maxMemoryBudget` does nothing without VK_EXT_memory_budget (`updateMemoryHeapBudgets()` returns first) |
| 4 Dec 2026 | fex/01 | Section 6 and "Not covered": the Fold 7's CPU part 0x001 inferred from the D3D12 probe's "Oryon-1" [F7], replacing a lead |
| 4 Dec 2026 | fex/03 | IR.json declares 445 ops, not about 440 |
| 4 Dec 2026 | fex/04 | Fault-free synchronous faults dated per frontend: ARM64EC `27cfd41bf` (13 Oct, FEX-2611), WOW64 `5b5ac681f` (22 Nov), Linux `ff2e21451` (23 Nov); `065ea01e1` only removed the old path |
| 4 Dec 2026 | fex/08 | GameNative 1.4.2's Enable Anti-Cheat runs FEX's Linux user mode on the phone; the banner and "Not covered" no longer say nothing of it runs there |
| 4 Dec 2026 | fex/09 | Section 6, the patch 0006 row and P5: Wine's `services.exe` kept FEX's three config locators and GameNative's per-program file, so the service did not run at FEX defaults; 0006's need is untested |
| 4 Dec 2026 | dolphin/03, dolphin/04 | "How to check": a unit-test pass is gtest's `[  PASSED  ]` with no `[  FAILED  ]`, not the script's total. dolphin/03 section 9: the phone's 4 KiB pages [F7] mean the small-page fastmem path |
| 4 Dec 2026 | dolphin/05 | "Logging to file": the setting's description says render_time.txt; the file is render_times.txt |
| 4 Dec 2026 | dolphin/10 | `5e03c37c` merged four days before the pin (merge `1c5badad`, 29 Nov), not six |
| 3 Dec 2026 | mesa/05, mesa/12, mesa/15 | The 4 GiB rollover workaround never took effect on KGSL before `df911094d36` (12 Nov 2026), so 26.3.0 and 26.3.1 on phones lack it rather than carry a broken one; `5b2db4b8e3e` was picked into 26.3.0 and 26.2.7 |
| 3 Dec 2026 | dxvk/06, dxvk/09 | `d3d11.maxFeatureLevel` replaces the computed maximum at device creation and can raise it, not only cap it |
| 3 Dec 2026 | dolphin/07-android-app.md | Android strings: no sign in the tree that they are translated through Transifex (`.tx/config` covers only `Languages/po`) |
| 3 Dec 2026 | 00-ai-rules.md | Mesa's first AI rule dated 6 Apr 2026 (`f015600c89a`, disclosure in the contribution guide, written 15 Mar), not 15 Sep 2026, which is when `AGENTS.md` was written; history dates marked as author dates |
| 3 Dec 2026 | all | First version, checked against the commits in [pins.json](pins.json) |
