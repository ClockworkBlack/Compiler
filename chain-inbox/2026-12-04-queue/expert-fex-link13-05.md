# expert/fex, link 13: checking FEX's back end, and FEX's flags, x87, vectors, MXCSR and CPUID

> **Slice:** `expert-fex-link13-05` · **Prefix:** `VY` · **Sections:** 19 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 3 of 8 data lines (as staged: 22 of 31)

These sections say how FEX at the pin `efe2bb7` maps x86 flags, x87, SSE/AVX and MXCSR onto ARM64, and what CPUID tells a game; the chain holds only the probe's view of that CPUID (D13.12) and the SVE question (D2.9). For the Fold 7, which runs FEX inside Wine as ARM64EC: FEX switches SVE off under Wine in its own code, so AVX and AVX2 always run as pairs of 128-bit NEON operations whatever the cores have (this settles the "SVE flag unread" caveat of D2.9 for FEX); RDRAND and RDSEED are hidden on Oryon by an erratum work-around; AVX, AVX2, FMA3, F16C, BMI1 and BMI2 rise and fall on one switch; and with the SM8750 flags of D13.23 (afp present, sve2 absent) the phone gets the AFP denormal and NaN behaviour and FEX's slow loop for PDEP and PEXT [inferred].

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| How to change it | [expert/fex/04](../../expert/fex/04-arm64-jit-backend.md), "How to change it" | VYD1 | — |
| How to check | [expert/fex/04](../../expert/fex/04-arm64-jit-backend.md), "How to check" | VYD2, VYD3 | — |
| In flux at the pin | [expert/fex/04](../../expert/fex/04-arm64-jit-backend.md), "In flux at the pin" | nothing new: the dated commits are staged in slice `expert-fex-link13-04` (VXD13, VXD27, VXD32) | — |
| Terms | [expert/fex/04](../../expert/fex/04-arm64-jit-backend.md), "Terms" | nothing new: definitions of terms staged in `expert-fex-link13-04` | — |
| Not covered | [expert/fex/04](../../expert/fex/04-arm64-jit-backend.md), "Not covered" | VYO1 (the phone's `TPIDRRO_EL0` prctl and THP, unmeasured) | — |
| 1. The model in one screen | [expert/fex/05](../../expert/fex/05-flags-x87-and-vectors.md), section 1 | VYD4 | D13.12 |
| 2. Map | [expert/fex/05](../../expert/fex/05-flags-x87-and-vectors.md), section 2 | nothing new: a file map | — |
| 3. The carry inversion | [expert/fex/05](../../expert/fex/05-flags-x87-and-vectors.md), section 3 | VYD5 | — |
| 4. Parity, auxiliary carry and the flag extensions | [expert/fex/05](../../expert/fex/05-flags-x87-and-vectors.md), section 4 | VYD6, VYD7 | — |
| 5. x87: two engines, chosen at decode time | [expert/fex/05](../../expert/fex/05-flags-x87-and-vectors.md), section 5 | VYD8, VYD9, VYD10, VYD11 | — |
| 6. SSE, AVX and AVX2: NEON, SVE256 or 128-bit pairs | [expert/fex/05](../../expert/fex/05-flags-x87-and-vectors.md), section 6 | VYD12, VYD13, VYD14, VYD15 | D2.9, D13.12 |
| 7. MXCSR, FPCR, NaN and denormals | [expert/fex/05](../../expert/fex/05-flags-x87-and-vectors.md), section 7 | VYD16, VYD17, VYD18 | — |
| 8. Crypto, bit manipulation and other extensions | [expert/fex/05](../../expert/fex/05-flags-x87-and-vectors.md), section 8 | VYD19, VYD20, VYD21 | D13.23 |
| 9. What CPUID tells the guest | [expert/fex/05](../../expert/fex/05-flags-x87-and-vectors.md), section 9 | VYD22, VYD23, VYD24, VYD25, VYD26 | D13.12 |
| Invariants | [expert/fex/05](../../expert/fex/05-flags-x87-and-vectors.md), "Invariants" | VYD27 | — |
| Pitfalls | [expert/fex/05](../../expert/fex/05-flags-x87-and-vectors.md), "Pitfalls" | VYD28, VYD29 | — |
| How to change it | [expert/fex/05](../../expert/fex/05-flags-x87-and-vectors.md), "How to change it" | nothing new: private-build guidance resting on VYD8, VYD13 and VYD27 | — |
| How to check | [expert/fex/05](../../expert/fex/05-flags-x87-and-vectors.md), "How to check" | VYD30 | — |
| In flux at the pin | [expert/fex/05](../../expert/fex/05-flags-x87-and-vectors.md), "In flux at the pin" | VYD31 | — |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| VYD4 | FEX keeps x86 OF, SF, ZF and CF in the host's NZCV, with CF stored inverted at every block boundary (`CFInvertedABI {true}` in `OpcodeDispatcher.h`, `efe2bb7`); PF and AF are computed only when read, from a stored result and `src1 ^ src2` in two pinned host registers; DF is a context byte holding 1 or -1. | [doc] | src | [expert/fex/05](../../expert/fex/05-flags-x87-and-vectors.md), section 1 | link 13; why most x86 arithmetic costs one ARM instruction under FEX |
| VYD11 | FEX's x87 FIP (last instruction pointer) is kept only with `JITFeatures` including `enablex87fip` (`983aa475c`, 24 Oct 2026, in FEX-2611); FCW starts at 0x37F. Five x87 pull requests were open on 3 Dec 2026 (#6083, #5867, #5025, #4905, #4729). | [doc] | src | [expert/fex/05](../../expert/fex/05-flags-x87-and-vectors.md), section 5 | link 13; commit and default checked; the open PRs are as the report read them on the web |
| VYD14 | FEX's VZEROUPPER and VZEROALL clear only the first 16 YMM registers (8 in 32-bit mode), on purpose; a VEX.128 instruction zeroes bits 255:128 of its destination and legacy SSE leaves them; `4564325bc` (28 Jun 2026, in FEX-2611) fixed `vcvtps2ph`'s upper-half zeroing. | [doc] | report | [expert/fex/05](../../expert/fex/05-flags-x87-and-vectors.md), section 6 | link 13; date and tag checked at the source, the zeroing rules read only in the report |
| VYD18 | In FEX only VCVTPS2PH with an immediate rounding mode changes FPCR temporarily (`_PushRoundingMode`/`_PopRoundingMode`); ROUNDPS and its siblings pass the mode to the conversion op instead. FEX never sets FPCR.DN, so an invalid operation yields ARM's default NaN [lead in the report: whether that matches x86's negative QNaN]. | [lead] | report | [expert/fex/05](../../expert/fex/05-flags-x87-and-vectors.md), section 7 | link 13; a possible source of NaN-sign differences from x86 |
| VYD27 | FEX's x87 engine is fixed per decoder and the 80-bit and 64-bit stacks have different layouts, so the two must not mix in one process; on hosts without SVE256 the upper YMM halves live in `State.avx_high`, which signal, XSAVE and thread-creation paths must save. | [doc] | report | [expert/fex/05](../../expert/fex/05-flags-x87-and-vectors.md), "Invariants" | link 13; invariants of the AVX_128 path the phone uses |
| VYD28 | A wrong number in FEX's 64-bit x87 mode is first checked by rerunning in 80-bit mode: two of the open x87 PRs (#6083 FIST overflow/NaN, #4729 invalid-operation bit) are gaps of the 64-bit mode. | [inferred] | report | [expert/fex/05](../../expert/fex/05-flags-x87-and-vectors.md), "Pitfalls" | link 13; order of a diagnosis if `X87ReducedPrecision` is ever tried |
| VYD30 | FEX's x87 and vector tests: `unittests/ASM/X87/`, `unittests/ASM/X87_F64/`, `unittests/InstructionCountCI/x87.json` and `x87_f64.json`; game-derived x87 blocks are in `unittests/InstructionCountCI/FlagM/` (`x87-HalfLife.json`, `x87-Oblivion.json`, `x87-Psychonauts.json`, `x87-Crysis2Max-fmodel.json`, with x87_f64- twins). | [doc] | report | [expert/fex/05](../../expert/fex/05-flags-x87-and-vectors.md), "How to check" | link 13; where to compare the two x87 engines' cost |
| VYD31 | FEX's CPUID was still changing at the pin (last change 30 Nov 2026) and FIP emulation (October 2026) is off by default. | [doc] | src | [expert/fex/05](../../expert/fex/05-flags-x87-and-vectors.md), "In flux at the pin" | link 13; see VYD11, VYD26 |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

None.
