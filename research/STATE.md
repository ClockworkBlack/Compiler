# Current state: what is true now, what is done, what is open

The project's working memory. `CLAUDE.md` loads this file into every Claude session, so keep it short and current: change a line when a fact changes, and move detail into the reports. Where this file and an older report disagree, this file wins; where a newer measurement on the phone disagrees with this file, the measurement wins and this file gets fixed.

**Last updated:** 3 December 2026: Rockstar Support's article on the Steam key read (from the owner's PDF; chain D8.26, L8.13), which puts a key check in Valve's Steam client before Steam Support; every chain link checked at its sources, the 08:05 session's record restored to the manifest, and the stale statements found fixed (table below). No result on the phone changed; the last one is from 2 December (the DirectX 12 probe passed on Wine 7014).

## The phone (from its own logs)

- Galaxy Z Fold 7, SM-F966U1, **16 GB** (MemTotal 15,103 MiB). Snapdragon 8 Elite for Galaxy, Adreno 830, top GPU step 1,200 MHz. No root, no cooler.
- **Android 16 (SDK 36)**, Qualcomm driver 512.800.39 (`0x80320027`). Not Android 17: reports 08–11 assumed it wrongly (07 only raised it as a possibility). One UI 9 / Android 17 exists for the model and is not installed. **Do not update** until a cool-start baseline exists: updates are one-way and a new driver empties Banana Native's pipeline cache.
- The owner plays and reads on the phone and uses a Chromebook (ChromeOS Linux) with wireless adb.
- **Read by `f7 doctor` on 2 Dec:** firmware `F966U1UES5AYJ3` (build `BP2A.250605.031.A3`, bootloader revision 5: One UI 8.0, Android 16); 14.7 GB visible to Android; CPU policy0 = cpu0–5 up to 3,532 MHz, policy6 = cpu6–7 up to 4,473 MHz; panel modes 120, 80, 60, 48, 30, 24 and 10 Hz; the skin sensor's SEVERE threshold is **45.0 °C** (thermal status none, skin 37.8 °C at the time). The GPU clock and `max_map_count` are not readable over adb on this firmware, so GPU clocks come only from Banana Native's own five-second lines. The phantom-process limit is still on (Developer options › **Disable child process restrictions** is off). Installed: official Banana Native is `dev.bananative.android` 0.3.54, the F7 build `dev.nxnative.android.f7`, GameNative `app.gamenative` 1.4.1, Dolphin 2603a.
- **Samsung's CPU ceiling for Banana Native at thermal status 0 is 1,996 / 1,958 MHz on this phone too** (2 Dec 14:39 log, headroom 0.82), with brief 2,227 / 2,246.
- **Not read yet:** the full heat table (`adb shell dumpsys thermalservice`: the light and moderate lines, cool and right after a session), the refresh rate with each app in front, whether RAM Plus is compressed RAM or storage (`/proc/swaps`; Banana Native's own memory lines on 1 Dec already read 20,480 MiB of swap and call it zram, which points to compressed RAM).

## Each game

| Game | Where it stands | Next step |
|---|---|---|
| GTA V Legacy (GameNative) | **Blocked by the account, not by code.** Rockstar's own launcher works with F7 Wine 7013 and asks for an activation code. Steam has issued no CD key for this copy (`steam-cdkey`: `Fail` for 271590 and 3240220, 1 Dec) | Owner: first, in Valve's own Steam client with Legacy installed, look under Library, right-click the game, Manage › CD Key; if it is empty, Properties... › Installed Files › Verify integrity of game files, restart Steam and look again (Rockstar Support's own steps; this copy has only ever been installed by GameNative). If still none, ask Steam Support for the Legacy CD key. Starting the game on a Windows PC is no known fix: the one report of this message (Windows 11) was cleared only by redeeming Steam's key in Rockstar's launcher |
| GTA V Enhanced (GameNative) | Never launched. **The DirectX 12 probe passed on Wine 7014** (2 Dec, 15:38): feature level 12_0 is real, not claimed; tiled resources work; the present test runs at 60 per second; no ray tracing or mesh shaders (`kit/wine/results/2026-12-02-d3d12-probe-1.txt`). The probe cannot show whether `d3d12core.dll` loads before the first device, the check that stopped Enhanced on a Mac | Download Enhanced (about 105 GB) and set its container as in `kit/wine/ENHANCED.md` step 4, with its stop rules |
| Ocarina, Switch 2 (Banana Native) | Four sessions on 1 Dec, **all started hot** (thermal status 2, 2, 3 and 4). A fifth on build 4 (2 Dec 14:39) started at status 0 but warm (headroom 0.72, plugged in, folded, 8 GB in swap) and reached status 2 at 122 s **still at the title screen**, heated by the prewarm compiles (45 % of the CPU time), the cable and swapping. In play at status 2: light views 15–24 fps, dense views 8–11 fps; scaled by the GPU clock to 1,200 MHz that is about 30 and 20 fps, as expected [inferred]. So no cool-start result yet. Build 3 has no log | Report 12's run A: one logged session from a cool start on build 4 with Automatic settings off. Before it: restart, unplug, open the phone, let the title screen finish its one-off warm-up ("prewarm: N of N pipeline keys"), cool again until `f7 heat check` passes, then play |
| NFL Street Reborn (Dolphin) | Nothing run on the phone | `f7 nfl prepare`, then Dolphin 2609b or newer |
| Ship of Harkinian (native) | Nothing run on the phone | Its target is 60 fps |

## Fixes, and whether they work

**F7 Wine** (`kit/wine/`, GameNative's Proton 11.0-2 arm64ec plus our patches):
- **The launcher works on the phone (7013).** Shown to be needed: only exact (TSO) memory ordering in `Launcher.exe` itself, which patch 0009 gives it (7012, 7013). What each patch has shown is in `kit/wine/README.md` (checked against the device runs and the source code, 3 Dec).
- **Seen doing what it was made for, need untested:**
  - 0001, a real Wine bug (the lowercase drive letter behind error 433; still in upstream Wine). From 7006 on, 0005 hands the service an upper-case letter first, so 0001's code no longer runs for the launcher;
  - 0003, SHA-256 on the CPU's ARMv8 instructions: the signature check took 152 ms. The 0.3–0.5 s before was read with Wine's traces on, so the two are not like for like, and no run showed the check was the fault;
  - 0005, image names and debug registers as on Windows (7006).
- **In the working build, need untested:** 0006 and 0008 (`services.exe` passes every FEX setting on; services get FEX's exact values). Wine already keeps the variables that point FEX at its files, and GameNative 1.4.1 writes a FEX file for `RockstarService.exe` with the TSO settings on, so the service most likely had exact ordering all along (read in both projects' code, not measured).
- **7014 has run on the phone** (the DirectX 12 probe, 2 Dec; downloadable on the phone from the prerelease `f7-proton-11.0-2-arm64ec-7014-run46`). The launcher has not been run on it, so 0010 (Wine's own Direct3D for the launcher's window) is still unproven; 0011 and 0012 are graphics and message-box logging.
- **Diagnostic-only:** 0002, 0004, 0007, 0011, 0012. A lean build for playing has not been made (open item 6).
- **Container variable `STEAMHOST_LAUNCH_PARAMS`:** works. It replaces GameNative's stand-in with Rockstar's real launcher.

**GameNative F7 patches** (`kit/gamenative/patches/`, 0001–0004): none has a recorded run on the phone. An APK of all four (`GameNative-F7-3686bc9`, side by side as `app.gamenative.f7`) was built and signed with the owner's key on 2 Dec and handed over; the workflow now leaves each APK on `refs/builds/gamenative-f7`. They apply to GameNative `c1dc119`, and 0001's 13 Kotlin tests pass with the heat step at 0.80 (workflow run 46923284038, 2 Dec). 0004 (Show CD key) has never run anywhere; its command-line twin `kit/tools/steam-cdkey` ran and got `Fail`. So installing the F7 build would not get past activation: Show CD key asks Steam the same question, and the F7 app cannot open the game the official app installed.

**Banana Native F7 build 3** (`banana/`): v0.3.54 plus upstream #629, #776, #661, #697 and our patches 0001–0014, built in CI on 2 Dec (0001–0013 first; 0014, the notice at a warm start, in the next run). No log yet.

**Banana Native F7 build 4** adds patch 0015, **Settings › Automatic settings** (off by default): in open areas or while the phone is warm the game holds 20 fps and, in Ocarina, sets Draw distance Medium (Short when warm) with Fog Light, then gives the player's settings back after 30 s calm. Keep it off for run A and the flicker A/B. Its APK is on `refs/builds/banana-f7`, which every push under `banana/` rebuilds from the same patches; not run on the phone.

**Kit** (`kit/`): 160 tests pass (7 of them check that `chain/` stays traceable and that every data line carries a label). `f7 heat log | check | wait` reads Banana Native logs and checks for a cool start. `f7 bench` now gives the late-frame floor verdict of FPS report 07 (strict, practical, fail or void, per minute); the other gaps of open item 5 remain.

## Decisions already made (do not reopen without new evidence)

- **Architecture:** a thin shell plus separately updated apps (GameNative, Banana Native, Dolphin, native ports), not one combined app (report 11).
- **Do not build:**
  - a new Wine, Proton, JIT or translator;
  - a `com.tencent.ig` package disguise;
  - a Triforce or HOOKSHOT-ARM NDK port, or a Vortek rebuild (there is no source);
  - an `onTrimMemory` profile, a mesh dispatch merge, or an Anka alias port (Banana Native already has the alias).
- **Start cool, every session.** A run that starts at thermal status 2 or more is void. Never test back to back. Measure unplugged over wireless debugging.
- **GTA V:**
  - cap 30 from the first minute with GameNative's FPS limiter; 40 is only an experiment;
  - the game's VSync off, Automatic FPS reduction off;
  - leave ntsync, Multiblock and TSO on.
- **Ocarina:**
  - only 60, 30 and 20 are real caps; 30 in light scenes, 20 before open areas;
  - Keep GPU clock up off (it adds heat), frame generation off while proving a floor.
- **Honest targets:**
  - GTA V Legacy 30;
  - Ocarina 30 in light scenes, 20 outdoors (needs airflow or a cooler for 30 minutes);
  - NFL Street 60.
  - None is proven on this phone yet.

## Open items, in order

1. **Read the phone once, cool:** `doctor` done (2 Dec, above); still `adb shell dumpsys thermalservice`. This gives the real headroom thresholds, which show whether GameNative patch 0001's heat step at 0.80 and the start check's marks (headroom 0.70, battery 35 °C) are right.
2. **Ocarina run A** on build 4 with Automatic settings off, then the flicker A/B (`banana/README.md`, "Testing the flicker": two spots and a rule), which decides whether Keep cave walls stays on by default in the build after it.
3. **GTA V:** the Legacy key (owner): Rockstar's steps in Valve's Steam client first (install, Manage › CD Key, verify files, restart; chain L8.13), then the Steam Support request. The DirectX 12 probe passed, so next is the Enhanced download and its first start (`kit/wine/ENHANCED.md` steps 3–5).
4. **Upstream reports:** two GameNative issues are written and ready in `kit/gamenative/upstream-report-gta5-activation.md` (A: what Rockstar's launcher needs under the arm64ec Proton, TSO for `Launcher.exe` and Wine's own Direct3D; B: Activation Required). Nothing has been filed: filing is the owner's call. Patch 0001 has not been sent to Wine.
5. **Kit floor test:** the late-frame verdict is done (`f7kit/stats.py` `floor_test`, 2 Dec). The other gaps of `research/fps/07-proving-a-30-fps-floor.md` section 3, checked on 3 Dec: partly closed, 2 (no `--floor`, the manifests' `targets` unread, `--minutes` still 10) and 4 (a cable on a full battery still passes; `bench` does not wait to cool); open, 3 (thermal rule), 5 (power sign and unit), 6 (clamp reads in `bench`), 7 (A/B on late frames), 8 (a second frame source, refresh, memory) and 9 (the heat tool and the floor in one run); closed, 10 (old manifest values).
6. **Lean F7 Wine build:** first a launcher run on 7014 (it proves 0010 and that the container-wide `WINEDLLOVERRIDES` can go; `WINE_F7_SERVICE_FEX=inherit` in a second run would test 0008). Then 0009 plus whichever of 0001, 0003, 0005, 0006, 0008 and 0010 are kept, without the diagnostics. The patches build on each other (0008, 0009 and 0011 change 0002's file, 0012 writes through 0002's log, 0009 changes 0004's), so they must be remade, and the lean build needs its own launcher run.
7. **Not investigated:** Steam Type *Normal* exits about 2 s after updating Steamworks Common Redistributables (`kit/gamenative/upstream-report-gta5-activation.md`, "Related").
8. **Unmeasured on this phone:** cool-down time, folded against open, a fan or a cooler, the Samsung CPU ceiling, and the GPU work per frame outdoors on a cool phone (report 12, section 8).
9. **Banana Native's key change:** the next official release installs as a new app under the new team's key. Back up saves and export the pack first.

## Stale statements fixed on 2 December 2026

What newer work overturned, and where it was corrected. If you find another, fix it and add a row.

| File | Said | Now |
|---|---|---|
| `research/fps/01-action-plan.md`, `research/fps/05-frame-pacing-frame-generation-upscaling.md` | Official Banana Native is `dev.nxnative.android` | `dev.bananative.android`, as installed on the owner's phone (`f7 doctor`, 2 Dec) |
| `kit/manifests/gtav-legacy.json` | Cap 40, adaptive on, "VSync Half locks 30 fps", a `cap` test with 40 as the base | Cap 30, adaptive off, 40 only as the `cap` experiment's arm B; VSync Half is half the presentation rate; low-priority notes on the `sync`, `fast-yield`, `fex-cache`, `cores`, `dxvk` and `power-control` tests |
| `kit/manifests/oot-switch2.json`, `templates/switch2-runner.json`, `kit/watch/projects.json`, `kit/colab/banana-pack.ipynb` | Banana Native at `moceure` (GitHub or Forgejo); caps 60/30/20/15; `gpu-clock` credited to Swap2-Native; Settings > Share log | `git.eden-emu.dev/Wick3dPhant0m/BananaNative` (the address the F7 build already downloads from); real caps 60/30/20; `gpu-clock` is an Odin 3 measurement of a switch that adds heat; game page > Storage > Share log |
| `kit/README.md`, `kit/f7kit/cli.py` | Measure over USB, not Wi-Fi; Settings → Share log | Wireless debugging, unplugged; the game page's Share log |
| `kit/gamenative/README.md` | Official app: adaptive cap on, limiter 40 | Limiter 30, adaptive off |
| `kit/gamenative/patches/0001`, `kit/f7kit/ladder.py` | Heat step at headroom 0.85 | 0.80 until the Fold 7's thresholds are read; the tests that used 0.8 as "below the step" now use 0.77 |
| `kit/wine/ENHANCED.md` | VKD3D 2.14.1, FEX preset Performance, "Legacy reaches 60 fps", launcher works on 7014 | VKD3D 3.1 (the ARM fix for Enhanced is in it), the Intermediate preset, no frame-rate promise, stop rules; the launcher worked on 7013 |
| `kit/wine/README.md` | Install step: FEXCore preset Denuvo | Performance, as in the working 7013 run |
| `kit/gamenative/upstream-report-gta5-activation.md` | Error 433 is why the service rejects every message | Two issues: what the launcher needed (FEX settings for the service, TSO and Wine's Direct3D for `Launcher.exe`, the 433 fix), and activation, which the genuine launcher cannot do either |
| `kit/wine/ENHANCED.md` | Turnip may lack the sparse memory that tiled resources need, so 12_0 may be only claimed | On the Fold 7's driver, tiled resources work and 12_0 is real (probe, 2 Dec); the Adreno 740 report stays as context |
| Reports 01–11 | Android 17, 40 fps caps, Keep GPU clock up helps, and so on | Each now opens with a dated note listing its claims that later work overturned, taken from the corrections log in `README.md`; the text below it is unchanged |

## Stale statements fixed on 3 December 2026

What checking every chain link at its sources found, and where it was corrected. Each overturned claim also has a row in the corrections log of `README.md`; each chain link keeps its old lines, marked.

| File | Said | Now |
|---|---|---|
| This file | Patches 0006, 0008 and 0009 "the actual cure"; 0001 "was needed"; 0005 unproven; 0003 "0.3–0.5 s to 152 ms"; for Legacy, try a start through Steam on a Windows PC; PR #1's record "already in `oot-switch2.json`"; "reports 07–11" assumed Android 17 | Only the launcher's TSO (0009) is shown to be needed; 0001, 0003 and 0005 seen working and 0006 and 0008 in the build, their need untested; the two times are not like for like; a PC start is no known fix (the one report needed the key); the merge dropped the record, now restored; reports 08–11 (07 raised it) |
| `chain/` links 1–8 | Links 1–4 from summaries, 5–8 from the device results; D6.3, D6.7, D8.7, D8.8, L8.2 as written; D8.11 | Every line checked at its source; those lines replaced by D6.11, D6.12, D8.15, D8.17 and L8.8, D8.11 withdrawn; new lines D5.18–D5.37, D6.11–D6.24, D8.15–D8.25, C5.7–C5.10, C6.5, C8.5 and O9.10 |
| `kit/manifests/oot-switch2.json` | No record of the 08:05 session; at 23:30 "gameplay 0.5-6.8 fps" and "1.1-4.4 GB"; "52-62 draws a 300-frame window skipped"; Kokiri 26–30 fps as "upstream's measurements" | The record restored as the first `results` entry (void as a target test: it started at status 2); a scene load at 3.8–6.8 and the 3D scene at 2.8–4.6 fps, 1.1–4.3 GiB; running totals of 52 and 62; the wiki's figure (the game note's test gave 22–25.6) |
| Report 12 (README, 01, 02, 07; evidence L1, L4, L6, W4, W6, W10–W12) | Starts at status "2, 2, 4"; swap "+7.6 GiB in 150 s", "7.8" and "4.4 GiB"; cooling "1.1 °C a minute for two minutes"; light scenes held 30 at every status; "525 MHz" in a menus-only run; the old build plan; commit `020f15e` | 2, 2, 3, 4; +7,818 MiB from the first frame to 131 s, the game's own 4,421 MiB; 1.3 °C a minute for 106 s, then flat; only menus did; 443–660 MHz; builds 3 and 4 as built; `b0de0dd` |
| FPS 01–05, 07 and README; `banana/README.md`; the build 3 analysis | At status 4 "3D scenes 0.5–6.8 fps"; menus "27.7–30.2 at every status"; "build 4" decides Keep cave walls; a PC start "an untested route"; a bare Xiaomi kept 0.69–0.74, so 41–43 fps; VSync Half under DXVK "a frame limit"; the kit "does not count late frames" | A scene load at 3.8–6.8 and the 3D scene at 2.8–4.6 (the 0.5 window held a trip out of the app); about 30 (27.7–30.2 at status 4); the build after the A/B; no known fix; 0.7–0.8 with its cooling unstated, 38–43; each frame presented twice; the kit's floor verdict since 2 Dec |
| `research/objects/` 01–03 and README; `banana/README.md`; the build 3 analysis | 52–62 draws skipped per 300 frames; overflows dropped houses and plants in 1, 5 and 4 frames; objects "golden for a frame"; the logged builds had the mist fix; S25 logs on "the Fold 7's `0x80320040`"; patch 0006 "5 → 0, 7 → 1"; log3 not stored; L1131 p50 118.6 ms; blended draws always skipped; the flicker A/B at one spot | Running totals; 1, 5 and 4 submissions, objects not logged; the owner's own words; #662 came with build 3; that driver is the S25's; 0, 1 and 1; stored; 27.4 ms; at Performance they wait; two spots and a decision rule |
| Reports 01, 02, 05–08, 11 and FPS 04 | Crowd data "self-reported"; Turnip V38 the default; the Thor's pin +15% and GPU clock +15–22% like for like; Jet Force Gemini's PR "leaving 560"; Banana 26–30 against 18 fps "in the same test", Turnip 1.5–2×; Anka #16 not for the Fold 7; frame generation's 14.7 the project's own; the Fold 7's driver "most likely `0x80320040`"; K1r0h's FEX-2611.1-xla | Recorded sessions; V30 the default; TSO was off from that run on and a pin gained 3%; about 560 of 6,900 lines, about 640 not broken down; 22–25.6 against 18 (about 1.2–1.4×, Adreno 840), 1.5–2× is the wiki's; it may apply; a player's Xiaomi; `0x80320027`; the K1r0h/FEX-xla pre-release |
| Wine README, `ENHANCED.md`, GameNative README, the upstream report, `steam-cdkey` README, `gtav-legacy.json` | The service "ran on FEX defaults" and "answers only under" exact settings; two "Fourth run" entries and impossible UTC times; 7014 "not run"; the override "no longer needed" on 7014; a build "one to three hours"; Enhanced "activated through the Steam link"; no key "is not a fault"; `untested-on-fold7`; the Performance preset with no word on play | The service most likely had TSO all along (both projects' code); one fourth run, on the phone's clock; 7014 ran the probe only; untested; about an hour, then 7–9 minutes; should be, untested; ask Steam Support; `blocked-on-fold7`; Intermediate for play. The patches' own comments (0006's header, 0008, 0009) still say it: they get remade with the lean build |
| `kit/README.md`, `cli.py`, `doctor.py`, `gtav-legacy.json`, `templates/switch2-runner.json` | Android 17 "needs" PR #2520; Ocarina's A/B without `cave-walls`; `bench --strict` exits 4 on FAIL; Banana's valid caps 60/30/20/15 | "Prefer" it, the safe choice; with `cave-walls`; on fail or void; 60/30/20 (the menu offers 60/45/40/30/20) |
| `README.md` corrections log; 16 patch files | Builds credited to "09, 10"; "reports 01–11 and the kit have not yet been edited"; `Date:` lines in local time | The reports that made each claim; each report's dated note and the kit's fixes; UTC |

## Housekeeping

- **The chain of thought** (`chain/`, 3 Dec): the research as nine links of data, logic and conclusions, loaded into every session next to this file. Links 1–4 were checked line by line against reports 01–08 and 11, and links 5–8 against the phone's stored log, the device results and the sources behind them (3 Dec); each row cites where it was read. This file stays the authority on what is true now; the chain shows why.
- **One branch.** Every branch up to 2 December 16:00 is merged, and session `ccr-61bde192-5ivz6k` (build 4, the floor verdict, the GameNative and Wine hand-overs) was merged on 2 December evening; and the default branch `claude/fold7-research` holds it all, so new sessions start with this file. The old session branches were left in place, unchanged.
- **Open PR #1** (`claude/oot-fold7-first-session`): its merge on 2 Dec kept the default branch's copy of `oot-switch2.json` and so dropped the PR's session record; the record was restored on 3 Dec (the first `results` entry, without the log's file name), so the PR can now be closed.
- **Privacy.** The repository is public. On 2 December evening the history of every branch was rewritten (git filter-repo, force-pushed with leases) so that no commit holds the 23:30 Ocarina log's dump file name, its signer fingerprint or its time zone; commit hashes before that date changed. Still to do by the owner on GitHub: the prerelease tag `f7-proton-11.0-2-arm64ec-7014-run46` points at an old commit (tag writes are blocked for Claude sessions): delete that release and its tag, and a session can publish 7014 again; GitHub Support can purge cached old commits and PR #1's old head. Not covered by that rewrite (found 3 Dec): the local UTC offset in the dates of the commits of 30 November and 1 December, and in the `Date:` lines of 16 patch files. Those lines read UTC since 3 Dec; older commits keep them, and changing history takes another rewrite and force-push, the owner's call. Local times written next to public Actions times also narrow the zone down.
- **Ground rules:**
  - no game binaries, assets, dumps, keys, caches or generated code in the repository;
  - every Fold 7 claim that is not from the phone's own logs names the device it came from.
