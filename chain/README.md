# Chain of thought: the research as data and logic

This folder is the project's reasoning in a form that can be followed step by step. The reports under `research/` are the long form; here each step is reduced to its **data** (what was measured or read, and where), its **logic** (what follows from which data) and its **conclusions** (with whether they still hold). `CLAUDE.md` loads this page into every Claude session, so the spine below is always in mind; open a link's file for its data.

## How to read it

- There are nine links. Each rests on earlier ones and says so at its top.
- Every line has an ID: **D** is data, **L** is a logic step, **C** is a conclusion, **O** is an open item. `D5.3` is the third data line of link 5. A logic step names the IDs it follows from, so any conclusion can be traced back to its evidence.
- Data carries the research labels: [F7] measured on a Fold 7, [8E] another Snapdragon 8 Elite device, [other] different hardware, [doc] source or documentation, [vendor], [report], [inferred], [lead]. A dash marks a line that records missing data.
- **Later links overrule earlier ones, and the phone's own logs overrule everything.** Links 1–4 were written before any log from the phone; each ends with what later links changed.
- Every data line's Source cell gives the report and section it was read from, so a claim can be checked at its source. Links 1–4 were checked line by line against the full text of reports 01–08 and 11 on 3 December; reports 09 and 10 (raw Gemini output) enter only as proposals that report 11 checked. Links 5–8 were checked the same day against the phone's stored log, the device results and the sources behind them; where a log is not stored, the Source cell says so.

## The spine

| Link | The thought | Because | Therefore |
|---|---|---|---|
| [1. Routes](01-routes.md) | Which route for each game? | A closed Windows game cannot be recompiled (D1.2); GTA VI has no PC version (D1.3); working translators exist (D1.6) | GTA V in GameNative, NFL Street in Dolphin, GTA VI not at all; use existing translators, build none (C1.1–C1.4) |
| [2. Recompiled ports](02-recompiled-ports.md) | What about ports with public source? | They are SSE-level code, so translation cost is small (D2.1); native builds exist (D2.2) | A ladder: native app, then self-built Windows ARM64, then Windows x64 (a plan; no recompiled port has run on the phone); classify each release, then route it (C2.1, C2.3) |
| [3. Ocarina's runner](03-ocarina-runner.md) | Which runner for the Switch 2 Ocarina? | Banana Native on Qualcomm's own driver beat Turnip at the same spot, on an Adreno 840 phone (D3.1); same-chip Galaxy S25 logs agree (D3.2); press figures were frame-generated (D3.3) | Banana Native, system driver, frame generation off (C3.1) |
| [4. What to build](04-what-to-build.md) | A new layer, one big app, or less? | The apps already hold most features (D4.1) and change weekly (D4.2); Gemini's extra proposals fail their checks (D4.4, D4.5) | A thin shell plus separate apps; a kit and small patches; a fixed do-not-build list (C4.1–C4.4) |
| [5. Heat](05-heat.md) | Why 3–5 fps on 1 December? | Every session started hot (D5.2); the system cut the GPU to as little as 160 of 1,200 MHz (D5.3); the frame rate followed that clock (D5.4, D5.5) | The logs measured a hot phone, not the game. Start cool or the run is void; no setting lifts the limit (C5.1–C5.10) |
| [6. Ocarina's picture](06-ocarina-picture-and-build.md) | Why do objects flicker and pop? | Two draw losses are measured (D6.2, D6.11); the flicker has no proven cause on this older driver (D6.4) | F7 builds 3 and 4; two settings profiles; an A/B on the phone decides the rest (C6.1–C6.5) |
| [7. The 30 fps floor](07-thirty-fps-floor.md) | Can either game hold 30? | Ocarina only steps 60/30/20 (D7.1) and open areas run about 20 even cooled (D7.2); GTA V is paced by its main thread (D7.5) | Ocarina 30 in light scenes, 20 outdoors; GTA V capped at 30; a per-minute late-frame test proves a floor. None proven yet (C7.1–C7.8) |
| [8. GTA V on the phone](08-gta-v-on-the-phone.md) | Why "Activation Required"? | Four faults stopped Rockstar's launcher and each was got past; of our patches only the launcher's memory ordering is shown to be needed (D8.3–D8.6, D8.17–D8.19); the working launcher still asks for a code (D8.9); Steam has no key for this copy (D8.10) | Blocked by the account, not by code. Enhanced has no CD key entry, so it should need none (untested), and its DirectX 12 probe passed (D8.13): try Enhanced (C8.1–C8.5) |
| [9. The next data](09-next-data.md) | What moves the chain next? | No session has started cool; GTA V has never reached gameplay | Read the thresholds (O9.1), run A (O9.2), the flicker A/B (O9.3), Enhanced's first start (O9.4), the launcher on Wine 7014 (O9.10) |

## Tracing one question

| Question | Follow |
|---|---|
| Why is Ocarina slow? | D5.2, D5.3 → L5.1 → C5.1; then D7.1, D7.2 → L7.1 → C7.1 |
| Why does Ocarina flicker? | D6.1, D6.4–D6.6, D6.13, D6.14 → L6.3; D6.15, D6.19 → L6.9 → C6.3 → O9.3 |
| Why do objects flash gold? | D6.1, D6.2, D6.11, D6.16, D6.17 → L6.7 |
| Why won't GTA V start? | D8.1 → L8.1 → L8.8 → D8.9 → L8.3 → D8.10, D8.20 → L8.4 → D8.26 → L8.13 → C8.3 |
| Which F7 Wine patches does the launcher need? | D8.15–D8.18 → L8.9; L8.8 → C8.5; then a lean build needs its own run, L8.11 |
| Why try Enhanced? | D8.12 → L8.5 → D8.13, D8.23 → L8.6 → C8.4 → O9.4 |
| Why not build our own translator or one big app? | D1.6 → L1.4 → C1.4; D4.2 → L4.2 → C4.1; D4.4, D4.5 → L4.4 → C4.2 |
| Why is a run from a warm start worthless? | D5.6, D5.7 → L5.3 → C5.1 |
| What must a start look like? | D5.14, D5.18, D5.22 → L5.9; D5.16, D5.22–D5.24 → L5.10 → C5.7 → O9.1 |
| How is a 30 fps floor proven? | D7.9, D7.16, D7.17 → L7.6 → D7.14, D7.15 → L7.11 → C7.6 → O9.6 |
| Why cap GTA V at 30 and not 40? | D7.5, D7.6 → L7.3 → C7.3 |

## Keeping it true

- **New data from the phone:** add a D line to the link it belongs to, redo every L line that named the data it replaces, and change the status of each C line that moves. Then update `research/STATE.md` in the same commit.
- **Never renumber or reuse an ID.** If a line is overturned, keep it and mark it "replaced by" the new one.
- **A new topic** gets a new link file and a row in the spine.
- `kit/tests/test_chain.py` checks that every ID named anywhere here is defined exactly once, that every data line carries a label and that every file link opens.
