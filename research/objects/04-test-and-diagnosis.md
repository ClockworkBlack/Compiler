# 04. Test and diagnosis on the phone

> *Corrected 3 Dec 2026:* 1 statement below was overturned by later work; it is marked where it stands.

> Status date: 2 December 2026. How a Fold 7 owner can tell which cause is behind pop-in, flicker, vanishing objects or objects turning a wrong colour in *Ocarina of Time* on Banana Native, using only the release app (no root). A few steps need adb and a computer; those are marked. Everything here was checked against Banana Native's own docs, wiki and code on the `android` branch at commit `f885e9e7`. Where a log line or switch only exists in builds newer than v0.3.54 / v0.3.55-preview, that is said.

## 1. Before testing

- **Use a warm cache** unless you are testing warm-up itself. Revisit the spot until the Building shaders label is gone and the log's "draws skipped waiting" count stops rising.
- **Change one thing at a time,** at the same spot, from a save made there (game page › Saves › Back up saves).
- **Keep conditions fixed:** one Fold 7 screen for the whole test (don't fold mid-run), the same Game Booster settings for every run (game resolution at default, Frame Booster off; untested with Banana **[U]**), Frame rate cap 30 (so every game frame lasts 33.3 ms), the phone cool (the overlay's throttle dot green), and Hide everything on (in-game panel › General) so screenshots hold only the game picture.
- **Run a control first** with nothing changed. Banana's debugging guide warns that "no glitch in these 16 frames" proves nothing without a detector (an automatic check of every frame); its next step is a control run with nothing changed, to learn how often the glitch appears.

## 2. Tools in the release app

| Tool | Where | What it tells you |
|---|---|---|
| Share log | Settings › Share log (Help group), or the game's page › Storage › Share log. Share right after the bad run, before starting again | The whole run: build, the settings line with each value's source, `[auto]` per-driver defaults, the driver that really ran, and statistics every 300 frames |
| Log digest | Sent with Share log after a crash; on a PC, `python3 scripts/log_digest.py <log>` from the repository | 50–80 lines: device, driver, verdict, grouped `[RED]` lines, matching symptom entries, and the settings changed from the defaults |
| Readiness check | Settings › Help › Readiness check › Copy report | Driver ID (8 = Qualcomm, 18 = Turnip) and `driver.version` (`0x80320027` on the owner's phone; `0x80320040` on newer Samsung firmware), memory, missing features, last exits and memory kills |
| Overlay | On by default; Settings › Display › Overlay | fps, frame time, GPU ms, throttle dot, RAM. No pipeline counters |
| In-game panel | Back button or edge swipe | Live rows: frame cap, Ocarina's distance sliders, Keep cave walls, Building shaders label, Hide everything |
| Building shaders label | Settings › Display › Building shaders label: Full text | "Building shaders (N)": while N > 0, draws for shaders not yet built are skipped. It does not count Vulkan pipeline compiles |
| Skipped-work notice | Appears by itself; threshold in Settings › Advanced (default 5 %) | "Part of the picture is not drawn": device causes such as refused pipelines. Pipelines still compiling are not counted, so no notice does not rule out warm-up pop-in |
| Extra environment | Game page › Performance › Advanced (tap Show) › Extra environment; one `KEY=VALUE` per line; next start | Sets a diagnostic switch for Ocarina only. A name the build doesn't know produces "is not a switch of this build" in the log, so you know the test did not run |
| Compiling shaders screen | Appears at a start whose pipeline cache lacks earlier runs' pipelines (first start, new driver, new shader chain), only in Preview builds from v0.3.52-preview (90 s cap) and `android` builds after 30 Nov (300 s cap); not in Stable v0.3.54 | A count such as "812 of 1,875". If you tapped Skip, pop-in in the first minutes is expected |

**With adb and a computer** (no root): `android/tools/nxctl.sh` from the Banana repository changes switches live (`nxctl.sh env KEY=VALUE`), takes overlay-free screenshots and prints stats. Set `NX_PKG=dev.bananative.android` for the release app. Live control is documented for the project's test phones; whether it works on One UI is unverified. The new maintainers' first release is signed with a new key and installs once as a new app; whether its package name (and so `NX_PKG`) changes is not yet known.

## 3. Log lines to search for

| Search for | Meaning | Symptom it explains | Builds |
|---|---|---|---|
| `% of draws skipped over the last 300 frames` | More than the threshold of draws skipped for device causes; the tail names the cause | Objects that stay missing | All current |
| `asynchronous:` (inside `[nvn] pipelines up to frame N:`) | Background pipelines queued and made, and `draws skipped waiting K` | Pop-in, or object shapes showing sky, fog or bloom colour | All current |
| `pipeline warmup (last` and `while its draw waited (` | Per second during warm-up: pipelines that waited, timed out, draws still skipped; then each slow pipeline by name | Which object was late, and why | `android` builds after 30 Nov only |
| `not in the prewarm list:` | A route not yet warmed on this driver | Pop-in that should fade with play | All current |
| `not made in 150 ms (DM_VK_CS_WAIT_MS)` | A compute dispatch skipped while its pipeline compiles | Missing or frozen effects; once-only lighting left undone | v0.3.50 to v0.3.54 (on `android` since 4 Dec only with `DM_VK_CS_ASYNC=1`) |
| `: -13; its draws are skipped` | The driver refused a pipeline: its draws stay skipped for the run | An object that stays missing or see-through | All |
| `[longframe]` | A long frame split into compiles, uploads and waits | Stutter rather than pop-in | All current |
| `pipeline cache` | At start: bytes read, or "started empty" because of a new driver or shader library | Whether a run was warm | All current |
| `[shaders-missing]` and `missing: its dispatch is skipped until the shader layer has it` | Shaders the pack lacks, requested from the run-time layer | Geometry or effects missing until the layer builds them | v0.3.40 and later |
| `occlusion queries per frame (counted, precise)` | Occlusion counting is on | Confirms the normal path; totals don't isolate lost counts | Builds from 8 Nov |
| `GPU waits up to present` | Cross-queue waits; healthy reads "released early by nothing" | Early releases near a lighting flash point at ordering | All current |
| `a GPU wait parked queue` | A consumer ran without its producer | A possible one-frame lighting change | v0.3.5x |
| `texture pool reads:` | Textures read only through the pool, made on first read; "X IDs read" = 0 on Qualcomm meant lightmaps were never made | Black walls, or a frame or two of black after loads | Since 10 Nov |
| `has no view of shape 0x9` | A material samples a 3D texture as a 2D array, so it reads zeros (issue #267) | Possibly untextured or flat-coloured NPCs and awnings, or red washes; the line fired at the same moment as these, but which picture fault it causes is unconfirmed | Current |
| `image cache` | Limit, pruning, pressure | Textures going blurry, re-streaming or coming back empty | Current |
| `because driver_id=` | Per-driver defaults, for example mesh draws through compute on Qualcomm | Which driver path ran | Current |
| `settings: Resolution` (the `[nxlaunch] settings:` line) | Each recommended setting and game option (Resolution, GPU driver, Upscaler, frame cap, Full vegetation, Speedhack, Keep cave walls and others) with its value and source | Check first: Speedhack on, Full vegetation off, Keep cave walls off. Distance sliders are not on this line; the `oot …` lines show them | All |
| `oot far:`, `oot lod:`, `oot shadow:`, `oot foliage:`, `oot fog:` | An Ocarina distance lever is active | Pop-in by design | Levers of 16 Nov |
| `[dm] [vk] driver:` and `did not take:` | The driver that actually ran; a custom driver that silently fell back | A driver A/B that wasn't one | Current |
| `started with the game's FPCR` | The flush-to-zero compile fix is present | Rules out the old over-bright compile setting | Since 8 Nov |
| `mesh draws through compute` and `some mesh workgroups were not drawn` | Which mesh path runs; arena overflow | Speckled grass, missing mesh pieces in Hyrule Field | v0.3.12 and later |
| `is a known damaged file`, `is not a zstd stream` | Damaged game files from an incomplete copy | White or missing textures no setting fixes | Current |

## 4. A/B switches

Safe for play:

| Switch | How | Isolates |
|---|---|---|
| Keep cave walls on / off | Game settings › Game, or the in-game panel (live) | Geometry the game culls because Qualcomm's occlusion counts read 0. No visible effect on Turnip (the switch still splits passes there) |
| GPU driver System / Turnip v27.0.0-R3 | Settings › GPU driver › Install… › Download…, then the game's GPU driver row; warm each driver's cache first. *Corrected 3 Dec 2026 (Banana Native v0.3.54 (41b24b42ee, public mirror github.com/Kaoz625/BananaNative), `MainActivity.java` lines 827–828 and 893–894, `GameSettings.java` lines 353 and 427, read 3 Dec 2026; chain D3.22):* install under Settings › System › GPU driver › Install… › Download…, then pick it on the game's page › Performance › Speed › GPU driver; the all-games pick does not reach Ocarina while its recommendation applies | Qualcomm-driver faults (lost counts, push-descriptor shards, clothing colour flips) against host or game issues |
| Background pipelines off | Game settings › Performance › Advanced (restart) | Pop-in and coloured shapes from skipped draws |
| Hidden layers off: keep it Off | Game settings › Game | Objects glowing because a dropped shader was a lit material |
| Distance sliders to Auto | In-game panel (live); check the `oot …` log lines | Pop-in by design against a fault |
| Full vegetation | Game settings › Game (restart) | Plants that are left out rather than missing by a fault |
| Upscaler SGSR 1 / FSR 1 | Settings › Help › Tester settings, then the game's Upscaler row | An over-bright run from FSR 1 |
| Skipped-work notice at 1 % | Settings › Advanced | Smaller device-caused gaps |

Diagnostic only (remove the line after one test run; these make the picture or speed worse):

| Switch | How | What it shows |
|---|---|---|
| `DM_VK_OQ_SPLIT_EVERY=4` | Extra environment or `nxctl.sh env`, with Keep cave walls on; `android` builds after 30 Nov only | Whether blinking follows the split spacing |
| `DM_VK_OCCLUSION=0` | Extra environment (restart) | Whether vanishing follows occlusion counts; lights and fog then flicker |
| `DM_VK_PSO_WAIT_MS=0` | `android` builds after 30 Nov | Brings back skipping at once, to reproduce warm-up colours on purpose |
| `DM_VK_PCACHE=0` | Extra environment (restart) | Forces a cold start every run |
| `DM_VK_CS_ASYNC=0` (v0.3.54; the default on `android` since 4 Dec) | Extra environment or `nxctl.sh env` | Missing or frozen effects from skipped compute dispatches (the frame waits instead) |
| `DM_VK_EVENT_WAIT=0`, `DM_VK_GATE_EVENT=0` | Extra environment (restart) | Whether a lighting flash follows cross-queue ordering |
| `DM_VK_GUEST_FPCR=1` | Extra environment (restart; every pipeline is made again) | Over-bright or yellow-white looks tied to the compile environment |
| `DM_VK_POOL_EAGER=1` | Extra environment (experimental) | One-frame black surfaces from textures read only through the pool |
| `DM_VK_NANSCAN=1` | Extra environment (restart) | Passes writing NaN or blown-out values: white blotches, bloom fireflies, the mist cloud |
| `DM_VK_SKIP_FS=<pixel shader key>` | `nxctl.sh env` live (up to 8 keys), then clear it | Whether one shader makes a glow, cloud or slab |
| `DM_VK_DRAW_SKIP_KEY=<key>` | Extra environment (restart) | One shader's draws removed for a whole run (bisection) |
| `DM_VK_PUSH_AFTER_SET=0` (it is 1 by default on Qualcomm in such a build) | Only in a build of open PR #661, and none is published; live through `nxctl.sh env` | Brings the Kokiri shards back, and possibly tunic colour flips, to confirm the fix |

## 5. Test spots

| Place | Look at | Known issue there | Method |
|---|---|---|---|
| Link's house | Walls away from the lanterns, the window, Link's outline | Black walls from pool-only lightmaps (fix awaits a phone check); white zig-zags at the window on Qualcomm (open) | Stand still; screenshot pairs; check `texture pool reads` |
| Kokiri Forest path, village, treehouses, the roots between the big trees | Hard-edged white, yellow or blue shards between roots; distant canopy and a cliff slab; clothing colours as you approach; white specks | Shards on Qualcomm (open PR #661); canopy pieces and a cliff slab gone in 15 of 80 shots at split spacing 4, 0 of 30 at 3 **[M, PR #629: Odin 3 Portal, Qualcomm `0x80320048`, on a build that also had PR #661 and a mist patch]**; clothes red far and green near on Qualcomm (#546); white streaks from mesh draws through compute | Fixed camera, a screenshot every 2 s in runs of 16–30; Keep cave walls live; driver A/B |
| Kokiri Forest pond | The water and its reflections as the camera is raised and lowered | Black water and wrong reflections (cube faces drawn into the wrong layers), seen in another runner on Qualcomm `0x80320048`; untested in Banana and on Samsung's driver | Raise and lower the camera from one spot; screenshot pairs; Share log |
| Kokiri Forest exit (the root arch) and entrance roots | A soft white cloud over the ground that flashes with the camera angle; thin roots | Mist shader NaN, both drivers (open PR #662); roots lost with the split off | Walk from the cave mouth to the exit turning the camera; count saturated-white pixels |
| Hyrule Field (the stump past the forest exit, trees, far fences) | Objects gone while the camera is still; white grass tips; a hard horizon | Stump gone in 11 of 48 shots at spacing 4, 0 of 32 at 3 **[M, PR #629: Odin 3 Portal, Qualcomm `0x80320048`, on a build that also had PR #661 and a mist patch]**; trees and fences lost with the split off; horizon only if Draw distance is set | Camera still, screenshots 2 s apart |
| Deku Tree B1 | The far rock wall and the stone block | Lost with the split off; drawn at spacing 3; mild flicker at 8, strong at 16 **[M, PR #629: Odin 3 Portal, Qualcomm `0x80320048`]** | Stand still; Keep cave walls live |
| Death Mountain Trail cave walls and arch | Sky through walls at a fixed angle; a rock | Hole in 476 of 540 video frames without the split, 0 of 540 with the split at every report **[M, game note: Odin 3, downloaded Qualcomm 891.14]**; not yet checked at the every-3rd spacing | Record the same pan with the option off and on; count frames |
| Castle Town market and fountain | Glowing stalls, barrels, walls and banners; a red column from the fountain; an orange-yellow bar; untextured NPCs and awnings | White-green glow only with the Hidden layers off option switched on, from a shader key removed in v0.3.40 (16 Nov), so current builds should not show it; red column and orange bar on downloaded Qualcomm 819.2/837.6 drivers on an Adreno 740 (cause unknown; never reported on an Adreno 830); binding 257 zero reads (#267); Turnip V39 warm-up glow | Speedhack off; screenshots at fixed views |
| Temple of Time | Red slabs with glowing orange edges; white-orange streaks on the floor | Seen on an Adreno 740 with Qualcomm 837.6 before a GPU hang (#409), not analysed | Screen recording; Share log |
| Zora's Domain | White flashing on rocks, pillars and buildings; a pattern in the water | Odin 3 Ultra (Adreno 830) with a downloaded Qualcomm 891.14 driver, not the system driver, on v0.3.45 (#495, closed into #546); not traced | Fixed view; driver A/B |
| Lon Lon Ranch (route: Talon, castle courtyard, Zelda, Hyrule Field, Lon Lon) | Textures reloading, blurry or empty | Low-memory kills 1.5–2 minutes after arriving, in 6 of 7 runs on a 12 GB Odin 2 **[M, PR #700 (#438): Adreno 740 on Turnip; not run on Qualcomm's driver]** | `DM_VK_IMG_DIAG=10`; watch the image cache lines |
| Any grassy spot, then the item menu | Cut-grass debris and drops (rupees, hearts), item glints, fairies, the pause-menu item previews | No item-specific report exists. Glints, fairy glows, magic and fire are probably blended draws that stay skipped until their pipeline is built (even with PR #660) **[U]**, and effect compute can be missing or frozen while it compiles | After a cold start, cut grass and watch the drops; open the item menu twice and compare the two views |

The maintainers' own saves are private. Make your own with Back up saves at each spot.

## 6. Counting methods

1. **Screenshot sampling** (PR #629): one screenshot about every 2 s, in runs of 16 or 30, at least two runs per setting. Count the shots where the object is gone or wrong and write "gone in k of n". PR #629's counts came from a build that also had PR #661 and a mist patch; on other builds sky shards and the white cloud can cover the Kokiri path and forest-exit views, so count only the object under test and note shards or cloud separately.
2. **Video frames** (the Death Mountain Trail study): record the same pan or standing view, extract every frame with `ffmpeg`, and count frames showing the fault after the switch has settled.
3. **Pixels in a box** for colour events: PR #661 counted white pixels in two boxes over the shards (2,037–5,142 without the fix, 0 with it); PR #662 measured the share of saturated-white pixels (0.6–0.8 % against 0.0 %).
4. **Single-frame flicker** (Swap2-Native's method): a 6–8 s recording with the camera still. Merge repeated recorder frames into game frames, then count the pixels that change in one game frame and change back in the next. Report the mean and peak share. Wind-blown grass counts too, so pick a still spot or mask it. nxnative uses a 32×18 luminance grid and flags groups of cells that dip for exactly one frame.
5. **Check flagged frames by eye,** and note the clock time of each event so it can be matched to the log (statistics come every 300 frames, about 10 s at 30 fps).
6. **To find the draw responsible,** bisect live with `DM_VK_SKIP_FS` or `DM_VK_BISECT` through `nxctl.sh`, or with `DM_VK_DRAW_SKIP_KEY` at a restart, until one shader remains.

The phone's own screen recorder must record at least the game's frame rate to catch single-frame events; Samsung's recorder's rate and overhead are undocumented **[U]**.

## 7. Reporting upstream

Use the Android bug form at [git.eden-emu.dev/Wick3dPhant0m/BananaNative](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues). For flicker or white or black patches on Qualcomm's driver, comment on tracking issue [#546](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/546); for a crash or lost GPU on Qualcomm, [#409](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/409); for the 3D-texture line, [#267](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/267). No Ocarina visibility report from a Fold 7 exists yet, so one would be new information.

Title: *Ocarina of Time 2.0 on Galaxy Z Fold 7 (Adreno 830, driver): symptom at place.* Include:

- what happened: pop-in that fills in, an object gone for one frame, an object gone while the camera is still, or a colour change (gold, then normal); the exact place and camera angle; every time or k of n; cold or warm start; minutes played; inner or cover screen;
- the phone model number, RAM (12 or 16 GB) and Android version;
- the driver: System with `driver.version` from the Readiness check, or the exact Turnip build;
- the game: `0400486024DEC000`, update 2.0 (v131072);
- the Banana build tag from Settings › About and the update channel from Settings › Updates;
- the Readiness report text, and Share log right after the symptom (one log per A/B arm, with the clock time of each event);
- the settings changed from the defaults (the log has this block), an A/B table (arm, switch, k of n, fps, GPU ms, throttle dot), and the key log lines from §3;
- screenshots or a short recording made with Hide everything on, and a save from Back up saves.

Never attach or link game files, keys or firmware.

## Sources

- [android/TESTING.md](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/android/TESTING.md) and [docs/agents/05-debugging.md](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/agents/05-debugging.md)
- [wiki: Troubleshooting](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/wiki/Troubleshooting), [Side panel in game](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/wiki/Side-Panel-In-Game), [Live shader building](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/wiki/Live-Shader-Building), [Heat and battery](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/wiki/Heat-and-Battery)
- [docs/env_switches.tsv](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/env_switches.tsv)
- [android/README.md](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/android/README.md) and [android/GUI.md](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/android/GUI.md)
- [Ocarina game note](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/games/0400486024DEC000/README.md)
- Pull requests [#629](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/629), [#660](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/660), [#661](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/661), [#662](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/662), [#700](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/700)
- [Swap2-Native's Ocarina note (flicker counting)](https://github.com/mamcjr/Swap2-Native/blob/main/dm/games/0400486024DEC000/README.md) and [nxnative rendering.md (luminance-grid detector)](https://github.com/seedds/nxnative/blob/main/docs/reference/rendering.md)
