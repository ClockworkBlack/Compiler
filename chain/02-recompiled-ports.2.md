# Link 2, page 2: recompiled ports, the faster route where it exists, continued

Page 2 of [link 2](02-recompiled-ports.md), whose first page holds the question, what the link rests on and the earlier lines. Lines here continue link 2's numbering (`python3 kit/f7.py chain next 2` gives the next free IDs) and are never moved to another page.

## Data

| ID | Fact | Label | Source |
|---|---|---|---|
| D2.74 | Recompia v0.18.1 (28 Nov 2026, GPL-3.0) is a single ARM64 APK that builds *Pokopia* on the phone from the user's own copy; it needs Android 11 or later and Vulkan 1.3 (report 06, 30 Nov 2026). Refines D3.5: Recompia v0.18.1 of 28 Nov, GPL-3.0, Android 11 or later and Vulkan 1.3. | [doc] | [06-switch-2-games-natively-alongside-windows-stack](../research/06-switch-2-games-natively-alongside-windows-stack.md), section 1; section 2.2 |
| D2.75 | Hookshot (v3.0.1) and its forks Longshot, Mako and HeyListen are x86-64 desktop recompiles of the Switch 2 Ocarina (report 07, 30 Nov 2026); Hookshot is GPL-3.0-or-later, and its README says the repository holds no game, keys or executable. | [doc] | [research/07](../research/07-closing-open-challenges-banana-anka.md), section 7; section 3.7 (the licence) |
| D2.76 | Longshot v3.2.0, a PC recompile of the Switch 2 Ocarina, ran at 102.1 fps at 1080p on an RTX 3090 (its release page, as report 06 relays it); streaming it from a PC is the only route to 60 fps the earlier reports name, untested on the Fold 7. | [other] (a PC with an RTX 3090) | [fps/notes/prior-ocarina](../research/fps/notes/prior-ocarina.md), section 1 |
| D2.77 | **Partly replaced by D3.48.** Was: "OoT Native on an AYN Thor (Adreno 740, 16 GB) reached early 3D gameplay at 12–13 fps and 0.60–0.82× game speed (the project's own figures, as report 06 gives them, 30 Nov 2026), against report 05's 'about 15 fps' on the same device. Refines D2.16: report 06's 12–13 fps at 0.60–0.82× game speed for OoT Native on the AYN Thor." | [other] (AYN Thor) | [fps/notes/prior-ocarina](../research/fps/notes/prior-ocarina.md), section 3 |
| D2.78 | RaymanOriginsRecomp, an Xbox 360 recompile (XDanfr/RaymanOriginsRecomp README, main, read 7 Dec 2026): stock XenonAnalyse finds 0 jump tables in Rayman Origins, as its compiler reorders instructions and inserts `nop`s; the project's `tools/jumptables` simulates each switch block instead of matching fixed patterns and resolves all 173. | [doc] | [research/10](../research/10-gemini-fact-check-of-research-archive.md), "Day-One System for Console Static Recompilations: RecompForge-ARM64"; the README of XDanfr/RaymanOriginsRecomp, main branch, read 7 Dec 2026 |
| D2.79 | RaymanOriginsRecomp, a native ARM64 Android recompile of the Xbox 360 game (its README, main, read 7 Dec 2026; the project's own figures): its own Vulkan renderer runs levels at 60 fps at full resolution in true 19.5:9 widescreen on a Galaxy S23 (Android 16), and at 60 fps on a Galaxy A56 (Xclipse GPU); it also runs, unmeasured, on a Redmi 10C (Adreno 610). | [other] (Galaxy S23, Galaxy A56, Redmi 10C; the project's own figures) | [research/10](../research/10-gemini-fact-check-of-research-archive.md), "Day-One System for Console Static Recompilations: RecompForge-ARM64"; the README of XDanfr/RaymanOriginsRecomp, main branch, read 7 Dec 2026 |
| D2.80 | Most 128-bit AVX instructions map to one NEON instruction, plus zeroing the register's upper half; `movemask`, `blendv`, `shuffle_epi8` with odd masks and `dp_ps` take several. FEX hides RDRAND and RDSEED on Oryon (D13.243, D13.228, D13.78). Refines D2.9 | [doc] | [04](../research/04-native-arm64-builds-vs-avx-translation.md), Key Findings 1 and 2; [audit 01](../audit/2026-12-03/01-routes-ports-build.md), "(a) Claims that are wrong, loose or out of date" |

## Logic

| ID | From | Therefore |
|---|---|---|
| L2.17 | D2.79, D3.36, D2.12, C2.1 | The ports that already run as native Android APKs (Rayman Origins at 60 fps on a Galaxy S23; Recompia on a Snapdragon 8 Gen 3, with no frame rate given) show, on the projects' own word, that the native-APK rung can work on older Snapdragon phones; none has been run on the Fold 7, so rung 1 stays a plan here |

## Conclusions

| ID | From | Conclusion | Status |
|---|---|---|---|

## Where the detail is

| ID | Topic | Read | What is there |
|---|---|---|---|
