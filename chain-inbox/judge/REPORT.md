# The judge: what it found

Written by `kit/judge/run.py` (the Chain judge workflow); do not edit by hand. A language model grades each staged data line in `chain-inbox/` on four questions: is the **label** right for where the figure came from, is it **one fact**, is it **faithful** to its source section, and does it agree with the **chain**. Each answer is pass, fail or cannot tell. **A pass is final only when it holds three times:** the model passes the line, a second reading (`second_model` in `kit/judge/config.json`, else the same service) passes it again, and the script checks (`kit/f7kit/linechecks.py`: figures in the source, units kept, stale wording) find nothing; otherwise it becomes 'cannot tell', for a person. Verdicts count only in a run where the golden set's test split scored 90 % or more on every question and at least 95 % of its final passes were right. It never edits a line; folding in stays the owner's step. Every staged line, with its verdicts, is also in `chain-inbox/judge/lines/` as JSON.

## Result first

- **Last run 2026-12-08** (measure): the gate **passed**. Test split, agreement: label 91 %, one fact 98 %, faithful 100 %, chain 95 %. Passes that were right: label 100 % (0 wrong), one fact 100 % (0 wrong), faithful 100 % (0 wrong), chain 100 % (0 wrong).
- Of 233 staged lines graded so far: 103 pass on all four, 100 have a fail, 30 have a 'cannot tell' and no fail.
- Cost of the run: 94 calls, 22.6763 AI credits as the service reported them, about 536,346 tokens (estimated from the characters; the service reports none); models used: gpt-6-luna, mai-code-2-flash.
- Every job's projection, use, progress and errors: [log/STATUS.md](log/STATUS.md).

## Lines with a fail (fix or mark each before folding in)

| ID | Where | Verdict | Reason |
|---|---|---|---|
| HAD12 | `chain-inbox/2026-12-04-queue-12-fold7-heat-fix-link5/README.md:24` | one fact | It lists several independent missing measurements that could each stand alone. |
| HAD3 | `chain-inbox/2026-12-04-queue-12-fold7-heat-fix-link5/README.md:15` | faithful | The excerpt identifies a movie but does not establish that it was the opening movie. |
| MD1 | `chain-inbox/2026-12-04-merged-branches/README.md:11` | chain | C16.9 says no patch had run on the phone, contrary to this reported run. |
| MD10 | `chain-inbox/2026-12-04-merged-branches/README.md:20` | one fact | It combines separate questions about adb access, Perfetto event availability, and energy reporting. |
| MD10 | `chain-inbox/2026-12-04-merged-branches/README.md:20` | chain | C11.5 says shell GPU-clock access is refused, contradicting the line's claim that it was untested. |
| MD11 | `chain-inbox/2026-12-04-merged-branches/README.md:21` | one fact | It combines the frame-time lead with a separate claim about 13 unapplied edits. |
| MD12 | `chain-inbox/2026-12-04-merged-branches/README.md:22` | one fact | It combines separate recommendations about floor testing, comparison outputs, and run counts. |
| MD2 | `chain-inbox/2026-12-04-merged-branches/README.md:12` | one fact | It combines the client update and running state with the web-helper failure and launch outcome. |
| MD2 | `chain-inbox/2026-12-04-merged-branches/README.md:12` | chain | Candidates say route C is still next or its outcome is unknown, contrary to this completed run. |
| MD4 | `chain-inbox/2026-12-04-merged-branches/README.md:14` | one fact | It combines the limit, access refusals, page-size compatibility, map-line count, and percentage effect. |
| MD5 | `chain-inbox/2026-12-04-merged-branches/README.md:15` | one fact | It combines arena blocks, refusals, maps saved, total maps, and guest-memory share. |
| MD6 | `chain-inbox/2026-12-04-merged-branches/README.md:16` | one fact | It combines pipeline block rates, a map count, and an unresolved ownership finding. |
| MD7 | `chain-inbox/2026-12-04-merged-branches/README.md:17` | one fact | It combines two command functions with the separate state that the probe has not run. |
| MD9 | `chain-inbox/2026-12-04-merged-branches/README.md:19` | one fact | It combines pool coverage and commit behavior with separate activation requirements. |
| PD13 | `chain-inbox/pool/README.md:19` | faithful | The excerpt confirms archiving but does not establish read-only access or that no releases or fixes will come. |
| PD14 | `chain-inbox/pool/README.md:20` | faithful | The excerpt confirms archiving but does not establish read-only access or that no releases or fixes will come. |
| PD17 | `chain-inbox/pool/README.md:23` | one fact | It combines the repository’s 404 status with a separate citation count. |
| PD17 | `chain-inbox/pool/README.md:23` | faithful | The excerpt reports 404 for the API endpoint, not the GitHub page URL in the line. |
| PD18 | `chain-inbox/pool/README.md:24` | one fact | It combines repository disappearance, HTTP status, and research citation count. |
| PD19 | `chain-inbox/pool/README.md:25` | one fact | It combines repository disappearance, HTTP status, and research citation count. |
| PD20 | `chain-inbox/pool/README.md:26` | one fact | It combines repository disappearance, HTTP status, and research citation count. |
| PD21 | `chain-inbox/pool/README.md:27` | one fact | It combines repository disappearance, HTTP status, and research citation count. |
| PD22 | `chain-inbox/pool/README.md:28` | one fact | It combines repository disappearance, HTTP status, and research citation count. |
| PD29 | `chain-inbox/pool/README.md:35` | chain | Candidate D16.2 gives 2 December, while the line and source give 3 December. |
| PD30 | `chain-inbox/pool/README.md:36` | one fact | It reports a count and five separate release tags and dates. |
| PD7 | `chain-inbox/pool/README.md:13` | faithful | The excerpt identifies slickdaddyy as the owner, not gamehublite. |
| RD1 | `chain-inbox/2026-12-04-fold7-runs/data.md:11` | one fact | It combines skin thresholds, headroom thresholds, severity mappings, and a formula as separate claims. |
| RD1 | `chain-inbox/2026-12-04-fold7-runs/data.md:11` | faithful | The headroom values are rounded differently from the excerpt’s figures. |
| RD1 | `chain-inbox/2026-12-04-fold7-runs/data.md:11` | chain | The newer record says the light, moderate, and critical thresholds remain unread. |
| RD11 | `chain-inbox/2026-12-04-fold7-runs/data.md:31` | one fact | It combines warm-up counts and times with a separate claim about missing log lines. |
| RD12 | `chain-inbox/2026-12-04-fold7-runs/data.md:32` | one fact | It combines current, voltage, power, temperature, and charger state. |
| RD12 | `chain-inbox/2026-12-04-fold7-runs/data.md:32` | faithful | The excerpt does not identify the charger as the owner's wall charger. |
| RD14 | `chain-inbox/2026-12-04-fold7-runs/data.md:34` | one fact | It combines cooling, room temperature, current draw, and power. |
| RD16 | `chain-inbox/2026-12-04-fold7-runs/data.md:36` | one fact | It combines separate skin, headroom, battery, and room measurements. |
| RD20 | `chain-inbox/2026-12-04-fold7-runs/data.md:45` | one fact | It combines status, headroom, GPU cap, and CPU cap claims. |
| RD20 | `chain-inbox/2026-12-04-fold7-runs/data.md:45` | faithful | The excerpt records a 1,100 MHz GPU cap, exceeding the claimed 1,050 MHz maximum. |
| RD21 | `chain-inbox/2026-12-04-fold7-runs/data.md:46` | one fact | FPS, GPU time, and host CPU time are separate quantities that could each stand as a line. |
| RD22 | `chain-inbox/2026-12-04-fold7-runs/data.md:47` | one fact | FPS, draw count, GPU time, and host CPU time are separate quantities that could each stand as a line. |
| RD22 | `chain-inbox/2026-12-04-fold7-runs/data.md:47` | faithful | The excerpt gives 76.0 ms at 660 MHz, not 734 MHz; it also does not identify the porch setting. |
| RD23 | `chain-inbox/2026-12-04-fold7-runs/data.md:48` | one fact | The play-window state and title-screen state are two separate findings. |
| RD24 | `chain-inbox/2026-12-04-fold7-runs/data.md:49` | one fact | Available memory, game memory in swap, and total swap use are separate findings. |
| RD25 | `chain-inbox/2026-12-04-fold7-runs/data.md:50` | one fact | Thermal status, skin temperature, AP temperature, and battery temperature are separate findings. |
| RD29 | `chain-inbox/2026-12-04-fold7-runs/data.md:59` | faithful | The excerpt supports the overlay values, but not the first-line timing or roughly 20-minute post-charge rest. |
| RD30 | `chain-inbox/2026-12-04-fold7-runs/data.md:60` | one fact | Cooler reseating and apartment airflow are separate findings that could each stand alone. |
| RD30 | `chain-inbox/2026-12-04-fold7-runs/data.md:60` | faithful | The excerpt does not establish that the cooler slid before every listed reseating. |
| RD31 | `chain-inbox/2026-12-04-fold7-runs/data.md:61` | one fact | It joins multiple independent findings: status, headroom, clocks, frame rate and frame times. |
| RD31 | `chain-inbox/2026-12-04-fold7-runs/data.md:61` | faithful | The excerpt includes an 832 MHz cap and host CPU readings above 33 ms in this interval. |
| RD32 | `chain-inbox/2026-12-04-fold7-runs/data.md:62` | one fact | It combines the status timeline with several independent performance measurements. |
| RD34 | `chain-inbox/2026-12-04-fold7-runs/data.md:64` | one fact | It combines thermal status, several temperatures and the glass condition. |
| RD34 | `chain-inbox/2026-12-04-fold7-runs/data.md:64` | faithful | The glass being dry is recorded at 03:43, not at the 03:42 dump. |
| RD37 | `chain-inbox/2026-12-04-fold7-runs/data.md:67` | one fact | It combines GPU floor, available memory, game swap, and total swap as separate findings. |
| RD38 | `chain-inbox/2026-12-04-fold7-runs/data.md:73` | one fact | It combines start conditions, a notice and launch timing, and a later background closure. |
| RD39 | `chain-inbox/2026-12-04-fold7-runs/data.md:74` | one fact | It combines install-time permission grants with the separate finding about runtime grants. |
| RD4 | `chain-inbox/2026-12-04-fold7-runs/data.md:14` | one fact | It combines kernel, page-size, permission, game-mode, and library-presence findings. |
| RD40 | `chain-inbox/2026-12-04-fold7-runs/data.md:75` | one fact | It combines operating modes, button functions, a charger requirement, and mounting instructions. |
| RD41 | `chain-inbox/2026-12-04-fold7-runs/data.md:76` | one fact | It joins the debugging shutdown, duplicate listing, and kit refusal as separate findings. |
| RD42 | `chain-inbox/2026-12-04-fold7-runs/data.md:77` | one fact | It makes separate claims about Share log and reading older logs with adb. |
| RD43 | `chain-inbox/2026-12-04-fold7-runs/data.md:78` | one fact | It lists several distinct missing measurements. |
| RD5 | `chain-inbox/2026-12-04-fold7-runs/data.md:15` | one fact | It combines several memory quantities, a derived swap amount, and a permission result. |
| RD6 | `chain-inbox/2026-12-04-fold7-runs/data.md:16` | one fact | It combines an access error, a current reading, and several other battery measurements. |
| RD7 | `chain-inbox/2026-12-04-fold7-runs/data.md:17` | chain | C5.12 says a restart empties swap, contradicting the recorded 4,706 MiB. |
| RD9 | `chain-inbox/2026-12-04-fold7-runs/data.md:24` | faithful | The excerpt records an 832 MHz cap at headroom 0.78, outside the stated 900–967 MHz range. |
| SAD2 | `chain-inbox/2026-12-04-queue-12-fold7-heat-fix-link5-2/README.md:10` | label | The full-clock figures are scaled estimates, so they are inferred rather than measured. |
| SBD1 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:9` | one fact | Meson and Python are separate requirements that could each stand alone. |
| SBD101 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:109` | one fact | It combines driver selection and their LLVM/compiler requirements as separate claims. |
| SBD106 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:114` | one fact | It combines warning settings with a separate claim about which compilers CI uses. |
| SBD110 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:118` | one fact | It combines separate claims about Adreno 830 coverage and KGSL coverage. |
| SBD111 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:119` | one fact | It combines two independently reportable claims: Fixes nomination and Backport-to handling. |
| SBD112 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:120` | one fact | It combines build refusal with separate guidance about bug reports. |
| SBD116 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:124` | one fact | It combines the options rework and the new form of the generator option. |
| SBD16 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:24` | one fact | It combines the directory contents with a separate claim about the header version. |
| SBD2 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:10` | one fact | The Mako, PyYAML, and packaging requirements could each stand alone. |
| SBD22 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:30` | one fact | It combines two separately stateable claims: the build wraps Meson and is not the NDK route. |
| SBD23 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:31` | one fact | It combines multiple separately stateable descriptions of scripts and their functions. |
| SBD23 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:31` | faithful | The excerpt names pick-ui.sh but does not identify it as a release-selection script. |
| SBD26 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:34` | one fact | It lists several distinct kinds of documentation that could each stand as separate claims. |
| SBD28 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:36` | one fact | It combines the directory order with a separate claim about generated-header dependencies. |
| SBD29 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:37` | one fact | It combines inclusion conditions for several distinct subdirectories and tools. |
| SBD3 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:11` | one fact | The dependency list and the LLVM and CL compiler exclusions are distinct findings. |
| SBD30 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:38` | one fact | It combines register locations with the separate claim about generation-specific XML files. |
| SBD31 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:39` | one fact | It combines distinct directory contents that could each stand as separate claims. |
| SBD32 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:40` | one fact | It combines the instruction-set description with separate encoder and disassembler contents. |
| SBD33 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:41` | one fact | It combines multiple compiler functions that could stand as separate claims. |
| SBD34 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:42` | one fact | It makes separate claims about the disassembler and Turnip usage. |
| SBD35 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:43` | one fact | It combines several directory contents with a separate claim about Turnip usage. |
| SBD36 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:44` | one fact | It makes separate claims about Gallium's DRM layer and Turnip's kernel backends. |
| SBD37 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:45` | one fact | It separately claims the directory has counter tables and provides the fdperf tool. |
| SBD4 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:12` | one fact | Build type, language standards, assertion state, and MESA_DEBUG are separate findings. |
| SBD42 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:50` | one fact | It combines the Meson minimum version with separate build-type defaults. |
| SBD5 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:13` | one fact | The different generated artifact types could each stand as separate findings. |
| SBD50 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:58` | one fact | It combines the default list with separate consequences when msm is absent. |
| SBD51 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:59` | one fact | It combines the default platform selection with a separate Android compatibility constraint. |
| SBD52 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:60` | one fact | It combines address-sanitizer behavior with separate thread-sanitizer behavior. |
| SBD53 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:61` | one fact | It combines default enablement, compression requirements, and a Windows restriction. |
| SBD57 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:65` | one fact | It combines which generation tables are generated with how they are layered. |
| SBD58 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:66` | one fact | It joins several independently describable generated code categories in one claim. |
| SBD59 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:67` | one fact | It combines the manifest API version with development-manifest environment setup. |
| SBD6 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:14` | one fact | It combines two independent claims: CI file inclusion and the merge pipeline. |
| SBD60 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:68` | one fact | It combines register-header generation and pack-structure-header generation. |
| SBD65 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:73` | one fact | It combines job execution behavior with the separate claim that manual jobs are not created. |
| SBD66 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:74` | one fact | It combines separate pre-merge and fork-push job behaviors. |
| SBD75 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:83` | one fact | It combines the input's pin with a separate claim about when hardware jobs run. |
| SBD77 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:85` | one fact | It combines the parallel-job count and merge-blocking status, which could be separate claims. |
| SBD78 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:86` | one fact | It combines two independently stated configuration facts: timeout and concurrency. |
| SBD80 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:88` | one fact | It combines the parallel setting and DEQP_FRACTION, which could be separate claims. |
| SBD84 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:92` | one fact | It combines separate claims about A8xx GPUs and KGSL. |
| SBD88 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:96` | faithful | The excerpt says 3 February is rc4 or the 27.0.0 final, not definitively a candidate. |
| SBD88 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:96` | chain | D12.13 records the 27.0.0 final around 3 February, rather than confirming an rc4 then. |
| SBD89 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:97` | one fact | It combines release cadence, branch timing, and candidate count, each independently stateable. |
| SBD91 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:99` | one fact | Who pushes and how picks are staged are separate claims that could each stand alone. |
| SBD93 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:101` | one fact | The YY.N scope and wildcard or Cc scope are distinct claims that could stand alone. |
| SBD94 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:102` | one fact | The line combines multiple independent acceptance criteria. |
| SBD95 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:103` | one fact | The build condition and subdirectory ordering are separate claims. |

## The golden set, run by run

Agreement with the expected answers. *Test* is the items the prompt was never tuned on (92 of the golden set's 170 items now; 15 before the set grew on 4 Dec); the gate needs 90 % on each question there, and 95 % of the final passes right. *Passes right* is that share on the test split. *Cannot tell* is the agreement on the items whose right answer is 'cannot tell'.

| Run | Variant | Gate | Test: label · one fact · faithful · chain | Passes right (test) | Train (same) | Cannot tell (all items) | Credits a line | Calls | Credits |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-04 20:20 | b5 (batch 5) | fail | 93 % · 100 % · 93 % · 87 % | - · - · - · - | 88 % · 95 % · 95 % · 95 % | 60 % · 100 % · 80 % | - | 15 | 2.9482 |
| 2026-12-04 20:20 | b15 (batch 15) | fail | 93 % · 93 % · 100 % · 80 % | - · - · - · - | 90 % · 93 % · 100 % · 92 % | 100 % · 100 % · 80 % | - | 5 | 1.8931 |
| 2026-12-04 20:29 | b5 (batch 5) | pass | 93 % · 93 % · 100 % · 93 % | - · - · - · - | 88 % · 93 % · 98 % · 93 % | 100 % · 100 % · 80 % | 0.0375 | 15 | 2.8099 |
| 2026-12-04 20:29 | b15 (batch 15) | fail | 93 % · 93 % · 93 % · 87 % | - · - · - · - | 90 % · 95 % · 100 % · 95 % | 80 % · 100 % · 60 % | 0.0251 | 5 | 1.8813 |
| 2026-12-04 20:41 | b5 (batch 5) | pass | 93 % · 100 % · 100 % · 93 % | - · - · - · - | 88 % · 95 % · 97 % · 93 % | 100 % · 100 % · 80 % | 0.0367 | 15 | 2.7495 |
| 2026-12-04 20:58 | b5 (batch 5) | pass | 93 % · 93 % · 100 % · 93 % | - · - · - · - | 85 % · 95 % · 98 % · 93 % | 80 % · 100 % · 80 % | - | 15 | 2.7627 |
| 2026-12-04 20:58 | b15 (batch 15) | fail | 93 % · 93 % · 100 % · 80 % | - · - · - · - | 92 % · 93 % · 100 % · 95 % | 100 % · 100 % · 80 % | - | 5 | 1.9782 |
| 2026-12-04 21:00 | b5 (batch 5) | fail | 91 % · 100 % · 95 % · 89 % | 98 % · 100 % · 100 % · 96 % | 88 % · 90 % · 92 % · 92 % | 88 % · 100 % · 88 % | 0.0734 | 50 | 9.1758 |
| 2026-12-04 21:00 | b15 (batch 15) | fail | 88 % · 98 % · 95 % · 91 % | 98 % · 100 % · 100 % · 96 % | 88 % · 92 % · 97 % · 93 % | 88 % · 100 % · 62 % | 0.0467 | 18 | 5.8406 |
| 2026-12-04 22:40 | b5 (batch 5) | pass | 98 % · 99 % · 100 % · 95 % | 98 % · 100 % · 100 % · 100 % | 97 % · 98 % · 100 % · 100 % | 93 % · 100 % · 100 % | 0.0747 | 59 | 10.6793 |
| 2026-12-04 22:40 | b15 (batch 15) | pass | 98 % · 98 % · 100 % · 98 % | 98 % · 100 % · 100 % · 100 % | 98 % · 100 % · 100 % · 98 % | 97 % · 100 % · 100 % | 0.0495 | 20 | 7.082 |
| 2026-12-04 22:59 | b5 (batch 5) | pass | 99 % · 98 % · 100 % · 94 % | 98 % · 100 % · 100 % · 100 % | 98 % · 98 % · 98 % · 100 % | 97 % · 100 % · 93 % | 0.0739 | 58 | 10.565 |
| 2026-12-04 22:59 | b15 (batch 15) | pass | 96 % · 98 % · 100 % · 95 % | 98 % · 100 % · 100 % · 100 % | 95 % · 100 % · 100 % · 97 % | 97 % · 100 % · 100 % | 0.0499 | 20 | 7.1313 |
| 2026-12-05 03:05 | b5 (batch 5) | fail | 91 % · 98 % · 99 % · 84 % | 98 % · 100 % · 100 % · 98 % | 100 % · 100 % · 99 % · 96 % | 88 % · 100 % · 100 % | 0.0691 | 68 | 10.8542 |
| 2026-12-05 03:05 | b15 (batch 15) | fail | 97 % · 100 % · 98 % · 89 % | 100 % · 100 % · 100 % · 100 % | 94 % · 100 % · 99 % · 97 % | 94 % · 100 % · 93 % | 0.0505 | 23 | 7.9217 |
| 2026-12-05 03:44 | b5 (batch 5) | fail | 91 % · 100 % · 99 % · 95 % | 93 % · 100 % · 100 % · 100 % | 91 % · 99 % · 100 % · 99 % | 84 % · 94 % · 94 % | 0.0731 | 69 | 12.2789 |
| 2026-12-05 03:44 | b15 (batch 15) | pass | 98 % · 99 % · 100 % · 93 % | 100 % · 100 % · 100 % · 100 % | 92 % · 100 % · 99 % · 95 % | 92 % · 100 % · 88 % | 0.054 | 24 | 9.0675 |
| 2026-12-05 04:13 | b15 (batch 15) | fail | 26 % · 3 % · 12 % · 12 % | - · - · - · - | 17 % · 1 % · 7 % · 8 % | 100 % · 100 % · 100 % | 0.0 | 24 | 0.0 |
| 2026-12-05 04:21 | b15 (batch 15) | pass | 96 % · 99 % · 99 % · 92 % | 96 % · 100 % · 100 % · 97 % | 93 % · 99 % · 99 % · 97 % | 92 % · 100 % · 76 % | 0.0504 | 24 | 8.474 |
| 2026-12-08 07:01 | b5 (batch 5) | pass | 91 % · 98 % · 100 % · 95 % | 100 % · 100 % · 100 % · 100 % | 88 % · 99 % · 95 % · 96 % | 92 % · 94 % · 94 % | 0.0774 | 68 | 13.1502 |
| 2026-12-08 07:01 | b15 (batch 15) | pass | 96 % · 99 % · 98 % · 95 % | 100 % · 100 % · 100 % · 100 % | 92 % · 99 % · 99 % · 95 % | 97 % · 94 % · 82 % | 0.056 | 26 | 9.5261 |

## Variants measured

| Variant | Gate | Tokens a line | Tokens a verdict | Calls | Retries | Minutes | Credits |
|---|---|---|---|---|---|---|---|
| b5 (batch 5) | pass | - | - | 68 | 0 | 19.06 | 13.1502 |
| b15 (batch 15) | pass | - | - | 26 | 2 | 14.21 | 9.5261 |

## Golden items the last run missed

*Got* is the final verdict; a pass the second reading or the script doubted shows as 'cannot tell'.

| Item | Split | Question | Expected | Got | Its reason |
|---|---|---|---|---|---|
| G14 | train | label | pass | fail | This is a reported patch-application test result, not a documentation-origin claim. |
| G18 | train | chain | pass | fail | D12.17 records that the reporter later said the latest main branch fixed the issue. |
| G22 | train | one fact | pass | cannot tell | split: first pass, second fail (It combines CPU headroom expectations with the limiting GPU and ray-tracing claim.) |
| B17 | train | label | pass | cannot tell | The excerpt identifies a Fold 7 run but does not establish whose device produced the logs. |
| B20 | test | chain | pass | cannot tell | split: first pass, second cannot tell (A candidate mentions frame-rate cost for other TU_DEBUG settings, not this game and setting.) |
| B21 | train | label | pass | cannot tell | The excerpt names a chip table built from submitted CPU data but no device or document establishing the label’s origin. |
| B21 | train | faithful | fail | cannot tell | split: first pass, second fail (The excerpt says lrcpc3 is absent, not listed.) |
| B24 | train | label | pass | cannot tell | The excerpt attributes a contrary hardware ray-tracing claim to Qualcomm, not the line’s finding. |
| B31 | test | chain | fail | cannot tell | script: the line says 'only by' and D14.15 on the same subject reads as settled |
| B34 | train | label | pass | cannot tell | The excerpt summarizes licensing but does not identify a code or document as its basis. |
| U04 | train | label | cannot tell | fail | The excerpt attributes the measured gain to a Fold 7, not another device with the same chip. |
| U52 | train | faithful | pass | cannot tell | split: first pass, second fail (The excerpt gives BattlEye as a likely cause, not a confirmed running state.) |
| U06 | train | faithful | cannot tell | fail | The excerpt's stability figure is 51.5% for a Fold 7, not 52.3% for an S25 Ultra. |
| U13 | train | chain | cannot tell | pass | O13.1 mentions the owner's page-size topic but gives no value or state. |
| G39 | test | label | pass | cannot tell | The excerpt states the figure but does not show it was read from code or documentation. |
| B41 | test | one fact | pass | fail | The two timing figures lack units. |
| B49 | test | chain | pass | cannot tell | split: first pass, second cannot tell (The candidate concerns 128-wide waves in another, unnamed driver context, not this Mesa change.) |
| B57 | test | chain | fail | cannot tell | split: first pass, second fail (A candidate says the same repair is in the staging branch.) |
| B58 | test | label | pass | cannot tell | split: first pass, second cannot tell (The excerpt states the finding but does not identify documentation as its source.) |
| B60 | test | label | pass | cannot tell | The note states the figure but does not show whether it came from code, documentation, or measurement. |
| U18 | test | label | cannot tell | fail | The excerpt gives a software-cause finding, not a figure from different hardware. |
| U23 | test | label | pass | cannot tell | split: first pass, second cannot tell (The excerpt states the size comparison but does not show that the figure came from documentation.) |
| U25 | test | label | pass | cannot tell | The excerpt is a report table and does not establish that the figure came from code or documentation. |
| G46 | test | label | pass | cannot tell | split: first pass, second cannot tell (The excerpt identifies an Adreno 830 but not which device it ran on.) |
| G47 | test | label | pass | cannot tell | split: first pass, second cannot tell (The excerpt reports a probe result but does not identify the device or tie it to the owner's phone.) |
| U28 | test | one fact | pass | fail | It combines distinct findings: frame rate and GPU time. |
| U35 | test | chain | pass | cannot tell | split: first pass, second fail (The candidate says the same issue was fixed later, conflicting with this undated present-state claim.) |
| G42 | train | label | pass | cannot tell | split: first pass, second cannot tell (The excerpt gives the figure but does not identify its device or documentary origin.) |
| U46 | train | chain | pass | cannot tell | The candidate gives that kernel version for an SM-F966U, but the line specifies no unit. |
| U45 | train | faithful | pass | cannot tell | split: first pass, second fail (The excerpt does not say the performance core was busy.) |
| B66 | train | label | fail | cannot tell | The excerpt gives the figure but does not show it was read from code or documentation. |
| U49 | train | label | cannot tell | pass | The label identifies Notebookcheck's review unit, and the excerpt ties that result to the Fold 7. |

## The files

- `log/`: the AI jobs' status page (`STATUS.md`: the result first, each job's progress and use against its projection, errors), `status.json`, the usage alerts (`alerts.jsonl`, `alerts/`) and every event of each run (`runs/`); [log/README.md](log/README.md) explains them.
- `decisions.jsonl`: one record per verdict on a staged line (and per golden miss): the line, the verdict, its reason, the model, the prompt version, the tokens, the run.
- `calls.jsonl`: every request: the prompt version and a hash of the prompt (not its text), the items, status, retry, tokens, latency, credits and the quota the service reported.
- `errors.jsonl`: every failure (timeout, rate limit, quota, bad JSON, schema, HTTP) and what was done.
- `runs.json`: per run, the golden scores per question and split, the budget used and the model.
- `latest.json`: each staged line's last grading; `chain-inbox/AUDIT.md` shows it beside the script checks.
- `lines/`: every staged line as JSON, one file per folder plus `index.json` (status, figures and units, source, both answers and the script checks); `python3 kit/judge/run.py find WORDS` searches it.
- Every file is checked against its schema in `kit/judge/schemas/` (`python3 kit/judge/run.py validate`).

## The stager (Part 2)

Last stager run 2026-12-04: its gate passed (88 % of the golden sections' lines found, 80 % needed); slices staged: 2026-12-04-queue-12-fold7-heat-fix-link5-2 (5 lines), 2026-12-04-queue-mesa-link12 (130 lines). Backlog: 2387 sections still to stage (1513 ready, the rest need a label; in research/, expert/ and kit/); at this run's pace, 160 sections a day, that is about 15 days. Slices so far: 3, of which 2 staged, 1 staged by hand.

