# research, link 10: the Fold 7 as a platform in the early reports (specs, Samsung's software, memory, the sandbox)

> **Slice:** `research-link10` · **Prefix:** `KB` · **Sections:** 10 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 1 of 11 data lines (as staged: 1 of 23) (marked `src`)

The one fact re-read at its origin is report 10's claim that Android's app seccomp filter traps `futex_waitv`, `rseq` and `openat2`: none of them is in Bionic's app syscall lists (AOSP's GitHub mirror), and a call outside them returns `SECCOMP_RET_TRAP`, a SIGSYS. Report 10 also dates Google Play's 16 KB rule to 31 May 2026, against the chain's 1 Feb 2027 (D10.38), with no source. The rest is small detail the chain lacks, from the early reports (01, 02, 06, 07): the phone's storage and charging, the Fold 8's launch, an XDA report of a Fold 5 fixed by a Turnip switch, Banana Native's memory breakdown and its v0.3.43 memory and audio changes, DroidPlay Core's file-backed pools, lmkd's defaults and a press test of RAM Plus on an S25 Ultra. Outside pages cannot be opened from here, so those lines stay `report`; three figures name no device and are leads. Most of the phone's specs, the phantom-process limit, the Samsung GOS fine, the unlock lock and the crowd data are already held or staged.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 6. Galaxy Z Fold 7 specifics (verified) | [01-windows-pc-games-on-galaxy-z-fold-7](../../research/01-windows-pc-games-on-galaxy-z-fold-7.md), section 6 | KBD1, KBD2, KBD3, KBD4, KBD5 (weight and battery are staged as HD18; seven years of updates XFD3; Game Booster's resolution TTD9; the 32-child limit XZD16, TSD13; the GOS claim is DroidDeck's, D4.4) | D1.1, D10.24, D1.11, D5.53, D13.32, D17.31, D4.4 |
| 2.5 OEM differences (Samsung) | [02-cutting-edge-fixes-build-vs-use-roadmap](../../research/02-cutting-edge-fixes-build-vs-use-roadmap.md), section 2.5 | KBD6, KBD7, KBD8 (the Korean GOS order and fine are staged as TSD56) | D4.34, D5.37 |
| 3.3 Why do the Magic V5 (83%) and S25 Edge (90%) beat the Fold 7 (67%) and S25 Ultra (62%)? | [02-cutting-edge-fixes-build-vs-use-roadmap](../../research/02-cutting-edge-fixes-build-vs-use-roadmap.md), section 3.3 | KBL1 (the figures are D1.8 and TRD19) | D1.8, L1.16 |
| 8.2 Open questions (could not be verified) | [02-cutting-edge-fixes-build-vs-use-roadmap](../../research/02-cutting-edge-fixes-build-vs-use-roadmap.md), section 8.2 | nothing new: questions only, each answered by report 03 or held (MR 46551 merged; the stock driver D11.13; Box64 against FEX D1.10; GOS D4.4; coolers D5.51) | D1.10, D4.4, D5.51, D11.13 |
| 3.4 Memory on 12 GB vs 16 GB | [06-switch-2-games-natively-alongside-windows-stack](../../research/06-switch-2-games-natively-alongside-windows-stack.md), section 3.4 | KBD9, KBD10, KBD11, KBL2 (RAM saver and Soft textures are XED9, YED7; RAM Plus D10.16, D10.55; the 9 GiB pool D3.11) | D3.11, D10.16, D10.55, L3.18 |
| 3.3 Memory on 12 GB | [07-closing-open-challenges-banana-anka](../../research/07-closing-open-challenges-banana-anka.md), section 3.3 | KBD12, KBD13, KBD14, KBD15, KBD16, KBD17, KBD18, KBD19 (the 65,530 limit and the #357 counts are D7.23, YOD1, YQD2; the profile's switches XED9, XZD14; `onTrimMemory` is rejected, B4.18–B4.22) | D3.11, D7.23, D10.16, D10.55, D4.40 |
| 3.8 Fold 7 specifics | [07-closing-open-challenges-banana-anka](../../research/07-closing-open-challenges-banana-anka.md), section 3.8 | KBD20, KBD21 (the screens are D10.24, D18.26; fold handling D10.27, D18.27; Android 17 builds MD8, QBD10) | D10.24, D18.26, D10.27, D18.27 |
| 6. Measurement plan updates (Fold 7) | [07-closing-open-challenges-banana-anka](../../research/07-closing-open-challenges-banana-anka.md), section 6 | nothing new: a test plan, replaced by report 12's run A and the open items (O9.1, O9.2) | O9.1, O9.2 |
| 2. Permanent Non-Root Lockdown and Android 16 Userspace Rules | [10-gemini-fact-check-of-research-archive](../../research/10-gemini-fact-check-of-research-archive.md), "2. Permanent Non-Root Lockdown and Android 16 Userspace Rules" | KBD22, KBD23 (the lock is D10.6, D10.7; 4 KB pages D13.28, C10.3; the child-process switch XZD16) | D10.6, D10.7, D10.38, D13.28, D13.31 |
| Works cited | [10-gemini-fact-check-of-research-archive](../../research/10-gemini-fact-check-of-research-archive.md), "Works cited" | nothing new: a source list that the report itself says is not tied to any passage | — |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| KBD8 | GameNative v1.4.0 fixed game launches on ColorOS 17 (report 02) | [report] | report | [02-cutting-edge-fixes-build-vs-use-roadmap](../../research/02-cutting-edge-fixes-build-vs-use-roadmap.md), section 2.5 | link 16; adds to D16.2 (v1.4.0's contents) |
| KBD9 | Banana Native's Donkey Kong Bananza wiki page shows 6.3–8.1 GB resident on a 16 GB phone; the phone is not named in report 06 (needs the wiki page) | [lead] | report | [06-switch-2-games-natively-alongside-windows-stack](../../research/06-switch-2-games-natively-alongside-windows-stack.md), section 3.4 | link 18; another game's memory, beside D3.11 and XZD27 (staged) |
| KBD10 | Banana Native v0.3.43 brought RAM saver's Strong level, a texture-cache cap and a per-category `[mem] rss:` log line (its release notes, as reports 06 and 07 read them) | [doc] | report | [07-closing-open-challenges-banana-anka](../../research/07-closing-open-challenges-banana-anka.md), section 3.3 | link 18; dates XED9 (staged: Strong caps at a sixth of MemTotal) |
| KBD11 | Banana Native has a low-memory mode for Fire Emblem (`DM_VK_LOW_RAM`); it is not confirmed for Ocarina (report 06, from the Fire Emblem wiki page) | [doc] | report | [06-switch-2-games-natively-alongside-windows-stack](../../research/06-switch-2-games-natively-alongside-windows-stack.md), section 3.4 | link 18; beside YED7 and XED9 (staged), the Ocarina switches |
| KBD12 | Banana Native's Ocarina game note splits the memory: texture pools of 1,737 and 232 MiB, shader-code pools of 345 MiB (file-backed by default), driver Vulkan images about 1.6–3.6 GiB, guest heap about 2 GiB; report 07 does not name the device (needs the game note) | [lead] | report | [07-closing-open-challenges-banana-anka](../../research/07-closing-open-challenges-banana-anka.md), section 3.3 | link 18; splits D3.11's 9–10 GB; compare XZD27 (staged); staged again as TXD3 (read there in the game note itself: src) |
| KBD13 | Starting a New Game raises Ocarina's PSS from 2.7 to 5.3 GB (report 07, labelled measured; no device or runner named, needs its source) | [lead] | report | [07-closing-open-challenges-banana-anka](../../research/07-closing-open-challenges-banana-anka.md), section 3.3 | link 18; adds to D3.11 |
| KBD16 | Turnip's shader compiler peaks at 0.9–2.7 GB for single Ocarina shaders, the mesh shader `73dc0b90c4082e43` at about 2.7 GB (report 07, labelled measured, from Anka's compile out-of-memory reports; device not named) | [lead] | report | [07-closing-open-challenges-banana-anka](../../research/07-closing-open-challenges-banana-anka.md), section 3.3 | link 12; adds to D12.46 (Turnip compiles mesh-heavy shaders far slower) |
| KBD17 | DroidPlay Core PR #296: the game's memory is anonymous, so untouched pages go to compressed swap, which still sits in RAM; backing Ocarina's about 2 GB of texture pools (written once per area load) with a file on phones under 14 GiB stopped the low-memory killer ending one scene on 12 GB phones | [report] | report | [07-closing-open-challenges-banana-anka](../../research/07-closing-open-challenges-banana-anka.md), section 3.3 | link 18; the same idea as Banana's RAM saver (XED9, staged); adds to XZD27 (staged: file-backed pools save little on 12 GB) |
| KBD20 | Banana Native 0.3.43 fixed audio going silent after a permanent audio-focus loss on a dual-screen device (report 07, from the release notes) | [doc] | report | [07-closing-open-challenges-banana-anka](../../research/07-closing-open-challenges-banana-anka.md), section 3.8 | link 18; with D18.27 (the unfold) |
| KBD22 | Report 10 says Android's app seccomp filter kills `rseq`, `openat2`, `faccessat2` and `futex_waitv` with SIGSYS. Bionic's lists (AOSP mirror `aosp-mirror/platform_bionic`, branch main: `libc/SYSCALLS.TXT`, `SECCOMP_ALLOWLIST_COMMON.TXT`, `SECCOMP_ALLOWLIST_APP.TXT`) hold none of the four (only the older `faccessat`), and `seccomp_policy.cpp` answers an unlisted call with `SECCOMP_RET_TRAP`, a SIGSYS: so Wine's fsync path (`futex_waitv`) cannot run in an app | [doc] | src | [10-gemini-fact-check-of-research-archive](../../research/10-gemini-fact-check-of-research-archive.md), "2. Permanent Non-Root Lockdown and Android 16 Userspace Rules" | link 13; adds to D13.31 (Bionic's lists) and D1.10 (no fsync on the Thor); the mirror's date against Android 16's tree is unchecked |
| KBD23 | Report 10 says Google Play enforced 16 KB load-segment alignment for native libraries on 31 May 2026; it gives no source | [lead] | report | [10-gemini-fact-check-of-research-archive](../../research/10-gemini-fact-check-of-research-archive.md), "2. Permanent Non-Root Lockdown and Android 16 Userspace Rules" | link 10; contradicts D10.38 (Play: apps targeting API 35+, updates refused from 1 Feb 2027), which is read from report 13 and wins |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| KBO1 | Which device KBD12, KBD13, KBD15 and KBD16's memory figures come from | Read Banana Native's Ocarina game note and Anka Native's compile reports when their pages can be opened | a desk read | whether the figures apply to an Adreno 830 on Qualcomm's driver |

## Corrections found

- Report 06 (section 3.4) says "a Strong level and a quarter-of-RAM texture-cache cap arrived in v0.3.43"; v0.3.54's code (XED9, staged, `src`) has the quarter for RAM saver's first level and a sixth for Strong, as report 07's own profile table says. Read the quarter as level 1, not Strong.
- Report 07 (section 3.3) puts scudo's secondary blocks at "about 32k of the 66k maps" in issue #357, while the issue counts 14,060 scudo blocks (YOD1, staged, `repo`). Each block takes two or three maps with its guard pages (YQD2), so about 28,000–42,000 maps: the two agree once blocks and maps are told apart.
- Report 10's 31 May 2026 date for Google Play's 16 KB rule (KBD23) disagrees with D10.38's 1 Feb 2027.
