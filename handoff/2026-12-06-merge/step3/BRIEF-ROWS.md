# Brief: rows of links 21–45 moving into the topic links 1–20

You review one batch of rows of a research "chain" (markdown tables of data, logic, conclusions and open items) before they move from links 21–45, which retire, into the topic links 1–20. Accuracy is the only goal: the owner wants zero errors. **Read-only: do not edit, create or delete any file in `/home/user/Compiler`.** Write only your output file in `/tmp/claude-0/s/333219825567/scratchpad/step3/`.

## The setting

- Two lines of work grew apart (4–6 Dec 2026) and were merged on 6 Dec. Both folded lines from the same staging queue (`chain-inbox/`), into different places: the other line folded about 1,500 staged lines into links 1–20 (pages such as `chain/12-turnip-and-driver-loading.2.md`); this line folded about 900 into links 21–45, grouped by discipline. Now every row of links 21–45 moves into links 1–20, and nothing may be lost, doubled or left contradicting.
- Each row in your input has a `class`: `staged` (from a staged line still in the inbox: its `staged_ids` are the "(QND1)" marker at the end of its cells), `own` (this line of work's own data, logic, conclusions and open items, with no staged line) or `held` (the other line of work put its staged line on hold; `held_reason` says why).
- Each row comes with up to three `closest` standing lines of links 1–20, by word similarity (`score`, 0 to 1; most under 0.3 are unrelated, but overlaps occur at every score).
- Tools, from `/home/user/Compiler`: `python3 kit/f7.py --no-log chain find WORDS` (searches every line; use two to four distinctive words: a name, a figure, a function), `python3 kit/f7.py --no-log chain show ID`. Row layouts: D `| ID | Fact | Label | Source |`; L `| ID | From | Therefore |`; C `| ID | From | Conclusion | Status |`; O `| ID | The missing data | How to get it | Needs | We expect | It decides |`. A line whose state is "replaced" no longer stands; "partly replaced" still stands but for the part named.

## What to decide, per row

1. **`link`**: the topic link it belongs on, by its subject (the list below). `staged_links` is the stager's guess: keep it when the subject is that link's, else choose and say why (`link_why`). A row about Dolphin goes to 19 even if it sat in a Banana Native link; about GameNative's own code, build or APK, 16; about its settings, 17; about the phone's firmware, kernel, memory or Samsung's services, 10; about the GPU or Qualcomm's driver, 11; and so on.
2. **`verdict`**, against the standing lines of links 1–20. Compare figures, dates, devices, versions and names word by word: lines about different devices, dates or versions are different lines. Run `chain find` for a row when a `closest` score is 0.25 or more, or when its subject (a phone read, a run, a commit, a default) is one a standing line of its topic link is likely to hold already; otherwise the `closest` lines suffice.
   - `new`: no standing line states this fact (or draws this logic, conclusion or open item).
   - `same`: a standing line states all of it (figures, qualifiers, date, device); ours adds nothing. Name it in `other`.
   - `adds`: a standing line states part of it; ours adds a fact, figure, qualifier, date or source that the standing line lacks, and nothing in ours contradicts it. `other`, and in `adds` exactly what ours adds.
   - `contests`: ours and a standing line cannot both be true (a figure, date, version, default or yes/no differs). Read both lines' sources (Source cells; the files are under `research/`, `expert/`, `chain-inbox/`, `kit/`, `audit/`) and say which is right, with `path:line` evidence: `right` is `ours`, `theirs` or `neither` (then give the true statement in `why`).
   - `answered`: ours is an open item a standing line answers (`other`).
3. **For a `held` row:** read the hold reason and the source, and give `held_decision`: `fold` or `hold`, with the reason in `why`.

Do not judge whether a row is true at its source unless it `contests` a standing line: every row gets that check in a later pass.

## Output

A JSON list in your output file, one object per input row, in input order:

```json
{"id": "D26.1", "link": 19, "verdict": "new"}
{"id": "D24.2", "link": 10, "verdict": "same", "other": "D10.62", "why": "same file, date and four figures"}
{"id": "D28.7", "link": 18, "verdict": "adds", "other": "D18.87", "adds": "Banana Native's own guest memory was 58 % of the maps", "why": "..."}
{"id": "L28.7", "link": 11, "verdict": "contests", "other": "L12.36", "right": "theirs", "evidence": "research/...:120 ...", "why": "..."}
```

Only `new` rows may leave out `why`. Check the file parses (`python3 -c 'import json,sys; json.load(open(sys.argv[1]))' FILE`). Your final message: the counts by verdict and by link, every `contests` and `answered` row in one line each, and any row you could not settle (say what is missing). Under 400 words; the detail is in the file.

## The topic links

1 routes (which runner and route for each game); 2 recompiled ports (ports with public source, the build ladder, the benchmark's design); 3 Ocarina's runner (Banana Native against other runners and drivers, on other devices too); 4 what to build (the kit's and patches' scope, licences, the do-not-build list); 5 heat (thermal status, headroom, Samsung's caps, cooling, the cooler, runs A, E and A2); 6 Ocarina's picture (flicker, pop-in, draw losses, F7 builds 3 and 4's patches); 7 the 30 fps floor (frame pacing, caps, the late-frame test, `f7 bench`, `repeat`, `ab`); 8 GTA V on the phone (activation, Rockstar's launcher, Enhanced, the DirectX 12 probe's run); 9 the next data (runs to make next); 10 the phone (firmware, kernel, memory, Android and One UI, Samsung's services, adb reads); 11 the GPU and Qualcomm's driver (Adreno 830, KGSL, the stock driver's features); 12 Turnip and driver loading (Mesa, Turnip builds, adrenotools); 13 Wine and FEX; 14 DXVK; 15 VKD3D-Proton (DirectX 12); 16 GameNative the app (builds, code, patches, privacy); 17 GameNative's settings; 18 Banana Native; 19 Dolphin and native ports (NFL Street, Ship of Harkinian); 20 measuring (error bars, repeat runs, predictive models). The spine, `chain/README.md`, defines each.
