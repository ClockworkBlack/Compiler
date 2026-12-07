# 06: The upstream check of 4 Dec (UD/UL/UO), the merged-branches page (MD/MO), Banana Native F7 build 5, and the 70 chain rows the branches changed

*The reviewer's report of 5 December 2026, as written, kept as the evidence behind the fixes. Only its scratch paths were shortened. This session read each finding again at its source before changing anything; the [README](README.md) says what changed and which findings were not taken up, and why.*

Reviewed 5 Dec 2026. Sources read:
- **Clones:**
  - `banana`: v0.3.54 (`41b24b42`), PR #710's `024b2509` and merge `74d72d85`, and `b7b1cfdc`.
  - `gamenative`: `4e1ccf5`, master `7230fa92a` (5 Dec), `27468b677` (#2562), `7a79381ec` (#2520) and the tags.
  - `mesa`: `35b851c024`, `baa85bd078`, the tags and `docs/release-calendar.csv`.
  - `fex`: FEX-2611, FEX-2611.1, FEX-2612 and `efe2bb7c6`.
  - `dxvk`: `06ecdaa2`, `97a20610`, v2.5, v3.1.1 and v3.2.
  - `vkd3d-proton`: v3.2 `CHANGELOG.md`.
  - `wine`: wine-12.0-rc1.
- **My own clones (scratch, not kept):**
  - joshuatam/JavaSteam `gamenative-latest` `433f2ad`, the one GameNative pins.
  - The412Banner/Banners-Turnip `A8xx` `35d6904`.
  - This repository's `refs/builds/banana-f7` (`6be19c7`) and `refs/builds/gamenative-f7` (`7742999`).
- **APIs:**
  - Gitea API for Banana Native PR 710, issue 683 and issue 820, with their comments.
  - GitLab API for mesa MR 39751 and the WineHQ merge-request search.
- **`git ls-remote`:** this repository's `refs/builds/*` at 16:10 UTC, and Mesa's tags at 16:17 UTC.
- **A dry run** of `banana/scripts/apply-picks.sh` (a scratch copy, with its paths moved) on v0.3.54.
- **The phone's logs:** 1 Dec 23:30, the 3 Dec 20:47 warm-up, run A and run E.
- **In the repository:**
  - `kit/f7kit/heat.py` and `kit/f7kit/verify.py`.
  - `research/STATE.md`, `research/STALE-FIXED.md` and `audit/2026-12-05/README.md`.
  - Report 13 (measurement gaps): README and MERGE.
  - `research/pool/data/*.json`.
  - `kit/gamenative/` (README, FULL-STEAM, patches).
  - `banana/`: `picks.tsv`, `patches/`, `withdrawn/` and `research/2026-12-02-build3/`.
  - The chain pages and the inbox pages named below.

## Counts

| Verdict | Data lines |
|---|---|
| primary-ok | 23 |
| repo-ok | 36 |
| drift | 9 |
| wrong | 2 |
| stale | 1 |
| unverifiable | 1 |

72 data lines: UD1–UD14, MD1–MD13 and the 45 changed chain D rows. The 25 other changed chain rows (L, S, B, M, O) are in the problem table or under "Not reached".

## Every data line

| ID | Verdict | Checked at | Note |
|---|---|---|---|
| UD1 | drift | Gitea `issues/683` and its comments | The facts hold. Only the reporter's REDMAGIC Astra (NP05J, Turnip V39) is named. The two commenters name no phone. |
| UD2 | primary-ok | Gitea `pulls/710`; banana `024b2509`, `74d72d85` | Merged 30 Nov 14:09:55 +0100, head `024b2509`, `floor_def` as stated. The Astra figures and the untested list match the PR. |
| UD3 | primary-ok | the 1–4 Dec logs, "GPU clock floor through KGSL … host DCVS: highest clock only" | Every log has the line. Banana Native uses KGSL here because the phone's driver lacks the queue hint. |
| UD4 | primary-ok | the dry run on `41b24b42` (its log, scratch) | 11 picks (024b2509 among them) and 14 patches applied, exit 0. #661's `vka_auto.h` conflict is resolved by the script's union merge. Tests not run. |
| UD5 | drift | Gitea `issues/820` and its comments; run A and E logs; `banana/patches/0008` | Medians recomputed: 0.38 and 0.365. But #820's comments of 4 Dec blame `DM_VK_RD_GW`, which patch 0008 ships (F5). |
| UD6 | primary-ok | banana `b7b1cfdc`; v0.3.54 `Prefs.java:563`; the run logs | Costs as stated. Classic passes are off by default, and the runs did not set them. |
| UD7 | primary-ok | wine `wine-12.0-rc1:dlls/kernelbase/debug.c:1769`; the WineHQ MR search | Tagged 4 Dec. The check is unchanged; only !621 touches it. |
| UD8 | primary-ok | dxvk `06ecdaa2` (still master in `refs/dxvk.txt`), `dxvk_shader_cache.cpp:648–651` | The second `find_last_of` starts at `pathStart`. The issue and PR search was not possible (github.com blocked). |
| UD9 | primary-ok | gamenative `4e1ccf5` `README.md:68`, `:80`; `.github/workflows/issues-contributors-only.yml` | As stated. The workflow closes and locks only issues from people who are not contributors. |
| UD10 | primary-ok | `XServerScreen.kt:4763–4764` at `4e1ccf5` and `7230fa92a`; `refs/pull/2246/head` not in master | Still removed on 5 Dec. The pool reads the PR as closed on 18 Nov. |
| UD11 | primary-ok | `FEXCoreManager.java:31–33`, `RockstarHelperDeployment.kt:25–26`, `WineUtils.java:181` at both commits | Unchanged on master of 5 Dec. |
| UD12 | primary-ok | GitLab MR 39751; mesa tags; `ls-remote` 16:17 UTC | !39751 is a draft. 26.3.1 is dated 18 Nov, 26.2.8 25 Nov. 26.3.2 is still untagged on 5 Dec (calendar date: 2 Dec). |
| UD13 | unverifiable | – | The GitHub issue pages are blocked. VKD3D-Proton v3.2 (4 Dec) came out after the line (F14). |
| UD14 | drift | each log's first `swap in use`; RD4, RD7, RD24, RD37 | Sessions began at 2,898–3,923 MiB, under the mark. The 4,706 MiB is RD7's post-restart check, not a session start (F8). |
| MD1 | drift | JavaSteam `AsyncJob.kt:18`, `AsyncJobSingle.kt` `setFailed`, `SteamClient.kt:287–293`, `AsyncJobManager.kt:84–86` | The 10 s timeout is right. A dropped connection also cancels every pending job with the same exception (F10). |
| MD2 | repo-ok | `kit/gamenative/FULL-STEAM.md:52` | 1769731672 is 30 Jan 2026, 00:07 UTC (updater built 29 Jan). The web-helper stop is as recorded. |
| MD3 | primary-ok | `refs/builds/gamenative-f7` = `7742999`, "build of 9ac01e1"; `9ac01e1` holds patches 0001–0004 and 0006 | Run 47146998748 could not be read (GitHub). The base `c1dc119` carries #2520's archives: see the problem table. |
| MD4 | primary-ok | 1 Dec 23:30 log line 105 (`errno 13`, 65530 assumed); the page-size-compat lines | As stated. |
| MD5 | primary-ok | same log, lines 1488–1490 | 31,694 maps less 631 is 31,063 (47 %). 2,236 blocks live, 0 refused. |
| MD6 | primary-ok | memory-maps 01 and 04; the 23:30 log | The corrected ratios and the [8E] (Odin 3) label hold. |
| MD7 | primary-ok | `kit/f7kit/maps.py`; `kit/tools/maplimit` | The commands exist. The probe has not run on the phone. |
| MD8 | drift | `research/pool/data/events.json:175–185`; `vendor.json` "since"; commit `29fe1ee` | The pool's first firmware reading is dated 4 Dec. Its 3 Dec commit had no regions (F11). |
| MD9 | repo-ok | `.github/workflows/source-pool.yml:6`, `:16–17`, `:103` | The `vars.POOL_ENABLED` gate is as stated. GitHub's default-branch rule is not readable here (Leads). |
| MD10 | wrong | report 13 `README.md:20` (corrected 4 Dec); RD4 | adb was tried on 2 and 3 Dec: `gpuclk` refused, the pwrlevel files read. The kit's line comes from that live read (F4). |
| MD11 | stale | `research/13-measurement-gaps/MERGE.md:35`, `:51` | Items 1 and 12 were made on 5 Dec. Item 13 edits the kit, not a report (F9). |
| MD12 | repo-ok | report 13 `README.md`, section 1, points 5–6 | As stated. |
| MD13 | primary-ok | `expert/README.md` and its four folders | Present. |
| D1.8 | drift | GameNative `README.md:109–111`; chain D16.25; `kit/wine/README.md:97` | "Other owners'": the app always sends session events, so the owner's own 1 Dec launches may be counted (F6). |
| D1.11 | repo-ok | FPS 02 1.7; report 01 section 4 | The reviewers are named. [F7-other] fits. |
| D5.8 | repo-ok | FPS 02 1.1–1.2 | Fits. |
| D5.9 | repo-ok | 12/07 sections 1–2 | Fits. |
| D7.13 | drift | as D1.8 | The same crowd telemetry: "other owners'" goes too far (F6). |
| D7.21 | repo-ok | FPS 02 1.7 | Reviewers' units (163.com, ZOL, Tech Advisor). Fits. |
| D7.25 | drift | chain/07, D7.25's Data cell | The Data cell still marks the reviewers' CPU shares "[F7]" (F12). |
| D7.38 | repo-ok | – | The label points to D7.13 and inherits F6. |
| D10.3 | repo-ok | firmware 01 1.4 | An SM-F966U property dump on XDA. Fits. |
| D10.7 | repo-ok | firmware 01 1.4 | Fits. |
| D10.8 | repo-ok | firmware 01 1.2 | Fits. |
| D10.10 | repo-ok | Wine 02 section 3 | An SM-F966B, from a GitHub issue. Fits. |
| D10.19 | repo-ok | firmware 07 | Fits. |
| D11.14 | repo-ok | adreno-830 section 7; `notes/stock-driver.md` | [F7] only for this phone's One UI 8.0 build. Fits. |
| D11.16 | repo-ok | the stock-driver verification, Q1 | Fits. |
| D11.22 | repo-ok | `stock-driver.md` | Fits. |
| D11.23 | repo-ok | `stock-driver.md` | Fits. |
| D11.24 | repo-ok | Vulkan 08 section 2 | Fits. |
| D11.30 | repo-ok | adreno-830 section 7 | The text names "another Fold 7's One UI 9 report". Fits. |
| D11.31 | repo-ok | adreno-830 section 7 (orbis #23) | A developer's Fold 7. Fits. |
| D11.32 | repo-ok | adreno-830 section 3.1 | Fits. |
| D11.40 | repo-ok | `adreno-830/README.md:140` | Notebookcheck's 12 GB review unit. Fits. |
| D11.47 | repo-ok | `kit/wine/results/2026-12-02-d3d12-probe-1.txt:37` | The probe line is verbatim. The FauxVkDB entry was not opened. |
| D11.51 | repo-ok | `stock-driver.md` | Fits. |
| D12.22 | primary-ok | Banners-Turnip `35d6904` `docs/A8XX_DOUBLE_THREADSIZE.md:6`, `:27–35` | AYANEO Pocket FIT Elite. All of the 660-test failing sample fail; 629 pass on Mesa main. |
| D12.44 | repo-ok | Turnip 03 section 3 | Fits. |
| D12.49 | repo-ok | firmware 01 and 02 | Fits. |
| D12.66 | primary-ok | mesa `35b851c024` on `origin/staging/26.3` (a cherry-pick of `baa85bd078`, from !46332); the calendar; `ls-remote` | 26.3.2 is still untagged on 5 Dec at 16:17 UTC. |
| D13.3 | repo-ok | `research/fps/notes/gtav-translation-stack.md` | The arithmetic holds (40/31 and 44/30). PR #142's own table cannot be read: GitHub is blocked, and squash `63a44331fa` has no body. |
| D13.18 | wrong | fex: `rev-list --count FEX-2611..efe2bb7c6` = 149 | No count gives 349. FEX-2611.1 is off main (F2). |
| D13.28 | repo-ok | firmware 02 2.2 | Fits. |
| D13.30 | repo-ok | firmware 02 2.8 | Fits. |
| D14.3 | repo-ok | the DXVK reports | Fits. |
| D14.9 | repo-ok | DXVK 20 section 2 | Fits. |
| D14.28 | repo-ok | DXVK 20 | Fits. |
| D14.37 | repo-ok | A830 extension TSV | Fits. |
| D14.41 | primary-ok | `src/d3d11/d3d11_initializer.h` at v2.5, v3.1.1 and v3.2; `97a20610` | 48 MiB per submission. In flight: 3× until 3.1.1, 4× in v3.2 (`97a20610`, 30 Sep). |
| D15.17 | primary-ok | Banners-Turnip `docs/A8XX_DOUBLE_THREADSIZE.md` | The device, the sample and the counts (629/20/11) hold. |
| D16.28 | drift | GameNative `README.md:109–111`; D16.25 | "Not the owner's phone" goes too far: the official app reports every session (F6). |
| D16.30 | repo-ok | firmware 04 4.4 | Fits. |
| D18.13 | primary-ok | Swap2-Native `dm/games/0400486024DEC000/README.md` (downloaded), lines 166–187 and 256 | The ratios 1.21, 2.24, 1.88–1.94 and 1.14 hold, as do the 22 Nov 19.4–20.8. |
| D18.37 | primary-ok | banana v0.3.54 `README.md:117–124`; `android/NOTICE.md:6–19`, `:103–126` | The quote holds. NOTICE.md lists every part named, the aspect files included. |
| D18.46 | primary-ok | `banana/withdrawn/0005-…patch` header; `picks.tsv` last row | The moved link opens (`f7 chain check` passes). "Out 4 Dec for PR #710" is right. |
| D19.4 | repo-ok | `adreno-830/notes/stock-driver.md:141–142`, `:221–222` | The GL string is from azahar #1559 (SM-F966B) and plezy #226. Fits. |
| D19.47 | repo-ok | firmware 02 2.4 | Fits. |

## Findings

### F1. STATE (Banana Native F7 build 4 paragraph), UO1: stale: `refs/builds/banana-f7` holds neither build 4 nor build 5
- **Says:**
  - STATE.md:58: "On 5 Dec it holds build 4 (`5b589ae`), not build 5."
  - UO1 needs "build 5 from `refs/builds/banana-f7`".
- **Source:**
  - `git ls-remote origin refs/builds/banana-f7` at 16:10 UTC on 5 Dec: `6be19c7d0e74ae2df81131dcf740e38633beacb1`.
  - Its commit, dated 2026-12-05 15:46:38 UTC, reads "Banana Native F7 build of fc32452ca235f9abdb71897b253d1547ebc6265d".
  - Its `build-info.txt` has "applied: 9251af50 Banana Native F7: the battery on the five-second pace line" and "applied: 4fea1d65 Banana Native F7: the GPU clock floor follows the frame on host DCVS", and no `pick 024b2509`. The APK is `banana-native-f7-v0.3.54-9251af50.apk`.
  - `fc32452` is not in this repository's objects: it is another session's unmerged branch.
  - No patch named "battery on the five-second pace line" is in `banana/patches/` at HEAD.
  - So the APK on the ref is built from a tree that HEAD does not hold. Build 5 (the #710 pick, without 0005) is not built.
- **Fix:**
  - STATE: `On 5 Dec it holds build 4 (`5b589ae`), not build 5.` → `On 5 Dec it holds `6be19c7` (0005, no #710), not build 5.` That is 6 bytes more; STATE has 12 free.
  - UO1: `build 5 from refs/builds/banana-f7` → `build 5 once built (build-info.txt: pick 024b2509, no 4fea1d65)`.
- **Also stated in:**
  - `audit/2026-12-05/README.md:28` ("still holds build 4 (`5b589ae`, with patch 0005, without #710)").
  - `kit/f7kit/verify.py:600–606`: V42's text names `da23822`. Its test checks only 0005, 0015 and the missing pick, so it passes on `6be19c7` as well.
  - `research/STALE-FIXED.md:146` and `:173` (`131cb0a`, superseded twice).

### F2. D13.18: wrong: FEX main had 149 commits after FEX-2611 on 2 Dec, not 349
- **Says:** "tags stopped at `FEX-2611.1` (11 Nov), and main had 349 commits since".
- **Source:** the fex clone, which has full history:
  - `rev-list --count FEX-2611..efe2bb7c6` = **149**. `efe2bb7c6` (2026-12-02 11:33 -0800, "Merge pull request #6198") is the head `research/13-wine-proton/sources.md:27` cites.
  - It is 96 without merges.
  - `merge-base --is-ancestor FEX-2611.1 origin/main` fails. The merge base is FEX-2611 (`8f92e80dc`), so FEX-2611.1 (`4f9c1f1e3`) is a point release off main.
  - No other count gives 349: FEX-2610..`efe2bb7` = 325, FEX-2609.. = 493, FEX-2611..FEX-2612 = 154.
  - The SHUFPS lowering (#6169) is in the range, as stated.
- **Fix:** `main had 349 commits since` → `main had 149 commits since` (same length).
- **Also stated in:**
  - `research/13-wine-proton/sources.md:27`.
  - `research/13-wine-proton/02-open-questions-answered.md:31` and `:300`.
  - Already staged as VUD16 (`chain-inbox/2026-12-04-queue/expert-fex-link13-01.md:50`, `:70`; queue `README.md:63`). The branches' 5 Dec edit of D13.18 kept the 349.

### F3. UL4: stale: the kit's swap mark is still 4,000 MiB
- **Says:** "`heat check` asks to clear swap only above 6,000 MiB, more than a fresh restart left".
- **Source:**
  - `kit/f7kit/heat.py:37` reads `SWAP_BUSY_MIB = 4000`.
  - Its comment, lines 34–36: "A restart does not clear it: on 4 Dec 2026 the Fold 7 kept 4,706 MiB after one, and closing the other apps, then about five minutes, brought it to 3,610 MiB … So the mark stays where closing apps reaches."
  - The branch commit `214f813` set 6000 (line 31). The merge `4cf3262` kept `6def12c`'s 4000, as `research/STALE-FIXED.md:221` records.
- **Fix:** `asks to clear swap only above 6,000 MiB, more than a fresh restart left` → `keeps its 4,000 MiB swap mark and says close the other apps, not restart (merge of 5 Dec; RD24)`. Staged pages have no budget.
- **Also stated in:** `chain-inbox/audit.json:117074` (generated). `audit/2026-12-05/README.md:21` already states the merge.

### F4. MD10: wrong: adb's read of the GPU files was tried, and the kit's line is a live read
- **Says:** "whether adb can read the GPU clock or its cap was never tested (the kit's 'not readable' line came from a test fixture)".
- **Source:**
  - Report 13 itself, corrected 4 Dec 16:49 (`685056e`), `research/13-measurement-gaps/README.md:20`: "adb cannot read the clock file: `f7 doctor` found `gpuclk` unreadable on 2 Dec (chain D11.12) and read it as Permission denied on 3 Dec, while `max_pwrlevel` and `thermal_pwrlevel` (both 0) were readable … The kit's line … comes from that live read (`kit/f7kit/doctor.py`), not from a test fixture."
  - RD4 (`chain-inbox/2026-12-04-fold7-runs/data.md:16`).
- **Fix:** `whether adb can read the GPU clock or its cap was never tested (the kit's "not readable" line came from a test fixture)` → `adb was refused `gpuclk` (2 Dec, D11.12; 3 Dec, RD4) but read `max_pwrlevel` and `thermal_pwrlevel` (RD4); the kit's line is that live read`.
- **Also stated in:**
  - `README.md:369` (the corrections log: "Never tested on the phone; the line came from a test fixture").
  - `research/13-measurement-gaps/MERGE.md:51` (item 13: "It has not been tested on the Fold 7") and `:64`.
  - `research/13-measurement-gaps/notes/gap-gpu-clock-readers.md:342`.
  - Already flagged as XHD1 (`chain-inbox/2026-12-04-queue/research-13-measurement-gaps-link7.md`) and QBD12.

### F5. UD5: overreach: the F7 build carries the switch that #820 blames
- **Says:** "The Fold 7's runs read a median 0.38 µs a draw (run A, 492 lines, at most 2.65) and 0.37 (run E, 400 lines), so the F7 build does not have that rise."
- **Source:**
  - #820, comment by iH8Ecchi, 2026-12-04T04:43+01:00: "We see the same regression … on a different device: OnePlus Pad 3 (Adreno 830, Turnip driver). Disabling one read path removes most of it". Their table: sets walk a draw 4.56 µs at base, 0.62 µs with `DM_VK_RD_GW=0`. "`DM_VK_RD_GW` selects the uniform-word read path in `rd_cb` from 4dba2b85 (PR #772)".
  - A-XIANGQAQ, 12:57 the same day, on the Adreno 840: "Confirmed on our side too", 6.11 → 1.06 µs.
  - `banana/patches/0008-…patch:29` ships it: "DM_VK_RD_GW (new, live, default 1)". Its line 59 has the read under `VKA_ENV("DM_VK_RD_GW", 1)`.
  - The medians check (0.38 over 492 lines; 0.365 over 400). Ocarina simply does not hit the cost; the code is in the build.
- **Fix:** `so the F7 build does not have that rise` → `so Ocarina on the F7 build shows no such rise, though the build carries DM_VK_RD_GW=1 (patch 0008), which #820's comments of 4 Dec blame for it, also on an Adreno 830`.
- **Also stated in:** `chain-inbox/audit.json:116739` (generated).

### F6. D16.28, D1.8, D7.13: drift: the crowd telemetry may include the owner's own sessions
- **Says:**
  - D16.28: "[F7-other] (crowd telemetry from every Fold 7 model, SM-F966U1 included; not the owner's phone)".
  - D1.8: "(other owners' Fold 7s, app telemetry)".
  - D7.13: "(other owners', uncontrolled)".
- **Source:**
  - GameNative `README.md:109–111` at `4e1ccf5`: "**Always collected**, to improve game compatibility: - Game launch, close and exit events (game name, store, session length, average FPS, container config)".
  - Chain D16.25: "Each session of the official app sends a game_exited event to PostHog that no switch stops".
  - The owner launched GTA V Legacy in the official app 1.4.1 on 1 Dec (`kit/wine/README.md:97`, "1 December 2026, 15:53 (Fold 7, package 7001 …"; `kit/gamenative/README.md:117`, 7013). The window is "180 days to 1 Dec".
  - Against: the count rose only from 217 to 219 between the two readings. Whether the end day is inclusive, and the lag, are unknown.
- **Fix:** none of these changes a byte count upward.
  - D16.28: `; not the owner's phone)` → `; maybe the owner's too)` (same length).
  - D1.8: `(other owners' Fold 7s, app telemetry)` → `(all owners' Fold 7s, app telemetry)` (−2 bytes).
  - D7.13: `[F7-other] (other owners', uncontrolled)` → `[F7-other] (all owners', uncontrolled)` (−2 bytes).
- **Also stated in:** D7.38's label "[F7-other] (D7.13)", which inherits the fix.

### F7. UO3: wrong path, and the A/B misses a warm-up
- **Says:** "Game page › Extra environment, one cool session each way (A/B), village view".
- **Source:** banana at v0.3.54, with the F7 patches changing neither part:
  - `strings.xml:930`: "the game page › Performance › Advanced › Extra environment".
  - A switch exists for it: `GameSettings.java:518` adds "Classic render passes" (`strings.xml:264`) to the Advanced section, and `GameActivity.java:573` turns it into `DM_VK_CLASSIC_RP=1`.
  - `Prefs.java:563`: "Off by default (a GPU loss on Adreno 830 with Turnip, open)".
  - `banana/research/2026-12-02-build3/README.md:1006`: "Every graphics pipeline (about 1,800 a run) would be remade against VkRenderPasses … a second cold warm-up, with log1's memory-kill risk."
- **Fix:** `Game page › Extra environment, one cool session each way (A/B), village view` → `the game's page › Performance › Advanced › Classic render passes; a warm-up session with it on first (every pipeline is remade), then one cool session each way, village view`.
- **Also stated in:** nowhere else.

### F8. UD14: drift: no session began above 4,000 MiB of swap
- **Says:** "the 3–4 Dec sessions began at 2.9–4.7 GiB (RD24, RD37)".
- **Source:** the first `swap in use` line of each log:
  - 3,923 MiB (`2026-12-03-204735-…title-warmup.log`).
  - 3,610 MiB (run A; RD24: "3,610 → 6,878").
  - 2,898 MiB (run E; RD37: "2,898 → 8,829").
  - The 4,706 MiB is RD7, "heat check at 01:28 after a fresh restart", not a session start.
- **Fix:** `began at 2.9–4.7 GiB (RD24, RD37)` → `began at 2.9–3.9 GiB (RD24, RD37) once other apps were closed; 4.7 GiB was the restart (RD7)`.
- **Also stated in:** `chain-inbox/audit.json:116976` (generated).

### F9. MD11: stale: two of report 13's thirteen edits are made
- **Says:** "Its 13 proposed edits to reports 12, FPS 02 and FPS 07 are listed, not applied".
- **Source:**
  - `research/13-measurement-gaps/MERGE.md:35`: "*5 Dec 2026:* items 1 and 12 are made, with rows in research/STALE-FIXED.md …; the rest wait."
  - Item 13 (`:51`) edits `kit/README.md` and `kit/f7kit/bench.py`, not a report, and its own text is now overturned (F4).
- **Fix:** `are listed, not applied` → `are listed; items 1 and 12 were made on 5 Dec, the rest wait (13 is the kit's)`.
- **Also stated in:**
  - `research/13-measurement-gaps/MERGE.md:76`.
  - `chain-inbox/rejected-data/failed.md:551` (the judge failed MD11 for joining two facts).

### F10. MD1: drift: a CancellationException also means a dropped connection
- **Says:** "JavaSteam cancels a request that has had no reply from Steam for 10 s, so Steam did not answer the app".
- **Source:** JavaSteam `gamenative-latest` `433f2ad`, the build GameNative pins as `1.8.0.1-26-SNAPSHOT` (`gradle/libs.versions.toml:19`):
  - `AsyncJob.kt:18`: `var timeout: Long = 10000 // 10 Seconds`.
  - `AsyncJobSingle.setFailed(false)`: `future.cancel(true)`.
  - `SteamClient.kt:287–293`: `override fun onClientDisconnected(...)` calls `jobManager.cancelPendingJobs()`.
  - `AsyncJobManager.kt:84–86`: every job gets `setFailed(false)`.
- **Fix:** `JavaSteam cancels a request that has had no reply from Steam for 10 s, so Steam did not answer the app` → `JavaSteam cancels a request after 10 s without a reply, and every pending one when the connection drops, so Steam did not answer or the connection dropped`.
- **Also stated in:**
  - `kit/gamenative/README.md:24`.
  - `chain-inbox/2026-12-04-queue/chain-inbox-2026-12-04-merged-branches-link16.md:18` (QBD2).
  - `chain/exam/grading/gamenative.md:180`.

### F11. MD8: drift: Samsung's Android 17 build was first read on 4 Dec
- **Says:** "Samsung's server lists build `F966U1UESECZK2` (Android 17) for XAA and USC (3 Dec)".
- **Source:**
  - `research/pool/data/events.json:175–185` reads `"date": "2026-12-04"` for both regions.
  - `research/pool/vendor/firmware.md:11` reads "listed since 4 Dec 2026".
  - The pool's first commit (`29fe1ee`, 3 Dec 06:45 UTC) had `"regions": {}`.
- **Fix:** `(3 Dec)` → `(4 Dec)`.
- **Also stated in:** `chain-inbox/rejected-data/unsure.md:166`.

### F12. D7.25: drift: the reviewers' CPU share is still marked [F7] in the Data cell
- **Says:** "Reviewers put the Fold 7's sustained CPU share anywhere from 56% (after 15 minutes) to 82% (no duration given) [F7]." Its Label cell says "[F7-other] (reviewers')".
- **Source:** the brief's label rule: [F7] is the owner's phone only.
- **Fix:** `(no duration given) [F7].` → `(no duration given).` (−5 bytes).
- **Also stated in:** nowhere else.

### F13. UD1: drift: the label does not name the device
- **Says:** "[8E] (the players' phones in the issue)".
- **Source:** Gitea `issues/683`, "Phone, app version and game": "REDMAGIC Astra (NP05J), Snapdragon 8 Elite (Adreno 830), 16 GB, Android 16; a test build of v0.3.51 (ba6094da) plus my open branch; Turnip Gen8 V39." The commenters (brujo5, zorritemulor-glitch) name no phone.
- **Fix:** `[8E] (the players' phones in the issue)` → `[8E] (REDMAGIC Astra, Turnip V39)`.
- **Also stated in:** `banana/withdrawn/README.md` ("as upstream's issue #683 found on other phones").

### F14. UD13 and link 15: missing: VKD3D-Proton v3.2 came out on 4 Dec
- **Says:** UD13 lists VKD3D-Proton issues as risks for Enhanced's first start. No staged or changed line names v3.2.
- **Source:** tag v3.2 (`16ff748b`, 4 Dec 11:57 +0100), `CHANGELOG.md` section "3.2":
  - "Descriptor heap now default … older descriptor buffer path … behind a `VKD3D_CONFIG=no_descriptor_heap` flag".
  - "Change how `WRITE_BACK` memory is allocated … may slow down certain ancient iGPUs that don't support cached-coherent memory".
  - "Fix how per-sample shading is enabled. Massively improved performance on Turnip in some edge cases."
  - GameNative ships VKD3D 3.1 (STATE). STATE also says no Adreno driver lists descriptor heaps.
- **Fix:** add a [doc] line to link 15 before any VKD3D-Proton version step. Nothing standing is wrong.
- **Also stated in:** –

## Logic, conclusions, settings, builds and open items with a problem

| ID | Problem | Evidence | Proposed fix |
|---|---|---|---|
| UL4 | States the swap mark as 6,000 MiB. HEAD keeps 4,000. | `kit/f7kit/heat.py:37`; `STALE-FIXED.md:221` | F3 |
| UO1 | Its "Needs" cannot be met. The ref holds `6be19c7` (0005 plus `9251af50`, no #710), and build 5 is not built. | `ls-remote`; `build-info.txt` | F1 |
| UO3 | The wrong menu path, and the A/B compares a warmed cache against a cold one. | `strings.xml:930`; `GameSettings.java:518`; build 3 README:1006 | F7 |
| MO1 | Its logcat step cannot tell a timeout from a dropped connection: the grep in `kit/gamenative/README.md:24` has no disconnect term. | `SteamClient.kt:287–293` | Add `disconnect` to that grep. |
| MO4 | "It decides MD10", but MD10's adb half is answered (RD4). Only the Perfetto and measured-energy halves stay open. | report 13 `README.md:20` | `MD10` → `MD10's Perfetto and energy parts` |
| MD3 / route B / STATE "GameNative F7 patches", item 12 | The F7 APKs on `c1dc119` and the 1.4.2 prerelease (`f674209`) carry #2520's wrapper archives. #2562 (`27468b677`, 4 Dec, in neither) replaced them: "The libraries rebuilt for Android 17 listed libandroid.so as a dependency. A game process cannot load it on Samsung and Xiaomi devices, so the wrapper failed to create a Vulkan instance with a custom driver." v1.4.1 lacks #2520 and is unaffected. | `git show 27468b677`; `merge-base` checks on `c1dc119`, `f674209` and v1.4.1 | Rebase the F7 app on `27468b677` or later before route B, and expect Turnip to fail in the 1.4.2 prerelease on this phone [inferred]. Already staged as FX10 (`chain-inbox/2026-12-05-gemini-b-c-checked/checks/fex.md:14`). |
| `banana/patches/0014` (message) | Its reason for not taking the governor's "GPU floor 0 from status 1" is "This build's floor already follows the frame (patch 0005)", and 0005 is withdrawn. With #710 the floor is 0 by default, so the decision stands for a new reason. | `0014-…patch:25–27` | None for the build. Note it if the message is cited. |
| L3.20, L18.3, S18.2 | No problem: 1.1–2.2× matches D18.13's ratios (1.09–1.20 across the two days; 2.24). | Swap2-Native README lines 181–187 and 256 | – |

## Could not verify

- **UD13:** the titles and states of VKD3D-Proton #3246, #3151 and #2647. github.com is blocked; the issue pages would settle it.
- **UD8:** "no issue or pull request names them". GitHub's search is blocked.
- **UD4:** whether upstream's `test_auto_defaults`, `test_env_switches` and `test_advanced_settings` pass. I made a dry run only, as briefed. The F7 workflow's CI run on build 5 would settle it.
- **UD10:** PR #2246's opening date (24 Oct). The pool holds only its close date.
- **MD3:** workflow run 47146998748. GitHub Actions is blocked.
- **D13.3:** PR #142's own figures. GitHub is blocked, and the squash `63a44331fa` has no body.
- **The FauxVkDB rows (D11.22–D11.24, D11.47, D11.51, D12.44, D14.x):** the database entries were not opened. Only the labels changed, and those checked against the repository's notes.

## Not reached

- **UL1–UL3:** they rest on SD and SL lines of the village encoder study (another reviewer's scope).
- **UO2, MO2, MO3:** they need the phone.
- **M13.1–M13.15, M18.2–M18.13 and O18.6–O18.8:** only their wording changed. `python3 kit/f7.py chain check` passes ("The chain holds"), so their links open. Not reread at their sources.

## Leads (from your own knowledge; not facts)

- **MD9:** GitHub runs `schedule` workflows only from the default branch. Confidence high. To check: docs.github.com, "Events that trigger workflows", `schedule`.
- **F14:** VKD3D-Proton 3.2's descriptor-heap default most likely falls back to descriptor buffers where `VK_EXT_descriptor_heap` is missing, which per STATE is every Adreno driver. Confidence medium. To check: `libs/vkd3d/device.c` at v3.2, and a probe run with VKD3D-Proton 3.2 on V30.
- **F6:** the 217 → 219 rise over two days hints that the owner's 1 Dec launches were not yet counted (a lag, or an exclusive end day). Confidence low. To check: gamenative.app, "How these numbers work".
