# expert/fex, link 13: FEX's memory model: TSO options and code, unaligned atomics, SMC, signals, threads, 32-bit space

> **Slice:** `expert-fex-link13-06` · **Prefix:** `VZ` · **Sections:** 19 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 4 of 6 data lines (as staged: 17 of 26)

> **Folded into the chain on 6 Dec 2026:** VZD1 is chain D34.31, VZD2 D34.32, VZD3 D34.33, VZD4 D34.34, VZD5 D34.35, VZD6 D34.36, VZD7 D34.37, VZD8 D34.38, VZD10 D34.39, VZD11 D34.40, VZD12 D34.41, VZD13 D34.42, VZD14 D34.43, VZD15 D34.44, VZD16 D34.45, VZD17 D34.46, VZD20, VZD21 and VZD22 D34.47, VZD23 D34.51, VZD24 D34.48, VZD25 D34.49, VZD26 D34.50; VZD9, VZD18 and VZD19 were not folded (the link was near its size budget; they stay here); VZL1 to VZL4 are L34.8 to L34.11; VZO1 is O34.4. The sections that staged nothing new (expert/fex/05 "Terms" and "Not covered"; expert/fex/06 section 2, "How to change it", "In flux at the pin", "Terms", "Not covered") are cited from M34.2.

These sections are the mechanism under the chain's TSO decisions (D17.21, L13.13, L13.14, C13.8): what each of FEX's four TSO switches makes the generated code do, at the pin `efe2bb7` (FEX-2611 + 149 commits). The key facts for the Fold 7: FEX's own defaults (TSO on, half-barrier on, vector and memcpy TSO off) are exactly GameNative's Intermediate preset; turning half-barrier TSO off is not a pure speed win, because an unaligned TSO access is then patched into a plain access with no barrier for every later run of that instruction; FEX turns LDAPUR off only on a list of Arm cores that excludes Oryon; and the hardware-TSO path is a `prctl` FEX defines itself, which confirms B13.10's rejection from the code side.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| Terms | [expert/fex/05](../../expert/fex/05-flags-x87-and-vectors.md), "Terms" | nothing new: definitions of terms staged in slice `expert-fex-link13-05` | — |
| Not covered | [expert/fex/05](../../expert/fex/05-flags-x87-and-vectors.md), "Not covered" | nothing new: pointers to files 02, 03, 06 and 08 | — |
| 1. The model in one screen | [expert/fex/06](../../expert/fex/06-memory-model-tso-smc-signals.md), section 1 | VZD1 | D13.57, L13.13 |
| 2. Map | [expert/fex/06](../../expert/fex/06-memory-model-tso-smc-signals.md), section 2 | nothing new: a file map | — |
| 3. TSO: the options and what each controls | [expert/fex/06](../../expert/fex/06-memory-model-tso-smc-signals.md), section 3 | VZD2, VZD3, VZD4, VZD5, VZD6 | D17.21, D13.57, D13.26, D13.27, D13.17 |
| 4. TSO: the generated code | [expert/fex/06](../../expert/fex/06-memory-model-tso-smc-signals.md), section 4 | VZD7, VZD8 | D13.23 |
| 5. Unaligned atomics: fault and back-patch | [expert/fex/06](../../expert/fex/06-memory-model-tso-smc-signals.md), section 5 | VZD9, VZD10, VZD11, VZD12 | D13.25 |
| 6. LOCK-prefixed instructions and other atomics | [expert/fex/06](../../expert/fex/06-memory-model-tso-smc-signals.md), section 6 | VZD13 | — |
| 7. Self-modifying code | [expert/fex/06](../../expert/fex/06-memory-model-tso-smc-signals.md), section 7 | VZD14, VZD15, VZD16 | D8.17 (`FEX_SMCCHECKS=full` in the Denuvo preset) |
| 8. Faults and signals in generated code | [expert/fex/06](../../expert/fex/06-memory-model-tso-smc-signals.md), section 8 | VZD17, VZD18, VZD19 | — |
| 9. Threads | [expert/fex/06](../../expert/fex/06-memory-model-tso-smc-signals.md), section 9 | VZD20 | — |
| 10. 32-bit guests: the address space | [expert/fex/06](../../expert/fex/06-memory-model-tso-smc-signals.md), section 10 | VZD21, VZD22 | D13.29, D13.30 |
| Invariants | [expert/fex/06](../../expert/fex/06-memory-model-tso-smc-signals.md), "Invariants" | VZD23 | — |
| Pitfalls | [expert/fex/06](../../expert/fex/06-memory-model-tso-smc-signals.md), "Pitfalls" | VZD24, VZD25 | D7.7 (TSO off crashed GTA V on another phone) |
| How to change it | [expert/fex/06](../../expert/fex/06-memory-model-tso-smc-signals.md), "How to change it" | nothing new: per-application profiles are covered by S13.6 and VZD2; the rest is private-build guidance | S13.6 |
| How to check | [expert/fex/06](../../expert/fex/06-memory-model-tso-smc-signals.md), "How to check" | VZD26 | — |
| In flux at the pin | [expert/fex/06](../../expert/fex/06-memory-model-tso-smc-signals.md), "In flux at the pin" | nothing new: restates VZD11 and VZD19 | — |
| Terms | [expert/fex/06](../../expert/fex/06-memory-model-tso-smc-signals.md), "Terms" | nothing new: definitions (TSO, half barrier, LRCPC, LSE, split lock, mtrack) used in VZD1–VZD12 | — |
| Not covered | [expert/fex/06](../../expert/fex/06-memory-model-tso-smc-signals.md), "Not covered" | nothing new: pointers to files 03, 04, 08 and 09 | — |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| VZD17 | Under FEX, guest RIP, GPRs and XMM registers are exact at a fault at x86-instruction granularity (static registers spilled by `SpillSRA()`), but "FEX doesn't support partial faulting REP instructions" (`OpcodeDispatcher.cpp`), and with SVE256 the upper YMM halves are not saved by `SpillSRA()` (a TODO); `762932354` (1 Aug 2026, in FEX-2611) fixed an XMM bug in `SpillSRA()`. | [doc] | src | [expert/fex/06](../../expert/fex/06-memory-model-tso-smc-signals.md), section 8 | link 13; the SVE256 gap does not apply on the phone (SVE off under Wine, VYD12 of `expert-fex-link13-05`) |
| VZD18 | FEX defers asynchronous signals that arrive while a thread is inside a FEX lock section (`DeferredSignalRefCount`): it saves the `siginfo_t`, makes the thread's `InterruptFaultPage` `PROT_NONE`, and the store at the section's end faults and delivers the signal; kernel-raised SIGBUS, SIGFPE, SIGILL, SIGSEGV and SIGTRAP are synchronous and never deferred (`docs/DeferredSignals.md`, `SignalDelegator.cpp`). | [doc] | report | [expert/fex/06](../../expert/fex/06-memory-model-tso-smc-signals.md), section 8 | link 13; Linux-mode FEX (the anti-cheat mode, D13.51); the Windows side is file 09 |
| VZD19 | FEX's Linux frontend reserves signal 63 (`SIGNAL_FOR_PAUSE {63}`, `SignalDelegator.h`) for pausing threads, so a guest cannot use it; `SA_RESETHAND` is supported since `0152660af` (12 Oct 2026, in FEX-2611). | [doc] | src | [expert/fex/06](../../expert/fex/06-memory-model-tso-smc-signals.md), section 8 | link 13; applies to FEX's Linux mode, as used by GameNative's anti-cheat mode (D13.51) |
| VZD21 | For a 32-bit guest, FEX's Linux frontend reserves `[0x1_0000_0000, 0x2_0000_0000)` as a safety net, steals the low 4 GiB, drains jemalloc so FEX's own allocations land above it (its TODO doubts that this is reliable), and gives the low 4 GiB to the guest; for a 64-bit guest it takes the upper half of a 48-bit or larger address space. | [doc] | report | [expert/fex/06](../../expert/fex/06-memory-model-tso-smc-signals.md), section 10 | link 13; adds to D13.29 (39-bit, 512 GiB user space on Android kernels): a 48-bit split assumes a larger space than the phone's kernel gives [inferred] |
| VZD22 | FEX's 32-bit guest allocator (`MemAllocator32Bit`, `LinuxAllocator.cpp`) is a bitmap of the 4 GiB space that searches top-down, starts `MAP_32BIT` requests below 2 GiB (`TOP_KEY32BIT = 0x7FFF'F000`), and maps with `MAP_FIXED_NOREPLACE`; `brk` cannot grow past 4 GiB. | [doc] | src | [expert/fex/06](../../expert/fex/06-memory-model-tso-smc-signals.md), section 10 | link 13; Linux mode only; 32-bit Windows programs under WOW64 are file 09's |
| VZD23 | FEX's back-patching of unaligned TSO accesses depends on the `nop` slot layout next to each TSO access, writes the barrier before replacing the access with release stores under the block's spin lock, and runs while other threads may be executing the same code. | [doc] | src | [expert/fex/06](../../expert/fex/06-memory-model-tso-smc-signals.md), "Invariants" | link 13; the `nop` read at the source in `DEF_OP(LoadMemTSO)` (VZD7) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

None.
