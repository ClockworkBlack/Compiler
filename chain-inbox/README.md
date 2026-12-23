# Chain inbox: research staged for the chain

Facts wait here, in the chain's form, until a session folds them into `chain/` and `research/STATE.md`. Nothing in this folder is part of the chain yet, and nothing here changes what `STATE.md` says.

## What is here

| Folder | Holds | State |
|---|---|---|
| [2026-12-04-fold7-runs](2026-12-04-fold7-runs/README.md) | The phone's runs of 3–4 December: the heat table, run A, run E with the cooler | Staged; fold in first (the phone's own logs win) |
| [pool](pool/README.md) | The source pool's findings as staged lines (PD IDs), written by `chain prep` from `research/pool/data/` | Staged automatically; each needs reading at its source |
| [2026-12-04-merged-branches](2026-12-04-merged-branches/README.md) | Facts from the branches merged on 4 December | Staged; not checked again at their sources |
| [2026-12-05-expert-measurement-gaps](2026-12-05-expert-measurement-gaps/README.md) | Error bars, the CPU side of the heat budget and measuring on the phone, from report 14 and the 3–4 Dec windows ([derive.py](2026-12-05-expert-measurement-gaps/derive.py)) | Staged; phone lines checked in the logs, outside lines mostly read in the report only |
| [2026-12-13-installer-mode](2026-12-13-installer-mode/README.md) | Installer mode and session diagnostics in the F7 app (GameNative patches 0065, 0066; F7 Wine patch 0015), and why the owner's setup showed garbled text | Staged; the phone line is the owner's report, nothing has run |
| [2026-12-13-installer-hang](2026-12-13-installer-hang/README.md) | The install that stood at 0.0 %: FreeArc's memory search on a 2 GB free piece, the Wine server's `tmpmap` files, what a proposed fix got right and wrong (F7 Wine patch 0016, GameNative patch 0067, `f7setupprobe`); then the slow unpack on 7019: memory, FEX's settings layers, the double set-up (F7 Wine patch 0017, GameNative patch 0068); then the failure in seconds when told of 6 GB, the USB drive at `/mnt/media_rw`, FEX's file lookup, the settings turned round (F7 Wine patch 0018, GameNative patch 0069); then the run that unpacked and froze behind a share sheet: GameNative's suspend, Android's six-hour service limit, the defaults back to All, installing in the background (GameNative patch 0070); then what can be picked up after a stop: Android ends programs that hold a drive that goes away, a setup that waits for its drive, a pause at a low battery, and why a setup whose programs ended starts again (F7 Wine patches 0019 and 0020, GameNative patch 0071); then picking such a setup up after all, the earlier try included, from each FreeArc archive's own CRC-32 list (F7 Wine patch 0021, GameNative patch 0072); then the report that it seemed to write over the files again: the game's Wine older than 7024 most likely, a cut archive read through again, FreeArc's name matching, the call shape (F7 Wine patch 0022, GameNative patch 0073); then the screenshot on 7025: FitGirl's CRC formula, FreeArc 0.67's unpacker, the `-o-` pick-up past the name limit (F7 Wine patch 0023); then the report that it keeps restarting at 2 %: a file layer that compares what a setup writes with what is there and carries on at the exact byte, read-ahead on the drive, FreeArc 0.60's missed end and the watch for it (F7 Wine patch 0024, GameNative patch 0074) | Staged; outside sources read 13 and 14 Dec, the fixes shown on a desktop build only, the phone lines are the owner's accounts and screenshot |
| [2026-12-14-gameplay-mode](2026-12-14-gameplay-mode/README.md) | The "Gameplay Mode" task checked at its sources (report 15): fsync, hint sessions, DXVK's memory options, VKD3D's present mode, FEX's presets; F7 Wine patch 0025 and GameNative F7 patches 0075 and 0076 | Staged; every [doc] line read at its source on 14 Dec; nothing measured on the phone |
| [2026-12-14-usb-gameplay-icu](2026-12-14-usb-gameplay-icu/README.md) | Report 16: Wine's `icu.dll` without ICU 68 and the .NET start crash, playing a game where it is on a USB drive, the copy that filled the storage, DirectX 12 levels, the switcher on every game; F7 Wine patch 0026 (7030) and GameNative F7 patches 0077–0079 | Staged; every [doc] line read at its source on 14 Dec; the phone lines are the owner's quotes; nothing has run |
| [2026-12-14-graphics-sync](2026-12-14-graphics-sync/README.md) | Report 17: VKD3D-Proton 3.2 already in GameNative's live list, DXVK 3.2.1 in none, what the `VKD3D_SHADER_MODEL=6_0` default does, the wrapper rebuilds of 4 and 12 Dec, `gn-vkshim` as part of the Gamescope payload, Wine's prefer-native `d3dcompiler_47.dll`, PE subsystems; GameNative F7 patches 0080 and 0081 | Staged; every [doc] line read at its source on 14 Dec; the phone line is the task spec's quote; nothing has run |
| [2026-12-15-any-game-options](2026-12-15-any-game-options/README.md) | Report 18: every tests-menu item on every game and **Variables and launch arguments…** (GameNative F7 patch 0082); AMD's FSR frame generation is 2×, where a ×3 can come from; LARP's documented variables and its start checks (no mesh shaders: exit code 78); GameNative 1.4.2's in-game upscaler; 64 of 81 F7 patches apply on 1.4.2 | Staged; every [doc] line read at its source on 14 Dec; the frame-generation factor is a search result [report]; nothing has run |
| [2026-12-15-gamescope-driver](2026-12-15-gamescope-driver/README.md) | Report 19: under Gamescope (the default for new containers on this phone) the payload runs its own Turnip when it cannot load the picked driver, silently; every Qualcomm package before payload 20261212.2; the wrapper's settings do nothing there; WaveSize 32 cannot run on an Adreno; stale DirectX DLLs; GameNative F7 patch 0084 | Staged; every [doc] line read at its source on 15 Dec; the traces are the owner's as quoted [report]; nothing has run |
| [2026-12-15-fsr-runner](2026-12-15-fsr-runner/README.md) | Report 20: the FSR runner's error 126 is most likely its FidelityFX DLLs missing from the new `LARP_FSR_PATH`; VKD3D-Proton 3.2 with `relax_wave_size` (on by default) runs 32-wide-wave shaders at 64, overruling GSL4 at a correctness risk; GameNative F7 patch 0085 stages the owner's DLLs and puts the F7 build into existing containers by SHA-256 | Staged; the run is the owner's as quoted [report]; nothing has run |
| [2026-12-15-gamescope-payload](2026-12-15-gamescope-payload/README.md) | Report 21: Banners' A8xx Turnip offers 32-wide waves, so "[64, 64]" means it did not run; why Gamescope passed it over is unknown; GameNative F7 patch 0086 brings payload 20261213.3 and its library (with a way back) and reads the running driver from the memory maps; VKD3D-Proton 3.2 F7 build 2 applies upstream's wave32 quirk to every game first | Staged; nothing has run |
| [2026-12-16-memory-research](2026-12-16-memory-research/README.md) | The memory research on GTA VI's world load (16 Dec): the 22:37 UTC run's balance of RAM, the two gaps of unnamed pinned GPU memory, what is inert on this stack, the runner's unused switches, what Wine, KGSL and RAM Plus can and cannot give back, and eight runs or builds with what we expect | Staged; [doc] lines read once at their sources by the research tracks, the phone lines read in the owner's upload; no lever has run |
| [2026-12-17-shader-census](2026-12-17-shader-census/README.md) | Turnip patch 0007, a census of each shader's registers, waves and private-memory use, to read the two compute dispatches of MRD50; VKD3D-Proton's shader names under `debug_utils`; the render-pass switch around queries (`1ddfcbe3`) not built (SC IDs) | Staged; read in the sources 17 Dec; built at the desk, not run on the phone |
| [2026-12-18-pace-monitors](2026-12-18-pace-monitors/README.md) | Monitors, logs and switches for steady frame pacing in GTA VI (research 26, section 4): Mesa's u_trace fields, Turnip's closed hardware counters on KGSL, the trace events AOSP allows on user builds, FEX's per-thread statistics, vkd3d-proton's limiter and profiler, simpleperf for a profileable app, and four open items (PM IDs) | Staged; [doc] lines read at their sources 17–18 Dec; nothing run on the phone |
| [2026-12-18-mod-community](2026-12-18-mod-community/README.md) | What GTA VI's modding community offers the stack (research 27): the VISE script extender and its 6,829 natives for 1.0.2.1, trainers and mod menus, Vodka's requirements and hitch lines, VIctory's repository at 451, Nexus Mods' stance | Staged; MCD1–MCD3, MCD5–MCD8 and MCD10 read on the projects' pages (READMEs), MCD4 and MCD9 from search summaries only |
| [2026-12-22-iphone-madeira](2026-12-22-iphone-madeira/README.md) | What Madeira, the iPhone port that runs a GTA VI runner of our family, teaches the stack: waiting instructions that trap, cold memory on storage, leftover vertices from skipped jobs, Vodka Legacy v0.8.11's mesh arenas, and what the iPhone's speed says about ours | Staged; read in the source and on pages 22 Dec, MCD20 from a search summary; nothing has run on the phone |
| [2026-12-22-owner-verdicts](2026-12-22-owner-verdicts/README.md) | The owner's eye verdict on speed try 1 and their yes to fewer cars | Staged |
| [2026-12-23-mesh-switches](2026-12-23-mesh-switches/README.md) | When the runner emulates mesh shaders and barycentrics, and which switches matter for a native driver | Staged |
| [2026-12-23-app-levers](2026-12-23-app-levers/README.md) | App-side speed levers after the first Max FPS run: the game declaration, Samsung's SDK and caps, the untried hint session, Game mode off without Shizuku, a GPU clock for the run log | Staged |
| [../imported/](../imported/README.md) | 18 staged folders from other chats (4–8 Dec), brought in on 15 Dec outside this queue: their IDs clash with later main-line lines. The page says how to fold one in, and what was left out (a rebuilt chain, the judge, kit code needing a port) | Not staged; not re-checked |

The research itself stays in its own folders. Each of those has a `CHAIN-QUEUE.json`: every section no chain line cites yet, with its file and line, its labels, the chain links it most likely belongs to and a status. `python3 kit/f7.py chain queue` prints the totals; `python3 kit/f7.py chain queue FOLDER --status ready --link 12` prints one slice.

| Status | Meaning | What it needs |
|---|---|---|
| ready | The section holds facts and they carry a label (its own, or its folder's) | Reading, then staging here |
| needs a label | Facts, but nothing says where they come from | The source found in the text or its file, then a label |
| nothing to fold in | A heading over its subsections, contents, sources, a few words | Nothing |

## The job of a preparing agent

A session that prepares research for the chain does this and no more:

1. Take one slice of the queue: one folder and one link, at most 20 sections.
2. Read each section at its `file:line`. For each fact the chain does not already hold (`python3 kit/f7.py chain find WORDS`), write one staged line.
3. Put the lines in a new folder here, `YYYY-MM-DD-queue-FOLDER-linkN/README.md`, in the tables below. Run `python3 kit/f7.py chain index --write` and the tests, then commit and push to the session's branch.

It never edits `chain/`, `research/STATE.md` or a report, never renumbers anything, and never opens a pull request. Folding in is a separate step that the owner starts.

### The form of a staged line

IDs take a prefix of the folder's own (two letters and the kind, such as `QD1`, `QL1`, `QO1`) so they cannot collide with the chain's.

| Table | Columns |
|---|---|
| Data | ID · Data (one fact, with its figure and unit) · Label · Source (the file and its section, as a link) · Belongs to (the link, and the chain lines it adds to or contradicts) |
| Logic | ID · What follows · From (staged or chain IDs) · Belongs to |
| Open items | ID · The missing data · How to get it · Needs · It decides |

Rules for every line:

- **One label**, from the project's set: [F7] this phone's own logs, [8E] another Snapdragon 8 Elite device, [other], [doc], [vendor], [report], [inferred], [lead]. A figure not from this phone names the device it came from.
- **Checked or not.** Say whether the line was read again at its outside source (the code, the page) or only in the report. Unchecked lines stay marked so.
- **Contradictions are the point.** When a section disagrees with a chain line, name that line's ID in "Belongs to" and say which is newer.
- **No game material and no personal details**: no account names, serials, signer hashes, dump paths, time zones or local clock times.

## The audit (no AI)

`.github/workflows/chain-prep.yml` runs on GitHub's runners after each source pool run, on every push of research and daily. It runs `python3 kit/f7.py chain prep`: stages the pool here, rewrites every index and queue, and checks every staged line (unique ID, a label, links that open, chain IDs that exist, no personal details). The result is [AUDIT.md](AUDIT.md) and `audit.json`. It commits only those files, never `chain/` or STATE.md. Read the audit before folding anything in.

## Checking the form

`python3 kit/f7.py chain index` fails when an index or a queue is out of date; `cd kit/tests && F7_LOG_DIR=/tmp/f7-logs python3 -m unittest` runs it with the other tests. A section leaves the queue when a chain line cites it, so the queue shrinks only when facts are really folded in.
