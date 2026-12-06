# p1-exam: notes (126 staged lines from chain-inbox/2026-12-05-exam)

Decisions: `decisions/p1-exam.jsonl`. 100 fold, 23 held, 3 hold, 29 edits, 50 marks on 48 chain lines. Dry run: 78 would fold now, 16 already in the chain, 32 held back (29 of them only because they name p1-phone or p1-sources lines; 3 are my holds), 0 problems.

## 1. What STATE.md and its topic pages should now say

- **GTA V Legacy row:** "most likely the account; the Steam session is not ruled out". STATE says this already. The chain now agrees: EL17 and EL18 partly replace L8.3 and L8.4, and C8.3 is edited. Two new cheap checks come before any download:
  - EO6: Steam's licences page.
  - EO9: a Steam-API trace of the launcher.
  - O9.7's step 1 (edited, EO7): start Legacy's install on a computer, pause it, and look at Manage › CD Key before downloading 125 GB.
- **Ocarina / heat:**
  - The pass test's cap rows cannot judge heat where frames hold (EL27, D5.30 refined). Judge heat by thermal status, headroom and battery temperature.
  - The caps follow the app's load. EL3 partly replaces L5.28 and L7.22. C10.1 is edited: an update "likely keeps Samsung's CPU limiter, whose row for the app moves with its load".
  - Cool-down is measured once (ED3): READY in 3 min, but the battery's time constant is about 13 min. D5.34 is partly replaced and C5.10's status edited. Open item 8's "cool-down time unmeasured" should change.
  - Nine good minutes are not a floor (EL28): STATE must not state a 30 fps Ocarina floor from run E.
- **Heat marks:** three marks are in use (0.80, 0.85 and 0.70), against the phone's light line at 0.83 (EC4, which partly replaces C5.3). STATE's open item 1 ("judge the heat marks") can cite it.
- **Measuring (link 20):**
  - An A/B needs at least four runs per arm or six pairs, in ABBA or randomised order. `f7 ab`'s defaults of 3 runs a 10 minutes decide nothing (EL33). L7.19 and C7.8 are edited.
  - Kit faults (ED64–ED66):
    - `f7 report` re-judges without overruns.
    - The idle re-find duplicates frames.
    - A stub minute counts toward the 20 judged minutes.
  - D7.14 is partly replaced. STATE.fixes.md's kit paragraph and open item 5 should name these faults.
  - `f7 bundle` redacts only a short list (ED69). O9.11 is edited. STATE item 1's "takes personal details out" should go.
- **Banana Native F7:** the ref changed three times on 5 Dec and now holds build 4 plus patch 0016 (ED54). D6.26 is partly replaced and C6.4 edited. STATE.fixes.md should drop any "0001–0015 unchanged" wording.
  - Licence: APKs also leave as 90-day run artifacts (ED55). EB1 is the cheap fix (COPYING plus SOURCE.md) before B18.1. Open item 11 should cite it.
- **DXVK:** if 2.7.1-1 loses, repeat the pair on a Banners-AIO of 24 Nov or later; do not wait for !39751 (EL8). L14.21 is partly replaced and C14.4 edited.

## 2. Chain lines marked or edited

### Partly replaced (14 marks on 13 lines)

| Line | By | Why |
|---|---|---|
| D1.9 | ED18 | "about 9 %" becomes +3 to +9 %, inside the noise |
| D5.34 | ED3 | cool-down now measured once |
| D6.26 | ED54 | the ref's patches changed on 5 Dec |
| D7.14 | ED64, ED66 | report re-judges without overruns; 19 minutes plus a stub judge 20 |
| D10.11 | ED71 | 19 probes, not 18 |
| L5.2 | EL34 | 38–41 ms rests on 7 of 11 windows |
| L5.28 | EL3 | a fall at status 0 is not a policy clamp |
| L7.22 | EL3 | same as L5.28 |
| L8.3 | EL17 | the Steam layer is not cleared |
| L8.4 | EL18 | "most likely" the account |
| L10.3 | EL21 | a limiter table row, not a ceiling |
| L14.21 | EL8 | repeat on an AIO, not V38 or !39751 |
| C5.3 | EC4 | light and moderate lines read; three marks in use |

None of these needs a dependent's edit: a partly replaced line stands. Where the text was stale, I edited it anyway: C5.10, C6.4, C8.3, C10.1, C14.4.

### Refined (36 marks on 35 lines)

D1.10, D5.5, D5.13, D5.30, D5.50, D6.5, D6.8, D6.14, D6.19, D7.7, D7.15, D7.36, D7.37, D10.32, D11.31, D12.41, D13.17, D14.17, D15.10, D18.14, D18.30, D18.34, D18.39, D18.44, D18.46, D19.14, L7.19, L7.20, L10.4 (twice), L15.4, L15.16, L18.18, L19.5, M7.1, O18.1.

O18.1 is refined, not answered: ED14 answers it for the inner screen only.

### Edits (29)

| Line | Cells | Change | Staged line |
|---|---|---|---|
| O9.8 | how to get it, we expect | run E read at a cap both arms hold | EO1 |
| O9.10 | how to get it | if 0010 misses, use an AppDefaults key for play | EO5 |
| O9.11 | how to get it, twice | keep "Permission denied" lines; what bundle really redacts | EO10, ED69 |
| O9.7 | how to get it | install-and-pause before the full download | EO7 |
| O11.1 | we expect, it decides | twelve VK_QCOM extensions and display timing; the present-timing outcome | EO3, EO4 |
| O12.2 | we expect | the KGSL fix's figures and their device | EO2 |
| C12.3 | conclusion | the AIO is a package: a win is the build's | EC1 |
| C14.9 | status, from | two Adreno 740 devices, the Thor's custom FEX with TSO off, Epic copy | EC2 |
| C14.4 | conclusion, from | repeat on an AIO | EL8 |
| S15.6 | all five cells | DXVK_CONFIG only if memory keeps growing | ES1 |
| C8.3 | conclusion | "most likely" | EL17, EL18 |
| L2.16 | therefore, from | only pass 2 measured 12_0 (L15.6) | EL30 |
| C2.7 | status, from | rung 2 built locally from the owner's ROM (L2.10) | EC5 |
| C10.1 | conclusion | limiter row moves with load | EL21 |
| C5.10 | status | cool-down measured | ED3 |
| C6.4 | status | the ref's three builds on 5 Dec | ED54 |
| L7.19 | therefore | four runs per arm, or six pairs | EL33 |
| C7.8 | conclusion | four runs per arm, or six pairs | EL33, EC3 |

### Held into an edit (13)

EC1, EC2, EC3, EC5, ES1, EO1–EO5, EO7, EO10 and EL30 are each recorded as "held" with same_as the chain line their edit changes.

## 3. Holds

- **EL23**: it rewrites staged RL7, which is p1-phone's line. Its memory low ("922 MiB on a compiles line") disagrees with the 1,289 MiB from the [mem] lines that ED50 folds.
- **EO8**: it rewrites staged MO2, which is p1-sources' line, and B8.4's status.
- **EO11**: it rewrites staged GRO1, which is p1-phone's line. It is a fuller open item: Perfetto, the masks 192 and 63, and DM_VK_ADPF=0.

## 4. Cross-list dependencies

These lines show as held back in my dry run.

**Folds that name staged lines from p1-phone:**

| Staged line | Phone lines it names |
|---|---|
| ED32 | GRO1 |
| ED33 | RD6 |
| ED42 | GRL3 |
| ED47 | GRD6, GRO2, RD6 |
| ED50 | RO7 |
| ED64 | GRD9 (ED52 is its twin) |
| EL3 | GRD5, GRL3, GRO1 |
| EL4 | GRD6, GRL2, RD21, RD31 |
| EL6 | RD11 |
| EL21 | GRD5, GRL3 |
| EL24 | GRD4 |
| EL25 | GRD4, GRL4, RO1 |
| EL27 | GRD5, GRL3, RD31, RD9 (EL2 and EL20 are its twins) |
| EL28 | RD31 |
| EL29 | GRD6, RD31, RO2 |
| EL34 | GRD4 |
| EC4 | RD1 |
| EB1 | GRD2 |
| EB2 | GRD8, GRD9 |
| EB3 | GRD10 |

**Folds that name staged lines from p1-sources:** EL17 and EO9 name MD1 (EL19 is EL17's twin).

**Held as the same fact as a phone line:**
- ED1 and ED48 as GRL2.
- ED4 as RD20.

They need p1-phone to fold those lines.

**Overlaps with other lists:**
- p1-gemini's GML2 covers EL3's ground (caps follow load at status 0).
- p1-gemini's GML4, and p1-models' XL12 and XC5, carry the four-per-arm A/B rule that EL33 folds. The session should keep one wording.
- ED41 extends GRD4.
- ED42 gives the grounds of GRL3.
- EL20 is a corrected RL1.

**Shared lines (the session resolves):**
- D5.9, D5.34, C5.13, D5.30, L5.28, L7.22 and C10.1 may also be marked by p1-phone.
- A conflicting mark kind on D5.34 (mine: partly replaced) would make the tool error.

## 5. Wrong at a source, or for the session to decide

- **RL1 and RL7** (p1-phone) should not fold as written:
  - EL20 and EL27 show that the caps at status 0 follow load, not skin heat.
  - EL23 shows that a restart is not shown to empty swap.
- **ED50 against EL23:** today's `f7 heat log` prints a lower MemAvailable than the [mem] lines' 1,289 MiB. I folded the source's 1,289. The session should check which reading the kit should report.
- **Small corrections to the staged rows:**
  - ED5's label: report #2484 is another owner's Fold 7, so [F7-other], not [F7].
  - ED15: its line numbers are 542 and 928, not 541 and 927.
  - ED70: there are ten workflows now, not nine.
  - EL3: 03:24:59 was already the 20 cap, so I used 03:24:54 for the house.
  - EL17: Show CD key timed out at 10 s; "no answer at all" overstates that.
  - EO1: its "same or lower watts" expectation is left out, as the 4 Dec pair drew more power with the cooler, at unequal fps.
- **Not checkable here:** ED54's 131cb0a is not in this clone; that part is the stager's GitHub read. The ref is now 6be19c7.
- **ED29:** that JavaSteam's job timeout can be set is the grading's medium-confidence read, so that part is labelled [inferred].
- **Moved to link 20** (measurement method), against the staged link: EL4, EL25, EL27, EL29, EL33 and EB2.
- **Optional follow-ups I did not make:**
  - O10.1's "keep only the named lines" could take EO10's clause too.
  - D5.54 (FPS 07's "policy clamp" sign) could carry a refined mark from EL3.
