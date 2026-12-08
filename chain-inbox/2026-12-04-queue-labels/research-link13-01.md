# research, link 13: reports 02, 04 and 05 on translators, caches and native builds

> **Slice:** `research-link13-01` · **Prefix:** `UX` · **Sections:** 13 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 1 data lines (as staged: 7 of 12) (marked `src` or `repo`)

The most important finding, read in FEX's own history: the `dc zva` way of clearing YMM upper halves that report 04 credits to FEX-2611 has been limited to Ampere CPUs since May 2026 (first in FEX-2607), because on Oryon cores it stalls; the commit's own Snapdragon X2 Elite benchmark puts it at about 146 ns against 2 ns per `vzeroupper`. Also read at the source: the AVX gather peephole that report 04 dates to FEX-2611 is in FEX-2610, Box64 0.4.4 made `BOX64_CALLRET=2` the default and added `BOX64_SKIPCPU` for little cores (which the 8 Elite lacks), and `BOX64_AVX` defaults to 2 on ARM64. Most of these sections is already in links 1, 2 and 13 or staged by earlier slices (FEX's tags, options and disk cache as XLD, VUD, WAD and WBD lines; the Thor's GPU-clock and pin figures in D1.9, D7.5 and YBD6). Outside pages (GitHub pull requests and issues, YouTube, news sites) could not be opened here, so the remaining port and fork facts are read only in the reports.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 1. Bottom line: the best current stack | [research/02](../../research/02-cutting-edge-fixes-build-vs-use-roadmap.md), section 1 | nothing new: the stack, FEX gn-7, BattlEye, GTA VI and Reborn rows are held | D1.4, D1.9, D1.14, D1.27, D1.28, C1.3, C1.5, C14.4, C12.3, D17.22 |
| 3.5 Test matrix to work through | [research/02](../../research/02-cutting-edge-fixes-build-vs-use-roadmap.md), section 3.5 | nothing new: a test plan; its 10 % variance is D1.9's | D1.9, C12.3, C14.4, D1.28 |
| 4.1 State of the art (late 2026) | [research/02](../../research/02-cutting-edge-fixes-build-vs-use-roadmap.md), section 4.1 | UXD1, UXD2, UXD8; FEX's tags and disk cache are staged as XLD1, XLD2 and WAD2, Box64 0.4.4's DynaCache as XLD9, AVX-NE-CONVERT and x87 FIP as VTD2 and VYD11, the 8 Gen 3 video as TVD6 | D1.10, D1.28, D13.18, D13.42, D13.53 |
| 4.2 ARM64EC | [research/02](../../research/02-cutting-edge-fixes-build-vs-use-roadmap.md), section 4.2 | nothing new: the native ARM64EC DXVK result is staged as YBD7, lazy AFP is D4.14 and D13.19 | D4.14, D13.19, D1.10, D13.42 |
| 4.3 Memory ordering (TSO) | [research/02](../../research/02-cutting-edge-fixes-build-vs-use-roadmap.md), section 4.3 | nothing new: the TSO run is D1.9 and D1.10, the option defaults are staged as VUD12 and WAD18, Oryon's features are D13.23 and D10.20 | D1.9, D1.10, D13.23, D10.20, D2.9 |
| 4.4 Persistent caches / ahead-of-time translation | [research/02](../../research/02-cutting-edge-fixes-build-vs-use-roadmap.md), section 4.4 | UXD2, UXD3 | D1.23, D4.14 |
| 4.7 Realistic ceiling | [research/02](../../research/02-cutting-edge-fixes-build-vs-use-roadmap.md), section 4.7 | nothing new: every row is held (the GPU floor's +22 % overall in D7.5) | D1.9, D7.5, D4.14, D1.11, L1.11, C1.8 |
| TL;DR | [research/04](../../research/04-native-arm64-builds-vs-avx-translation.md), "TL;DR" | nothing new beyond UXD5 (the `dc zva` claim, corrected) | D2.1, D2.2, D2.3, D2.7, D2.8, D2.11, L2.1 |
| 2. How the translators implement AVX on a NEON-only host | [research/04](../../research/04-native-arm64-builds-vs-avx-translation.md), section 2 | UXD4, UXD5, UXD6, UXD12, UXL1; the option table is staged as VUD12, the format bump as WAD2, the 256-bit SVE path as VVD2 and VTD1 | D2.9, D2.10, L2.1, D13.23 |
| 3. Avoiding translation: the forms native ARM64 builds can take | [research/04](../../research/04-native-arm64-builds-vs-avx-translation.md), section 3 | UXD9, UXD10, UXD11 | D2.2, D2.3, D2.13, D2.22, D2.25 |
| Translator work | [research/04](../../research/04-native-arm64-builds-vs-avx-translation.md), "Translator work" | nothing new: advice resting on held or staged lines (lazy AFP D4.14, SHUFPS D13.18, FEX defaults VUD12) | D4.14, D13.18, D13.19 |
| Measurement plan (experiment E-A4, Fold 7) | [research/04](../../research/04-native-arm64-builds-vs-avx-translation.md), "Measurement plan (experiment E-A4, Fold 7)" | nothing new: the plan and its decision rule are D2.26 | D2.26, D2.7, C2.9 |
| TL;DR | [research/05](../../research/05-day-one-system-for-new-recompilations.md), "TL;DR" | nothing new: every item is held | D2.3, D2.13, D2.14, D2.15, D2.16, D2.6, C2.1 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| UXD7 | — The Box64 helper report 04 names for its known-zero tracking of YMM upper halves, `updateYmm0s` in `dynarec_native.c`, is not in that file on `main` (read 4 Dec 2026); the file now carries `ymm0_pass2` and `ymm0_pass3` fields, so the tracking may live under another name. Needs a read of Box64's ARM64 dynarec at a tag. | [lead] | report | [research/04](../../research/04-native-arm64-builds-vs-avx-translation.md), section 2 | link 13; report 04's claim stays unconfirmed |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| UXL1 | On the Fold 7's Oryon cores FEX already takes the store path for `vzeroupper`, so report 04's `dc zva` point gives this phone nothing and there is nothing to set [inferred]. | UXD5, D2.9 | link 13 (D2.9) |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

- Report 04, section 2: FEX-2611 did not change `vzeroupper` zeroing to `dc zva`; since `a6c9df1a6` (19 May 2026, FEX-2607) that path is used only on Ampere, and FEX avoids it on Oryon (UXD5, WAD21).
- Report 04, section 2: the unmasked-gather peephole is in FEX-2610 (PR #6011, 7 Oct 2026), not FEX-2611 (UXD6).
- Report 02, section 4.4: Box64 v0.4.2 reworked `DIRTY=2` with AutoCRC; the changelog does not say it was added then (UXD3).
- Report 04, section 2: `updateYmm0s` is not in `dynarec_native.c` on Box64's `main` (UXD7).
