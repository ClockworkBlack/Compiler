# p1-sources: notes

167 staged lines: merged branches (MD, MO), the upstream check (UD, UL, UO), the Fold 7 kernel source (FK) and Gemini B/C as checked (BX, BT, BF, BB, BG).

Decisions are in `decisions/p1-sources.jsonl`, written by `work/p1s/gen.py`.

| Decision | Count | Detail |
|---|---|---|
| fold | 107 | 98 are written in the dry run alone. The other 9 wait on other lists' lines (part 4). |
| held | 52 | |
| hold | 8 | |
| edit | 9 | |
| mark | 28 | 2 partly replaced, 26 refined |

Dry run: 0 problems.

## 1. What STATE.md and its topic pages should now say

**GameNative F7, open item 7, the GTA V row**
- Patch 0004 has run once on the phone (3 Dec, MD1). It answered *CancellationException*: no key, and no `Fail` either.
- STATE's "only 0004 has run on the phone" already fits this. Add the answer.
- Next: rerun it with logcat (MO1).

**Full Steam client, open item 7**
- Route C ran on 3 Dec (MD2). The client updated itself to manifest 1769731672, then stopped at *steamwebhelper is not responding*.
- Next: "Restart Steam with GPU Acceleration disabled" (MO2), else route B.
- STATE's open item 7 already says so.
- Chain: C8.6's status edited, O8.1 refined.

**Banana Native F7**
- Build 5 = v0.3.54 + #710 (`024b2509`) + patches 0001–0004 and 0006–0015. Patch 0005 is withdrawn.
- The tree applies and upstream's tests pass (UD4). Build 5 is not built.
- Why: in play, 0005's floor sat at 100 % (UL1). It fixed menus only. L18.7 is partly replaced.
- #710's risk here is the governor alone (UL2). Keep GPU clock up brings the floor back.
- Build 5's first run is UO1.
- STATE.fixes.md should record that 0005 is withdrawn.

**Banana Native has no heat response on Android**
- `dm_thermal_now()` is a weak default returning -1. All 358 on-screen lines of 1–4 Dec read `thermal -1` (BBD10, BBL3).
- A 30 fps hold in the logs is the player's cap. Only Samsung's caps limit for heat.
- STATE's Ocarina row could say so.

**The Fold 7's kernel source** (new paragraph for "The GPU and its drivers", replacing "the Fold 7's own, from a mirror: inbox FK")
- What was read: the SM-F966U package of 27 Aug 2025, from a third party's mirror on archive.org. It is not the U1 build and not checked against Samsung's page (FKD1, FKO3).
- CPU caps:
  - The Fold 7's own 23-row CPU limiter table holds every logged cap pair (FKD4, FKD5, FKD19, FKL1).
  - The limiter has a user-space input (FKD10, FKL2).
  - CPU row and GPU cap step together, so most likely one user-space controller sets both, not the kernel's trips (FKD20, FKL6).
- GPU:
  - The GPU steps are bin 5's 15 (FKD6, FKD7).
  - Six GPU cooling maps (FKD8).
  - The GMU firmware's own 90 °C throttle (FKD21, FKL9, a lead).
- Thermal HAL: the phone's HAL is Samsung's, not Qualcomm's reference (FKD14, FKD15, FKL4).
- Tracing: Perfetto's `gpu_frequency` should exist on the retail kernel; the limit and busy events are compiled out (FKD18, FKL8).
- Memory and sync:
  - zram writeback is on in the Fold 7's config (FKD12). This feeds the RAM Plus item in STATE ("The phone").
  - No ntsync driver (FKD13). STATE's "`/dev/ntsync` expected no" now has a source reason.

**DXVK (STATE "DXVK on this phone")**
- On the System driver, DXVK 2.7 and 2.7.1 would refuse the adapter: they hard-require pipeline libraries, which Samsung's stock builds lack (BXD2, BXL1). 2.4.1 and 3.x do not require them.
- Whether 512.800.39 lists the extension is BXO1.

**Memory maps (STATE "The phone")**
- The map limit is 65,530 by inference only: the read is refused (MD4, MO3).
- "2.6 blocks a pipeline" is the Odin 3's figure. The Fold 7 shows 0.63–0.68 (MD6).
- The arena works: 0 refused (MD5).

**Kit (STATE.fixes.md "Kit")**
- `heat check` and `bench` read `thermal_pwrlevel` and `max_pwrlevel` (UL4). B11.1 is now built in part.
- The swap mark says close the other apps (UD14).
- New `f7 maps log` and `maps limit` (MD7).
- Report 13's three floor-test proposals are not in `stats.py` (MD12). These feed open item 5.

**Upstream, as of 4–5 Dec**
- GameNative:
  - Its README says it takes no GitHub issues (UD9). Open item 4's reports go to Discord.
  - #2246 closed unmerged; `DXVK_FRAME_RATE` is still stripped (UD10).
  - Master is at `41de9fd` with #2562 in no tag (BFD1).
- Wine rc1 still rejects a lowercase drive letter (UD7).
- Banana Native:
  - No release after v0.3.54. The newest code is the untagged `android` branch (BBD1).
  - The new key may keep the package name (BBD8). This feeds STATE open item 9.

## 2. Chain lines marked or edited, and why

**Marks other than refined**

| Line | Mark | By | Why |
|---|---|---|---|
| C16.9 | partly replaced | MD1 | "None of the five patches has run": 0004 now has. Nothing rests on it. |
| L18.7 | partly replaced | UL1 | "F7 patch 0005 is the fix" holds only for menus. `chain uses L18.7` lists C6.1, L18.8, C18.3, then S18.7 and B4.19 through them. Edits for C6.1, L18.8 and C18.3 are below; S18.7 and B4.19 rest on lines that still stand. |

**Refined (the line stands; the note points to the detail)**

| Line | By |
|---|---|
| O8.1 | MD2 |
| D7.23 | MD6 |
| L13.10 | UD7 |
| D14.38 | UD8 |
| D16.15 | UD10 |
| D8.16 | UD11 |
| D5.43 | UD14 |
| O10.9 | FKD1 |
| D10.51 | FKD4; p1-models' SD10 refines it too |
| O11.10 | FKD6 |
| D11.49 | FKD8 |
| D5.49 | FKD10; p1-models' SD10 refines it too |
| D10.17 | FKD12 |
| D11.10 | FKD16 |
| D10.33 | FKD18 |
| L5.26 | FKL1 |
| D14.4 | BXD6 |
| C14.1 | BXL1: except 2.7.x on the System driver |
| D15.16 | BTD1 |
| D17.21 | BFD3 |
| D18.3 | BBD1 |
| D7.33 | BBD2 |
| D18.41 | BBD3 |
| D18.15 | BBD6 |
| D5.25 | BBD10 |
| O10.3 | BGL1 |

**Edits**

| Line | Column | Change |
|---|---|---|
| B8.2 | status | "never run on a device" becomes "ran once on the phone on 3 Dec ... CancellationException ... (MD1)". |
| C8.6 | status | "Routes C and B are untested (O8.1, O8.2)" becomes "Route C ran on 3 Dec ... steamwebhelper ... (MD2); route B is untested (O8.2)". |
| B8.3 | build | "(it closes GitHub issues: chain-inbox, 4 Dec)" becomes "(...: UD9)". |
| B8.3 | rests on | adds UD9. |
| C6.1 | from | "L18.7" becomes "L18.7 (partly replaced)". |
| L18.8 | from | "D18.23, L18.7" becomes "D18.23, L18.7 (partly replaced), UL2". |
| C18.3 | from | "L18.7" becomes "L18.7 (partly replaced), UL2". |
| B18.8 | build | notes that #710 was picked for build 5 on 4 Dec (UD4). The line stays rejected for the rest. |
| B11.1 | status | "idea: waits on O11.2 ..." becomes "built in part (UL4): heat check and bench read thermal_pwrlevel and max_pwrlevel; no clock statistics, no min_pwrlevel; the rest waits on O11.2 ...". |

Other agents' marks on the same lines (from integrate.py):
- D10.51 and D5.49 are also refined by SD10 (p1-models). Both marks can stand.
- L5.2 is marked partly replaced by EL34 (p1-exam). I dropped my refine of L5.2 and hold MD11 as EL34's twin.

## 3. Holds (stay staged)

- **MD9:** a repository workflow fact (the pool's schedule and `POOL_ENABLED`). Nothing in the chain rests on it, and CLAUDE.md and the pool README hold it. If anywhere, STATE's Housekeeping.
- **MD13:** a pointer to the expert/ folder, not one fact. Its sections are staged one by one in the queue slices.
- **FKL7:** withdrawn by its own folder's audit. The 900 MHz map is the low-battery one, and run E's battery was 51–24 %.
- **FKO6:** answered "no" by the same audit. It tested FKL7.
- **BGD12:** says what this session could reach (no Android 17 tag on aosp-mirror). It is not a fact about the phone. BGO3 keeps the question.
- **BXO4:** decides nothing. It would only re-pin D14.42 and a quote.
- **BTO1:** decides nothing for V30, whose commit is fixed.
- **BGO4:** would only upgrade a label (LineageOS stand-in to the AOSP tag).

**Held as twins, where the choice is not obvious**

| Staged | Held as | Note |
|---|---|---|
| MD10 | RD4 (p1-phone) | |
| MD11 | EL34 (p1-exam) | |
| BXD10 | D14.49 | already folded, from VCD9 |
| BFD6 | D13.242 | already folded, from VZD7 |
| BTD4 | D12.198 | |
| BTD8 | D12.151 | |
| BTD11 | D12.155 | |
| UD3 | D18.24 | |
| UD12 | D12.66 | |
| FKO1 | FKO7 | |
| FKO4 | FKO3 | merged into FKO3 |
| BFO2 | O13.21 | |

## 4. Cross-list dependencies

**Rests on p1-phone** (must fold in the same run, or these are held back):

| My line | Needs |
|---|---|
| UD14 | RD4, RD7, RD24, RD37 |
| UL1 | RL8 (and SD1, SL1 via p1-models: held to KD1 and KL3) |
| UL4 | RD4, RD7, RO7 |
| FKL8 | RD4 |
| FKO7 | RD4 |
| MD10 | held as RD4 |

Knock-on:
- MO4 needs FKL8.
- UO2 needs UL4.
- UO1 needs UL1 and UL3.
- FKO1 needs FKO7.

**Rests on p1-models**
- UL3 rests on SD2 (held to HD47, p1-gemini2, which itself needs RD23 and RD37), SL1 and SL2.
- UL1 rests on SD1 and SL1.

**Rests on p1-exam:** MD11 is held as EL34.

**If UL1 stays held back:** the L18.7 mark is not written, but the edits to C6.1, L18.8 and C18.3 still say "L18.7 (partly replaced)". Drop those three edits in that case. Likewise, B11.1's edit names UL4.

**Twins in later lists**

p2-26 (QB lines, split from the merged-branches README) should be held as the line each duplicates:

| p2-26 line | Held as |
|---|---|
| QBD1 | MD1 |
| QBD2 | ED29 (p1-exam) |
| QBD3 | MD2 |
| QBD4 | MD3 |
| QBD5, QBD6 | MD4 |
| QBD7 | MD5 |
| QBD8 | MD6 |
| QBD9 | MD7 |
| QBD10 | D10.4 |
| QBD12 | RD4 |
| QBD13 | FKD18 / MO4 |
| QBD14 | EL34 |
| QBD15 | MD12 |
| QBO1 | MO1 |
| QBO2 | MO2 |
| QBO3 | MO3 |
| QBO4 | MO4 |

- QBD11 should be held like MD9.
- QBL1 to QBL3 are new logic; they may fold if grounded on my lines.

p2-05:

| p2-05 line | Held as |
|---|---|
| XGD2 | EL34 / MD11 |
| XGD3 | MD12 |

**Near-twin:** FKD19 is near p1-models' SD10 (17 pairs in 976 windows). FKD19 names the Fold 7's own table (from a mirror) and adds the GPU steps. Both fold; the session may prefer one.

## 5. Source errors, contradictions, and what the session must decide

**Source errors and contradictions**
- **BXD3's staged commit is wrong.**
  - maintenance5 became required with `5fa2adc9` (23 Mar 2025, in 2.7). The staged `5a4d8921` is the capability-class rewrite.
  - Folded: load_store_op_none only. maintenance5 and 6 are D14.50, already folded.
- **kit/gamenative/README.md contradicts itself.**
  - Line 24: 0004 ran on the phone on 3 Dec.
  - Lines 30–32: both F7 APKs are "Not yet run on the phone".
  - Which build ran 0004 is not recorded. MD1 names no build.
  - Fix the README (and STALE-FIXED.md) in the commit.
- **FKD20 is narrowed.** "Those GPU states occur only at thermal status 3" holds for run A only. Run E has states 5–8 at status 0 and 2. The folded text says "in run A".
- **The kernel lines are report only.** The package is not in this session. Every FK fact says "from a mirror", with the label `[doc] (SM-F966U kernel source of 27 Aug 2025, from a mirror)`. FKD1 keeps `[report] (archive.org mirror)`.
- **UD6 corrects its own commit.** b7b1cfdc's message says Classic render passes on, but v0.3.54's default is off (Prefs.java). The folded line says off.
- **Staged dates for BTD/BXD are author dates.** Folded lines say "authored" where it matters (BTD4 is held anyway).

**What the session must decide**
1. Apply p1-sources together with p1-phone and p1-models. If not, drop the edits that name UL1, UL2 or UL4, and L18.7's "(partly replaced)" edits.
2. Whether L18.7 is "partly replaced" (my choice) or fully replaced. Its first sentence (the official app holds the top clock) stands.
3. Whether the pool's schedule fact (MD9) belongs in the chain at all. It is held.
4. The kernel source:
   - When Samsung's portal answers, run FKO3. A match against the U1 build turns the FK labels from "from a mirror" to the vendor's.
   - Until then, STATE should say "from a mirror" wherever it cites FK lines.
5. FKD19 against SD10: one fact or two (see part 4).
