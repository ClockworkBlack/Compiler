# Link 3: Ocarina of Time (Switch 2): which runner?

**Question.** Which Android route runs the Switch 2 remake of Ocarina best on this phone, and with which driver?

**Rests on:** C2.4. **Leads to:** [link 5](05-heat.md), [link 6](06-ocarina-picture-and-build.md), [link 7](07-thirty-fps-floor.md).

**Read in full:** [report 06](../research/06-switch-2-games-natively-alongside-windows-stack.md), [report 07](../research/07-closing-open-challenges-banana-anka.md).

Both reports are dated 30 November 2026, before any log from the phone. Neither holds a Fold 7 measurement: every frame rate below names the device it came from.

## Data

| ID | Fact | Label | Source |
|---|---|---|---|
| D3.1 | Banana Native's Ocarina wiki page: about 26–30 fps in Kokiri Forest on Qualcomm's system driver and about 50 indoors; the same spot ran 18 fps (GPU 53 ms) on Turnip V39 Patched. Measured on the author's phone, a Snapdragon 8 Elite Gen 5 (Adreno 840, 16 GB), not an Adreno 830 | [other] (Adreno 840 phone; the project's own figures) | 06, TL;DR and section 2.2 (Banana Native, Ocarina status); 07, section 1 (priority table, row 1) and section 2 (row "Turnip 1.5–2× slower") |
| D3.2 | Galaxy S25 phones (the same SM8750-AC chip as the Fold 7) log medians of 30 and 47.9 fps on the system driver | [8E] (Galaxy S25) | 06, TL;DR and section 3.5 |
| D3.3 | The press figure of 25–30 fps (Android Authority, from a community tester's POCO F7 Ultra with frame generation and custom drivers) was interpolated from a base of about 15 fps, per 9to5Google, 10 Nov 2026 | [report] | 06, section 1 (corrections table) and section 3.3 |
| D3.4 | Anka Native 0.3.0 needs `VK_EXT_map_memory_placed`, which the Adreno 830's stock driver lacks, so on this chip it needs Turnip. It is the only runner with a documented 18-minute session on a 12 GB Adreno 830 phone (9.6 GB in total with the RAM saver on) | [8E] (POCO F8 Pro; HONOR Magic7 Pro for the missing extension) | 06, sections 2.1 and 2.3; 07, section 1 and section 2 (row "A: needs Turnip on the A830") |
| D3.5 | The PC recompiles (Hookshot v3.0.1, Longshot v3.2.0) are Windows x64 and Linux x86-64 builds only. Under FEX they would need AVX2 (the Linux AppImage), mesh shaders, 16 GB and a double translation; no credible success report was found. The one Android recompile APK, Recompia, builds *Pokopia* only | [doc] | 06, section 1 (corrections table), section 2.2 (Recompia-style builders) and section 4 (rows d and f); 07, section 7 |
| D3.6 | Banana Native v0.3.54 is of 28 Nov 2026 and is the last release signed with the old key. On 30 Nov the founder handed the project to a team led by Wick3dPhant0m; the new team's app is a one-time reinstall under a new key | [doc] (the project's wiki and releases page) | 06, section 1 (corrections table) and section 2.2 (Trust); 07, section 2 (row "B: hand-over / new key") and section 3.7 |
| D3.7 | Banana Native recommends the system driver for Ocarina from driver version `0x80320000` (512.800.0) and calls Turnip 1.5–2× slower there. The gate exists because AYN Thor units on `0x802a4035` crashed inside the driver | [doc] | 06, section 1 (corrections table, "Stock driver") and section 3.1; 07, section 3.2 (Decoding the threshold) |
| D3.8 | Where the frame time goes, on an Adreno 840 with the system driver: Kokiri Forest GPU 42.7 ms at Quality against 39.0 ms at Performance; Hyrule Field 2,345 draws / 27.5 ms at Draw distance Auto against 1,110 / 16.3 ms at distance 100; mesh draws about 7 ms in house and forest | [other] (Adreno 840 phone) | 06, section 3.1; 07, section 3.1 ("Where the cost actually sits") |
| D3.9 | The game has 20 task shaders and 500 mesh shaders. The Adreno 830's stock driver reports neither `VK_EXT_mesh_shader` nor `VK_EXT_map_memory_placed`. Every runner lowers the mesh shaders to compute itself; Banana gets round the missing placed maps with an "exported alias" fallback | [doc]; [8E] for the missing extensions (Galaxy S25 Edge, HONOR Magic7 Pro, POCO F8 Pro) | 06, sections 3.1 and 3.2; 07, section 1 (Driver facts) and section 3.2 |
| D3.10 | Anka Native on Turnip: about 14 fps in Kokiri Forest (59.1 ms of GPU time; 20 fps is not reached), with about 10 of the phone's 10.9 GiB in use | [8E] (POCO F8 Pro, Adreno 830, 12 GB) | 06, section 2.2 (Anka Native) and section 3.1; 07, section 2 (rows "A: about 14 fps Kokiri" and "Memory 9–10 GB on 12 GB") |
| D3.11 | Memory: the game reserves a 9 GiB pool (6.20 GiB startup heap) and holds about 9–10 GB on a 12 GB phone. Android's low-memory killer closed Ocarina on a 12 GB Galaxy S25 (Banana issues #236, #338), and one process reached 66,085 memory maps against the kernel's default limit of 65,530 (#357) | [doc]; [8E] (12 GB Galaxy S25) for the kills | 06, section 2.2 (OoT Native, engineering notes) and sections 3.1, 3.4; 07, section 1 (Expected outcome) and section 2 (row "Memory-map exhaustion") |
| D3.12 | Shaders: about 42,300–42,850. A first start can sit on the loading screen for minutes, then run at 1–20 fps with black frames until the pipeline cache (about 114–146 MB) fills; a driver change resets that cache. Preparing on the phone takes 20–45 min in Banana and 2–2.5 hours in Anka; only the driver's pipeline creation has to happen on the phone | [doc] | 06, sections 2.1, 2.2 and 3.1; 07, section 3.4 |
| D3.13 | Frame generation in Banana needs the user's own proprietary DLL. One Ocarina data point: 21–26 fps with it off fell to a 14.7 fps base with it on. The replay layer has no motion vectors from the game | [doc] (the project's figure; the device is not named) | 06, section 3.3; 07, section 3.6 |
| D3.14 | Heat and pacing: capped at 30 fps in Link's house, the project's test phone rose from 51 to 62–64 °C over a run. With "Hold 60 fps" off, Banana's frame step holds 3 vsyncs (20 fps) until a frame costs under about 33 ms. Anka at 13 fps ran the game at 0.61–0.62× speed; Banana's Unlocked frame rate makes game logic follow real time | [other] (the project's test phone); [doc] | 06, section 3.1 (Thermals); 07, section 2 (row "Thermals / speed tied to fps") and section 3.5 |
| D3.15 | Native mesh shaders are not available on this chip: the one native Turnip path (airidosas252) works only when the kernel has enabled the AQE, was tested on an X2 Elite laptop and partly on an Adreno 840, and Android's KGSL kernel driver has no such query. Banners-Turnip's driver-side emulation makes render passes with mesh draws use sysmem | [doc]; the KGSL step is [inferred] | 06, section 3.2; 07, section 3.1 (Why driver-side emulation forces sysmem; Native mesh shaders on the A830) |
| D3.16 | Coexistence: each runner is its own APK and keeps its GPU driver inside the app; GameNative picks drivers per container. No package conflict and no device-wide setting conflict was found. That a custom driver loads only into the calling app is the loader's design, not confirmed for every runner | [doc]; [inferred] for the last sentence | 06, section 6.2 |
| D3.17 | Trust: Banana's README says most of its code was written with an AI coding assistant and tested by hand; about 1,372 commits and 122 open pull requests. Each APK has a published SHA-256. Its GitHub repository became unavailable around 8 Nov 2026 and look-alike copies exist | [doc] | 06, section 2.2 (Trust) and section 8; 07, section 2 (rows "B: GitHub repo gone", "B: 1,372 commits / 122 PRs") |
| D3.18 | Neither runner has published a Fold 7 measurement. Report 07's source pass used web search only: the runners' source internals, the driver version in the one Fold 7 database report and Anka issue #16 were not re-checked | [doc] | 07, opening "Source pass" note; section 2 (row "No Fold 7 measurements"); section 8 (Open questions) |

## Logic

| ID | From | Therefore |
|---|---|---|
| L3.1 | D3.1, D3.2, D3.7 | For this game Qualcomm's own driver beats Turnip, the reverse of the Windows games: at the same spot, about 26–30 fps against 18 on an Adreno 840 phone |
| L3.2 | D3.1, D3.4, D3.7, D3.10 | Banana Native first on the 16 GB phone: it runs on the system driver, where the game is fastest, and Anka cannot on this chip (about 14 fps on Turnip on a POCO F8 Pro). Anka Native is the stability fallback |
| L3.3 | D3.3, D3.13 | Frame generation hides the real rate and costs rendered frames; judge by rendered frames, with it off |
| L3.4 | D3.5 | Today the PC recompile reaches the phone only by streaming from the owner's own PC; running it under FEX is not a sensible route |
| L3.5 | D3.6 | The next official release installs as a new app under a new key: back up saves and export the pack first, and check the new certificate against the maintainer's announcement |
| L3.6 | D3.8, D3.9 | Why it is slow: the GPU is the limit, and the cost is in draw and object count and the lowered mesh work, not in pixels. A lower resolution or an upscaler buys little; Draw distance is the biggest lever |
| L3.7 | D3.9, D3.15 | The runner's own compute lowering on the system driver is the fastest mesh path available. Avoid driver-side emulation; native mesh shading on this chip is research, not a plan |
| L3.8 | D3.4, D3.11 | 16 GB or 12 GB: the frame rate is the same, the risk on 12 GB is being killed for memory. 16 GB takes Banana stable; 12 GB takes Banana's preview line (lower Ocarina memory caps) with the RAM saver, or Anka with its RAM saver |
| L3.9 | D3.12 | Prepare the pack on a PC, pick a driver and keep it, and expect a slow first start. A cache kept per driver and a prewarm list would cut the first start |
| L3.10 | D3.14 | Cap at 30 and turn on Unlocked frame rate for scenes under 30. Report 07 proposed a cap that steps down on the thermal headroom reading |
| L3.11 | D3.11, D3.16 | The runner installs beside the Windows stack without touching it. The one shared resource is RAM: never run GameNative and a runner at once, and re-run the GTA V check after the set-up |
| L3.12 | D3.6, D3.17 | Pin the release tag, check the APK's hash and certificate, use only the project's own releases page, and prefer a self-build signed with the owner's key, which also stops key changes from mattering |
| L3.13 | D3.1, D3.2, D3.18 | Every Fold 7 figure in these reports is an estimate scaled from Adreno 840 and Galaxy S25 data. Read the Android version and driver version off the phone before relying on any of it |
| L3.14 | D3.4, D3.7, D3.9 | Anka would gain most from Banana's exported-alias fallback: it would unlock the stock driver, an estimated 1.5–2× |

## Conclusions

| ID | Conclusion | Status |
|---|---|---|
| C3.1 | Banana Native on the system driver, frame generation off | Holds |
| C3.2 | Expect about 26–30 fps in Kokiri Forest on a cold phone and roughly 20–28 once it is hot (report 07: 22–26 after 15 minutes). An estimate, not a measurement | Replaced: the phone's logs show heat decides, C5.1 and C7.1 |
| C3.3 | Report 07's first fix: Banana's Recommended settings (Performance preset, Full vegetation off, Draw distance Medium, 30 fps cap), then its fixes for mesh lowering, memory, shader compiles and pacing | Partly replaced: C6.2 separates the picture settings from the speed settings |
| C3.4 | Mesh shaders: keep the runner's compute lowering; do not use driver-side emulation and do not plan around native mesh shading. Proposed builds: a static mesh-output cache and merged dispatches | The route holds. The dispatch merge is on the do-not-build list, C4.2 |
| C3.5 | Drivers: the system driver is the default; Turnip is the fallback. Proposed: port Banana's exported-alias memory to Anka, and report the Turnip private-memory bug to Mesa | The default holds, C3.1. The Anka port was dropped, D4.5 |
| C3.6 | Memory: the 16 GB phone avoids most kills. For 12 GB, a profile built on RAM saver Strong, with a target of no kill in a 30-minute session | Weakened: Android closed a session on the owner's 16 GB phone, D5.12; RAM saver Strong is no longer advised (below); the `onTrimMemory` idea is on the do-not-build list, C4.2 |
| C3.7 | Shader compilation: Prepare on a PC; keep one pipeline cache per driver and never delete it on a driver switch; prewarm recorded pipelines while charging and idle | Partly taken up: PC packing already existed, D4.5; the F7 build prewarms first, L6.2; a driver change is avoided, C5.5 |
| C3.8 | Thermals and pacing: a 30 fps cap; a cap that steps 30 → 24 at thermal headroom 0.85; a 24 fps option; test a clip-on cooler | Replaced: only 60, 30 and 20 are real, D7.1; the step moved to 0.80, C5.3; start cool, C5.1 |
| C3.9 | Frame generation: not worth building for this game on this phone; keep it off | Holds, C7.5 |
| C3.10 | Trust and maintenance: back up saves and export the pack before the key change; verify hashes and certificates; self-build from a pinned tag; nothing derived from the game goes into the repository | Holds. The F7 builds are that self-build, C6.1 |
| C3.11 | The runner and the Windows stack coexist; force-stop one before starting the other | Holds |

## Changed by later links

Overturned by the phone's logs and later research:

- "Keep GPU clock up helps thermals" (06, section 6.2): it adds heat, C5.2 and D5.13.
- "Expect clocks to fall within about 10–15 minutes" (06, section 3.1): from a start at thermal status 2 the phone reached status 3 after 4.7 minutes, D5.6.
- "Fold 7 stress stability is 45.4–64.3%" (06, section 3.1): ten published runs give 45–67%, median about 52%, and 22% in a warmer room, D5.8.
- "The Fold 7 may be on Android 17" (07, source pass): the phone runs Android 16, D5.1. Report 07's guess of driver `0x80320040` was also wrong: the phone reads `0x80320027`, which still passes Banana's gate of D3.7.
- "Caps of 60/30/20/15, and a 24 step would help" (07, section 3.5): only 60, 30 and 20 are real, D7.1.
- "Step the cap down at thermal headroom 0.85" (07, section 3.5): probably too late on a Samsung, L5.6; 0.80 for now, C5.3.
- "Draw distance Medium cuts the Castle Town market from 3,018 to 1,885 draws" (07, section 1): 1,885 was at distance 50; Medium is 150 and barely changes the market, though it works in Hyrule Field (corrections log, FPS 03).
- "Recommended settings are the setup to use" (07, section 1): they are speed settings that remove scenery, C6.2 and D6.9.
- "RAM saver Strong on 12 GB" (06, section 2.3; 07, section 3.3): it makes pop-in last longer; keep RAM saver off unless Android keeps killing the game ([objects](../research/objects/README.md)).
- "No Adreno 830 driver exposes mesh shaders" (06, section 3.2; 07, section 2): Turnip v27.0.0-R3 does by emulation and is still about 20% slower (FPS 03).
- "Leave frame generation off below a 25 fps base" (06, section 3.3): there is no 25 fps figure in today's documentation; keep it off while proving a floor, D7.10 and C7.5.
- "Test a clip-on cooler on the cover side" (07, section 3.5): the heat sits in the camera half, and no cooler has been measured on a book-style foldable (corrections log, FPS 02).
- "Banana Native lives at git.eden-emu.dev/moceure/BananaNative" (06, 07): it moved to `git.eden-emu.dev/Wick3dPhant0m/BananaNative` on 30 Nov 2026; old links redirect (corrections log, objects study).
- Report 07's build list (the Anka alias port, the mesh dispatch merge, the `onTrimMemory` shrink): dropped by report 11, D4.5 and C4.2.

Corrected inside the reports themselves (report 07 corrected report 06, and its own first draft):

- "Anka Native is MIT": most code is MIT, but the Android app as a whole is GPL-3.0-or-later.
- "RAM Plus is storage swap": it is compressed RAM and adds no physical memory.
- "Anka cannot use Qualcomm drivers": its limit is the Adreno 830's stock driver, which lacks one extension (D3.4).
- "Qualcomm's 891.14 driver hides a working mesh pipeline on the Adreno 830": no public evidence; not pursued.
- "Anka issue #16 is an Adreno 830 crash": that phone (POCO F7) has an Adreno 825, so it does not apply.
- "Mesa MR 46551 is carried ahead of merge; bypass charging needs 21% battery": merged on 20 Nov 2026; 20%.
