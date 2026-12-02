# Current state: what is true now, what is done, what is open

The project's working memory. `CLAUDE.md` loads this file into every Claude session, so keep it short and current: change a line when a fact changes, and move detail into the reports. Where this file and an older report disagree, this file wins; where a newer measurement on the phone disagrees with this file, the measurement wins and this file gets fixed.

**Last updated:** 2 December 2026 (all branches merged into one; research moved under `research/`).

## The phone (from its own logs)

- Galaxy Z Fold 7, SM-F966U1, **16 GB** (MemTotal 15,103 MiB). Snapdragon 8 Elite for Galaxy, Adreno 830, top GPU step 1,200 MHz. No root, no cooler.
- **Android 16 (SDK 36)**, Qualcomm driver 512.800.39 (`0x80320027`). Not Android 17: reports 07–11 assumed it wrongly. One UI 9 / Android 17 exists for the model and is not installed. **Do not update** until a cool-start baseline exists: updates are one-way and a new driver empties Banana Native's pipeline cache.
- The owner plays and reads on the phone and uses a Chromebook (ChromeOS Linux) with wireless adb.
- **Not read yet:** the heat thresholds (`adb shell dumpsys thermalservice`, cool and right after a session), the cpufreq core numbering, the refresh rate with each app in front, whether RAM Plus is compressed RAM or storage (`/proc/swaps`), and whether Samsung holds Banana Native's CPU near 2.0 GHz on a cool phone.

## Each game

| Game | Where it stands | Next step |
|---|---|---|
| GTA V Legacy (GameNative) | **Blocked by the account, not by code.** Rockstar's own launcher works with F7 Wine 7013 and asks for an activation code. Steam has issued no CD key for this copy (`steam-cdkey`: `Fail` for 271590 and 3240220, 1 Dec) | Owner: ask Steam Support for the Legacy CD key. Untested: starting the game once through Steam on a Windows PC |
| GTA V Enhanced (GameNative) | Never launched. Wine 7014 and the DirectX 12 probe are built and not run | Run the probe (about 10 min, `kit/wine/ENHANCED.md`) before the 105 GB download |
| Ocarina, Switch 2 (Banana Native) | Four sessions on 1 Dec, **all started hot** (thermal status 2, 2, 3 and 4), so none shows what a cool phone does. Banana Native F7 build 3 is built; no log from it yet | Report 12's run A: one logged session from a cool start on build 3 |
| NFL Street Reborn (Dolphin) | Nothing run on the phone | `f7 nfl prepare`, then Dolphin 2609b or newer |
| Ship of Harkinian (native) | Nothing run on the phone | Its target is 60 fps |

## Fixes, and whether they work

**F7 Wine** (`kit/wine/`, GameNative's Proton 11.0-2 arm64ec plus our patches):
- **Works on the phone (7013):**
  - patch 0001, a real Wine bug: the lowercase drive letter that caused error 433. Fixing it was needed, but not enough on its own;
  - patch 0003, SHA-256 on the CPU's ARMv8 instructions: the signature check went from 0.3–0.5 s to 152 ms;
  - patches 0006, 0008 and 0009, the actual cure: `services.exe` now passes the FEX settings on, and the launcher and its service get FEX's exact (TSO) memory ordering.
- **Built, never run on the phone (7014):** 0010 (Wine's own Direct3D for the launcher's window), 0011 and 0012 (graphics and message-box logging), and the DirectX 12 probe.
- **Unproven:** 0005. Diagnostic-only: 0002, 0004, 0007, 0011, 0012. A lean build for playing, without the diagnostics, has not been made.
- **Container variable `STEAMHOST_LAUNCH_PARAMS`:** works. It replaces GameNative's stand-in with Rockstar's real launcher.

**GameNative F7 patches** (`kit/gamenative/patches/`, 0001–0004): none has a recorded run on the phone. 0004 (Show CD key) has never run anywhere; its command-line twin `kit/tools/steam-cdkey` ran and got `Fail`.

**Banana Native F7 build 3** (`banana/`): v0.3.54 plus upstream #629, #776, #661, #697 and our patches 0001–0014. Built in CI; no log yet.

**Kit** (`kit/`): 139 tests pass. `f7 heat log | check | wait` reads Banana Native logs and checks for a cool start. `f7 bench` cannot prove a 30 fps floor yet (see open item 6).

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

1. **Read the phone once, cool** (5 min): `python3 kit/f7.py doctor` and `adb shell dumpsys thermalservice`. This gives the real headroom thresholds, which decide item 7.
2. **Ocarina run A** on build 3, then the build 3 flicker A/B (`banana/README.md`, "Testing the flicker"), which decides whether Keep cave walls stays on by default.
3. **GTA V:** the Steam Support request for the Legacy key (owner). The DirectX 12 probe on Wine 7014 before the Enhanced download.
4. **Upstream reports.**
   - Rewrite `kit/gamenative/upstream-report-gta5-activation.md` with the real findings: it still blames error 433. The real findings are that `services.exe` drops the FEX variables, the launcher and service need TSO, and `Launcher.exe` needs Wine's own Direct3D 10.1.
   - Send patch 0001 to Wine.
   - Nothing has been filed.
5. **Stale docs** (list below): fix them, or don't rely on them.
6. **Kit floor test:** the 10 gaps in `research/fps/07-proving-a-30-fps-floor.md` section 3 (late-frame verdict, a default floor from the manifest's `targets`, power sign and unit, charging check, clamp reads, A/B on late frames).
7. **GameNative patch 0001:** step down from about headroom 0.80, not 0.85, until the phone's thresholds are read.
8. **Not investigated:** Steam Type *Normal* exits about 2 s after updating Steamworks Common Redistributables (`kit/gamenative/upstream-report-gta5-activation.md`, "Related").
9. **Unmeasured on this phone:** cool-down time, folded against open, a fan or a cooler, the Samsung CPU ceiling, and the GPU work per frame outdoors on a cool phone (report 12, section 8).
10. **Banana Native's key change:** the next official release installs as a new app under the new team's key. Back up saves and export the pack first.

## Known stale statements

These still say things that newer work overturned.

| File | Says | Now |
|---|---|---|
| `kit/manifests/gtav-legacy.json` | `user_cap` 40, `adaptive_cap` true, "VSync Half locks 30 fps" | Cap 30, adaptive off; VSync Half is half the presentation rate (FPS 04) |
| `kit/manifests/oot-switch2.json` | `home` on GitHub and `moceure`; the `gpu-clock` note credits Swap2-Native's "6 of 6 runs" | Home is `git.eden-emu.dev/Wick3dPhant0m/BananaNative`; the note is an AYN Odin 3 measurement of a switch that adds heat (FPS 07 §3 row 10) |
| `kit/watch/projects.json` | `moceure/BananaNative` | Wick3dPhant0m |
| `kit/README.md` (lines 45, 144), `kit/f7kit/cli.py` `cmd_repeat` | Measure over USB, not Wi-Fi | Wireless debugging, unplugged: USB charges the phone |
| `kit/gamenative/README.md` | Official app: adaptive cap on, limiter 40 | Limiter 30, adaptive off |
| `kit/gamenative/patches/0001` | Heat step at headroom 0.85 | About 0.80 until thresholds are read (report 12) |
| `kit/wine/ENHANCED.md` | VKD3D 2.14.1; FEX preset Performance; "Legacy reaches 60 fps on Snapdragon 8 phones" | FPS 04 says VKD3D 3.1 and the default Intermediate preset; nothing supports planning even on 40 |
| `kit/gamenative/upstream-report-gta5-activation.md` | Error 433 is why the service rejects every message | 433 was real but not sufficient; the TSO settings fixed it (7013) |
| Reports 01–11 | Android 17, 40 fps caps, Keep GPU clock up helps, and so on | The corrections log in `README.md` overrides them. Reports 09 and 10 are raw, unchecked Gemini output |

## Housekeeping

- **One branch.** Every branch up to 2 December 16:00 is merged, and the default branch `claude/fold7-research` holds it all, so new sessions start with this file. The old session branches were left in place, unchanged.
- **Open PR #1** (`claude/oot-fold7-first-session`): its result is already in `oot-switch2.json`, so the PR can be closed.
- **Privacy.** The repository is public. Commit `a3ec443` holds the 23:30 Ocarina log before its signer hash, dump file name and path, and time zone were removed (`23f0312`). Removing it from history needs a history rewrite, which is the owner's decision.
- **Ground rules:**
  - no game binaries, assets, dumps, keys, caches or generated code in the repository;
  - every Fold 7 claim that is not from the phone's own logs names the device it came from.
