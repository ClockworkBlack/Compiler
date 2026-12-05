# Prompt A's report, checked against the real Fold 7 kernel source (5 Dec 2026)

After Gemini's report came in, we got the real package: a mirror of Samsung's `SM-F966U_NA_16_Opensource.zip` (archive.org item `samsung-opensource-13292`, md5 `037291dc63e4de3ba76e1cd1a4441182`, files dated 27 Aug 2025; not matched to Samsung's own page, and not our exact build `F966U1UES5AYJ3`). Every claim below was compared with the files as shipped. The facts themselves are staged in [chain-inbox/2026-12-05-fold7-kernel-source](../../../../chain-inbox/2026-12-05-fold7-kernel-source/README.md) (ZK lines). `raw-report.md` stays as received.

**Result first:** Gemini's numbers were mostly right, its sources were not. Nine of its ten claims hold as numbers (K9 was not tested); none of its links or quotes can be used, because it read a different tree (the S25+) and wrote a padded hash. Use the ZK lines, not this report.

| Claim | Gemini said | The real tree says | Verdict |
|---|---|---|---|
| K1 | Samsung's portal cannot be opened | True for Gemini and for us; the package was reached through a mirror | Holds |
| K2 | No public Fold 7 kernel mirror on GitHub or GitLab | Holds for code hosts (we searched too: none). A copy of Samsung's own zip does exist on archive.org | Holds, incomplete |
| K3 | 15 steps, 1,200 to 160 MHz, initial level 13, ACD on 12 levels (S25+ tree) | Same in the Fold 7's package: bin 5 of `sun-v2-gpu-pwrlevels.dtsi` lines 901–905; but the file is at `vendor/qcom/opensource/graphics-devicetree/gpu/` at the package root, not under the kernel's `dts/vendor/…` as Gemini wrote (the S25+ mirror may lay it out that way; not checked) | Number holds, path differs |
| K4 | 23-row limiter table, floor 748.8 / 1,017.6 MHz (S25+) | The Fold 7's own board file has 23 rows, floor 748.8 performance / 1,017.6 prime, the same in all nine revisions (`q7q_usa_singlew_w00_r08.dts` lines 875–886). The quote Gemini gave is paraphrased text, not a line of the file | Number holds, quote invalid |
| K4 table | The seven logged pairs are rows of the table (`tables/cpu-limiter.md`) | True: rows 10 to 16. Gemini's table did not list the rows; it repeated our pairs | Holds by luck, not by reading |
| K5 | Six GPU cooling maps: SoC overcurrent, three battery-current levels, a 95 °C PMIC trip, `sys-therm-0` at 78 °C | The Fold 7's board file has exactly these six (lines 3734–3882), trips at 95 °C and 78 °C (hysteresis 8 °C); but the quote is invented text | Number holds, quote invalid |
| K5 note | The Fold 7 "likely has additional skin or hinge sensors" | It has six Samsung thermistors (`sec-wf`, `-lp`, `-ap`, `-pa`, `-cp`, `-cf`); none is named hinge or skin; which one `sys-therm-0` reads is not in the package | Unsupported guess |
| K6 | KGSL `thermal_pwrlevel` is the strictest of thermal and PM QoS, `max_pwrlevel` independent (`drivers/gpu/msm/kgsl_pwrscale.c`, function `kgsl_pwrctrl_set_thermal_pwrlevel`) | The behaviour is right (`kgsl_pwrctrl.c` lines 90–120, 380–383), but the file is in `vendor/qcom/opensource/graphics-kernel/`, and that function name does not exist (the real ones are `kgsl_pwrctrl_set_thermal_limit` and `kgsl_cooling_set_cur_state`) | Behaviour holds, file and quote invalid |
| K7 | `CONFIG_ZRAM_WRITEBACK=y` at line 42 of `oem/sun_sec.config` | True, line 42 | Holds |
| K8 | No ntsync in the tree | True: no `ntsync` among 207,186 files, none in the Kconfig files or `sun_sec.config` | Holds |
| K9 | No public Fold 7 firmware text dump found | Not tested here | Open |
| K10 | GMEM 12 MiB, slice and burst settings, in `sun-gpu.dtsi` | The 12 MiB figure is right but sits in `graphics-kernel/adreno-gpulist.h` (line 2976), not in the device tree; the quoted `qcom,gmem-size` line does not exist in `sun-gpu.dtsi`; slice and burst were not found there | Number holds, quote invalid |
| expert-notes | "Game Optimizing Service" writes the limiter from user space | The kernel has a user-space input (`cpufreq_max_limit`, `cpufreq_limit.c` lines 599–616), but the source names no writer; the name stays [inferred] | Still [inferred] |
| Commit hash | `aa4ef59000000000000000000000000000000000` | A padded short hash, not a commit; no link in the report can be fetched | Invalid |

**What Gemini did not find and the source holds** (all staged): the Fold 7's own board tree (`foldable/q7q/`, nine revisions); the GPU firmware's own thermal throttle (90 °C junction, 50 / 37 / 20 % of the clock); Samsung's readable limiter files under `/sys/power/`; and that every cap in the 3–4 Dec logs is a row or step of these tables.
