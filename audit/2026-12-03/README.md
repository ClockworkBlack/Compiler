# Audit of the research, 3 December 2026

An audit of the research as it stood on the night of 3 December 2026. It covers every chain line against the reports, logs and code it cites, the top pages against the chain, and the kit that will record the next data. It asks four things of each part:
- **accuracy:** does each line say what its source says?
- **extensiveness:** what is missing?
- **thoroughness:** are the sources, labels and corrections kept as the project's rules ask?
- **depth:** how far is it from what a top expert in that field would write?

Ten reviewers each took one to three chain links (files 01–10). They checked every data line against the source it cites, then the logic, conclusions, settings, builds and open items, and what the sources hold that the chain lacks. An eleventh checked STATE.md, the README and the chain's spine against the chain (file 11), and a twelfth part was counted by script (file 00). Each reviewer's main findings were read again at the sources before anything here or in the research changed.

## The result first

- **The research is accurate.** 829 data lines were checked against their sources.
  - 749 match, 48 drift slightly and 1 was wrong: D16.36, which said patch 0005 acts only for Steam Type Normal. It is corrected.
  - 31 could not be checked offline: they cite only upstream code, kernel mirrors or web pages, or their only record in the repository is a copy of the line itself.
  - None is unsupported.
  - Six upstream dates and facts were also checked live on the web, and all six match.
- **The conclusions are mostly sound, but several claim more than their data.** 75 of the 549 logic and conclusion lines, about 1 in 7, have a problem. One standing conclusion had to be downgraded: C5.13, that Samsung's 2.0 GHz CPU cap is "policy, not heat" (finding 2 below). None overturns a decision. Typical cases:
  - a point estimate with no error bar;
  - a "Held" grade given before the event;
  - a rule that its own test cannot check.
- **The weak point is readiness, not truth.**
  - 13 of the 19 links are within 80 bytes of their size limit, link 18 exactly at it. That includes links 5, 7 and 18, where Ocarina run A's data must go.
  - About a quarter of the data lines cannot be opened from the chain.
  - Two kit faults would have hidden the very things the next runs depend on; both are fixed (below).
  - Several first-run steps that the chain itself concludes were missing from STATE.md; they are in it now.
- **Against the top 1% of experts:** close in reading code and logs, short in three places:
  - error bars on derived numbers;
  - the CPU side of the heat budget;
  - measurement on the phone. No session has yet started cool, so every frame-rate decision is still a desk decision.

  The section "Expert depth" gives the detail.

## Ratings, by discipline

Out of 5. "Drift" means a small difference from the source, such as a lost hedge, a label or a date; "wrong" means the source says otherwise.

| File | Links | Data lines | Match | Drift | Wrong | Not checkable offline | Logic and conclusions with a problem | Depth | Accuracy | Extensiveness | Thoroughness |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [01](01-routes-ports-build.md) | 1, 2, 4 | 103 | 98 | 2 | 0 | 3 | 8 of 79 | 4 | 4 | 3 | 4 |
| [02](02-ocarina-runner-banana.md) | 3, 18 | 73 | 64 | 7 | 0 | 2 | 5 of 63 | 4 | 4 | 4 | 4 |
| [03](03-heat-and-phone.md) | 5, 10 | 111 | 99 | 7 | 0 | 5 | 9 of 75 | 4 | 4 | 3 | 4 |
| [04](04-picture-and-floor.md) | 6, 7 | 72 | 66 | 3 | 0 | 3 | 14 of 56 | 4 | 4 | 4 | 3 |
| [05](05-gta-v-and-wine.md) | 8, 13 | 103 | 89 | 7 | 0 | 7 | 3 of 59 | 4 | 4 | 3 | 4 |
| [06](06-gpu-and-driver.md) | 11 | 52 | 46 | 6 | 0 | 0 | 11 of 38 | 4 | 4 | 4 | 4 |
| [07](07-turnip.md) | 12 | 75 | 71 | 4 | 0 | 0 | 7 of 35 | 4 | 4 | 4 | 4 |
| [08](08-dxvk-and-vkd3d.md) | 14, 15 | 88 | 78 | 3 | 0 | 7 | 6 of 61 | 4 | 4 | 4 | 4 |
| [09](09-gamenative.md) | 16, 17 | 95 | 87 | 6 | 1 | 1 | 6 of 54 | 4 | 4 | 4 | 3 |
| [10](10-dolphin-ports-next-data.md) | 19 (and 9) | 57 | 51 | 3 | 0 | 3 | 6 of 29 | 3 | 4 | 3 | 4 |
| [11](11-cross-consistency.md) | the top pages | 58 claims in STATE.md | 43 | 9 | 4 | 2 out of date | | | 4 | 5 | 4 |
| [00](00-mechanical.md) | all, by script | 829 | | | | | | | | | |

File 11 rates usefulness 3. File 10 rates link 9's readiness for the next data 3.

## The findings that matter most

All were read again at their sources. **Fixed** means changed in this audit's commits; the rest wait in the fix queue below.

### High

1. **The chain is full** ([00](00-mechanical.md), section 1).
   - 13 links are within 80 bytes of their 57,344-byte limit.
   - Run A's data has nowhere to go in links 5, 7 and 18 without trimming or a continuation link.
   - Decide this before run A (queue item 1).
2. **C5.13's "policy, not heat" was not shown** ([03](03-heat-and-phone.md) 1).
   - C5.13 said Samsung holds the app's CPU at 1,996 / 1,958 MHz even at thermal status 0, as "policy, not heat".
   - Both status-0 readings, this phone's and a Galaxy S25+'s, sat near headroom 0.8, a skin of about 39.5 °C. The same pair came at status 4, headroom 1.04–1.05 (the 23:30 log, lines 1444–1574). Evidence W3-1 says the caps follow skin temperature.
   - STATE leaned on it: "a cooler cannot lift the status-0 CPU ceiling".
   - **Fixed:** C5.13 is Provisional, and L5.20, L5.27 and STATE no longer call the cap policy. Run A's first lines test it (O9.2): the same pair at headroom 0.70 or less means a ceiling for the app; a higher one means heat set it.
3. **Run A's "1 December settings" were two sets** ([03](03-heat-and-phone.md) 4).
   - The 08:05 session used Draw distance 150 with Fog Light; the 23:30 session left Draw distance to the game (its log, line 398).
   - Upstream measured 21.6 fps with the game's own distance against 26.5 at 150, on an Adreno 840 phone, so the choice moves the result.
   - **Fixed:** O9.2 and the proof plan's run A row name the 08:05 settings, the one full record. The owner can choose otherwise.
4. **Nothing records the screen, the case, the stand or the room** ([03](03-heat-and-phone.md) 2, 3).
   - Brightness alone costs about 0.9–1.5 W against a budget of 3–4 W (report 12, 06). The proof plan's rule 6 asks for all four; no chain line or session record has them.
   - `f7 heat check` passes with a USB cable in (only a note), though the plan's rule 2 says unplugged.
   - **Fixed:** O9.2 asks for the four to be written down. **Queued:** the kit to read brightness at the start, and the cable rule.
5. **GTA V Enhanced's first start rests on parts nobody has run** ([05](05-gta-v-and-wine.md) 1, [09](09-gamenative.md) 1, [11](11-cross-consistency.md) 2).
   - GameNative's own pull request lists Enhanced as "wired but never run", and the one user report stopped at "Please run GTA using Rockstar Games Launcher".
   - The fallback, Rockstar's own launcher, needs open item 6's run on Wine 7014 first, which needs no download.
   - The child-process limit is still on.
   - Five settings are unrecorded, among them **Auto-apply known config**, which can replace a new container's settings at its first launch.
   - **Fixed:** in STATE.md (the Enhanced row) and the chain (new D8.48; C8.4). **Queued:** a step in `kit/wine/ENHANCED.md`.
6. **Legacy's next step needs a computer that no line records** ([11](11-cross-consistency.md) 1, [01](01-routes-ports-build.md) 1).
   - Rockstar's CD-key steps run in Valve's client on a computer for now (chain L8.18).
   - NFL Street's disc patch and a stream fallback need a PC too, while the only computer on record is a Chromebook.
   - **Fixed:** STATE's Legacy row. **Queued:** record which computers there are.
7. **The Legacy container is still in its launcher-diagnosis state** ([11](11-cross-consistency.md) 3, [09](09-gamenative.md) 2, [05](05-gta-v-and-wine.md) 4).
   - It runs FEXCore Preset Performance, which turns TSO off. STATE said "leave TSO on".
   - **Fixed:** STATE now says to set Intermediate for play. Intermediate is untried with the launcher, whose window timed out with every TSO setting on for every program.
8. **The kit would have misread the warm-up that run A waits for** ([02](02-ocarina-runner-banana.md) 1).
   - `f7 heat log` took the warm-up's end line, and its "record dropped" lines, for the start line, and set the key and thread counts to 0.
   - **Fixed** (`cb325a9`), with a test: it now reports whether the warm-up finished.
9. **A freeze over one second never reached the floor verdict** ([04](04-picture-and-floor.md) 2).
   - FPS 07's method counts gaps over 1 s apart as loads and pauses, so a run with a 4.6 s freeze in play could read "strict".
   - **Fixed:** `8db1c65` made the verdict name the gaps, and on 4 Dec the owner decided that a freeze fails the floor: any interval over 1 s after minute 1 now fails the verdict. **Queued:** a list of every gap, and a minimum frame count for a judged minute (file 04).
10. **The flicker A/B's rule cannot see the zero hold work** ([04](04-picture-and-floor.md) 1).
    - Patch 0007 counts "lost" on the true count, before the hold acts; its separate "held" counter is the one that moves.
    - **Queued:** the rule in D6.19, D6.20, L6.8, B6.1 and `banana/README.md` should read "held". The patch is right.
11. **The DXVK ladder changes two things in one step** ([08](08-dxvk-and-vkd3d.md) 1).
    - Going from gplasync 2.7.1-1 to plain 3.1.1 changes the version and drops async together, which the manifest's own note rejects for the old arm B.
    - Its loss rule also waits for an unreleased Mesa change, before the packages GameNative already lists have been used to find the cause.
    - **Queued.**
12. **The GPU clock "comes only from apps' logs" was claimed from one refused file** ([06](06-gpu-and-driver.md) 1).
    - Only `gpuclk` was tried. Perfetto's `power/gpu_frequency`, which KGSL emits, is untried, though the Adreno 830 report's section 6 describes it.
    - **Fixed:** C11.5 is Provisional; STATE says "for now".
13. **NFL Street's 60 fps is judged by GPU heat alone** ([10](10-dolphin-ports-next-data.md) 1).
    - Dolphin runs the emulated CPU on one host thread, and this phone's own log shows the CPU capped at 1,996 / 1,958 MHz even at thermal status 0, on a warm phone (C5.13).
    - Link 19 never names that ceiling, and `f7 bench` reads only the current clock, not the cap.
    - **Queued.** STATE now calls 60 "a target with no basis yet".
14. **1.4.2 brings new wrapper archives at its first game launch** ([11](11-cross-consistency.md) 4).
    - Test 6 has to run again, and "keep GTA V in the official app" stops working once that app is on 1.4.2.
    - **Fixed** in STATE.

### Medium (selected)

- **Link 9's record of predictions graded too kindly** ([10](10-dolphin-ports-next-data.md) 3).
  - O13.10 and O12.11 were graded "Held" before their events; O10.9 and O11.10 on Galaxy S25 sources.
  - O18.8's prediction was written after its answer, then rewritten.
  - **Fixed:** regraded (held 3, not yet decidable 4, partly held 2, failed 3, report readings overturned 4, no prediction made 4).
- **Run A's frame-rate figures have no error bar** ([06](06-gpu-and-driver.md) 2).
  - The recorded ranges (86–118 ms of GPU time at 443–607 MHz) scale to 32–60 ms at 1,200 MHz, or 17–31 fps. The chain says 38–45 ms, which needs per-line pairs the repository does not hold.
  - Even 22–26 fps is under L7.2's break-even of about 38 fps for a sustained 20 cap.
  - **Queued:** L11.3, C11.6, C7.1.
- **The Ocarina Turnip gap is quoted at its worst** ([02](02-ocarina-runner-banana.md) 2). D18.13 leaves out the 22 Nov reading of 19.4–20.8 fps, which puts the gap near 1.1×, not 1.9×. **Queued.**
- **The licence plan misses the packer stage** ([02](02-ocarina-runner-banana.md) 4). The stage's libraries (Python, the shader translator, SPIRV-Tools, Capstone) are copied as binaries from the official APK, and their source and notices are not covered. **Queued:** STATE item 11.
- **The DirectX 12 A/B's counting rule leaves one pair** ([07](07-turnip.md) 2).
  - "Count each arm's second run" of A, B, A, B leaves one pair, while C12.3 asks for "both pairs".
  - No run length is given either; `f7 bench` defaults to 10 minutes.
  - **Queued.**
- **V30's 128-wide waves fail every subgroup test on an Adreno 830** ([07](07-turnip.md) 1). The link's own data call the fix free (L12.5), yet Enhanced starts on 128. Starting on V30 with 64-wide waves is the owner's call; the probe of both comes first. **Queued.**
- **`f7 ab` and `f7 repeat` start anyway after 15 minutes of cooling** ([04](04-picture-and-floor.md) 5); every A/B rule assumes cool starts. **Queued.**
- **The DirectX 12 probe can already name its driver** ([08](08-dxvk-and-vkd3d.md) 2). With `DXVK_LOG_LEVEL=info`, its `f7d3d12probe_dxgi.log` should carry DXVK's adapter block (L14.20), which would show the driver the probe ran on; C15.1 says none is named. **Queued:** a line in `kit/wine/ENHANCED.md` step 2.
- **The GPU clock floor helped a cool Galaxy Z Fold 8** ([03](03-heat-and-phone.md) 5). The runner's fixed floor (v0.3.54's default) was faster there, 26–29.5 against 21 fps, and slower on a warm one (W8-2) [other]; C5.2 leaves it out. L5.22's "nothing read so far disagrees" also leaves out that the status clears late as the phone cools (report 12/01, section 8). **Queued:** O9.5's expectation and L5.22.
- **D13.24 was deleted on 3 Dec** ([05](05-gta-v-and-wine.md)). Nothing rests on it and no ID was reused, but the chain's rule is to keep and mark. **Queued:** put it back as Withdrawn.
- **A local clock time stands next to a public Actions run** ([05](05-gta-v-and-wine.md)) in `kit/wine/README.md`'s device runs, which narrows the time zone. STATE's privacy note already covers the class. **Queued, owner's call.**

Each file lists its other findings, its fix queue and what lay outside its scope.

## What this audit changed

| Commit | What |
|---|---|
| `00889c0` | The chain reader counts a page's text and prints forward slashes, so the kit's tests pass on Windows (they had failed there on every push since `7a42393`) |
| `cb325a9` | `f7 heat log` reads the warm-up's end line on its own |
| `8db1c65` | `f7 bench`'s floor verdict names the intervals over 1 s it left out |
| 4 Dec, on top of `988014b` | `f7 bench` and `f7 report` fail the floor on any interval over 1 s after minute 1 (the owner's decision); `kit/README.md`, FPS 07, chain D7.14 and C7.6, STATE.md and STALE-FIXED.md follow |
| `87bf337` | STATE.md; the chain (D8.48 new; C5.13, L5.20, L5.27, C8.4, C11.5, L11.6, D16.36, O17.5, O9.2; link 9's record); report 12's run A row; `chain/README.md`'s spine and tracing table; three stale rows in `README.md`; and STALE-FIXED.md's newest table, which lists every statement changed |

No build input was changed: not `banana/patches/`, `pins.env`, `picks.tsv`, `banana/scripts/`, or the GameNative and Wine patches.

## Checked live on the web (6 of 6 match)

| Claim in the chain or STATE | Source read on 3 Dec | Result |
|---|---|---|
| Wine 12.0-rc1 and the code freeze on Friday 4 Dec; 12.0 about mid-January | Alexandre Julliard's "Code freeze" post on wine-devel, 4 Nov 2026 | Matches |
| Mesa 27.0.0-rc1 on 13 Jan 2027, the release about 3 Feb | docs.mesa3d.org, release calendar | Matches |
| Mesa 26.3.0 (9 Nov) has the KGSL zero-timeout fix | docs.mesa3d.org, 26.3.0 release notes: "tu/kgsl: Prevent indefinite wait times for 0 timeout waits" | Matches |
| Dolphin 2609b is the newest release | dolphin-emu.org/download ("Second hotfix for 2609") | Matches |
| Google Play's 16 KB page-size rule | developer.android.com, "Support 16 KB page sizes" | Matches |
| Last year's Wine dates, behind "a date that has held four years running" | winehq.org news: 11.0-rc1 on 5 Dec 2025, 11.0 on 13 Jan 2026 | Matches |

## Ready for the next data?

| The next data | Ready | Not ready |
|---|---|---|
| Open item 1: thresholds, adb session, Vulkan report | The 2 Dec doctor session already holds the thresholds and the GPU reads (STATE, open item 1) | `f7 doctor` lacks `ro.gfx.driver.*`, vkjson, the other GPU clock files and Perfetto ([06](06-gpu-and-driver.md) 4); a missing file reads as a refused one |
| Run A (Ocarina, cool start) | `f7 heat check` and `heat log`, now with the warm-up's end line; `f7 bench`'s floor verdict, which now fails on an interval over 1 s; O9.2 now names the settings, what to write down and how its first lines test C5.13 | No room in links 5, 7 and 18 ([00](00-mechanical.md)); `--minutes` still defaults to 10 where a verdict needs 21; the settings line, the cache-read line and the refresh lines are not read ([02](02-ocarina-runner-banana.md) 5); the kit reads no brightness, and a USB cable passes the start check ([03](03-heat-and-phone.md) 2, 3) |
| The flicker A/B | Build 4 and patch 0007's counters | The rule reads "lost", not "held" ([04](04-picture-and-floor.md) 1) |
| GTA V Enhanced's first start | The DirectX 12 probe; `kit/wine/ENHANCED.md`'s stop rules | No Enhanced manifest. `winediag` does not know `GTA5_Enhanced.exe` ([05](05-gta-v-and-wine.md) 2). Nothing reads GameNative's exported run file ([00](00-mechanical.md)). The steps before the start are now in STATE, but not yet in ENHANCED.md |
| GTA V driver and DXVK A/Bs | `f7 ab` and the manifest's arms | The kit's launches force V30 and drop typed variables in `env` arms: start them by hand (D8.47). The DXVK ladder's second step changes two things ([08](08-dxvk-and-vkd3d.md)) |
| NFL Street | `f7 nfl prepare`; Dolphin's menu paths | Nothing records the game's own frame rate. `f7 bench` counts presented frames ([10](10-dolphin-ports-next-data.md) 2). The CPU cap is not sampled |

The calendar of future-dated claims, re-checked when each day comes, is in [00](00-mechanical.md), section 6. The first is tomorrow: Wine 12.0-rc1 on 4 Dec.

## Expert depth: how far from the top 1%

The reviewers rated depth 4 of 5 in nine of ten disciplines, and 3 for Dolphin and the ports.

**Where the research already works at a specialist's level:**
- **It reads the code under each claim.**
  - The KGSL clock floor is followed into the kernel (D11.50), and the cooling maps and revision tables in three Samsung kernel releases (D11.46–D11.49).
  - The Android loader's present modes are read in its code (D11.28–D11.30), and the 1 Dec log's bit masks are decoded (D11.21).
- **The searches are exhaustive.** The search for Wine's error 433 covered all 773 open merge requests and Valve's three branches (D13.37, D13.38).
- **The method is careful.**
  - The cool-start rule, the per-minute late-frame floor and "a pass makes a driver eligible, not better" (C12.3).
  - Labels on every data line; overturned lines kept with what they said; predictions written before their tests; an exam graded at the sources.

**Where a top specialist would go further:**
1. **Error bars.**
   - Derived figures are given as points: the GPU time scaled by clock (L11.3), "1.9×" for Turnip against the system driver (D18.13), and #142's "+35 %" from a run taken hot.
   - A specialist would carry a range, and would note that the GPU's memory clock rises 3.1× from 443 to 1,200 MHz while its core clock rises 2.7×. Bandwidth-bound passes can therefore gain more than the clock scaling predicts, and waits inside a submission gain nothing ([06](06-gpu-and-driver.md)).
2. **The CPU side of the heat budget.**
   - The CPU cap of about 2.0 GHz read at status 0 (C5.13) is measured only on a warm phone, and whether it is Samsung's ceiling for the app or heat is not yet shown ([03](03-heat-and-phone.md) 1). Either way it is not carried into Dolphin, where one emulated CPU thread sets the speed, or into GTA V, which is paced by its main thread.
   - `f7 bench` samples the CPU's current clock but not its cap.
3. **Observability.**
   - The Perfetto GPU-frequency route, vulkan.gpuinfo.org's Adreno 830 reports and AOSP's own display-timing layer were missed or not used ([06](06-gpu-and-driver.md), [02](02-ocarina-runner-banana.md)).
   - The display-timing layer means Turnip in Banana Native would get the same pacing tool as the system driver.
4. **Platform rules.**
   - Explicit broadcasts between apps do not need one signing key, and a certificate pin adds less than D4.29 claims ([01](01-routes-ports-build.md)).
   - Under GPLv3 the Corresponding Source has to stay available even if upstream's server goes. Banana Native's first GitHub home is already gone ([01](01-routes-ports-build.md), [02](02-ocarina-runner-banana.md)).
5. **Measurement.**
   - Nothing has yet been measured from a cool start, and no GTA V session has reached gameplay. Every frame-rate target is still a desk decision; link 9 says so plainly ("no prediction has yet met a new measurement on the phone").
   - This is the gap that matters most, and only the phone can close it.

The reviewers' expert notes come partly from their own knowledge, with a confidence level on each. They are leads to check, not facts; each file marks which is which.

## Fix queue, in order

Owner means a decision or a step on the phone; session means work a Claude session can do from the repository.

| # | Who | What | From | State |
|---|---|---|---|---|
| 1 | Owner, then session | Room for run A's data: continuation links (5b, 7b, 18b) or move detail from full links into their reports. Decide before run A | [00](00-mechanical.md) | Done (8 Dec): continuation files `NNb-*-continued.md` for links 4, 5, 7, 8 and 10–19 |
| 2 | Session | `kit/wine/ENHANCED.md`: before the first start, Disable child process restrictions on, read the five settings, Auto-apply known config off or checked after the launch; the stand-in risk and the fallback through open item 6; one probe run per driver with `DXVK_LOG_LEVEL=info`, to name the driver | [05](05-gta-v-and-wine.md), [08](08-dxvk-and-vkd3d.md), [09](09-gamenative.md), [11](11-cross-consistency.md) | Open: a kit edit, not in the 8 Dec fold (the chain carries it: {{ours:S17.34}}, O12.1, O9.4) |
| 3 | Owner | Run open item 6 (Rockstar's launcher on Wine 7014, no override) before the 105 GB Enhanced download: it decides the fallback | [05](05-gta-v-and-wine.md) | Open (owner) |
| 4 | Owner | Say which computers there are (Windows PC, Mac, Chromebook only?): Legacy's CD-key steps, NFL Street's disc patch and the stream fallback depend on it | [01](01-routes-ports-build.md), [11](11-cross-consistency.md) | Open (owner); C1.3, C1.10 and STATE's Legacy row now say none is recorded |
| 5 | Session | The flicker A/B's rule: judge the hold by "held", not "lost" (D6.19, D6.20, L6.8, B6.1, `banana/README.md`) | [04](04-picture-and-floor.md) | Done (8 Dec): D6.19, D6.20, L6.8, B6.1, `banana/README.md`; build 3's analysis keeps its old wording as the plan's history |
| 6 | Session | The kit: `--minutes` default to 21 or more for a verdict; read the CPU caps (`scaling_max_freq`) beside the clocks; at the start, the screen brightness and `sys.siop.level`, and a USB cable that is charging as a FIX; a reader for GameNative's exported run file; an Enhanced manifest; `winediag` to know `GTA5_Enhanced.exe` and the `dll.load`, `msgbox.show` and `fex_tso` events | [00](00-mechanical.md), [03](03-heat-and-phone.md), [05](05-gta-v-and-wine.md), [10](10-dolphin-ports-next-data.md) | Open: kit code; the caps, brightness, SIOP and power-source parts are written down as {{ours:B5.4}}, the runner's thresholds as {{ours:B5.5}} |
| 7 | Session | The DXVK ladder: an async step that changes only the version (gplasync 3.1.1-1 exists), and a loss rule that tries the listed packages first (L14.15, L14.21, C14.4, the manifest); S14.3's "any version" and S14.5's missing tiler-hang history | [08](08-dxvk-and-vkd3d.md) | Done (8 Dec): L14.15, L14.21, C14.4, S14.3, S14.5, D14.6, O14.6, STATE item 3; the manifest's `dxvk` arms are a kit edit, left open (B14.3 says so) |
| 8 | Session | The driver A/B: one uncounted warm-up per new driver, then four counted runs; a run length in O12.2 | [07](07-turnip.md) | Done (8 Dec): O12.2, C12.3 |
| 9 | Session | NFL Street: carry C5.13's CPU ceiling into L19.9, C19.6, O19.3 and O9.9; read the game's own frame rate before setting `--target` | [10](10-dolphin-ports-next-data.md) | Done (8 Dec), with {{ours:C5.17}} (C5.13's replacement): {{ours:D19.58}}, L19.9, C19.6, O19.2, O19.3, O9.9, C7.4 |
| 10 | Session | Heat: O9.5's expectation with W8-2 (the floor faster on a cool Fold 8); L5.22 with the late clearing; S5.2's "play open" reason, which is the resting model; once run A has read it, C5.13 and the kit's name for the pair (`heat.py`, `heatlog.py`) | [03](03-heat-and-phone.md) | Done (8 Dec): {{ours:D5.87}}, C5.2, O9.5, L5.22, S5.2, {{ours:S5.6}}, L5.25, L7.22, O7.1, links 1, 2 and 10, the spine. Left: the kit's name for the pair (`heat.py`, `heatlog.py`) |
| 11 | Session | Error bars: L11.3 and C11.6 (32–60 ms from the recorded ranges), C7.1, D18.13 with the 22 Nov reading | [06](06-gpu-and-driver.md), [02](02-ocarina-runner-banana.md) | Done (8 Dec): {{ours:L11.28}}, {{ours:C11.13}}, L11.3, C11.6 (36–66 ms, memory 3.1× against 2.7×), C7.1, D18.13 (about 1.1× on 22 Nov), L18.3, S18.2, L3.20, O12.7, L12.16 |
| 12 | Session | Licence: the packer stage's sources and notices in B18.1 and D18.39; keep the source archive beside each APK (STATE item 11) | [02](02-ocarina-runner-banana.md), [01](01-routes-ports-build.md) | Done (8 Dec): {{ours:D18.55}}, {{ours:D18.56}}, B18.1, D18.39, L18.16, C18.6, STATE item 11 |
| 13 | Session | O18.2's expectation has a basis (about 3,469 keys; minutes per start, up to about 25 if the cache was lost); C3.7's four threads ran one compile at a time | [02](02-ocarina-runner-banana.md) | Done (8 Dec): O18.2 answered by {{ours:D18.51}}, C3.7, S18.12 |
| 14 | Session | `f7 ab` and `f7 repeat`: refuse to start warm, or mark such a run void, instead of starting anyway after 15 minutes | [04](04-picture-and-floor.md) | Open: kit code |
| 15 | Owner, done 4 Dec | A freeze over 1 s fails the floor: decided, and built into `stats.floor_test`. A load or a pause looks the same in the frame data, so a route keeps both out of minutes 2 on. Left from file 04: list every gap, and count a minute as judged only with enough frames | [04](04-picture-and-floor.md) | Done (4 Dec); the gap list and frame count are in L7.11, O9.6 |
| 16 | Session | Put D13.24 back as Withdrawn; mark D8.12 partly replaced by D15.37–D15.39; give the #142 rebuild a new `version_code` (7015), as the workflow's default is 7001 | [05](05-gta-v-and-wine.md) | Done (8 Dec): D13.24 restored as Withdrawn; D8.12 partly replaced; B13.1 records 7015 (the workflow and `kit/wine/README.md` already had it) |
| 17 | Owner | Privacy: the local clock times next to Actions run IDs in `kit/wine/README.md`'s device runs | [05](05-gta-v-and-wine.md) | Open (owner) |
| 18 | Session | Traceability: give the 139 short-name citations in links 1–8 a file link, so `f7 chain read` can open them | [00](00-mechanical.md) | Done (8 Dec): 152 Source cells linked; links 4, 5, 7, 8, 11, 14 and 18 moved whole sections into their continuations to stay in budget. Ten stay without a link: upstream code or URLs with no file here |
| 19 | Session | The rest of each file's fix queue, file by file | 01–11 | Done (8 Dec) but for the owner's calls and the kit: see below |

**Folded on 8 December 2026** (items 5, 7–13, 16, 18, 19, prepared in `chain-inbox/2026-12-08-audit-queue`, now deleted). Each staged edit was matched against the line as it stood after the 4 Dec runs, the measurement-gaps pass and the pool digest had been folded; edits whose old text had moved on were merged by hand. New IDs as taken: {{ours:D1.29}}, {{ours:D4.42}}, {{ours:D4.43}}, {{ours:D5.87}}, {{ours:D5.88}}, {{ours:S5.6}}, {{ours:S5.7}}, {{ours:B5.4}}, {{ours:B5.5}}, {{ours:D6.34}}, {{ours:D12.79}} (staged under another number), D13.24 (restored), {{ours:O13.11}}, {{ours:D14.45}}, {{ours:S17.34}}, {{ours:D18.55}} and {{ours:D18.56}} (staged under other numbers), {{ours:D19.58}}. Skipped, and why:
- Wine 12.0-rc1's tag (staged under its own number), C8.2's freeze clause, O13.10 and STATE item 4: the pool digest's fold had already done them ({{ours:D13.60}}); link 9's record already lists O13.10 as held.
- 11b, 11c, 19.03c, 19.04i, 19.06a's C11.5, 19.09i, 19.11f–h: already done by `87bf337` or the 4 Dec fold. The L16.4 clause of 19.09h went into {{ours:C16.12}}, as L16.4 is replaced.
- The STATE Enhanced row's "(as recorded …)" (19.05c): the row was rewritten since and already names V30.
- 19.07a (start Enhanced on V30 with 64-wide waves if its probe passes) and the [F7] label for other owners' Fold 7s (19.01s): the owner's calls, not drafted.
- 19.03m (no text drafted), 19.11i (`README.md` and `CLAUDE.md`), O18.8's first prediction (needs `80a7b11`'s text), the build 3 analysis's "lost" lines and every kit item (`heat.py`, `heatlog.py`, `bench.py`, `doctor.py`, `winediag.py`, `watch.py`, `nfl.py`, `stats.py`, the manifests, `.gitignore`, `kit/wine/ENHANCED.md`) and the reports' stale lines listed in the staged notes: left to their own sessions.

**Merge note (8 Dec):** the State column and the paragraph above were written on the line of work merged onto this repository's main line on 8 Dec (`audit/2026-12-08-merge/`). Its continuation files `NNb-*-continued.md` were not kept: their lines went onto this chain's numbered pages (`NN-name.2.md` and on), and each `{{ours:…}}` mark is replaced by the line's ID there.

## How this was done

- **The script part** ([00](00-mechanical.md)) used the chain's own reader: `f7 chain export`, `depth`, `weak`, `gaps`, `open --impact` and `check`.
- **The reviewers** worked read-only. Each wrote one file and reported back; none changed the research.
- **Every finding above** was read again at its source before this page or any research file changed: the chain line, the report section, the kit's code or the patch.
- **Web checks** went through a public web reader. Nothing personal was sent.
- **Before each commit**, the files were scanned for personal details: names, e-mail, serials, signer hashes, dump paths and time zones.
- **The kit's tests:** `cd kit/tests && F7_LOG_DIR=/tmp/f7-logs python3 -m unittest`. 177 passed when the audit's corrections were committed, and 183 pass after the 4 Dec floor change. `python3 kit/f7.py chain check` passes.
