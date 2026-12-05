# Failed staged lines

Written by `kit/f7kit/rejected.py` after every judge run: do not edit by hand. How to work it: [README.md](README.md).

Lines with at least one fail from the judge, or a problem from the inbox audit, and lines that left the inbox without a pass.

## 2026-12-04-fold7-runs (30)

### RD9

> 

- Label: -
- Source: (none)
- Staged at: `chain-inbox/2026-12-04-fold7-runs/README.md:40`
- **faithful to its source: fail.** The excerpt records an 832 MHz cap at headroom 0.78, outside the stated 900–967 MHz range.
- **agrees with the chain: cannot tell.** The related GPU-cap candidate is from a different run, date, and thermal condition.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### RD31

> 

- Label: -
- Source: (none)
- Staged at: `chain-inbox/2026-12-04-fold7-runs/README.md:42`
- **one fact: fail.** It joins multiple independent findings: status, headroom, clocks, frame rate and frame times.
- **faithful to its source: fail.** The excerpt includes an 832 MHz cap and host CPU readings above 33 ms in this interval.
- **label: cannot tell.** The excerpt shows run-log readings but does not identify the device as the owner's Fold 7.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### RD1

> Skin thresholds (`mHotThrottlingThresholds`): 38.0, 40.0, 42.0, 45.0, 47.0, 60.0, 90.0 °C. Headroom thresholds: NaN, 0.8333, 0.90, 1.00, 1.0667, 1.5, 2.5. So light 40 °C, moderate 42, severe 45, critical 47; headroom = (skin − 15) / 30

- Label: [F7]
- Source: `logs/2026-12-03-thermalservice.txt` lines 33–35; the same in both later dumps
- Staged at: `chain-inbox/2026-12-04-fold7-runs/data.md:13`
- **one fact: fail.** It combines skin thresholds, headroom thresholds, severity mappings, and a formula as separate claims.
- **faithful to its source: fail.** The headroom values are rounded differently from the excerpt’s figures.
- **agrees with the chain: fail.** The newer record says the light, moderate, and critical thresholds remain unread.
- **label: cannot tell.** The excerpt lists HAL thresholds but does not identify the device or how the figures were obtained.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### RD4

> `f7 doctor`, 3 Dec 20:45: kernel `6.6.57-android15-8-…-4k`, page size 4096; `gpuclk` Permission denied, `max_pwrlevel` 0 and `thermal_pwrlevel` 0 readable; GameNative's game modes `standard, custom`; Samsung's `libperfsdk.performance.samsung.so` present

- Label: [F7]
- Source: owner's doctor bundle `20261203-204501-doctor` (raw files 0002, 0003, 0015, 0018, 0014; not stored here)
- Staged at: `chain-inbox/2026-12-04-fold7-runs/data.md:16`
- **one fact: fail.** It combines kernel, page-size, permission, game-mode, and library-presence findings.
- **label: cannot tell.** No source excerpt identifies the device or origin of these figures.
- **faithful to its source: cannot tell.** No source excerpt is available to verify the claims.
- **agrees with the chain: cannot tell.** Candidates mention related GPU readings, but for another date or device.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### RD5

> `/proc/meminfo`, 3 Dec: MemTotal 15,465,172 kB, MemAvailable 9,021,800 kB, SwapTotal 20,971,516 kB, SwapFree 16,640,764 kB (4.1 GiB in use), a `zram0` line 1,408,068 kB. `/proc/swaps`: Permission denied

- Label: [F7]
- Source: `logs/2026-12-03-meminfo.txt`
- Staged at: `chain-inbox/2026-12-04-fold7-runs/data.md:17`
- **one fact: fail.** It combines several memory quantities, a derived swap amount, and a permission result.
- **label: cannot tell.** The excerpt contains memory readings but does not identify the device or how they were obtained.
- **faithful to its source: cannot tell.** The excerpt omits the claimed `/proc/swaps` permission result.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### RD6

> Over adb: `/sys/class/power_supply/battery/current_now` Permission denied; `dumpsys battery` prints `current now` (4,032,812 µA while charging) and per-event `current_avg`, voltage and temperature

- Label: [F7]
- Source: owner's terminal (chat, 4 Dec 02:4x); C
- Staged at: `chain-inbox/2026-12-04-fold7-runs/data.md:18`
- **one fact: fail.** It combines an access error, a current reading, and several other battery measurements.
- **label: cannot tell.** The excerpt gives battery readings but does not identify whose device they came from.
- **faithful to its source: cannot tell.** The current reading is present, but the excerpt is silent about the permission error.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### RD7

> 4,706 MiB was in compressed swap at the heat check at 01:28, minutes after a fresh restart *(corrected 5 Dec: this said a restart "left" it; zram is RAM and starts empty at boot, so the swap had refilled [inferred; the grading of 4 Dec, P3])*

- Label: [F7]
- Source: R, RR3
- Staged at: `chain-inbox/2026-12-04-fold7-runs/data.md:19`
- **agrees with the chain: fail.** C5.12 says a restart empties swap, contradicting the recorded 4,706 MiB.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### RD9

> GPU cap at status 0, over the 500 status-0 lines of the three logs: 1,200 MHz on 355 (headroom 0.55–0.80; 314 of the 322 lines at 0.75 and under); 1,050–1,100 on 19 (0.71–0.78); **832–967 MHz on 126, at 0.76–0.80**, every line of run E from 03:14:34 to 03:24:59 (the house; the last line, at cap 20, is the porch's first): 900 on 93, 967 on 21, 832 on 12 (at 0.77–0.79) *(corrected 5 Dec: this said 900–967, leaving out 832; then "12 of the 147 status-0 lines", which counted a porch line)*

- Label: [F7]
- Source: T (every status-0 row; run-e rows 03:12–03:25)
- Staged at: `chain-inbox/2026-12-04-fold7-runs/data.md:26`
- **faithful to its source: fail.** The excerpt records an 832 MHz cap at headroom 0.78, outside the stated 900–967 MHz range.
- **agrees with the chain: cannot tell.** The related GPU-cap candidate is from a different run, date, and thermal condition.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### RD11

> The pipeline warm-up finished: `prewarm: 3286 of 3476 pipeline keys in 4.7 s` (3 Dec), `in 3.5 s` (run A); no `took … ms (prewarm)` line in either

- Label: [F7]
- Source: W line 501; A line 460
- Staged at: `chain-inbox/2026-12-04-fold7-runs/data.md:33`
- **one fact: fail.** It combines warm-up counts and times with a separate claim about missing log lines.
- **faithful to its source: cannot tell.** The excerpts show both prewarm times but do not establish whether the specified lines are absent from either full log.
- **agrees with the chain: cannot tell.** The conflicting unfinished-warm-up candidate refers to earlier dates, so it does not settle these runs.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### RD12

> Charging on the owner's wall charger: `current_avg` 3.9–4.0 A at 4.17–4.20 V (about 16.5 W), battery 33.1–34.1 °C, `hvc:true`

- Label: [F7]
- Source: C rows 02:42–02:43
- Staged at: `chain-inbox/2026-12-04-fold7-runs/data.md:34`
- **one fact: fail.** It combines current, voltage, power, temperature, and charger state.
- **faithful to its source: fail.** The excerpt does not identify the charger as the owner's wall charger.
- **agrees with the chain: cannot tell.** A candidate reports a battery temperature on another phone during charging.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### RD14

> Unplugged at 02:43:47, screen off, open: battery 34.1 → 25.2 °C by 02:57 (room 20.6 °C); rest draw 63–90 mA at 3.9 V, about 0.3 W

- Label: [F7]
- Source: C
- Staged at: `chain-inbox/2026-12-04-fold7-runs/data.md:36`
- **one fact: fail.** It combines cooling, room temperature, current draw, and power.
- **agrees with the chain: cannot tell.** A candidate gives a charging temperature on another phone, not a comparable post-unplug reading.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### RD16

> 21:18 (3 Dec), on the charger, screen off: skin 34.3 °C, headroom 0.64, battery 31.7 °C, room 21.1 °C

- Label: [F7]
- Source: R, RR2
- Staged at: `chain-inbox/2026-12-04-fold7-runs/data.md:38`
- **one fact: fail.** It combines separate skin, headroom, battery, and room measurements.
- **agrees with the chain: cannot tell.** Candidates touch headroom or battery readings under different dates or conditions.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### RD20

> From 01:47 to 02:14 thermal status 3 held, headroom 0.94–1.03; GPU cap 525–1,100 MHz (607–734 on 287 of 331 lines), CPU caps 960–2,918 MHz (policy 0) and 1,017–3,283 MHz (policy 6), most often 1,996 / 1,958 and 1,785 / 1,689

- Label: [F7]
- Source: T
- Staged at: `chain-inbox/2026-12-04-fold7-runs/data.md:47`
- **one fact: fail.** It combines status, headroom, GPU cap, and CPU cap claims.
- **faithful to its source: fail.** The excerpt records a 1,100 MHz GPU cap, exceeding the claimed 1,050 MHz maximum.
- **label: cannot tell.** The excerpt identifies a run log but not whose device produced it.
- **agrees with the chain: cannot tell.** Candidates discuss CPU or GPU caps from other dates or conditions.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### RD21

> Link's house, cap 30, about 1,055 draws, at status 3 (126 lines): 21.9 fps median, GPU 36.0 ms a frame at a cap of mostly 607–660 MHz (107 lines; 660 on 65); the host's frame (the replay thread's recording) 45.5 ms: its own CPU 33.0, waiting for the encoder thread 11.3, for the GPU 2.1; the encoder thread 22.1 ms on a core, 13.9 of it in 576 pass calls (286 render passes). *Corrected 4 Dec:* the 33.0 ms was called "host CPU"; it is the replay thread's CPU alone

- Label: [F7]
- Source: T (run-a rows with 1,000–1,100 draws; medians)
- Staged at: `chain-inbox/2026-12-04-fold7-runs/data.md:48`
- **one fact: fail.** FPS, GPU time, and host CPU time are separate quantities that could each stand as a line.
- **label: cannot tell.** The excerpt shows run-log readings but does not identify the device or tie them to the owner's phone.
- **faithful to its source: cannot tell.** The excerpt does not identify Link's house or substantiate the stated median.
- **agrees with the chain: cannot tell.** The closest house comparison is on another device, so it neither confirms nor contradicts this result.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### RD22

> Link's porch facing the village, cap 20, about 3,250 draws, at status 3 (191 lines): 12.2 fps, GPU 76.0 ms at a cap of 660–734 MHz (172 lines; 734 on 95); the host's frame (the replay's recording) 82.1 ms: its own CPU 40.8, waiting for the encoder 39.2, for the GPU 1.5; the encoder thread 58.1 ms on a core, 31.8 of it in 1,869 pass calls (933 render passes). *Corrected 4 Dec:* the 40.8 ms was called "host CPU"

- Label: [F7]
- Source: T (run-a rows with 3,200–3,400 draws; medians)
- Staged at: `chain-inbox/2026-12-04-fold7-runs/data.md:49`
- **one fact: fail.** FPS, draw count, GPU time, and host CPU time are separate quantities that could each stand as a line.
- **faithful to its source: fail.** The excerpt gives 76.0 ms at 660 MHz, not 734 MHz; it also does not identify the porch setting.
- **label: cannot tell.** The excerpt shows run-log readings but does not identify the device or tie them to the owner's phone.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### RD23

> The GPU clock floor read `KGSL 100 % (0)` in every play window, `0 %` at the title screen

- Label: [F7]
- Source: T (floor column)
- Staged at: `chain-inbox/2026-12-04-fold7-runs/data.md:50`
- **one fact: fail.** The play-window state and title-screen state are two separate findings.
- **label: cannot tell.** The excerpt shows run-log readings but does not identify the device or tie them to the owner's phone.
- **faithful to its source: cannot tell.** The excerpt shows 100% readings but does not identify a title-screen reading.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### RD24

> MemAvailable fell to 1,090 MiB; 5,190 MiB of the game's own memory in compressed swap; swap in use 3,610 → 6,878 MiB

- Label: [F7]
- Source: A `[mem] rss` lines (`f7 heat log`)
- Staged at: `chain-inbox/2026-12-04-fold7-runs/data.md:51`
- **one fact: fail.** Available memory, game memory in swap, and total swap use are separate findings.
- **label: cannot tell.** The excerpt identifies a Banana Native test log but does not say whose device produced it.
- **faithful to its source: cannot tell.** The excerpt does not contain the stated 1,090 MiB, 5,190 MiB, or 6,878 MiB figures.
- **agrees with the chain: cannot tell.** Candidates report swap and memory readings from other dates or sessions, not these conditions.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### RD25

> End (02:14): thermal 3, skin 45.0 °C cached / 42.0 now, chip (AP) 50.3 / 43.0, battery 32.7 / 36.4

- Label: [F7]
- Source: R, RR4
- Staged at: `chain-inbox/2026-12-04-fold7-runs/data.md:52`
- **one fact: fail.** Thermal status, skin temperature, AP temperature, and battery temperature are separate findings.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### RD29

> Start: headroom 0.60 at the overlay's first line (03:0x), battery 27 °C; the phone had rested about 20 min after a charge

- Label: [F7]
- Source: E line 244 (overlay); RD15
- Staged at: `chain-inbox/2026-12-04-fold7-runs/data.md:61`
- **faithful to its source: fail.** The excerpt supports the overlay values, but not the first-line timing or roughly 20-minute post-charge rest.
- **label: cannot tell.** The excerpt shows a runtime log reading but does not identify whose device produced it.
- **agrees with the chain: cannot tell.** Candidates discuss headroom in other sessions or settings, so they neither confirm nor contradict this reading.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### RD30

> Confounds written down by the owner: the cooler slid and was re-seated at 3:14, 3:15, 3:21, 3:24–3:25, 3:30; the apartment's AC ran about 3:29–3:34 and blew toward the phone

- Label: [F7]
- Source: notes E
- Staged at: `chain-inbox/2026-12-04-fold7-runs/data.md:62`
- **one fact: fail.** Cooler reseating and apartment airflow are separate findings that could each stand alone.
- **faithful to its source: fail.** The excerpt does not establish that the cooler slid before every listed reseating.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### RD31

> Link's house, cap 30, about 1,025 draws, 03:11:29–03:24:54 (162 lines): status 0 throughout, headroom 0.73–0.80, GPU cap 1,050–1,200 to 03:14:29, then 832–967 (900 on 92 lines, 832 on 12), CPU caps 2.0–2.7 GHz (policy 0); **28.8 fps median, 29.7 from 03:16**; GPU 27.0 ms a frame (21–29); the host's frame (the replay's recording) 34.6 ms (31–46): its own CPU 26.1 (23–37), waiting for the encoder 8.0, for the GPU 0.6; the encoder thread 17.8 ms on a core (16–22), 10.8 of it in about 565 pass calls (281 render passes) (medians, then the range). *Corrected 4–5 Dec:* "host CPU" was the replay thread's CPU alone; the GPU cap went down to 832

- Label: [F7]
- Source: T (run-e rows 03:11–03:24 at cap 30)
- Staged at: `chain-inbox/2026-12-04-fold7-runs/data.md:63`
- **one fact: fail.** It joins multiple independent findings: status, headroom, clocks, frame rate and frame times.
- **faithful to its source: fail.** The excerpt includes an 832 MHz cap and host CPU readings above 33 ms in this interval.
- **label: cannot tell.** The excerpt shows run-log readings but does not identify the device as the owner's Fold 7.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### RD32

> Porch, cap 20, about 3,090 draws: 03:25–03:33 status 2 (89 lines in two stretches, headroom 0.83–0.94, with 20 s of status 1 between them at 03:29:41–56); 03:33–03:34 status 1; **03:34:33–03:41:01 status 0 (78 lines), headroom 0.68–0.74, GPU cap 1,200 on 76 lines and CPU caps 3,532 / 4,473 on 64 (the caps at their top; the prime cores ran 1,017 MHz on 43; the two windows at 03:36:33–38 read 1,050–1,100 MHz and 2,918 / 3,283), 11.95 fps median (11.3–14.7); GPU 48.6 ms a frame; the host's frame (the replay's recording) 83.7 ms: its own CPU 42.9, waiting for the encoder 41.3, for the GPU 0.1; the encoder thread 61.1 ms on a core, 33.2 of it in about 1,820 pass calls (909 render passes); recording start to GPU end 94.0 ms** (medians). *Corrected 4–5 Dec:* "host CPU 42.9 ms" was the replay thread's CPU alone; status 2 held 89 lines, not 87; "render passes" were pass calls (begin, end and clear: `vka_enc.c` L573)

- Label: [F7]
- Source: T (run-e rows 03:25–03:41)
- Staged at: `chain-inbox/2026-12-04-fold7-runs/data.md:64`
- **one fact: fail.** It combines the status timeline with several independent performance measurements.
- **label: cannot tell.** The excerpt shows run-log readings but does not identify the device as the owner's Fold 7.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### RD34

> End (03:42): thermal 0, skin 31.7 °C, chip 29.8 °C, battery cell under the cooler 16.1 °C, the other cell 25.6 °C; the glass under the cooler dry

- Label: [F7]
- Source: R, RR7; notes E
- Staged at: `chain-inbox/2026-12-04-fold7-runs/data.md:66`
- **one fact: fail.** It combines thermal status, several temperatures and the glass condition.
- **faithful to its source: fail.** The glass being dry is recorded at 03:43, not at the 03:42 dump.
- **agrees with the chain: cannot tell.** Candidates touch skin temperature or thermal status under different dates or conditions.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### RD37

> Floor `KGSL 100 % (0)` in every play window; MemAvailable fell to 922 MiB (E line 1244; 1,289 in the `[mem]` lines); 5,167 MiB of the game in compressed swap; swap in use 2,898 → 8,829 MiB

- Label: [F7]
- Source: T; E `[mem] rss` lines
- Staged at: `chain-inbox/2026-12-04-fold7-runs/data.md:69`
- **one fact: fail.** It combines GPU floor, available memory, game swap, and total swap as separate findings.
- **faithful to its source: cannot tell.** The excerpt supports the GPU floor, but does not show the memory or swap figures.
- **agrees with the chain: cannot tell.** The candidates' memory and swap figures concern other dated sessions.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### RD38

> 2 Dec 16:24: start at thermal 2, headroom 0.89, battery 35 °C; the warm-start notice was shown and the game was started after 8 s; Android closed it in the background for memory after about 85 s

- Label: [F7]
- Source: `logs/2026-12-02-162444-…log` line 47 and its digest
- Staged at: `chain-inbox/2026-12-04-fold7-runs/data.md:75`
- **one fact: fail.** It combines start conditions, a notice and launch timing, and a later background closure.
- **label: cannot tell.** No source text identifies where these observations came from.
- **faithful to its source: cannot tell.** No source text was available to verify the claims.
- **agrees with the chain: cannot tell.** Candidates discuss other starts or sessions, not this 16:24 run.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### RD39

> Shark Arsenal (`com.blackshark.flutter_toolbox`, Google Play, developer MYGT): install-time grants include `AD_ID`, `ACCESS_ADSERVICES_AD_ID`, `ACCESS_ADSERVICES_ATTRIBUTION`, `freemme.permission.msa`, `RECEIVE_BOOT_COMPLETED`, `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`; no runtime permission granted when read

- Label: [F7]
- Source: owner's `dumpsys package` output (chat, 4 Dec)
- Staged at: `chain-inbox/2026-12-04-fold7-runs/data.md:76`
- **one fact: fail.** It combines install-time permission grants with the separate finding about runtime grants.
- **label: cannot tell.** No source text identifies where the permission findings came from.
- **faithful to its source: cannot tell.** No source text was available to verify the permissions.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### RD40

> The cooler's manual: modes Overclocking (the default when unconfigured), Intelligent, Silent, Custom; one press cycles, double press switches lighting, long press turns off; needs a charger of 40 W or more; for phones without magnets, stick the included plate on the hot area

- Label: [vendor]
- Source: the printed manual (owner's photos, 4 Dec)
- Staged at: `chain-inbox/2026-12-04-fold7-runs/data.md:77`
- **one fact: fail.** It combines operating modes, button functions, a charger requirement, and mounting instructions.
- **label: cannot tell.** No source text is available to establish that these are the maker's claims.
- **faithful to its source: cannot tell.** No source text was available to verify the manual's details.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### RD41

> Wireless debugging switched itself off several times during the night; `adb pair` plus `adb connect` lists the phone twice and the kit then refuses to pick

- Label: [F7]
- Source: owner's terminal (chat)
- Staged at: `chain-inbox/2026-12-04-fold7-runs/data.md:78`
- **one fact: fail.** It joins the debugging shutdown, duplicate listing, and kit refusal as separate findings.
- **label: cannot tell.** No source excerpt identifies where these observations came from.
- **faithful to its source: cannot tell.** No source text is available to verify the claims.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### RD42

> The game page's Share log sends only the newest log; older logs are readable with `adb shell ls` and `adb pull` in `/sdcard/Android/data/dev.nxnative.android.f7/files/logs/`

- Label: [F7]
- Source: owner's terminal (chat, 4 Dec)
- Staged at: `chain-inbox/2026-12-04-fold7-runs/data.md:79`
- **one fact: fail.** It makes separate claims about Share log and reading older logs with adb.
- **label: cannot tell.** No source excerpt identifies where these claims came from.
- **faithful to its source: cannot tell.** No source text is available to verify the claims.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### RD43

> — Not measured: room humidity; the room temperature at the phone during the AC minutes; battery watts during play, other than from the overlay's whole percents (the kit's bench was not run; those give about 6.0–6.8 W in run A's play and 8.1–8.9 W in run E: GRD6, `chain verify` V3; *corrected 5 Dec:* this said battery watts were not measured at all); the fully rested values after hours

- Label: —
- Source: —
- Staged at: `chain-inbox/2026-12-04-fold7-runs/data.md:80`
- **one fact: fail.** It lists several distinct missing measurements.
- **faithful to its source: cannot tell.** No source text is available to verify the missing-data statement.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

## 2026-12-04-gemini-research (4)

### RD1

> 

- Label: -
- Source: (none)
- Staged at: `chain-inbox/2026-12-04-gemini-research/logic-and-conclusions.md:66`
- **one fact: fail.** It combines skin thresholds, headroom thresholds, severity mappings, and a formula as separate claims.
- **faithful to its source: fail.** The headroom values are rounded differently from the excerpt’s figures.
- **agrees with the chain: fail.** The newer record says the light, moderate, and critical thresholds remain unread.
- **label: cannot tell.** The excerpt lists HAL thresholds but does not identify the device or how the figures were obtained.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### RD6

> 

- Label: -
- Source: (none)
- Staged at: `chain-inbox/2026-12-04-gemini-research/logic-and-conclusions.md:68`
- **one fact: fail.** It combines an access error, a current reading, and several other battery measurements.
- **label: cannot tell.** The excerpt gives battery readings but does not identify whose device they came from.
- **faithful to its source: cannot tell.** The current reading is present, but the excerpt is silent about the permission error.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### RD14

> 

- Label: -
- Source: (none)
- Staged at: `chain-inbox/2026-12-04-gemini-research/logic-and-conclusions.md:70`
- **one fact: fail.** It combines cooling, room temperature, current draw, and power.
- **agrees with the chain: cannot tell.** A candidate gives a charging temperature on another phone, not a comparable post-unplug reading.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### RD32

> 

- Label: -
- Source: (none)
- Staged at: `chain-inbox/2026-12-04-gemini-research/logic-and-conclusions.md:72`
- **one fact: fail.** It combines the status timeline with several independent performance measurements.
- **label: cannot tell.** The excerpt shows run-log readings but does not identify the device as the owner's Fold 7.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

## 2026-12-04-merged-branches (10)

### MD1

> GameNative F7 patch 0004 (Show CD key) ran on the phone on 3 Dec and said *Could not get the CD key: CancellationException*. JavaSteam cancels a request after 10 s without a reply, and every pending one when the connection drops, so Steam did not answer or the connection dropped: neither a key nor `Fail`. Why is not known (the app not logged on at that moment, or Steam ignoring this client)

- Label: [F7]; [doc] (JavaSteam's timeout)
- Source: `kit/gamenative/README.md` (branch `ccr-12f6ec7e-spzl8x`)
- Staged at: `chain-inbox/2026-12-04-merged-branches/README.md:11`
- **agrees with the chain: fail.** C16.9 says no patch had run on the phone, contrary to this reported run.
- **faithful to its source: cannot tell.** The excerpt supports the timeout but does not mention the proposed reasons for it.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### MD2

> Full Steam client, route C (3 Dec): Valve's client updated itself to 1769731672 (January 2026) and runs, but stops at *steamwebhelper is not responding* and never reaches downloads or the launch

- Label: [F7]
- Source: `kit/gamenative/FULL-STEAM.md` (branch `ccr-7e75265a-4r6wa4`)
- Staged at: `chain-inbox/2026-12-04-merged-branches/README.md:12`
- **one fact: fail.** It combines the client update and running state with the web-helper failure and launch outcome.
- **agrees with the chain: fail.** Candidates say route C is still next or its outcome is unknown, contrary to this completed run.
- **label: cannot tell.** The excerpt identifies a Fold 7 run on 2 December, not the claimed 3 December route C run.
- **faithful to its source: cannot tell.** The excerpt does not contain the claimed 3 December update or web-helper result.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### MD4

> The memory-map limit per process is 65,530 by inference, not read: apps are refused the read (errno 13 in the log) and `adb shell` almost certainly too. The kernel uses 4 KiB pages with Android's 16 KB compatibility on, so Banana Native's count includes at least 631 `[page size compat]` lines that are not maps: its percent reads about 1 point high

- Label: [F7] (the log); [inferred] (the limit)
- Source: [memory-maps/02](../../research/memory-maps/02-the-fold-7-limit.md)
- Staged at: `chain-inbox/2026-12-04-merged-branches/README.md:14`
- **one fact: fail.** It combines the limit, access refusals, page-size compatibility, map-line count, and percentage effect.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### MD5

> The memory-map arena (#776) works on the phone: in the 23:30 test build (`775548b`) it held 2,236 blocks at 95 s and refused none, about 4,500 maps saved; 31,063 real maps (47 %), more than half Banana Native's own guest memory

- Label: [F7]
- Source: [memory-maps/03](../../research/memory-maps/03-the-fold-7-map-budget.md)
- Staged at: `chain-inbox/2026-12-04-merged-branches/README.md:15`
- **one fact: fail.** It combines arena blocks, refusals, maps saved, total maps, and guest-memory share.
- **label: cannot tell.** The excerpt discusses Fold 7 readings but does not tie these claimed figures to that phone.
- **faithful to its source: cannot tell.** The excerpt does not contain the claimed 23:30 test figures.
- **agrees with the chain: cannot tell.** A candidate discusses arena map outcomes, but its conditions do not establish whether they agree.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### MD6

> "About 2.6 host blocks a pipeline" is an Odin 3 figure (driver 512.800.72), not this phone's; with the arena the phone had 0.63–0.68 arena blocks a live pipeline while prewarm made pipelines and 1.13–1.19 after an area load. `/kgsl-3d0` maps: 3,613 at 95 s; which driver object owns them is open

- Label: [8E] (Odin 3); [F7]
- Source: [memory-maps/01](../../research/memory-maps/01-why-the-maps-fill.md), [04](../../research/memory-maps/04-what-to-watch-and-measure.md)
- Staged at: `chain-inbox/2026-12-04-merged-branches/README.md:16`
- **one fact: fail.** It combines pipeline block rates, a map count, and an unresolved ownership finding.
- **faithful to its source: cannot tell.** The excerpt supports the block rates and open ownership, but does not give 3,613 at 95 seconds.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### MD7

> Kit: `f7 maps log` reads a Banana Native log's maps without the lines that are not maps; `f7 maps limit --probe f7-maplimit` measures the limit (the probe has not run on the phone)

- Label: [doc]
- Source: `kit/f7kit/maps.py`, `kit/tools/maplimit`
- Staged at: `chain-inbox/2026-12-04-merged-branches/README.md:17`
- **one fact: fail.** It combines two command functions with the separate state that the probe has not run.
- **label: cannot tell.** No source text is available to establish whether these commands are documented.
- **faithful to its source: cannot tell.** No source excerpt is available to verify the command descriptions.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### MD9

> The source pool (`kit/pool`, digest `research/pool/DIGEST.md`) reads every cited project, pull request, page and feed on a schedule and commits what changed. Its daily run is off until the repository variable `POOL_ENABLED` is `true`, and GitHub runs scheduled workflows only from the default branch

- Label: [doc]
- Source: [pool/README](../../research/pool/README.md)
- Staged at: `chain-inbox/2026-12-04-merged-branches/README.md:19`
- **one fact: fail.** It combines pool coverage and commit behavior with separate activation requirements.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### MD10

> Report 13 (measurement gaps): adb was refused `gpuclk` (2 Dec, D11.12; 3 Dec, RD4) but read `max_pwrlevel` and `thermal_pwrlevel` (RD4), so the kit's "not readable" line is that live read (report 13 said a test fixture until 4 Dec); whether Perfetto's `power/gpu_frequency` event exists on this kernel, and whether the phone reports measured energy, are unread

- Label: [doc]; a dash for the unread
- Source: [13-measurement-gaps/README](../../research/13-measurement-gaps/README.md)
- Staged at: `chain-inbox/2026-12-04-merged-branches/README.md:20`
- **one fact: fail.** It combines separate questions about adb access, Perfetto event availability, and energy reporting.
- **agrees with the chain: fail.** C11.5 says shell GPU-clock access is refused, contradicting the line's claim that it was untested.
- **faithful to its source: cannot tell.** The excerpt supports the untested cap access, but cuts off before covering all listed gaps.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### MD11

> Report 13: report 12's "about 20 fps at full clock" is a lead (28–64 ms outer bound; 38–47 ms if the log's clock label lags), not a result. Its 13 proposed edits to reports 12, FPS 02 and FPS 07 are listed; items 1 and 12 were made on 5 Dec and item 13 (the kit's) is withdrawn; the rest wait

- Label: [inferred]
- Source: [13-measurement-gaps/MERGE.md](../../research/13-measurement-gaps/MERGE.md), section 3
- Staged at: `chain-inbox/2026-12-04-merged-branches/README.md:21`
- **one fact: fail.** It combines the frame-time lead with a separate claim about 13 unapplied edits.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### MD12

> Report 13 for the kit: a Wilson interval and a late-event count in `floor_test`; no 1 % low in `compare` or `repeatability` under a cap; no winner below four runs per arm

- Label: [doc]
- Source: [13-measurement-gaps/README](../../research/13-measurement-gaps/README.md)
- Staged at: `chain-inbox/2026-12-04-merged-branches/README.md:22`
- **one fact: fail.** It combines separate recommendations about floor testing, comparison outputs, and run counts.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

## 2026-12-04-queue-12-fold7-heat-fix-link5 (2)

### HAD3

> The game's opening movie was decoded by the phone's hardware AV1 decoder, `c2.qti.av1.decoder`, at 1920x1080

- Label: [F7]
- Source: [the 1 Dec log](../../research/12-fold7-heat-fix/logs/2026-12-01-233021-fold7-oot-banana-f7.log) line 529
- Staged at: `chain-inbox/2026-12-04-queue-12-fold7-heat-fix-link5/README.md:15`
- **faithful to its source: fail.** The excerpt identifies a movie but does not establish that it was the opening movie.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### HAD12

> — The 1 December 23:30 log holds no temperature in degrees, battery level, charging state, case, room temperature, screen brightness or power in watts

- Label: —
- Source: [01-log-analysis.md](../../research/12-fold7-heat-fix/01-log-analysis.md), section 9
- Staged at: `chain-inbox/2026-12-04-queue-12-fold7-heat-fix-link5/README.md:24`
- **one fact: fail.** It lists several independent missing measurements that could each stand alone.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

## 2026-12-04-queue-12-fold7-heat-fix-link5-2 (1)

### SAD2

> Scaled to 1,200 MHz, the log's 11 heavy windows give 28–64 ms a frame (16–36 fps), 38–47 ms if the clock reading lags one window: about 20 fps is a lead, not a result. Corrected 5 Dec: it said scaling from 160 MHz gave about 40 ms, about 20 fps, which the report withdrew

- Label: [inferred] (from the 1 Dec log's pace lines)
- Source: [README.md](../../research/12-fold7-heat-fix/README.md), "2. What happened on 1 December"
- Staged at: `chain-inbox/2026-12-04-queue-12-fold7-heat-fix-link5-2/README.md:10`
- **label: fail.** The full-clock figures are scaled estimates, so they are inferred rather than measured.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

## 2026-12-04-queue-mesa-link12 (48)

### SBD1

> Meson 1.7.0 or newer and Python 3.10 or newer are required to build Mesa.

- Label: [doc]
- Source: [01-tree-build-ci.md](../../expert/mesa/01-tree-build-ci.md), "1. The model in one screen"
- Staged at: `chain-inbox/2026-12-04-queue-mesa-link12/README.md:9`
- **one fact: fail.** Meson and Python are separate requirements that could each stand alone.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### SBD2

> The build requires Mako 0.8 or newer, PyYAML, and packaging or the distutils fallback for version checks.

- Label: [doc]
- Source: [01-tree-build-ci.md](../../expert/mesa/01-tree-build-ci.md), "1. The model in one screen"
- Staged at: `chain-inbox/2026-12-04-queue-mesa-link12/README.md:10`
- **one fact: fail.** The Mako, PyYAML, and packaging requirements could each stand alone.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### SBD3

> Turnip also requires glslangValidator, flex, bison, and libdrm for the msm kernel backend; it does not require LLVM or the CL compiler.

- Label: [doc]
- Source: [01-tree-build-ci.md](../../expert/mesa/01-tree-build-ci.md), "1. The model in one screen"
- Staged at: `chain-inbox/2026-12-04-queue-mesa-link12/README.md:11`
- **one fact: fail.** The dependency list and the LLVM and CL compiler exclusions are distinct findings.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### SBD4

> The default build type is debugoptimized, with C11, C++17, and b_ndebug=if-release; assertions are on and MESA_DEBUG is 0 in an unconfigured build.

- Label: [doc]
- Source: [01-tree-build-ci.md](../../expert/mesa/01-tree-build-ci.md), "1. The model in one screen"
- Staged at: `chain-inbox/2026-12-04-queue-mesa-link12/README.md:12`
- **one fact: fail.** Build type, language standards, assertion state, and MESA_DEBUG are separate findings.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### SBD5

> Turnip build-time generation produces entry points, register packers, NIR opcodes and builders, ISA encoder and decoder code, drirc tables, and tracepoints.

- Label: [doc]
- Source: [01-tree-build-ci.md](../../expert/mesa/01-tree-build-ci.md), "1. The model in one screen"
- Staged at: `chain-inbox/2026-12-04-queue-mesa-link12/README.md:13`
- **one fact: fail.** The different generated artifact types could each stand as separate findings.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### SBD6

> GitLab CI includes every src/**/ci/gitlab-ci.yml file, and merging goes through the Marge bot's full merge pipeline.

- Label: [doc]
- Source: [01-tree-build-ci.md](../../expert/mesa/01-tree-build-ci.md), "1. The model in one screen"
- Staged at: `chain-inbox/2026-12-04-queue-mesa-link12/README.md:14`
- **one fact: fail.** It combines two independent claims: CI file inclusion and the merge pipeline.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### SBD16

> include contains Khronos headers, kernel uAPI copies, and Android stubs; the pinned Vulkan header version is 368.

- Label: [doc]
- Source: [01-tree-build-ci.md](../../expert/mesa/01-tree-build-ci.md), "2. Map"
- Staged at: `chain-inbox/2026-12-04-queue-mesa-link12/README.md:24`
- **one fact: fail.** It combines the directory contents with a separate claim about the header version.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### SBD22

> android contains an AOSP build that wraps Meson; it is not the NDK build route.

- Label: [doc]
- Source: [01-tree-build-ci.md](../../expert/mesa/01-tree-build-ci.md), "2. Map"
- Staged at: `chain-inbox/2026-12-04-queue-mesa-link12/README.md:30`
- **one fact: fail.** It combines two separately stateable claims: the build wraps Meson and is not the NDK route.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### SBD23

> bin contains maintainer scripts for release selection, release notes, versioning, calendar entries, Khronos updates, symbols checks, DRM shim, and CI.

- Label: [doc]
- Source: [01-tree-build-ci.md](../../expert/mesa/01-tree-build-ci.md), "2. Map"
- Staged at: `chain-inbox/2026-12-04-queue-mesa-link12/README.md:31`
- **one fact: fail.** It combines multiple separately stateable descriptions of scripts and their functions.
- **faithful to its source: fail.** The excerpt names pick-ui.sh but does not identify it as a release-selection script.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### SBD26

> docs contains reStructuredText documentation, release notes, the release calendar, and CI documentation.

- Label: [doc]
- Source: [01-tree-build-ci.md](../../expert/mesa/01-tree-build-ci.md), "2. Map"
- Staged at: `chain-inbox/2026-12-04-queue-mesa-link12/README.md:34`
- **one fact: fail.** It lists several distinct kinds of documentation that could each stand as separate claims.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### SBD28

> src/freedreno/meson.build enters registers, common, isa, ir2, ir3, and fdl in that order; later directories use headers generated by earlier ones.

- Label: [doc]
- Source: [01-tree-build-ci.md](../../expert/mesa/01-tree-build-ci.md), "3. src/freedreno/, directory by directory"
- Staged at: `chain-inbox/2026-12-04-queue-mesa-link12/README.md:36`
- **one fact: fail.** It combines the directory order with a separate claim about generated-header dependencies.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### SBD29

> The DRM, computerator, Perfetto data source, tools, DRM shim, and Vulkan subdirectories are included only when their respective build conditions are met.

- Label: [doc]
- Source: [01-tree-build-ci.md](../../expert/mesa/01-tree-build-ci.md), "3. src/freedreno/, directory by directory"
- Staged at: `chain-inbox/2026-12-04-queue-mesa-link12/README.md:37`
- **one fact: fail.** It combines inclusion conditions for several distinct subdirectories and tools.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### SBD30

> A7xx and A8xx register definitions are in a6xx.xml; their enums, descriptors, and performance counters also have generation-specific XML files.

- Label: [doc]
- Source: [01-tree-build-ci.md](../../expert/mesa/01-tree-build-ci.md), "3. src/freedreno/, directory by directory"
- Staged at: `chain-inbox/2026-12-04-queue-mesa-link12/README.md:38`
- **one fact: fail.** It combines register locations with the separate claim about generation-specific XML files.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### SBD31

> src/freedreno/common contains device tables, per-generation wrapper headers, UBWC, LRZ, guardband, and rd-dump helpers.

- Label: [doc]
- Source: [01-tree-build-ci.md](../../expert/mesa/01-tree-build-ci.md), "3. src/freedreno/, directory by directory"
- Staged at: `chain-inbox/2026-12-04-queue-mesa-link12/README.md:39`
- **one fact: fail.** It combines distinct directory contents that could each stand as separate claims.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### SBD32

> src/freedreno/isa describes ir3 instructions in isaspec XML and includes the encoder and disassembler.

- Label: [doc]
- Source: [01-tree-build-ci.md](../../expert/mesa/01-tree-build-ci.md), "3. src/freedreno/, directory by directory"
- Staged at: `chain-inbox/2026-12-04-queue-mesa-link12/README.md:40`
- **one fact: fail.** It combines the instruction-set description with separate encoder and disassembler contents.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### SBD33

> src/freedreno/ir3 contains the NIR-to-ir3 shader compiler, scheduling, register allocation, and assembly.

- Label: [doc]
- Source: [01-tree-build-ci.md](../../expert/mesa/01-tree-build-ci.md), "3. src/freedreno/, directory by directory"
- Staged at: `chain-inbox/2026-12-04-queue-mesa-link12/README.md:41`
- **one fact: fail.** It combines multiple compiler functions that could stand as separate claims.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### SBD34

> src/freedreno/ir2 contains the A2xx disassembler and is not used by Turnip.

- Label: [doc]
- Source: [01-tree-build-ci.md](../../expert/mesa/01-tree-build-ci.md), "3. src/freedreno/, directory by directory"
- Staged at: `chain-inbox/2026-12-04-queue-mesa-link12/README.md:42`
- **one fact: fail.** It makes separate claims about the disassembler and Turnip usage.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### SBD35

> src/freedreno/fdl contains image layout, format tables, views, tiled copies, and LRZ layout used by Turnip.

- Label: [doc]
- Source: [01-tree-build-ci.md](../../expert/mesa/01-tree-build-ci.md), "3. src/freedreno/, directory by directory"
- Staged at: `chain-inbox/2026-12-04-queue-mesa-link12/README.md:43`
- **one fact: fail.** It combines several directory contents with a separate claim about Turnip usage.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### SBD36

> src/freedreno/drm is the Gallium driver's buffer and submit layer; Turnip has separate kernel backends.

- Label: [doc]
- Source: [01-tree-build-ci.md](../../expert/mesa/01-tree-build-ci.md), "3. src/freedreno/, directory by directory"
- Staged at: `chain-inbox/2026-12-04-queue-mesa-link12/README.md:44`
- **one fact: fail.** It makes separate claims about Gallium's DRM layer and Turnip's kernel backends.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### SBD37

> src/freedreno/perfcntrs provides generation-specific counter tables, including fd8_perfcntr.c for A8xx, and the fdperf tool.

- Label: [doc]
- Source: [01-tree-build-ci.md](../../expert/mesa/01-tree-build-ci.md), "3. src/freedreno/, directory by directory"
- Staged at: `chain-inbox/2026-12-04-queue-mesa-link12/README.md:45`
- **one fact: fail.** It separately claims the directory has counter tables and provides the fdperf tool.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### SBD42

> Meson requires version 1.7.0 or newer; the default build type is debugoptimized, which uses -O2 and -g.

- Label: [doc]
- Source: [01-tree-build-ci.md](../../expert/mesa/01-tree-build-ci.md), "4. The top-level build: defaults and what a build type turns on"
- Staged at: `chain-inbox/2026-12-04-queue-mesa-link12/README.md:50`
- **one fact: fail.** It combines the Meson minimum version with separate build-type defaults.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### SBD50

> The default freedreno-kmds list is msm; when msm is absent, Turnip is the only Vulkan driver and no Gallium DRM driver is built.

- Label: [doc]
- Source: [01-tree-build-ci.md](../../expert/mesa/01-tree-build-ci.md), "5. The options that change a Turnip build"
- Staged at: `chain-inbox/2026-12-04-queue-mesa-link12/README.md:58`
- **one fact: fail.** It combines the default list with separate consequences when msm is absent.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### SBD51

> On a KMS system, the default platform selection is x11 and wayland; Android cannot be combined with another platform.

- Label: [doc]
- Source: [01-tree-build-ci.md](../../expert/mesa/01-tree-build-ci.md), "5. The options that change a Turnip build"
- Staged at: `chain-inbox/2026-12-04-queue-mesa-link12/README.md:59`
- **one fact: fail.** It combines the default platform selection with a separate Android compatibility constraint.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### SBD52

> Address sanitizer builds define BUILT_WITH_ASAN=1; thread sanitizer builds define THREAD_SANITIZER=1 and load a blacklist.

- Label: [doc]
- Source: [01-tree-build-ci.md](../../expert/mesa/01-tree-build-ci.md), "5. The options that change a Turnip build"
- Staged at: `chain-inbox/2026-12-04-queue-mesa-link12/README.md:60`
- **one fact: fail.** It combines address-sanitizer behavior with separate thread-sanitizer behavior.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### SBD53

> Shader caching is enabled by default when supported, requires zlib or zstd, and is refused on Windows.

- Label: [doc]
- Source: [01-tree-build-ci.md](../../expert/mesa/01-tree-build-ci.md), "5. The options that change a Turnip build"
- Staged at: `chain-inbox/2026-12-04-queue-mesa-link12/README.md:61`
- **one fact: fail.** It combines default enablement, compression requirements, and a Windows restriction.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### SBD57

> Turnip entrypoint tables are generated for A6XX, A7XX, and A8XX, then layered over a common table according to the device generation.

- Label: [doc]
- Source: [01-tree-build-ci.md](../../expert/mesa/01-tree-build-ci.md), "6. Code generated at build time"
- Staged at: `chain-inbox/2026-12-04-queue-mesa-link12/README.md:65`
- **one fact: fail.** It combines which generation tables are generated with how they are layered.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### SBD58

> Vulkan common entrypoints, command queues, feature and property structures, and format information are generated from vk.xml.

- Label: [doc]
- Source: [01-tree-build-ci.md](../../expert/mesa/01-tree-build-ci.md), "6. Code generated at build time"
- Staged at: `chain-inbox/2026-12-04-queue-mesa-link12/README.md:66`
- **one fact: fail.** It joins several independently describable generated code categories in one claim.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### SBD59

> Freedreno ICD manifests are generated with API version 1.4; the development manifest is added to VK_DRIVER_FILES in the Meson development environment.

- Label: [doc]
- Source: [01-tree-build-ci.md](../../expert/mesa/01-tree-build-ci.md), "6. Code generated at build time"
- Staged at: `chain-inbox/2026-12-04-queue-mesa-link12/README.md:67`
- **one fact: fail.** It combines the manifest API version with development-manifest environment setup.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### SBD60

> Freedreno register headers and pack-structure headers are generated from XML register descriptions.

- Label: [doc]
- Source: [01-tree-build-ci.md](../../expert/mesa/01-tree-build-ci.md), "6. Code generated at build time"
- Staged at: `chain-inbox/2026-12-04-queue-mesa-link12/README.md:68`
- **one fact: fail.** It combines register-header generation and pack-structure-header generation.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### SBD65

> Merge pipelines run matching jobs on success, while manual jobs are not created.

- Label: [doc]
- Source: [01-tree-build-ci.md](../../expert/mesa/01-tree-build-ci.md), "7.1 How the files fit together"
- Staged at: `chain-inbox/2026-12-04-queue-mesa-link12/README.md:73`
- **one fact: fail.** It combines job execution behavior with the separate claim that manual jobs are not created.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### SBD66

> Pre-merge jobs are manual, and fork-push jobs are all manual.

- Label: [doc]
- Source: [01-tree-build-ci.md](../../expert/mesa/01-tree-build-ci.md), "7.1 How the files fit together"
- Staged at: `chain-inbox/2026-12-04-queue-mesa-link12/README.md:74`
- **one fact: fail.** It combines separate pre-merge and fork-push job behaviors.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### SBD75

> The hw_jobs input was added at pin 2b0901be020; Turnip hardware jobs run only for all, turnip, or msm.ko.

- Label: [doc]
- Source: [01-tree-build-ci.md](../../expert/mesa/01-tree-build-ci.md), "7.2 Which changes trigger Turnip jobs"
- Staged at: `chain-inbox/2026-12-04-queue-mesa-link12/README.md:83`
- **one fact: fail.** It combines the input's pin with a separate claim about when hardware jobs run.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### SBD77

> The sc7180 Collabora A618 board has 11 parallel jobs; its Vulkan job blocks merges.

- Label: [doc]
- Source: [01-tree-build-ci.md](../../expert/mesa/01-tree-build-ci.md), "7.3 The Turnip jobs at the pin"
- Staged at: `chain-inbox/2026-12-04-queue-mesa-link12/README.md:85`
- **one fact: fail.** It combines the parallel-job count and merge-blocking status, which could be separate claims.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### SBD78

> The A618 ASAN board has a 2-hour timeout and FDO_CI_CONCURRENT set to 2.

- Label: [doc]
- Source: [01-tree-build-ci.md](../../expert/mesa/01-tree-build-ci.md), "7.3 The Turnip jobs at the pin"
- Staged at: `chain-inbox/2026-12-04-queue-mesa-link12/README.md:86`
- **one fact: fail.** It combines two independently stated configuration facts: timeout and concurrency.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### SBD80

> The sm8650 HDK A750 board has parallel set to 3 and DEQP_FRACTION set to 2.

- Label: [doc]
- Source: [01-tree-build-ci.md](../../expert/mesa/01-tree-build-ci.md), "7.3 The Turnip jobs at the pin"
- Staged at: `chain-inbox/2026-12-04-queue-mesa-link12/README.md:88`
- **one fact: fail.** It combines the parallel setting and DEQP_FRACTION, which could be separate claims.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### SBD84

> No Turnip CI job runs on an A8xx GPU or through KGSL.

- Label: [doc]
- Source: [01-tree-build-ci.md](../../expert/mesa/01-tree-build-ci.md), "7.3 The Turnip jobs at the pin"
- Staged at: `chain-inbox/2026-12-04-queue-mesa-link12/README.md:92`
- **one fact: fail.** It combines separate claims about A8xx GPUs and KGSL.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### SBD88

> Mesa 27.0 release candidates are scheduled for 13 January, 20 January, 27 January and 3 February 2027.

- Label: [doc]
- Source: [01-tree-build-ci.md](../../expert/mesa/01-tree-build-ci.md), "9. Releases and stable branches"
- Staged at: `chain-inbox/2026-12-04-queue-mesa-link12/README.md:96`
- **faithful to its source: fail.** The excerpt says 3 February is rc4 or the 27.0.0 final, not definitively a candidate.
- **agrees with the chain: fail.** D12.13 records the 27.0.0 final around 3 February, rather than confirming an rc4 then.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### SBD89

> Feature releases occur about every three months, branch near the second Wednesday of January, April, July or October, and normally have four release candidates.

- Label: [doc]
- Source: [01-tree-build-ci.md](../../expert/mesa/01-tree-build-ci.md), "9. Releases and stable branches"
- Staged at: `chain-inbox/2026-12-04-queue-mesa-link12/README.md:97`
- **one fact: fail.** It combines release cadence, branch timing, and candidate count, each independently stateable.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### SBD91

> The release manager alone pushes to X.Y, while picks are staged on rebased staging/X.Y branches.

- Label: [doc]
- Source: [01-tree-build-ci.md](../../expert/mesa/01-tree-build-ci.md), "9. Releases and stable branches"
- Staged at: `chain-inbox/2026-12-04-queue-mesa-link12/README.md:99`
- **one fact: fail.** Who pushes and how picks are staged are separate claims that could each stand alone.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### SBD93

> Backport-to: YY.N nominates that branch and newer branches; Backport-to: * or Cc: mesa-stable nominates every branch.

- Label: [doc]
- Source: [01-tree-build-ci.md](../../expert/mesa/01-tree-build-ci.md), "9. Releases and stable branches"
- Staged at: `chain-inbox/2026-12-04-queue-mesa-link12/README.md:101`
- **one fact: fail.** The YY.N scope and wildcard or Cc scope are distinct claims that could stand alone.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### SBD94

> Stable commits require merging in main first, bug-fix scope, no regression, independent review, and hardware performance numbers when applicable.

- Label: [doc]
- Source: [01-tree-build-ci.md](../../expert/mesa/01-tree-build-ci.md), "9. Releases and stable branches"
- Staged at: `chain-inbox/2026-12-04-queue-mesa-link12/README.md:102`
- **one fact: fail.** The line combines multiple independent acceptance criteria.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### SBD95

> Turnip is built only when vulkan-drivers contains freedreno, and the freedreno sub-directory is entered last after every required generated header exists.

- Label: [doc]
- Source: [01-tree-build-ci.md](../../expert/mesa/01-tree-build-ci.md), "Invariants"
- Staged at: `chain-inbox/2026-12-04-queue-mesa-link12/README.md:103`
- **one fact: fail.** The build condition and subdirectory ordering are separate claims.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### SBD101

> On arm64, Meson setup without driver options selects intel, panfrost, and asahi in addition to other drivers; these require LLVM and the CL compiler.

- Label: [doc]
- Source: [01-tree-build-ci.md](../../expert/mesa/01-tree-build-ci.md), "Pitfalls"
- Staged at: `chain-inbox/2026-12-04-queue-mesa-link12/README.md:109`
- **one fact: fail.** It combines driver selection and their LLVM/compiler requirements as separate claims.
- Judged in run 47420291326 on 2026-12-04, model mai-code-2-flash, prompt j4
- First listed here: 2026-12-05

### SBD106

> CI adds -D werror=true, -Wl,--fatal-warnings, and Soong warnings, and builds with GCC and clang.

- Label: [doc]
- Source: [01-tree-build-ci.md](../../expert/mesa/01-tree-build-ci.md), "Pitfalls"
- Staged at: `chain-inbox/2026-12-04-queue-mesa-link12/README.md:114`
- **one fact: fail.** It combines warning settings with a separate claim about which compilers CI uses.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### SBD110

> The A750 job does not cover Adreno 830, and no job covers KGSL.

- Label: [doc]
- Source: [01-tree-build-ci.md](../../expert/mesa/01-tree-build-ci.md), "Pitfalls"
- Staged at: `chain-inbox/2026-12-04-queue-mesa-link12/README.md:118`
- **one fact: fail.** It combines separate claims about Adreno 830 coverage and KGSL coverage.
- **agrees with the chain: cannot tell.** A candidate mentions a different recipe tested on Adreno 830, not whether the A750 job covers it.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### SBD111

> A Fixes: reference to a commit that landed on main after a branch point does not nominate that commit for the branch; Backport-to: is not read by resolve_nomination().

- Label: [doc]
- Source: [01-tree-build-ci.md](../../expert/mesa/01-tree-build-ci.md), "Pitfalls"
- Staged at: `chain-inbox/2026-12-04-queue-mesa-link12/README.md:119`
- **one fact: fail.** It combines two independently reportable claims: Fixes nomination and Backport-to handling.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### SBD112

> Builds with b_lto=true have been refused since commit cb571550cc6; bug reports from LTO builds are not acted upon.

- Label: [doc]
- Source: [01-tree-build-ci.md](../../expert/mesa/01-tree-build-ci.md), "Pitfalls"
- Staged at: `chain-inbox/2026-12-04-queue-mesa-link12/README.md:120`
- **one fact: fail.** It combines build refusal with separate guidance about bug reports.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### SBD116

> On 18 November 2026, Mesa reworked Vulkan entry-point generator options in commit edc15313ddb; vulkan_gen_beta_arg is the new form.

- Label: [doc]
- Source: [01-tree-build-ci.md](../../expert/mesa/01-tree-build-ci.md), "In flux at the pin"
- Staged at: `chain-inbox/2026-12-04-queue-mesa-link12/README.md:124`
- **one fact: fail.** It combines the options rework and the new form of the generator option.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

## pool (17)

### PD17

> 

- Label: -
- Source: (none)
- Staged at: `chain-inbox/pool/DATES.md:22`
- **one fact: fail.** It combines the repository’s 404 status with a separate citation count.
- **faithful to its source: fail.** The excerpt reports 404 for the API endpoint, not the GitHub page URL in the line.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### PD18

> 

- Label: -
- Source: (none)
- Staged at: `chain-inbox/pool/DATES.md:23`
- **one fact: fail.** It combines repository disappearance, HTTP status, and research citation count.
- **faithful to its source: cannot tell.** The 404 matches, but the citation count and date are absent.
- Judged in run 47420291326 on 2026-12-04, model mai-code-2-flash, prompt j4
- First listed here: 2026-12-05

### PD21

> 

- Label: -
- Source: (none)
- Staged at: `chain-inbox/pool/DATES.md:25`
- **one fact: fail.** It combines repository disappearance, HTTP status, and research citation count.
- **faithful to its source: cannot tell.** The 404 matches, but the citation count and date are absent.
- Judged in run 47420291326 on 2026-12-04, model mai-code-2-flash, prompt j4
- First listed here: 2026-12-05

### PD22

> 

- Label: -
- Source: (none)
- Staged at: `chain-inbox/pool/DATES.md:26`
- **one fact: fail.** It combines repository disappearance, HTTP status, and research citation count.
- **faithful to its source: cannot tell.** The 404 matches, but the citation count and date are absent.
- Judged in run 47420291326 on 2026-12-04, model mai-code-2-flash, prompt j4
- First listed here: 2026-12-05

### PD29

> 

- Label: -
- Source: (none)
- Staged at: `chain-inbox/pool/DATES.md:32`
- **agrees with the chain: fail.** Candidate D16.2 gives 2 December, while the line and source give 3 December.
- **faithful to its source: cannot tell.** The excerpt confirms v1.4.2-prerelease and 3 December, but not the comparative count.
- Judged in run 47420291326 on 2026-12-04, model mai-code-2-flash, prompt j4
- First listed here: 2026-12-05

### PD30

> 

- Label: -
- Source: (none)
- Staged at: `chain-inbox/pool/DATES.md:33`
- **one fact: fail.** It reports a count and five separate release tags and dates.
- **faithful to its source: cannot tell.** The excerpt confirms only the 3 December release, not the other four releases.
- Judged in run 47420291326 on 2026-12-04, model mai-code-2-flash, prompt j4
- First listed here: 2026-12-05

### PD7

> gamehublite/gamehub-oss was archived (read-only): no more releases or fixes will come from it. https://github.com/gamehublite/gamehub-oss (2026-12-04)

- Label: [doc]
- Source: https://github.com/gamehublite/gamehub-oss
- Staged at: `chain-inbox/pool/README.md:13`
- **faithful to its source: fail.** The excerpt identifies slickdaddyy as the owner, not gamehublite.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### PD13

> WinNative-Emu/Drivers was archived (read-only): no more releases or fixes will come from it. https://github.com/WinNative-Emu/Drivers (2026-12-04)

- Label: [doc]
- Source: https://github.com/WinNative-Emu/Drivers
- Staged at: `chain-inbox/pool/README.md:19`
- **faithful to its source: fail.** The excerpt confirms archiving but does not establish read-only access or that no releases or fixes will come.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### PD14

> WinNative-Emu/WinNative was archived (read-only): no more releases or fixes will come from it. https://github.com/WinNative-Emu/WinNative (2026-12-04)

- Label: [doc]
- Source: https://github.com/WinNative-Emu/WinNative
- Staged at: `chain-inbox/pool/README.md:20`
- **faithful to its source: fail.** The excerpt confirms archiving but does not establish read-only access or that no releases or fixes will come.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### PD17

> NotRexed/Hookshot is gone: https://github.com/NotRexed/Hookshot answers HTTP 404. The research cites it 2 times (2026-12-04)

- Label: [doc]
- Source: https://github.com/NotRexed/Hookshot
- Staged at: `chain-inbox/pool/README.md:23`
- **one fact: fail.** It combines the repository’s 404 status with a separate citation count.
- **faithful to its source: fail.** The excerpt reports 404 for the API endpoint, not the GitHub page URL in the line.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### PD18

> Rinto02/RE5-Android-Recomp is gone: https://github.com/Rinto02/RE5-Android-Recomp answers HTTP 404. The research cites it 1 times (2026-12-04)

- Label: [doc]
- Source: https://github.com/Rinto02/RE5-Android-Recomp
- Staged at: `chain-inbox/pool/README.md:24`
- **one fact: fail.** It combines repository disappearance, HTTP status, and research citation count.
- **faithful to its source: cannot tell.** The 404 matches, but the citation count and date are absent.
- Judged in run 47420291326 on 2026-12-04, model mai-code-2-flash, prompt j4
- First listed here: 2026-12-05

### PD19

> shamonj03/BananaNative is gone: https://github.com/shamonj03/BananaNative answers HTTP 404. The research cites it 1 times (2026-12-04)

- Label: [doc]
- Source: https://github.com/shamonj03/BananaNative
- Staged at: `chain-inbox/pool/README.md:25`
- **one fact: fail.** It combines repository disappearance, HTTP status, and research citation count.
- **faithful to its source: cannot tell.** The 404 matches, but the citation count and date are absent.
- Judged in run 47420291326 on 2026-12-04, model mai-code-2-flash, prompt j4
- First listed here: 2026-12-05

### PD20

> Wick3dPhant0m/BananaNativeFork is gone: https://git.eden-emu.dev/Wick3dPhant0m/BananaNativeFork answers HTTP 404. The research cites it 1 times (2026-12-04)

- Label: [doc]
- Source: https://git.eden-emu.dev/Wick3dPhant0m/BananaNativeFork
- Staged at: `chain-inbox/pool/README.md:26`
- **one fact: fail.** It combines repository disappearance, HTTP status, and research citation count.
- **faithful to its source: cannot tell.** The 404 matches, but the citation count and date are absent.
- Judged in run 47420291326 on 2026-12-04, model mai-code-2-flash, prompt j4
- First listed here: 2026-12-05

### PD21

> wiki/doitsujin is gone: https://github.com/wiki/doitsujin answers HTTP 404. The research cites it 1 times (2026-12-04)

- Label: [doc]
- Source: https://github.com/wiki/doitsujin
- Staged at: `chain-inbox/pool/README.md:27`
- **one fact: fail.** It combines repository disappearance, HTTP status, and research citation count.
- **faithful to its source: cannot tell.** The 404 matches, but the citation count and date are absent.
- Judged in run 47420291326 on 2026-12-04, model mai-code-2-flash, prompt j4
- First listed here: 2026-12-05

### PD22

> xlulx/DroidDeck-Proton is gone: https://github.com/xlulx/DroidDeck-Proton answers HTTP 404. The research cites it 1 times (2026-12-04)

- Label: [doc]
- Source: https://github.com/xlulx/DroidDeck-Proton
- Staged at: `chain-inbox/pool/README.md:28`
- **one fact: fail.** It combines repository disappearance, HTTP status, and research citation count.
- **faithful to its source: cannot tell.** The 404 matches, but the citation count and date are absent.
- Judged in run 47420291326 on 2026-12-04, model mai-code-2-flash, prompt j4
- First listed here: 2026-12-05

### PD29

> GameNative has 1 release newer than the research knows (v1.4.1, 25 Nov 2026): v1.4.2-prerelease (3 Dec 2026)  https://github.com/utkarshdalal/GameNative/releases/tag/v1.4.2-prerelease (2026-12-04)

- Label: [doc]
- Source: https://github.com/utkarshdalal/GameNative/releases/tag/v1.4.2-prerelease
- Staged at: `chain-inbox/pool/README.md:35`
- **agrees with the chain: fail.** Candidate D16.2 gives 2 December, while the line and source give 3 December.
- **faithful to its source: cannot tell.** The excerpt confirms v1.4.2-prerelease and 3 December, but not the comparative count.
- Judged in run 47420291326 on 2026-12-04, model mai-code-2-flash, prompt j4
- First listed here: 2026-12-05

### PD30

> GameNative proton-wine has 5 releases newer than the research knows (proton-11.0-2-20261120, 20 Nov 2026): proton-11.0-3-20261203 (3 Dec 2026), proton-11.0-3-20261201 (1 Dec 2026), proton-11.0-3-20261130 (30 Nov 2026), proton-11.0-3-20261127 (27 Nov 2026), proton-11.0-3-20261126 (26 Nov 2026)  https://github.com/GameNative/proton-wine/releases/tag/proton-11.0-3-20261203 (2026-12-04)

- Label: [doc]
- Source: https://github.com/GameNative/proton-wine/releases/tag/proton-11.0-3-20261203
- Staged at: `chain-inbox/pool/README.md:36`
- **one fact: fail.** It reports a count and five separate release tags and dates.
- **faithful to its source: cannot tell.** The excerpt confirms only the 3 December release, not the other four releases.
- Judged in run 47420291326 on 2026-12-04, model mai-code-2-flash, prompt j4
- First listed here: 2026-12-05
