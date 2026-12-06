# research/gamenative, link 8: stores, launchers, accounts and saves in GameNative

> **Slice:** `research-gamenative-link8` · **Prefix:** `YH` · **Sections:** 1 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 4 data lines

> **Folded into the chain on 6 Dec 2026:** YHD1 is chain D23.51, YHD2 and YHD4 are D23.52, YHD3 is D23.53; YHL1 is L23.19.

GameNative's store support as of 1.4.2: what needs Valve's Steam client running, how Rockstar titles start for Steam and Epic copies, and how saves survive. The one fact that matters for the GTA V work is a guard: saves kept only inside a container go with it, and GameNative's local cloud-save backup (1.4.1) is the way to keep them before a container is deleted or the app is switched (D16.9).

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 5. Stores, accounts and saves | [gamenative/04](../../research/gamenative/04-features-and-settings.md), section 5 | YHD1, YHD2, YHD3, YHD4, YHL1 | D8.1, D8.28, D16.48, D16.9, C8.3 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| YHD1 | In GameNative, **Steam Type** is Headless (default), Normal, Light or Ultralight, and **Launch Steam Client** is needed, by the app's own description, for EA, Rockstar, Ubisoft and other launchers, multiplayer, some DRM and anti-cheat. | [doc] | report | [gamenative/04](../../research/gamenative/04-features-and-settings.md), section 5 | link 8; adds to D8.24 (Enhanced's container has Launch Steam Client on, Headless) and D8.28 (Steam Type Normal) |
| YHD2 | GameNative's Rockstar support: a launcher stand-in for Steam and Epic copies, with "launch without internet" (1.4.1); Rockstar titles owned on Epic start through GameNative's helper (#2509, #2519); EA and Ubisoft have stores of their own since #2509 (26 Nov 2026), Ubisoft Connect also for Steam copies with cloud saves (#2428, #2438, #2442), under Settings › **Game launcher accounts**. | [doc] | report | [gamenative/04](../../research/gamenative/04-features-and-settings.md), section 5 | link 8; adds to D8.1 (the stand-in) |
| YHD3 | GameNative 1.4.1 has local cloud-save backups with restore (#2355); saves kept only inside a container are lost when the container is deleted (a 16 Nov 2026 guide). | [doc]; [report] (the guide) | report | [gamenative/04](../../research/gamenative/04-features-and-settings.md), section 5 | link 16; a guard for D16.9 (a build switch deletes the containers) |
| YHD4 | Other stores in GameNative 1.4.2: Epic (library, downloads, DLC #2457, cloud saves, offline), GOG (per-DLC installs, cloud saves), Amazon (library, downloads); Xbox in no build, only a branch; Nexus Mods download and import up to 150 GiB per import (#2477). | [doc] | report | [gamenative/04](../../research/gamenative/04-features-and-settings.md), section 5 | link 16; context only |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| YHL1 | Before deleting a GTA V container, or switching GameNative builds (which can wipe every container, D16.9), back up the game's saves with GameNative's local cloud-save backup; once Legacy or Enhanced reaches Story Mode the saves are the only state that cannot be downloaded again. | YHD3, D16.9 | link 16 |

## Open items

None.

## Corrections found

None.
