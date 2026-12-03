# Link 1: which route for each game?

**Question.** Can GTA V, GTA VI and NFL Street run on the Fold 7, and by which route: recompile, translate, emulate or stream?

**Rests on:** nothing; this is the start. **Leads to:** [link 2](02-recompiled-ports.md), [link 4](04-what-to-build.md), [link 8](08-gta-v-on-the-phone.md).

**Read in full:** [report 01](../research/01-windows-pc-games-on-galaxy-z-fold-7.md), [report 02](../research/02-cutting-edge-fixes-build-vs-use-roadmap.md).

## Data

| ID | Fact | Label | Source |
|---|---|---|---|
| D1.1 | The phone: Galaxy Z Fold 7 SM-F966U1, Snapdragon 8 Elite for Galaxy, Adreno 830, 16 GB, no root. (The reports only say "12/16 GB"; 16 GB is the 1 TB model) | [F7] | [STATE](../research/STATE.md), "The phone"; 01 section 6 |
| D1.2 | No practical tool recompiles a large, protected x86-64 Windows game such as GTA V into an Android app, and Rockstar's terms (section 2.3) forbid decompiling it or making derivative works. A compatibility app (GameNative) runs your own PC copy unchanged | [doc], [report] | 01, opening and section 2 |
| D1.3 | GTA VI launched 19 Nov 2026 for PS5 and Xbox Series X/S only; no PC version is announced (Q1 2027 is one press report). Xbox Cloud Gaming streams it to Xbox consoles only; Rockstar confirmed Remote Play on both consoles | [vendor], [report] | 01 section 1, "GTA VI" |
| D1.4 | GTA Online needs BattlEye (on PC since 17 Sep 2024). BattlEye supports Proton only when the publisher opts in, and Rockstar has not; its FAQ says the Steam Deck cannot play GTA Online. Story mode still works there | [vendor] | 01 section 1, "GTA V on PC"; 02 section 1 table |
| D1.5 | A community guide (ImRetroidGaming, 17 Jan 2026) reports NFL Street Reborn's pre-3.0 release running in official Dolphin for Android, with rosters and HD textures; the device is not named. Version 3.0 on Android is unconfirmed | [report] | 02 section 5.2 (the 3.0 limit: 02's correction note, citing 03, B6) |
| D1.6 | Working translation stacks exist and are maintained by others: Wine/Proton with FEX or Box64, DXVK and VKD3D-Proton, Turnip. The Adreno 830's device setup is in upstream Mesa since 26.1.0 (6 May 2026) | [doc] | 02 sections 2.1 and 4.1; 01 section 3 |
| D1.7 | The recommended stack's parts were verified, but its settings were measured on an AYN Thor (Snapdragon 8 Gen 2), not on a Fold 7. Report 02 found no controlled GTA V run on a Fold 7 or S25 Ultra | [other] | 02 section 1 table; sections 3.2 and 8.2 |
| D1.8 | GameNative's crowd database, 180 days to 29 Nov 2026, GTA V Legacy: Fold 7, 217 sessions, 67% "playable" (15 fps or more for over 60 s), median 32 fps; Galaxy S25 Ultra 450 sessions, 62%, 31; AYN Odin 3 2,225 sessions, 70%, 38. Self-reported; settings and drivers are not published | [F7], [8E] (crowd data) | 01 section 4; 01 Caveats |
| D1.9 | The one controlled test (tarikbc/gtav-android: AYN Thor, 8 Gen 2, 16 GB, fan-cooled at 86–88 °C, GameNative 1.3.0, Legacy 1.0.3889.0, Epic copy). Prologue: 31.3 fps at the defaults (800×600, VSync Half), 59.5 at 720p borderless with VSync off. Benchmark pass 4: 42.1 base, 48.6 with the GPU at its top clock, 56.4 with the game pinned and the launchers parked on small cores. 1080p cost about 10%. Run-to-run variance up to 10% | [other] | 02 section 3.2 |
| D1.10 | On the same AYN Thor: the Rockstar launcher did not start the game under Box64 with x86-64 Proton and started 3 of 3 times under FEX with ARM64EC Proton; TSO off gave 57.1 against 52.5 fps and one crash in about ten runs; without `WINEESYNC` 5.7 fps; 1 of 2 sessions at 1080p was killed for memory (free RAM fell to 3.3 GB) | [other] | 02 sections 3.1 and 4.3 |
| D1.11 | Reviewers' Fold 7s kept 45.4% (HotHardware, 20 loops of 3DMark Wild Life Stress), 52% (Tech Advisor) and 64.3% (SlashGear) of their first score. The body is 4.2 mm thin unfolded | [F7] (reviewers' phones) | 01 section 4, "Thermal reality"; 02 section 3.2 caveat |
| D1.12 | GTA V Legacy is DirectX 11 and 125 GB; Enhanced (4 Mar 2025) is DirectX 12 and 105 GB. DXVK (DirectX 11) is the more mature path on Adreno. The Fold 7 has no microSD; 16 GB comes only with 1 TB | [doc] | 01 section 1, "GTA V on PC"; 01 section 6 |
| D1.13 | Turnip on Adreno 8xx is still labelled experimental and has no Khronos conformance. Known Adreno 830 faults: hangs in GMEM rendering (workaround `TU_DEBUG=sysmem`), and a cache-size typo of 19 Nov 2026 fixed in Mesa main on 20 Nov. GameNative v1.4.0 bundles Turnip Gen8 V38 and v27.0.0-R1. Vortek rendered on an Oppo Find N5 (8 Elite) with performance "iffy at best". A Fold 7 bug report of 4 Nov 2026 shows stock driver 0800.64.8 | [doc], [8E], [F7] (another owner's phone) | 02 sections 2.1–2.4 |
| D1.14 | Versions on 30 Nov 2026: GameNative v1.3.0 (Oct 2026) added headless Steam and Rockstar support, tested with GTA V Legacy; v1.4.0 (5 Nov) made gamescope the default renderer on Adreno; v1.4.1 (25 Nov) ships FEX 2611-gn-8 and fixed the FPS limiter. Box64 is at 0.4.4. Gamescope's frame generation can show 60 for a rendered 30 or 20 | [doc] | 01 sections 3 and 4; 02 sections 2.4 and 4.1 |
| D1.15 | The author of the controlled test reports that Rockstar would not activate their Steam copy, so they measured an Epic copy; the Steam path is the less tested one | [report] | 02 section 3.2, last paragraph |
| D1.16 | No EA game called "NFL Street 2026" exists; NFL Street 1–3 (2004–2006) were console-only. NFL Street Reborn is a free fan mod of NFL Street 2 that works only with the US GameCube disc (game ID GN7E69). Version 3.0 (12 Sep 2026) ships as a PC launcher with its own Dolphin fork; Android is not supported officially; online play runs through that launcher, on PC, Mac and Steam Deck only | [doc] (the project's own site) | 01 section 1, "NFL Street 2026"; 02 sections 5.1 and 5.2 |
| D1.17 | No static recompiler has been shown on any AAA PC game; research lifters handle only small binaries; one would still need Wine for the Windows and DirectX side. Every production system (Microsoft's, Apple's, FEX's disk cache since 2609) is a hybrid that falls back to a JIT. Console recompiles need per-game work; no NFL Street 2 decompile or recompile was found | [doc] | 02 sections 6.1 and 4.4 |
| D1.18 | Take-Two enforces its terms: it sued the re3/reVC developers (Sept 2021, settled 3 Apr 2023), stopped a native GTA V Android port (Sept 2026), sent four notices against GTA V ports on 18 Nov 2026 and removed the GTA VI recompile Leonida with 3,007 repositories on 24 Nov 2026. Its notices say a "bring your own files" disclaimer does not shield the developer | [report] | 01 section 2; 02 section 8.1 |
| D1.19 | Report 02 found no tool that sweeps driver, translator, DXVK and resolution and records crashes and frame times, and that GameNative's core pin does not reach games started by a launcher | [doc] | 02 section 7; section 3.1 |

## Logic

| ID | From | Therefore |
|---|---|---|
| L1.1 | D1.2, D1.4 | On the phone itself GTA V can only run unchanged through a Windows translation layer, and only in story mode |
| L1.2 | D1.3 | GTA VI cannot run on the phone: there is no Windows program to translate. The only legitimate route is Remote Play from your own console |
| L1.3 | D1.5, D1.16 | NFL Street goes through Dolphin, not the Windows stack: build the patched image on a PC with Reborn's launcher from your own disc, then copy the image and the `GN7E69` texture folder into official Dolphin for Android. The phone gets offline play only. Running the Windows launcher in GameNative would put Dolphin's JIT under a second JIT (02 section 5.4) |
| L1.4 | D1.6, D1.17, D1.18 | A recompiler for PC games would take years, would still need Wine, would not beat FEX with ARM64EC Wine, and carries legal risk; the translators' caches already give most of the "ahead of time" gain. Building one would repeat finished work (02 section 6.3) |
| L1.5 | D1.7, D1.9 | Every frame-rate figure at this point is borrowed from other hardware and must be measured on the phone |
| L1.6 | D1.8, D1.9 | Report 02 read the crowd median of about 30 fps as partly a settings artefact, not a ceiling set by translation: on the Thor, settings alone moved the game from 31.3 to 59.5 fps, and 1080p cost only about 10%, so the game is CPU-bound there. Its wording, "VSync Half locks 30", was corrected later (D7.8) |
| L1.7 | D1.10, D1.14 | Use FEX with ARM64EC Proton, not Box64: it is the only path on which the Rockstar launcher started. Keep TSO on for long sessions and stay at 720p for memory |
| L1.8 | D1.12, D1.8 | Choose Legacy over Enhanced: DirectX 11 through DXVK is the mature path and Legacy has the most Fold 7 data |
| L1.9 | D1.13 | No single Turnip build can be trusted on the Adreno 830, so drivers are tried in a fixed order: the build GameNative bundles first (the crowd data rests on it), then a community build dated after 20 Nov 2026, the system driver as the stable fallback, Vortek last. Retry a hanging build with `TU_DEBUG=sysmem` before dropping it |
| L1.10 | D1.8, D1.10, D1.13 | The one-in-three failure rate has nameable causes, each with a fix (launcher path, memory, Android's process killer, a driver bug, an unsafe preset). Work them as a test matrix, three runs per cell because variance is up to 10% |
| L1.11 | D1.9, D1.11 | The Thor's numbers came with a fan; the Fold 7's chip is faster but it sheds heat far worse, so expect less and cap the frame rate with headroom. Report 02's plan, 40–50 fps bursts and a 30–40 sustained cap, is an estimate |
| L1.12 | D1.15 | The Steam copy may fail at Rockstar's activation however good the stack is; link the Rockstar account to Steam first. This is the fault [link 8](08-gta-v-on-the-phone.md) met on the phone |
| L1.13 | L1.4, D1.19 | Build around the existing apps instead: first a known-good config pack with a benchmark harness, then small GameNative patches, then driver testing |

## Conclusions

| ID | Conclusion | Status |
|---|---|---|
| C1.1 | GTA V Legacy, story mode, in GameNative (bionic container, Proton 11 ARM64EC, FEX) | Holds. First tried on the phone in [link 8](08-gta-v-on-the-phone.md) |
| C1.2 | GTA VI: not locally; Remote Play from your own console only | Holds |
| C1.3 | NFL Street Reborn offline in official Dolphin for Android 2609b or newer, from an image patched on a PC; online only by streaming from the PC | Holds; nothing run on the phone yet (O9.9) |
| C1.4 | Use and extend the existing translators and Dolphin; do not build a recompiler or translator | Holds; a standing decision |
| C1.5 | GTA V settings as report 02 left them: GameNative v1.4.1, FEX 2611 on the INTERMEDIATE preset, DXVK, 1280×720 Windowed Borderless, everything low, the game's VSync off, a 30 or 40 cap in the launcher's limiter, TSO on, the GPU clock floor raised, the game pinned | Partly replaced: the cap is 30 (C7.3); the pinning advice was corrected (see below); the GPU clock floor is unmeasured on the phone |
| C1.6 | Driver order for Windows games (02 section 2.6): 1 Turnip Gen8 V38 as bundled; 2 Banners-Turnip A8xx dated after 20 Nov 2026; 3 Turnip v27.0.0-R1, `v26.0.0_R6` or `v26.2.0_b3`; 4 the system Qualcomm driver; 5 Qualcomm 842.6 (unofficial repackaging; never commit it); 6 Vortek | Not tested as an order on the phone. For Ocarina the order is reversed: the system driver first (C3.1) |
| C1.7 | Reliability playbook (02 sections 3.1 and 3.5): FEX with ARM64EC for the launcher; 720p and closed background apps for memory; the phantom process killer off over adb; TSO on; another Turnip build or `TU_DEBUG=sysmem` on a black screen; a frame cap against slowdown; then the test matrix | Holds as a checklist. The launcher's faults on the phone turned out to be others (L8.2) |
| C1.8 | Expect 40–50 fps bursts and a 30–40 sustained cap on the Fold 7 (an estimate) | Replaced: the honest target is 30 (C7.3); GTA V is still unmeasured on a Fold 7 (D7.13) |
| C1.9 | Build roadmap, ranked (02 section 7): 1 config pack plus sweep and benchmark harness; 2 GameNative patches (pinning, thermal-aware pacing, Samsung fixes); 3 Adreno 830 Turnip testing; 4 translation-cache tooling; 5 FEX micro-optimisations; 6 a hybrid ahead-of-time translator; 7 a GameCube recompile experiment | Rank 1 was built as the kit (C4.3) and rank 2 became the GameNative F7 patches (C4.4), though its premise changed (D4.1). Rank 6 was dropped (C2.2). Ranks 3, 4, 5 and 7 have no result recorded in STATE |
| C1.10 | If local play stays unreliable, stream GTA V from your own PC (Moonlight with Sunshine, or Steam Link): full settings and GTA Online | Holds; not tried |
| C1.11 | The repository holds only original documentation, configs and scripts: no game binaries, assets, decompiled code, driver blobs or translated caches (D1.18) | Holds; a ground rule in STATE |

## Changed by later links

- Report 01's "GTA V is held near 30 fps by translation" was replaced by report 02 (L1.6). Report 02's "30 or 40 cap" (C1.5, C1.8) was replaced by a 30 cap as the realistic target, C7.3; on the one profiled device the game's main thread sets the pace, D7.5.
- "The game's VSync Half locks 30 fps" (both reports): it is half the presentation rate, D7.8. The 31.3 fps in D1.9 is that one device's figure.
- "The phone runs Android 16" was right here; reports 07–11 changed it to Android 17 wrongly; the phone's logs settled it, D5.1. The same logs give the owner's driver as 512.800.39, not the 0800.64.8 of D1.13.
- "A clip-on cooler helps a lot" (01): report 02 section 3.4 already found no Fold 7 measurement; none exists yet, O9.8.
- "Expect throttling after about 10–20 minutes" (01): from a warm start the phone reached thermal status 3 after 4.7 minutes, D5.6.
- "Fold 7 stress stability is roughly 45–64%" (02): ten published runs give 45–67% with a median near 52%, D5.8. D1.11 lists only the runs these two reports cite.
- "Pin GTA V to the big cores (mask `f8`) and park the launchers on small cores" (02): the 8 Elite has no small cores (corrected in place in 02 section 4.5, citing report 03, B10). See also [link 2](02-recompiled-ports.md), "Changed by later links".
- "No launcher uses thermal headroom or performance hints" (02 section 4.5), the premise of roadmap rank 2: GameNative already has thermal headroom and an adaptive cap, D4.1.
- "A hybrid ahead-of-time translator on FEX" (02 section 6.2, roadmap rank 6): dropped, C2.2.
- "GTA V Enhanced is experimental" (both reports): its DirectX 12 probe passed on the phone and it is the route to try next, D8.13 and C8.4.
- "Samsung's GOS may throttle sideloaded apps" (01 section 6, a third-party claim): a clamp was measured on a Galaxy tablet; on the owner's phone the GPU cap followed heat, D7.12.
- "Vortek is the last resort" (02): report 08 found it may crash on Android 17 and it has no source in GameNative, D4.5.
- "Bypass charging belongs in the best setup" and "Population Variety and Texture Quality are frame-rate levers" (01): both corrected by the FPS research ([fps/README.md](../research/fps/README.md) and the corrections log in the repository README).
- "Dolphin 2609b is of 7 Nov 2026" (02): 8 Nov 2026, per report 08 (corrections log).
