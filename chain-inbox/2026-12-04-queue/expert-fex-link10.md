# expert/fex, link 13 (indexed as link 10): FEX's vDSO thunks and gdb stub in its Linux mode

> **Slice:** `expert-fex-link10` · **Prefix:** `VS` · **Sections:** 1 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 0 data lines (as staged: 2 of 2)

> **Folded into the chain on 6 Dec 2026:** VSD1 is chain D13.273, VSD2 D13.274, VSL1 L13.61, VSO1 O13.27; both claims were re-read in the pinned FEX tree (efe2bb7).

This section belongs to link 13 (Wine and FEX): it is FEX's Linux user-mode emulation, which on the phone runs only in GameNative's anti-cheat mode (x86-64 Wine under FEX's Linux mode, D13.51), not under the ARM64EC Proton that GTA V uses. It adds that a guest `clock_gettime` reaches the host vDSO without a system call only when FEX's guest library `libVDSO-guest.so` is installed, and that FEX's gdb stub accepts breakpoints without setting them.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 11. The vDSO and the gdb stub | [expert/fex/08](../../expert/fex/08-linux-usermode.md), section 11 | VSD1, VSD2 | — |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

None. (The index's link 10 is corrected to link 13.)
