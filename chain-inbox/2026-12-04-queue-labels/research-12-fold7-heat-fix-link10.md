# research/12-fold7-heat-fix, link 10: is the runner a game to Samsung, the L4 questions and nine source lists

> **Slice:** `research-12-fold7-heat-fix-link10` · **Prefix:** `TF` · **Sections:** 11 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 1 of 1 data lines (as staged: 5 of 5) (marked `src` or `repo`)

Samsung's GPU clock table for this chip is Qualcomm's reference table, unchanged but for one comment, so the steps this phone's caps land on carry no Samsung tuning. Samsung says its Light performance profile "does not affect or apply to game performance", so whether One UI classes the runner as a game decides whether that profile can do anything, and that classing is still unread. The runner's "Use fast cores" switch, which report 12 could not explain, is read here in the app's public source: it would put the replay thread on this phone's two prime cores, the opposite of run K. The nine source lists hold web addresses and dates only; every address in each was found in its evidence file.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 4. Is the runner a game, to Samsung? | [research/12-fold7-heat-fix/05-samsung-settings](../../research/12-fold7-heat-fix/05-samsung-settings.md), section 4 | TFD1, TFD2; the rest is held: the hand-added app told it "isn't a game", Game category settings, the `cmd game list-modes` check and run H | D5.53, D18.29, O11.4, D5.31, O9.8 |
| Open questions | [research/12-fold7-heat-fix/evidence/L4-where-the-runner-uses-the-cpu-and-the-cool-profile](../../research/12-fold7-heat-fix/evidence/L4-where-the-runner-uses-the-cpu-and-the-cool-profile.md), "Open questions" | TFD3, TFD4, TFO1; the memory reading is staged as HAD6, the finished warm-up as QAD11, the clock at floor 0 on the title screen as QAD10 | D5.13, D18.24, D5.27, D5.11, D18.44, D7.37, D5.31, L10.11, D6.5, D6.8, D5.7, D18.27 |
| L1: The session log of 1 December 2026 | [research/12-fold7-heat-fix/sources](../../research/12-fold7-heat-fix/sources.md), "L1: The session log of 1 December 2026" | nothing new: a list of 12 web addresses with the day each was fetched; it states no finding (one note in it is out of date: see "Corrections found") | D5.7, D5.13, D5.19, D5.25, D5.36, D5.48, D6.10, D10.24 |
| L2: The runner's GPU clock floor | [research/12-fold7-heat-fix/sources](../../research/12-fold7-heat-fix/sources.md), "L2: The runner's GPU clock floor" | nothing new: a list of 11 web addresses (the runner's pull request 710 and issues 683 and 264, Qualcomm's and LineageOS's kernel files) with dates | D5.13, D11.50, D18.23, D18.24, D18.47 |
| W1: The Fold 7 as hardware | [research/12-fold7-heat-fix/sources](../../research/12-fold7-heat-fix/sources.md), "W1: The Fold 7 as hardware" | nothing new: a list of 33 web addresses (reviews, teardowns, Samsung's pages) with dates | D5.35, D5.8, D1.11 |
| W2: Samsung's settings on One UI 8 | [research/12-fold7-heat-fix/sources](../../research/12-fold7-heat-fix/sources.md), "W2: Samsung's settings on One UI 8" | nothing new: a list of 56 web addresses with dates and, for owners' posts, the phone model; the statements staged here as TFD1 and TFD2 are quoted in evidence W2 | D5.15, D5.47, D5.53 |
| W3: Samsung's heat manager and what adb can change | [research/12-fold7-heat-fix/sources](../../research/12-fold7-heat-fix/sources.md), "W3: Samsung's heat manager and what adb can change" | nothing new: a list of 40 web addresses with dates; its note that the Galaxy S25 comment names an SM-S931B with "Adreno830v2" is staged as GD31 and XOD6 | D5.14, D5.37, D5.49, D11.10 |
| W5: Chip power and the thermal budget | [research/12-fold7-heat-fix/sources](../../research/12-fold7-heat-fix/sources.md), "W5: Chip power and the thermal budget" | TFD5 (the list's one note with a finding); otherwise a list of 28 web addresses with dates | D5.20, D11.3, D11.46, D5.9, D5.10 |
| W6: Charging and battery heat | [research/12-fold7-heat-fix/sources](../../research/12-fold7-heat-fix/sources.md), "W6: Charging and battery heat" | nothing new: a list of 38 web addresses with dates; what the battery driver's source says is staged as TED1, TED4 and TED5 in this batch's link 5 slice | D5.35, D5.53 |
| W10: Folded against unfolded, and display power | [research/12-fold7-heat-fix/sources](../../research/12-fold7-heat-fix/sources.md), "W10: Folded against unfolded, and display power" | nothing new: a list of 27 web addresses with dates; two are marked as weak reads (an archive copy of 2021 and a search summary only) | S5.2, D10.24 |
| W12: Firmware and driver state of the SM-F966U1 | [research/12-fold7-heat-fix/sources](../../research/12-fold7-heat-fix/sources.md), "W12: Firmware and driver state of the SM-F966U1" | nothing new: a list of 36 web addresses with dates and, for other owners' reports, the phone and build they came from | D3.19, D5.16, D5.17, D10.54 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| TFD5 | Samsung's GPU clock table for this chip (`sun-v2-gpu-pwrlevels.dtsi`, 1,099 lines, in the Galaxy S25+ kernel mirror `GoRhanHee/android_kernel_samsung_sm8750_pa2q` at commit `72b1dfe`) differs from Qualcomm's reference file in LineageOS's trees (`android_kernel_qcom_sm8750-devicetrees`, branch lineage-22.2, and the OnePlus tree at `d77b6851`, which are identical to each other) in one comment (line 368) and trailing spaces on lines 383 and 568. So the 15 steps from 1,200 down to 160 MHz are Qualcomm's own table for the chip, not a Samsung tuning. | [doc] | src | [research/12-fold7-heat-fix/sources](../../research/12-fold7-heat-fix/sources.md), "W5: Chip power and the thermal budget" | link 11; adds to D11.3, D11.46 and D5.20 (the steps, read in Samsung's tree); the Fold 7's own file is still unread (O10.9) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| TFL3 | As Samsung ships Qualcomm's step table unchanged, the steps carry no Samsung tuning: what differs on a Galaxy is which step the caps allow, as in the staged runs, where the cap moved between the table's steps with headroom at thermal status 0. Samsung's other changes (governor settings, KGSL code) were not compared here. | TFD5, D11.3, D11.10, QAD9 | link 11 (L11.26); link 5 (L5.26) |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| TFO1 | Whether Use fast cores takes hold on this phone (the `[nxlaunch] thread placement:` line) and what it does to heat and late frames | After run A's baseline and run K: one cool-start session with the game's page › Performance › Advanced › Use fast cores on and nothing else changed; read the log for the placement line, then compare late frames and the time of the first status change with the baseline. Expected: the line reads 2 cores at about 4,473 MHz for the replay thread and 6 for the rest, and little or no gain in frames while Samsung's cap is on (TFL2) | phone, cool start, game running | Whether the replay thread belongs on the prime cores: the other side of run K (D5.31, L10.11) |

## Corrections found

- Section 4 of the Samsung settings report guesses "An ordinary app (likely for a sideloaded APK)" without the manifest: D18.29 (read 3 Dec 2026, a day after the report's sources were fetched) found that the app declares Android's game category. Whether Samsung's Gaming Hub follows that is unread, and a lead staged in this batch's link 5 slice (TED3) says Samsung goes by package name: the guess is open, not likely.
- The L1 source list says Samsung's news page on the Fold 7 was "read only through a search summary on 2026-12-02; the page was blocked here". Evidence L1's re-check note read the page itself (published 9 Jul 2025, modified 14 May 2026) and quotes both screen sizes, so D10.24's sizes rest on the page; the list's note is out of date.
- The L4 open question says of Use fast cores that "its native source (nxlaunch) is not in the review tree". The public mirror holds it at tag `v0.3.54` (`android/app/src/main/cpp/nxlaunch.c`): TFD3 reads it, so the question is answered as far as the code goes.
- The L4 open question says "after 4 s in the background the game's RSS fell from 4,093 to 1,145 MiB" (log lines 1124, 1487). The 4.1 s is the length of the pause (lines 1229–1236); the first memory reading lies between the log's 68.7 s and 84.3 s marks (lines 1011, 1213), before the pause, and the second between its 119.7 s and 134.7 s marks (lines 1406, 1523), after the unfold (line 1469): 35 to 66 s apart, with no reading in between. The log shows the fall across the pause and the unfold, not within 4 s of the trip to the background.
- The L4 open question on the session's length ("about 4.5 minutes" against the log's 149.7 s, "Not resolved") is settled: the log's last time mark is 149.7 s (line 1593) and line 1598 reads `[nxlaunch] stopped by the user`, as evidence L1's re-check found; D5.7 already holds about two and a half minutes.
