# Current state: what is true now, what is done, what is open

The project's working memory. `CLAUDE.md` loads this file into every Claude session, so keep it short and current: change a line when a fact changes, and move detail into the reports. Where this file and an older report disagree, this file wins; where a newer measurement on the phone disagrees with this file, the measurement wins and this file gets fixed.

**Last updated:** 2 December 2026, late evening (report 13 and its 03: F7 Wine lacks GameNative's semaphore patch #142, confirmed inside the packages; the error-433 bug was never reported to WineHQ).

## The phone (from its own logs)

- Galaxy Z Fold 7, SM-F966U1, **16 GB** (MemTotal 15,103 MiB). Snapdragon 8 Elite for Galaxy, Adreno 830, top GPU step 1,200 MHz. No root, no cooler.
- **Android 16 (SDK 36)**, Qualcomm driver 512.800.39 (`0x80320027`). Not Android 17: reports 07–11 assumed it wrongly. One UI 9 / Android 17 exists for the model and is not installed. **Do not update** until a cool-start baseline exists: updates are one-way and a new driver empties Banana Native's pipeline cache. Also wait for a GameNative release (not prerelease) with PR #2520 that someone has run with custom drivers on an Adreno phone on Android 17. The shared library's own fix (liblinkernsbypass PR #6) is still unmerged (report 13).
- The owner plays and reads on the phone and uses a Chromebook (ChromeOS Linux) with wireless adb.
- **Not read yet:** the heat thresholds (`adb shell dumpsys thermalservice`, cool and right after a session), the cpufreq core numbering, the refresh rate with each app in front, whether RAM Plus is compressed RAM or storage (`/proc/swaps`), and whether Samsung holds Banana Native's CPU near 2.0 GHz on a cool phone. Also not read: the kernel (`adb shell uname -r`; a European Fold 7 on One UI 8.5 reports 6.6.98 with 4 KB pages) and whether `/dev/ntsync` exists (expected: no, so GameNative uses userspace ntsync; report 13).

## Each game

| Game | Where it stands | Next step |
|---|---|---|
| GTA V Legacy (GameNative) | **Blocked by the account, not by code.** Rockstar's own launcher works with F7 Wine 7013 and asks for an activation code. Steam has issued no CD key for this copy (`steam-cdkey`: `Fail` for 271590 and 3240220, 1 Dec) | Owner: ask Steam Support for the Legacy CD key. Untested: starting the game once through Steam on a Windows PC |
| GTA V Enhanced (GameNative) | Never launched. **The DirectX 12 probe passed on Wine 7014** (2 Dec, 15:38): feature level 12_0 is real, not claimed; tiled resources work; the present test runs at 60 per second; no ray tracing or mesh shaders (`kit/wine/results/2026-12-02-d3d12-probe-1.txt`) | Download Enhanced (about 105 GB) and set its container as in `kit/wine/ENHANCED.md` step 4. First run the probe once on **Turnip Gen8 V38** (step 5) and use V38 if it passes: V30 predates Mesa's 8 October fixes to how Turnip waits on the GPU, which matter for DirectX 12 (report 13). The ARM64EC hook fix Enhanced needs is in VKD3D 3.1 |
| Ocarina, Switch 2 (Banana Native) | Four sessions on 1 Dec, **all started hot** (thermal status 2, 2, 3 and 4), so none shows what a cool phone does. Banana Native F7 build 3 is built; no log from it yet | Report 12's run A: one logged session from a cool start on build 3 |
| NFL Street Reborn (Dolphin) | Nothing run on the phone | `f7 nfl prepare`, then Dolphin 2609b or newer |
| Ship of Harkinian (native) | Nothing run on the phone | Its target is 60 fps |

## Fixes, and whether they work

**F7 Wine** (`kit/wine/`, GameNative's Proton 11.0-2 arm64ec plus our patches):
- **Works on the phone (7013):**
  - patch 0001, a real Wine bug: the lowercase drive letter that caused error 433. Fixing it was needed, but not enough on its own;
  - patch 0003, SHA-256 on the CPU's ARMv8 instructions: the signature check went from 0.3–0.5 s to 152 ms;
  - patches 0006, 0008 and 0009, the actual cure: `services.exe` now passes the FEX settings on, and the launcher and its service get FEX's exact (TSO) memory ordering.
- **7014 has run on the phone** (the DirectX 12 probe, 2 Dec; downloadable on the phone from the prerelease `f7-proton-11.0-2-arm64ec-7014-run46`). The launcher has not been run on it, so 0010 (Wine's own Direct3D for the launcher's window) is still unproven; 0011 and 0012 are graphics and message-box logging.
- **Unproven:** 0005. Diagnostic-only: 0002, 0004, 0007, 0011, 0012. A lean build for playing, without the diagnostics, has not been made.
- **Base (report 13):** F7 builds 7001–7014 start from `a23e5548d1`, the commit the tag `proton-11.0-2-20261120` points at. GameNative built its own 20261120 release one commit later, from `63a44331fa`, which adds PR #142 (semaphore recycling, +35 % in a Unity game on an Odin 3). **So F7 Wine lacks #142.** A dry run applies all 12 patches and the build's own patches on `63a44331fa`, with no failure beyond one GameNative already has (not compiled). Confirmed inside the packages (report 13, 03):
  - GameNative's default `proton-11.0-2-arm64ec-13` (what GTA V's container ran until 1 Dec) is that release, identical except its version number;
  - its `ntdll.so` contains #142's switch `WINE_SEMAPHORE_RECYCLE`, and F7 7014's does not.
- **Container variable `STEAMHOST_LAUNCH_PARAMS`:** works. It replaces GameNative's stand-in with Rockstar's real launcher.

**GameNative F7 patches** (`kit/gamenative/patches/`, 0001–0004): none has a recorded run on the phone. An APK of all four (`GameNative-F7-3686bc9`, side by side as `app.gamenative.f7`) was built and signed with the owner's key on 2 Dec and handed over; the workflow now leaves each APK on `refs/builds/gamenative-f7`. They apply to GameNative `c1dc119`, and 0001's 13 Kotlin tests pass with the heat step at 0.80 (workflow run 46923284038, 2 Dec). 0004 (Show CD key) has never run anywhere; its command-line twin `kit/tools/steam-cdkey` ran and got `Fail`.

**Banana Native F7 build 3** (`banana/`): v0.3.54 plus upstream #629, #776, #661, #697 and our patches 0001–0014. Built in CI; no log yet.

**Banana Native F7 build 4** adds patch 0015, **Settings › Automatic settings** (off by default): in open areas or while the phone is warm the game holds 20 fps and, in Ocarina, sets Draw distance Medium (Short when warm) with Fog Light, then gives the player's settings back after 30 s calm. Keep it off for run A and the flicker A/B.

**Kit** (`kit/`): 153 tests pass. `f7 heat log | check | wait` reads Banana Native logs and checks for a cool start. `f7 bench` now gives the late-frame floor verdict of FPS report 07 (strict, practical, fail or void, per minute); the other gaps of open item 5 remain.

## Decisions already made (do not reopen without new evidence)

- **Architecture:** a thin shell plus separately updated apps (GameNative, Banana Native, Dolphin, native ports), not one combined app (report 11).
- **Do not build:**
  - a new Wine, Proton, JIT or translator;
  - a `com.tencent.ig` package disguise;
  - a Triforce or HOOKSHOT-ARM NDK port, or a Vortek rebuild (there is no source);
  - an `onTrimMemory` profile, or a mesh dispatch merge.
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

1. **Read the phone once, cool** (5 min): `python3 kit/f7.py doctor` and `adb shell dumpsys thermalservice`. This gives the real headroom thresholds, which show whether GameNative patch 0001's heat step at 0.80 is right.
2. **Ocarina run A** on build 4 with Automatic settings off, then the flicker A/B (`banana/README.md`, "Testing the flicker"), which decides whether Keep cave walls stays on by default.
3. **GTA V:** the Steam Support request for the Legacy key (owner). The DirectX 12 probe passed, so next is the Enhanced download and its first start (`kit/wine/ENHANCED.md` steps 3–5).
4. **Upstream reports:** two GameNative issues are written and ready in `kit/gamenative/upstream-report-gta5-activation.md` (A: the Rockstar launcher fixes; B: Activation Required). Nothing has been filed: filing is the owner's call. Patch 0001 has not been sent to Wine. Nobody else has reported or fixed the bug: no WineHQ bug or merge request, no wine-staging patch, no Valve Proton branch. Report 13's 03 has a draft for filing it, and WineHQ's 12.0 freeze is expected around 4–11 Dec.
5. **Kit floor test:** done: the late-frame verdict (`f7kit/stats.py` `floor_test`, 2 Dec). Still open: the remaining gaps in `research/fps/07-proving-a-30-fps-floor.md` section 3 (a default floor from the manifest's `targets`, power sign and unit, charging check, clamp reads, A/B on late frames). The stale manifest values of its row 10 are fixed.
6. **Lean F7 Wine build:** the fixes (0001, 0003, 0006, 0008, 0009, 0010) without the diagnostic patches, once 7014 has run the launcher or a game on the phone. Build it with `base_ref` `63a44331fa731813d55cea5f5e914c5995e4033b` so it keeps GameNative's semaphore patch #142 (report 13, 02 question 9), and run the launcher once on it.
7. **Not investigated:** Steam Type *Normal* exits about 2 s after updating Steamworks Common Redistributables (`kit/gamenative/upstream-report-gta5-activation.md`, "Related").
8. **Unmeasured on this phone:** cool-down time, folded against open, a fan or a cooler, the Samsung CPU ceiling, and the GPU work per frame outdoors on a cool phone (report 12, section 8).
9. **Banana Native's key change:** the next official release installs as a new app under the new team's key. Back up saves and export the pack first.

## Stale statements fixed on 2 December 2026

What newer work overturned, and where it was corrected. If you find another, fix it and add a row.

| File | Said | Now |
|---|---|---|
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
| `kit/wine/README.md` | A build of "the Wine that GameNative ships" (tag `proton-11.0-2-20261120`, commit `a23e5548d1`) | The tag points at `a23e5548d1`, but GameNative built its release from `63a44331fa` (adds PR #142); F7 builds lack #142. A dated correction note was added under the first paragraph (report 13) |
| `research/13-wine-proton/01-deep-research-report.md` | No `hybrid_patchable` fix for GTA V Enhanced in any vkd3d-proton release; the Enhanced workarounds start with x86-64 `dxgi`/`d3d12`; move containers to FEX gn-13 | Fixed in VKD3D 3.1; follow ENHANCED.md first; gn-9 to gn-13 only add code-map recording. The raw report opens with a note listing these; 02 has the checked answers |

## Housekeeping

- **One branch.** Every branch up to 2 December 16:00 is merged, and session `ccr-61bde192-5ivz6k` (build 4, the floor verdict, the GameNative and Wine hand-overs) was merged on 2 December evening; and the default branch `claude/fold7-research` holds it all, so new sessions start with this file. The old session branches were left in place, unchanged.
- **Open PR #1** (`claude/oot-fold7-first-session`): its result is already in `oot-switch2.json`, so the PR can be closed.
- **Privacy.** The repository is public. On 2 December evening the history of every branch was rewritten (git filter-repo, force-pushed with leases) so that no commit holds the 23:30 Ocarina log's dump file name, the signer fingerprint or the time zone; commit hashes before that date changed. Still to do by the owner on GitHub: the prerelease tag `f7-proton-11.0-2-arm64ec-7014-run46` points at an old commit (tag writes are blocked for Claude sessions): delete that release and its tag, and a session can publish 7014 again; GitHub Support can purge cached old commits and PR #1's old head.
- **Ground rules:**
  - no game binaries, assets, dumps, keys, caches or generated code in the repository;
  - every Fold 7 claim that is not from the phone's own logs names the device it came from.
