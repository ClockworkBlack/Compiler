# Audit of the pending research

Written by `python3 kit/f7.py chain prep` (or `chain audit`); do not edit by hand. It runs with no AI: fixed checks on every staged line in `chain-inbox/` before any is folded into `chain/`. A line that passes is well formed, not proven true: folding in still means reading it at its source.

- Staged lines: 260; pass: 260; fail: 0.
- Lines that touch an existing chain line (compare them first): 11.
- Checks: a unique ID in the inbox's form; a label on every data line; every relative link opens; every chain ID named exists; no time zone, local clock time, e-mail address, home path or serial.

## Touches the chain

| ID | Where | Notes |
|---|---|---|
| MD1 | `chain-inbox/2026-12-04-merged-branches/README.md:11` | touches B8.2, D16.34, D8.46: compare before folding in |
| MD2 | `chain-inbox/2026-12-04-merged-branches/README.md:12` | touches C8.6: compare before folding in |
| MD10 | `chain-inbox/2026-12-04-merged-branches/README.md:20` | touches C11.5: compare before folding in |
| MD11 | `chain-inbox/2026-12-04-merged-branches/README.md:21` | touches D5.5, D7.2: compare before folding in |
| MD12 | `chain-inbox/2026-12-04-merged-branches/README.md:22` | touches C7.6: compare before folding in |
| HAD1 | `chain-inbox/2026-12-04-queue-12-fold7-heat-fix-link5/README.md:13` | possible local clock time; touches D5.11: compare before folding in |
| HAD2 | `chain-inbox/2026-12-04-queue-12-fold7-heat-fix-link5/README.md:14` | touches D5.11: compare before folding in |
| HAD5 | `chain-inbox/2026-12-04-queue-12-fold7-heat-fix-link5/README.md:17` | touches D5.11: compare before folding in |
| HAD7 | `chain-inbox/2026-12-04-queue-12-fold7-heat-fix-link5/README.md:19` | touches D5.7: compare before folding in |
| HAD8 | `chain-inbox/2026-12-04-queue-12-fold7-heat-fix-link5/README.md:20` | touches D5.21: compare before folding in |
| HAD12 | `chain-inbox/2026-12-04-queue-12-fold7-heat-fix-link5/README.md:24` | possible local clock time; touches D5.25: compare before folding in |

## The judge's verdicts (AI, beside the checks above)

A language model graded 233 staged data lines on four questions (label, one fact, faithful to its source, against the chain), in runs where it first passed its golden set ([judge/REPORT.md](judge/REPORT.md)). 103 pass on all four; the 130 below have a fail or a 'cannot tell'. A verdict is advice for the owner's reading, not a check that blocks.

| ID | Where | Label | One fact | Faithful | Chain | Why (fails first) |
|---|---|---|---|---|---|---|
| RD1 | `chain-inbox/2026-12-04-fold7-runs/data.md:11` | cannot tell | fail | fail | fail | one fact: It combines skin thresholds, headroom thresholds, severity mappings, and a formula as separate claims.; faithful: The headroom values are rounded differently from the excerpt’s figures.; chain: The newer record says the light, moderate, and critical thresholds remain unread.; label: The excerpt lists HAL thresholds but does not identify the device or how the figures were obtained. |
| RD4 | `chain-inbox/2026-12-04-fold7-runs/data.md:14` | cannot tell | fail | cannot tell | cannot tell | one fact: It combines kernel, page-size, permission, game-mode, and library-presence findings.; label: No source excerpt identifies the device or origin of these figures.; faithful: No source excerpt is available to verify the claims.; chain: Candidates mention related GPU readings, but for another date or device. |
| RD5 | `chain-inbox/2026-12-04-fold7-runs/data.md:15` | cannot tell | fail | cannot tell | pass | one fact: It combines several memory quantities, a derived swap amount, and a permission result.; label: The excerpt contains memory readings but does not identify the device or how they were obtained.; faithful: The excerpt omits the claimed `/proc/swaps` permission result. |
| RD6 | `chain-inbox/2026-12-04-fold7-runs/data.md:16` | cannot tell | fail | cannot tell | pass | one fact: It combines an access error, a current reading, and several other battery measurements.; label: The excerpt gives battery readings but does not identify whose device they came from.; faithful: The current reading is present, but the excerpt is silent about the permission error. |
| RD7 | `chain-inbox/2026-12-04-fold7-runs/data.md:17` | pass | pass | pass | fail | chain: C5.12 says a restart empties swap, contradicting the recorded 4,706 MiB. |
| RD9 | `chain-inbox/2026-12-04-fold7-runs/data.md:24` | pass | pass | fail | cannot tell | faithful: The excerpt records an 832 MHz cap at headroom 0.78, outside the stated 900–967 MHz range.; chain: The related GPU-cap candidate is from a different run, date, and thermal condition. |
| RD11 | `chain-inbox/2026-12-04-fold7-runs/data.md:31` | pass | fail | cannot tell | cannot tell | one fact: It combines warm-up counts and times with a separate claim about missing log lines.; faithful: The excerpts show both prewarm times but do not establish whether the specified lines are absent from either full log.; chain: The conflicting unfinished-warm-up candidate refers to earlier dates, so it does not settle these runs. |
| RD12 | `chain-inbox/2026-12-04-fold7-runs/data.md:32` | pass | fail | fail | cannot tell | one fact: It combines current, voltage, power, temperature, and charger state.; faithful: The excerpt does not identify the charger as the owner's wall charger.; chain: A candidate reports a battery temperature on another phone during charging. |
| RD14 | `chain-inbox/2026-12-04-fold7-runs/data.md:34` | pass | fail | pass | cannot tell | one fact: It combines cooling, room temperature, current draw, and power.; chain: A candidate gives a charging temperature on another phone, not a comparable post-unplug reading. |
| RD16 | `chain-inbox/2026-12-04-fold7-runs/data.md:36` | pass | fail | pass | cannot tell | one fact: It combines separate skin, headroom, battery, and room measurements.; chain: Candidates touch headroom or battery readings under different dates or conditions. |
| RD20 | `chain-inbox/2026-12-04-fold7-runs/data.md:45` | cannot tell | fail | fail | cannot tell | one fact: It combines status, headroom, GPU cap, and CPU cap claims.; faithful: The excerpt records a 1,100 MHz GPU cap, exceeding the claimed 1,050 MHz maximum.; label: The excerpt identifies a run log but not whose device produced it.; chain: Candidates discuss CPU or GPU caps from other dates or conditions. |
| RD21 | `chain-inbox/2026-12-04-fold7-runs/data.md:46` | cannot tell | fail | cannot tell | cannot tell | one fact: FPS, GPU time, and host CPU time are separate quantities that could each stand as a line.; label: The excerpt shows run-log readings but does not identify the device or tie them to the owner's phone.; faithful: The excerpt does not identify Link's house or substantiate the stated median.; chain: The closest house comparison is on another device, so it neither confirms nor contradicts thi |
| RD22 | `chain-inbox/2026-12-04-fold7-runs/data.md:47` | cannot tell | fail | fail | pass | one fact: FPS, draw count, GPU time, and host CPU time are separate quantities that could each stand as a line.; faithful: The excerpt gives 76.0 ms at 660 MHz, not 734 MHz; it also does not identify the porch setting.; label: The excerpt shows run-log readings but does not identify the device or tie them to the owner's phone. |
| RD23 | `chain-inbox/2026-12-04-fold7-runs/data.md:48` | cannot tell | fail | cannot tell | pass | one fact: The play-window state and title-screen state are two separate findings.; label: The excerpt shows run-log readings but does not identify the device or tie them to the owner's phone.; faithful: The excerpt shows 100% readings but does not identify a title-screen reading. |
| RD24 | `chain-inbox/2026-12-04-fold7-runs/data.md:49` | cannot tell | fail | cannot tell | cannot tell | one fact: Available memory, game memory in swap, and total swap use are separate findings.; label: The excerpt identifies a Banana Native test log but does not say whose device produced it.; faithful: The excerpt does not contain the stated 1,090 MiB, 5,190 MiB, or 6,878 MiB figures.; chain: Candidates report swap and memory readings from other dates or sessions, not these conditions. |
| RD25 | `chain-inbox/2026-12-04-fold7-runs/data.md:50` | pass | fail | pass | pass | one fact: Thermal status, skin temperature, AP temperature, and battery temperature are separate findings. |
| RD29 | `chain-inbox/2026-12-04-fold7-runs/data.md:59` | cannot tell | pass | fail | cannot tell | faithful: The excerpt supports the overlay values, but not the first-line timing or roughly 20-minute post-charge rest.; label: The excerpt shows a runtime log reading but does not identify whose device produced it.; chain: Candidates discuss headroom in other sessions or settings, so they neither confirm nor contradict this reading. |
| RD30 | `chain-inbox/2026-12-04-fold7-runs/data.md:60` | pass | fail | fail | pass | one fact: Cooler reseating and apartment airflow are separate findings that could each stand alone.; faithful: The excerpt does not establish that the cooler slid before every listed reseating. |
| RD31 | `chain-inbox/2026-12-04-fold7-runs/data.md:61` | cannot tell | fail | fail | pass | one fact: It joins multiple independent findings: status, headroom, clocks, frame rate and frame times.; faithful: The excerpt includes an 832 MHz cap and host CPU readings above 33 ms in this interval.; label: The excerpt shows run-log readings but does not identify the device as the owner's Fold 7. |
| RD32 | `chain-inbox/2026-12-04-fold7-runs/data.md:62` | cannot tell | fail | pass | pass | one fact: It combines the status timeline with several independent performance measurements.; label: The excerpt shows run-log readings but does not identify the device as the owner's Fold 7. |
| RD34 | `chain-inbox/2026-12-04-fold7-runs/data.md:64` | pass | fail | fail | cannot tell | one fact: It combines thermal status, several temperatures and the glass condition.; faithful: The glass being dry is recorded at 03:43, not at the 03:42 dump.; chain: Candidates touch skin temperature or thermal status under different dates or conditions. |
| RD37 | `chain-inbox/2026-12-04-fold7-runs/data.md:67` | pass | fail | cannot tell | cannot tell | one fact: It combines GPU floor, available memory, game swap, and total swap as separate findings.; faithful: The excerpt supports the GPU floor, but does not show the memory or swap figures.; chain: The candidates' memory and swap figures concern other dated sessions. |
| RD38 | `chain-inbox/2026-12-04-fold7-runs/data.md:73` | cannot tell | fail | cannot tell | cannot tell | one fact: It combines start conditions, a notice and launch timing, and a later background closure.; label: No source text identifies where these observations came from.; faithful: No source text was available to verify the claims.; chain: Candidates discuss other starts or sessions, not this 16:24 run. |
| RD39 | `chain-inbox/2026-12-04-fold7-runs/data.md:74` | cannot tell | fail | cannot tell | pass | one fact: It combines install-time permission grants with the separate finding about runtime grants.; label: No source text identifies where the permission findings came from.; faithful: No source text was available to verify the permissions. |
| RD40 | `chain-inbox/2026-12-04-fold7-runs/data.md:75` | cannot tell | fail | cannot tell | pass | one fact: It combines operating modes, button functions, a charger requirement, and mounting instructions.; label: No source text is available to establish that these are the maker's claims.; faithful: No source text was available to verify the manual's details. |
| RD41 | `chain-inbox/2026-12-04-fold7-runs/data.md:76` | cannot tell | fail | cannot tell | pass | one fact: It joins the debugging shutdown, duplicate listing, and kit refusal as separate findings.; label: No source excerpt identifies where these observations came from.; faithful: No source text is available to verify the claims. |
| RD42 | `chain-inbox/2026-12-04-fold7-runs/data.md:77` | cannot tell | fail | cannot tell | pass | one fact: It makes separate claims about Share log and reading older logs with adb.; label: No source excerpt identifies where these claims came from.; faithful: No source text is available to verify the claims. |
| RD43 | `chain-inbox/2026-12-04-fold7-runs/data.md:78` | pass | fail | cannot tell | pass | one fact: It lists several distinct missing measurements.; faithful: No source text is available to verify the missing-data statement. |
| MD1 | `chain-inbox/2026-12-04-merged-branches/README.md:11` | pass | pass | cannot tell | fail | chain: C16.9 says no patch had run on the phone, contrary to this reported run.; faithful: The excerpt supports the timeout but does not mention the proposed reasons for it. |
| MD2 | `chain-inbox/2026-12-04-merged-branches/README.md:12` | cannot tell | fail | cannot tell | fail | one fact: It combines the client update and running state with the web-helper failure and launch outcome.; chain: Candidates say route C is still next or its outcome is unknown, contrary to this completed run.; label: The excerpt identifies a Fold 7 run on 2 December, not the claimed 3 December route C run.; faithful: The excerpt does not contain the claimed 3 December update or web-helper result. |
| MD4 | `chain-inbox/2026-12-04-merged-branches/README.md:14` | pass | fail | pass | pass | one fact: It combines the limit, access refusals, page-size compatibility, map-line count, and percentage effect. |
| MD5 | `chain-inbox/2026-12-04-merged-branches/README.md:15` | cannot tell | fail | cannot tell | cannot tell | one fact: It combines arena blocks, refusals, maps saved, total maps, and guest-memory share.; label: The excerpt discusses Fold 7 readings but does not tie these claimed figures to that phone.; faithful: The excerpt does not contain the claimed 23:30 test figures.; chain: A candidate discusses arena map outcomes, but its conditions do not establish whether they agree. |
| MD6 | `chain-inbox/2026-12-04-merged-branches/README.md:16` | pass | fail | cannot tell | pass | one fact: It combines pipeline block rates, a map count, and an unresolved ownership finding.; faithful: The excerpt supports the block rates and open ownership, but does not give 3,613 at 95 seconds. |
| MD7 | `chain-inbox/2026-12-04-merged-branches/README.md:17` | cannot tell | fail | cannot tell | pass | one fact: It combines two command functions with the separate state that the probe has not run.; label: No source text is available to establish whether these commands are documented.; faithful: No source excerpt is available to verify the command descriptions. |
| MD9 | `chain-inbox/2026-12-04-merged-branches/README.md:19` | pass | fail | pass | pass | one fact: It combines pool coverage and commit behavior with separate activation requirements. |
| MD10 | `chain-inbox/2026-12-04-merged-branches/README.md:20` | pass | fail | cannot tell | fail | one fact: It combines separate questions about adb access, Perfetto event availability, and energy reporting.; chain: C11.5 says shell GPU-clock access is refused, contradicting the line's claim that it was untested.; faithful: The excerpt supports the untested cap access, but cuts off before covering all listed gaps. |
| MD11 | `chain-inbox/2026-12-04-merged-branches/README.md:21` | pass | fail | pass | pass | one fact: It combines the frame-time lead with a separate claim about 13 unapplied edits. |
| MD12 | `chain-inbox/2026-12-04-merged-branches/README.md:22` | pass | fail | pass | pass | one fact: It combines separate recommendations about floor testing, comparison outputs, and run counts. |
| SAD2 | `chain-inbox/2026-12-04-queue-12-fold7-heat-fix-link5-2/README.md:10` | fail | pass | pass | pass | label: The full-clock figures are scaled estimates, so they are inferred rather than measured. |
| HAD3 | `chain-inbox/2026-12-04-queue-12-fold7-heat-fix-link5/README.md:15` | pass | pass | fail | pass | faithful: The excerpt identifies a movie but does not establish that it was the opening movie. |
| HAD12 | `chain-inbox/2026-12-04-queue-12-fold7-heat-fix-link5/README.md:24` | pass | fail | pass | pass | one fact: It lists several independent missing measurements that could each stand alone. |
| SBD2 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:10` | pass | fail | pass | pass | one fact: The Mako, PyYAML, and packaging requirements could each stand alone. |
| SBD93 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:101` | pass | fail | pass | pass | one fact: The YY.N scope and wildcard or Cc scope are distinct claims that could stand alone. |
| SBD94 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:102` | pass | fail | pass | pass | one fact: The line combines multiple independent acceptance criteria. |
| SBD95 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:103` | pass | fail | pass | pass | one fact: The build condition and subdirectory ordering are separate claims. |
| SBD101 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:109` | pass | fail | pass | pass | one fact: It combines driver selection and their LLVM/compiler requirements as separate claims. |
| SBD3 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:11` | pass | fail | pass | pass | one fact: The dependency list and the LLVM and CL compiler exclusions are distinct findings. |
| SBD106 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:114` | pass | fail | pass | pass | one fact: It combines warning settings with a separate claim about which compilers CI uses. |
| SBD110 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:118` | pass | fail | pass | cannot tell | one fact: It combines separate claims about Adreno 830 coverage and KGSL coverage.; chain: A candidate mentions a different recipe tested on Adreno 830, not whether the A750 job covers it. |
| SBD111 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:119` | pass | fail | pass | pass | one fact: It combines two independently reportable claims: Fixes nomination and Backport-to handling. |
| SBD4 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:12` | pass | fail | pass | pass | one fact: Build type, language standards, assertion state, and MESA_DEBUG are separate findings. |
| SBD112 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:120` | pass | fail | pass | pass | one fact: It combines build refusal with separate guidance about bug reports. |
| SBD116 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:124` | pass | fail | pass | pass | one fact: It combines the options rework and the new form of the generator option. |
| SBD5 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:13` | pass | fail | pass | pass | one fact: The different generated artifact types could each stand as separate findings. |
| SBD6 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:14` | pass | fail | pass | pass | one fact: It combines two independent claims: CI file inclusion and the merge pipeline. |
| SBD16 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:24` | pass | fail | pass | pass | one fact: It combines the directory contents with a separate claim about the header version. |
| SBD22 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:30` | pass | fail | pass | pass | one fact: It combines two separately stateable claims: the build wraps Meson and is not the NDK route. |
| SBD23 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:31` | pass | fail | fail | pass | one fact: It combines multiple separately stateable descriptions of scripts and their functions.; faithful: The excerpt names pick-ui.sh but does not identify it as a release-selection script. |
| SBD26 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:34` | pass | fail | pass | pass | one fact: It lists several distinct kinds of documentation that could each stand as separate claims. |
| SBD28 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:36` | pass | fail | pass | pass | one fact: It combines the directory order with a separate claim about generated-header dependencies. |
| SBD29 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:37` | pass | fail | pass | pass | one fact: It combines inclusion conditions for several distinct subdirectories and tools. |
| SBD30 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:38` | pass | fail | pass | pass | one fact: It combines register locations with the separate claim about generation-specific XML files. |
| SBD31 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:39` | pass | fail | pass | pass | one fact: It combines distinct directory contents that could each stand as separate claims. |
| SBD32 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:40` | pass | fail | pass | pass | one fact: It combines the instruction-set description with separate encoder and disassembler contents. |
| SBD33 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:41` | pass | fail | pass | pass | one fact: It combines multiple compiler functions that could stand as separate claims. |
| SBD34 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:42` | pass | fail | pass | pass | one fact: It makes separate claims about the disassembler and Turnip usage. |
| SBD35 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:43` | pass | fail | pass | pass | one fact: It combines several directory contents with a separate claim about Turnip usage. |
| SBD36 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:44` | pass | fail | pass | pass | one fact: It makes separate claims about Gallium's DRM layer and Turnip's kernel backends. |
| SBD37 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:45` | pass | fail | pass | pass | one fact: It separately claims the directory has counter tables and provides the fdperf tool. |
| SBD42 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:50` | pass | fail | pass | pass | one fact: It combines the Meson minimum version with separate build-type defaults. |
| SBD50 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:58` | pass | fail | pass | pass | one fact: It combines the default list with separate consequences when msm is absent. |
| SBD51 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:59` | pass | fail | pass | pass | one fact: It combines the default platform selection with a separate Android compatibility constraint. |
| SBD52 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:60` | pass | fail | pass | pass | one fact: It combines address-sanitizer behavior with separate thread-sanitizer behavior. |
| SBD53 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:61` | pass | fail | pass | pass | one fact: It combines default enablement, compression requirements, and a Windows restriction. |
| SBD57 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:65` | pass | fail | pass | pass | one fact: It combines which generation tables are generated with how they are layered. |
| SBD58 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:66` | pass | fail | pass | pass | one fact: It joins several independently describable generated code categories in one claim. |
| SBD59 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:67` | pass | fail | pass | pass | one fact: It combines the manifest API version with development-manifest environment setup. |
| SBD60 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:68` | pass | fail | pass | pass | one fact: It combines register-header generation and pack-structure-header generation. |
| SBD65 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:73` | pass | fail | pass | pass | one fact: It combines job execution behavior with the separate claim that manual jobs are not created. |
| SBD66 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:74` | pass | fail | pass | pass | one fact: It combines separate pre-merge and fork-push job behaviors. |
| SBD75 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:83` | pass | fail | pass | pass | one fact: It combines the input's pin with a separate claim about when hardware jobs run. |
| SBD77 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:85` | pass | fail | pass | pass | one fact: It combines the parallel-job count and merge-blocking status, which could be separate claims. |
| SBD78 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:86` | pass | fail | pass | pass | one fact: It combines two independently stated configuration facts: timeout and concurrency. |
| SBD80 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:88` | pass | fail | pass | pass | one fact: It combines the parallel setting and DEQP_FRACTION, which could be separate claims. |
| SBD1 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:9` | pass | fail | pass | pass | one fact: Meson and Python are separate requirements that could each stand alone. |
| SBD84 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:92` | pass | fail | pass | pass | one fact: It combines separate claims about A8xx GPUs and KGSL. |
| SBD88 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:96` | pass | pass | fail | fail | faithful: The excerpt says 3 February is rc4 or the 27.0.0 final, not definitively a candidate.; chain: D12.13 records the 27.0.0 final around 3 February, rather than confirming an rc4 then. |
| SBD89 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:97` | pass | fail | pass | pass | one fact: It combines release cadence, branch timing, and candidate count, each independently stateable. |
| SBD91 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:99` | pass | fail | pass | pass | one fact: Who pushes and how picks are staged are separate claims that could each stand alone. |
| PD7 | `chain-inbox/pool/README.md:13` | pass | pass | fail | pass | faithful: The excerpt identifies slickdaddyy as the owner, not gamehublite. |
| PD13 | `chain-inbox/pool/README.md:19` | pass | pass | fail | pass | faithful: The excerpt confirms archiving but does not establish read-only access or that no releases or fixes will come. |
| PD14 | `chain-inbox/pool/README.md:20` | pass | pass | fail | pass | faithful: The excerpt confirms archiving but does not establish read-only access or that no releases or fixes will come. |
| PD17 | `chain-inbox/pool/README.md:23` | pass | fail | fail | pass | one fact: It combines the repository’s 404 status with a separate citation count.; faithful: The excerpt reports 404 for the API endpoint, not the GitHub page URL in the line. |
| PD18 | `chain-inbox/pool/README.md:24` | pass | fail | cannot tell | pass | one fact: It combines repository disappearance, HTTP status, and research citation count.; faithful: The 404 matches, but the citation count and date are absent. |
| PD19 | `chain-inbox/pool/README.md:25` | pass | fail | cannot tell | pass | one fact: It combines repository disappearance, HTTP status, and research citation count.; faithful: The 404 matches, but the citation count and date are absent. |
| PD20 | `chain-inbox/pool/README.md:26` | pass | fail | cannot tell | pass | one fact: It combines repository disappearance, HTTP status, and research citation count.; faithful: The 404 matches, but the citation count and date are absent. |
| PD21 | `chain-inbox/pool/README.md:27` | pass | fail | cannot tell | pass | one fact: It combines repository disappearance, HTTP status, and research citation count.; faithful: The 404 matches, but the citation count and date are absent. |
| PD22 | `chain-inbox/pool/README.md:28` | pass | fail | cannot tell | pass | one fact: It combines repository disappearance, HTTP status, and research citation count.; faithful: The 404 matches, but the citation count and date are absent. |
| PD29 | `chain-inbox/pool/README.md:35` | pass | pass | cannot tell | fail | chain: Candidate D16.2 gives 2 December, while the line and source give 3 December.; faithful: The excerpt confirms v1.4.2-prerelease and 3 December, but not the comparative count. |
| PD30 | `chain-inbox/pool/README.md:36` | pass | fail | cannot tell | pass | one fact: It reports a count and five separate release tags and dates.; faithful: The excerpt confirms only the 3 December release, not the other four releases. |
| RD2 | `chain-inbox/2026-12-04-fold7-runs/data.md:12` | cannot tell | pass | pass | pass | label: The excerpt lists HAL thresholds but does not identify the device or how the figures were obtained. |
| RD3 | `chain-inbox/2026-12-04-fold7-runs/data.md:13` | cannot tell | pass | cannot tell | pass | label: The excerpt gives readings but does not identify the device or how they were obtained.; faithful: The excerpt gives both readings but does not identify either as current or cached. |
| RD8 | `chain-inbox/2026-12-04-fold7-runs/data.md:23` | pass | pass | cannot tell | cannot tell | faithful: The excerpt supports some caps, but does not show the stated 0.73-and-under condition.; chain: Candidates discuss CPU caps at different headroom readings or on another date. |
| RD15 | `chain-inbox/2026-12-04-fold7-runs/data.md:35` | pass | pass | pass | cannot tell | chain: Candidates report similar readings on other dates or under different conditions. |
| RD17 | `chain-inbox/2026-12-04-fold7-runs/data.md:37` | pass | pass | pass | cannot tell | chain: A candidate discusses title-screen heat on a different date. |
| RD18 | `chain-inbox/2026-12-04-fold7-runs/data.md:43` | pass | pass | cannot tell | cannot tell | faithful: The excerpt does not show the claimed 01:43:23 reading.; chain: A candidate gives a related start headroom reading from another date. |
| RD19 | `chain-inbox/2026-12-04-fold7-runs/data.md:44` | cannot tell | pass | pass | cannot tell | label: The excerpt identifies a run log but not whose device produced it.; chain: Candidates mention status readings from different dates or session conditions. |
| RD33 | `chain-inbox/2026-12-04-fold7-runs/data.md:63` | pass | pass | cannot tell | cannot tell | faithful: The excerpt shows 19 °C in a log line but does not establish the full 18–20 °C range.; chain: Candidates mention battery temperatures under different dates or conditions. |
| RD35 | `chain-inbox/2026-12-04-fold7-runs/data.md:65` | pass | pass | pass | cannot tell | chain: Candidates touch these quantities under different dates or conditions. |
| RD36 | `chain-inbox/2026-12-04-fold7-runs/data.md:66` | pass | pass | cannot tell | pass | faithful: The excerpt shows 51%, but not 24% at 03:41 or the stated interval. |
| MD8 | `chain-inbox/2026-12-04-merged-branches/README.md:18` | pass | pass | cannot tell | pass | faithful: The excerpt describes the firmware-listing source but does not show this build or its regions. |
| SAD4 | `chain-inbox/2026-12-04-queue-12-fold7-heat-fix-link5-2/README.md:12` | cannot tell | pass | pass | pass | label: The excerpt gives the temperature range but does not identify its source or how it was obtained. |
| HAD2 | `chain-inbox/2026-12-04-queue-12-fold7-heat-fix-link5/README.md:14` | cannot tell | pass | pass | pass | label: The log reports measurements but does not identify whose device produced them. |
| HAD5 | `chain-inbox/2026-12-04-queue-12-fold7-heat-fix-link5/README.md:17` | pass | pass | pass | cannot tell | chain: A candidate gives a different reading later in the same session. |
| HAD6 | `chain-inbox/2026-12-04-queue-12-fold7-heat-fix-link5/README.md:18` | pass | pass | cannot tell | pass | faithful: The excerpt contains the memory figures but not the claimed elapsed time. |
| HAD7 | `chain-inbox/2026-12-04-queue-12-fold7-heat-fix-link5/README.md:19` | pass | pass | cannot tell | pass | faithful: The excerpt reports the swapchain values but does not establish the unfold or session context. |
| HAD8 | `chain-inbox/2026-12-04-queue-12-fold7-heat-fix-link5/README.md:20` | pass | pass | cannot tell | pass | faithful: The table contains the figures but does not identify them as boot screens, movie, or menus. |
| HAD11 | `chain-inbox/2026-12-04-queue-12-fold7-heat-fix-link5/README.md:23` | pass | pass | pass | cannot tell | chain: Other candidates discuss scaled GPU costs, but their matching scenes and conditions are unclear. |
| SBD115 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:123` | pass | pass | cannot tell | pass | faithful: The excerpt ends at an open shell fence, so later content is unknown. |
| SBD49 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:57` | pass | pass | pass | cannot tell | chain: A candidate discusses GLES on another device, not this build setting. |
| PD15 | `chain-inbox/pool/README.md:21` | pass | pass | cannot tell | pass | faithful: No source text is available to verify the listing. |
| PD16 | `chain-inbox/pool/README.md:22` | pass | pass | cannot tell | pass | faithful: No source text is available to verify the listing. |
| PD23 | `chain-inbox/pool/README.md:29` | pass | pass | cannot tell | pass | faithful: The excerpt identifies the new repository but does not establish that the old URL moved there. |
| PD24 | `chain-inbox/pool/README.md:30` | pass | pass | cannot tell | pass | faithful: The excerpt identifies the new repository but does not establish that the old URL moved there. |
| PD25 | `chain-inbox/pool/README.md:31` | pass | pass | cannot tell | pass | faithful: The excerpt identifies the new repository but does not establish that the old URL moved there. |
| PD26 | `chain-inbox/pool/README.md:32` | pass | pass | cannot tell | pass | faithful: The excerpt identifies the new repository but does not establish that the old URL moved there. |
| PD27 | `chain-inbox/pool/README.md:33` | pass | pass | cannot tell | pass | faithful: The excerpt identifies the new repository but does not establish that the old URL moved there. |
| PD28 | `chain-inbox/pool/README.md:34` | pass | pass | cannot tell | pass | faithful: The excerpt confirms FEX-2611.1 and 11 November, but not the comparative count. |
| PD1 | `chain-inbox/pool/README.md:7` | pass | pass | cannot tell | pass | faithful: The excerpt confirms archived status but does not state that releases or fixes will cease. |
| PD2 | `chain-inbox/pool/README.md:8` | pass | pass | cannot tell | pass | faithful: The excerpt confirms archived status but does not state that releases or fixes will cease. |

## Local clock times (allowed alone; never beside a public CI time)

RD4 (`chain-inbox/2026-12-04-fold7-runs/data.md:14`), RD6 (`chain-inbox/2026-12-04-fold7-runs/data.md:16`), RD38 (`chain-inbox/2026-12-04-fold7-runs/data.md:73`), HAD1 (`chain-inbox/2026-12-04-queue-12-fold7-heat-fix-link5/README.md:13`), HAD12 (`chain-inbox/2026-12-04-queue-12-fold7-heat-fix-link5/README.md:24`)

## The queue (sections no chain line cites yet)

| Folder | Ready | Needs a label | Nothing |
|---|---|---|---|
| research | 8 | 123 | 21 |
| kit/wine | 0 | 3 | 0 |
| kit/gamenative | 0 | 3 | 0 |
| kit/manifests | 0 | 0 | 0 |
| research/pool | 1 | 5 | 0 |
| expert | 10 | 29 | 2 |
| research/12-fold7-heat-fix | 2 | 128 | 16 |
| research/13-banana-native | 9 | 15 | 8 |
| research/13-fold7-firmware-and-android | 10 | 8 | 3 |
| research/13-measurement-gaps | 9 | 56 | 10 |
| research/13-wine-proton | 9 | 6 | 3 |
| research/adreno-830 | 39 | 179 | 54 |
| research/fps | 99 | 207 | 42 |
| research/gamenative | 25 | 9 | 2 |
| research/memory-maps | 25 | 9 | 3 |
| research/objects | 1 | 68 | 9 |
| research/turnip-adreno830 | 16 | 12 | 2 |
| research/upstream-dxvk | 128 | 22 | 8 |
| research/vulkan | 80 | 9 | 2 |
| expert/dolphin | 255 | 0 | 12 |
| expert/dxvk | 269 | 0 | 11 |
| expert/fex | 247 | 0 | 8 |
| expert/mesa | 294 | 0 | 2 |
| chain-inbox/2026-12-04-fold7-runs | 6 | 5 | 2 |
| chain-inbox/2026-12-04-merged-branches | 1 | 1 | 0 |
| chain-inbox/2026-12-04-queue-12-fold7-heat-fix-link5 | 1 | 1 | 0 |
| chain-inbox/2026-12-04-queue-12-fold7-heat-fix-link5-2 | 1 | 1 | 0 |
| chain-inbox/2026-12-04-queue-mesa-link12 | 1 | 1 | 0 |
| chain-inbox/pool | 0 | 0 | 0 |
| all | 1546 | 900 | 220 |
