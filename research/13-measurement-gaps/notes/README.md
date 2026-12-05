# Working notes behind report 13

The researchers' own notes from 4 December 2026, one file per angle, in the same layout as [the FPS notes](../../fps/notes/README.md): a summary, a claims table (id, statement, value, grade, source, source date, device and conditions), verbatim quotes, working tables, levers, contradictions with the earlier reports, dead ends, open questions and sources.

**Status: raw researcher output.** Each note's 12 decisive claims were re-checked at their sources by a second agent; the results are in [`verification/`](verification/README.md). Where a note and its fact-check file disagree, the fact-check file is right, and [the report](../README.md) follows it. The [claims ledger](../claims-ledger.md) lists every verdict. The notes were not edited after the check, so a few statements in them are known to be wrong: see "Read with the fact-check" below.

Grades are the ones in the FPS notes: measured-fold7, measured-fold7-other, measured-same-soc, measured-other-device, read-in-source-or-docs, vendor-statement, community-report, inferred, unverified-lead.

## Files

| File | Angle | Claims | Ids |
|---|---|---|---|
| [gap-error-bars.md](gap-error-bars.md) | Error bars on derived numbers: how sure each calculated figure is | 56 | `error-bars-01` to `-56` |
| [gap-cpu-heat-budget.md](gap-cpu-heat-budget.md) | The CPU side of the heat budget: what the cores cost in watts, and how to read it without root | 58 | `cpu-heat-01` to `-58` |
| [gap-gpu-clock-readers.md](gap-gpu-clock-readers.md) | Other ways to read the GPU clock: Perfetto, thermal service, sysfs and vendor tools, without root | 52 | `gpu-clock-01` to `-52` |

## Read with the fact-check

| Note | Statement in the note | Stands as |
|---|---|---|
| gap-error-bars | "28 to 64 ms" as the full-clock frame time | An outer bound; 38–47 ms if the clock label lags one window |
| gap-error-bars | FPS 02's "58–66 fps" should be replaced by "47–64" | Keep 58–66 as the cautious target; 47–64 is the interval for the median |
| gap-error-bars | Report 12's "borderline to 1.6 times" understates its own range | It is right against 3.5 W; the point that stands is that the two reports use different budgets |
| gap-error-bars | Lever "require complete separation of the arms" | Helps only from four runs per arm; with three it is worse than today's rule |
| gap-error-bars | Claim 14: status 3 at headroom 0.97 fits Android's page | By the page's own sentence it does not |
| gap-cpu-heat-budget | A prime core is only about 6 % faster per clock, so each busy thread on one "wastes 0.4 W" | The 6 % is a scheduler rating. The cores are different designs; the prime core may be up to about 1.4 times as fast per clock. An A/B decides |
| gap-cpu-heat-budget | The CPU ceiling alone holds the outdoor scene to 19–22 fps | About 16–21 fps on the slower thread, in a scene the log cannot name, on a hot, swapping phone. Report 12 already called the CPU caps a second limit |
| gap-cpu-heat-budget | Reading 3: `cat policy*/stats/time_in_state` | Prints both clusters with no heading; loop over the policies and print each path first (the fact-check has the command) |
| gap-cpu-heat-budget | Reading 7: "check an existing doctor file first" | Run `dumpsys performance_hint \| grep -i headroom` fresh; the doctor file keeps only the first 200 lines |
| gap-gpu-clock-readers | Claim 22: the runner may read the files because it targets an old SDK | Ruled out: the F7 build targets SDK 35. Samsung's policy is wider than Qualcomm's reference |
| gap-gpu-clock-readers | "Look for a track named `gpufreq`" | That is the SQL name. In the window it is in the GPU group and its name ends in "Frequency" |
| gap-gpu-clock-readers | Probe step 3 reads only `/sys/class/kgsl/kgsl-3d0/…` | Also try the real path under `/sys/devices/platform/soc/` before calling a file denied |

No game files, dumps, keys, drivers or packages were downloaded for these notes: documentation and source only.
