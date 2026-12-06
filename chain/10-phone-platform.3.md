# Link 10, page 3: the phone as a platform: locked for good, read without root, continued

Page 3 of [link 10](10-phone-platform.md), whose first page holds the question, what the link rests on and the earlier lines. Lines here continue link 10's numbering (`python3 kit/f7.py chain next 10` gives the next free IDs) and are never moved to another page.

## Data

| ID | Fact | Label | Source |
|---|---|---|---|
| D10.131 | `f7 doctor`, as the kit's code reads after the merge of 6 Dec 2026, runs 20 plain `adb shell` probes (`PROBES`), none needing root: twelve properties, `uname -r`, `getconf PAGE_SIZE`, `max_map_count`, the map probe (f7-maplimit, once `f7 maps limit --probe` has put it on the phone), the head of `/proc/meminfo`, GLES, the CPU policies, each CPU's capacity, display modes, thermalservice, battery, the phantom-process settings (the global setting, `max_phantom_processes` and, since 5 Dec, the persist flag `persist.sys.fflag.override.settings_enable_monitor_phantom_procs`), Samsung's Performance SDK, seven KGSL files (`gpuclk`, `max_pwrlevel`, `thermal_pwrlevel`, `clock_mhz`, `max_clock_mhz`, `temp`, `gpu_model`), the package list, storage, `cmd game list-modes` for GameNative, both Banana Natives and Dolphin (printed for each one installed), FPS 07's day-one reads (the memory limiter, the game frame-rate override, `sys.siop.level`, who holds the clocks) and `dumpsys performance_hint`. It saves each raw output as `raw/NNNN-doctor-<probe>.txt`, the whole `pm list packages` among them; then for each game app it finds it reads only `dumpsys package <app> \| grep -m 1 versionName`, kept as the version in doctor.json and saved raw only when the call fails or with --verbose. Replaces D10.117: 20 probes, not 19: `day_one` came on 5 Dec (8cc595c). Replaces D10.11: the probes: 20, with seven KGSL files, not three, and the map, CPU-capacity and day-one probes. Partly replaces D18.5: the game-mode read, now four apps. | [doc] (the kit's code) | [doctor.py](../kit/f7kit/doctor.py), `PROBES`, `run` and the version reads; [adb.py](../kit/f7kit/adb.py), `shell` (raw output kept on a failed call or with --verbose); [log.py](../kit/f7kit/log.py), `raw` |
| D10.132 | The repository's one check for personal details, as the kit's code and its workflows read after the merge of 6 Dec 2026, is `prep.PRIVATE`, and it covers chain-inbox/ alone: every staged row (`prep.audit`) and, since 4 Dec (185b808), every line of the inbox's .md, .tsv, .csv, .txt, .sh, .py, .json and .jsonl files but AUDIT.md and audit.json, for every pattern but a bare local clock time (`prep.scan_files`). The Kit tests and Chain prep workflows fail on a hit (`test_every_staged_line_passes_the_audit`, `test_whole_inbox_files_hold_no_personal_detail`; Chain prep runs them after `f7 chain prep` has written chain-inbox/AUDIT.md, so it commits nothing), `f7 chain audit` exits 1 on one, and the Chain judge workflow lists hits in chain-inbox/AUDIT.md (`f7 chain prep`) without failing. None of the ten workflows runs gitleaks or trufflehog, and the one redactor, `judge.scrub` (tokens, home and scratch paths, e-mail addresses), runs only on what the Chain judge's stager writes into chain-inbox/ (its staged lines and the left-out log), so tracked files outside chain-inbox/ and commit headers stay unchecked; an ISO offset is caught only right after a clock time with seconds (`03:16:00+14:00`), so a bare `+14:00` passes. Partly replaces D10.116: which files the check covers and which workflows run it. | [doc] (the kit's code and its workflows) | [prep.py](../kit/f7kit/prep.py), `PRIVATE`, `scan_files` and `audit`; [cli.py](../kit/f7kit/cli.py), `chain prep` and `chain audit`; [test_prep.py](../kit/tests/test_prep.py), `test_every_staged_line_passes_the_audit` and `test_whole_inbox_files_hold_no_personal_detail`; [.github/workflows/](../.github/workflows) (ten files: `chain-prep.yml`, `chain-judge.yml` and `kit-tests.yml` run the check) |

## Logic

| ID | From | Therefore |
|---|---|---|
| L10.37 | D11.89, D45.11, D10.57 | The kit needs no Perfetto track for the Fold 7's GPU clock: it reads `clock_mhz` over adb where `gpuclk` is refused (`f7 bench` in each sample, `heat check`), and takes the limit from `max_gpuclk`, else `max_clock_mhz`, and from `thermal_pwrlevel` only where adb gives neither; it reads nothing under `/sys/kernel/gpu/`. adb read all of these on this phone, idle (D45.11, D10.57); Perfetto's `power/gpu_frequency` stays untried (O11.3). Partly replaces L10.36: where the kit takes the GPU clock and limit. |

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
| O10.17 | What `sys-therm-0` (the pmk8550 XO thermistor: D10.124) reads on the Fold 7 in play; does it ever near 78 °C? | Read only: `for z in /sys/class/thermal/thermal_zone*; do echo $z $(cat $z/type) $(cat $z/temp); done`, cool and right after a session | The phone | Well below 78 °C in play [inferred]: no log shows a core paused or offline, which its trips would cause (L5.59) | whether the kernel's 78 °C trip can act in play, or only Samsung's manager does (L5.59, L5.60) |
| O10.18 | Does the Fold 7's firmware F966U1UES5AYJ3 kernel differ from the SM-F966U release of 27 Aug 2025 read from a mirror (D10.120)? | Samsung's own page for SM-F966U1 (down for maintenance on 5 Dec): compare the version string and the board file's hash, and the mirror's size and md5 against Samsung's | The Samsung portal | The same board values [inferred]: Samsung's SM8750 tree matched across three S25 releases on every GPU item (D10.50, D11.48) | whether D10.123 to D11.88 are the phone's own values, and whether D10.120's [report] becomes [vendor] |
| O10.19 | What else the Fold 7 kernel source (from a mirror) can answer: the display and hinge sensors and the KGSL devfreq governor | Read the extracted files in a later pass | A session | Facts for O10.9 and O11.10, none expected to move a conclusion [inferred] | O10.9, O11.10 |
| O10.20 | Which of the kernel's files the Fold 7's adb shell may read: `/sys/devices/system/cpu/cpufreq_limit/` (`cpufreq_table`, `cpufreq_max_limit`, `limit_stat`, `vtable`, `info`); `/sys/kernel/gpu/gpu_clock`, `gpu_max_clock`, `gpu_busy`, `gpu_tmu`; `/sys/class/kgsl/kgsl-3d0/max_gpuclk`; thermal zones and cooling devices (`thermal_pwrlevel` and `max_pwrlevel` were read and `gpuclk` refused on 3 Dec: D10.57, D10.58, D10.59, D10.60) | One `cat` of each, read only, in the cool read (open item 1); record "Permission denied" as a result | The phone | Some refused by SELinux, as `gpuclk` was; `cpufreq_table` (mode 0444) most likely readable [inferred] | what `f7 doctor` and `f7 heat` can log without root, and whether the kit can log Samsung's CPU cap row directly (L5.60) |

## Where the detail is

| ID | Topic | Read | What is there |
|---|---|---|---|
