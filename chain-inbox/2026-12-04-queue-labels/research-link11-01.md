# research, link 11: drivers, runners' driver paths and upscalers in the early reports (01, 02, 06, 07)

> **Slice:** `research-link11-01` · **Prefix:** `KC` · **Sections:** 8 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 12 data lines (as staged: 2 of 28) (marked `src`)

Most of these sections are already in the chain: the A830's missing extensions and mesh shaders (D3.9, D11.35), the driver order (C1.6, replaced), the Adreno 840 frame times (D3.8), the shader counts and cache (D3.12), the Draw distance figures (YFD1, YAD2), the 891.x draw skips (YFD21) and the system-driver gate (D3.7, YFD20). What is new is detail: two upscalers' licences re-read in their own repositories (Snapdragon GSR 2 is BSD 3-clause; Arm ASR is MIT and derived from FSR 2 v2.2.2), Qualcomm's Neural Fusion SDK needing an 8 Elite Gen 6, the runners' notes on why Turnip is slower (a blocking submit, spills at 48 registers, a private-memory field that wraps above 64 KiB), Banana Native's alias path for drivers without placed maps, and front-end versions from report 01. Outside pages are unreachable from here, so the rest stays `report`; four figures name no device and are leads.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 3. Winlator-style compatibility layers in late 2026 | [01-windows-pc-games-on-galaxy-z-fold-7](../../research/01-windows-pc-games-on-galaxy-z-fold-7.md), section 3 | KCD1, KCD2, KCD3, KCD4, KCD5, KCD6 (the front-ends' newest versions are D4.34; GameNative's versions D1.14, D16.2; PostHog D16.25; Mesa 26.1.0 D12.7; the VPC typo WTD8; XDA's Vortek finding D1.13; the Fold 5's Turnip KBD6) | D1.13, D1.14, D4.34, D12.7, D16.2, D16.25 |
| 2.4 Wrappers and architectures | [02-cutting-edge-fixes-build-vs-use-roadmap](../../research/02-cutting-edge-fixes-build-vs-use-roadmap.md), section 2.4 | KCD7, KCD8 (Vortek D1.13, D4.5; Gamescope D1.14; R6 in the measured set-up XAD1; Android's Linux Terminal D10.44) | D1.13, D1.14, D4.5, D10.44 |
| 2.6 Recommended driver order for the Fold 7 | [02-cutting-edge-fixes-build-vs-use-roadmap](../../research/02-cutting-edge-fixes-build-vs-use-roadmap.md), section 2.6 | KCD9; the order itself is C1.6 (replaced by C12.2, C12.3, C12.6), its corrections L12.9 and D12.48 | C1.6, C12.3, C12.6, D12.48, L12.9 |
| 3.1 Bottlenecks (Ocarina remake on Adreno 830) | [06-switch-2-games-natively-alongside-windows-stack](../../research/06-switch-2-games-natively-alongside-windows-stack.md), section 3.1 | KCD10, KCD11 (frame times D3.8; draw counts YFD1; Anka's 59.1 ms D3.10; mesh counts D3.9; the 891.x skips YFD21; shaders and cache D3.12; memory D3.11; heat D3.14, D1.11) | D3.8, D3.9, D3.10, D3.11, D3.12, D3.14, D1.11 |
| 3.2 Mesh shaders on Adreno 8xx | [06-switch-2-games-natively-alongside-windows-stack](../../research/06-switch-2-games-natively-alongside-windows-stack.md), section 3.2 | KCD12 (upstream and Banners' emulation are D12.15, YFD22; the native path D12.15, D11.36; the runners' lowering L3.17) | D3.9, D12.15, D11.35, D11.36, L3.17 |
| 1. Bottom line | [07-closing-open-challenges-banana-anka](../../research/07-closing-open-challenges-banana-anka.md), section 1 | KCD13, KCD14 (the placed-maps gap D3.4, D3.9; the 8 Elite Gen 5 brief D11.35; the gate D3.7; the market draws YAD2; the map limit D7.23) | D3.4, D3.7, D3.9, D11.35, D7.23 |
| 3.2 Driver path | [07-closing-open-challenges-banana-anka](../../research/07-closing-open-challenges-banana-anka.md), section 3.2 | KCD15, KCD16, KCD17, KCD18, KCD19, KCD20, KCD21, KCD22 (the gate and known-good builds YFD20; the Fold7 FauxVkDB report D11.22, D1.13; MR 46551 WTD8; the 891.x foliage compute YFD21; issue #34 D3.9, YUD3) | D3.7, D3.9, D11.22, D12.11, D12.46, C3.5 |
| 3.6 Frame generation and upscaling | [07-closing-open-challenges-banana-anka](../../research/07-closing-open-challenges-banana-anka.md), section 3.6 | KCD23, KCD24, KCD25, KCD26, KCD27, KCD28, KCL1 (Lossless's cost D3.13; SGSR in Qualcomm's brief D11.44; Banana's generators YAD10) | D3.13, D11.44, S11.4, S18.9 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| KCD4 | DroidDeck v0.7.11 added the EA, Ubisoft and Rockstar launchers (report 01) | [doc] | report | [01-windows-pc-games-on-galaxy-z-fold-7](../../research/01-windows-pc-games-on-galaxy-z-fold-7.md), section 3 | link 13; adds to D4.34 (DroidDeck 0.7.11 is the A/B app) and O13.6 |
| KCD7 | GameNative v1.4.1 rewrote its "wrapper-gamenative" driver wrapper for Mali, PowerVR and Xclipse GPUs; Adreno is not affected (report 02) | [doc] | report | [02-cutting-edge-fixes-build-vs-use-roadmap](../../research/02-cutting-edge-fixes-build-vs-use-roadmap.md), section 2.4 | link 16; with D16.23 (wrapper-gamenative failed on a Mali tablet) |
| KCD11 | Banana Native builds shaders in the background since v0.3.40, and v0.3.52-preview added a "Compiling shaders" screen capped at 90 s | [doc] | report | [06-switch-2-games-natively-alongside-windows-stack](../../research/06-switch-2-games-natively-alongside-windows-stack.md), section 3.1 | link 18; adds to D3.12 and D18.44 (the prewarm) |
| KCD13 | Banana Native and DroidPlay Core's merged `oot-perf` work (mesh look-ahead, narrower barriers) cut about 446 to about 200 full barriers a frame with fewer split passes; the project claims no frame-time gain yet | [doc] | report | [07-closing-open-challenges-banana-anka](../../research/07-closing-open-challenges-banana-anka.md), section 1 | link 18; no chain line; report 07's −2 to −6 ms is its own estimate; overlaps TWD12 (the `oot-perf` fix: about 446 to about 200 full barriers a frame, no gain claimed) |
| KCD14 | Banana Native's release notes keep "Ocarina of Time can still run out of memory on some phones" (#438) as a known issue (late Nov 2026) | [doc] | report | [07-closing-open-challenges-banana-anka](../../research/07-closing-open-challenges-banana-anka.md), section 1 | link 18; with D3.11 and D7.23 |
| KCD15 | SamFW lists an Android 17 / One UI 9 build for the SM-F966U dated September 2026, and SamMobile lists Android 17 builds for it in October and November 2026 | [report] | report | [07-closing-open-challenges-banana-anka](../../research/07-closing-open-challenges-banana-anka.md), section 3.2 | link 10; with QBD10 (staged: `F966U1UESECZK2` on Samsung's server, 3 Dec) and C10.1 (hold the firmware) |
| KCD16 | Banana Native's path for drivers without placed maps (report 07 names `vka_fd_alias.h`; report 11 places the Android hardware buffer path in `vka_ahb_alias.h` and calls `vka_fd_alias.h` the opaque-fd one, both in Banana and Swap2-Native): guest pools are allocated as exportable memory and the host maps the memory's file descriptor at the guest address; joins and compaction have their own paths (`join_alias`); compaction must skip alias segments (fixed after v0.3.1), and alias pieces are never merged again (open) | [doc] | report | [07-closing-open-challenges-banana-anka](../../research/07-closing-open-challenges-banana-anka.md), section 3.2 | link 18; how D3.9's missing extension is got around on the phone's driver |
| KCD18 | Qualcomm's driver keeps its own CPU maps after `vkUnmapMemory`: Banana Native issue #265 counted 16,704 `/dev/kgsl` maps (report 07 does not name the device; needs the issue) | [lead] | report | [07-closing-open-challenges-banana-anka](../../research/07-closing-open-challenges-banana-anka.md), section 3.2 | link 18; adds to D7.23 and YOD1 (staged: kgsl 9,069 in #357) |
| KCD19 | Two outside descriptions place Banana Native's memory code in an MIT part: DroidPlay Core PR #296 calls Banana's RAM saver MIT, and OoT Native's README calls Banana an MIT core with GPL-3.0-or-later mesh, compute and frame-generation parts | [report] | report | [07-closing-open-challenges-banana-anka](../../research/07-closing-open-challenges-banana-anka.md), section 3.2 | link 18; with D18.37 (the Android app is GPL-3.0-or-later as a whole, which still governs each F7 APK) |
| KCD20 | By the runners' notes, Turnip v32's `vkQueueSubmit` blocks about one GPU frame on emulated timelines, against 0.1 ms on Banners' A8xx r2 (no device named; needs the notes) | [lead] | report | [07-closing-open-challenges-banana-anka](../../research/07-closing-open-challenges-banana-anka.md), section 3.2 | link 12; with D12.10 to D12.12 (the KGSL wait fixes) |
| KCD21 | By the runners' notes, Turnip compiles raw global-memory helper loads to one block each (2 µs against 0.03 µs per vertex), ir3 spills at its 48-register cap, and large compiles take 6–22 s per shader (no device named; needs the notes) | [lead] | report | [07-closing-open-challenges-banana-anka](../../research/07-closing-open-challenges-banana-anka.md), section 3.2 | link 12; adds to D12.46 (heavy spilling on a POCO F7 Ultra) |
| KCD28 | Qualcomm says its own frame generation adds one extra rendered frame of input latency | [vendor] | report | [07-closing-open-challenges-banana-anka](../../research/07-closing-open-challenges-banana-anka.md), section 3.6 | link 18; with D18.25 and S18.9 (frame generation off) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| KCL1 | One extra rendered frame at Ocarina's base rates on this phone (15–25 fps) is 40–67 ms more input latency, on top of the GPU time the generator takes from a GPU that is already the limit: frame generation stays off while proving a floor | KCD28, D3.13, D7.1 | link 18 (S18.9, C7.5) |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| KCO1 | Whether Mesa's 24 Nov A830 private-memory fix (D12.11) also removes the size field's wrap above 64 KiB that Anka reports (KCD22) | Read the fix in the pinned Mesa tree, and Anka's step 13 reproducer when its page can be opened | a desk read | whether C3.5's report to Mesa is still needed |

## Corrections found

- Report 07 (section 3.2) puts Banana Native's alias path in `vka_fd_alias.h`; report 11 (claim D4d, its evidence E8) says the Android hardware buffer path is `vka_ahb_alias.h` and `vka_fd_alias.h` is the opaque-fd path (KCD16). Neither was re-read in Banana's source here.
- Report 06 (section 3.2) gives the stock A830 driver that lacks mesh shaders as 512.800.48 and itself notes that `0x80320048` would be 512.800.72; the phone reads 512.800.39 (D11.13), so the figure says nothing about the owner's driver.
