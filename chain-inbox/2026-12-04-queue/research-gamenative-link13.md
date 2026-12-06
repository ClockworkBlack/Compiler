# research/gamenative, link 13: components to add, the anti-cheat mode's limits, and upstream Proton

> **Slice:** `research-gamenative-link13` · **Prefix:** `YL` · **Sections:** 5 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 3 of 6 data lines

> **Folded into the chain on 6 Dec 2026:** YLD1 is chain D34.12, YLD2 D34.13, YLD3 D34.14, YLD4 D34.15, YLD5 D34.16, YLD6 D34.17; YLL1 is L34.4; YLO1 is O34.2. All five sections are cited from chain link 34.

The anti-cheat mode's cost and its builds are held (D13.43, D13.49 to D13.51, L13.23); new is that it cannot reach kernel-level anti-cheat at all and needs the developer's opt-in, so it is no route to GTA Online. GameNative 07 gives a [doc] source (Valve's changelog, via GamingOnLinux) for Proton 11.0-3 bundling FEX 2610, which the chain holds only as a [lead] from the raw report (D13.15). Mesa's source confirms that a Turnip option such as `heap_memory_percent` can be set by an environment variable of the same name.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 7. Adding something the list does not have | [gamenative/03](../../research/gamenative/03-components-for-the-adreno-830.md), section 7 | YLD1 | D14.40 (Contents Manager path), B16.11 and S17.14 (Wine/Proton Manager path), S12.2 (import a driver), D17.44 |
| 8. Games that do not need Wine: the HTML5 runtime | [gamenative/04](../../research/gamenative/04-features-and-settings.md), section 8 | YLD2 | — |
| The answer first | [gamenative/05](../../research/gamenative/05-anti-cheat-mode.md), "The answer first" | YLD3 | D13.43, D13.49, D13.50, D13.51, L13.23, D16.46, D7.7, L7.5 |
| 4. What it does not do | [gamenative/05](../../research/gamenative/05-anti-cheat-mode.md), section 4 | YLD4, YLL1 | D1.4, D15.28, D8.24 |
| 3. Upstream projects | [gamenative/07](../../research/gamenative/07-bleeding-edge-and-upstream.md), section 3 | YLD5, YLD6, YLO1 | D13.9, D13.10, D13.14, D13.15, D13.18, D13.42, D14.1, D14.40, C15.4, D15.28, D1.24 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| YLD1 | GameNative's FAQ: every Turnip driver option (for example `heap_memory_percent`) can be set as a container environment variable of the same name. In Mesa at `d6cc2dc`, `heap_memory_percent` is a driconf float, 0.0 to 1.0, "Percentage of total system memory to report as gpu heap memory (0 = driver default)" (`src/util/driconf.h` line 512), listed for Turnip in `src/freedreno/vulkan/tu_drirc_gen.py` and read by `tu_get_system_heap_size` (`tu_device.cc` line 2163); driconf takes a value from the environment under the option's own name (`src/util/xmlconfig.c` line 431, "overridden by environment"). | [doc] | src | [gamenative/03](../../research/gamenative/03-components-for-the-adreno-830.md), section 7; Mesa at `d6cc2dc` | link 12; a second route besides `TU_DEBUG` (D17.44) for driver options in a container's Environment tab |
| YLD2 | Since GameNative 1.4.1, Chromium-based games (RPG Maker MV and MZ, Electron and Construct games) run in Android's own WebView instead of Wine (#1570); 1.4.2 adds playtime and fixes for wide RPG Maker MV games and CrossCode's DLC (#2543 to #2545). | [doc] | report | [gamenative/04](../../research/gamenative/04-features-and-settings.md), section 8 | link 16; no x86 translation or DirectX layer for these games [inferred] |
| YLD3 | GameNative's anti-cheat mode is a per-game switch for Steam games whose developers allowed Easy Anti-Cheat or BattlEye under Proton, using Valve's Proton anti-cheat runtimes; GameNative's own warning says the account could be banned and that GameNative takes no responsibility. Its author has tried it on one AYN Odin 3, no game named. On the Fold 7 it needs a Steam game, a bionic container and ARM64EC Wine, on 1.4.2. | [doc]; [8E] (the Odin 3 try) | repo | [gamenative/05](../../research/gamenative/05-anti-cheat-mode.md), "The answer first"; [FPS note](../../research/fps/notes/gtav-gamenative-state.md), claim 36 | link 13 and link 16; with L13.23: no account the owner cares about until others report results |
| YLD4 | Kernel-level anti-cheat stays impossible: there is no Windows kernel in this stack (a guide of 16 Nov 2026). Only games whose developers enabled the Proton versions of EAC or BattlEye can use the mode. | [report]; [doc] (the opt-in) | report | [gamenative/05](../../research/gamenative/05-anti-cheat-mode.md), section 4 | link 13 and link 8 |
| YLD5 | Valve's changelog for Proton 11.0-3 (24 Nov 2026) includes "Updated FEX to 2610" (as GamingOnLinux reports it); Proton 12 is not released, and GamingOnLinux expects it after Wine 12, next year. | [doc]; [report] (Proton 12) | repo | [gamenative/07](../../research/gamenative/07-bleeding-edge-and-upstream.md), section 3; [Wine 01](../../research/13-wine-proton/01-deep-research-report.md), "Changes since 25 Nov 2026" | link 13; gives D13.15's FEX 2610 (now [lead], from the raw report) a [doc] source |
| YLD6 | Third-party Proton builds for Android: The412Banner's "bionic layers v19" (29 Nov 2026) packs Proton 11.0-3 and 11.0-2 with the DroidDeck-Proton 11.0-14.1 fixes, GE-Proton 11.0-14 and DroidDeck-Proton 11.0-14.1, for ARM64EC and x86-64, tested by their author on another device; they install through Import .wcp Package; none has a Fold 7 result. | [report]; [lead] (no Fold 7 result) | report | [gamenative/07](../../research/gamenative/07-bleeding-edge-and-upstream.md), section 3 | link 13; with D13.14 (Valve's 11.0-3 runs on Android only through DroidDeck) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| YLL1 | The anti-cheat mode is no route to GTA Online: Rockstar has not opted BattlEye in for Proton (D1.4), and the mode serves only opted-in games (YLD4). Its other use for GTA V, running Enhanced's own program as x86-64 Wine, stays a fallback behind the normal container that passed the Direct3D 12 probe (D15.28, D8.24). | D1.4, YLD4, D15.28, D8.24 | link 13 and link 8 |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| YLO1 | Whether any of The412Banner's bionic-layers Proton builds imports and starts a game on the Fold 7 | Import one `.wcp` through Settings › Emulation › Wine/Proton Manager › Import .wcp Package into a spare container; start a small game; keep the log | The phone; a spare container | Whether a Proton 11.0-3 line exists for GameNative beside GameNative's own test builds (D13.10) |

## Corrections found

None. (YLD5 strengthens D13.15's FEX 2610 from a raw-report [lead] to a changelog [doc]; the two agree.)
