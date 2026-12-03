# 13.8 Troubleshooting

> Part of [report 13](README.md). Read its status box first: where this file and [STATE.md](../STATE.md) disagree, STATE.md wins. For this repository's log reader, see `python3 kit/f7.py heat log <file>` ([report 12](../12-fold7-heat-fix/README.md)); for picture faults, see [objects/](../objects/README.md).

## 8. Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| Minutes of loading, 1–20 fps, black frames at first | Cold driver pipeline cache | Let it run or restart; warm starts are much faster; don't change drivers mid-test |
| Black screen on the stock driver (old builds) | Missing `VK_EXT_map_memory_placed` | Update (PR #32 FD-aliasing fallback, v0.2.4+) |
| "GPU driver lost" | Driver hang under load (seen on A830/A840 with both drivers) | Switch driver for that game; turn off Instanced draws and Classic render passes; cool the phone |
| Game killed after minutes / "out of memory" / `vm.max_map_count` | Memory-map exhaustion or RAM | Update (v0.3.1 and v0.3.40 fixes); RAM saver; close background apps |
| Stuck at about 20 fps after the main menu | System lowered the GPU clock in the menu | **Keep GPU clock up** on |
| OoT walls or rocks vanish on Death Mountain Trail | Qualcomm driver fault | Enable **Keep cave walls** |
| Prepare stops ("Finding the shaders", 18%, 96%) | Fixed bugs in 0.3.40–0.3.52 | Update; prepare on a PC or Mac |
| Sound cuts out (Mario Tennis Fever) | Open known issue | None yet |
| Crash at the opening with an unsupported phone language | Language fallback | Set the game language per game (fixed in 0.3.40) |
| Warm phone, falling fps | Thermal throttling (overlay dot turns red) | Cooler on bare glass, case off, 30 cap, Performance preset, no frame generation |

**Logging:** use Share log under the game page's Storage tab and attach it to an issue together with phone, Android version, driver and game. The crash notice names the log's likely cause (v0.2.5+), and an issue bot posts a log digest. Readiness check and the overlay's battery/CPU items are the first diagnostics to check. Before posting a log anywhere public, take out personal details (account names, dump paths, time zones), as this repository's rules require.
