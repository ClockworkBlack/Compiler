# Fold7 Runtime Kit

> *Corrected 3 Dec 2026:* 5 statements below were overturned by later work; each is marked where it stands.

One system for running Windows games, recompiled ports and console games on a Galaxy Z Fold 7 (SM-F966U1) with steady frame rates, ready on the day a new recompile ships. It follows report 11's decision: the games run in separately updated apps (GameNative, Banana Native, Dolphin, native ports), and the kit is the shared brain on top of them:

- **one ladder** that decides how any release runs on the phone (`f7 plan`), from report 05 as corrected by reports 06–11;
- **one manifest format** (`compiler/manifest@2`) holding each game's settings, launch command, frame-cap ladder and A/B tests;
- **one measurement harness** (`f7 bench`, `f7 repeat`, `f7 ab`; report 11 calls it *f7bench*) with the research's pass/fail rules, the same for every back end;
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

It checks the model, Android version (on 17, prefer a GameNative build with PR #2520 and never pick Vortek), page size, memory-map limit, GPU driver, CPU core layout, refresh rates, thermal thresholds, the phantom-process limit, the Samsung Performance SDK library, ADPF hint-session support (`dumpsys performance_hint`) and which game apps are installed, and prints what to fix.

## Day one of a new recompile release

1. **Notice it.** The *Recompile release watch* workflow checks every tracked project daily and posts a triage report in the run summary (and, if you set the repository variable `F7_WATCH_ISSUE` to an issue number, as a comment on that issue so GitHub notifies you). Locally: `python3 kit/f7.py watch`.
2. **Pick the path.** After downloading the release yourself:

```sh
python3 kit/f7.py classify Port-Windows.zip
python3 kit/f7.py plan --path Port-Windows.zip --project zelda64recomp --device doctor.json
```

   The plan reads the files' headers (PE x64/ARM64/ARM64EC/ARM64X, ELF with its interpreter and page alignment, APK ABIs) and ranks the paths: native APK, Windows ARM64 in GameNative, Windows x64 in GameNative (the guaranteed day-one path), Linux ARM64, streaming. Switch 2 recompiles go to a native runner instead of FEX. It prints the day-one settings and writes a manifest draft.
3. **Run it** with the template's settings (`manifests/templates/`). Prefer the port's Vulkan renderer when it has one.
4. **Measure, one change at a time.** First prove the scene is repeatable (report 11's acceptance test: two runs of the same scene agree within 5%), then A/B:

```sh
python3 kit/f7.py bench --package app.gamenative --minutes 21 --target 30
python3 kit/f7.py repeat --manifest gtav-legacy --runs 2 --minutes 21
python3 kit/f7.py ab gtav-legacy cap --minutes 21
```

   *Corrected 3 Dec 2026 (`f7kit/stats.py`, `FLOOR_MIN_MINUTES` = 20 at line 80, and `floor_test`; the `sync` test's note in [gtav-legacy.json](manifests/gtav-legacy.json); chain D7.14, L7.19, L7.5):* these examples ran 10 minutes and the `sync` test. The floor verdict drops minute 1 and needs 20 judged minutes, so a 10-minute run is always VOID: run 21 minutes or more (since 5 Dec the default of `--minutes`). The `sync` arm is skipped (ntsync stays on, and no A/B runs are spent on it), so the A/B example is now `cap`.

   If `repeat` fails, an A/B difference smaller than the spread it reports is noise: fix the scene (same spot, same time of day in game, no traffic randomness), the start temperature (`--cool-to`), the connection (wireless debugging with the cable out: a USB cable charges the phone, which adds heat and spoils the watt readings) and the charger state (unplugged) first.

5. **Keep what wins** in the game's manifest, and put the numbers in its `results`.

## Games from any store, your PC, or your own dumps

Steam is only one way in. `python3 kit/f7.py sources` lists them all:

| You have | How it gets onto the phone | How the kit launches it |
|---|---|---|
| A game on Steam, Epic, GOG, Amazon, EA or Ubisoft | Sign in to that store inside GameNative and install from its library. Rockstar titles also ask for your Rockstar sign-in there | Steam by its public app id; other stores by GameNative's id, read from a home-screen shortcut with `f7 library shortcuts --save` (where Android shows shortcut details to adb) |
| The same game already installed on your PC | `f7 import "<folder>"`: copies it to the phone instead of downloading it again. A Steam install keeps its folder name, and with GameNative's *Import custom games as Steam games* setting on it becomes your Steam copy | As that Steam game, or as a custom game |
| A DRM-free game folder (GOG, itch.io, your own builds) | `f7 import "<folder>"`, then GameNative → Add custom game → pick it → *Remove original after import* | By the custom-game id the kit writes into the folder's `.gamenative` file, so `f7 launch <id>` works straight away |
| An offline installer | Install it on the PC and import the installed folder | As a custom game |
| An Android port (APK or split bundle) | `f7 import port.apk`: checks for 64-bit code and 16 KB alignment, then installs it | By package name |
| Your own GameCube/Wii images, N64 ROMs, Switch dumps (a `base/` + `updates/` + `dlc/` folder with `exefs/` and `romfs/`, or a `.nup`; not XCI or encrypted NSP), Xbox 360 files | `f7 import <file or folder>`: reads the header, then copies it to `Games/GameCube`, `Games/N64`, `Games/Switch` or `Games/Xbox360` for Dolphin, the port or the runner | From that app |

Imports check the phone's free space first, show progress, resume if interrupted (run the same command again), and verify the copy on the phone (file count and size; SHA-256 for single files, and for the largest files with `--verify full`). Folders that need a store's own client (Ubisoft, EA, Amazon, an Epic install) are stopped with the store route to use instead (`--force` copies them anyway); Microsoft Store and Battle.net installs are refused because they cannot run outside Windows or their own app. Each import is saved in your library (`~/.f7kit/library.json`, on the PC only), which is where the kit keeps your store ids, package names and file paths; `f7 library list|show|set|remove` manages it.

The kit does not make dumps or handle keys or firmware: bring files you made from games you own.

## The three target games

| Game | Manifest | Start with |
|---|---|---|
| GTA V Legacy (story) | `gtav-legacy` | `f7 launch gtav-legacy` (GameNative's launch intent with the manifest's container settings; nothing saved is changed), then `f7 bench --manifest gtav-legacy` and the A/B tests `sync`, `fast-yield`, `fex-cache`, `cores`, `dxvk`, `power-control`, `cap` (*corrected 3 Dec 2026*, the `sync` test's note in [gtav-legacy.json](manifests/gtav-legacy.json); chain L7.5: skip `sync`, since ntsync stays on and no A/B runs are spent on it) |
| Ocarina of Time (Switch 2) | `oot-switch2` | Banana Native with the settings in the manifest; `f7 bench --package <Banana's package> --target 30`; A/B `gpu-clock`, `cap`, `driver`, `cave-walls` |
| NFL Street Reborn (offline) | `nfl-street-reborn` | `f7 nfl prepare --image <patched.iso> --textures <GN7E69 folder>`, then `f7 nfl push` or the Files app; bench Dolphin at 60 |

Honest targets for a bare 16 GB Fold 7 after 20–30 minutes (report 11, section 8, as corrected by report 12 and the FPS research): GTA V 30 fps (40 is only an experiment), Ocarina 30 in light scenes and 20 outdoors, NFL Street 60. Only Ocarina has Fold 7 data so far: four Banana Native sessions on 1 December 2026 (the app's own logs, not bench runs), all started hot (thermal status 2, 2, 3 and 4), so none says what a cool phone does. The first, on the official 0.3.54, held a 29.7 fps median in light scenes and 17.7 in heavy ones once the phone reached status 3, and Android killed it in the background after about 6 minutes of play; all four are in the `results` of `oot-switch2`. *Corrected 3 Dec 2026 ([oot-switch2.json](manifests/oot-switch2.json), `results`, 2 Dec):* a fifth session is there too: Banana Native F7 build 4 on 2 Dec, which started at thermal status 0 but warm (headroom 0.72, plugged in, 8 GB already in swap), reached status 2 at 122 s while still at the title. Its record holds heat, clocks, frame rates and memory, and nothing of the picture. It read the app's CPU caps at 1,996 / 1,958 MHz at status 0, the first such reading on this phone. No session has started cool yet. A cool-start run is next (report 12's run A); the bench is how the rest get measured. *Corrected 5 Dec 2026:* runs A and E of 4 Dec started cool, bare from headroom 0.70 and with the cooler from 0.60. No bench ran, so their readings are the app's logs, staged in [chain-inbox/2026-12-04-fold7-runs](../chain-inbox/2026-12-04-fold7-runs/README.md).

## Commands

| Command | What it does |
|---|---|
| `doctor` | Device baseline and fix list; writes `doctor.json`. Also FPS report 07's day-one reads (section 4): the memory limiter, the game frame-rate override, each back end's game modes, Samsung's SIOP level and who holds the clocks |
| `classify PATH...` | Identifies files, archives and folders by their headers |
| `plan` | Ranks the ways to run a release and drafts its manifest |
| `sources` | Every kind of game you own that the kit can bring to the phone, and how |
| `import PATH` | Puts a PC game folder, copied Steam install, APK, disc image, ROM or dump on the phone (`--dry-run` shows the plan) |
| `library list/show/set/remove/shortcuts` | Your games and how each launches; `shortcuts` reads store ids from GameNative's home-screen shortcuts |
| `manifests`, `validate` | Lists and checks the manifests |
| `launch MANIFEST [--ab TEST --arm b] [--dry-run]` | Starts a game the way its manifest says |
| `bench` | Measures a running game (frames, heat, clocks, power, log events); `--cool-to` waits for a start temperature; `--floor` sets the fps the floor verdict judges (default: the manifest's `targets.sustained_fps`, else the target), so a 30 cap can be judged as a 20 floor outdoors; `--minutes` is 21 by default; any external power voids the verdict and is left out of the watts; each sample logs every CPU cluster's and the GPU's ceiling and `sys.siop.level`, `MemAvailable` and swap in use, and every refresh-rate change; a minute in it saves who holds the clocks (`snapshots/*-60s.txt`), at the end Android's exit record for the app (`snapshots/exit-info.txt`); SurfaceFlinger's timestats run beside it as a second frame source (dumped every 5 minutes; the summary gives the share of presents 38 ms or longer); a run that starts at thermal status 2 or more is VOID; and the summary gives the time of the first ceiling drop and the ceilings at minutes 2, 10, 20 and 30 as a share of the top clock, each thermal-status change with its time, and for a FAIL the likely cause of FPS report 07, section 7 (hot start, policy clamp, heat, memory, the last also when MemAvailable falls under 1,200 MiB). Its summary leads with the **floor verdict** of [FPS report 07](../research/fps/07-proving-a-30-fps-floor.md), section 1: STRICT (locked 30), PRACTICAL (holds 30), FAIL or VOID (under 20 judged minutes, frames lost between polls, or on a charger), with late frames (over 37.5 ms at 30 fps) per minute; minute 1 is left out, and an interval over 1 s after it fails the verdict: a freeze, and a load or a pause looks the same in the frame data, so keep both out of minutes 2 on (*changed 4 Dec 2026, the owner's call: such gaps were left out before*). *Corrected 3 Dec 2026 (`f7kit/stats.py`, `floor_test` and `FLOOR_MIN_MINUTES`, line 80; chain D7.14):* since minute 1 is dropped, a verdict needs `--minutes 21` or more (the default since 5 Dec; the old default, 10, was always VOID); since 5 Dec the charger rule voids a run on any external power (AC, USB or wireless), charging or not, so a cable on a full battery voids it too, and a run whose first thermal reading is status 2 or more is void as well (chain D7.51). `--strict` exits 4 unless it is STRICT or PRACTICAL. `f7 report <run folder>` judges an older run the same way. *Changed 8 Dec 2026 (chain D7.43, D20.71, D20.72, D20.97; open item 5):* each frame-window overrun is kept in the run folder (`overruns.jsonl`, with its time), so `f7 report` re-judges with it (it read none before, and a run voided by lost frames came back judged; a folder captured before keeps its `summary.json` count); after 10 s with no new frame bench looks for the layer again every 10 s without counting the layer's history a second time (it added up to 127 frames again, and their times ran backwards); and a last minute that ends more than 1 s short of its end, the capture's last few seconds, is not judged (`stub_minute` names it; it counted as a whole judged minute, so 19 whole minutes and a stub read as 20) |
| `repeat` | Runs one unchanged setup 2+ times (cool-down between runs) and passes when median fps and 1% low agree within 5% (`--tolerance`) with no crash or kill; under a cap the 1% low is left out (it can read only 30, 24 or 20: report 13) |
| `ab MANIFEST TEST` | A/B runs with cool-downs, then a decision, late frames first; four runs per arm by default, as fewer names no winner ("ahead, no winner": three per arm cannot get below p = 0.10, report 13). The arms run in the order A B B A, continued A B B A B A A B for four an arm, so each pair holds both arms and a steady drift in the phone falls on both alike (*changed 8 Dec 2026*: it was A B A B; chain L7.41); `--shuffle` runs the same runs in a random order. *Added 8 Dec 2026* (FPS 07, section 3, gap 7): the summary gives each run's frame step-downs, the game's own `frame step: hold A → B` lines that raised the hold for any reason but a cap change (as `heat log` counts them), and the minutes to the first on the game's `[longframe]` clock, read from the game's Share log in the run folder; a folder with no such log reads "no app log", never 0. At a 30 cap Banana Native v0.3.54 writes no step line at all (chain D7.33), so there 0 is expected and the late frames are the test |
| `heat log FILE...` | Reads a Banana Native log (the game's Share log; UTF-8, or UTF-16/32 with a byte-order mark) and gives a heat verdict: HOT, WARM, COOL or NO-DATA. It judges the start (thermal status, headroom, and from F7 build 3 the overlay's battery field: above 35 °C, or charging, is a warm start) and then every pace line, with or without a thermal status: thermal status and headroom, whose rate and forecast come from the last ten minutes of a longer log, each with the number of windows and the first line. The CPU caps (against 85 % of the overlay's top clocks) and the GPU cap (against 85 % of the top clock, 1,020 of 1,200 MHz on the Fold 7) are reported as notes, with how the capped windows split between light and open scenes, and not counted as heat: Samsung caps the app by its load as well as by heat (run E, 4 Dec 2026). Only a log with no thermal status is judged by its caps. A light scene draws under 2,000 a frame and an open one 2,000 or more (*changed 5 Dec 2026*: the split was 1,000, but light rooms such as Link's house draw 750 to 1,250 a frame in the stored logs, and the porch facing the village 3,000 to 3,500). WARM also covers the runner's own heat makers: the GPU clock floor held at its top (a build-3 floor that follows the frame is fine), slow compiles (every form the runner logs) and swapping. A warm or hot start's advice names `heat check`'s mark, headroom 0.55 or less (*changed 8 Dec 2026*: it advised 0.70; chain C5.29), while a log's start is still judged warm only past 0.70. A frame rate below its pass mark (29 fps at a 30 target, 19.5 at 20, each frame rate cap judged on its own) is marked `[SLOW]` and does not change the verdict; `--table` adds every pace line as a table row. It also reads the pace cost line after each pace line into that window (*added 4 Dec 2026*): the replay's wait for the encoder (`encoder drain`) and for the GPU, each thread's time on a core and the pass calls (begin, end and clear: about two a render pass), so the host's frame (the replay's recording) can be split into work and waits. From Banana patch 0016 (5 Dec) the pace lines carry the battery: a note sorts each GPU cap cut by what moved with it (heat, current, both, a charger change, unclear) and guesses `current_now`'s unit by size [inferred]. A note counts the frame step's hold changes (the runner's `frame step: hold` lines) and flags one the game made by itself, which a floor verdict counts as a failed minute. `--bench RUN` adds an `f7 bench` run of the same session: its floor verdict and late frames per minute beside the heat verdict (FPS report 07, gap 9). With several files, a bad one is reported after the others. No phone needed. See [research/12-fold7-heat-fix](../research/12-fold7-heat-fix/README.md) |
| `heat check`, `heat wait` | Is the phone cool enough to start: thermal status 0 (not overridden), headroom 0.55 or less (`--headroom`; *changed 5 Dec 2026*, chain C5.29: runs A and A2, which passed 0.70, reached moderate within a minute of the save load and severe about 3 and 5 minutes after it; `heat log` still calls a log's start warm only past 0.70, and since 8 Dec advises 0.55 from the same constant), battery 35 °C or less (`--battery-c`), with the game closed, each CPU cluster at 85 % of its top clock or more (no pair is excused: the 1,996 / 1,958 MHz "ceiling for the app" is not fixed) and the GPU cap at its top clock (1,200 MHz on the Fold 7: the start asks more than a session's log), not charging (a wall charger that is charging, full or in an unknown state is a FIX; plugged in with charging held is a note), 8 GB of memory available and less than 4 GB in swap? The GPU cap is `max_gpuclk`, else `max_clock_mhz` (*added 5 Dec 2026*: on the Fold 7 adb refuses `gpuclk`, and read `clock_mhz`, `max_clock_mhz` and `max_gpuclk` on 5 Dec). *Changed 4 Dec 2026:* where adb gives neither, the GPU cap is judged from `thermal_pwrlevel`, the cap as a level (0 is the top clock; named in MHz from the Fold 7's step table), and `max_pwrlevel`, the user cap, is noted when above 0; in Samsung's S25+ source the level is the same heat cap as `max_gpuclk`, but that it rises as the cap falls is not yet seen on this phone, so a readable clock cap is judged instead of the level. Over 4 GB in swap, it asks you to close the other apps and wait, not to restart: a restart left 4.7 GB on 4 Dec. A reading with no thermal status, cut off before its end or empty is never cool; an overridden status is NOT JUDGED. `wait` polls until it is cool (`--max-min`), records the cooling curve, takes one dropped adb call as one unreadable reading and stops with an adb error after 3 in a row; with `--json` its progress lines go to stderr. A USB cable to the PC is only noted; for a measured session use wireless debugging and play unplugged. Each check also records the GPU's busy time per clock step (`gpu_clock_stats`, which KGSL counts only while the GPU is busy), and when an earlier check is in the session logs it prints the busy time per step since then (`GPU busy time per step since the check at …`): a check before a run and one after it give the run's clock profile. |
| `maps log FILE...` | Reads a Banana Native log's `memory maps:` lines and map tables. It takes out the `[page size compat]` lines, which are not maps (at least 631 on the Fold 7), and gives OK (under 50 % of the limit), WATCH or DANGER (75 % or more). It also prints the maps to spare, the largest rise between two readings, refused arena blocks and a table of every reading. `--limit N` counts against N instead of the limit the log states or 65,530; `--json`. Background: [research/memory-maps](../research/memory-maps/README.md) |
| `maps limit [--probe FILE]` | The phone's memory-map limit. It tries `cat /proc/sys/vm/max_map_count` (most likely refused by SELinux), then runs [f7-maplimit](tools/maplimit/README.md) on the phone: `--probe` pushes it to `/data/local/tmp` first, and it stays there for later runs and for `doctor` |
| `report RUN`, `compare --a ... --b ...` | Recomputes or compares run summaries (`report` keeps the capture's frame-window overruns, from `overruns.jsonl`, since 8 Dec 2026). *Added 8 Dec 2026:* both give each run's frame step-downs and the minutes to the first, as `ab` does, read when they run from the app's log in each run folder (the first file by name, other than the kit's own, that `heat log` reads as a Banana Native log; `logcat.txt` last, which covers only the capture and may miss earlier steps), so a Share log copied in after an `ab` counts; `ab-summary.json` keeps the counts too |
| `ladder show / simulate RUN` | Shows a cap ladder, or replays a run through the patched cap logic |
| `watch` | Checks tracked projects for new releases and triages them |
| `nfl check / prepare / push` | NFL Street Reborn helper for Dolphin |
| `logs`, `bundle` | Lists session logs; zips them, redacted, for troubleshooting |
| `chain` | The research's [chain of thought](../chain/README.md) as a graph; needs no phone. `chain` lists the links; `chain link N` prints one link's lines; `chain find WORDS` searches the lines in any form (stems, US or UK spelling, parts such as wave64, synonyms such as fps and frame rate), best first (between near-equal matches, the line more lines rest on first), standing lines before replaced ones, then the lines staged in `chain-inbox/` (`--exact`: every word as written, the search until 5 Dec 2026; `--standing`, `--limit`, `--no-inbox`, `--json`); `chain recall` scores that search on 52 cases from the misses of the exam's two sittings (`chain/exam/grading/recall.json`, for graders); `chain verify` checks 23 claims against the evidence itself (the run logs and thermal dumps, the DirectX 12 probe's result, the kit's code run on made-up inputs, the patch folders; `--refs`: the build refs too), exits 1 on a failure, and names the lines the evidence shows wrong as written (the tests run the offline checks); `chain show ID` prints one in full, a staged one (such as RD32) too; `chain read ID` prints only the report sections its Source cites, a staged line's too; `chain trace ID` prints a line and everything it rests on, down to the data, with how much of that was measured on a Fold 7 (`--assumed`: only the data that was neither measured on this phone nor read in source code); `chain uses ID` prints everything that rests on a line and the pages outside the chain that restate it, which is what to redo when it changes; `chain sources FILE [SECTION]` lists the lines that cite a report; `chain open` lists the open items (`--needs owner`, `--impact`), `chain settings` and `chain builds` what can be changed and what could be built; `chain weak` lists conclusions with nothing measured on a Fold 7 under them; `chain gaps` lists what nothing tests, proves or uses yet; `chain depth` shows where each link's data comes from; `chain next LINK` gives the next free IDs; `chain page [LINK]` lists a link's pages, their room and the IDs on each, `chain page N --write` opens link N's next page (any number: `05-heat.3.md` follows `05-heat.2.md`) and `chain page --write` rewrites every Pages table's Holds cells; `chain check` says whether the structure holds, including the pages that restate lines (STATE.md and its topic pages `research/STATE.<topic>.md`, the READMEs) and the size budgets (the spine's grows 432 bytes a link, a spine row may take 640; STATE.md 32 KB; a link page or a STATE topic page 56 KB), and that each build's Status and setting's State starts with one of its state words, read inside the Was quote where a later line's mark heads the cell (the tests run it too); `chain export` prints it all as JSON |
| `winediag collect / analyze / watch` | Wine in GameNative: pulls the [F7 Wine build](wine/README.md)'s events and GameNative's logcat lines (redacted) and says what happened; reads Rockstar's and Wine's logs too; `watch` shows events live |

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

A bench run adds `bench/<label>/` with `frames.csv` (every frame's present time and interval), `samples.jsonl` (every 5 s: skin, CPU, GPU and battery temperature, approximate thermal headroom, thermal status, CPU and GPU clocks, GPU load, battery power; *added 5 Dec 2026:* each CPU cluster's and the GPU's ceiling, `sys.siop.level`, `MemAvailable`, swap in use and whether external power is on) and the same data flattened in `samples.csv` (one column per CPU cluster), `overruns.jsonl` (each frame-window overrun, with its time since the start; *added 8 Dec 2026*), `events.jsonl` (crashes, ANRs, low-memory and phantom-process kills, GPU faults, thermal changes, cap changes, Samsung SDK and launch lines, Wine `err:` lines, runner warnings, each marked when it concerns the game), the full `logcat.txt`, `dumpsys` snapshots at the start and end, and `summary.md`. *Corrected 3 Dec 2026 ([Adreno 830 report](../research/adreno-830/README.md), section 6.2; [STATE.md](../research/STATE.md), "The phone"):* the GPU load is only the last completed 1-s busy window, shared by every reader, so 5-s samples see at most one second in five (`--sample-s 1` sees far more; each sample's own adb time comes on top of the wait). On the owner's phone adb may not read `gpuclk` (`f7 doctor`, 2 Dec), but it reads `clock_mhz` and `gpu_busy_percentage` (5 Dec), and bench falls back to `clock_mhz`, so the GPU clock column is filled there too (*corrected 5 Dec 2026*); Banana Native's own five-second lines carry the GPU clock as well. *Added 4 Dec 2026:* each sample also holds the GPU's cap levels, `gpu_heat_level` (`thermal_pwrlevel`) and `gpu_user_level` (`max_pwrlevel`), both readable over adb on the Fold 7 on 3 Dec, with `gpu_heat_cap_mhz` from the Fold 7's step table; the summary gives the highest level, the share of samples above 0 and the lowest cap in MHz. This works for any app, GameNative and Dolphin included; that the level rises as the cap falls is not yet seen on this phone. While it runs it prints a progress line every 30 s and warns at once when the game crashes or is killed.

To share logs for troubleshooting:

```sh
python3 kit/f7.py logs            # recent sessions and how they ended
python3 kit/f7.py bundle --last 3 # zip them; e-mail, IP and MAC addresses, Wi-Fi and account names, serials and your home path are removed
```

Review a bundle before posting it: logcat can contain other apps' messages.

For a Windows game in GameNative, `python3 kit/f7.py winediag collect --zip` does the same for the game's side: the F7 Wine build's events (process starts, crashes with module and offset, failed or slow signature checks), GameNative's logcat lines only, and a `report.md` with findings. See [`wine/README.md`](wine/README.md).

Logs on the phone side: GameNative's cap controller logs under the `PowerTuner` tag (with the kit's build it also logs each ladder and the thermal headroom of every cap change); its Samsung driver under `SamsungPerformanceDriver`; its launch overrides under `IntentLaunchManager`. Banana Native's own log comes from the game page › Storage › Share log (or Settings › Help for the newest log of any game); Dolphin's from `Logs/dolphin.log` when logging is on.

| Exit code | Meaning |
|---|---|
| 0 | Done |
| 1 | Unexpected error: traceback in the session's `errors.log` |
| 2 | Bad input (unknown manifest, placeholder still in a manifest, missing file; `heat log`: a folder, an unreadable file or a file that is not a Banana Native log) |
| 3 | Phone or adb problem (not found, unauthorized, timed out, launch refused; `heat check`: nothing came back from the phone) |
| 4 | `bench --strict`: the floor verdict was fail or void; `repeat --strict` or `nfl check`: the verdict was FAIL; `heat log`: the heat verdict was HOT (WARM, COOL, NO-DATA and a `[SLOW]` frame rate give 0); `heat check` / `heat wait`: the phone is not ready |
| 130 | Stopped with Ctrl-C (a bench still writes its summary) |

| Symptom | What to do |
|---|---|
| `adb not found` / `unauthorized` | Install platform-tools; unlock the phone and accept the USB debugging prompt |
| `no SurfaceFlinger layer for ...` | Start the game first; the layer list is saved in `raw/`; pass `--layer` if needed |
| GPU columns empty | This firmware lets adb read neither `gpuclk` nor `clock_mhz` (the Fold 7 refuses only `gpuclk`, and bench reads `clock_mhz` there); frame and thermal data still work, and where `thermal_pwrlevel` is readable (the Fold 7) the GPU cap level columns are filled |
| Headroom column empty | The firmware does not report a skin SEVERE threshold; skin temperature is still logged |
| `frame window overruns` | The PC polled slower than the layer's 128-frame history. Keep wireless debugging on a strong link (5 GHz, near the router); USB polls more reliably but charges the phone, so use it only for runs whose heat and watts do not matter |
| `launch.package is still a placeholder` | Save the installed app's package (from `doctor`) with `f7 library set <game> --package <name>` |
| `no launch id yet` | Import the game, run `f7 library shortcuts --save`, or `f7 library set <game> --game-source ... --app-id ...` |
| `not enough space on the phone` | Free space, or import with GameNative's *Remove original after import* so the staged copy is moved, not doubled |
| `the copy on the phone does not match` | Run the same import again: it resumes and fills the gaps |
| An imported game does not start from `f7 launch` | GameNative gave it its own id (if its import did not carry the `.gamenative` file): make a home-screen shortcut for it in GameNative, then `f7 library shortcuts --save` |
| Launch refused | The app is missing, or (GameNative) the game id or source is wrong; the full output is in `raw/` |

## What is checked and what is not

Read in source and tested here: GameNative's launch intent and how it applies a one-launch override, its default container environment, its adaptive-cap ladder, the patched ladder (Kotlin tests and a Python twin with the same cases), Swap2-Native's valid frame caps. Also read in source: GameNative's store sign-ins (Steam, Epic, GOG, Amazon, EA, Ubisoft, Rockstar), its custom-game import (it copies a picked folder into its storage and keeps a folder's `.gamenative` id unless another game already uses it), its unique-program rule and its *Import custom games as Steam games* matching by install-folder name. Not yet measured or run on a Fold 7: every frame-rate target, the Samsung SDK's effect, Dolphin's `AutoStartFile` launch, adb write access to Dolphin's folder on Android 17, whether GameNative's import carries the `.gamenative` file along, and whether `dumpsys shortcut` shows GameNative's shortcut ids on One UI 9.

Game files, dumps, keys, generated code and caches never go into this repository; bench results (numbers) may.
