# Rejected: what stays out of the chain

Staged with the research folder (see [README.md](README.md)). Every claim a checker refuted or could not verify, every refuted part of a claim whose rest was corrected into [data.md](data.md), and every test marked unusable. T1 to T7 are the files in [verification/](verification/verify-T1.md). Nothing here may be cited as evidence; a line moves to data only if a later check confirms it.

## Refuted claims

| ID | Gemini ID | The claim, in a few words | Verdict | Reason |
|---|---|---|---|---|
| GX1 | P-T2-05 (T2) | On the S25 Ultra, `thermal_pwrlevel` stays 0 during ordinary SDHMS throttling; GPU trips near 96 °C | refuted (overreach) | The cited guide is about a Galaxy S26 (kgsl temp ~104 °C, `thermal_pwrlevel` 0 → 7 … 10); neither the S25 Ultra, the "stays at 0" claim nor 96 °C appears in it. Samsung's SM8750 GPU driver suggests the opposite (GD34) |
| GX2 | S1 "Not found" 1 (T2) | The cap table is private, in SDHMS's SIOP XML | refuted | The table is public in pa2q's device tree, and all 17 of our pairs are rows of it (GD27). The Fold 7's own tree was not checked |
| GX3 | P-T3 intro, second half (T3) | `developerdriver.enable` gives release-speed profiling | refuted (second half) | It opts into a pre-release GPU driver; AGI asks for it only with beta drivers (GD48) |
| GX4 | P-T4-intro (a) (T4) | Samsung's battery driver departs from AOSP's µA in `dumpsys battery` | refuted for this phone | Our charge log is µA with 312.5 µA steps, and the same-chip kernel uses its µA path (GD59–GD61) |
| GX5 | P-T4-B1 note (T4) | A reading of about −75 confirms mA | refuted | Our rest draw reads about −70,000 to −90,000 (µA) |
| GX6 | P-T7-intro (b) (T7) | ABBA pairing cuts the runs needed by up to half | refuted as stated | True only if the two runs of a pair are correlated (ρ ≈ 0.5 or more), which is unmeasured; with ρ = 0 pairing needs more runs (GD113) |

## Unverifiable claims

| ID | Gemini ID | The claim, in a few words | Verdict | Reason and what was tried |
|---|---|---|---|---|
| GX7 | P-intro (b) (T1) | SDHMS computes LRP "virtual skin" estimates weighted toward AP; LRP = "Linear Regression Prediction" | unverifiable / overreach | No source gives the formula or any AP weight; the expansion of LRP appears nowhere. The scribd line used for an AP weight could not be opened (scribd: proxy 403) |
| GX8 | P-T1-08 (T1) | SDHMS's `thermal_log` database stores temperatures "× 10" | unverifiable | bebinary4n6.blogspot.com: DNS failure. A search snippet confirms the post (10 Jan 2026) and its table, not the quotes. The database is not readable without root anyway |
| GX9 | P-T1-10 (T1) | Galaxy S8 SSRM "PST … (W:15)" window parameter | unverifiable | stackoverflow.com refused (proxy 403); an exact-phrase search found nothing |
| GX10 | P-T2-09 (T2) | Prime core area and "Oryon-M 0.85 mm², 2.47×" | unverifiable (partly supported) | reddit blocked by robots.txt; only a search summary gave "8 Elite P-core as 2.1 mm² (No L2)"; no source for the rest. Not needed for our runs |
| GX11 | P-T3-01 (T3) | Snapdragon Profiler lists 8 Elite / Adreno 830 and is distributed through QPM3 | unverifiable (quote); partly supported | All qualcomm.com hosts did not resolve; snippets show "over 150 … hardware performance counters" only |
| GX12 | P-T3-02 (T3) | Vulkan GPU metrics work without root | unverifiable | docs.qualcomm.com blocked. The 2018 note "work on non-rooted devices" exists in a repost, but Qualcomm's FAQ snippet says Vulkan metrics need ADB root |
| GX13 | P-T3-03 (T3) | "% Stalled on System Memory" target under 2 % | unverifiable (quote) | docs.qualcomm.com blocked; the threshold was in no snippet |
| GX14 | P-T3-04 (T3) | v2020.1 crash note; "does not allow concurent clients" | unverifiable | docs and mysupport.qualcomm.com blocked; the forum quote's URL is about downloading the profiler, which looks like a mismatched citation |
| GX15 | P-T3-05 (T3) | Adreno Offline Compiler accepts SPIR-V, HLSL and GLSL and estimates memory stalls | unverifiable | qualcomm.com blocked; Meta's docs confirm only Vulkan shader statistics offline |
| GX16 | P-T4-05 (T4) | Phone cells 0.060–0.160 Ω at 25 °C with 6,500 J/mol activation energy | unverifiable | No URL survived the PDF extraction; a search found only general literature for other cells. The direction (more loss when cold) is kept in GD67 |
| GX17 | P-T4-B3 note (T4) | Wireless debugging costs 0.15–0.4 W | unverifiable | No source. Our whole rest draw with the screen off was about 0.3 W |
| GX18 | P-T4-C, third note (T4) | ODPM rail counters are not exposed without root on Samsung Qualcomm phones | unverifiable | No source; checkable without root (GO4) |
| GX19 | P-T6-C-2 (T6) | Reading `/sys/block/zram0/comp_algorithm` and swappiness needs root if SELinux blocks them | unverifiable | Untested; the AOSP sepolicy mirror returned 404 on every branch tried. Try it (GO3) |

## Refuted or unsupported parts of claims corrected into data.md

| ID | Gemini ID | The part left out | Verdict | Reason |
|---|---|---|---|---|
| GX20 | P-T1-09 / S-T1-07 (T1) | The quote "SKIN:391 SKINF:385 SKINB:387", and with it "differs 0.2–0.6 °C on CF devices" | refuted as cited | The cited gist (OswaldoMobreyAzur, an Exynos phone, Aug 2026) has no SIOP::, SKINF or SKIN: at offsets 0–370k. The A25 5G and scribd sources could not be opened (community.samsung.com DNS; scribd 403) |
| GX21 | P-T1-11, S-T1-13 (T1) | SKIN is heavily AP-weighted; SKIN = max(SKINF, SKINB) on the Fold 7 | unsupported | Our data fit a fast estimate but show no AP weight; the scribd line, if real, argues against one. SKIN = max(SKINF, SKINB) is seen only on other phones' logs (GD17); kept as a hypothesis (GO10) |
| GX22 | P-T1-02 (T1) | The XDA quote "[ro.gfx.driver.0]: [com.samsung.gamedriver.sm8750]" | unverifiable (claim itself true) | xdaforums.com blocked for T1 and not found by search. The SM8750 fact is carried with other sources (GD14) |
| GX23 | S-T1-02 (T1) | The Galaxy S24 test fixture as the source for the Fold 7's sensor types | unverifiable for T1 | chromium.googlesource.com: DNS failure for T1. T2 read the same fixture through another reader (GD38). The Fold 7 half comes from our dumps (GD8) |
| GX24 | S-T1-01, S-T1-06 (T1) | Issue dated 19 Nov; `sec_thermistor.ko`; build gist dated 2023-05-08; the A50s | corrected detail | The issue was opened 20 Nov 2026; the A71 builds it in; the gist is from 11 Sep 2020; the A50s is in no cited source |
| GX25 | P-intro (e) (T1) | SDHMS prints live SIOP:: values to unrooted logcat on this phone | unsupported | Verified only on Jan and Nov 2024 builds; none from One UI 8 or a Fold 7 (GO10) |
| GX26 | S-T2-01 / P-T2-08 (T2) | The arXiv paper is about the "Xiaomi Pad 8 Pro", dated 2026-10-16 | corrected detail | The sentence names no SoC; "Xiaomi Pad 8 Pro" is in no passage read; the paper was published 2026-07-06 |
| GX27 | P-T2-01 (T2) | SDHMS runs as "uid=1000" | not in source | Not in DroidDeck issue 64 |
| GX28 | S-T2-04 (T2) | The XDA post: "thermal@1.0-service holds the file open" | unverifiable | The post (90835450, a rooted custom ROM on an S20+) is blocked by robots.txt and was not on the pages read |
| GX29 | S-T2-07 (T2) | Thermal Guardian "v8.0.07 – Support OneUI 8.0" | unverifiable | The version text did not render on the Galaxy Store page |
| GX30 | P-T2-11 (T2) | LIGHT trips at 38.0 °C (0.767); cuts start "around 37.0 °C"; DroidDeck's "Thermal status stayed 0" supports a SKIN schedule | part refuted | LIGHT is 40.0 °C (0.833); no single start point (GD40); the DroidDeck quote is from the Tab S8 Ultra, where the clamp was explicitly not thermal |
| GX31 | S-T2-12 (T2) | The hotHysteresis rule is Samsung's; the S21 FE reply shows hysteresis | wrong source family | The code is Google Pixel's HAL; the S21 FE reply is a helper's summary on a phone with unknown thresholds |
| GX32 | P-T2-12 (T2) | `trip_sensor_thresholds_clr` is the clear point | misread code | It only switches virtual-sensor polling in Qualcomm's HAL; severity clears in `estimateSeverity()` |
| GX33 | S-T2-13 / P-T2-13 (T2) | Status is the maximum across all HAL sensors | wrong | AOSP counts only SKIN-type sensors (GD42) |
| GX34 | S-T2-14 / P-T2-14 (T2) | Status 3 held because another sensor stayed at 3 | refuted | Only SKIN counts, and every other sensor read status 0 in both lists (GD9) |
| GX35 | P-T3 intro (T3) | 48.5 + 43 ms ≈ 83 ms shows CPU–GPU serialization from synchronous query readbacks | wrong inference | The replay thread waits on its encoder thread; query calls cost under 1 ms; "host CPU" is the replay thread only (GD45–GD47) |
| GX36 | P-T3-06, P-T3-10 (T3) | AGI accepts `developerdriver.enable` instead of debuggable; it is the layer-loading key | wrong | AGI needs a debuggable app; the layer key is `injectLayers.enable` (GD49, GD53) |
| GX37 | P-T3-08 (T3) | GFXReconstruct works on any released app; RenderDoc "-gVS" feature list from the cited page | corrected detail | GFXReconstruct needs a debuggable app when the layer is loaded from outside; the feature list is general RenderDoc, "-gVS" is garbled |
| GX38 | P-T3-09 (T3) | "Cycle Active Window" is a rule for multi-surface apps | scope wrong | It was advice for a separate problem on a Mali phone |
| GX39 | P-T4-02, P-T4-04 (T4) | P_bat = I_mA × V_mV × 10⁻⁶ W | wrong for this phone | Units are µA; the formula gives watts 1,000 times too high (GD67) |
| GX40 | P-T4-02 (T4) | A Reddit Galaxy Watch quote | unverifiable | reddit refuses automated readers; it is a watch anyway |
| GX41 | P-T4-07 (T4) | Notebookcheck measured 17 W; 8 Gen 3 at 11 W; filmot transcript | corrected / unverifiable | The 17 W is Geekerwan's; current data give the 8 Gen 3 9.19 W; filmot.com returned a bot check (403) |
| GX42 | P-T4-10 (T4) | Bypass cuts the battery off; the YouTube quote | corrected / unverifiable | The driver holds battery current near zero, not at zero; youtube.com pages rate-limited (429), only the title read through oEmbed |
| GX43 | P-T4-C, second note (T4) | 4.6–7.0 W in games | no source | Other measured figures are carried instead (GD73) |
| GX44 | P-INTRO-b, P-T5-intro (T5) | The cooler sits "over the lower battery bay" and cools the chip "only laterally"; "pyrolytic" graphite | contradicted / unsupported | The chip sensor fell to 29.8 °C with top clocks (GD85); the position was not recorded; no teardown says "pyrolytic" |
| GX45 | P-T5-04 (T5) | "GSMArena summaries corroborate" the air gap; Smartprix's "split vapor chamber" | unverifiable | GSMArena's teardown news covers repairability only; gsmarena.com was blocked for T4. Smartprix alone claims a split vapor chamber |
| GX46 | P-T5-05 (T5) | The Panasonic "stripe, folding line" quote | unverifiable | Mouser PDF: bot check; Panasonic PDFs timed out twice. The figures are carried from another Panasonic copy (GD82) |
| GX47 | P-T5-06 (T5) | SoC time constant 30 s, R_th 2.0 °C/W, h 7.5–17.5 W/(m²·K) | not in source | The paper has none of these (GD89); our measured skin time constant is about 9 min (GD86) |
| GX48 | P-T5-07 (T5) | Wing heat capacity 91–102 J/K "matching the 3-minute trip"; "Bi_xy ~1–2"; 15–25 °C chip-to-cell drop | unsourced / unmeasured | The 850–950 J/(kg·K) figure has no source; SKIN is an estimate, not a wing temperature; the only paired reading was 13.7 K |
| GX49 | P-T5-08 (T5) | KryoZon's "electrical input rating" applies to the BR62; the BR62 pumps 5–10 W at a 45–55 °C hot side; eBay listing | wrong product / unsourced / unreachable | The KryoZon row is about its own K12; the 5–10 W and hot side are estimates; eBay returned 403 |
| GX50 | P-T5-09, P-T5-10 (T5) | A 0.10 mm gap cuts conductance "more than half"; andro-news shows internal condensation | understated / no measurement | It cuts it by about 75 %; andro-news is a blog with no measurement; Android Police's case was water outside, between cooler and phone |
| GX51 | P-INTRO-swap-1, -3, P-T6-intro-c (T6) | Swap is empty after a restart because /data/per_boot is re-keyed; boot-time compaction put 4.7 GiB in swap | wrong reason / unshown | zram is RAM; nothing ties the 4.7 GiB to compaction, and memory pressure was present too (GD90, GD95) |
| GX52 | P-T6-01 (T6) | Ariadne's 1.7–3.9 ratios are what zram gets; "zpool data movement" | corrected detail | They are chunk-size runs, not page-by-page zram; the phrase is not the paper's |
| GX53 | P-T6-03, P-T6-07 (T6) | RAM Plus "paired on modern One UI kernels with zRAM Writeback/LRU"; the Reddit guide "verifies" the split | wrong device / unreachable | The Apollo source is a custom kernel for 2018 Exynos phones; reddit blocked by robots.txt |
| GX54 | P-T6-06 (T6) | One UI 8 adds 12 GB besides Off, 2, 4 and 8 GB | corrected detail | The leak was a Z Flip 6 build; Gemini dropped the 6 GB option |
| GX55 | P-T7-intro (a) (T7) | Phone benchmarks suffer severe variance unless the room is held to ±0.2 °C | no source | Only one study (a development board) held ±0.2 °C; MLPerf asks for 20–25 °C |
| GX56 | P-T7-01 (T7) | UL's guide covers Wild Life Extreme and one-minute loops; the stability warning is UL's | not in source | The guide mentions neither; the warning is KryoZon's (a cooler seller) |
| GX57 | P-T7-05 (T7) | "Within ~15 % when busy ≥ 95 %" | not in source | No 95 % busy gate in the document; its own figures vary 10–20 % |
| GX58 | P-T7-06 (T7) | Kalibera and Jones exponentiate mean log ratios | not their method | They use Fieller's theorem or a bootstrap on the ratio of means (GD111) |
| GX59 | P-T7-B note, P-T7-C (T7) | Noise is "typically 1.0–2.0 %"; six 60 s windows "measure your exact Fold 7 CV in 15 minutes" | no source / wrong | Within-run spread is 0.1–8 % by thermal state (GD115); windows of one session do not measure run-to-run noise |
| GX60 | Ten Claims list (T7) | The PDF's "ten claims we are least sure of" | not checked separately | Each is covered in its topic's rows above or in data.md |

## Unusable tests

| ID | Test | Verdict | Reason |
|---|---|---|---|
| GX61 | T7 B3: ten bare-phone runs gated on SKIN ≤ 25.0 °C, BAT ≤ 24.0, SUBBAT ≤ 24.0, using 2 min of cooler plus 5 min rest | not usable as written | 25 °C skin is headroom 0.33; our rested phone read 29.1–29.9 °C (0.47–0.50). Chilling the battery with the cooler makes a misleading gate. Use the gate in GO14 |
| GX62 | T4: the kit's `bench.py` power columns | not usable on this phone as written | Reads a denied sysfs file; `power_watts` misreads small µA values. Fix listed in GO6 |
| GX63 | T3 B3c and C: a 2 s Snapdragon Profiler trace (Rendering Stages, % Time Compute, % Stalled on System Memory) | unverifiable | No Qualcomm page could be opened; older FAQ text says Vulkan metrics need root. Try it if convenient; do not plan on it |
| GX64 | T3 B1 as written: a "Profileable Release" build with `developerdriver.enable` | usable only without that key | Leave the key out: it could swap the driver away from the system's 512.800.39. The app is already debuggable (GD55) |
| GX65 | T1 S1 T3 as written: query headroom (0) and (10) every 15 s; "NaN when called more often than every 10 s" | rate claim wrong; interval defeats the test | NaN comes only when called much faster than once a second; after 10 s without a call the service forgets its samples, so a 15 s poll never forecasts. The corrected form is GO8 |
| GX66 | T2 PDF B1 premise: compare each sensor's status to find which one holds status 3 | premise wrong | Only SKIN sets status; replaced by GO7 |

## Held back (a checker's estimate that rests on an unsourced value)

| ID | Source | What | Why not in data.md |
|---|---|---|---|
| GX67 | T5 new (time constant) | With 90–105 J/K, the 9.2 min time constant implies 0.16–0.19 W/K to the room, about 4–4.6 W passive loss at 45 °C | The heat capacity rests on Gemini's unsourced 850–950 J/(kg·K) (GX48). The time constant itself is carried (GD86) |
| GX68 | T2 test B3 premise | Shell-readable GPU nodes on a Galaxy S26 (`clock_mhz`, `max_clock_mhz`, `temp`, `thermal_pwrlevel`, `gpu_clock_stats`) | Seen only in the guide behind the refuted GX1 and for a different phone; `max_clock_mhz` is tried on the Fold 7 in GO9 |
