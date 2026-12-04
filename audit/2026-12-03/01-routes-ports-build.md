# Audit 01: Routes, recompiled ports, what to build (links 1, 2, 4)

Audited on 3 December 2026 without changing anything else in the repository. I checked each line against the sources it cites (`python3 kit/f7.py chain read ID`), against the kit and against the workflows. Paths are relative to the repository root.

**Result.** I checked 103 data lines. 98 match their sources and 2 drift slightly (D1.18, D2.10). None is wrong or unsupported. 3 cite only upstream code or web pages, so I could not check them here (D1.28, D2.33, D2.34). Two more lines match their source but are out of date against newer evidence (D4.2, D4.29, both about Banana Native's signing key).

Of the 79 logic and conclusion lines, 8 have a problem; none overturns a standing decision.

The most important gap: the NFL Street route (C1.3) and GTA V's fallback (C1.10) both need a PC, and the chain never records one. The repository's own tools point to a Chromebook only, and Legacy's activation fault may follow the account to a PC anyway.

Ratings: depth 4/5, accuracy 4/5, extensiveness 3/5, thoroughness 4/5.

## Findings, most important first

### 1. Two routes rest on a PC that no line records

**Where:** C1.3, C1.10, L1.17, L1.18; also O9.9 and O19.4.

**What:**
- NFL Street needs a PC to patch your disc with Reborn's launcher (C1.3; O9.9 says "Needs: a PC").
- GTA V's fallback, and Reborn's online play, need a PC to stream from (C1.10, L1.18).
- The only computer on record is a Chromebook:
  - STATE, "The phone": the owner "uses a Chromebook (ChromeOS Linux) with wireless adb".
  - C4.6: "The shell today is the f7 command line on the Chromebook".
- Two more signs that there is no Windows PC [inferred]:
  - Rockstar Support's CD-key steps are being followed with Valve's Steam client run inside GameNative on the phone (STATE, GTA V Legacy row and open item 7), not on a PC.
  - The kit tests its CD-key tool on "the Node.js that ChromeOS Linux (Debian) installs" (`.github/workflows/kit-tests.yml`).
- The kit still adds a stream path to every plan as "always available with a PC" (`kit/f7kit/routes.py`, line 165).

**Fix:**
- Add a data line saying which computers you have: a Windows PC, a Chromebook (x86-64 or ARM), a console.
- Until then, mark C1.3 and C1.10 "needs a PC: none recorded".
- Lead [lead]: Reborn lists 64-bit Linux among its platforms (D1.16). If the Chromebook is x86-64, its launcher might patch the disc image inside the Chromebook's Linux. A borrowed PC also works, once, for the patch step.

**Severity:** high. It decides whether NFL Street can start at all.

### 2. Streaming from a PC does not get past Legacy's activation

**Where:** C1.10, L1.17.

**What:**
- C1.10 ("full settings and GTA Online") reads "Holds".
- But the one Windows report in the chain kept the same "Activation Required" message on a Windows 11 PC until the Steam CD key was redeemed (D8.21, L8.10).
- Your copy has no CD key (C8.3).

**Fix:** set C1.10's status to "holds for Enhanced, which has no CD-key step (C8.4); for Legacy only once a key exists (C8.3)". The GTA V manifest's stream path already names Enhanced (M1.5).

**Severity:** medium.

### 3. Missing: Xbox Cloud Gaming of the console GTA V

**Where:** coverage of link 1.

**What:**
- Report 03 calls it "the only route that includes GTA Online on a phone" (`research/03-running-recompiled-ports-and-open-questions.md`, line 27). Its line 385 adds that it needs an Xbox licence and cloud playtime, and that it is unconfirmed on a phone.
- Report 01, section 7 lists it with the same caveat.
- Report 08 says the opposite: a PC stream is "the only way to play GTA Online" (`research/08-claude-build-plan-fold7-runtime-layer.md`, line 175).
- The chain has only M1.4's pointer to report 01's table; C1.10 names a PC stream only.
- It is the one route in the reports that needs no PC (finding 1).

**Fix:** add a data line in link 1 and add the route to C1.10. Mark it unconfirmed on a phone, and to be re-checked before paying, because the catalogue changes. Anything after mid-2026 is beyond what I can check.

**Severity:** medium.

### 4. Missing: Android developer verification

**Where:** no link and not in STATE.

**What:**
- Report 11, section 10 (line 240) says that Android developer verification for sideloaded apps began on 30 Sep 2026 in four countries, "with nothing changing for US users yet and global expansion planned for 2027". It adds: "ADB installs remain exempt from the waiting period".
- The thin-shell architecture (C4.1) rests on sideloaded apps.
- Every F7 APK is signed with your own key (D4.23).

**Fix:**
- Add a data line in link 4 (or link 10) and one line in STATE: install F7 builds over adb from the Chromebook, as you already do, and re-read Google's rules before the 2027 roll-out.
- I can confirm Google's plan only as it was announced in 2025. The 2026 dates, and exactly what adb is exempt from, are beyond what I can check.

**Severity:** medium.

### 5. The public-repository rules have no automatic check

**Where:** C1.11, C2.8.

**What:**
- Both read "Holds; a ground rule".
- `.gitignore` lists only the kit's logs and bundles, its `nfl-dolphin/` output, Python caches and Node modules.
- No test or workflow looks for game files or personal details (`kit/tests/`, `.github/workflows/kit-tests.yml`).
- Report 06, section 8 asked for game-file patterns in `.gitignore` and "a pre-commit check".
- STATE's housekeeping records a history rewrite on 2 Dec, to take a dump file name, a signer fingerprint and a time zone out of a log.

**Fix:**
- Add to `.gitignore`:
  - disc, cartridge and Switch file patterns;
  - key files;
  - `*.apk` and `*.so` outside the patch folders.
- Add a kit-tests step that fails on those patterns and on files over a few MB.
- Until then, set the status to "holds; enforced by review only".

**Severity:** medium.

### 6. The release watcher is only partly built

**Where:** L4.8; also C2.3, B4.10, B4.18.

**What:**
- L4.8 counts "the watcher and classifier (08 B13)" as built.
- Report 08's B13 lists these feeds: "GameNative, GameNative/proton-wine, FEX tags, Banners-Turnip, Banana Forgejo, Triforce, Dolphin, nflstreetreborn.com blog". It also asks to "Pin by SHA-256; alert on signing-key changes" (`research/08-…`, line 159).
- `kit/watch/projects.json` holds 29 projects, none of them Triforce, Dolphin or Reborn.
- `kit/f7kit/watch.py` (lines 41–46) reads only GitHub and Forgejo release lists, so as it stands it cannot read Dolphin's tags or Reborn's blog.
- So nothing fires when the reopen conditions of B4.10 (an Android port of Triforce) or B4.18 (Reborn publishes its source) come true. Nothing tells you when Dolphin 2609b or newer, which C1.3 needs, is out.

**Fix:**
- Change L4.8 to "built in part".
- Add Dolphin through a tag check (as B10.10 plans for Wine) and a feed for Reborn, or record that you check them by hand.

**Severity:** medium.

### 7. The kit does not rank routes in the ladder's order

**Where:** C2.1, C2.3, L2.13, against `kit/f7kit/routes.py`.

**What:**
- C2.1's ladder runs: native app, self-built Windows ARM64, Windows x64 under FEX, then Linux and streaming.
- The kit sorts by readiness: "Ready on-device paths first, then experimental ones, then streaming (it needs a PC running), then paths that need a build" (lines 167–171).
- So the kit ranks a self-built ARM64 build below a ready x64 build, and below streaming.
- That order fits L2.14's own reasoning, but C2.3 says "Holds; built as kit/" without saying so.

**Fix:** say in C2.1 that the ladder is the order by expected quality, while the kit's plan puts what is ready first.

**Severity:** low.

### 8. Banana Native's key did not change on 30 Nov

**Where:** D4.2, D4.29.

**What:**
- Both lines say the key changed on 30 Nov, after report 11 and design study 04.
- The newer reading:
  - v0.3.54 of 28 Nov is the "last build with the current signing key" (`research/13-banana-native/01-identity-and-history.md`, line 45).
  - The new team's first release brings the new key "at least two weeks after" 28 Nov, so not before about 12 Dec, and the hand-over notes recommend a new package name (FPS note `ocarina-banana-state.md`, banana-state-05; D18.3).
- 30 Nov was the hand-over itself.
- D4.29's label cell also ends in a stray "the study's" (`chain/04-what-to-build.md`, line 45).

**Fix:** reword both lines and remove the stray words.

**Severity:** low.

### 9. The pinned updater's test is aimed at the wrong case, and could publish a personal detail

**Where:** B4.2.

**What:**
- Android already refuses an update of the same package signed with another key.
- So a pinned certificate adds value against look-alike mirrors (banana-state-03 names two) and against a release under a new package name (banana-state-05), not against a key change in the same package.
- "Each manifest pins its engine's signing-certificate" would put the F7 builds' certificate, which is your own key, into a public file. CLAUDE.md lists signer hashes as personal details.

**Fix:**
- Pin only the official engines' certificates in the manifests, and keep the F7 pin on the Chromebook.
- Make the test "a look-alike or new-package release is flagged".

**Severity:** low.

### 10. L1.4 says more than its grounds

**Where:** L1.4.

**What:**
- L1.4 says a static recompiler "would not beat FEX", and that the caches "already give most of the 'ahead of time' gain".
- Its own ground, D1.22, quotes report 02's comparison: the ceiling is "Theoretically higher, practically unknown", and caches give most of the gain "for stutter and start-up" only.
- C1.4 still follows from the rest: years of work, it still needs Wine, and it carries legal risk.

**Fix:** reword L1.4 in D1.22's terms.

**Severity:** low.

### 11. Not every 128-bit AVX instruction becomes one NEON instruction

**Where:** D2.9, and L2.1, which rests on it.

**What:**
- The line says "A 128-bit AVX instruction maps to one NEON instruction", as report 04 does (line 34).
- Report 04 also lists the known weak spots (line 78): `movemask`, `blendv`, `shuffle_epi8` with odd masks and `dp_ps`. Each of these takes several NEON instructions.
- Every VEX.128 instruction must also zero the upper half of its register.
- The conclusion stands: the cost is small for SSE-level ports (C2.2).

**Fix:** write "most map to one NEON instruction".

**Severity:** low.

### 12. A qualified legal statement made absolute

**Where:** D1.18.

**What:** the line says a "bring your own files" disclaimer "does not shield the developer". The source says such disclaimers "do not automatically shield developers from secondary copyright liability" (`research/01-…`, line 141).

**Fix:** quote the source.

**Severity:** low.

### 13. A measurement that points the other way is left out

**Where:** D2.10.

**What:** the line gives "the only measured AVX costs". Report 04's table (lines 58–63) also lists Stockfish issue #5707, where an AVX2 build ran faster than the SSE2 build under Rosetta 2.

**Fix:** add it.

**Severity:** low.

### 14. The Samsung SDK declaration does matter for the F7 APK

**Where:** link 4, "Changed by later links".

**What:**
- The bullet says D4.13's library declaration "matters at most for the Play build".
- The F7 workflow builds exactly that flavour, the modern one (target SDK 36): `assembleModernRelease` in `.github/workflows/gamenative-f7.yml`, lines 112–118 (D16.8, D16.31).
- So patch 0002 takes effect in the F7 APK. It does nothing only in the official legacy APK you run.

**Fix:** say so.

**Severity:** low.

### 15. An experiment with no game of yours, no open item and no tool

**Where:** C2.9 (experiment E-A4).

**What:**
- E-A4 measures Zelda 64: Recompiled and Unleashed Recompiled (D2.26). Neither is on your list.
- It needs a scripted 120-second route and sampling of the most-run code blocks. Nothing in `kit/f7kit/` does either.

**Fix:** mark it "not planned", or point it at your N64 Ocarina: Ship of Harkinian against OoT: Recompiled on rung 3. The two use different engines, so that gives a choice of route, not a clean test of what translation costs.

**Severity:** low.

### 16. [F7] used for other people's phones

**Where:** D1.8, D1.11.

**What:** chain/README.md allows [F7] for another person's Fold 7 when the line says whose. This audit's rule keeps [F7] for your phone only. Both lines say whose phone it was.

**Fix:** pick one rule. If it is the stricter one, relabel these two lines, and also D11.32, which is outside this audit.

**Severity:** low.

## Every data line

| ID | Verdict | Note |
|---|---|---|
| D1.1 | Match | STATE; 01 §6 |
| D1.2 | Match | — |
| D1.3 | Match | GTA VI facts are after mid-2026: checked only against the repository |
| D1.4 | Match | BattlEye arrived on PC in Sep 2024, as I also know |
| D1.5 | Match | the guide is [lead], as labelled |
| D1.6 | Match | — |
| D1.7 | Match | — |
| D1.8 | Match | [F7] for other owners (finding 16); the Enhanced figures are in D7.13, not here |
| D1.9 | Match | report 08 line 130 still says "3 of 12" (out of date) |
| D1.10 | Match | report parts; the web parts cannot be checked offline |
| D1.11 | Match | agrees with FPS 02 §1.2 row by row; [F7] for reviewers' phones |
| D1.12 | Match | — |
| D1.13 | Match | replaced; the text it replaced matches its sources |
| D1.14 | Match | the release-note parts are online |
| D1.15 | Match | — |
| D1.16 | Match | — |
| D1.17 | Match | — |
| D1.18 | Minor drift | 01 line 141: "do not automatically shield developers from secondary copyright liability" |
| D1.19 | Match | — |
| D1.20 | Match | — |
| D1.21 | Match | [F7], correctly your phone |
| D1.22 | Match | — |
| D1.23 | Match | — |
| D1.24 | Match | Adreno 830 report §3.2 |
| D1.25 | Match | Adreno 830 report §3.2 |
| D1.26 | Match | — |
| D1.27 | Match | — |
| D1.28 | Not checkable offline | GameNative's code; consistent with the STALE-FIXED rows on gn-8 |
| D2.1 | Match | — |
| D2.2 | Match | — |
| D2.3 | Match | — |
| D2.4 | Match | — |
| D2.5 | Match | — |
| D2.6 | Match | the tvOS detail is only on the web |
| D2.7 | Match | — |
| D2.8 | Match | — |
| D2.9 | Match | true to its source, but too broad (finding 11); the probe's lines 6–11 confirm what FEX presents |
| D2.10 | Minor drift | 04's table also has Stockfish #5707: "AVX2 build faster than the SSE2 build" |
| D2.11 | Match | — |
| D2.12 | Match | — |
| D2.13 | Match | — |
| D2.14 | Match | — |
| D2.15 | Match | — |
| D2.16 | Match | — |
| D2.17 | Match | — |
| D2.18 | Match | — |
| D2.19 | Match | replaced by D10.18; the text it replaced matches |
| D2.20 | Match | partly replaced, as recorded |
| D2.21 | Match | — |
| D2.22 | Match | partly replaced by D15.43, as recorded |
| D2.23 | Match | — |
| D2.24 | Match | firmware 01 §1.12 |
| D2.25 | Match | — |
| D2.26 | Match | — |
| D2.27 | Match | — |
| D2.28 | Match | `kit/f7kit/manifest.py` is at manifest@2 |
| D2.29 | Match | — |
| D2.30 | Match | — |
| D2.31 | Match | the A830 evidence is not one of RT64's required features (expert review) |
| D2.32 | Match | partly replaced, as recorded |
| D2.33 | Not checkable offline | upstream CI |
| D2.34 | Not checkable offline | release archives |
| D4.1 | Match | 11 §4 |
| D4.2 | Match | out of date: the key changes with the next release (finding 8) |
| D4.3 | Match | — |
| D4.4 | Match | agrees with FPS 02 §3.1 (62 %; 492 of 818 MHz, Galaxy Tab S8 Ultra) |
| D4.5 | Match | — |
| D4.6 | Match | the git part is online |
| D4.7 | Match | — |
| D4.8 | Match | — |
| D4.9 | Match | — |
| D4.10 | Match | — |
| D4.11 | Match | — |
| D4.12 | Match | replaced by D4.23 |
| D4.13 | Match | FPS 08 gamenative-state-18; GameNative 01 line 34 |
| D4.14 | Match | the web parts are online |
| D4.15 | Match | — |
| D4.16 | Match | — |
| D4.17 | Match | — |
| D4.18 | Match | `f7-proton-wine.yml` is the only workflow that makes a `.wcp` |
| D4.19 | Match | — |
| D4.20 | Match | — |
| D4.21 | Match | — |
| D4.22 | Match | — |
| D4.23 | Match | design study 06 §1; banana/README.md |
| D4.24 | Match | partly replaced by D18.50 |
| D4.25 | Match | — |
| D4.26 | Match | — |
| D4.27 | Match | the broadcast wording is technically loose (expert review) |
| D4.28 | Match | — |
| D4.29 | Match | out of date "key change of 30 Nov"; stray words in the label cell |
| D4.30 | Match | — |
| D4.31 | Match | patch 0010's context shows env-<title ID>.txt is read after the `[adv]` notes |
| D4.32 | Match | — |
| D4.33 | Match | — |
| D4.34 | Match | — |
| D4.35 | Match | — |
| D4.36 | Match | — |
| D4.37 | Match | — |
| D4.38 | Match | — |
| D4.39 | Match | Turnip 03 §1 and §4; Adreno 830 report §10.6 |
| D4.40 | Match | — |
| D4.41 | Match | — |

## Logic and conclusions

I checked 79 lines: L1.1–L1.19, C1.1–C1.11, L2.1–L2.16, C2.1–C2.9, L4.1–L4.15 and C4.1–C4.9. I also read S4.1, B4.1–B4.22 and the ten map lines, and `f7 chain check` passes.

Every replaced line is marked. No standing line rests on a replaced one without saying so, and I found no circular grounds.

Eight lines have problems:

- **L1.4** says more than its grounds (finding 10).
- **L1.17 and C1.10** rest on a PC that is never recorded, and ignore Legacy's activation fault (findings 1 and 2). "Holds" is stronger than the grounds.
- **C1.3** (and L1.14, L1.18) needs a PC that is never recorded. Link 4 itself knows the computer is a Chromebook (C4.6), so links 1 and 4 disagree.
- **C2.1, C2.3 and L2.13** describe a ladder the kit does not follow as written (finding 7).
- **L2.15** says "each game's manifest sets it up". The manifests hold the in-app steps as text for you to follow ("Run it with the template's settings", `kit/README.md`), and a kit launch applies only one-launch overrides. Write "holds the set-up".
- **L4.8**: "built" is too strong for the watcher (finding 6).
- **L4.15** rests partly on O9.6's expectation, which is a prediction, not data. The expectation is sound: `dumpsys gfxinfo framestats` counts only frames drawn by Android's own UI renderer, not a game's Vulkan surface. Mark that part [inferred].
- **C2.9** should read "not planned" (finding 15).

## Preparedness: settings, builds, open items

None of links 1, 2 and 4 has open items of its own. Their conclusions and builds lean on open items in other links:

| Open item | Lines that lean on it |
|---|---|
| O9.9, O19.4 | C1.3 |
| O19.7 | C2.7 |
| O18.7 | B4.1, B4.4 |
| O13.6 | C4.9 |
| O9.2 | B4.1, B4.3, B4.5 |

Each of those gives a method you can follow, an expectation with its reason, and what the result decides.

Gaps:

**C1.10 (stream from a PC)** has no open item, prediction or method. Two manifests carry a stream path (`gtav-legacy.json` and `nfl-street-reborn.json`, rank 5, Moonlight). Nothing records a PC, and `f7 bench` has never been pointed at Moonlight. Add an open item with three questions:
- Is there a PC?
- Does Enhanced start there?
- What delay does the stream add on your Wi-Fi?

**C1.3 (NFL Street):**
- The kit is ready: `f7 nfl prepare` checks the game ID GN7E69 and writes `GameSettings/GN7E69.ini`, and `f7 nfl push` copies the files. The manifest has a 60 fps target and two A/B tests, resolution and driver.
- Missing: whether you have a PC for the patch step, and any watch for Dolphin 2609b or newer and for Reborn's news (finding 6).

**C2.9 (E-A4):** no open item and no tools. It needs a scripted route and sampling of the most-run code blocks (finding 15).

**B4.2 and STATE's open item 9** (Banana Native's new key, no earlier than about 12 Dec, by the hand-over notes):
- The watch will see the new team's release on Forgejo, but it records no file hash or certificate.
- `banana/pins.env` pins the SHA-256 of one official APK.
- So checking a new release before installing it is up to you. Use the project's own home, which the Ocarina manifest names, and treat a new package name as expected.

**S4.1 (Banana Native F7's switch files):**
- The menu paths agree with report 12/03 §1 (the game's page › Performance › Advanced › Extra environment) and with STATE's naming.
- The settings are untested, and no kit command writes `env.txt`. The study's "cleanest channel" has no tool yet.

**C1.9's rank 4:** the `fex-cache` A/B in `gtav-legacy.json` carries an honest "no basis for a gain or a loss" note. It is ready to run once GTA V runs.

**C1.11 and C2.8:** nothing checks these rules automatically (finding 5).

## Coverage: what the sources hold that the chain lacks

- **Xbox Cloud Gaming of the console GTA V:** reports 01 §7 and 03 (lines 27 and 385). See finding 3.
- **Android developer verification:** report 11, line 240. See finding 4.
- **Which computers you have:** recorded nowhere. See finding 1.
- **GameNative 1.4.2's "Enable Anti-Cheat" does not open GTA Online.** "Rockstar's BattlEye does not allow Proton; … Story mode keeps using `-nobattleye`" (`research/gamenative/05-anti-cheat-mode.md`, line 44). 1.4.2 is on your list (STATE, item 12), so L1.1 ("story mode only") should cite this.
- **A browser version of OoT: Recompiled** on WebGPU (report 05 §4f). The report calls it "a zero-install day-one path worth testing", but also "unverified, AI-written and unendorsed".
  - It is not on link 2's ladder.
  - D11.32 records a WebGPU compute fault on another owner's Fold 7 with One UI 9's driver.
  - If you try it, treat the page as untrusted, and try it only on today's driver.
- **Report 05's test rules** (§7) are missing from link 2. A route is "viable" if its median 99th-percentile frame time is at most 1.5 times the APK route's. The Windows ARM64 lane is "worth investing in" if it comes within 15 % of the APK while FEX is more than 30 % slower.
  - These are the rules that would test C2.1's order.
  - Its "10 minutes cool-down" is out of date: the start check replaced it (C5.7).
- **The only measured frame rate of a native recompiled port on an Adreno 830:** the Wind Waker HD recompile ran at about 59 fps on a Galaxy S25 Ultra [8E] (report 04 §3). D2.12 covers only ports run through translation.
- **Enhanced on other owners' Fold 7s:** 57 sessions, 56 % "playable" (GameNative's telemetry, report 01 §4). D7.13 has the sessions and medians but not that share. D1.8 has no Enhanced figures at all, although Enhanced goes first (C8.4).
- **Two more devices in report 01's table, also missing from D1.8:**
  - Galaxy S25 Edge: 90 % playable, median 46 fps;
  - HONOR Magic V5, another book-style foldable on the same chip: 83 %, median 31 fps.
- **Report 08, line 130** still says "3 of 12 runs". D1.9's re-read of the source says 3 of 11 (AYN Thor), and FPS 04 line 86 agrees. The line has no correction mark and no STALE-FIXED row.
- **Report 01, line 228** writes "Steel Nomad Lite". The test is Steel Nomad Light.
- **Reports 09 and 10** reach the chain only through report 11 and the Turnip research (D4.3, D4.39). That is correct. Report 10's unchecked "40–55 FPS uncooled" for GTA V rightly stays out.

## Expert review

### (a) Claims that are wrong, loose or out of date

1. **D2.9 and L2.1, the NEON mapping** (finding 11). Confidence: high.
2. **D4.27, broadcasts.** The line says "a broadcast would work only between apps signed with one key". In fact any two apps can exchange explicit broadcasts: a signature-level permission is what limits them to apps signed with one key. Today the "shell" is a command line on the Chromebook, not an app, so only the file pulled over adb applies.
   - That file must sit in the app's external folder (`Android/data/<package>/files/`). adb can pull from there, but not from the internal `files/` folder unless the build is debuggable.
   - Confidence: high.
3. **D4.29 and B4.2, certificate pins.** A pin does not add what the line claims (finding 9). Confidence: high, on Android's own install rules.
4. **L1.4, a recompiler's ceiling** (finding 10). Confidence: high.
5. **C1.10, Legacy streamed from a PC** (finding 2). Confidence: medium. It rests on one report (D8.21).
6. **D2.31, RT64's requirements.** Report 05's "Adreno 830 status" cell for RT64 shows `descriptorBindingSampledImageUpdateAfterBind`. That is not one of the features RT64 requires: runtime descriptor arrays, partially bound and variable-count bindings, and scalar block layout.
   - Drivers of this class most likely have all four [inferred; medium-high confidence], but the cited evidence does not show it.
   - The Vulkan Hardware Capability Viewer report in STATE's open item 1 would settle it for the phone's own driver.
7. **L2.16, Vulkan for OoT: Recompiled** (report 05's open question 1). Ports built on Zelda 64: Recompiled's runtime offer a graphics API setting (Auto, D3D12 or Vulkan) in their graphics settings file.
   - If OoT: Recompiled kept that setting, rung 3 could run RT64 on Vulkan through winevulkan and skip VKD3D-Proton entirely.
   - Confidence: medium. I cannot check OoT: Recompiled's own build: its public repository holds one commit (D2.29).
8. **Events after mid-2026** are beyond what I can check: GTA VI's launch, Take-Two's notices, Dolphin 2609b, Banana Native's hand-over, the developer-verification dates and the Xbox Cloud catalogue. I checked them only against the repository's sources.

### (b) Considerations the chain is missing

1. **The platform risk to sideloaded apps** (finding 4).
2. **Where the GPL source must live.** L4.11 requires Corresponding Source with each published F7 APK.
   - GPLv3 lets you point to source on someone else's server only while you make sure it stays available.
   - Banana Native's earlier GitHub home is already gone ("GitHub suspended the previous account", FPS note banana-state-02).
   - So a source archive beside each APK (STATE, open item 11) is the safe way, rather than a link upstream.
   - This is general information, not legal advice.
3. **A fallback list that works without a PC:** cloud play (finding 3), and Remote Play only with a console (C1.2).
4. **An automatic check for the public-repository rules** (finding 5).

### (c) Ratings

| Measure | Rating | Why |
|---|---|---|
| Depth | 4/5 | Strongest: L2.12, L2.16 and C1.9, and the B4 table, where every rejection carries what would reopen it. Weakest: L1.4, L1.17 and C1.10, and L4.8. |
| Accuracy | 4/5 | 98 of 103 data lines match; 2 drift slightly; 2 are out of date; none is wrong. |
| Extensiveness | 3/5 | Missing: cloud play, developer verification, which computers you have, an automatic check for the repository rules, report 05's test rules. |
| Thoroughness | 4/5 | Replacements and code searches are dated (C2.1, C2.6, C2.9: "searched 3 Dec 2026"). Missed: the kit's own route order and the watcher's missing feeds. |

## Fix queue

| Where | Change | Evidence |
|---|---|---|
| chain/01 (new D line); C1.3; C1.10 | Record which computers you have; until then mark both routes "needs a PC: none recorded" | STATE, "The phone"; C4.6; `.github/workflows/kit-tests.yml`; `kit/f7kit/routes.py` line 165 |
| chain/01 C1.10, L1.17 | "Holds for Enhanced; for Legacy only once a CD key exists" | D8.21, L8.10, C8.3, C8.4 |
| chain/01 (new D line); C1.10 | Add Xbox Cloud Gaming of the console GTA V; unconfirmed on a phone; re-check before paying | research/03 lines 27 and 385; research/01 §7; research/08 line 175 |
| chain/04 or chain/10 (new D line); STATE | Android developer verification; install F7 builds over adb | research/11 line 240 |
| `.gitignore`; `.github/workflows/kit-tests.yml`; C1.11, C2.8 | Game-file and key patterns, plus a check on large files; status "enforced by review only" until then | research/06 §8; STATE, "Privacy" |
| chain/04 L4.8; `kit/watch/projects.json` | "Built in part"; add Dolphin by a tag check and a Reborn feed | research/08 line 159; `kit/f7kit/watch.py` lines 41–46 |
| chain/02 C2.1, C2.3 | Say the kit ranks what is ready first, below the ladder's quality order | `kit/f7kit/routes.py` lines 165–171 |
| chain/04 D4.2, D4.29 | The new key comes with the new team's first release, not before about 12 Dec; remove the stray "the study's" | research/13-banana-native/01 line 45; banana-state-05; D18.3 |
| chain/04 B4.2 | Pin only the official engines in public manifests; test against look-alike or new-package releases | CLAUDE.md, working rules; banana-state-03 and banana-state-05 |
| chain/01 L1.4 | Reword in D1.22's terms | research/02 §6.3 |
| chain/02 D2.9 | "Most map to one NEON instruction" | research/04 lines 34 and 78 |
| chain/01 D1.18 | Quote "do not automatically shield developers from secondary copyright liability" | research/01 line 141 |
| chain/02 D2.10 | Add Stockfish #5707 | research/04 lines 58–63 |
| chain/04 "Changed by later links" | The SDK declaration takes effect in the F7 APK (modern flavour) | `.github/workflows/gamenative-f7.yml` lines 112–118; D16.31 |
| chain/02 C2.9 | "Not planned", or point it at Ship of Harkinian against OoT: Recompiled | D2.26; `kit/f7kit/` |
| chain/01 L1.1 | Cite that 1.4.2's Enable Anti-Cheat does not open GTA Online | research/gamenative/05 line 44 |
| chain/02 L2.16 | Check OoT: Recompiled's graphics settings for a Vulkan choice | D2.29; expert review (a) 7 |
| chain/02 D2.31 | Read RT64's four required features from the phone's Vulkan report | research/05 §5; STATE, open item 1 |
| chain/04 D4.27 | Fix the broadcast wording; put the status file in the external app folder | Android platform behaviour |
| chain/02 L2.15 | "Holds the set-up", not "sets it up" | `kit/README.md`, "Day one" step 3 |
| chain/04 L4.15 | Mark O9.6's expectation as [inferred] | O9.6 |
| chain/01 D1.8 | Point to D7.13 for Enhanced; add the 56 % share | research/01 §4 |
| chain/01 D1.8, D1.11 | Settle the [F7] rule for other people's phones | chain/README.md, "How to read it" |
| research/08 line 130; STALE-FIXED | "3 of 12" → "3 of 11" | D1.9; research/fps/04 line 86 |
| research/01 line 228 | "Steel Nomad Lite" → "Steel Nomad Light" | research/fps/02 §1.2 |

## Outside my scope

- `kit/README.md`, "Set up", says "On the PC". The kit runs on your Chromebook; write "on the computer (a Chromebook's Linux works)".
- D11.32 (link 11) uses [F7] for another owner's Fold 7: the same label question as finding 16.
- `kit/watch/projects.json` follows a community Ship of Harkinian port but not the official project, so an official Android build would go unnoticed (link 19).
