# research, link 10: the Fold 7 as a platform in the early reports (specs, Samsung's software, memory, the sandbox)

> A frozen copy of the rows below, taken on 6 Dec 2026 so that folds running at the same time do not move them. The slice's meta block and notes are in `chain-inbox/2026-12-04-queue-labels/research-link10.md`.

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| KBD22 | Report 10 says Android's app seccomp filter kills `rseq`, `openat2`, `faccessat2` and `futex_waitv` with SIGSYS. Bionic's lists (AOSP mirror `aosp-mirror/platform_bionic`, branch main: `libc/SYSCALLS.TXT`, `SECCOMP_ALLOWLIST_COMMON.TXT`, `SECCOMP_ALLOWLIST_APP.TXT`) hold none of the four (only the older `faccessat`), and `seccomp_policy.cpp` answers an unlisted call with `SECCOMP_RET_TRAP`, a SIGSYS: so Wine's fsync path (`futex_waitv`) cannot run in an app | [doc] | src | [10-gemini-fact-check-of-research-archive](../../../../../research/10-gemini-fact-check-of-research-archive.md), "2. Permanent Non-Root Lockdown and Android 16 Userspace Rules" | link 13; adds to D13.31 (Bionic's lists) and D1.10 (no fsync on the Thor); the mirror's date against Android 16's tree is unchecked |
