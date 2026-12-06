# Chain of thought: the research as data and logic

This folder is the project's reasoning in a form that can be followed step by step. The reports under `research/` are the long form; here each step is reduced to its **data** (what was measured or read, and where), its **logic** (what follows from which data) and its **conclusions** (with whether they still hold). `CLAUDE.md` loads this page into every Claude session, so the spine below is always in mind; open a link's file for its data, or ask `f7 chain` (below).

## How to read it

- Links 1–19 and 21–45 (20 is free until the merge): 1–9 the reasoning as it ran; 10–19 the research tracks of 2–3 December, one layer each (the phone, GPU, Turnip, Wine and FEX, DXVK, VKD3D-Proton, GameNative, Banana Native, Dolphin and the ports); 21 the branches merged on 4 Dec; 22 the queue's findings; 23–44 the rest of the queue, by layer; 45 the phone's runs and reads of 3–5 Dec (numbered 20 until 6 Dec). Each link names at its top the links it rests on and leads to.
- Every line has an ID: **D** data, **L** logic, **C** conclusion, **O** open item; many links also have **S** settings (where, and its state), **B** builds and **M** pointers to the detail. `D5.3` is the third data line of link 5. Logic, conclusions, settings and builds name the IDs they follow from, so any of them can be traced back to its evidence.
- Data carries the research labels: [F7] a Fold 7 (whose, when not the owner's), [8E] another 8 Elite device, [other], [doc], [vendor], [report], [inferred], [lead]; a dash marks missing data.
- **Later links overrule earlier ones, and the phone's own logs overrule everything.** An overturned line stays, marked "Replaced by", "Withdrawn" or "Answered by"; each of links 1–8 ends with what later links changed.
- Every data line's Source cell gives the report and section it was read from. Every link was checked line by line at its sources on 3 December; the desk reads, the exam's fixes and the later cross-checks were each read at their sources before they went in. Reports 09 and 10 (raw Gemini output) enter only as proposals that report 11 or a later research track checked, and report 13's raw 01 only as [lead].
- Each open item says what it needs and what we expect, so a result can surprise us.

## Asking it

`python3 kit/f7.py chain` reads the chain as a graph: `find WORDS`, `link N`, `show ID`, `read ID`, `trace ID`, `uses ID`, `sources FILE`, `open` (`--needs`), `weak`, `gaps`, `depth`, `next LINK` and `check`. `index`: each research folder's `CHAIN-INDEX.md`.

## The spine

| Link | The thought | Because | Therefore |
|---|---|---|---|
| [1. Routes](01-routes.md) | Which route for each game? | A closed Windows game cannot be recompiled (D1.2); GTA VI has no PC version (D1.3); working translators exist (D1.6) | GTA V in GameNative, NFL Street in Dolphin, GTA VI not at all; use existing translators, build none (C1.1–C1.4) |
| [2. Recompiled ports](02-recompiled-ports.md) | What about ports with public source? | They are SSE-level code, so translation cost is small (D2.1); native builds exist (D2.2) | A ladder: native app, then self-built Windows ARM64, then Windows x64 (a plan; no recompiled port has run on the phone); classify each release, then route it (C2.1, C2.3) |
| [3. Ocarina's runner](03-ocarina-runner.md) | Which runner for the Switch 2 Ocarina? | Banana Native on Qualcomm's own driver beat Turnip at the same spot, on an Adreno 840 phone (D3.1) and, about 20 % on the same chip, on an Odin 3 (L3.15); Galaxy S25 players' whole-log medians on their own Qualcomm driver fit, with no Turnip pair and another driver build (D3.19); press figures were frame-generated (D3.3) | Banana Native, system driver, frame generation off (C3.1) |
| [4. What to build](04-what-to-build.md) | A new layer, one big app, or less? | The apps already hold most features (D4.1) and change weekly (D4.2); one APK would have to be GPL-3.0 (D4.23); Gemini's extra proposals fail their checks (D4.4, D4.5) | A thin shell plus separate apps; a kit and small patches; a fixed do-not-build list (C4.1–C4.4) |
| [5. Heat](05-heat.md) | Why 3–5 fps on 1 December? | Every session started hot (D5.2); the system cut the GPU to as little as 160 of 1,200 MHz (D5.3); the frame rate followed that clock (D5.4, D5.5) | The logs measured a hot phone, not the game. Start cool or the run is void, and status 0 is not a cool start; no setting is known to lift the limit without root; the 2.0 GHz CPU ceiling is policy (C5.1–C5.13) |
| [6. Ocarina's picture](06-ocarina-picture-and-build.md) | Why do objects flicker and pop? | Two draw losses are measured (D6.2, D6.11); the flicker has no proven cause on this older driver (D6.4) | F7 builds 3 and 4; two settings profiles; an A/B on the phone decides the rest (C6.1–C6.5) |
| [7. The 30 fps floor](07-thirty-fps-floor.md) | Can either game hold 30? | Ocarina's caps are 60/30/20, and at a 30 cap a late frame waits for the next refresh, never a step to 20 (D7.1, D7.33, D7.34); open areas run about 20 even cooled (D7.2); GTA V was paced by its main thread on the one profiled handheld (D7.5) | Ocarina 30 in light scenes, 20 outdoors; GTA V capped at 30; a per-minute late-frame test proves a floor. None proven yet (C7.1–C7.8) |
| [8. GTA V on the phone](08-gta-v-on-the-phone.md) | Why "Activation Required"? | Four faults stopped Rockstar's launcher and each was got past; of our patches only the launcher's memory ordering is shown to be needed (D8.3–D8.6, D8.17–D8.19); the working launcher still asks for a code (D8.9); Steam has no key for this copy (D8.10) | Blocked by the account, not by code. Enhanced has no CD key entry, so it should need none (untested), and its DirectX 12 probe passed on Turnip (D8.27): try Enhanced (C8.1–C8.6) |
| [9. The next data](09-next-data.md) | What moves the chain next? | No session has started cool; GTA V has never reached gameplay | Read the thresholds (O9.1), run A (O9.2), the flicker A/B (O9.3), Enhanced's first start (O9.4), the launcher on Wine 7014 (O9.10), each with what we expect |
| [10. The phone](10-phone-platform.md) | What is this phone as a platform, without root? | `f7 doctor` read firmware F966U1UES5AYJ3, bootloader binary 5 (D10.1); every update is one-way (D10.4, D10.5); no Fold 7 can be unlocked (D10.6, D10.7) | Hold the firmware until a cool baseline exists; work inside the app sandbox, with no hidden wins below the apps (C10.1–C10.3) |
| [11. GPU and driver](11-gpu-and-qualcomm-driver.md) | What can the Adreno 830 and its own driver do? | 512.800.39 is a Vulkan 1.3.284 driver whose log shows no sparse aliasing, pipeline libraries or memory budget (D11.13, L11.9); adb cannot read the GPU clock (C11.5) | System driver for Banana Native and Dolphin, Turnip for GTA V; the GPU gives no reason to update (C11.2–C11.4) |
| [12. Turnip](12-turnip-and-driver-loading.md) | Which driver per app, and how does an app load its own? | Turnip runs per app only, since no Fold 7 can be rooted (D12.3); the probe's numbers are Turnip's (D12.56); Turnip compiles mesh-heavy shaders far slower than Qualcomm's on the same chip (D12.46) | Per app and reversible: V30 in GameNative, System for Banana Native and Dolphin; one driver A/B once GTA V runs (C12.1–C12.3) |
| [13. Wine and FEX](13-wine-proton-fex.md) | What is the Windows layer, and where does F7 Wine differ? | F7 Wine starts one commit before GameNative's build and lacks its semaphore patch #142 (D13.1, D13.2); nobody upstream has reported or fixed error 433 (D13.36–D13.38) | Rebuild on `63a44331fa` with the lean build; patch 0001 can go to WineHQ (the owner's call); FEX stays (C13.1, C13.3, C13.5) |
| [14. DXVK](14-dxvk.md) | What does DXVK need, and do, on these drivers? | Its gate is Vulkan 1.3 plus 53 features, not 1.4 (D14.1, D14.2); GameNative removes `DXVK_FRAME_RATE` before launch (D16.15) | Keep 2.4.1-gplasync for the first runs, then one version per session; cap with GameNative's limiter (C14.1, C14.4, C14.5) |
| [15. VKD3D-Proton](15-vkd3d-proton.md) | What does DirectX 12 need, and which driver gives it? | The probe's 12_0 came on Turnip V30 (D8.27); the phone's own driver lacks sparse aliasing (D15.8), so VKD3D-Proton offers no tiled resources there (D15.2) | Enhanced on Turnip at Feature Level 12_0 with VKD3D 3.1; a passing probe does not clear the first start (C15.1–C15.4, C15.6) |
| [16. GameNative, the app](16-gamenative-app.md) | Which build, what it sets by itself, what the F7 patches change | The phone runs 1.4.1, every recorded run used it (D16.1); a switch of build can wipe the containers (D16.9); none of the five F7 patches has run (D16.34, D16.35) | Keep 1.4.1 for the GTA V tests; treat the F7 app as a tool build until a game runs in it (C16.1, C16.4, C16.9) |
| [17. GameNative's settings](17-gamenative-settings.md) | Which settings matter, where are they, and what are they set to? | No variable or field caps a game, only the FPS limiter (L17.3); five settings were never written down (D17.12, D17.25, D17.28, D17.29) | Both containers start from GameNative's defaults; Target FPS 30; read the five before the next run (C17.1, C17.2, C17.5) |
| [18. Banana Native](18-banana-native.md) | Which Banana Native, set how, and what does the project's hand-over change? | Recommended picks the system driver on this phone's 0x80320027 (D18.12), and 891.14 is not shown faster (D18.17); no warm-up has finished (D18.32); the next release installs as a new app under a new key (D18.3); the app is GPL-3.0-or-later as a whole (D18.37) | System driver, Recommended then C6.2's profile; a new cache's first session is a warm-up, never a test; back up saves and export the pack before the key change; publish each F7 APK with its source (C18.1–C18.3, C18.5, C18.6) |
| [19. Dolphin and ports](19-dolphin-and-native-ports.md) | How should NFL Street and Ship of Harkinian run? | Dolphin 2609b is the first with the colour work-around, whose gate covers this driver; whether this driver shows the bug is unknown (D19.2, L19.1); no Dolphin figure comes from a bare 8 Elite phone (L19.9) | Dolphin 2609b or newer on the system driver, Turnip last; 60 fps has no basis yet (C19.1, C19.3, C19.6) |
| [21. Merged branches](21-merged-branches-4-dec.md) | What did the 4 Dec branches find? | Show CD key timed out (D21.1); route C hung (D21.2) | Tap again with logcat; GPU acceleration off (C21.1–C21.4) |
| [22. The queue's findings](22-queue-findings-4-dec.md) | What does the 4 Dec staging change? | The 2 GHz CPU pair follows the skin (D22.1); a Turnip A/B changes more (L22.5) | Cool start; Automatic settings off; pin the name (C22.1–C22.3) |
| 23–44. The queue, folded | What do the rest add? | Each was read again at its source | [23](23-q-routes.md) [24](24-q-heat.md) [25](25-q-phone.md) [26](26-q-banana-a.md) [27](27-q-banana-b.md) [28](28-q-gpu-a.md) [29](29-q-gpu-b.md) [30](30-q-turnip-a.md) [31](31-q-turnip-b.md) [32](32-q-turnip-c.md) [33](33-q-turnip-d.md) [34](34-q-wine-a.md) [35](35-q-wine-b.md) [36](36-q-wine-c.md) [37](37-q-wine-d.md) [38](38-q-dxvk-a.md) [39](39-q-dxvk-b.md) [40](40-q-dxvk-c.md) [41](41-q-dxvk-d.md) [42](42-q-dolphin-a.md) [43](43-q-dolphin-b.md) [44](44-q-dolphin-c.md) |
| [45. The phone's runs and reads](45-phone-runs-and-reads.md) | What did the phone show on 3–5 Dec? | 0.70 is 36 °C; bare runs hit severe in 3 min (D45.1, D45.4); cooled, the porch ran 12 fps (D45.5) | Start at 0.55; run C; GPU clock over adb (C45.1–C45.3) |

## Tracing one question

| Question | Follow |
|---|---|
| Why is Ocarina slow? | D5.2, D5.3 → L5.1 → C5.1; then D7.1, D7.2 → L7.1 → C7.1 |
| Why does Ocarina flicker? | D6.1, D6.4–D6.6, D6.13, D6.14 → L6.3; D6.15, D6.19, D6.33 → L6.9 → C6.3 → O9.3 |
| Why do objects flash gold? | D6.1, D6.2, D6.11, D6.16, D6.17, D6.30 → L6.7 |
| Why won't GTA V start? | D8.1 → L8.1 → L8.8 → D8.9 → L8.3 → D8.10, D8.20 → L8.4 → D8.26 → L8.13 → C8.3 |
| Which F7 Wine patches does the launcher need? | D8.15–D8.18 → L8.9; L8.8 → C8.5; then a lean build needs its own run, L8.11 |
| Why try Enhanced? | D8.12 → L8.5 → D8.27, D8.23 → L8.14 → C8.4 → O9.4 |
| Which driver starts GTA V Enhanced? | D12.22, D12.59, D12.60 → L12.4; L12.10 → C12.3 → O12.1, O12.2 |
| Which driver for each app? | D11.13, L11.9 → C11.4; D12.46, D12.56 → C12.2; D15.8, D15.2 → L15.1 → C15.2 |
| Why keep the firmware? | D10.1, D10.4, D10.5 → L10.2 → C10.1; D5.16 → L10.3; D10.54 → C10.1; L11.14 → C11.2 |
| What caps GTA V's frame rate? | D16.15, D17.8 → L14.13 → C14.5; L17.3 → C17.2 |
| Why not build our own translator or one big app? | D1.6 → L1.4 → C1.4; D4.2, D4.23 → L4.12 → C4.1; D4.4, D4.5 → L4.4 → C4.2 |
| What must a start look like? | D5.14, D5.18, D5.22 → L5.9; D5.16, D5.22–D5.24 → L5.20 → C5.7 → O9.1 |
| How is a 30 fps floor proven? | D7.9, D7.16, D7.33 → L7.6 → D7.14, D7.15, D7.35 → L7.11 → C7.6 → O9.6 |
| Why cap GTA V at 30 and not 40? | D5.8 → L7.2 → L7.13; D7.25 → L7.15; D7.5, D7.6 → L7.20 → C7.3; D7.36 → L7.28 |
| Why 2.0 GHz on a cool phone? | D5.42, D5.48, D5.49 → L5.26 → L5.20 → C5.13 |
| Why does the heat step sit at 0.80? | D5.14, D5.18, D5.3 → L5.6; D5.38, D5.40, D5.42 → L5.22 → C5.3 → O9.1 |
| What does run A decide? | D5.30, D5.54 → L5.28 → O9.2 |
| How is 30 fps paced on Android 16? | D11.28, D18.30 → L11.13 → C11.9; D18.41, D7.33 → B18.9 |
| Why is 60 fps for NFL Street unproven? | D19.28, D5.8 → L19.9; D19.31 → L19.11 → C19.6 |

## Keeping it true

- **New data from the phone:** add a D line to the link it belongs to, redo every L line that named the data it replaces, and change the status of each C line that moves. Then update `research/STATE.md` in the same commit.
- **Never renumber or reuse an ID.** If a line is overturned, keep it and mark it "replaced by" the new one; a standing line that rests on it then names the new one, or writes the old one as "ID (replaced)".
- **A new topic** gets a new link file and a row in the spine.
- `f7 chain check` (and `kit/tests/test_chain.py`) checks IDs, labels, links and each page's budget.
- **The exam** ([exam/](exam/README.md)): 52 questions graded at the sources (3 Dec: 16 correct, 35 partly, none wrong); sit it again after a large change.
