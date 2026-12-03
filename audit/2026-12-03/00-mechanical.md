# Audit 00: The chain's structure, traceability and readiness (counted by script)

**Result.** The chain holds together mechanically. It has 1,914 lines in 19 links, and every local link opens: 1,004 cited report sections all resolve, and none is broken. It has three structural weaknesses:

- **It is full.** 13 of the 19 links are within 80 bytes of their 57,344-byte limit, and link 18 is exactly at it. That includes links 5, 7 and 18, where Ocarina run A's data has to go. As things stand, the next measurement from the phone cannot be added without trimming lines or opening continuation links.
- **About a quarter of the data cannot be opened from the chain.** 189 of 829 data lines (23%) cite nothing that opens from the repository. Most of them (139) name a report by short name ("04, Key Findings 1") without a link, almost all in links 1 to 8. So `f7 chain read` and `trace` cannot show their evidence.
- **Little rests on the phone itself.** 154 of the standing data lines are measurements from this phone, about one in five. 22 conclusions have nothing measured on a Fold 7 under them and no open item that would test them.

The structure check passes, and the kit's 176 tests pass on Linux, macOS and Windows.

This part was counted by script from the chain's own reader (`kit/f7kit/chain.py`, `f7 chain export`, `depth`, `weak`, `gaps`, `open --impact`). Whether the lines are *true* is checked by the discipline audits, files 01 to 10, and file 11 checks the top-level pages.

## 1. Size and shape, per link

All 1,914 lines are of seven kinds:

- **829 data lines:** 768 live, 40 partly replaced, 19 replaced, 2 withdrawn.
- **373 logic lines:** 346 live.
- **176 conclusions:** 168 live.
- **148 settings.**
- **115 builds:** 80 live, 35 rejected.
- **105 open items:** 101 open, 4 answered.
- **168 map lines.**

| Link | Bytes (room to 57,344) | D | L | C | S | B | O open | M | Standing data, [F7] | Conclusions on an F7 measurement | Data lines whose source does not open |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 54,132 (3,212) | 28 | 19 | 11 | 0 | 0 | 0 | 5 | 27, 4 | 4 of 9 | 13 |
| 2 | 40,181 (17,163) | 34 | 16 | 9 | 0 | 0 | 0 | 1 | 33, 1 | 7 of 9 | 22 |
| 3 | 50,134 (7,210) | 23 | 26 | 11 | 0 | 0 | 0 | 5 | 21, 1 | 5 of 9 | 19 |
| 4 | 57,291 (53) | 41 | 15 | 9 | 1 | 22 | 0 | 4 | 40, 0 | 5 of 9 | 15 |
| 5 | 57,307 (37) | 55 | 28 | 13 | 5 | 3 | 0 | 4 | 55, 29 | 13 of 13 | 37 |
| 6 | 45,693 (11,651) | 33 | 13 | 6 | 1 | 1 | 0 | 2 | 30, 11 | 5 of 6 | 17 |
| 7 | 57,335 (9) | 39 | 28 | 9 | 1 | 1 | 1 | 1 | 36, 7 | 6 of 9 | 16 |
| 8 | 56,085 (1,259) | 47 | 19 | 6 | 4 | 4 | 3 | 4 | 43, 21 | 6 of 6 | 23 |
| 9 | 19,769 (37,575) | 0 | 0 | 0 | 0 | 0 | 12 | 1 | 0, 0 | 0 of 0 | 0 |
| 10 | 57,342 (2) | 56 | 23 | 11 | 10 | 10 | 9 | 16 | 56, 11 | 10 of 11 | 3 |
| 11 | 57,320 (24) | 52 | 26 | 12 | 6 | 6 | 13 | 15 | 52, 23 | 11 of 12 | 0 |
| 12 | 57,318 (26) | 75 | 23 | 12 | 16 | 7 | 11 | 17 | 75, 4 | 8 of 12 | 0 |
| 13 | 57,338 (6) | 56 | 24 | 10 | 9 | 12 | 9 | 16 | 54, 3 | 10 of 10 | 9 |
| 14 | 57,266 (78) | 44 | 21 | 11 | 9 | 11 | 9 | 15 | 44, 7 | 9 of 11 | 1 |
| 15 | 57,321 (23) | 44 | 19 | 10 | 15 | 2 | 4 | 12 | 43, 4 | 8 of 10 | 4 |
| 16 | 57,342 (2) | 50 | 21 | 11 | 9 | 11 | 6 | 14 | 50, 5 | 7 of 11 | 4 |
| 17 | 57,291 (53) | 45 | 14 | 8 | 33 | 6 | 10 | 12 | 44, 3 | 7 of 8 | 1 |
| 18 | 57,344 (0) | 50 | 18 | 8 | 16 | 13 | 7 | 13 | 50, 16 | 7 of 8 | 2 |
| 19 | 57,338 (6) | 57 | 20 | 9 | 13 | 6 | 7 | 11 | 55, 4 | 7 of 9 | 3 |

*Standing data, [F7]*: standing data lines, and how many carry the [F7] label (measured on this phone). *Conclusions on an F7 measurement*: conclusions with at least one [F7] line somewhere under them, as `f7 chain depth` counts them. *Data lines whose source does not open*: data lines whose Source cell holds no link to a file in the repository.

**What this means.**
- **The chain is at its size limit, which blocks new data.**
  - Links 4, 5, 7, 10 to 19 have 0 to 78 bytes of room.
  - The rule for new phone data is "add a D line to the link it belongs to" (chain/README.md, "Keeping it true"). The checker allows a continuation link ("continue the link in a new one").
  - Run A's results belong in links 5 (37 bytes left), 7 (9) and 18 (0). GTA V Enhanced's first start belongs in links 8 (1,259), 15 (23) and 17 (53).
  - **Fix, before the next session on the phone:** decide where new data goes. Either open continuation links (for example "Link 20: run A and the first cool start"), or raise `LINK_BUDGET` in `kit/f7kit/chain.py`. The limit exists so that a link can be read in one go; nothing loads the links into every session.
- **Link 9 (the next data) holds no data of its own**, by design: it is the index of open items and the record of predictions.

## 2. Where the data comes from

Over all links, the standing data carries these labels (a line can carry more than one):

| [F7] | [8E] | [other] | [doc] | [vendor] | [report] | [inferred] | [lead] | — missing |
|---|---|---|---|---|---|---|---|---|
| 154 | 87 | 59 | 549 | 22 | 65 | 136 | 25 | 11 |

- **The research is mostly source reading.** [doc] dominates: code, release notes, documentation. Measurements on this phone are concentrated in links 5 (heat, 29 lines), 11 (GPU, 23), 8 (GTA V's launcher, 21) and 18 (Banana Native, 16). Links 1 to 4, 12, 13, 16, 17 and 19 have 0 to 5 [F7] lines each.
- **36 conclusion and logic lines have nothing measured on a Fold 7 anywhere under them** (`f7 chain weak`). For 22 of them, no open item would move them either (`f7 chain gaps`): C1.2, C1.4, C1.9, C1.11, C2.4, C2.8, C3.5, C3.9, C3.10, C3.11, C4.2, C4.6, C4.7, C4.8, C6.2, C7.5, C7.9, C14.11, C16.5, C16.10, C18.6, C19.9.
  - Most are policy or "do not build" decisions, where no phone measurement is expected (C1.11, C2.8, C4.2, C4.7).
  - Three are technical choices made for the phone that rest only on other devices or on source reading: C3.5 (the driver default for Ocarina rests on [other] and [8E] runs), C6.2 (an Ocarina settings profile) and C7.5. These should get an open item, or say plainly that they are not tested here.

## 3. Can each line be followed to its evidence?

**Every link that exists opens.**
- 1,004 cited sections resolve with the chain's own section finder.
- 162 links name a file but no section.
- No link is broken, and no named section is missing.

**189 data lines (23%) cite nothing that opens from the repository:**

| Kind of source | Lines | Example |
|---|---|---|
| A report named by short name, no link | 139 | D1.2: "01, opening and section 2"; D2.1: "04, TL;DR and Key Findings 1 (table)" |
| Upstream code at a pinned commit | 23 | D3.21: Banana Native v0.3.54 (41b24b42ee), `vka_pso.c` lines 141–238 |
| The phone's log lines, with a report | 16 | D5.1: "log 47, 53 and 163; 12, section 9" |
| A web page (URL only) | 8 | D13.46: the wine-devel "Code freeze" thread |
| An upstream release, PR or mirror, no URL | 3 | D10.50: Samsung kernel mirrors at pinned commits |

- **162 of the 189 are in links 1 to 8**, the links written first: 37 in link 5, 23 in link 8, 22 in link 2.
- **The 139 short-name citations can be repaired mechanically.** Turn "04, Key Findings 1" into `[04](../research/04-native-arm64-builds-vs-avx-translation.md), "Key Findings"`, and so on. That would raise the share of data that `f7 chain read` can open from 77% to about 94%.
- **Code at a pinned commit** can be re-checked only with the upstream tree at hand, which is reproducible but not offline.
- **Read dates.** 109 of 829 data lines record when their source was read ("read 3 Dec 2026"); 720 do not. That matters most for fast-moving upstream facts (links 12 to 17), where "as of when" decides whether a fact still holds.

## 4. Files the chain never links

- **84 files** under `research/`, plus the kit's and Banana Native's documents, are never the target of a file link from any chain line. Some are cited by short name, and some are source lists, data tables or tools, which need no link.
- **Every research folder is linked at least once** (`f7 chain gaps`: no unlinked folder).
- **The large unlinked notes are where findings could have been left out of the chain:**
  - `research/fps/notes/` (prior-ocarina, prior-gtav, prior-device, about 250 KB together);
  - `research/adreno-830/notes/` (performance-power-observability 104 KB, horizon 87 KB);
  - `research/objects/01-symptoms-causes-fixes.md` (74 KB);
  - the heat-fix evidence files W1 to W10.

  The discipline audits (files 01 to 10) read them for coverage.

| Folder | Files | Size | Files never linked (largest first) |
|---|---|---|---|
| `kit/gamenative/` | 1 | 13 KB | upstream-report-gta5-activation.md (13 KB) |
| `research/` | 4 | 179 KB | 10-gemini-fact-check-of-research-archive.md (55 KB), 09-gemini-fact-check-of-report-08.md (53 KB), 06-switch-2-games-natively-alongside-windows-stack.md (44 KB), 04-native-arm64-builds-vs-avx-translation.md (26 KB) |
| `research/12-fold7-heat-fix/` | 4 | 99 KB | sources.md (54 KB), README.md (27 KB), 04-build-changes.md (15 KB), HANDOFF.md (2 KB) |
| `research/12-fold7-heat-fix/banana-f7/` | 5 | 134 KB | 0005-Banana-Native-F7-a-thermal-governor.patch (77 KB), thermal-governor-design.md (27 KB), 0004-Banana-Native-F7-GPU-clock-floor-off-by-default-on-host-DCVS.patch (25 KB), README.md (3 KB), picks-line-pr710.tsv (0 KB) |
| `research/12-fold7-heat-fix/evidence/` | 12 | 327 KB | W2-samsungs-settings-on-one-ui-8.md (35 KB), W4-android-thermal-and-performance-apis.md (35 KB), W7-coolers-fans-cases.md (30 KB), W5-chip-power-and-the-thermal-budget.md (30 KB), W1-the-fold-7-as-hardware.md (30 KB), W10-folded-against-unfolded-and-display-power.md (29 KB), W8-what-the-emulation-community-does-about-heat.md (29 KB), W6-charging-and-battery-heat.md (29 KB), L6-what-this-repository-already-said-and-measured.md (27 KB), L4-where-the-runner-uses-the-cpu-and-the-cool-profile.md (25 KB), L3-what-the-runner-does-about-heat-on-android-and-a-heat-governor-for-our-build.md (19 KB), README.md (2 KB) |
| `research/13-banana-native/` | 2 | 8 KB | sources.md (5 KB), 07-alternatives-comparison.md (2 KB) |
| `research/13-banana-native/design-patterns-and-engines/` | 2 | 6 KB | sources.md (5 KB), 07-bleeding-edge.md (0 KB) |
| `research/13-fold7-firmware-and-android/` | 1 | 11 KB | sources.md (11 KB) |
| `research/adreno-830/notes/` | 3 | 193 KB | performance-power-observability.md (101 KB), horizon.md (85 KB), README.md (6 KB) |
| `research/adreno-830/notes/verification/` | 1 | 5 KB | README.md (5 KB) |
| `research/adreno-830/tools/` | 1 | 4 KB | a830_tiles.py (4 KB) |
| `research/fps/` | 2 | 54 KB | 01-action-plan.md (41 KB), README.md (13 KB) |
| `research/fps/notes/` | 13 | 691 KB | prior-ocarina.md (86 KB), prior-gtav.md (83 KB), prior-device.md (77 KB), device-samsung-software-levers.md (57 KB), cross-pacing-measurement.md (55 KB), gtav-gamenative-state.md (51 KB), gap-power-budget.md (50 KB), cross-memory-stability.md (47 KB), gtav-measurements.md (46 KB), cross-framegen-upscaling.md (44 KB), device-cooling-charging.md (44 KB), device-fold7-thermal-envelope.md (40 KB), README.md (4 KB) |
| `research/fps/notes/verification/` | 8 | 147 KB | device-fold7-thermal-envelope.verify.md (26 KB), cross-memory-stability.verify.md (21 KB), cross-android17-platform.verify.md (21 KB), cross-framegen-upscaling.verify.md (20 KB), device-samsung-software-levers.verify.md (20 KB), device-cooling-charging.verify.md (17 KB), ocarina-measurements.verify.md (16 KB), README.md (2 KB) |
| `research/gamenative/` | 1 | 14 KB | README.md (14 KB) |
| `research/objects/` | 4 | 138 KB | 01-symptoms-causes-fixes.md (71 KB), sources.md (24 KB), 04-test-and-diagnosis.md (21 KB), 05-upstream-work.md (20 KB) |
| `research/turnip-adreno830/` | 1 | 7 KB | sources.md (7 KB) |
| `research/turnip-adreno830/data/` | 1 | 1 KB | freedreno-commits-by-domain.tsv (1 KB) |
| `research/upstream-dxvk/` | 5 | 44 KB | 12-d3d9-and-d3d8.md (13 KB), 08-descriptors-and-binding-model.md (9 KB), 02-architecture-overview.md (9 KB), 22-glossary.md (6 KB), sources.md (6 KB) |
| `research/upstream-dxvk/data/` | 7 | 54 KB | app-profiles.tsv (26 KB), source-tree.tsv (17 KB), config-options.tsv (8 KB), env-vars.tsv (1 KB), top-authors.tsv (0 KB), commit-subject-tags.tsv (0 KB), commits-per-year.tsv (0 KB) |
| `research/upstream-dxvk/tools/` | 3 | 11 KB | extract_dxvk_data.py (6 KB), parse_app_profiles.py (3 KB), profiles_to_markdown.py (2 KB) |
| `research/vulkan/` | 3 | 48 KB | 02-new-extensions-2025-2026.md (22 KB), sources.md (18 KB), README.md (7 KB) |

## 5. Lines nothing uses, tests or proves (`f7 chain gaps`)

- **40 settings that nobody has tried and no open item would settle.** Examples:
  - S12.4, StevenMXZ's R3 Turnip;
  - S14.2, `DXVK_HUD`;
  - S15.5, 64-wide waves on V30;
  - S19.4 and S19.5, Dolphin's Hybrid Ubershaders and Compile Shaders Before Starting;
  - S17.32, Disable child process restrictions;
  - S10.8, restart before a session.

  Some of these are only kept as options, which is fine. Others are part of a plan and need an open item to bring them into a test: S15.5 (wave size), S19.4 and S19.5 (Dolphin's shader settings).
- **50 builds whose proof names no open item.** Their proof says what would show they work, but no open item schedules that run.
- **17 data lines that nothing rests on or names.** Each is either context or a fact that should feed a conclusion:
  - D1.1, D3.23, D10.13, D11.52, D12.7, D12.45, D13.16, D14.35, D15.6, D16.16, D16.28, D16.42, D18.11, D18.40, D19.7, D19.45, D19.50.
  - Two look decision-relevant: D16.28 (GameNative's own statistics for the Fold 7) and D3.23 (Ocarina has no Hold 60 fps switch, which bears on the 60/30/20 cap decision, C7.1).
- **No open item decides nothing.** Every one of the 101 names the lines it would move.

## 6. Is the chain ready for the next data from the phone?

### What the 101 open items need

| Need | Open items |
|---|---|
| the phone | 68 |
| adb | 36 |
| a cool start | 33 |
| the owner (a decision or an account) | 23 |
| a PC | 13 |
| a build | 13 |
| Steam | 8 |

### The open items that would move the most standing lines (`f7 chain open --impact`)

| Open item | Lines it could move | What it is |
|---|---|---|
| O8.3 | 70 | Valve's own Steam client starting GTA V: launcher or code screen again |
| O9.2 | 41 | Ocarina run A from a cool start, on build 4 |
| O9.1 | 38 | The phone's heat thresholds, at rest and after a session |
| O9.4 | 28 | GTA V Enhanced's first start |
| O11.7 | 27 | A public Vulkan profile of the phone's driver, with its pipeline cache ID |
| O9.6 | 26 | The kit's remaining floor-test gaps |
| O12.1 | 23 | The DirectX 12 probe on each driver |
| O12.6 | 22 | Whether Turnip takes the chip's fuse into account |
| O16.4 | 21 | What GameNative's first exported run file shows |
| O7.1 | 20 | Samsung's CPU ceiling for GameNative from a cool start |
| O10.9 | 20 | The Fold 7's own kernel package |
| O17.2 | 19 | The panel's refresh rate with GameNative in front |

### Where the kit is not yet ready for that data

1. **No room in the links that will receive it** (section 1).
2. **No reader for GameNative's exported run file.**
   - O16.4, O17.2 and O7.1 rest on GameNative's "Export last run metrics" file (start state, charging, refresh rate, fps per five minutes).
   - Nothing in `kit/f7kit/` parses it. The first file will be read by hand, and its numbers can't feed `f7 report`, `f7 compare` or the floor test.
3. **No manifest for GTA V Enhanced.**
   - `kit/manifests/` holds `gtav-legacy`, `oot-switch2`, `nfl-street-reborn` and `soh-oot-n64`.
   - Enhanced's first start (O9.4) is the GTA V test the account does not block, yet `f7 bench`, `f7 repeat` and `f7 ab` have no Enhanced target. `kit/wine/ENHANCED.md` step 5 asks for a 25–30 minute floor test after a pass.
4. **The floor test's defaults.**
   - `--minutes` still defaults to 10, while a verdict, and each A/B arm, needs 21 or more (chain L7.19).
   - `f7 ab` decides on medians, not on late frames (D7.36).
   - Both are open item 5 in STATE.md, and the owner must remember them at the bench.
5. **The kit's own GameNative launches change the test.** For GTA V they send Turnip Gen8 V30 with every start, and an `env` arm replaces the container's typed variables (chain D8.47, L8.19). Start driver and `env` arms by hand until the kit sends the container's variables.
6. **Only one manifest has results.** `oot-switch2.json` holds 6 recorded sessions; the GTA V, NFL Street and Ship of Harkinian manifests hold none. That is expected, since nothing has run, but it means every first run there also tests the recording path.

### Claims with a date in the future: re-check them when the day comes

| When | What the chain expects | Lines |
|---|---|---|
| Fri 4 Dec 2026 | Wine 12.0-rc1 and the code freeze | D13.46, L13.10, C13.3, C8.2, B13.5, B10.10, O9.7 |
| about 12 Dec 2026, not before | Banana Native's first release under the new team's key; back up first | D18.3, L3.23, C3.10, C18.5, B18.2, D4.33 |
| 16 Dec 2026 | Mesa 26.3.3 | D12.13 |
| 13 Jan 2027 | Mesa 27.0.0-rc1 (the next A830 fixes) | D12.13, C12.11 |
| about mid-January 2027 | Wine 12.0, if patch 0001 misses the freeze | C13.3, L13.10, B13.5 |
| 1 Feb 2027 | Google Play's 16 KB page rule for updates | D10.38 |
| about 3 Feb 2027 | Mesa 27.0.0 | D12.13, C12.11 |
| about March 2027 | The end of the GPU report's forward look | D11.34, L11.17 |

## 7. Health of the tools that keep the chain true

- `f7 chain check`: "The chain holds".
- The kit's tests: 176 pass, 23 of them on the chain.
  - Until today the two Windows jobs on GitHub failed: the reader counted CR LF line ends against STATE.md's limit and printed paths with backslashes.
  - Both were fixed today, and the Windows jobs pass (research/STALE-FIXED.md, newest table).
- **Restated lines outside the chain:** apart from the pages the checker already holds to this rule, no page restates a replaced or withdrawn line without saying so. The six hits are history rows in `research/STALE-FIXED.md` and two notes in report 11 that record O14.9's answer.

## How this was counted

- A script read the chain through `kit/f7kit/chain.py`, the same reader the tests use:
  - every row's Source or Read cell through `citations()`;
  - every cited section through `section_lines()`;
  - every file under `research/`, and the kit's and Banana Native's Markdown, against the set of linked files.
- The chain's own reports supplied the rest: `f7 chain depth`, `weak`, `gaps` and `open --impact`.
- Labels are counted as the reader counts them, and one line can carry two.
- The "short name" class was sorted by pattern. A hand check of 20 of its lines found 19 that name a file in the repository without a link, and one (D13.51) that names upstream code, so the class holds about 130 to 139 lines.
