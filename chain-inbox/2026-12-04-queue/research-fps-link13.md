# research/fps, link 13: GTA V's container, the stack's levers and the translation stack's open questions

> **Slice:** `research-fps-link13` · **Prefix:** `YB` · **Sections:** 7 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 2 of 15 data lines (as staged: 4 of 17)

Links 13, 14 and 17 already hold the container defaults, the measured costs of ntsync, Multiblock and TSO, and the corrected DXVK and VKD3D facts; these sections add the measured levers the chain lacks (thread readings, pinning, the Sleep(0) throttle, an ARM64EC DXVK) and two source reads that answer an open question of the translation note: upstream FEX names the 8 Elite's cores Oryon-1 and turns off their broken RNDRRS, and since FEX-2605 FEX's ARM64EC side tells Turnip to map uncached memory as cached-coherent, an option Turnip gained on 1 May 2026, the day V30 was built, so whether V30 has it is open and confounds a V30 against newer-Turnip A/B.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 3.1 Which edition | [fps/01](../../research/fps/01-action-plan.md), section 3.1 | YBD1 | D8.10, D8.9, L8.10, D8.48, C8.3 |
| 3.2 Container and launcher | [fps/01](../../research/fps/01-action-plan.md), section 3.2 | YBD4 | D17.2, D17.25, L17.9, D17.29, D7.7, D7.6, D17.27, D1.10, D17.16, S14.4, D14.43, D7.10, D13.32 |
| 2. What limits the frame rate | [fps/04](../../research/fps/04-gta-v-in-gamenative.md), section 2 | YBD2, YBD3 | D7.5, D1.9 |
| 5. Stack settings | [fps/04](../../research/fps/04-gta-v-in-gamenative.md), section 5 | YBD5, YBD6, YBD7, YBD8, YBD9, YBD10 | D7.7, D7.39, D13.5, L13.20, D17.21, D17.16, D17.8, L14.13, C14.5, D15.20, D17.24, D1.9 |
| Decision table | [fps/notes/gap-gtav-enhanced](../../research/fps/notes/gap-gtav-enhanced.md), "Decision table" | YBD11 | D15.28, D15.37, D15.39, L15.9, D17.24, C13.10, D1.10, D17.25 |
| Levers | [fps/notes/gtav-gamenative-state](../../research/fps/notes/gtav-gamenative-state.md), "Levers" | YBD12, YBD13 | D16.5, D17.27, D17.45, O17.9, D17.28, D17.29, S17.6, D17.43, C12.3, D15.41, D7.10, D16.3 |
| Open questions | [fps/notes/gtav-translation-stack](../../research/fps/notes/gtav-translation-stack.md), "Open questions" | YBD14, YBD15, YBD16, YBD17, YBL1, YBO1, YBO2, YBO3 | D13.5, D17.23, O13.1, D15.20, D15.41, D14.1, D17.16, D15.37, D15.39 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| YBD1 | Before any GTA V measurement, FPS 01 undoes the diagnosis settings in the container: delete `STEAMHOST_LAUNCH_PARAMS`, `WINEDLLOVERRIDES` and `WINEDEBUG`, turn Wine debug logs off, and set Wine back to proton-11.0-2-arm64ec-13, FEXCore Preset to Intermediate and Display Server to Gamescope. | [doc] | report | [fps/01](../../research/fps/01-action-plan.md), section 3.1 | link 17; a measured run must not carry the launcher-diagnosis variables; note that the Legacy launcher worked only on F7 Wine 7013 (D8.17, D8.18), so going back to arm64ec-13 is for measuring, not for starting |
| YBD2 | The AYN Thor's profile beyond D7.5 (GameNative 1.3.0, Legacy, all Low, 1280x720, 10 Oct 2026): the render thread used 49–59 % of a core, one worker in a sleep loop 42–49 %, the whole CPU about 380–400 % of one core, and no thread filled a core; 1920x1080 against 1280x720 gave 50.1 against 55.4 fps in the driving pass, one run each (10 % for 2.25 times the pixels). | [other] (AYN Thor) | report | [fps/04](../../research/fps/04-gta-v-in-gamenative.md), section 2 | link 13; refines D7.5 (where the CPU time goes) |
| YBD3 | Two weaker reports agree that GTA V is CPU-bound on phones: a Motorola Edge 50 Pro user saw "CPU 87-100 %, GPU only 50-66 %" and no gain from a lower resolution; on the Xiaomi 17T Pro "the frame rate follows the CPU clock". | [report] (Motorola Edge 50 Pro); [other] (Xiaomi 17T Pro) | report | [fps/04](../../research/fps/04-gta-v-in-gamenative.md), section 2 | link 13; supports D7.5's reading; unmeasured on an Adreno 830 |
| YBD4 | GameNative's **Use FEX code caches (experimental)** on made GTA V about 8 fps slower on the Xiaomi 17T Pro (GameNative 1.3.0, benchmark, single runs); the caches need Upload FEX code data on, take a few hundred MB per game and are rebuilt when the FEX version changes. | [other] (Xiaomi 17T Pro); [doc] (the cost) | report | [fps/01](../../research/fps/01-action-plan.md), section 3.2; [fps/04](../../research/fps/04-gta-v-in-gamenative.md), section 5; [fps/notes/gtav-gamenative-state](../../research/fps/notes/gtav-gamenative-state.md), "Levers" | link 17; adds a measured cost to D17.28 and S17.29: keep the caches off |
| YBD5 | On an AYN Odin 3 a Wine patch merged on 20 Nov 2026 (GameNative's semaphore recycling, #142) took a Unity game from 30–31 to 40–44 fps; setting `PROTON_NO_NTSYNC=1` also disables it. | [8E] (AYN Odin 3) | report | [fps/04](../../research/fps/04-gta-v-in-gamenative.md), section 5 | link 13; adds the measured gain to D7.39 and C13.2 (F7 Wine 7014 lacks #142, D13.2) |
| YBD6 | Pinning: on an AYN Odin 3, moving one worker thread of DOOM (2016) to the prime cores gave 52.1 against 51.5 fps and +9 °C, with the main thread not pinned; on an AYN Thor GTA V pinned by hand gave 43.5 against 42.1 fps. | [8E] (AYN Odin 3); [other] (AYN Thor) | report | [fps/04](../../research/fps/04-gta-v-in-gamenative.md), section 5 | link 13; Processor Affinity stays on all cores (D1.9's 3 % is noise) |
| YBD7 | An ARM64EC DXVK was about 4 % slower than the x86-64 one on the AYN Thor. | [other] (AYN Thor) | report | [fps/04](../../research/fps/04-gta-v-in-gamenative.md), section 5 | link 14; bears on L2.13 and D15.41 (GameNative's packages are x86-64): no speed reason to import an ARM64EC DXVK |
| YBD8 | `WINE_SLEEP0_THROTTLE=100,50` took a render thread from 64.0 % to 42.8 % of a core at a locked 60 fps in another game on an AYN Odin 3, one launch each on a test build, with no temperature gain shown; whether GTA V's sleeping worker calls Sleep(0) (caught) or Sleep(1) (not caught) is unknown. | [8E] (AYN Odin 3) | report | [fps/04](../../research/fps/04-gta-v-in-gamenative.md), section 5; [fps/notes/gtav-translation-stack](../../research/fps/notes/gtav-translation-stack.md), "Open questions", question 2 | link 13; adds the measured effect to L13.20; read as temperature and long frames at the same cap |
| YBD9 | GameNative's In-Game Power Control, on a Samsung phone, sends Performance SDK levels with a timeout of 0. | [doc] | report | [fps/04](../../research/fps/04-gta-v-in-gamenative.md), section 5 | link 17; adds to D17.27 and D17.45 |
| YBD11 | In the Enhanced note's decision table, option B (the default VKD3D 2.14.1) lacks at least the distant-texture fix and is only a one-launch comparison; option F, another app such as GameHub, rests on video titles showing Enhanced on Snapdragon 8 Elite Gen 5 phones, with no settings and no Adreno 830 run. | [doc] (B); [lead] (F) | report | [fps/notes/gap-gtav-enhanced](../../research/fps/notes/gap-gtav-enhanced.md), "Decision table" | link 15; adds to C15.4 (VKD3D 3.1) |
| YBD12 | GameNative's Display Server A/B: Gamescope (default) or X11, and on X11 Compatibility Mode off can give inverted colours or crashes; the release notes claim lower latency and less memory and CPU for Gamescope, with no numbers. | [doc] | report | [fps/notes/gtav-gamenative-state](../../research/fps/notes/gtav-gamenative-state.md), "Levers" | link 17; no measured reason to leave Gamescope |
| YBD13 | GameNative offers community configs sorted by "Same device" and a "use known config" action; a config can pin old components. | [doc] | report | [fps/notes/gtav-gamenative-state](../../research/fps/notes/gtav-gamenative-state.md), "Levers" | link 17; adds to D17.29 and S17.30: a config may change the driver or Wine under a test |
| YBD14 | Upstream FEX (FEX-2611 + 149, `efe2bb7`) names Qualcomm CPU part 0x001 "Oryon-1" and 0x002 "Oryon-3" (`FEXCore/Source/Interface/Core/CPUID.cpp`, lines 204–205), and on both turns the RAND extension off, because RNDRRS never returns a random number (`Source/Common/HostFeatures.cpp`, lines 472–479). The Fold 7's cores report part 0x001 (D10.19). | [doc] | src | [fps/notes/gtav-translation-stack](../../research/fps/notes/gtav-translation-stack.md), "Open questions", question 9; FEX at `efe2bb7` | link 13; answers the first half of question 9: in FEX's naming the 8 Elite is Oryon-1; with D2.9 and D10.19 |
| YBD16 | Upstream FEX's `DiskCache` option ("Enables disk caching for code blocks") defaults to false (`FEXCore/Source/Interface/Config/Config.json.in`), with DiskCachePath, DiskCacheMemorySize and other sub-options beside it; whether `FEX_DISKCACHE=1` works in GameNative's FEX 2611-gn-13 ARM64EC containers, and whether it collides with GameNative's own code cache, is open. | [doc] | src | [fps/notes/gtav-translation-stack](../../research/fps/notes/gtav-translation-stack.md), "Open questions", question 7; FEX at `efe2bb7` | link 13; bears on S17.29 (Use FEX code caches) |
| YBD17 | GameNative's frame limiter, read in its source: under Gamescope it is a gate at swapchain acquire in GameNative's Vulkan shim; on X11 it delays the Present extension's idle notification; it never acts through DXVK. | [doc] | report | [fps/notes/gtav-translation-stack](../../research/fps/notes/gtav-translation-stack.md), "Open questions", question 8 | link 14; adds the mechanism to L14.13 and C14.5 |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| YBO1 | Whether GTA V's sleeping worker calls Sleep(0) or Sleep(1) | One session with Wine's sync debug channel or an strace-style trace on the worker (FPS translation note, question 2) | A launch that reaches gameplay | Whether `WINE_SLEEP0_THROTTLE` can touch GTA V at all |
| YBO2 | Whether GameNative's FEX 2611-gn and Turnip V30 carry FEX `b7bfbc3fc` and Mesa `103887766c` | `git merge-base --is-ancestor` on GameNative's FEX branch and on V30's mesa-tu8 commit (`d185f62a24`, Adreno 830 report, section 3.2); no phone needed | Clones of both trees | Whether YBL1's confound exists |
| YBO3 | Whether keeping GTA V off the two prime cores lowers heat without losing a 30 floor (the reverse of PR #121) | A cool-start A/B at a 30 cap with Processor Affinity cpu0–5 against all cores, `f7 bench` verdict and battery temperature | A launch that reaches gameplay | Whether a core mask is a heat lever for GTA V |

## Corrections found

None. (The sections' own dated corrections already agree with the chain.)
