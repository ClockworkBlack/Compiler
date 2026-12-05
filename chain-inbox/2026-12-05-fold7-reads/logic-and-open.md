# Logic and open items: the Fold 7 reads of 5 December 2026

## Logic

| ID | Follows from | Therefore | Moves |
|---|---|---|---|
| EL1 | RD1, ED15, ED16, ED17 | Headroom is the line (skin − 15) / 30 here too: 31.3 °C reads 0.54 and 34.0 reads 0.63. So the check's 0.70 is 36 °C, GameNative patch 0001's 0.80 is 39 °C, Banana Native F7's 0.85 is 40.5 °C and 0.55 is 31.5 °C | L5.20, C5.7, O9.1 |
| EL2 | EL1, run A (start 0.69–0.70), run A2 (start 0.67), run E (start 0.47–0.61) | Two runs that started at 35–36 °C reached status 3 within about 3 minutes; the one that started at 29 °C, with the cooler, did not. A start of 0.55 or lower (about 31.5 °C) is the next mark to try; without a cooler it is untried [inferred] | L5.20, C5.7 |
| EL3 | ED8, ED9, D10.17 | `zram0` has a backing device, `/dev/block/loop50`, so RAM Plus write-back to storage is set up on this phone; whether pages were written back is unread (`bd_stat`) | D10.17, C10.5, D10.55 |
| EL4 | ED10, D11.12 | `gpuclk` is not the only clock file: `clock_mhz`, `max_clock_mhz`, `min_clock_mhz`, `gpu_clock_stats`, `gpu_busy_percentage` and `temp` exist; if the shell can read one, a GPU clock or load signal is possible over adb without root | D11.12, C11.5 |
| EL5 | ED5, ED6, D12.49 | The owner's phone names and holds both updatable driver packages; Qualcomm's sits in `/vendor/app`. Whether it carries a driver library is unread | D12.49, O10.1 |
| EL6 | ED4, expert/fex/01 | The part number 0x001 is now read, not inferred | D10.19 |

## Open items

| ID | The missing data | We expect |
|---|---|---|
| EO1 | The other KGSL files of ED10, read over adb: `clock_mhz`, `max_clock_mhz`, `min_clock_mhz`, `freq_table_mhz`, `gpu_clock_stats`, `gpu_busy_percentage`, `gpu_model`, `temp`, `throttling`, `thermal_time` | Most Permission denied, as `gpuclk` was (same file permissions); if one reads, it gives a throttle signal for `heat log` |
| EO2 | `/sys/block/zram0/bd_stat`, `mm_stat`, `disksize` | `bd_stat` shows pages written back if the shell may read it; denied is also likely |
| EO3 | Qualcomm's driver package: its file size and `versionName`, and whether it holds native libraries (`pm path`, `ls -l`, `dumpsys package`) | An APK of a few MB; a real driver library inside is possible, not likely |
| EO4 | Vulkan version lines, read another way (`cmd gpu vkjson` unfiltered, or `dumpsys gpu`) | 1.3.284 and driver 512.800.39, as the 1 Dec log |
| EO5 | A restart, then the heat check: MemAvailable of 8,000 MiB or more before the next run | About 8–9 GB, as after the 4 Dec restart (4.7 GB of swap stayed in use then) |
