# expert/fex, link 13 (indexed as link 10): FEX's vDSO thunks and gdb stub in its Linux mode

> **Slice:** `expert-fex-link10` · **Prefix:** `VS` · **Sections:** 1 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 2 of 2 data lines

> **Folded into the chain on 6 Dec 2026:** VSD1 is chain D25.74, VSD2 D25.75, VSL1 L25.6, VSO1 O25.2; both claims were re-read in the pinned FEX tree (efe2bb7).

This section belongs to link 13 (Wine and FEX): it is FEX's Linux user-mode emulation, which on the phone runs only in GameNative's anti-cheat mode (x86-64 Wine under FEX's Linux mode, D13.51), not under the ARM64EC Proton that GTA V uses. It adds that a guest `clock_gettime` reaches the host vDSO without a system call only when FEX's guest library `libVDSO-guest.so` is installed, and that FEX's gdb stub accepts breakpoints without setting them.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 11. The vDSO and the gdb stub | [expert/fex/08](../../expert/fex/08-linux-usermode.md), section 11 | VSD1, VSD2 | — |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| VSD1 | In FEX's Linux mode (pin efe2bb7), `LoadVDSOThunks()` (`Source/Tools/LinuxEmulation/VDSO_Emulation.cpp`) maps `<ThunkGuestLibs>[_32]/libVDSO-guest.so` and resolves the host vDSO's `__kernel_*` or `__vdso_*` `time`, `gettimeofday`, `clock_gettime`, `clock_getres` and `getcpu` from `AT_SYSINFO_EHDR`, so a guest `clock_gettime` runs without a system call; without that guest library there is no vDSO for the guest and glibc falls back to system calls. `8afda92a6` (May 2026, FEX-2605) fixed a code-cache crash when the guest library wrappers are missing. | [doc] | src | [expert/fex/08](../../expert/fex/08-linux-usermode.md), section 11 | link 13; applies to GameNative's anti-cheat mode (D13.51, L13.23), not to ARM64EC Proton; whether GameNative's x86-64 guest runtime ships `libVDSO-guest.so` is unread (VSO1) |
| VSD2 | FEX's gdb stub (`GdbServer`, default false in `FEXCore/Source/Interface/Config/Config.json.in`, and it affects code generation) listens on `<temp>/FEX_gdbserver/<pid>-gdb`; its `CommandBreakpoint()` answers `OK` to `Z`/`z` without setting anything, so it can inspect a stopped or crashed process but cannot break at an address. | [doc] | src | [expert/fex/08](../../expert/fex/08-linux-usermode.md), section 11 | link 13; a debugging limit for anti-cheat mode only |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| VSL1 | In GameNative's anti-cheat mode, x86-64 Wine's time calls cost a system call each unless the mode's guest runtime installs FEX's vDSO guest library; GTA V's ARM64EC route is unaffected, as Wine's own code runs natively there (D13.16). | VSD1, D13.51, D13.16, L13.23 | link 13 |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| VSO1 | Whether GameNative's `x64-guest-runtime-20261201.tzst` holds FEX's `libVDSO-guest.so` (and the thunk folder FEX is pointed at) | List the archive's files, or the container's guest-runtime folder over adb | a pc, or the phone | VSL1: whether anti-cheat mode pays a system call per time query |

## Corrections found

None. (The index's link 10 is corrected to link 13.)
