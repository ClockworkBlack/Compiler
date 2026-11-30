# Fold7 Runtime Kit

One system for running Windows games, recompiled ports and console games on a Galaxy Z Fold 7 (SM-F966U1) with steady frame rates, ready on the day a new recompile ships. It follows report 11's decision: the games run in separately updated apps (GameNative, Banana Native, Dolphin, native ports), and the kit is the shared brain on top of them:

- **one ladder** that decides how any release runs on the phone (`f7 plan`), from report 05 as corrected by reports 06–11;
- **one manifest format** (`compiler/manifest@2`) holding each game's settings, launch command, frame-cap ladder and A/B tests;
- **one measurement harness** (`f7 bench`, `f7 ab`) with the research's pass/fail rules, the same for every back end;
- **one release watcher** (`f7 watch`, run daily by GitHub Actions) for the projects in `watch/projects.json`;
- **patches for GameNative** (`gamenative/`): frame caps that divide 120 Hz and step down on heat, the Samsung Performance SDK fix, and FEX code uploads off by default.

Everything runs without root. The CLI uses only Python's standard library.

## Set up (once)

1. On the PC: Python 3.9 or newer, and Android platform-tools (`adb`) on the PATH.
2. On the phone: Developer options → USB debugging on. Connect, accept the prompt. Wireless debugging also works (`adb pair`, then `adb connect`).
3. Run the baseline and keep its report:

```sh
python3 kit/f7.py doctor
```

It checks the model, Android version (17 needs GameNative PR #2520), page size, memory-map limit, GPU driver, CPU core layout, refresh rates, thermal thresholds, the phantom-process limit, the Samsung Performance SDK library and which game apps are installed, and prints what to fix.

## Day one of a new recompile release

1. **Notice it.** The *Recompile release watch* workflow checks every tracked project daily and posts a triage report in the run summary (and, if you set the repository variable `F7_WATCH_ISSUE` to an issue number, as a comment on that issue so GitHub notifies you). Locally: `python3 kit/f7.py watch`.
2. **Pick the path.** After downloading the release yourself:

```sh
python3 kit/f7.py classify Port-Windows.zip
python3 kit/f7.py plan --path Port-Windows.zip --project zelda64recomp --device doctor.json
```

   The plan reads the files' headers (PE x64/ARM64/ARM64EC/ARM64X, ELF with its interpreter and page alignment, APK ABIs) and ranks the paths: native APK, Windows ARM64 in GameNative, Windows x64 in GameNative (the guaranteed day-one path), Linux ARM64, streaming. Switch 2 recompiles go to a native runner instead of FEX. It prints the day-one settings and writes a manifest draft.
3. **Run it** with the template's settings (`manifests/templates/`). Prefer the port's Vulkan renderer when it has one.
4. **Measure, one change at a time:**

```sh
python3 kit/f7.py bench --package app.gamenative --minutes 10 --target 30
python3 kit/f7.py ab gtav-legacy sync --runs 3 --minutes 10
```

5. **Keep what wins** in the game's manifest, and put the numbers in its `results`.

## The three target games

| Game | Manifest | Start with |
|---|---|---|
| GTA V Legacy (story) | `gtav-legacy` | `f7 launch gtav-legacy` (GameNative's launch intent with the manifest's container settings; nothing saved is changed), then `f7 bench --manifest gtav-legacy` and the A/B tests `sync`, `fast-yield`, `fex-cache`, `cores`, `dxvk`, `power-control`, `cap` |
| Ocarina of Time (Switch 2) | `oot-switch2` | Banana Native with the settings in the manifest; `f7 bench --package <Banana's package> --target 30`; A/B `gpu-clock`, `cap`, `driver` |
| NFL Street Reborn (offline) | `nfl-street-reborn` | `f7 nfl prepare --image <patched.iso> --textures <GN7E69 folder>`, then `f7 nfl push` or the Files app; bench Dolphin at 60 |

Honest targets for a bare 16 GB Fold 7 after 20–30 minutes (report 11, section 8): GTA V 30 fps (40 as a stretch), Ocarina 30 in light scenes and 20 outdoors, NFL Street 60. None has been measured on a Fold 7 yet; the bench is how they get measured.

## Commands

| Command | What it does |
|---|---|
| `doctor` | Device baseline and fix list; writes `doctor.json` |
| `classify PATH...` | Identifies files, archives and folders by their headers |
| `plan` | Ranks the ways to run a release and drafts its manifest |
| `manifests`, `validate` | Lists and checks the manifests |
| `launch MANIFEST [--ab TEST --arm b] [--dry-run]` | Starts a game the way its manifest says |
| `bench` | Measures a running game (frames, heat, clocks, power, log events) |
| `ab MANIFEST TEST` | Alternating A/B runs with cool-downs, then a decision |
| `report RUN`, `compare --a ... --b ...` | Recomputes or compares run summaries |
| `ladder show / simulate RUN` | Shows a cap ladder, or replays a run through the patched cap logic |
| `watch` | Checks tracked projects for new releases and triages them |
| `nfl check / prepare / push` | NFL Street Reborn helper for Dolphin |
| `logs`, `bundle` | Lists session logs; zips them, redacted, for troubleshooting |

Global options: `-v` (show every step, keep every raw output), `-q`, `--serial`, `--adb`, `--log-dir`, `--no-log`.

## Observability and troubleshooting

Every command writes a session folder (default `~/.f7kit/logs/`, or `$F7_LOG_DIR`):

| File | Contents |
|---|---|
| `session.json` | What ran, the kit and Python versions, start and end, status, exit code, and counts of actions, failed actions, warnings and errors |
| `actions.jsonl` | One line per step: every adb call with its arguments, duration, exit code, output size and error text; every file written; every warning |
| `console.log` | The run as readable text, including debug lines not shown on screen |
| `errors.log` | Full tracebacks |
| `raw/` | Raw outputs: always for failed adb calls and for `doctor`'s probes; for every call with `-v` |

A bench run adds `bench/<label>/` with `frames.csv` (every frame's present time and interval), `samples.jsonl` (every 5 s: skin, CPU, GPU and battery temperature, approximate thermal headroom, thermal status, CPU and GPU clocks, GPU load, battery power), `events.jsonl` (crashes, ANRs, low-memory and phantom-process kills, GPU faults, thermal changes, cap changes, Samsung SDK and launch lines, Wine `err:` lines, runner warnings, each marked when it concerns the game), the full `logcat.txt`, `dumpsys` snapshots at the start and end, and `summary.md`. While it runs it prints a progress line every 30 s and warns at once when the game crashes or is killed.

To share logs for troubleshooting:

```sh
python3 kit/f7.py logs            # recent sessions and how they ended
python3 kit/f7.py bundle --last 3 # zip them; e-mail, IP and MAC addresses, Wi-Fi and account names, serials and your home path are removed
```

Review a bundle before posting it: logcat can contain other apps' messages.

Logs on the phone side: GameNative's cap controller logs under the `PowerTuner` tag (with the kit's build it also logs each ladder and the thermal headroom of every cap change); its Samsung driver under `SamsungPerformanceDriver`; its launch overrides under `IntentLaunchManager`. Banana Native's own log comes from its Settings → Share log; Dolphin's from `Logs/dolphin.log` when logging is on.

| Exit code | Meaning |
|---|---|
| 0 | Done |
| 1 | Unexpected error: traceback in the session's `errors.log` |
| 2 | Bad input (unknown manifest, placeholder still in a manifest, missing file) |
| 3 | Phone or adb problem (not found, unauthorized, timed out, launch refused) |
| 4 | `bench --strict` or `nfl check`: the verdict was FAIL |
| 130 | Stopped with Ctrl-C (a bench still writes its summary) |

| Symptom | What to do |
|---|---|
| `adb not found` / `unauthorized` | Install platform-tools; unlock the phone and accept the USB debugging prompt |
| `no SurfaceFlinger layer for ...` | Start the game first; the layer list is saved in `raw/`; pass `--layer` if needed |
| GPU columns empty | This firmware does not let adb read the GPU clock; frame and thermal data still work |
| Headroom column empty | The firmware does not report a skin SEVERE threshold; skin temperature is still logged |
| `frame window overruns` | The PC polled slower than the layer's 128-frame history; use USB rather than Wi-Fi |
| `launch.package is still a placeholder` | Put the installed app's package (from `doctor`) in the manifest |
| Launch refused | The app is missing, or (GameNative) the game id or source is wrong; the full output is in `raw/` |

## What is checked and what is not

Read in source and tested here: GameNative's launch intent and how it applies a one-launch override, its default container environment, its adaptive-cap ladder, the patched ladder (Kotlin tests and a Python twin with the same cases), Swap2-Native's valid frame caps. Not yet measured on a Fold 7: every frame-rate target, the Samsung SDK's effect, Dolphin's `AutoStartFile` launch and adb write access to Dolphin's folder on Android 17.

Game files, dumps, keys, generated code and caches never go into this repository; bench results (numbers) may.
