# Link 18, page 4: Banana Native, the app: lineage, settings, licence, the key change, continued

Page 4 of [link 18](18-banana-native.md), whose first page holds the question, what the link rests on and the earlier lines. Lines here continue link 18's numbering (`python3 kit/f7.py chain next 18` gives the next free IDs) and are never moved to another page.

## Data

| ID | Fact | Label | Source |
|---|---|---|---|
| D18.220 | Banana Native F7 patch 0014's warm-start notice (builds 3 and 4; `HeatStart.java` and a `GameActivity.java` hunk) is titled "The phone is hot" from thermal status 3 or headroom 1.0, else "The phone is warm". It reads the phone again every 2 s; after 5 readings in a row under both marks (status under 2, headroom under 0.85) it says the phone has cooled and its button Start anyway becomes Start. Back ends the start; it never starts the game by itself, so an unattended start waits there unless `DM_START_HOT=0` is set. Its eight texts have only English defaults: the patch adds no translations. Refines S18.12: the notice's hot mark, its re-check rhythm and its buttons. | [doc] | [research/12-fold7-heat-fix/banana-f7/thermal-governor-design](../research/12-fold7-heat-fix/banana-f7/thermal-governor-design.md), "(a) At start: a notice, never a block"; `banana/patches/0014-Banana-Native-F7-a-notice-at-a-start-on-a-warm-phone.patch` |
| D18.221 | Banana Native F7 build 4: while patch 0015's Automatic settings hold the frame step at 20 fps, the in-game panel still shows the cap the player chose and gives no note of the hold. Patch 0015 changes no panel file (its ten files: the game and main screens, the preferences, `vka_adapt.h`, `vka_perf.c`, `hle_fpslock.c`, `t_android_adapt.c`, the tests' Makefile and two switch tables), and its comment in `hle_fpslock.c` says: "It is not the player's cap: the in-game panel's cap stays as chosen and comes back when the step is let go". v0.3.54's panel (`SidePanel.java`, lines 1194–1197 by the design note) adds a note only when a chosen 45 or 40 is held lower. The state page, `fps_step_cap`, the ADPF target and frame generation follow the hold; the signs left are the overlay's frame rate and the log line `main: automatic settings: the frame step holds at most 20 fps`. Refines D6.23: the panel keeps showing the chosen cap during the hold. | [doc] | [research/12-fold7-heat-fix/banana-f7/thermal-governor-design](../research/12-fold7-heat-fix/banana-f7/thermal-governor-design.md), "(b) Cap"; `banana/patches/0015-Banana-Native-F7-automatic-settings-Settings-Automat.patch` (file list; the `hle_fpslock.c` comment and LOG line) |
| D18.222 | Banana Native F7 build 4: no automated test covers Automatic settings' 20 fps hold. The F7 workflow's host-test job (an arm64 Ubuntu runner) runs the seven tests of `HOST_TESTS` in `banana/pins.env` (`t_android_auto`, `t_android_hostmem`, `t_android_memu`, `t_android_psogate`, `t_android_pworder`, `t_android_spvpatch`, `t_android_adapt`); patch 0015's own `t_android_adapt` includes only `vka_adapt.h`, the rule that decides when to hold, not `hle_fpslock.c`, which does the holding. | [doc] | [research/12-fold7-heat-fix/evidence/L3-what-the-runner-does-about-heat-on-android-and-a-heat-governor-for-our-build](../research/12-fold7-heat-fix/evidence/L3-what-the-runner-does-about-heat-on-android-and-a-heat-governor-for-our-build.md), "Found by the re-check"; `banana/pins.env` line 32; `.github/workflows/banana-native-f7.yml` (the host-test job, `runs-on: ubuntu-24.04-arm`); `banana/patches/0015-Banana-Native-F7-automatic-settings-Settings-Automat.patch` (`t_android_adapt.c`) |
| D18.223 | Banana Native's own test of the frame step, `t_fpslock` (it builds `hle_fpslock.c`), is not among the F7 workflow's host tests and cannot be built on its Linux runner as the tree stands: v0.3.54's `dm/host/plat/plat.h` (line 26 at the tag; evidence L3 cites line 25) stops with an `#error` except on Apple platforms and Android arm64. So the F7 build's 20 fps hold (patch 0015) was checked only locally with stand-ins. | [doc] | [research/12-fold7-heat-fix/evidence/L3-what-the-runner-does-about-heat-on-android-and-a-heat-governor-for-our-build](../research/12-fold7-heat-fix/evidence/L3-what-the-runner-does-about-heat-on-android-and-a-heat-governor-for-our-build.md), "Found by the re-check" |
| D18.224 | Banana Native v0.3.54 steps a playing movie at 30 fps whatever the frame rate cap: `fps_step_cap` in `dm/gfx/nvn/hle_nvn.c` returns 30 while a movie plays (line 2305, as the F7 heat-governor design note and the build-3 review read it), and no F7 patch touches that file. So the opening movie's half speed at a 30 cap in the F7 builds is this movie rule, and a 60 cap would most likely not cure it [inferred]. Refines D18.42: the movie's half speed comes from the base's movie rule, not from the cap; upstream's later rule. | [doc]; [inferred] (what a 60 cap would do) | [research/12-fold7-heat-fix/banana-f7/thermal-governor-design](../research/12-fold7-heat-fix/banana-f7/thermal-governor-design.md), "General"; `banana/research/2026-12-02-build3/dossiers.json` (`hle_nvn.c:2305 movie returns 30`); `banana/patches/` (no patch changes `hle_nvn.c`) |
| D18.225 | Upstream Banana Native, after v0.3.54, steps a 60-picture movie at 60 fps unless its own thermal cap is on (the F7 heat-governor design note, risk G3); the build-3 review found this host movie-rate rule in pull request #612 (commit `9f824c7d`), and the F7 builds do not pick it (`banana/picks.tsv` names neither). | [doc] | [research/12-fold7-heat-fix/banana-f7/thermal-governor-design](../research/12-fold7-heat-fix/banana-f7/thermal-governor-design.md), "General"; `banana/research/2026-12-02-build3/dossiers.json` (claim U11); `banana/picks.tsv` |
| D18.226 | Owner's Fold 7, the stored Banana Native log of 1 Dec 2026: reading the memory-map list took 15.6 ms at 6,431 maps, 78.6–83.3 ms at 11,767–13,945, 34.0 at 22,900 and 63.1–99.0 at 27,371–31,694 (each count line's `read in … ms`). | [F7] | [memory-maps/04](../research/memory-maps/04-what-to-watch-and-measure.md), section 1; `research/12-fold7-heat-fix/logs/2026-12-01-233021-fold7-oot-banana-f7.log` (the six `memory maps:` lines; lines 622 and 1181) |
| D18.227 | Owner's Fold 7, the stored Banana Native log of 1 Dec 2026: Banana Native's `vk-maps` thread was among the busiest threads of two long frames, 54 of 318 ms at frame 377 and 136 of 383 ms at frame 1662; it does not cause the long frames but competes with them when the phone is hot. | [F7]; [inferred] (that it competes) | [memory-maps/04](../research/memory-maps/04-what-to-watch-and-measure.md), section 1; `research/12-fold7-heat-fix/logs/2026-12-01-233021-fold7-oot-banana-f7.log` (the six `memory maps:` lines; lines 622 and 1181) |
| D18.228 | The kit's `python3 kit/f7.py maps log <file>` judges a Banana Native log's real map count (its `[page size compat]` lines taken out) against 65,530, or the limit the log states, or `--limit N`: OK under 32,765 (50 %), WATCH 32,765 to 49,147, DANGER 49,148 or more (75 %), exiting with code 4 on DANGER; it also says whether the F7 build's driver arena refused blocks. Refines D20.75: the verdict levels, the exit code and what to do at each. | [doc] | [memory-maps/04](../research/memory-maps/04-what-to-watch-and-measure.md), section 1; `kit/f7kit/maps.py` line 196; `kit/f7kit/cli.py` lines 23 and 1088 |
| D18.229 | The memory-map note's advice for a Banana Native session judged by `f7 maps log`: at DANGER save and restart the game (the count starts again from about 6,000) and keep the log; at WATCH in the first minutes prewarm is the likely cause, so set `DM_VK_PREWARM=0` under Extra environment. | [doc] | [memory-maps/04](../research/memory-maps/04-what-to-watch-and-measure.md), section 1 |

## Logic

| ID | From | Therefore |
|---|---|---|
| L18.38 | D6.23, D5.63, D5.91, L6.14, B18.6 | B18.6's proof run needs a light scene on a cooled phone as well as the outdoors. In run E's Link's house (thermal status 0, 29–30 fps) the Fold 7's GPU cap sat at 832–967 MHz from 03:14:34 to 03:24:59 (D5.63, D5.91), under 85 % of the highest seen (1,020 of 1,200 MHz), which is build 4's warm rule (D6.23); so with Automatic settings on the house would most likely have been held at 20 fps while it could run 29–30 (L6.14), and a 20 fps reading in a light scene with it on is the hold, not the scene [inferred]. Refines B18.6: its proof run needs a light scene, where a 20 fps reading is the hold. |

## Conclusions

| ID | From | Conclusion | Status |
|---|---|---|---|

## Settings: what can be changed without building anything

| ID | Setting | Where | Effect | State | From |
|---|---|---|---|---|---|

## Builds: what could be made, and what would prove it

| ID | Build | Rests on | Proof | Status |
|---|---|---|---|---|

## Open items: the data still missing

| ID | The missing data | How to get it | Needs | We expect | It decides |
|---|---|---|---|---|---|

## Where the detail is

| ID | Topic | Read | What is there |
|---|---|---|---|
