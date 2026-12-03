# Current state: what is true now, what is done, what is open

The project's working memory. `CLAUDE.md` loads this file into every Claude session, so keep it short and current: change a line when a fact changes, and move detail into the reports. Where this file and an older report disagree, this file wins; where a newer measurement on the phone disagrees with this file, the measurement wins and this file gets fixed.

**Last updated:** 3 December 2026 (memory maps: what fills them and the limit, in [memory-maps/](memory-maps/README.md)).

## The phone (from its own logs)

- Galaxy Z Fold 7, SM-F966U1, **16 GB** (MemTotal 15,103 MiB). Snapdragon 8 Elite for Galaxy, Adreno 830, top GPU step 1,200 MHz. No root, no cooler.
- **Android 16 (SDK 36)**, Qualcomm driver 512.800.39 (`0x80320027`). Not Android 17: reports 07–11 assumed it wrongly. One UI 9 / Android 17 exists for the model and is not installed. **Do not update** until a cool-start baseline exists: updates are one-way and a new driver empties Banana Native's pipeline cache.
- The owner plays and reads on the phone and uses a Chromebook (ChromeOS Linux) with wireless adb.
- **Memory maps:** the limit per process is 65,530, by inference, and has not been read. Apps are refused the read (errno 13 in the log), and `adb shell` almost certainly too. The kernel uses 4 KiB pages with Android's 16 KB compatibility on, so Banana Native's map count includes at least 631 `[page size compat]` lines that are not maps: its percent reads about 1 point high, and the crash would come near 66,160 of its lines. Details and the facts file: [memory-maps/](memory-maps/README.md).
- **Not read yet:** the memory-map limit (`python3 kit/f7.py maps limit --probe f7-maplimit`; `cat` over adb is most likely refused), the heat thresholds (`adb shell dumpsys thermalservice`, cool and right after a session), the cpufreq core numbering, the refresh rate with each app in front, whether RAM Plus is compressed RAM or storage (`/proc/swaps`), and whether Samsung holds Banana Native's CPU near 2.0 GHz on a cool phone.

## Each game

| Game | Where it stands | Next step |
|---|---|---|
| GTA V Legacy (GameNative) | **Blocked by the account, not by code.** Rockstar's own launcher works with F7 Wine 7013 and asks for an activation code. Steam has issued no CD key for this copy (`steam-cdkey`: `Fail` for 271590 and 3240220, 1 Dec) | Owner: ask Steam Support for the Legacy CD key. Untested: starting the game once through Steam on a Windows PC |
| GTA V Enhanced (GameNative) | Never launched. **The DirectX 12 probe passed on Wine 7014** (2 Dec, 15:38): feature level 12_0 is real, not claimed; tiled resources work; the present test runs at 60 per second; no ray tracing or mesh shaders (`kit/wine/results/2026-12-02-d3d12-probe-1.txt`) | Download Enhanced (about 105 GB) and set its container as in `kit/wine/ENHANCED.md` step 4 |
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
- **Container variable `STEAMHOST_LAUNCH_PARAMS`:** works. It replaces GameNative's stand-in with Rockstar's real launcher.

**GameNative F7 patches** (`kit/gamenative/patches/`, 0001–0004): none has a recorded run on the phone. An APK of all four (`GameNative-F7-3686bc9`, side by side as `app.gamenative.f7`) was built and signed with the owner's key on 2 Dec and handed over; the workflow now leaves each APK on `refs/builds/gamenative-f7`. They apply to GameNative `c1dc119`, and 0001's 13 Kotlin tests pass with the heat step at 0.80 (workflow run 46923284038, 2 Dec). 0004 (Show CD key) has never run anywhere; its command-line twin `kit/tools/steam-cdkey` ran and got `Fail`.

**Banana Native F7 build 3** (`banana/`): v0.3.54 plus upstream #629, #776, #661, #697 and our patches 0001–0014. Built in CI; no log yet. The memory-map arena (#776) already works on the phone. In the 23:30 test build (`775548b`) it held 2,236 blocks at 95 s and refused none, about 4,500 maps saved. The count stood at 31,063 real maps (47 %), more than half of them Banana Native's own guest memory ([memory-maps/03](memory-maps/03-the-fold-7-map-budget.md)).

**Banana Native F7 build 4** adds patch 0015, **Settings › Automatic settings** (off by default): in open areas or while the phone is warm the game holds 20 fps and, in Ocarina, sets Draw distance Medium (Short when warm) with Fog Light, then gives the player's settings back after 30 s calm. Keep it off for run A and the flicker A/B.

**Kit** (`kit/`): 167 tests pass. `f7 maps log` reads a Banana Native log's memory maps without the lines that are not maps. `f7 maps limit` measures the phone's limit with the f7-maplimit probe (`kit/tools/maplimit`, built for the phone by the Kit tests workflow; it found the set limit exactly on two Linux machines and has not run on the phone). `f7 doctor` now reports a refused read of the limit as expected. `f7 heat log | check | wait` reads Banana Native logs and checks for a cool start. `f7 bench` now gives the late-frame floor verdict of FPS report 07 (strict, practical, fail or void, per minute); the other gaps of open item 5 remain.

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

1. **Read the phone once, cool** (5 min): `python3 kit/f7.py doctor`, `adb shell dumpsys thermalservice` and `python3 kit/f7.py maps limit --probe f7-maplimit` (the memory-map limit). This gives the real headroom thresholds, which show whether GameNative patch 0001's heat step at 0.80 is right.
2. **Ocarina run A** on build 4 with Automatic settings off (run `f7 maps log` on its log: no 30-minute map count with the arena exists on this driver), then the flicker A/B (`banana/README.md`, "Testing the flicker"), which decides whether Keep cave walls stays on by default.
3. **GTA V:** the Steam Support request for the Legacy key (owner). The DirectX 12 probe passed, so next is the Enhanced download and its first start (`kit/wine/ENHANCED.md` steps 3–5).
4. **Upstream reports:** two GameNative issues are written and ready in `kit/gamenative/upstream-report-gta5-activation.md` (A: the Rockstar launcher fixes; B: Activation Required). Nothing has been filed: filing is the owner's call. Patch 0001 has not been sent to Wine.
5. **Kit floor test:** done: the late-frame verdict (`f7kit/stats.py` `floor_test`, 2 Dec). Still open: the remaining gaps in `research/fps/07-proving-a-30-fps-floor.md` section 3 (a default floor from the manifest's `targets`, power sign and unit, charging check, clamp reads, A/B on late frames). The stale manifest values of its row 10 are fixed.
6. **Lean F7 Wine build:** the fixes (0001, 0003, 0006, 0008, 0009, 0010) without the diagnostic patches, once 7014 has run the launcher or a game on the phone.
7. **Not investigated:** Steam Type *Normal* exits about 2 s after updating Steamworks Common Redistributables (`kit/gamenative/upstream-report-gta5-activation.md`, "Related").
8. **Unmeasured on this phone:** cool-down time, folded against open, a fan or a cooler, the Samsung CPU ceiling, and the GPU work per frame outdoors on a cool phone (report 12, section 8). Also which driver objects own the `/kgsl-3d0` memory maps ([memory-maps/04](memory-maps/04-what-to-watch-and-measure.md) §3).
9. **Banana Native's key change:** the next official release installs as a new app under the new team's key. Back up saves and export the pack first.

## Stale statements fixed on 3 December 2026

| File | Said | Now |
|---|---|---|
| `research/fps/06-memory-and-platform-stability.md` §3.4 | The driver's host blocks fill the maps, "about 2.6 blocks of 64 KiB or more per pipeline", given as the Adreno 830's cause | 2.6 is the Odin 3's figure (driver 512.800.72), about 5 maps a pipeline without the arena. On the owner's phone with the arena: 0.63–1.19 arena blocks a pipeline, and Banana Native's own guest memory is the largest part (58 % at 95 s) |
| Same, §3.4 | "The kit's `doctor` tries `cat /proc/sys/vm/max_map_count` over adb"; open question: "the kit's `doctor`, if adb may read the file" | SELinux almost certainly refuses `adb shell` too. `f7 maps limit` measures the limit with the f7-maplimit probe, and `doctor` reports a refused read as expected |
| Same, §3.4 | The failures at "65,560-66,276 maps"; "9,000-11,000 small `/kgsl-3d0` maps whose owner is not measured" | Lines, not maps: 30–746 above 65,530, the size of a phone's `[page size compat]` lines. `/kgsl-3d0`: 3,613 at 95 s on the owner's phone, each one of the driver's GPU allocations with its own file; they followed image views at an area load; the owning object is still open |
| Same, §3.5, and every log's `memory maps: N of 65530` | Read as a count of maps | A count of lines: at least 631 of them on the Fold 7 are `[page size compat]` lines, not maps. `f7 maps log` takes them out |
| `kit/f7kit/doctor.py` | Printed whatever `cat` returned as the number of memory maps | Says when the read is refused (expected), and reports f7-maplimit's measurement once the probe is on the phone |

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

## Housekeeping

- **One branch.** Every branch up to 2 December 16:00 is merged, and session `ccr-61bde192-5ivz6k` (build 4, the floor verdict, the GameNative and Wine hand-overs) was merged on 2 December evening; and the default branch `claude/fold7-research` holds it all, so new sessions start with this file. The old session branches were left in place, unchanged.
- **Open PR #1** (`claude/oot-fold7-first-session`): its result is already in `oot-switch2.json`, so the PR can be closed.
- **Privacy.** The repository is public. On 2 December evening the history of every branch was rewritten (git filter-repo, force-pushed with leases) so that no commit holds the 23:30 Ocarina log's dump file name, the signer fingerprint or the time zone; commit hashes before that date changed. Still to do by the owner on GitHub: the prerelease tag `f7-proton-11.0-2-arm64ec-7014-run46` points at an old commit (tag writes are blocked for Claude sessions): delete that release and its tag, and a session can publish 7014 again; GitHub Support can purge cached old commits and PR #1's old head.
- **Ground rules:**
  - no game binaries, assets, dumps, keys, caches or generated code in the repository;
  - every Fold 7 claim that is not from the phone's own logs names the device it came from.
