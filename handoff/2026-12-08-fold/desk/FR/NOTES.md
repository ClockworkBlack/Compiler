# The 5 Dec phone reads (FR lines): fold decisions

The decisions are in [decisions.jsonl](decisions.jsonl), for the staged slice `chain-inbox/2026-12-05-fold7-reads/`. The dry run of 8 Dec 2026 (`python3 kit/f7.py chain fold handoff/2026-12-08-fold/desk/FR/decisions.jsonl`) reports: 8 folded in (link 10: 4, link 11: 3, link 20: 1), 33 already in the chain, 0 held back, 1 edit, 0 problems. A `--write` run on a scratch copy of the tree gave `chain check` "The chain holds" and `test_chain` 31 tests OK. The chain IDs below are the ones that copy allocated, and a real run allocates them again.

Every figure was checked against the raw log it cites (`research/12-fold7-heat-fix/logs/2026-12-05-*`), and the arithmetic was worked out again. A line folds only when it adds a fact that corrects or answers a chain line or open item, or an [F7] read the chain had only from another device. It is held when the only thing it adds is an incidental detail in a log that the chain line already cites.

| ID | Decision | Chain line | Why |
|---|---|---|---|
| FRD1 | fold, link 10 (D10.307) | marks D10.1 partly replaced, D10.197 refined | `ro.bootloader` reads `F966USQS5AYJ3`, not the build string; `protected_vm.supported` read on the owner's phone |
| FRD2 | held | D10.172 | kernel, page size, SELinux |
| FRD3 | held | D10.173 | Features flags |
| FRD4 | held | D10.173 | implementer, part, oryon (policies: D10.18) |
| FRD5 | held | D10.172 | EGL props (gfx.driver props: D11.106) |
| FRD6 | held | D11.106 | both packages installed |
| FRD7 | fold, link 11 (D11.280) | D11.108 refined | the driver's file list, which no chain line names (C11.1: record the driver before an update) |
| FRD8 | held | D10.174 | backing device, `/proc/swaps` refused |
| FRD9 | fold, link 10 (D10.308) | D10.61 refined | the 5 Dec MemAvailable, zram0 line, RbinTotal and GpuTotal |
| FRD10 | held | D11.107 | KGSL file names |
| FRD11 | held | D11.108 | Perfetto GPU source |
| FRD12 | held | D10.172 | `/dev/gunyah` present (its mode moves nothing) |
| FRD13 | held | D10.172 | the six device states |
| FRD14 | fold, link 10 (D10.309) | O10.5 refined; edit S10.4 state | first read of the Mainline versions |
| FRD15 | fold, link 20 (D20.98) | D20.6, D5.252 refined | the cached block was at least 36 h stale while its SKIN entry moved; the 5 Dec current temperatures |
| FRD16 | held | D10.134 | the start check at 14:47 (memory: D5.197) |
| FRD17 | held | D5.256 | cool-down after A2 (0.98 checked in the committed A2 log, line 9990) |
| FRD18 | held | D11.109 | the empty first vkjson try, retried |
| FRD19 | held | D11.107 | the KGSL values |
| FRD20 | held | D11.107 | `gpu_clock_stats` figures; D11.159 corrects the "time since start" reading |
| FRD21 | fold, link 11 (D11.281) | D11.171 refined | `temp` 33600 is most likely 33.6 °C [inferred] |
| FRD22 | held | D11.106 | the package shells |
| FRD23 | fold, link 10 (D10.310) | D10.174, D10.77 refined | zram's memory used, and `bd_count` and `bd_reads`; settles the order of D10.77's "if" |
| FRD24 | held | D11.109 | the loader's apiVersion, Vulkan 1.4.0 |
| FRL1 | held | L5.63 | the heat marks in skin degrees |
| FRL2 | held | L5.79 | the start mark of 0.55 |
| FRL3 | held | L10.43 | write-back is set up |
| FRL4 | held | L11.44 | only `gpuclk` is refused (the kit has read `clock_mhz` since 5 Dec: D11.89) |
| FRL5 | held | L11.45 | the driver packages are shells |
| FRL6 | held | D10.173 | part 0x001 read |
| FRL7 | held | L11.26 | revision 2 |
| FRL8 | held | L11.44 | two reads give a run's profile (D11.159: busy time, not time at a step) |
| FRL9 | held | L10.43 | 8.4 GiB written [inferred] |
| FRO1 | held | D11.107 | answered: none denied |
| FRO2 | held | D10.174 | answered; Samsung's layout is O10.23 |
| FRO3 | held | D11.106 | answered: 8.5 KB, no libraries |
| FRO4 | held | O11.28 | the driver's Vulkan version |
| FRO5 | held | O10.11 | MemAvailable after a restart (O10.11's read logs it) |
| FRO6 | held | O11.2 | the counters' units during a game |
| FRO7 | held | D11.89 | answered: the kit reads `clock_mhz`, `temp` and `gpu_clock_stats` |
| FRO8 | fold, link 11 (O11.42) | — | read `gpuclk` again beside `clock_mhz`; no chain open item asks for it |

## Errors found

- **FRD22, the staged line:** it dates both driver APKs 2021-12-31, but the source prints `2022-01-01 00:00 (UTC)`. The staged date was converted to local time, which also hints at a time zone. It is not folded.
- **FRD15, the staged line:** it calls the 5 Dec cached block "the same as in run E's after-read". Run E's cached SKIN is 37.6 °C and the 5 Dec one is 37.9 °C; only the other six entries match. D20.98 folds the source's version.
- **D5.252 (chain):** "Its Cached temperatures block repeats one stale moment across reads" cites the 3 and 5 Dec dumps. The 3 Dec block differs (AP 49.7, skin 39.8), and SKIN's entry moves between reads. The line is marked "Refined by D20.98", whose note gives the correction. A "partly replaced" mark would also fit, but on a line that already holds a partial replacement the tool runs the new ID into the old mark's note, so the refined mark is used instead.
- **D10.1 (chain):** its "bootloader string F966U1UES5AYJ3" comes from STATE, because the doctor's raw output is not in the repository. The phone's `ro.bootloader` read `F966USQS5AYJ3` on 5 Dec, so D10.1 is marked partly replaced. The build string and binary 5 still stand, and so do the lines that rest on them (L10.1, L10.2 and others).
- **D11.107 and L11.44 (chain):** their "time since start" reading of `gpu_clock_stats` is already marked partly replaced by D11.159. No new edit is needed.
