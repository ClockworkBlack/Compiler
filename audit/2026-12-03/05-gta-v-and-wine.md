# Audit 05: GTA V on the phone; Wine, Proton and FEX (links 8, 13)

**Result.** I checked 103 data lines (47 in link 8, 56 in link 13; D13.24 no longer exists). 89 match their sources, 7 drift slightly, none is a mismatch or unsupported, and 7 rest on upstream code or a web page that cannot be read offline. Of the 59 logic and conclusion lines, 3 have a problem (C8.2, C8.4, C13.8), and none of the three reaches a wrong conclusion. The weak spot is coverage, not accuracy. Enhanced's first start (C8.4) relies on GameNative's Rockstar stand-in, which GameNative's own pull request lists as never run with Enhanced and which failed in the only GameNative Enhanced report found; the chain records neither. The kit is not ready to record that start: there is no Enhanced manifest, and the diagnostics miss `GTA5_Enhanced.exe`. Also, the #142 rebuild (B13.1) would reuse an old package name if run with the workflow's defaults. Ratings: depth 4, accuracy 4, extensiveness 3, thoroughness 4.

## Findings, most important first

### 1. Enhanced's first start rests on a stand-in nobody has run with Enhanced (C8.4, D8.24, coverage). High.

**Problem.** ENHANCED.md step 4 starts Enhanced through GameNative's Rockstar stand-in. L79 reads: "Environment: nothing. No `STEAMHOST_LAUNCH_PARAMS`, so GameNative's own Rockstar stand-in signs in and starts the game". D8.24 records this plan. Nothing in the chain says how the stand-in does with Enhanced.

**Evidence,** from `research/fps/notes/gap-gtav-enhanced.md`:
- Summary item 4 (L14) and claim 08 (L35): GameNative PR #2491 lists "GTA V Enhanced and Red Dead Redemption: wired but never run".
- Summary item 5 (L15) and claim 09 (L36): the only first-hand GameNative report on Enhanced is a failure. It is discussion #2253: a Retroid Pocket 6 on 1.4.0-prerelease with Headless Steam. After the Rockstar sign-in it ended on "Please run GTA using Rockstar Games Launcher".
- Claim 11 (L38): the stand-in is a closed stub, and the app source has no "nobattleye" or "Enhanced" string. So whether it handles `GTA5_Enhanced.exe`, or passes on `-nobattleye`, cannot be read.
- In the chain: a search of `chain/` for #2491, #2253, "wired but never" or "Please run GTA" finds nothing. O9.4's expectation names the shader model, the code screen and the 43 fps mark, and not this.

**Why it matters.** The fallback (ENHANCED.md L90) is Rockstar's launcher on Wine 7014, and two things in it are untested:
- patch 0010 has never run with the launcher (D8.41, C8.5);
- the preset has never been tried with it (finding 4).

So if the stand-in fails, launches out of the three-launch budget go to two untested things, after a download of about 105 GB.

**Fix:**
- Add a data line (for example D8.48) with the three facts.
- Carry the risk in C8.4's status and in O9.4's expectation.
- Add a row for "Please run GTA using Rockstar Games Launcher" to ENHANCED.md's "What to send" table, pointing to the launcher fallback.
- Run O9.10 (the launcher on 7014, with the Legacy copy already installed) before the download. The fallback needs exactly what O9.10 tests.

### 2. The kit cannot yet record Enhanced's start or the full client's logs (O9.4, O8.1–O8.3). Medium.

**No manifest for Steam app 3240220.** `kit/manifests/` has only `gtav-legacy.json`. On 2 Dec `prior-gtav.md` L215 (claim 110) already noted that "the kit has no Enhanced manifest", and no O or B line carries it. So `f7 bench`, `f7 ab` and the floor test cannot target Enhanced, and its first run has no manifest `results` to go into.

**`kit/f7kit/winediag.py` misreads Enhanced and ignores the events the plan relies on.**
- L342 tests `\bgta5\.exe`, which `GTA5_Enhanced.exe` does not match. When the launcher shows up, it reports "the Rockstar launcher but no GTA5.exe", which is the wrong reading for Enhanced.
- `analyze` has no finding for the events C8.4 and O9.4 depend on (`dll.load`, `msgbox.show`, `fex_tso`).
- It has none for "Showing code redemption screen", `Update Required` or "Failed to get CDN auth token" either.
- L262's suggested next step still names `proton-11.0-2-arm64ec-7001`.

**`collect` cannot reach Steam's logs.** It reads only `Download/F7` and `Download/GameNative` (L31). Steam's `content_log.txt`, `bootstrap_log.txt` and `gameprocess_log.txt` are what O8.1, O8.2, O8.3 and B8.1 are judged by. They sit in GameNative's private storage (gamenative README L123), and ENHANCED.md L94 says only "copied out as before". Logs copied by hand also skip `collect`'s redaction, which matters in a public repository.

**Fix:**
- an Enhanced manifest taken from ENHANCED.md step 4;
- the pattern `\bgta5(_enhanced)?\.exe`, and a line for `PlayGTAV.exe`;
- findings for the F7 events and the Steam log signals;
- next-step text that names the build in use;
- one written way to copy the container's Steam logs out, followed by `f7 wine analyze`.

### 3. B13.1 would rebuild under an old package name. Medium.

**Problem.** B13.1 says to run the workflow with `base_ref` `63a44331fa…` and "the 12 patches unchanged", and Wine 02 L196 says "everything else as before". But:
- the workflow's `version_code` defaults to 7001 (`.github/workflows/f7-proton-wine.yml` L21–23);
- the package is named `proton-11.0-2-arm64ec-<version_code>` (L324).

So the #142 build would install as `…-7001`, the name of the first F7 build, or as `…-7014` if 7014's number were reused. Either way a container could switch Wine while its Wine Version field stays the same. O13.3's A/B and any baseline would then lose track of which build ran.

**Fix:** give B13.1 and Wine 02 section 9 a new version code (7015, or the next free number) with `publish_release` on, and record the number in S13.1.

### 4. Play through Rockstar's launcher has no tested preset (C13.8, L13.14, ENHANCED.md L90). Medium.

**Problem.** L13.14 ends "Intermediate for play; Performance only for a launcher run under 0009", and C13.8's own status says no launcher run used Intermediate. Where play has to go through Rockstar's own launcher, the launcher's browser helpers run at the container's preset. That covers ENHANCED.md's fallback, and Legacy if the stand-in cannot be used.

TSO for every program has timed the launcher's window out twice:
- the Stability preset, once (wine README L113);
- the four TSO variables set for the whole container (L115; upstream report, item 2).

Intermediate keeps TSO and half-barrier TSO on for every program, so it may do the same. No run says either way.

**An untested way round already exists in the kit:** Performance plus `WINE_F7_FEX_EXACT=Launcher.exe,RockstarService.exe,GTA5_Enhanced.exe:tso` (ENHANCED.md L23; patch 0011). It gives the game TSO only, not Intermediate's half-barrier TSO.

**Fix:** an open item with that expectation, and a sentence in ENHANCED.md L90 saying which preset the fallback uses.

### 5. D8.12 still carries the #3217 reading its source has corrected. Medium-low.

D8.12 says "the fix that gets it in-game on ARM is in vkd3d-proton 3.1 (PR #3217, its author's own test)". ENHANCED.md L14 was corrected on 3 Dec: "PR #3217 fixes the hook crash only in ARM64EC builds … GameNative's 3.1 … is the x64 build … so it cannot hit that crash; the fix is in its source but not compiled into it".

C15.4 and D15.37–D15.39 have the correct reading, but D8.12 is not marked. Nothing in link 8 rests on that clause (L8.5 and L8.14 use only the CD key and 12_0). Link 1 line 103 does rest on it (see Outside my scope).

**Fix:** mark it "Partly replaced by D15.37–D15.39 (C15.4)" and keep the old text.

### 6. D8.27 understates the evidence for the probe's driver. Low-medium.

D8.27 calls TU_DEBUG "the only mark of one". But ENHANCED.md L55 also names the adapter string "Adreno (TM) 830 ()", and link 12 reads that string as V30's own:
- D12.72, [F7] for the probe's name: "V38 print 'Adreno (TM) 830', and V30's '()' holds a version its build script leaves empty";
- D12.56 adds four numbers from the probe that point to Turnip.

**Fix:** cite D12.72 and D12.56 in D8.27, in L8.14 and in STATE's Enhanced row (which says "as recorded; the file names no driver"). The name fits V30, and not V38 or R3.

### 7. C8.4 claims more than patch 0011 can show. Low.

C8.4 says that whether `d3d12core.dll` loads "before the first device … shows in 0011's `dll.load` events". Patch 0011 (L82–84) logs each graphics DLL's name, kind, machine, size, `at_start` and path, and 0002's code gives each event a time stamp. Nothing logs the creation of the device.

So the events show whether and when `d3d12core.dll` loads compared with `d3d12.dll` and with a 0012 message box. That is how ENHANCED.md's table (L98) reads them.

**Fix:** word C8.4 the way the table does.

### 8. C8.2's "Holds" leans on an untested Windows answer. Low.

C8.2 says "Patch 0001 fixes a real Wine bug … Holds". The Windows side of that claim is O13.8's own expectation, and it is marked [inferred]: that Windows returns the device path for a process started from `c:\`. WineHQ's test machines have not run 0001's test.

**Fix:** "Holds for Wine's side; Windows' side is O13.8".

### 9. D13.24 was deleted instead of withdrawn. Low.

Commit `afa8e3d` removed it ("D13.24 is deleted: it duplicated link 10's D10.19 and D10.20 with a wrong label"). `chain/README.md` says: "Never renumber or reuse an ID. If a line is overturned, keep it and mark it".

**Fix:** restore it as "**Withdrawn: a copy of D10.19 and D10.20 with a wrong label.** Was: …", the way D13.54 is kept.

### 10. Small drifts. Low.

- **D8.3.** The second device run changed three things together, not two: a container reset, the Denuvo preset, and `WINEDEBUG=+seh,+loaddll,…` with Wine's debug logs on (gamenative README L107).
- **D8.15.**
  - The observation "showed none of the container's variables" was read in the fourth run, package 7002 (wine README L103), not in 7006.
  - "Only three FEX ones" comes from reading the code (D8.16).
- **D8.24.**
  - A new container still has GameNative's default `VKD3D_SHADER_MODEL=6_0`. ENHANCED.md L87 (step 5, 3 Dec) says to delete it after a shader error, at the cost of one of the three launches.
  - The 43 fps mark's ratio "comes from Legacy on a Dimensity phone, not from Enhanced or an Adreno 830" (FPS 04 L221). Link 7's break-even (L7.2) puts a 30 fps floor at about 58 fps uncapped.
  - So 43 is a stop mark, not a pass mark.
- **D13.3.** The source adds that the AYN Odin 3 "was at about 100 C once the scene loaded", and that it ran 43–48 fps for the first 40 s (translation-stack-13, L38). Under the project's heat rules both matter.
- **D13.52.** The SHA-256 count fails the job only when llvm-objdump can read the DLL. Otherwise it prints a warning and carries on (yml L309–317).

### 11. A local clock time next to a public run ID. Low (privacy).

In `kit/wine/README.md` L97, the first run's heading puts the phone's local time beside the Actions run ID. The run's public start time then narrows down the time zone (STATE, Privacy). Drop the clock time or the run ID there.

### 12. "Android 17" is still stated as current in notes the chain never links. Low.

- `prior-gtav.md` L137 (claim 64: "SM-F966U1 runs One UI 9 / Android 17 … current");
- `prior-gtav.md` L212 (claim 107, "under Android 17");
- `prior-gtav.md` L256 (item 19, "the owner's Android 17 phone");
- `gap-gtav-enhanced.md` L40 (claim 13).

`f7 doctor` read firmware F966U1UES5AYJ3: One UI 8.0, Android 16 (STATE).

**Fix:** mark each one corrected, and add rows to STALE-FIXED.md.

### 13. Patch 0009 also matches GameNative's stand-in. Low.

Patch 0009 compares only the last part of the path with its list (patch L69–73). So `.gamenative-rockstar\Launcher.exe` (gamenative README L78) gets the four TSO settings too. In Enhanced's first start on 7014, the stand-in will run with exact ordering, and the game it starts gets the preset back.

This is harmless by design. But S13.6 and D8.41 say "the launcher and its service"; they should say "any program named Launcher.exe, the stand-in included".

### 14. Two kit pages still point GTA V at other Wine builds. Low.

- `kit/manifests/gtav-legacy.json` L37 says "Wine proton-11.0-2-arm64ec-13 or newer (GameNative's defaults)". S13.1 says "in use: F7 Wine since 1 Dec 2026".
- `kit/wine/README.md` L37 tells the owner to choose "proton-11.0-2-arm64ec-7001", and only after that says 7014 is current.

### 15. Two citations of one source disagree. Low.

All three cite `SteamInstallScriptRegistry.kt` at the same commit:
- the gamenative README, L105, cites "lines 21–22, 86–103 and 107–111";
- D8.45 and FULL-STEAM.md L60 cite 126–139 as the third range.

One of them is wrong. That cannot be settled offline.

## Every data line

"Match" includes lines that have been replaced or withdrawn and are kept and marked correctly. D13.24 does not exist (finding 9).

| ID | Verdict | Note |
|---|---|---|
| D8.1 | Match | gamenative README; upstream report L88–89 |
| D8.2 | Match | gamenative README L78–95 |
| D8.3 | Minor drift | Three changes at once, not two (README L107); finding 10 |
| D8.4 | Match | README L107 |
| D8.5 | Match | README L111–113 |
| D8.6 | Match | wine README L97 |
| D8.7 | Match | Replaced by D8.15, kept |
| D8.8 | Match | Replaced by D8.17, kept |
| D8.9 | Match | wine README L117 |
| D8.10 | Match | steam-cdkey README. The label [other] for a run on the Chromebook is a stretch, but it is stated |
| D8.11 | Match | Withdrawn, kept |
| D8.12 | Minor drift | The #3217 clause lacks ENHANCED.md L14's correction; finding 5 |
| D8.13 | Match | Replaced by D8.27, kept |
| D8.14 | Match | FPS 04 section 8 |
| D8.15 | Minor drift | The variable observation is from 7002 (wine README L103); finding 10 |
| D8.16 | Match | wine README, row 0006; upstream report, item 1 |
| D8.17 | Match | wine README L113 |
| D8.18 | Match | wine README L117 |
| D8.19 | Match | wine README L107–109 |
| D8.20 | Match | As wine README L119 quotes Steam's app information |
| D8.21 | Match | Core as gamenative README L74 and L127 restate it; the poster's version numbers are not in the README |
| D8.22 | Match | gamenative README L123 |
| D8.23 | Match | Partly replaced by D15.4, marked; probe file |
| D8.24 | Minor drift | Shader-model step and the basis of the 43 fps mark are missing; finding 10 |
| D8.25 | Match | wine README L95, L123 |
| D8.26 | Not checkable offline | Rockstar's article and the owner's PDF of it are not stored. The steps match gamenative README L125's restatement; the date and the quote do not appear there |
| D8.27 | Minor drift | "Only mark" is too narrow: the adapter name (ENHANCED.md L55, D12.72); finding 6 |
| D8.28 | Match | FULL-STEAM L18–24 |
| D8.29 | Match | FULL-STEAM L25–27 |
| D8.30 | Match | FULL-STEAM L28–31 |
| D8.31 | Match | FULL-STEAM, status section |
| D8.32 | Match | FULL-STEAM, route A |
| D8.33 | Match | FULL-STEAM L41 |
| D8.34 | Match | FULL-STEAM L41; `steam-cfg` files |
| D8.35 | Match | FULL-STEAM L41; [lead] is right |
| D8.36 | Match | patch 0005 |
| D8.37 | Match | FULL-STEAM, storage paragraph |
| D8.38 | Match | gamenative README; GameNative's code cannot be read offline |
| D8.39 | Match | FULL-STEAM as of commit `3200cff`, L16; steam-cdkey README |
| D8.40 | Match | wine README L24 |
| D8.41 | Match | wine README rows 0009–0012; patch 0011 |
| D8.42 | Match | ENHANCED.md, "Afterwards: Legacy once more" |
| D8.43 | Match | wine README L109 |
| D8.44 | Match | patch 0005's comment |
| D8.45 | Not checkable offline | GameNative's code. FULL-STEAM L60 restates it; the line ranges are disputed (finding 15) |
| D8.46 | Match | patch 0004 |
| D8.47 | Match | `manifest.py`: `gamenative_override`, `merge_env`, `GAMENATIVE_DEFAULT_ENV`; `gtav-legacy.json` |
| D13.1 | Match | Wine 02 section 9; yml L18–20 |
| D13.2 | Match | Wine 02 section 9; Wine 03 |
| D13.3 | Minor drift | Leaves out "about 100 C" and the first 40 s (translation-stack-13); finding 10 |
| D13.4 | Match | Wine 03, package table |
| D13.5 | Match | Wine 03. D16.17 carries the in-app default being identical |
| D13.6 | Match | Wine 02 section 9 |
| D13.7 | Match | Wine 02 section 9 |
| D13.8 | Match | Wine 02 section 9, "A trap worth knowing" |
| D13.9 | Match | sources.md, 11.0-3 row |
| D13.10 | Match | Wine 02 section 9; Adreno 830 report L735 |
| D13.11 | Match | Wine README section 4; Wine 02 section 12 |
| D13.12 | Match | probe file, "System" |
| D13.13 | Match | Partly replaced by D13.46 and D13.47, marked |
| D13.14 | Match | Wine README section 4 |
| D13.15 | Match | Wine 01, Key Findings item 2. The FEX-2611.1 base is in its Details 3 (L97), not in Key Findings |
| D13.16 | Match | Vulkan 07 L78–79 |
| D13.17 | Match | Wine 02 |
| D13.18 | Match | Wine 02 |
| D13.19 | Match | Wine 02 |
| D13.20 | Match | Wine 02 |
| D13.21 | Match | Adreno 830 report L731 |
| D13.22 | Match | Wine 02 section 11; sources.md |
| D13.23 | Match | firmware 04 section 4.2 |
| D13.25 | Match | firmware 04 section 4.2; Wine 02 section 6 |
| D13.26 | Match | Wine 02 section 6 |
| D13.27 | Match | Wine 02 section 6 |
| D13.28 | Match | firmware 02 section 2.2 |
| D13.29 | Match | firmware 02 section 2.2 |
| D13.30 | Match | firmware 02 sections 2.1 and 2.8 |
| D13.31 | Match | firmware 02 section 2.8 |
| D13.32 | Match | `doctor.py` L42–43 and L177–184 |
| D13.33 | Match | Wine 02 section 3 |
| D13.34 | Match | Wine 03 |
| D13.35 | Match | GameNative 03 L59 |
| D13.36 | Match | Wine 03, "Where it was looked for" |
| D13.37 | Match | Wine 03 |
| D13.38 | Match | Wine 03 |
| D13.39 | Match | Wine 03 |
| D13.40 | Match | Wine 03 |
| D13.41 | Match | patch 0001 |
| D13.42 | Match | GameNative 03 L57, L111; gtav-enhanced-24 |
| D13.43 | Match | Partly replaced by D13.51, marked |
| D13.44 | Match | Replaced, marked |
| D13.45 | Match | Wine 01, Caveats, L198 |
| D13.46 | Match | Wine 02 section 12 |
| D13.47 | Match | Wine 02 section 12 |
| D13.48 | Match | Wine 02 section 12 |
| D13.49 | Not checkable offline | GameNative's code |
| D13.50 | Match | GameNative 01 L92. The run numbers cannot be checked offline |
| D13.51 | Not checkable offline | GameNative's code; GameNative 05 L20 restates it |
| D13.52 | Minor drift | The SHA-256 check only warns when objdump fails; finding 10 |
| D13.53 | Not checkable offline | GameNative's code |
| D13.54 | Match | Withdrawn, kept |
| D13.55 | Not checkable offline | #142's patch |
| D13.56 | Not checkable offline | proton-wine code |
| D13.57 | Match | translation-stack note, verbatim quotes |

## Logic and conclusions

I checked 59 lines: L8.1–L8.19, C8.1–C8.6, L13.1–L13.24 and C13.1–C13.10. All follow from their grounds except the three below. The replaced lines (L8.2, L8.6, C8.1) are kept and marked correctly.

| Line | Problem | Fix |
|---|---|---|
| C8.2 | "Holds" is stronger than its grounds: the Windows side is O13.8, marked [inferred] | Finding 8 |
| C8.4 | It leaves out the stand-in's record with Enhanced (finding 1), and it says the `dll.load` events show the order against "the first device", which no event logs (finding 7) | Add the risk to its status; reword the d3d12core clause |
| C13.8, with L13.14 | "Intermediate for play" does not say how play through Rockstar's launcher gets both a fast browser window and TSO for the game; TSO for every program timed the window out twice | Finding 4 |

## Preparedness: settings, builds, open items

I checked 13 S, 16 B and 13 O lines.

**O8.1, route C.**
- In the kit: `kit/gamenative/steam-cfg/` has both files. `disable` holds `BootStrapperInhibitAll=Disable`; `enable` holds `Enable` and `BootStrapperForceSelfUpdate=False`. S8.2 names the import path, and is honest that its labels are not yet seen on the phone.
- Missing (1): a way to copy `bootstrap_log.txt` and `content_log.txt` out (finding 2).
- Missing (2): a record of why the session ended. Both sessions of 2 Dec stopped mid-download with no stated cause (D8.28). The phantom-process limit is on (D17.31), and L13.22 names it as the one Android limit that can stop Wine. Running `f7 wine collect` right after the session keeps logcat lines that mention "gamenative" (winediag L34). That should include Android's kill notices for the app's processes [inferred].

**O8.2, route B.**
- In the kit: `refs/builds/gamenative-f7` (with SHA256SUMS) and `banana/scripts/sign_apk_v2.py`. B8.1's expected logcat lines match patch 0005's two log strings.
- Its pass signs read the same Steam logs as route C (finding 2).

**O8.3.**
- In the kit: `node cdkey.js` (S8.3) is ready.
- See Expert review, item 4: on the phone this step cannot test L8.13's "install or verify" lever.

**O13.1.**
- `f7 doctor` already reads the kernel and the page size (`doctor.py` L32–33). The owner's `doctor.json` of 2 Dec holds both, still unread (STATE, open item 1).
- It does not read `/dev/ntsync`: add `ls -l /dev/ntsync` to doctor's list.

**O13.2.**
- B13.1 has the version-code gap (finding 3).
- B13.4 is still an idea: the workflow's package check (yml L292–317) looks for F7 strings only, and nothing checks for `WINE_SEMAPHORE_RECYCLE`.

**O13.3.**
- There is no A/B arm for #142 in `gtav-legacy.json` (its tests are sync, fast-yield, fex-cache, cores, dxvk, power-control and cap).
- By L8.19, an `env` arm would also replace the container's typed variables. This A/B therefore has to be run by hand, and O13.3 should say so.

**O13.4–O13.10.** Each states its expectation before the run, and nothing it needs is missing from the kit. For B13.5's authorship, see Expert review, item 3.

**S lines.**
- S13.2 ("not available on 7014") is right (D13.4).
- S13.6 should name the stand-in (finding 13).
- S13.7–S13.9 match their grounds.

**B lines.**
- The states of B8.1–B8.4 match the kit.
- B13.3 and B13.4 are ideas, and the workflow fits that: patches are not gated on `git apply`, and there is no #142 check.
- B13.12 fits `kit/watch/projects.json` (no Wine, Valve Proton or vkd3d-proton entry) and `watch.py` L44–46, which reads releases only.

## Coverage: what the sources hold that the chain lacks

1. **The stand-in's record with Enhanced** (gap-gtav-enhanced, claims 08, 09, 11 and 12): finding 1.
2. **No Enhanced manifest.** `prior-gtav.md` claim 110 (L215) said it on 2 Dec; no line carries it (finding 2).
3. **Another Steam copy refused by Rockstar.** The author of the one controlled GTA V test could not get Rockstar to activate a Steam copy, and measured an Epic copy instead (link 1's D1.15; `prior-gtav.md` claim 112, L217).
   - Link 8 does not cite this under C8.3. It is a second Steam copy blocked at activation, which supports L8.4.
   - The kit's manifest already takes an Epic or Rockstar copy (`gtav-legacy.json`, launch note). C8.3 does not list that route; it needs a second licence unless the owner already has one.
4. **GameNative's own Rockstar work** (`gtav-gamenative-state.md`, claim 33, L61): title-activation PRs #2099 and #2126; a tracker search found no issue about "Activation Required" (L220). Issue B of `upstream-report-gta5-activation.md` would be stronger if it named #2099's activation step; B8.3 does not mention it.
5. **The FEX wiki's only Enhanced test entry**, "Crashes before the launcher" (`gtav-measurements.md` claim 35, L60; `gtav-gamenative-state.md` claim 34). It was on an AmpereOne with a Radeon RX 9070, before #3217. It is not carried; it is [other], so low.
6. **Patch 0005 and Windows.** `upstream-report-gta5-activation.md` L50 says the working build "reports image names with an upper-case drive letter, as Windows does (patch `0005`)". No line weighs 0005's server change as an upstream fix (Expert review, item 2).
7. **An answered question still open.** `gtav-gamenative-state.md` open question 8 (L236), whether Enhanced needs a shader model above 6_0, is answered by L15.19 and ENHANCED.md L87, but the note is not marked.
8. **Stale "Android 17" statements** in `prior-gtav.md` and `gap-gtav-enhanced.md`: finding 12.

## Expert review

**Depth: 4.**
- Link 8 follows the launcher's four faults run by run and keeps presence apart from need: L8.8, L8.9 and C8.5 say 0006 and 0008 "sit in the working build without being shown to be needed". D8.43 corrects an earlier reading of the trace.
- Link 13 settles the 433 search by content, not by keyword: D13.37 covers all 773 open merge requests, and D13.38 covers Valve's three branches. That is unusually deep.
- Not 5: the Enhanced start path below the graphics layer, meaning the stand-in and the launcher's preset, is shallow (findings 1 and 4).

**Accuracy: 4.**
- No mismatch in 103 data lines, and every overturned line is kept and marked, D13.24 aside.
- Not 5:
  - D8.12 is stale against its own source;
  - C8.2 claims slightly more than its grounds;
  - 7 lines drift.

**Extensiveness: 3.**
- Link 13 is wide: base commits, packages, FEX, kernel, sandbox, upstream, Valve's Proton, the anti-cheat mode.
- Link 8 is wide on Legacy, but it misses the four sources that bear most on its next step:
  - the stand-in's record with Enhanced;
  - the launcher fallback's preset;
  - the missing Enhanced manifest;
  - the Epic precedent.

**Thoroughness: 4.**
- Every line has a source cell. Corrections were carried into STATE and the kit pages, and open items state their expectations before the run.
- Not 5:
  - D13.24's deletion against the chain's own rule;
  - D8.12 left unmarked after ENHANCED.md was corrected;
  - stale names (7001, `-13`) left in two kit pages and the diagnostics.

**What an expert would add:**
1. **The launcher's need for TSO is better grounded than L8.9 says.** The arms that failed, `FEX_X87REDUCEDPRECISION=0` and `FEX_MULTIBLOCK=0` (wine README L115), also slow the launcher. They failed where the four TSO settings worked. That argues against, though it does not rule out, a "slower launcher gives the service time" explanation, and supports a memory-ordering race. Say so in L8.9.
2. **Patch 0005's server half may itself be upstream material.** As far as I know, Windows builds the Win32 image name from the NT path, so the drive letter comes back upper case whatever the creator typed. The rest of the path keeps the creator's case, and 0005 does exactly that. The repository says so too ("as Windows does", upstream report L50). I am moderately confident; a conformance test on WineHQ's machines would settle it. It would pair with 0001: 0001 fixes the native-path conversion, and 0005 fixes the Win32 name the service compared. B13.5–B13.7 consider only 0001 and !11829.
3. **B13.5 does not cover authorship.** The patch's author line is the assistant's no-reply address. Sending it needs a WineHQ GitLab account (O13.9 already lists "a WineHQ login"). As far as I know, Wine expects patches under the submitter's real name, which pulls against B13.5's "no personal details". Before sending, check WineHQ's current contribution rules, including any on machine-written code. This cannot be checked offline.
4. **Routes C and B are not a clean install by Valve's client.** GameNative writes Steam's "already run" marks for the redistributable steps of the game's own install scripts, `rockstar-games-launcher` included (gamenative README L105; D8.45). Suppose the condition in Rockstar's article, a game installed in the client (D8.26), depends on the client running those steps. Then the phone cannot test L8.13's lever, and that is one more reason for C8.3's "on a computer". In O8.3, record any install-script lines in `content_log.txt`.
5. **Enhanced's `Fail` works as a control.** Steam answered `Fail` for 3240220 too (D8.10), and Enhanced has no CD-key entry (D8.20). That supports reading `Fail` for Legacy as "no key", rather than as a refusal of the kit's sign-in (L8.16's worry). It is a point for L8.4 that the chain does not make.
6. **#142's one figure was taken hot.** The device was "at about 100 C once the scene loaded" (the source does not name the sensor), and the rate fell from 43–48 fps in the first 40 s to 40–44 fps afterwards, so heat may shape both arms. Under the project's rule that a hot run is void, that figure is weaker evidence than D13.3's "+35 %" suggests. L13.19 already declines to carry it over to GTA V; D13.3 should carry the caveat.

## Fix queue

| Where | Change | Evidence |
|---|---|---|
| chain/08 (new D8.48), C8.4, O9.4 | Add the stand-in's record with Enhanced; carry the risk | gap-gtav-enhanced L14–15, L35–38 |
| ENHANCED.md, "What to send" | Add a row for "Please run GTA using Rockstar Games Launcher" pointing to L90; add Steam's `gameprocess_log.txt` and how to copy it out | gap-gtav-enhanced L36; L94 |
| Order of runs (STATE item 3, O9.4) | Run O9.10, the launcher on 7014, before the Enhanced download | Finding 1 |
| kit/manifests | Add an Enhanced (3240220) manifest from ENHANCED.md step 4 | prior-gtav L215 |
| kit/f7kit/winediag.py | Pattern for `GTA5_Enhanced.exe` and `PlayGTAV.exe`; findings for `dll.load`, `msgbox.show`, `fex_tso`, code screen, `Update Required`, CDN token; next step names the build in use | L262, L342 |
| chain/13 B13.1; Wine 02 L196 | Name a new `version_code` (for example 7015) and `publish_release`; record it in S13.1 | yml L21–23, L324 |
| chain/13 C13.8; ENHANCED.md L90 | Add an open item: the launcher under Intermediate against Performance plus `GTA5_Enhanced.exe:tso`; say which preset the fallback uses | wine README L113, L115; ENHANCED.md L23 |
| chain/08 D8.12 | Mark "Partly replaced by D15.37–D15.39 (C15.4)" | ENHANCED.md L14 |
| chain/08 D8.27, L8.14; STATE Enhanced row | Cite the adapter name as V30's (D12.72, D12.56) | ENHANCED.md L55; D12.72 |
| chain/08 C8.4 | Word the d3d12core clause as ENHANCED.md's table does | patch 0011 L82–84; ENHANCED.md L98 |
| chain/08 C8.2 | Status: Holds for Wine's side; Windows' side is O13.8 | O13.8 |
| chain/13 D13.24 | Restore as Withdrawn, with the old text | commit `afa8e3d`; chain/README, "Keeping it true" |
| chain/08 D8.3, D8.15, D8.24 | Three changes in the second run; 7002 for the variables; step 5's shader-model fallback and the basis of the 43 fps mark | gamenative README L107; wine README L103; ENHANCED.md L87; FPS 04 L221; L7.2 |
| chain/13 D13.3, D13.52 | Add "about 100 C" and the first 40 s; the SHA-256 check only warns when objdump fails | translation-stack L38; yml L309–317 |
| chain/13 S13.6; chain/08 D8.41 | Say that 0009 matches any `Launcher.exe`, the stand-in included | patch 0009 L69–73; gamenative README L78 |
| chain/08 L8.9 | Add that the x87 and Multiblock arms also slow the launcher and still failed | wine README L115 |
| chain/13 O13.1; kit/f7kit/doctor.py | Add `ls -l /dev/ntsync` to doctor; point O13.1 to the 2 Dec `doctor.json` | `doctor.py` L32–33 |
| chain/13 O13.3 | Say the #142 A/B is run by hand (no manifest arm; L8.19) | `gtav-legacy.json` `ab_tests` |
| kit/wine/README.md L97 | Drop the local clock time or the run ID | STATE, Privacy |
| kit/wine/README.md L37; `gtav-legacy.json` L37 | Name 7014 and F7 Wine, not 7001 or `-13` | S13.1 |
| kit/gamenative/README.md L105 or D8.45 | Settle the line numbers (107–111 or 126–139) | FULL-STEAM L60 |
| prior-gtav.md L137, L212, L256; gap-gtav-enhanced L40 | Mark Android 16; add STALE-FIXED rows | STATE, "Read by f7 doctor" |
| gtav-gamenative-state.md L236 | Mark open question 8 answered | L15.19; ENHANCED.md L87 |

## Outside my scope

- `chain/01-routes.md` L103 calls the FEX wiki's "Unplayable" out of date on the strength of D8.12's stale #3217 clause; it should rest on C15.4.
- `chain/09-next-data.md` O9.4 needs the stand-in risk (finding 1) and the launcher fallback's preset (finding 4) in its expectation.
- `chain/15-vkd3d-proton.md` C15.6 repeats the "before its first device" wording; check it against patch 0011's events (finding 7).
