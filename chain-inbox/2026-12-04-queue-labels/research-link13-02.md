# research, link 13: raw report 10, report 11's fact-check and STATE.md's open items

> **Slice:** `research-link13-02` · **Prefix:** `UY` · **Sections:** 12 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 1 of 8 data lines (marked `src` or `repo`)

The most important finding, read in Android's own Bionic sources: `futex_waitv`, the system call Wine's fsync needs, is in none of the lists that make up the seccomp allowlist for app processes, so an app on Android cannot use it, whatever the kernel; this backs one claim of raw report 10 and puts in doubt the "fsync" that GameNative's Proton release notes list (D13.35). Report 11's error 7 is itself wrong: FEX-2611.1 really did raise the disk cache's FormatVersion to 43 (staged as WAD2). Raw report 10 is unchecked Gemini output; its new figures (PRoot and DroidDeck system-call timings, a texture transcoder's saving, Enhanced's video memory) have no source in the file and are staged as leads. Report 11's sections and STATE.md's open items hold nothing the chain or earlier slices do not already hold.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 1. Oryon V2 CPU Microarchitecture: ARMv8.7-A Without SVE or SVE2 | [research/10](../../research/10-gemini-fact-check-of-research-archive.md), "1. Oryon V2 CPU Microarchitecture: ARMv8.7-A Without SVE or SVE2" | UYD2; the core clocks are the doctor's reading in STATE, the AVX split is D2.9, SSBS is D4.6; the cache size and process node bear on no chain line and are not staged | D2.9, D4.6, D10.20, D13.23 |
| 3. Grand Theft Auto V (Legacy DX11 vs. Enhanced DX12) | [research/10](../../research/10-gemini-fact-check-of-research-archive.md), "3. Grand Theft Auto V (Legacy DX11 vs. Enhanced DX12)" | UYD6, UYD7; the 40–55 fps tests are staged as TUD17 and TVD7, the anti-tamper crash as TVD8, the download size as TVD10 | D1.4, D1.10, D1.14, D8.14 |
| 1. Bionic Proton 11 ARM64X and FEXCore 2611 vs. Legacy PRoot/glibc | [research/10](../../research/10-gemini-fact-check-of-research-archive.md), "1. Bionic Proton 11 ARM64X and FEXCore 2611 vs. Legacy PRoot/glibc" | UYD3, UYD5; Arxan is D13.21, TPIDRRO_EL0 is D13.20 and L13.17, the x87 "14x" is staged as TVD9, 47-bit addresses are L13.22, Box64 0.4.5 is D13.42 | D13.20, D13.21, D13.42, L13.17, L13.22 |
| 2. Rootless Synchronization and Fastpath PRoot for Linux Binaries | [research/10](../../research/10-gemini-fact-check-of-research-archive.md), "2. Rootless Synchronization and Fastpath PRoot for Linux Binaries" | UYD1, UYD4, UYL1, UYO1 | D13.31, D13.35, D1.10 |
| Master Build vs. Patch vs. Use Matrix and Implementation Roadmap | [research/10](../../research/10-gemini-fact-check-of-research-archive.md), "Master Build vs. Patch vs. Use Matrix and Implementation Roadmap" | UYD8; the rest is a plan, its proposals rejected or held in link 4 | D4.5, D4.6, C4.2, D4.40, D3.4 |
| 1. Bottom line | [research/11](../../research/11-claude-fact-check-of-gemini-f7rk-unified.md), section 1 | nothing new: every item is held (the #2520 merge commit is staged as YAD35) | D4.5, D4.6, D4.14, D4.37, D4.13, D16.5, C4.2 |
| Errors | [research/11](../../research/11-claude-fact-check-of-gemini-f7rk-unified.md), "4. The document's errors, and what it got right", under Errors | UYL2; the rest is held or staged (the release's commit as TUD31, the Social Club figure as TPD9) | D4.5, D4.6, D4.11, D4.14, D4.40, D16.32, D2.22 |
| What it got right that our reports missed or got wrong | [research/11](../../research/11-claude-fact-check-of-gemini-f7rk-unified.md), "What it got right that our reports missed or got wrong" | nothing new: held, or staged (Optimize as XLD8 and YMD4, the FEX cache as XLD2) | D4.14, D13.19, S17.27 |
| 6. Ranked build list | [research/11](../../research/11-claude-fact-check-of-gemini-f7rk-unified.md), section 6 | nothing new: the list is D4.15, the stock cap ladder D17.27 (re-read in GameNative patch 0001's context lines), the cache figure TVD3 | D4.15, D17.27, D16.32, D4.13 |
| 9. No-root day-one measurement plan | [research/11](../../research/11-claude-fact-check-of-gemini-f7rk-unified.md), section 9 | nothing new: method only | O10.1, O11.3 |
| 11. Corrections log lines | [research/11](../../research/11-claude-fact-check-of-gemini-f7rk-unified.md), section 11 | nothing new: each line is held or staged (YAD35, TUD31) | D4.5, D4.6, D4.11, D4.13, D4.14, D19.2 |
| Open items, in order | [research/STATE](../../research/STATE.md), "Open items, in order" | nothing new: every fact is a chain line the item names (route A's 19 minutes is D8.32, the freeze date L13.10, the cooler gains D5.51) | D8.30, D8.31, D8.32, D7.14, L13.10, D5.51, L3.23, D16.3, D16.49, C17.5 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| UYD1 | `futex_waitv` (the vectored futex wait Wine's fsync uses) is in neither Bionic's `SYSCALLS.TXT` nor its `SECCOMP_ALLOWLIST_COMMON.TXT` or `SECCOMP_ALLOWLIST_APP.TXT`, which together make the seccomp allowlist applied to zygote-spawned (app) processes; only `futex` and, on 32-bit, `futex_time64` are allowed (aosp-mirror/platform_bionic `libc/` on `main`, read 4 Dec 2026; the mirror holds `mseal`, so it is from 2024 or later). | [doc] | src | [research/10](../../research/10-gemini-fact-check-of-research-archive.md), "2. Rootless Synchronization and Fastpath PRoot for Linux Binaries" | link 13; adds to D13.31; confirms report 10's "seccomp blocks futex_waitv"; overlaps KBD22 (`futex_waitv` is not in Bionic's seccomp lists for apps) |
| UYD2 | — Raw report 10 says SM8750 is Armv8.7-A and gives a `/proc/cpuinfo` flag list with ssbs, flagm2, frint, i8mm, bf16, rng, bti, ecv, afp and rpres and without sve, sve2, sme or mops; it names no device or dump. Needs the phone's own Features line. | [lead] | report | [research/10](../../research/10-gemini-fact-check-of-research-archive.md), "1. Oryon V2 CPU Microarchitecture: ARMv8.7-A Without SVE or SVE2" | link 10; adds flags to D13.23; contradicts D10.20 (LLVM's `oryon-1` is Armv8.6-A), which is documented |
| UYD3 | — Raw report 10 says a PRoot system call trapped through ptrace and seccomp costs 15.5–61 µs against 0.1 µs native; no source or device is given. | [lead] | report | [research/10](../../research/10-gemini-fact-check-of-research-archive.md), "1. Bionic Proton 11 ARM64X and FEXCore 2611 vs. Legacy PRoot/glibc" | link 13; bears only on glibc/PRoot containers, not GameNative's Bionic route (D13.42) |
| UYD4 | — Raw report 10 says DroidDeck's in-process "fastpath" PRoot cut a deep `stat` from 41.7 to 0.6 µs and GPU-submit `ioctl` overhead from 31.6 to 0.5 µs on a Snapdragon 8 Elite Gen 5; no link to the benchmark. | [lead] | report | [research/10](../../research/10-gemini-fact-check-of-research-archive.md), "2. Rootless Synchronization and Fastpath PRoot for Linux Binaries" | link 13; Linux-binary containers only; needs DroidDeck's own benchmark page |
| UYD5 | — Raw report 10 says a "Bionic Layers v17" fix stopped Wine's thread-exit cleanup from closing unrelated file descriptors and tripping Android's fdsan; no source names the project or commit. | [lead] | report | [research/10](../../research/10-gemini-fact-check-of-research-archive.md), "1. Bionic Proton 11 ARM64X and FEXCore 2611 vs. Legacy PRoot/glibc" | link 13; beside D13.35 (GameNative's Android fixes); needs The412Banner/proton-wine's notes |
| UYD6 | — Raw report 10 says GTA V Enhanced uses about 5 GB of video memory for High or Very High textures alone; no source is given. | [lead] | report | [research/10](../../research/10-gemini-fact-check-of-research-archive.md), "3. Grand Theft Auto V (Legacy DX11 vs. Enhanced DX12)" | link 8; beside TUD4 (staged: 7 GB with ray tracing on a PC) |
| UYD7 | — Raw report 10 says Headless Steam (GameNative v1.4.0, Bannerlator v3.3.0) shuts background Steam down 60 s after the game exits; no source is given. | [lead] | report | [research/10](../../research/10-gemini-fact-check-of-research-archive.md), "3. Grand Theft Auto V (Legacy DX11 vs. Enhanced DX12)" | link 16; beside D1.14; needs GameNative's code |
| UYD8 | — Raw report 10 says HeyListen's ASTC to BC1/BC7 transcoder cuts the Switch 2 Ocarina's textures from 3.0 GB to 1.1 GB; no source is given. | [lead] | report | [research/10](../../research/10-gemini-fact-check-of-research-archive.md), "Master Build vs. Patch vs. Use Matrix and Implementation Roadmap" | link 18; needs HeyListen's repository |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| UYL1 | As an app process cannot make `futex_waitv`, Wine's fsync most likely cannot run inside GameNative on any Android kernel, so the "fsync" GameNative's Proton notes list is at best a fallback, and the fast sync path on the phone is ntsync-android [inferred]; this also fits the Thor's esync-off run having no fast path (D1.10). | UYD1, D13.35, D1.10, D7.39 | link 13 (D13.35) |
| UYL2 | Report 11's error 7 ("It invents FormatVersion 43") is wrong: FEX-2611.1 raised the disk cache's `FormatVersion` from 42 to 43, read in FEX's tree. | WAD2, D13.18 | link 13 (D4.14) |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| UYO1 | Whether GameNative's Wine on the phone tries fsync and what it does when `futex_waitv` is refused. Expected: no fsync in use (the Wine log shows ntsync or a fallback, never a SIGSYS kill), because of UYD1. | One launch with `WINEFSYNC=1` and Wine's debug log on, reading its sync lines | phone, adb | Whether D13.35's "fsync" is real on Android or can be dropped from the sync A/B |

## Corrections found

- Report 11, section 4, error 7: FormatVersion 43 is real (FEX `6c0dcff0c`, 11 Nov 2026, 42 to 43; WAD2).
- Report 11, section 4, error 22: the 59 % Social Club figure has a source, tarikbc/gtav-android's README (staged as TPD9).
