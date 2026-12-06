# Link 10, page 3: the phone as a platform: locked for good, read without root, continued

Page 3 of [link 10](10-phone-platform.md), whose first page holds the question, what the link rests on and the earlier lines. Lines here continue link 10's numbering (`python3 kit/f7.py chain next 10` gives the next free IDs) and are never moved to another page.

## Data

| ID | Fact | Label | Source |
|---|---|---|---|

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
| O10.17 | What `sys-therm-0` (the pmk8550 XO thermistor: D10.124) reads on the Fold 7 in play; does it ever near 78 °C? | Read only: `for z in /sys/class/thermal/thermal_zone*; do echo $z $(cat $z/type) $(cat $z/temp); done`, cool and right after a session | The phone | Well below 78 °C in play [inferred]: no log shows a core paused or offline, which its trips would cause (L5.59) | whether the kernel's 78 °C trip can act in play, or only Samsung's manager does (L5.59, L5.60) |
| O10.18 | Does the Fold 7's firmware F966U1UES5AYJ3 kernel differ from the SM-F966U release of 27 Aug 2025 read from a mirror (D10.120)? | Samsung's own page for SM-F966U1 (down for maintenance on 5 Dec): compare the version string and the board file's hash, and the mirror's size and md5 against Samsung's | The Samsung portal | The same board values [inferred]: Samsung's SM8750 tree matched across three S25 releases on every GPU item (D10.50, D11.48) | whether D10.123 to D11.88 are the phone's own values, and whether D10.120's [report] becomes [vendor] |
| O10.19 | What else the Fold 7 kernel source (from a mirror) can answer: the display and hinge sensors and the KGSL devfreq governor | Read the extracted files in a later pass | A session | Facts for O10.9 and O11.10, none expected to move a conclusion [inferred] | O10.9, O11.10 |
| O10.20 | Which of the kernel's files the Fold 7's adb shell may read: `/sys/devices/system/cpu/cpufreq_limit/` (`cpufreq_table`, `cpufreq_max_limit`, `limit_stat`, `vtable`, `info`); `/sys/kernel/gpu/gpu_clock`, `gpu_max_clock`, `gpu_busy`, `gpu_tmu`; `/sys/class/kgsl/kgsl-3d0/max_gpuclk`; thermal zones and cooling devices (`thermal_pwrlevel` and `max_pwrlevel` were read and `gpuclk` refused on 3 Dec: D10.57, D10.58, D10.59, D10.60) | One `cat` of each, read only, in the cool read (open item 1); record "Permission denied" as a result | The phone | Some refused by SELinux, as `gpuclk` was; `cpufreq_table` (mode 0444) most likely readable [inferred] | what `f7 doctor` and `f7 heat` can log without root, and whether the kit can log Samsung's CPU cap row directly (L5.60) |

## Where the detail is

| ID | Topic | Read | What is there |
|---|---|---|---|
