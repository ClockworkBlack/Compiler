# Rejected: what stays out of the chain

Staged with the research folder (see [README.md](README.md)). Every claim of the report that a checker refuted or could not verify, every refuted part of a claim whose rest went into [data.md](data.md), and every test marked not usable. V1–V5 are the files in [verification/](verification/verify-V1.md). Nothing here may be cited as evidence; a line moves to data only if a later check confirms it.

## Refuted

| ID | Gemini claim | Verdict | Why | From |
|---|---|---|---|---|
| HX1 | The cooler sat over the battery half, away from the chip, which "leaves AP and SKIN uncooled"; plan-changing finding 1, "move the cooler to the SoC half" | refuted | It sat on the camera-side back, the chip half (run E notes; teardown order). AP fell to 29.8 °C. SKIN stayed above AP (HD10–HD12) | V1 K-cooler; V2 K-model-h |
| HX2 | K13: the two-timescale model (τ 10.5 s and 540 s, +6.5 and +9.5 °C over a 29 °C rest) explains the Fold 7 | refuted | Five free numbers for about three observations; 45 °C holds by construction; it starts from a cached 45 °C and a 29 °C rest that run A did not have (≈ 36 °C); on the real cool-down it misfits by RMS 1.39 °C (up to 2.5 °C) where one exponential fits within 0.25 °C (HD15) | V2 K13, K-model-f, g |
| HX3 | "Stopping play at 45.0 °C … 35.81 °C at 3 min" | refuted (premise) | 45.0 was the dump's cached value; live SKIN was 42.0 °C at the start of the wait (RR4, RR5) | V2 K-model-f |
| HX4 | K-model-a: SKIN = max over front and back of (rest + bulk + AP-fast) | unverifiable (speculation) | No source gives Samsung's SKIN formula | V2 K-model-a |
| HX5 | fyne-io/fyne #4499 holds a SIOP:: line "SKINF:281 SKINB:289 … AP2:285 … UANT2 … DANT2 … FCAM", with BAT 267 and SKIN 289 | refuted as cited | The issue (an Android folder dialog, comments to 3 Oct 2026) has no SIOP line and names no Samsung model. With it go the fields UANT2, DANT2, FCAM (and UPSPK, DNSPK, which have no source at all) | V1 K5, K-prose-o, s |
| HX6 | Part 1 "Not found": SamsungSIOPCrypt's code and issues could not be opened | refuted | Both open; the script is 61 lines; there are no issues (HD24) | V1 K-prose-ac; V2 C-2 |
| HX7 | Part 1 "Not found": no pa1q/pa2q/pa3q thermal device-tree definitions | refuted for pa2q | pa2q's tree is public (sec-thermistor nodes, the 23-row cpufreq_limit table; GD16, GD27). q7q stays unknown | V2 C-3 |
| HX8 | Part 2: the run-to-run σ is bracketed at 2–3 % to 5–8 %, "bracketing MLPerf Mobile's 5% reproducibility margin" | refuted as stated | MLPerf's 5 % is an audit tolerance on vendor scores, not a CV; our numbers are within-run spreads; σ between runs is unmeasured (HD32, HD37) | V3 P-prose-f, S-c |
| HX9 | S6: `dumpsys batterystats --model power-profile` forces power-profile estimation | refuted | It prints "Unknown option: --model"; under `--usage` the option is never parsed (HD63) | V4 S6(a); V5 tests |
| HX10 | S16: ntsync ships in Android's android16-6.12 kernel | refuted | It is an unbuildable stub there (`depends on BROKEN`); usable only from Linux 6.14 (HD74) | V5 S16 |
| HX11 | Part 3 "Not found": the permission checks of `cmd gpu vkjson`, `cmd thermalservice headroom` and the batterystats flags could not be found | refuted | All are in the source: no check for vkjson, shell/root only for thermalservice, and real top-level batterystats flags (HD63, HD68, HD71) | V5 C2 |
| HX12 | "Cutting outdoor GPU time from 48 ms to 35 ms still logs 20.0 fps" | refuted for our phone | Outdoors the phone runs 11–12 fps; the 20 cap never binds (HD44) | V3 P-prose-g |

## Corrected parts that must not be carried over

| ID | Gemini wording | What is wrong | From |
|---|---|---|---|
| HX13 | K12 / status hold: "uniform 3.0 °C hysteresis" as one of two options, and "38 °C in slot 0 points to" clear floors | Run E already measured MODERATE clearing at about 40 °C (twice), not 39; slot 0 shows nothing by itself, the measurements do (HD22) | V2 K12, K-hold-e |
| HX14 | Status test: stop "from > 45.2 °C" | 45.2 is a cached PA value, not a SKIN threshold | V2 B4 |
| HX15 | S1 / prose: CDD "[7.1.4.6/A-1-4]" requires gpu_frequency on phones | A-1-4 is Automotive; the phone rule is H-1-4 and binds only if `graphics.gpu.profiler.support` is declared (HD52) | V4 S1, S-prose-a3 |
| HX16 | "Exact Adreno 830 clock transitions" from Perfetto | Likely but untested; in kHz; GMU-firmware cuts may not show (HD51) | V4 S-prose-a5 |
| HX17 | sysfs_zram "restricted to system_server, mmd and gmscore_app" | dumpstate and init also have it (HD56) | V4 S-prose-b4; V5 S9 |
| HX18 | `dumpsys performance_hint` shows "target/actual durations" | Targets only (HD66) | V4 S7 |
| HX19 | The ThermalHAL is "ThermalHAL 2.0" on the Fold 7 | The phone reports "ThermalHAL AIDL 3" (HD9) | V1 K-prose-j |
| HX20 | `sec-cf-thermistor` is `sec_thermistor@4` | On pa2q `@4` is sec-lp; sec-cf is `@1` (HD29) | V1 K-prose-f |
| HX21 | `siop_model` is the firmware's encrypted file name | It is only SIOPCrypt's default output name when encrypting (HD24) | V1 K-prose-ab; V2 K9 |
| HX22 | K7: the A71 5G log "shows lrp also exists in Samsung's sec_battery kernel interface"; dated 29 Oct 2023 | The open fails, so it shows the HAL expects the node, not that it exists; the log is from 23 Feb 2023 (HD7) | V1 K7 |
| HX23 | K10: "One UI packages SIOP tables inside SamsungDeviceHealthManagerService.apk" | The port lists three files together without saying which holds SIOP (HD26) | V1 K-prose-aa; V2 K10 |
| HX24 | Table B: the APK pull works by `r_dir_file(shell, apk_data_file)` | No such shell rule; adbd does the pull (HD28) | V2 B2 |
| HX25 | P3 labelled [F7] | A review site's figure: [report] (HD34) | V3 P3 |
| HX26 | P4: 256 dispatches "to prevent thermal drift" | They reduce timestamp overhead (HD35) | V3 P4 |
| HX27 | P6: "methodology papers warn" about three repetitions | One sentence in one audio-codec paper (HD35 note) | V3 P-prose-e, P6 |
| HX28 | MLPerf's 20–25 °C rule and air gap "in Sec. 6.2"; the air gap "required" | Both are in §6.1; the air gap is a recommendation (HD32) | V3 P1, P-prose-a |
| HX29 | "Minutes [10, 30]" as the analysis window; headroom as a co-primary metric | The window straddles the scene change; headroom is held on the bare phone (HD45, HD46) | V3 P-prose-i, j |
| HX30 | Start gate: Run 2 within ±0.015 headroom and BAT/SUBBAT within ±0.5 °C of Run 1 | Near the logs' resolution; unreachable after a cooler run (BAT 16.1 against SUBBAT 25.6 °C); use absolute gates and covariates (HL9) | V3 P-proto-6 |
| HX31 | P10: a 40 min rest leaves ≤ 0.19 °C (τ 9 min from a 16 °C excess) | Mixes two baselines; τ 9 min holds only toward the room; the battery's τ is 12–13 min and leaves about 0.6 °C (HD15, HD16) | V3 P10, P-proto-5 |
| HX32 | Trigger each run "2 minutes after the AC compressor cycles off" | Unsourced; one AC cycle (about 5 min) is shorter than a run; turn the AC off or log it | V3 P-proto-4 |
| HX33 | A 3-min shader warm-up route before each series | The runner pre-warms 3,286 of 3,476 pipeline keys in 3.5–4.7 s at start (RD11); needed only after a cache reset | V3 P-proto-1 |
| HX34 | Analysis: switch to unpaired ANCOVA if r_AB < ρ* | A data-driven switch; r_AB says almost nothing at 4 nights. Decide in advance (HL8) | V3 P-proto-8 |
| HX35 | The summary's "3 to 5 nights at CV 2–8 %" for 15–30 % effects | Holds only at ρ = 0.5; at ρ = 0 it is 3–7 | V3 S-b |
| HX36 | S11 expected output "a float" and `cmd vkjson` driver "0800.39"; `cmd game list-modes` output "[1, 2, 3]" | "Headroom in N seconds: X"; driverVersion 2150760487 (512.800.39); "<pkg> current mode: …, available game modes: [standard,custom]" (HD68, HD71, HD72) | V5 tests |
| HX37 | S15: GOS (`com.samsung.android.game.gos`) logs the SGM lines | system_server logs them (HD73) | V5 S15 |
| HX38 | K-model-i: SKIN pulls caps down "at headroom 0.64–0.78 to prevent surface overshoot" | Caps are cut mostly at 0.74–0.80, rarely from 0.64; "to prevent surface overshoot" is speculation (HD17) | V2 K-model-i |
| HX39 | K-model-d: C_local = 20 J/K identifies "the SM8750 package and upper PCB island" | Arithmetic only; SKIN is a computed value, so it identifies nothing | V2 K-model-d |

## Unverifiable

| ID | Gemini claim | Why | From |
|---|---|---|---|
| HX40 | K2: a Galaxy S25 (SM-S931B) on Android 16 runs `vendor.samsung.hardware.thermal-service` (onnxruntime #28899) | The issue returns 404; no other source | V1 K2 |
| HX41 | K3: on an S20+ One UI 9 port the thermal@1.0 service holds `/sys/power/cpufreq_max_limit` open (XDA post 90835450) | The post is blocked (robots.txt). The thread's first post shows the ROM uses the S20's stock vendor, so the binary is the S20's own, not One UI 9's | V1 K3, K-prose-l |
| HX42 | K6: LRPTHM in SIOP:: (scribd 843633045) | Scribd opened only as a summary; no other source has LRPTHM | V1 K6 |
| HX43 | Policy names have the form `siop_<codename>_<soc>`, e.g. `siop_dm1q_sm8550` | No source found | V1 K-prose-z |
| HX44 | "SDHMS hosts SSRM/SIOP and binds to ISehThermal"; "three layers participate" | No source; Gemini's framing | V1 K-prose-e, m |
| HX45 | K15: SM-F966 is absent from opensource.samsung.com | The site refused every fetch (403, 520) | V2 K15 |
| HX46 | K16's XDA quote (Tab S7: "385 means 38.5") | Not on the page as fetched; the fact itself is confirmed from pa2q source (HD29) | V2 K16 |
| HX47 | Older Galaxy S21 FE and A52s print `current now` in mA | No source names either phone; some Samsung phones do print mA (verify-T4 P-T4-02) | V4 S-prose-c3 |
| HX48 | The Fold 7's pre-release driver package is `com.qualcomm.qti.gpudrivers.sun.api35` | The cited issue (an S25 on Android 15) would not open; on Android 16 the suffix may differ or no package exist. `pm list packages \| grep gpudrivers` settles it | V4 S-prose-c5; V5 S13 |
| HX49 | S7's tag aml_ase_351412000 | googlesource refused; the same code is on android16-release | V4 S7 |
| HX50 | "Avoid bootstrap percentile CIs below n = 8" | Plausible, no source for the cut-off | V3 P-stat-bootstrap |
| HX51 | `floating_feature.xml` is mode 0644 "on older One UI" | No source (the read is allowed by AOSP rules anyway, HD27) | V2 B1 |
| HX52 | A UN1CA fork's pull request places the SIOP model at `target/…/dvfs/siop_model.xml`, shipped as an SDHMS asset | Seen only in a search snippet; the PR and repo now return 404. A lead for HO2 at most | V2 C-2 |

## Tests not usable as written

| ID | Test | Why | From |
|---|---|---|---|
| HX53 | Cooler "over BAT" against "over the camera housing (AP)" | On this phone those are the same spot. Use HO3's three arms | V2 B3 |
| HX54 | Watch GPU ms "at 20 fps outdoors" to see whether it excludes the VSync wait | The porch never reaches 20 fps; the question is already answered (HD43) | V3 B2 |
| HX55 | The script as written (`poll_once` on the first `mName=SKIN` line) | It reads the stale cached block (HD69). Use the corrected [f7_sitting.sh](f7_sitting.sh) | V5 script bug 1 |
