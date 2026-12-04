# Audit 11: Consistency of the top-level pages

*3 December 2026. A read-only check of `research/STATE.md`, `CLAUDE.md`, the spine and tracing table of `chain/README.md`, the research table and corrections log in `README.md`, `research/README.md`, `chain/exam/README.md` and the newest sections of `research/STALE-FIXED.md`. Each was checked against the chain (`f7 chain show`, `trace`) and the files it cites. Line numbers are those of 3 Dec. Where the pages name a driver build after its maker, this file calls it by its kind: "the AIO Turnip" or "the V30 builder".*

**Result.** I checked 58 claim rows in STATE.md, which cover all 110 chain IDs it names. I also checked the 19 spine rows and 23 tracing rows of chain/README.md (338 ID citations), 73 corrections-log rows line by line, the current position of the log's other 143 rows, both maps and CLAUDE.md. In STATE.md, 43 rows match, 9 drift slightly, 4 do not match the chain, 2 are out of date and none is unsupported. Every ID it names exists and is used the way the chain uses it. Ratings out of 5: accuracy 4, extensiveness 5, thoroughness 4, usefulness 3.

The most important finding: STATE's next steps miss three things the chain settled on 3 Dec:

- Rockstar's CD-key steps need a computer for now (chain C8.3, L8.18).
- Legacy needs the Intermediate preset for play, or TSO is off (C7.3, L13.14).
- Disable child process restrictions should be on before Enhanced's first start (C17.5).

STATE's item 12 also leaves out that installing GameNative 1.4.2 brings new wrapper archives, which need test 6 again (D16.10, C16.10).

## Findings, most important first

### 1. Legacy's next step leaves out the computer (high)

- **Where:** STATE.md line 36, the Legacy row's "Next step".
- **What is wrong:** The row lists Rockstar Support's steps, then goes straight to the phone: "On the phone that client is *Steam Type* Normal: route C next (let the December 2022 client update itself: replace `steam.cfg` through Import Files), else route B (patch 0005, with GTA V downloaded again inside the F7 app). If still no key, ask Steam Support for the Legacy CD key." That reads as if routes C and B let the owner reach Manage › CD Key on the phone. The chain says they cannot yet, and puts a computer first.
- **Evidence:**
  - C8.3, status: "Order: Rockstar's steps in Valve's client (L8.13), on a computer for now (L8.18); on the phone that client cannot start the game as shipped (L8.15), so route C, then B (O8.1, O8.2); Steam Support if still no key."
  - L8.18: "Routes C and B are the phone's way into Valve's client, where Rockstar's steps (L8.13) could run, but not yet: GameNative starts it with `-silent`, straight into the game".
  - B8.4, the build that would open the menu on the phone, is "idea: no file proposes it".
  - C8.6: "if the code screen returns, Rockstar's steps on a computer, then Steam Support, are what is left for Legacy (C8.3)".
- **Fix:** Rewrite the row's next step in this order:
  1. "Owner: first, Rockstar Support's steps in Valve's Steam client on a computer, with Legacy installed there (chain C8.3, L8.18): Library, right-click the game, Manage › CD Key; if it is empty, verify the files, restart Steam and look again."
  2. "On the phone, route C, then route B. They only test a start through Valve's client, and, with `steam-cdkey` run afterwards, whether Steam now holds a key."
  3. "Then Steam Support."

### 2. No step lifts Android's child-process limit before Enhanced's first start (high)

- **Where:** STATE.md line 20 records the limit. Neither the Enhanced row (line 37) nor open item 3 (lines 90–93) gives a step, and `kit/wine/ENHANCED.md` has none either.
- **Evidence:**
  - STATE line 20: "The phantom-process limit is still on (Developer options › **Disable child process restrictions** is off)."
  - C17.5: "Read them before the next start, and turn Disable child process restrictions on before Enhanced's first start (C1.7)." Its status: "Open: O17.10; the phantom limit is still on (D17.31)".
  - O17.10 covers the five settings never written down (Use Adrenotools Turnip, FEXCore Version, Screen Size, the upload switches, Auto-apply known config): "Needs: phone, owner; about 5 minutes".
  - FPS research 04, line 198: "Keep Developer options > Disable child process restrictions on, and Developer options itself on".
  - A search of the repository finds the switch in neither ENHANCED.md nor `kit/wine/README.md`.
- **Fix:** Add to open item 3, before Enhanced's first start: "Developer options › Disable child process restrictions on, with Developer options left on (chain C17.5, D17.31). Write down the five settings never recorded (chain O17.10, about 5 minutes)." Add the switch to ENHANCED.md step 4.

### 3. "Leave TSO on" is not what the Legacy container has (high)

- **Where:** STATE.md line 76.
- **What is wrong:** Since the launcher run that worked, the Legacy container has been on FEXCore preset Performance, and Performance turns TSO off for the game. TSO is on for play only if the preset goes back to Intermediate. STATE says "leave", so nothing tells the owner to switch.
- **Evidence:**
  - STATE line 76: "leave ntsync, Multiblock and TSO on".
  - D8.18, the run that worked (7013): "FEXCore preset Performance".
  - `kit/wine/README.md` line 37: "For play, once Legacy is activated, switch the preset to **Intermediate**: Performance also turns TSO off for the game, and the decision for GTA V is TSO on".
  - C7.3, status: "TSO on means the Intermediate preset for play (L13.14)".
  - L13.14: "TSO off crashed GTA V on another phone (D7.7) ... So: Intermediate for play; Performance only for a launcher run under 0009."
  - S17.15, state: "Performance in the 7013 launcher run, Intermediate for play".
- **Fix:** "For play, set FEXCore Preset to Intermediate (the game's menu › Edit container › Emulation), which keeps TSO and Multiblock on. Use Performance only for a launcher run under patch 0009 (chain C7.3, L13.14, S17.15). Leave ntsync on (D7.39)."

### 4. Item 12 leaves out 1.4.2's new wrapper archives and test 6 (high)

- **Where:** STATE.md line 102 (open item 12), with line 53's fallback.
- **What is wrong:**
  - STATE says 1.4.2's "first Gamescope launch fetches a new payload". It does not say that the next game launch also downloads the five new wrapper archives, which the chain wants checked with test 6 before any GameNative result is trusted.
  - Line 53's way out, "if it appears keep GTA V in the official app", stops working once the official app is on 1.4.2. That app carries the same 20261127 archives, and going back to 1.4.1 most likely fails.
- **Evidence:**
  - D16.10: "The five wrapper archives #2520 replaced download once, at the next game launch."
  - L16.19: "new archives need test 6 again".
  - C16.10: "check first whether the Adreno 83x default (V30) changed, and whether the wrapper archives did (test 6 again)".
  - README.md line 331: "The 20261127 set is the F7 base's (`c1dc119`) and the prerelease's".
  - D16.48: "1.4.1 would most likely fail to start".
- **Fix:**
  - Add to item 12: "Its first game launch downloads the five new wrapper archives (chain D16.10). Before any GTA V test on 1.4.2, read that launch's log as test 6 does, for 'Found no drivers', 'libvulkan_wrapper.so' and 'Falling back to System driver' (C16.3, L16.19, C16.10)."
  - In line 53, after "keep GTA V in the official app", add "while it is still on 1.4.1".

### 5. A corrections-log row still sends the LRZ test to T30 or Rutabaga (medium)

- **Where:** README.md line 251.
- **Evidence:**
  - Its current position: "GameNative appends `nolrz` to every driver named 'gen8' (V30, V38), so the A/B runs on Turnip T30 or Rutabaga-26.10.10."
  - The later row at line 326 overturns it: "On the driver A/B's [AIO Turnip] of 24 Nov or later (arm B2) or R3, with `nolrz` set the same on both arms. ... T30 and Rutabaga most likely lack Mesa's 4 Nov A8XX LRZ fix".
  - STATE line 93 and chain L12.10 agree with line 326. Line 251 carries no mark.
- **Fix:** End line 251's last cell with: "Replaced on 3 Dec by the row 'The LRZ test runs on T30 or Rutabaga…'. The LRZ arm is the A/B's AIO Turnip (arm B2) or R3 (chain L12.10, O12.2)."

### 6. README's research table still gives Banana Native's licence as MIT plus one GPL file (medium)

- **Where:** README.md line 24 (report 13, Banana Native).
- **Evidence:**
  - Line 24: "MIT with a GPL-3.0-or-later shader translator".
  - Chain D18.37: "'The Android app is GPL-3.0-or-later as a whole' ... Report 13's first 'MIT plus one GPL translator' was wrong."
  - The same page's corrections log, line 307: "GPL-3.0-or-later as a whole". STATE line 57 agrees.
- **Fix:** "GPL-3.0-or-later as a whole: MIT core and Ryujinx translator, with GPL parts (a mesh-lowering file, the frame generation, the compute mesh emulation; chain D18.37)".

### 7. A corrections-log row still lists "the GPU clock floor raised" as current (medium)

- **Where:** README.md line 134.
- **Evidence:**
  - Current position: "A bionic container with ARM64EC Proton 11 and FEX; the game's VSync off; the frame cap set in the launcher; the GPU clock floor raised".
  - Chain C1.5, status: "The GPU clock floor is unmeasured on the phone (checked 3 Dec 2026) ... On a Fold 7 GameNative's In-Game Power Control starts off and can only send Samsung Performance SDK levels, with a timeout of 0".
  - The `power-control` A/B in `kit/manifests/gtav-legacy.json` is "Low priority" and notes "Power control starts switched off on a Fold 7."
  - STATE's GTA V decisions (lines 73–76) name no clock floor.
- **Fix:** "…the game's VSync off; the cap from GameNative's FPS limiter at 30 (C7.3); Power control off, its A/B untested and low priority (C1.5)".

### 8. Spine row 5 claims more than link 5 and cites the wrong range (low)

- **Where:** `chain/README.md` line 26.
- **Evidence:**
  - The row ends: "Start cool or the run is void; no setting lifts the limit (C5.1–C5.10)".
  - The claim is C5.11, outside that range, and it is softer: "No setting is known to lift Samsung's heat limits without root."
  - The row also leaves out C5.12 ("**Status 0 is not a cool start.**") and C5.13 (the CPU's 2.0 GHz is "policy, not heat"), which STATE's Ocarina row and open item 8 rest on.
  - Its "Because" cell cites D5.3, which is "Partly replaced by D5.40, D11.5", with no mark.
- **Fix:** "…Start cool or the run is void; no setting is known to lift the limit without root; status 0 is not a cool start; the 2.0 GHz CPU ceiling is policy (C5.1–C5.13)". Write the citation as "D5.3 (partly replaced)".

### 9. PR #1 is already merged (low)

- **Where:** STATE.md line 113.
- **Evidence:**
  - STATE: "**Open PR #1** (`claude/oot-fold7-first-session`) can now be closed".
  - GitHub's REST API, read 3 Dec: PR #1 is closed and merged, merged on 2 Dec into `claude/fold7-research`.
  - README.md line 217 also speaks of "the merge of PR #1 (2 Dec)".
- **Fix:** "PR #1 was merged on 2 Dec; the session record its merge dropped was restored to `oot-switch2.json` on 3 Dec." Or drop the bullet.

### 10. The patch files' dates already read UTC (low)

- **Where:** STATE.md line 114.
- **Evidence:**
  - STATE: "Not covered (found 3 Dec): … and in the `Date:` lines of 16 patch files."
  - All 34 `Date:` lines in the repository's patch files read +0000 today.
  - STALE-FIXED.md line 413 records the change ("`Date:` lines in local time" → "UTC").
- **Fix:** "…and, in history only, in the `Date:` lines of 16 patch files (the files themselves read UTC since 3 Dec)".

### 11. The wrapper-archive risk leaves out the newer check (low)

- **Where:** STATE.md line 53.
- **Evidence:**
  - STATE: "one of `c1dc119`'s 20261127 wrapper archives failed to load the driver on a Samsung tablet with a Mali GPU [report]; at the APK's first game start look for "Found no drivers" in the log".
  - That rests on D16.23, which is "**Partly replaced by D16.50**". D16.50 reads: "Turnip Gen8 V30 loaded through each of the five, 'wrapper' included, with no hook failure" ([8E]: AYN Odin 3, Adreno 830, Android 15).
  - C16.3 reads the log for three strings: "'Found no drivers', 'libvulkan_wrapper.so' and 'Falling back to System driver'".
- **Fix:** Add "; #2520's own check loaded V30 through all five on an Odin 3 (Adreno 830, Android 15; chain D16.50)", and list the three strings.

### 12. V38's facts lost their hedges (low)

- **Where:** STATE.md line 27.
- **Evidence:**
  - STATE: "GameNative's V38 also forces `nocb`" and, at the end, "still 128-wide".
  - L15.14: "GameNative's V38, most likely the plain zip (by size), also forces nocb".
  - D12.21: "Turnip Gen8 V38 most likely still runs 128-wide waves", labelled "[inferred] (GameNative's copy, by size)".
- **Fix:** "GameNative's V38 (most likely the plain zip, by size) also forces `nocb` … most likely still 128-wide [inferred]".

### 13. "NFL Street 60" has no basis yet (low)

- **Where:** STATE.md lines 80–84.
- **Evidence:**
  - STATE: "**Honest targets:** … NFL Street 60. None is proven on this phone yet."
  - C19.6: "60 fps for NFL Street (C7.4) has no basis on this phone yet".
  - L19.11: "So 60 is a target here, not an expectation."
  - L19.9: "a GPU-bound 60 needs about 115 fps from a cool start at 52 %".
- **Fix:** "NFL Street 60, a target with no basis yet (chain C19.6): measure 30 minutes from a cool start first (O19.3)."

### 14. Open item 3's probe list is shorter than the chain's (low)

- **Where:** STATE.md line 91.
- **Evidence:**
  - STATE: "before the first start, probe V30, V38 and a [AIO Turnip] dated 24 Nov or later (R3 optional; chain O12.1)".
  - O12.1: "V30 (noting Use Adrenotools Turnip), V30 with FD_DEV_FEATURES=supports_double_threadsize=0, System, V38, a [AIO Turnip] of 24 Nov or later; R3 optional."
  - ENHANCED.md step 2, item 5, lists all five.
- **Fix:** "probe the five drivers of `kit/wine/ENHANCED.md` step 2, item 5 (chain O12.1)".

### 15. The feature-level rule drops "never 12_1" (low)

- **Where:** STATE.md line 28.
- **Evidence:**
  - STATE: "Keep **VKD3D Feature Level** at 12_0, never 12_2".
  - C15.3: "Set VKD3D Feature Level to 12_0 for Enhanced, never 12_1 or 12_2". Its status: "GameNative's default is 12_1, so it has to be set by hand (S15.2)."
- **Fix:** "Set VKD3D Feature Level to 12_0 by hand (GameNative's default is 12_1); never 12_1 or 12_2 (chain C15.3)".

### 16. The release watch follows three Turnip builders, not two (low)

- **Where:** STATE.md line 61.
- **Evidence:** STATE names two builders' Turnips. `kit/watch/projects.json` has a third driver entry. Its `on_release` note reads: "Turnip A8xx builds (Mesa, MIT): the [AIO] zip dated 24 Nov 2026 or later is the GTA V driver A/B arm".
- **Fix:** Name all three, the A/B arm's builder first.

### 17. README's kit table is behind the kit (low)

- **Where:** README.md lines 100, 103 and 104.
- **Evidence:**
  - Line 100 lists 16 `f7` commands. `f7 --help` lists 22, adding `manifests`, `validate`, `report`, `compare`, `chain` and `winediag`.
  - Line 103 describes only patches 0001–0003. `kit/gamenative/patches/` also holds 0004 (Show CD key) and 0005 (the full client's redistributables manifest).
  - Line 104 names three workflows. `.github/workflows/` holds seven: also `banana-native-f7.yml`, `f7-proton-wine.yml`, `f7-install-check.yml` and `apk-inspect.yml`.
- **Fix:** Bring the three cells up to date.

### 18. The tracing table cites overturned lines without their replacements (low)

- **Where:** `chain/README.md` lines 46, 51 and 57.
- **Evidence:**
  - "Why is Ocarina slow?" cites D5.3 and D7.1. Both are partly replaced: D5.3 by D5.40 and D11.5, D7.1 by D7.33 and D7.34.
  - "Why try Enhanced?" cites D8.23 ("Partly replaced by D15.4").
  - "What must a start look like?" cites D5.14 and D5.22 (partly replaced by D5.38 and D5.43).
  - The page's own rule, under "Keeping it true": "a standing line that rests on it then names the new one, or writes the old one as "ID (replaced)"".
  - No row traces GTA V's driver order, C12.3, the conclusion STATE's header leads with.
- **Fix:** Name the replacements in those three rows. Add the row "Which driver starts GTA V Enhanced? | D12.59, D12.60 → L12.4; L12.10 → C12.3 → O12.1, O12.2".

### 19. Spine rows 7 and 19 drop a device and a doubt (low)

- **Where:** `chain/README.md` lines 28 and 40.
- **Evidence:**
  - Row 7: "GTA V is paced by its main thread (D7.5)". D7.5 is one profile on an AYN Thor (Snapdragon 8 Gen 2, Adreno 740), and L7.20 says "on the one profiled device".
  - Row 19: "Only Dolphin 2609b works around Qualcomm's colour miscompile on this driver (D19.2)". D19.5 [inferred]: "No source shows the miscompile on an 800-series driver … whether 2609a or older shows wrong colours on this phone is unknown". Later releases carry the work-around too (C19.1: "2609b or newer").
- **Fix:**
  - Row 7: "…paced by its main thread on the one profiled handheld (D7.5, L7.20)".
  - Row 19: "2609b is the first Dolphin with the work-around, and its gate covers this driver (D19.2, L19.1); whether this driver shows the bug is unknown (D19.5)".

### 20. CLAUDE.md says every link holds S, B and O lines (low)

- **Where:** CLAUDE.md, "Where things are", the chain bullet.
- **Evidence:**
  - CLAUDE.md: "Each link's file holds its data (D), logic (L), conclusions (C), settings (S), builds (B), open items (O, each with what we expect) and a map (M)".
  - Counted in the link files: links 1–3 have no S, B or O lines, and links 4–6 no O lines. Link 9 has no D, L or C lines: only open items (12) and one map line.
  - `chain/README.md` has it right: "many links also have **S** settings … **B** builds … and **M** pointers".
- **Fix:** "Each link's file holds its data (D), logic (L) and conclusions (C), and a map (M); most also hold settings (S), builds (B) and open items (O, each with what we expect). Link 9 holds the open items that move the chain."

## Every STATE.md claim checked

Each row is one STATE.md line or block, with the chain IDs it names. IDs in brackets are the ones I matched it to where it names none. All 110 IDs STATE names exist. The rejected and partly answered lines it cites (B4.18–B4.22, B12.5; O10.9, O15.2, O16.2) are cited as such.

**Totals:** 58 rows. 43 match, 9 minor drift, 4 mismatch, 2 out of date, 0 unsupported.

| STATE.md line | Chain IDs | Verdict | Note |
|---|---|---|---|
| 5 | C12.3, D8.47 | Match | Both are 3 Dec lines and say what the header says |
| 9 | (D12.56) | Match | MemTotal 15,103 MiB as in D12.56; top step 1,200 MHz |
| 10 | C10.1, D3.21, D10.54, L10.4, D7.29 | Match | The update hold, one-way updates and the #2520 condition are C10.1's |
| 11 | D12.49, D10.52, D10.53, B18.10 | Match | NDK r30 for `-mcpu=oryon-1`, as B18.10 |
| 13 | D12.60 | Match | V30 lacks the zero-timeout and LRZ fast-clear fixes |
| 14 | D3.22, D18.12, D18.21 | Match | Menu paths as D3.22 and D18.21 read them |
| 15 | (D12.3) | Match | |
| 16 | D12.66, D12.67 | Match | True on 3 Dec; the Mesa dates will move |
| 17 | D17.16 | Match | |
| 18 | D14.15, C14.2 | Match | "most likely" kept |
| 20 | (D10.1, D5.38, D17.31) | Match | 45.0 °C, the firmware string, the phantom limit on |
| 21 | D10.51, L5.26 | Match | [inferred] kept |
| 22 | D18.27, D10.17, D10.55, C10.5 | Minor drift | RAM Plus "off does not end compression and brings memory kills sooner" is unlabelled; D10.55 is a Galaxy S25 Ultra reading [8E] plus Android's general guide |
| 26 | (C15.2, L15.1) | Match | 11_1 marked [inferred] |
| 27 | D12.59, D17.40, D17.44, L12.4, L15.14, D12.69 | Minor drift | Finding 12 |
| 28 | (C15.3) | Minor drift | Finding 15 |
| 29 | (D11.29, L11.14) | Match | Six presentation extensions from Android 17's loader |
| 30 | O10.9, L11.26, D11.48, D11.49, D10.49 | Match | |
| 36 | L8.13, L8.10 | Mismatch | Finding 1 (C8.3, L8.18) |
| 37 | D8.27, C12.3, O15.2 | Match | Probe result, V30 first, x64 VKD3D 3.1, as the chain has them |
| 38 | L5.28, D18.44 | Match | Warm start as D5.40; prewarm end line as D18.44 |
| 39 | L19.20, D19.55, S19.3 | Match | |
| 45–49 | (C8.5, D8.18) | Match | Each patch's status as C8.5 |
| 50 | D13.1–D13.3, D13.7, D16.17 | Match | |
| 51 | (D8.2) | Match | |
| 53 | D16.38, D16.32, D16.35, D16.49, D8.46, D16.31, D8.45, B8.1 | Minor drift | Finding 11. The rest matches; 13 Kotlin tests per `kit/gamenative/README.md` line 20 |
| 55 | L6.11 | Match | |
| 57 | D4.23, D18.37, D18.45, D18.48, D18.49 | Match | |
| 59 | (C6.4) | Match | Automatic settings as `banana/README.md` describes them |
| 61 | D12.70, D8.47, L8.19 | Minor drift | Finding 16. 176 tests, 23 on the chain: confirmed by running them |
| 65–71 | (C4.1, C4.2), B4.18–B4.22, B12.5 | Match | All six B lines are rejected, as STATE says |
| 73 | (C5.1) | Match | |
| 74 | D17.26, L7.28 | Match | |
| 75 | S17.33 | Match | |
| 76 | D7.39 | Mismatch | Finding 3 (C7.3, L13.14, S17.15) |
| 78 | D7.33, D7.34 | Match | |
| 79 | (C5.2, C7.5) | Match | |
| 80–84 | (C7.1, C7.3, C7.4) | Minor drift | Finding 13 (C19.6) |
| 88 | D11.12, O11.2, C6.4 | Match | |
| 89 | D6.19, D6.29, S18.6 | Match | |
| 90–93, 37 | (C17.5, O17.10) | Mismatch | Finding 2: no step for the child-process switch or the five unrecorded settings |
| 91 | O12.1, C12.3, O12.2, O17.6 | Minor drift | Finding 14 |
| 92 | S14.1, D17.42, O9.10, C14.5 | Match | |
| 93 | O12.2, L12.10, D17.38, L14.21 | Match | |
| 94 | L13.7, L13.10 | Match | Dated: "Friday 4 Dec" needs rewriting after tomorrow |
| 95 | D7.14, L7.19, D7.37, D7.36, L7.28, D7.35 | Match | |
| 96 | C13.1 | Minor drift | O9.10's third run, with `WINE_F7_FEX_EXACT=Launcher.exe`, is not named |
| 97 | (D8.32, C8.6) | Match | The 19 minutes as in D8.32 |
| 98 | D5.51, L5.27 | Match | |
| 99 | (D18.3, C18.5) | Minor drift | No menu paths; C18.5 has them (Saves › Back up saves, Storage › Export pack…) |
| 100 | (D12.49) | Match | |
| 101 | B18.1 | Match | |
| 102 | D1.28, D16.3, L13.23, D16.46, D16.49, D16.48, O16.2, S16.2, D17.28, D13.53 | Mismatch | Finding 4. Also, code-map capture needs a FEX pack with `FEXOfflineCompiler64.exe`, gn-6 and later (D13.53) |
| 103 | D18.29 | Match | |
| 111 | (`chain/exam/README.md`, `chain/09-next-data.md`) | Match | Exam 16 / 35 / 0 plus one wrong grading reference; predictions 7 / 3 / 7 / 5 |
| 112 | none | Match | The default branch is at `d4188f2`, an ancestor of the working branch (git, read only) |
| 113 | none | Out of date | Finding 9 |
| 114 | none | Out of date | Finding 10 |

## The spine and the tracing table

**The spine** (`chain/README.md` lines 22–40) has 19 rows with 154 ID citations (152 distinct). Every ID exists. 16 rows say what their link says, and three drift:

- row 5: it cites the wrong range and overstates C5.11 (finding 8);
- row 7: it drops the device behind "paced by its main thread" (finding 19);
- row 19: it drops the doubt in D19.5 (finding 19).

Two small slips need no change: row 16 cites D16.34 and D16.35 for "none of the five F7 patches has run" (the claim sits in C16.9, which rests on them), and row 17 names four data lines for five settings.

**The tracing table** (lines 46–68) has 23 rows with 184 ID citations (167 distinct). Every ID exists. Every arrow holds, either directly or through the lines between, which `f7 chain trace` shows. For example, C11.4 rests on L11.9 through L11.21 and L11.22, and C12.2 rests on D12.46 and D12.56 through link 12's logic.

Some arrows run from a logic line to later data (in "Why won't GTA V start?", "Why try Enhanced?" and "How is a 30 fps floor proven?"). They read as "which led us to measure", which is how the work ran.

Three rows cite partly replaced lines without their replacements (finding 18). The rows for the questions STATE answers most (heat, the start check, the floor, the 30 cap, the firmware hold) all trace correctly. The one gap is GTA V's driver order, C12.3.

## The corrections log (sample)

The log has 216 rows (README.md lines 133–348). I checked the 73 rows of 2–3 Dec (lines 276–348) against the chain lines and files they name. For the 143 older rows, I read the current position against STATE.md and the chain.

- **The 73 newest rows:** all agree with the chain. Six cite an overturned line (lines 293, 296, 297, 298, 331, 333), each as the thing being corrected, which is right.
- **The 143 older rows:** two current positions are stale: line 134 (finding 7) and line 251 (finding 5).
- **Above the log:** the research table's line 24 contradicts the log's own line 307 (finding 6).

| README.md line | Earlier assumption (short) | Checked against | Verdict |
|---|---|---|---|
| 134 | A FEX speed preset; cap with the game's VSync | C1.5; the GTA V manifest | Out of date (finding 7) |
| 251 | The LRZ A/B takes `nolrz` out on a post-26.1 Turnip | L12.10, O12.2; line 326 | Out of date (finding 5) |
| 290 | GTA V's driver order | C12.3, O12.1, O12.2, O17.6 | Match |
| 293 | Dolphin 2603a lacks GN7.ini | D19.55 (replaces D19.19) | Match |
| 296 | Thermal Guardian rescues nothing | L5.19 (replaces L5.7) | Match |
| 305 | At a 30 cap the hold steps to 3 vsyncs | D7.33, D7.34 | Match |
| 307 | Banana Native's licence | D4.23, D18.37 | Match (line 24 disagrees) |
| 313 | The warm-up's end line | D18.44; STATE line 38 | Match |
| 326 | Where the LRZ test runs | L12.10, O12.2, D12.72 | Match |
| 331 | The phone runs the 20261127 wrapper packages | D16.23, D16.50 | Match |
| 335 | Prefer V38 for DirectX 12 | C12.3, L15.14 | Match |
| 345 | Cool 10 minutes to a 32 °C battery | C5.7, C5.10 | Match |
| 347 | Automatic settings' menu path | patch 0015; STATE line 59 | Match |

## The maps: research/README.md and CLAUDE.md

**`research/README.md`**

- It is complete. It lists all 24 entries of `research/` besides itself (reports 01–11, the folders 12 and the three 13s, the seven topic folders, STATE.md and STALE-FIXED.md), plus the build-3 analysis and an eleven-row table of device runs and how-tos.
- All 63 of its links open.
- I spot-checked six descriptions against their targets: STATE, STALE-FIXED, `gamenative/`, `kit/wine/README.md` ("every GTA V device run (7001–7013)"; 7014 has run only the probe), the logs folder ("The one session log stored here") and `12-fold7-heat-fix/`. All are accurate.
- Its two "Corrected 3 Dec" marks stand.

**`CLAUDE.md`**

- Every path it names opens, and so do its 4 links.
- Its other claims hold:
  - there are nineteen links;
  - `f7 chain` has `find`, `trace`, `uses`, `read`, `open` and `depth`;
  - the exam has 52 questions, 16 correct, 35 partly and none wrong (`chain/exam/README.md` adds one wrong grading reference: 16 + 35 + 1 = 52, which its grading files confirm);
  - the test command runs 176 tests, and all pass;
  - `f7 chain check` ends "The chain holds."
- One overstatement: finding 20.

**The other pages**

- **README.md (top):** findings 6 and 17. All 83 of its links open.
- **`chain/exam/README.md`:** its figures match its grading files, STATE line 111 and CLAUDE.md.
- **`research/STALE-FIXED.md`:** in its two newest sections (lines 5–219), one row touches STATE (the 176 tests), and STATE has it. Line 413, in an earlier 3 Dec section, records the patch dates moving to UTC, which STATE line 114 has not caught (finding 10).

## Expert review

These ratings take STATE.md together with the pages above the chain links.

- **Accuracy: 4 of 5.**
  - Strong: every chain ID STATE names exists and stands as STATE uses it. Every figure I traced agrees with the chain and the repository: the driver build, 16 GB and MemTotal, the 1,996 / 1,958 MHz ceiling, the 45.0 °C line, 176 tests, the exam's 16 / 35 / 0 and the predictions' 7 / 3 / 7 / 5.
  - What keeps it from 5: four mismatches in what to do next (findings 1–4), two stale housekeeping lines, and hedges lost in a few places.
- **Extensiveness: 5 of 5.** One page covers the phone, both driver families, each game with its next step, every fix with what it has shown, the decisions, 13 ordered open items and housekeeping. Each of the 19 links has a pointer from it.
- **Thoroughness: 4 of 5.**
  - Strong: claims are tied to chain IDs (118 citations), the labels ([inferred], [report], [8E]) are mostly kept, and most bullets carry the 3 Dec updates.
  - Weak: some 3 Dec conclusions never reached STATE (C17.5; C8.3's "on a computer for now"; L16.19 and C16.10). The pages above STATE lag the chain too: spine row 5, and README.md lines 24, 134 and 251.
- **Usefulness: 3 of 5.**
  - Strong: the facts are right, and menu paths are given where they matter.
  - Weak: eight bullets run over 150 words (line 53: 251 words; line 102: 192). Chain IDs interrupt nearly every sentence. One game's next steps are split between the game table and the open items. An owner on a phone has to read the whole page to find "what do I do next", and three of those next steps are incomplete.

**What STATE lacks:**

- the steps of findings 1–4;
- C19.6's "no basis yet" for NFL Street's 60;
- a short block of the next three actions at the top, in order, for the owner, with the detail left in the open items.

**What STATE overstates:**

- "leave … TSO on", when the Legacy container is on Performance;
- V38's `nocb` and wave width, stated without "most likely";
- what RAM Plus off does, taken from a Galaxy S25 Ultra and left unlabelled;
- the wrapper-archive risk, given without the Odin 3 check that loaded V30 through all five archives;
- "NFL Street 60" among the honest targets.

## Fix queue

| Where | Change | Evidence |
|---|---|---|
| STATE.md line 36 | Rockstar's steps on a computer first; routes C and B on the phone only test a start and, with `steam-cdkey`, a key; then Steam Support | C8.3, L8.18, B8.4, C8.6 |
| STATE.md open item 3 (lines 90–93); `kit/wine/ENHANCED.md` step 4 | Before Enhanced's first start: Disable child process restrictions on, Developer options left on; write down the five unrecorded settings | C17.5, D17.31, O17.10; FPS 04 line 198 |
| STATE.md line 76 | For play, FEXCore Preset Intermediate (TSO and Multiblock on); Performance only for a launcher run under 0009 | C7.3, L13.14, S17.15, D8.18; `kit/wine/README.md` line 37 |
| STATE.md line 102, line 53 | 1.4.2's first game launch fetches five new wrapper archives: read it as test 6 before GTA V tests; line 53's fallback holds only while the official app is on 1.4.1 | D16.10, L16.19, C16.10, C16.3, D16.48; README.md line 331 |
| README.md line 251 | Mark as replaced by line 326: the LRZ arm is the AIO Turnip (B2) or R3 | L12.10, O12.2 |
| README.md line 24 | "GPL-3.0-or-later as a whole" with its GPL parts | D18.37, D4.23; README.md line 307 |
| README.md line 134 | Cap with GameNative's FPS limiter at 30; Power control off, its A/B low priority | C1.5, C7.3; `gtav-legacy.json` `power-control` |
| `chain/README.md` line 26 | "no setting is known to lift the limit without root"; add C5.12 and C5.13; range C5.1–C5.13; "D5.3 (partly replaced)" | C5.11, C5.12, C5.13, D5.3 |
| STATE.md line 113 | PR #1 was merged on 2 Dec; drop "can now be closed" | GitHub REST API; README.md line 217 |
| STATE.md line 114 | The patch files read UTC; only history keeps the old dates | 34 of 34 `Date:` lines +0000; STALE-FIXED.md line 413 |
| STATE.md line 53 | Add D16.50's Odin 3 check and C16.3's three log strings | D16.23 (partly replaced), D16.50, C16.3 |
| STATE.md line 27 | "most likely" for GameNative's V38 build, its `nocb` and its 128-wide waves | L15.14, D12.21 |
| STATE.md lines 80–84 | "NFL Street 60, with no basis yet" | C19.6, L19.11, L19.9 |
| STATE.md line 91 | Name the five probes, or point to ENHANCED.md step 2, item 5 | O12.1 |
| STATE.md line 28 | 12_0 by hand (default 12_1); never 12_1 or 12_2 | C15.3, S15.2 |
| STATE.md line 61 | The watch follows three Turnip builders, the A/B arm's among them | `kit/watch/projects.json` |
| STATE.md line 22 | Label the RAM Plus claim: a Galaxy S25 Ultra reading [8E] and Android's guide | D10.55 |
| STATE.md line 96 | Add O9.10's third run, with `WINE_F7_FEX_EXACT=Launcher.exe` | O9.10 |
| STATE.md line 99 | Add the menu paths: Saves › Back up saves; Storage › Export pack… (official app) | C18.5 |
| STATE.md line 102 | Code-map capture needs a FEX pack with `FEXOfflineCompiler64.exe` (gn-6 and later), so it is on in practice | D13.53 |
| STATE.md line 94 | Rewrite after 4 Dec, when rc1 has or has not come | L13.10 |
| README.md lines 100, 103, 104 | List all 22 `f7` commands, patches 0004 and 0005, and all seven workflows | `f7 --help`; `kit/gamenative/patches/`; `.github/workflows/` |
| `chain/README.md` lines 46, 51, 57 | Name the replacements of D5.3, D7.1, D8.23, D5.14, D5.22; add a row for C12.3 | the page's "Keeping it true" rule |
| `chain/README.md` lines 28, 40 | Row 7: "on the one profiled handheld"; row 19: the gate covers this driver, the bug here is unknown | D7.5, L7.20; D19.5, L19.1, C19.1 |
| CLAUDE.md, chain bullet | "most also hold S, B and O"; link 9 holds the open items | link files 1–9 |
