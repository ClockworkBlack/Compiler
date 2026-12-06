# Logic and open items: the Fold 7 reads of 5 December 2026

## Logic

| ID | Follows from | Therefore | Moves |
|---|---|---|---|
| EL1 | RD1, ED15, ED16, ED17 | Headroom is the line (skin − 15) / 30 here too: 31.3 °C reads 0.54 and 34.0 reads 0.63. So the check's 0.70 is 36 °C, GameNative patch 0001's 0.80 is 39 °C, Banana Native F7's 0.85 is 40.5 °C and 0.55 is 31.5 °C | L5.20, C5.7, O9.1 |
| EL2 | EL1, run A (start 0.69–0.70), run A2 (start 0.67), run E (start 0.47–0.61) | Two runs that started at 35–36 °C reached status 2 within a minute of the save load and status 3 about 3 and 5 minutes after it; the one that started at 29 °C, with the cooler, did not reach status 3. A start of 0.55 or lower (about 31.5 °C) is the next mark to try; without a cooler it is untried [inferred] | L5.20, C5.7 |
| EL3 | ED8, ED9, D10.17 | `zram0` has a backing device, `/dev/block/loop50`, so RAM Plus write-back to storage is set up on this phone; whether pages were written back is unread (`bd_stat`) | D10.17, C10.5, D10.55 |
| EL4 | ED10, ED19, D11.12 | **The shell can read the GPU's clock, cap, busy share, temperature and time-per-step table** (`clock_mhz`, `max_clock_mhz`, `gpu_busy_percentage`, `temp`, `gpu_clock_stats`); only `gpuclk` was found denied. So "the GPU clock is not readable over adb" holds for `gpuclk` alone, and the kit, which reads only `gpuclk`, leaves its GPU columns empty without need | D11.12, C11.5, STATE ("The phone") |
| EL5 | ED5, ED6, ED22, D12.49 | Both updatable driver packages are shells: 8.5 KB and 13 KB, no native-library folder, `primaryCpuAbi` null. A driver library does not fit in them [inferred]; open item 10 (a driver in Qualcomm's package) has no basis on this firmware | D12.49, O10.1, STATE open item 10 |
| EL7 | ED19, L11.26 | `gpu_model` reads `Adreno830v2` and the table has the 15 steps from 1,200 to 160 MHz: the revision-2 GPU the Samsung source predicted (test 1 of the Adreno 830 report is done) | L11.26, O10.9 |
| EL8 | ED20 | Since the phone last started, 36 % of its time was at the 160 MHz floor and 17 % at 443 MHz (the lowest cap seen in run A2); 5 % at 1,200. Two reads of `gpu_clock_stats`, before and after a run, would give that run's GPU time per step without root | C11.5 |
| EL9 | ED8, ED23 | `bd_writes` read as mainline's field gives 8.4 GiB written to storage since the phone started, so RAM Plus does write back here [inferred]; with 2.6 GiB held at 3.7 to 1 now | D10.17, C10.5, D10.55 |
| EL6 | ED4, expert/fex/01 | The part number 0x001 is now read, not inferred | D10.19 |

## Open items

| ID | The missing data | We expect | State |
|---|---|---|---|
| EO1 | The other KGSL files of ED10, read over adb | Most Permission denied | Answered by ED19: none denied |
| EO2 | `zram0`'s `bd_stat`, `mm_stat`, `disksize` | `bd_stat` shows write-back if readable | Answered by ED23 (the layout of `bd_stat` is Samsung's: read its source) |
| EO3 | Qualcomm's driver package: size, version, native libraries | An APK of a few MB | Answered by ED22: 8.5 KB, no libraries |
| EO4 | Vulkan version lines, read another way | 1.3.284 and driver 512.800.39 | Partly answered by ED24: the loader is 1.4.0; the device's version is still unread (`cmd gpu vkjson` past its first 400 bytes, with the identifiers left out) |
| EO5 | A restart, then the heat check: MemAvailable of 8,000 MiB or more | About 8–9 GB | Open |
| EO6 | The units of `gpu_clock_stats` and `thermal_time`: read twice, 60 s apart, with a game running | Microseconds for the first; the second counts throttled time | Open |
| EO7 | The kit (`doctor`, `bench`, `heat`) reading `clock_mhz`, `max_clock_mhz`, `gpu_busy_percentage`, `temp` and `gpu_clock_stats` instead of `gpuclk` alone | The GPU columns fill; a run's time per step comes from the difference of two reads | Open |
| EO8 | `gpuclk` read again in the same session as `clock_mhz`, to confirm only that file is denied | Denied, as on 2–3 Dec | Open |
