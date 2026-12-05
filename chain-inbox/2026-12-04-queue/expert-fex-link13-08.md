# expert/fex, link 13: the code caches still in flux, and FEX's Linux user mode (loader, server, system calls, memory, threads, seccomp, thunks)

> **Slice:** `expert-fex-link13-08` · **Prefix:** `WB` · **Sections:** 19 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 1 of 1 data lines (as staged: 17 of 26)

File 08 opens by saying that none of FEX's Linux user mode runs on the phone, because GameNative runs FEX as Wine's ARM64EC and WOW64 DLLs. That holds for the normal GTA V container but not for GameNative's anti-cheat mode, which runs the game's programs as x86-64 Linux Wine under FEX's Linux mode (D13.43, D13.51, L13.23). There the Linux layer staged here applies. Seccomp is off by default. The guest kernel version is the host's clamped to 5.15–6.11. On a kernel with fewer than 48 address bits, FEX's 48-bit allocator split does nothing, which is the phone's case (39-bit VA, D13.29). Several seccomp, signal-frame and 32-bit address-space fixes date from late November and December 2026, after FEX-2611 and FEX-2611.1.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| In flux at the pin | [expert/fex/07](../../expert/fex/07-code-cache-and-performance.md), "In flux at the pin" | WBD1 | — |
| Terms | [expert/fex/07](../../expert/fex/07-code-cache-and-performance.md), "Terms" | nothing new: definitions of terms staged in slice `expert-fex-link13-07` | — |
| Not covered | [expert/fex/07](../../expert/fex/07-code-cache-and-performance.md), "Not covered" | WBO2 | — |
| 1. The model in one screen | [expert/fex/08](../../expert/fex/08-linux-usermode.md), section 1 | WBD2, WBD3 | D13.43, D13.51, L13.23 |
| 2. Map | [expert/fex/08](../../expert/fex/08-linux-usermode.md), section 2 | nothing new: a file map | — |
| 3. How a guest program starts | [expert/fex/08](../../expert/fex/08-linux-usermode.md), section 3 | WBD4, WBD5, WBD6, WBD7 | — |
| 4. FEXServer and the client | [expert/fex/08](../../expert/fex/08-linux-usermode.md), section 4 | WBD8 | — |
| 5. The root filesystem and emulated files | [expert/fex/08](../../expert/fex/08-linux-usermode.md), section 5 | WBD9, WBD10, WBD11 | D13.33 |
| 6. The system-call layer | [expert/fex/08](../../expert/fex/08-linux-usermode.md), section 6 | WBD12, WBD13, WBD14 | — |
| 7. Memory: the 32-bit address space, VMA tracking and self-modifying code | [expert/fex/08](../../expert/fex/08-linux-usermode.md), section 7 | WBD15, WBD16, WBD17 | D13.29 |
| 8. Threads, fork, clone and exec | [expert/fex/08](../../expert/fex/08-linux-usermode.md), section 8 | WBD18 | — |
| 9. Signals and seccomp at the Linux level | [expert/fex/08](../../expert/fex/08-linux-usermode.md), section 9 | WBD19, WBD20 | — |
| 10. Thunks: forwarding a guest library to the host | [expert/fex/08](../../expert/fex/08-linux-usermode.md), section 10 | WBD21, WBD22 | D13.51 (the Vulkan bridge) |
| 12. The helper tools | [expert/fex/08](../../expert/fex/08-linux-usermode.md), section 12 | WBD23 | — |
| Invariants | [expert/fex/08](../../expert/fex/08-linux-usermode.md), "Invariants" | nothing new: I1–I8 restate WBD12, WBD16, WBD17 and WBD20 | — |
| Pitfalls | [expert/fex/08](../../expert/fex/08-linux-usermode.md), "Pitfalls" | WBD24, WBD25 | — |
| How to change it | [expert/fex/08](../../expert/fex/08-linux-usermode.md), "How to change it" | nothing new: private-build guidance for system-call fixes and thunks | — |
| How to check | [expert/fex/08](../../expert/fex/08-linux-usermode.md), "How to check" | WBD26 | — |
| In flux at the pin | [expert/fex/08](../../expert/fex/08-linux-usermode.md), "In flux at the pin" | nothing new: restates WBD19 (seccomp and signal-frame fixes after FEX-2611) and WBD18 (vfork) | — |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| WBD16 | For a 32-bit guest, FEX's Linux mode keeps its own allocations above 4 GiB through allocator hooks and exhausts jemalloc's low arenas at start. `503968891` ("Allocator: Stop consuming 8MB from 32-bit VA space", 1 Dec 2026) is after FEX-2611 and FEX-2611.1. | [doc] | src | [expert/fex/08](../../expert/fex/08-linux-usermode.md), section 7 | link 13. Linux-mode 32-bit guests only; not the phone's path today |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

- expert/fex/08, the banner above section 1, says none of FEX's Linux loader, FEXServer, Linux system-call layer or thunks "runs there" (on the phone's path). For the normal GTA V container that is right. GameNative's anti-cheat mode, however, runs the game's programs as x86-64 glibc Wine under FEX's Linux mode (chain D13.43, partly replaced by D13.51; L13.23). In that mode the layer this file describes is on the phone's path (WBD2, WBL1).
