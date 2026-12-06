# 5 Dec: the Fold 7's own kernel source (a mirror of Samsung's SM-F966U North America release)

Staged, not in the chain. Prefix **FK** (FKD data, FKL logic, FKO open items; ZK until the merge of 5 Dec). Every figure below was read in the source on 5 Dec 2026 from the files named; the unpacked copy sits in the session's scratch folder, never in the repository (it is GPL source of about 590 MB; only short quoted values are kept here).

**Result first.**
- **The Fold 7's board has its own tree**, `foldable/q7q/`, nine revisions (r00–r08) of `q7q_usa_singlew_w00`. The S25 trees lack it (chain D10.50); this package answers O10.9's board part.
- **The CPU limiter table is the Fold 7's own and has 23 rows; every cap pair the phone has logged, 17 by 4 Dec, is a row** (FKD4, FKD5, FKD19). The table is identical in all nine revisions. It closes the question chain D10.51 and L5.26 left open ("the Fold 7's own table is unread").
- **The GPU has 15 steps, 1,200 down to 160 MHz, in one of six speed bins** (FKD6). The kernel holds the six maps that cut the GPU (FKD8): the battery-current ones cap it at 1,100, 1,050 and 967 MHz, the low-battery one (10 % charge or less) at 900 MHz, and the PMIC (95 °C) and `sys-therm-0` (78 °C) ones push it from 832 MHz downward.
- **A new read-only check for the phone:** Samsung's limiter driver publishes the live table and the cap in `/sys/devices/system/cpu/cpufreq_limit/` (FKD10). It may be readable over adb; nobody has tried (FKO1).
- **The phone's thermal HAL is Samsung's own**, not Qualcomm's reference (whose skin thresholds for this chip are 48 to 60 °C); Samsung's code is not in the package (FKD14, FKD15).
- **Every cap in the 3–4 Dec logs is a row of these tables**, and the CPU row and GPU cap move together, which points to one user-space controller (FKD19, FKD20, FKL6). Run E's 900 MHz plateau was not the kernel's low-battery map: its battery read 51–24 % (RD36; FKL7 withdrawn).
- **The GPU's own firmware has a thermal throttle** (90.0 °C junction; 50, 37, 20 % of the clock): a fourth cap path beside the kernel's maps, Samsung's user space and battery current (FKD21, FKL9).
- **Perfetto's GPU frequency should work on this retail phone**; Samsung compiles out only the GPU limit and busy trace events (FKD18).
- **Not settled:** the release is of SM-F966U, dated 27 Aug 2025 by its files, not of our build `F966U1UES5AYJ3` (FKD1), so a later build may differ.

**Where each Source points.** Paths are inside the package of FKD1 (archive.org item `samsung-opensource-13292`, `SM-F966U_NA_16_Opensource.zip`, md5 `037291dc63e4de3ba76e1cd1a4441182`): `Kernel.tar.gz` unless a path starts with `research/` or `chain-inbox/`. Line numbers are of the files as shipped; the board `.dts` files ship decompiled (hex values, numeric handles). To re-check a line, fetch that zip, check the md5, and open the path. All values are of this SM-F966U release of Aug 2025, not proven to be the phone's build (FKO3); the files they rest on are byte-identical in the S25+ tree of Sept 2026.

## Data

| ID | Data | Label | Source | Belongs to |
|---|---|---|---|---|

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| FKL7 | **Withdrawn 5 Dec (the audit):** the 900 MHz map is the low-battery one (10 % charge or less: FKD8), and run E's battery read 51–24 % (RD36), so it could not act; APC1 is cpu6–7 (`sun-v2.dts` lines 21544–21547 in this package), and a thermal pause leaves a core online. It read: A lead for run E's 900 MHz plateau at status 0: 900 MHz is exactly state 4, the fixed level of the SoC overcurrent map, which also maps a pause device named `APC1_MX_CX_PAUSE`; run E's threads ran on cpu0–5 while cpu6–7 idled (staged KL6, on branch ccr-a0930d64-h6ei0x). If APC1 is the prime pair and the plateau was overcurrent, the cooler let the chip draw more current than the SoC limit allows. The other reading, Samsung's manager choosing 900 MHz, fits as well. Which cores APC1 holds is in the SoC's base tree, not in this package [lead] | FKD8, FKD20, staged KL6 (branch ccr-a0930d64-h6ei0x) | link 5, link 11; tests in FKO6 |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| FKO6 | **Answered 5 Dec (the audit): no.** The 900 MHz map is the low-battery one (FKD8), and run E's battery read 51–24 % (RD36); FKL7 withdrawn. It asked: was run E's 900 MHz plateau the SoC overcurrent map? | Read-only during a cooled session: `cat /sys/class/thermal/cooling_device*/type` and `cur_state` (look for the GPU device at state 4 and a pause device for APC1), and the `socd` zone's temp; and the `cur_state` of the cooling device typed `thermal-pause-C0` (cpu6–7; a pause leaves `cpu6/online` at 1) | The phone, a cooled run | Whether the cooler hits a current limit (then more cooling buys nothing past 900 MHz) or Samsung's choice |
