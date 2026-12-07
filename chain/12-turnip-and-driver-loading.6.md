# Link 12, page 6: Turnip, and how an app loads a driver of its own, continued

Page 6 of [link 12](12-turnip-and-driver-loading.md), whose first page holds the question, what the link rests on and the earlier lines. Lines here continue link 12's numbering (`python3 kit/f7.py chain next 12` gives the next free IDs) and are never moved to another page.

## Data

| ID | Fact | Label | Source |
|---|---|---|---|
| D12.469 | Turnip at Mesa's pin d6cc2dc2e4 gives each queue family one queue: the graphics, compute and transfer family (with sparse binding too when the device has sparse support) and, then, a sparse-only family; only Android's framework engine is given a second, emulated graphics queue (`tu_emulate_second_queue` in Turnip's driconf defaults). Refines D14.116: each of Turnip's families has one queue. | [doc] | [upstream-dxvk/03](../research/upstream-dxvk/03-vulkan-requirements-and-device-selection.md), section 5 |
| D12.470 | Turnip's commits advertising `VK_EXT_shader_uniform_buffer_unsized_array` (b828bba6f6) and `VK_KHR_depth_clamp_zero_one` (ff4e1b9ed9) were written 11 Feb and landed 12 Feb 2026, first in Mesa's 26.1 branch point; `VK_KHR_maintenance9` (9ee6a23b8f) was written 20 Mar and landed 1 May 2026, first in 26.2's. Refines D12.105: the two 26.1 extension commits and maintenance9's dates. | [doc] | [vulkan/02-new-extensions-2025-2026](../research/vulkan/02-new-extensions-2025-2026.md), sections 1 and 3 |
| D12.471 | Turnip's `VK_EXT_custom_resolve` came with Mesa commit 520e3f3a47 ('tu: Implement VK_EXT_custom_resolve', written 9 Jun 2025, landed 8 Dec 2025), first in the 26.0 branch point, so every Turnip built on Mesa 26.0 or later has it. Refines D12.354: the commit and the first branch point with custom resolve. | [doc] | [vulkan/02-new-extensions-2025-2026](../research/vulkan/02-new-extensions-2025-2026.md), section 3 |
| D12.472 | Mesa commit cd1770a077 ('freedreno: Rename a830', written 7 Mar, landed 11 Mar 2026, 'Before it ends up in a release branch') changed the Adreno 830 entry's device name in `freedreno_devices.py` from 'FD830' to 'Adreno (TM) 830' for chip IDs 0x44050000 and 0x44050001; like 9da2ebf09c ('set up a830 properties', written 14 Feb 2026), it is first in the 26.1 branch point. Refines D12.310: the placeholder name gave way to 'Adreno (TM) 830' before 26.1. | [doc] | [vulkan/06-drivers-2026](../research/vulkan/06-drivers-2026.md), "The short version" |
| D12.473 | At Mesa's pin `d6cc2dc`, the 24 Nov A830 private-memory fix (`791d6d0fafe`, MR 46640) only doubles `per_sp_size` in the per-wave layout (`tu_shader.cc` lines 3184–3185, in `tu_setup_pvtmem`); the per-fiber size, rounded up to a power of two, still goes into `MEMSIZEPERITEM`, bits 0–7 in 512-byte units (`a6xx.xml` line 3748), which holds at most 255 units (127.5 KiB), so a size rounded up to 128 KiB does not fit. Whether a size over 64 KiB is caught before the field was not traced. Refines D12.11 and D12.389. Refines D12.11: the fix doubles only the per-wave size. Refines D12.389: the code leaves the per-fiber field at 8 bits of 512-byte units. | [doc]; [inferred] (the fit) | [research-link11-01](../chain-inbox/2026-12-04-queue-labels/research-link11-01.md), "Open items"; Mesa at `d6cc2dc`, read 7 Dec 2026 by [the V66 fold agent's record](../handoff/2026-12-06-merge/step5/out-V66/decisions.jsonl) (D12.473) |

## Logic

| ID | From | Therefore |
|---|---|---|

## Conclusions

| ID | From | Conclusion | Status |
|---|---|---|---|

## Settings: what can be changed without building anything

| ID | Setting | Where | Effect | State | From |
|---|---|---|---|---|---|

## Builds: what could be made, and what would prove it

| ID | Build | Rests on | Proof | Status |
|---|---|---|---|---|

## Open items: the data still missing

| ID | The missing data | How to get it | Needs | We expect | It decides |
|---|---|---|---|---|---|
| O12.35 | Whether one of Turnip Gen8 V30's 15 fork commits on top of Mesa main of 25 Apr 2026 carries the drirc option `tu_override_uncached_as_cache_coherent`, which FEX sets under Wine | Search whitebelyash/mesa-tu8 (branch gen8 at `d185f62a24`, the tree StevenMXZ's V30 is built from) for `override_uncached` in `git log` and in `src/freedreno/vulkan/tu_drirc_gen.py` or its older place | a computer | No [inferred]: the option landed in Mesa on 8 May 2026, after V30's base of 25 Apr (D12.453, D12.199), and nothing shows the fork carrying it, so FEX's setting most likely does nothing on V30 | L12.68: whether a V30 against newer-Turnip A/B also changes FEX's host-memory caching |
| O12.36 | Whether `MESA_VK_ABORT_ON_DEVICE_LOSS=1` leaves a readable backtrace of a Turnip device loss in a GameNative container on the phone | Set it under the game's menu › Edit container › Environment for the session after a `DEVICE_LOST`, then read the tombstones in `adb bugreport` (D10.28) | phone, wireless adb | A tombstone with a native backtrace, as the variable turns the first loss into an `abort()` (D12.300, L12.59) [inferred]; how many of its Turnip frames carry names in a release build is unknown | Whether a Turnip device loss can be located without a debug build (L12.59, L12.11) |

## Where the detail is

| ID | Topic | Read | What is there |
|---|---|---|---|
