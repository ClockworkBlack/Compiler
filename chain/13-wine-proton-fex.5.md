# Link 13, page 5: Wine, Proton and FEX: the Windows base under GameNative, continued

Page 5 of [link 13](13-wine-proton-fex.md), whose first page holds the question, what the link rests on and the earlier lines. Lines here continue link 13's numbering (`python3 kit/f7.py chain next 13` gives the next free IDs) and are never moved to another page.

## Data

| ID | Fact | Label | Source |
|---|---|---|---|
| D13.348 | Report 04 gives the Snapdragon 8 Elite Gen 5 (SM8850) SVE2 and SME1, but phone SVE as 128 bits wide (simdjson issue #2683; Chips and Cheese measured 128-bit SVE on Oryon), while FEX's SVE route for AVX needs 256 bits, so a newer phone would not change how FEX runs AVX. | [report] | [research/04](../research/04-native-arm64-builds-vs-avx-translation.md), section 2 |
| D13.349 | Report 02 gives Box64's special `DIRTY=2` mode, needed just for heavy self-modifying code, as one reason self-modifying code and embedded JITs defeat static translation; Box64's USAGE.md (main, read 7 Dec 2026) describes `BOX64_DYNAREC_DIRTY=2` (default 0) as never write-protecting a page where code runs and data is written at once and always testing the blocks built from it, "faster that way (but some SMC case might not be trapped)". | [doc] | [research/02](../research/02-cutting-edge-fixes-build-vs-use-roadmap.md), section 6.1 |
| D13.350 | Raw report 10's claim that Android's app seccomp filter terminates a process with SIGSYS for `rseq`, `openat2`, `faccessat2` or `futex_waitv` holds at Bionic's lists (AOSP mirror `aosp-mirror/platform_bionic`, branch main: `libc/SYSCALLS.TXT`, `SECCOMP_ALLOWLIST_COMMON.TXT`, `SECCOMP_ALLOWLIST_APP.TXT`): none of the four is in them (only the older `faccessat`), and `seccomp_policy.cpp` answers an unlisted call with `SECCOMP_RET_TRAP`, a SIGSYS. The mirror's date against Android 16's tree is unchecked. Refines D13.31: four calls Bionic's lists leave out, and the trap. | [doc] | [10-gemini-fact-check-of-research-archive](../research/10-gemini-fact-check-of-research-archive.md), "2. Permanent Non-Root Lockdown and Android 16 Userspace Rules" |
| D13.351 | Bionic's seccomp allowlist for zygote-spawned (app) processes (`SYSCALLS.TXT` less its blocklist, plus `SECCOMP_ALLOWLIST_COMMON.TXT` and `SECCOMP_ALLOWLIST_APP.TXT`) allows `futex` and, on 32-bit, `futex_time64` and no other futex call: `futex_waitv`, the vectored futex wait Wine's fsync uses, is not in it (aosp-mirror/platform_bionic `libc/` on `main`, read 4 Dec 2026; the mirror holds `mseal`, so it is from 2024 or later). | [doc] | [research/10](../research/10-gemini-fact-check-of-research-archive.md), "2. Rootless Synchronization and Fastpath PRoot for Linux Binaries" |
| D13.352 | Bannerlator (The412Banner) is at version 3.3.1 (`versionName 3.3.1`, `versionCode 111`, targetSdk 28), built from Star "marcescence" in the line Winlator, cmod, Bionic Nightly, Star Bionic, marcescence, Bannerlator; its README (branch `main`, read 4 Dec 2026) lists Proton 10.0-4 and 11.0-2 among its Wine layers and a first-run download of Proton, DXVK, VKD3D, FEXCore, WOWBox64 and a Banners-Turnip driver. Report 13's v2.7.1 is older. Refines D4.34: Bannerlator's version and lineage. | [doc] | [13-banana-native/07](../research/13-banana-native/07-alternatives-comparison.md), section 7 |

## Logic

| ID | From | Therefore |
|---|---|---|
| L13.73 | D13.341, D13.42, D13.264, D10.66 | `BOX64_SKIPCPU` exists to keep work off the first N cores, the little cores of big.LITTLE chips; the 8 Elite has none (cpu0-5 are its performance cores, cpu6-7 the prime pair), so it is no lever here even on GameNative's Box64 path [inferred]. |
| L13.74 | D13.335, D8.15, D13.139 | A FEX Windows-module fault can show on the phone as a slow or stalled launcher rather than a crash, since Wine's own handlers can absorb FEX's faults: FEX's `a69539e58` fixed a wrong `RtlWaitOnAddress` signature that "led to loops of segfaults that wine handled behind the scenes". D8.15's slow service messages have that shape, though they were traced to self-modifying-code write faults, not to a FEX bug [inferred]. |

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

## Where the detail is

| ID | Topic | Read | What is there |
|---|---|---|---|
