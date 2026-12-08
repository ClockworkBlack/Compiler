# Banana Native F7

> *Corrected 3 Dec 2026:* 10 statements below were overturned by later work; each is marked where it stands. *Changed 4 Dec 2026:* build 5 drops patch 0005 (the floor that follows the frame) for upstream PR #710 (the floor off by default on this kernel); the rows say where.

A build of [Banana Native](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative) (GPL-3.0-or-later) for the Fold 7: the official release named in [`pins.env`](pins.env), plus the upstream fixes in [`picks.tsv`](picks.tsv) and our own patches in [`patches/`](patches). It installs next to the official app as **Banana Native F7** (`dev.nxnative.android.f7`), with its own storage. No game files are in this folder or the APK.

## What this build adds to v0.3.54

| Change | From | Why |
|---|---|---|
| Keep cave walls closes the depth pass at only every 3rd occlusion report (`occlusion_split_every 3`, `DM_VK_OQ_SPLIT_EVERY`) | upstream PR #629 (merged 30 Nov 2026), both commits | v0.3.54 splits at every report: on an Adreno 830 Hyrule Field drops from 20.1 to 12.5 fps. At every 3rd report the scenery stays put (0 drop-outs in 32 and 30 screenshots). Against every 4th it costs about 1 ms; against no split it is 11-15 % fewer fps in the village and the field on an Odin 3 (20.0 -> 17.8 at every 4th, 20.1 -> 16.2 at every 3rd), and on the Fold 7 its passes took 36-42 ms of encoder CPU in dense frames. *Corrected 3 Dec 2026 ([the build 3 analysis](research/2026-12-02-build3/dossiers.json), the checks of S5 and SL6; upstream's cave-geometry tables):* against no split the Odin 3 lost about 10 % at every 4th report (village 20.0 -> 17.8, field 20.1 -> 18.2). The field's 16.2 at every 3rd comes from a separate sweep on a warm phone, so 20.1 -> 16.2 is not a like-for-like pair, and the village was not measured at every 3rd |
| Keep cave walls **on by default** with Qualcomm's driver (a `recommend` row; your own choice wins) | our patch `0002` | The Fold 7 runs Ocarina on Qualcomm's driver, where rocks, walls and trees otherwise blink out. Under test on the Fold 7's older driver (0x80320027, every published measurement is on 0x80320048): the A/B below decides whether it stays on by default |
| `DM_VK_HOSTMEM_ARENA`: the Qualcomm driver's memory blocks from one arena (on by default on Qualcomm) | upstream PR #776 (merged 1 Dec 2026) | Long Ocarina sessions end at the memory-map limit (about 65,530). With it, an Adreno 830 was at 45,498 maps after 185,000 frames instead of 56,846 after 144,000, same frame rate |
| `DM_VK_PUSH_AFTER_SET`: a workaround for Qualcomm's driver reusing push descriptor state (on by default on Qualcomm) | upstream PR #661 (open, not merged yet) | White, yellow and blue shards inside Kokiri Forest on Qualcomm's driver. Gone on an Adreno 830, GPU time unchanged |
| `t_android_auto` updated for #776 and #661 together | our patch `0001` | Each PR's test expects only its own new rule |
| Bounded pipeline waits: a draw waits at most 200 ms for its background pipeline (`DM_VK_PSO_WAIT_MS`), and one frame's waits share 100 ms (`DM_VK_PSO_WAIT_FRAME_MS`); slow background pipelines save the cache | upstream commits `d4f981c9`, `f744687a`, `0b97da12`, `7a62dac9` (24 Nov 2026, merged after v0.3.54) | On the Fold 7, Ocarina's first save load from a fresh cache built its first frame's pipelines on the frame path: one frame took 35.7 s, and a crash lost what it had built. *Corrected 3 Dec 2026 (chain D5.12; [report 12, 01](../research/12-fold7-heat-fix/01-log-analysis.md), section 8):* not a crash: the log stops without a crash or GPU-hang line. Android closed the app after that frame, during which it had gone to the background, with 1,554 MiB available and 2,324 MiB of the game in swap; that memory was the cause is [inferred] |
| Fewer compiles at once when memory is short: `DM_VK_PSO_MEM_KEEP_MB` (2048) keeps memory back before a second compile starts, and `DM_VK_PREWARM_MEM_MB` defaults to 4096 | our patch `0003` | Same crash: two compiles and extra prewarm threads at 2.4-2.8 GB available while other apps held 7.4 GB in zram; 2.3 GB of the game went to swap and Android closed it. *Corrected 3 Dec 2026 (chain D5.12):* the same close as in the row above, not a crash; that memory caused it is [inferred]. Phones with 6 GB or more free compile as fast as upstream |
| Graphics pipelines prewarmed before compute ones, one known-long compute compile at a time (`DM_VK_PREWARM_ORDER`, `DM_VK_PREWARM_HEAVY_LANES`) | upstream PR #697 (merged 30 Nov 2026), both commits; patch `0004` adds its test's Makefile rule | On an Odin 3 (Adreno 830, fresh cache): worst frame after a scene opens 11.2 -> 4.6 s, pipelines made on the frame path 157 -> 59, warm frames unchanged. Matters on first visits to new areas |
| The GPU clock floor is off by default on this kernel: with `DM_VK_GPU_FLOOR` unset it is 0 (the driver's governor) where the floor is the KGSL constraint on a host-DCVS kernel, as on the Fold 7 with Qualcomm's driver; the game's page (tap its tile) › Performance › Speed › **Keep GPU clock up** turns it back on at 100 | upstream PR #710 (merged 30 Nov 2026, closes #683), its floor and docs only | On this kernel any floor above 0 is the highest clock the system allows. Builds 3 and 4 had our patch `0005` instead, a floor that follows the frame: it let the title and menus go to the governor, but sat at 100 % in every play window of the 3-4 Dec runs [F7], as upstream's #683 found on other phones, because the frame's span it judges includes the CPU's recording, so a frame the CPU makes late always looks like one the GPU needs to hurry. In the village the GPU was busy only about 58 % of each frame. *Changed 4 Dec 2026: patch 0005 withdrawn, PR #710 picked (build 5).* Untested on the Fold 7: the first cool session on build 5 should note the GPU MHz in play against build 4's, and if the game sticks at a low frame rate after a menu, turn Keep GPU clock up on |
| Mesh arenas start at 32 MiB, and once a submission runs out, every arena is made the size it needed (`DM_VK_MESH_EMU_START_MB` 32, `DM_VK_MESH_EMU_SHARE_MB` 64) | our patch `0006` | A submission that runs out of arena draws none of its later mesh draws for a frame: 1, 5 and 4 such submissions in the three Fold 7 sessions (asks of 21-46.7 MiB). On those asks the new sizes leave 0, 1 and 1 (2 in the second session if its two largest were in flight together). Costs 96 MiB more at the start, up to 288 MiB more after the first big ask |
| An "occlusion flips" line every 5 s and an opt-in zero hold (`DM_VK_OQ_HOLD`, off) | our patch `0007` | Tells false zeros (an object that was counted visible reads 0 at a still camera) from real occlusion on this driver, which no published fix was measured on; the hold is one of the A/B sliders |
| Uniform words read as the GPU will see them (`DM_VK_RD_GW`, on) | upstream android HEAD (PR #772's series), our patch `0008` | Draws after the extra pass breaks of Keep cave walls resolved buffer addresses and texture handles from stale words; upstream fixed walls missing for a frame with it |
| The ground mist's NaN colour written as 0 (`fs_nan_zero`, `DM_VK_FS_NAN_ZERO`) | upstream PR #662 (open), hand port, our patch `0009` | The white cloud that flashes over the ground at the Kokiri Forest exit (0.6-0.8 % of the picture saturated before, 0 after, on an Odin 3); also the configuration PR #629 counted clean |
| The panel's refresh rate read live in gameplay; two opt-in panel switches (`DM_VK_FRAME_RATE_COMPAT`, `DM_VK_FRAME_RATE_TOUCH`) | our patch `0010` | The logs showed a stale 120 Hz after the first 300 presents; the switches test whether the panel follows the 30 fps request in touch play |
| Battery temperature and charging state in the overlay's throttle line | our patch `0011` | Every session so far started hot (thermal status 2, 3, then 4); the logs had no battery or charging line. *Corrected 3 Dec 2026 ([the Ocarina manifest](../kit/manifests/oot-switch2.json), results, 2 Dec):* until 2 Dec. That day's session on build 4 started at thermal status 0, though warm (headroom 0.72, 8 GB in swap), and its record gives the battery (33 °C) and charging (plugged in by USB) at the start |
| Four live test sliders in the in-game panel (Cave walls split spacing, Dynamic state resend, Drop stale LRZ depth, Hold occlusion zeros) and a 25 % foliage stop | our patch `0012` | Each A/B arm is a slider move at a fixed camera, no restart |
| Keep cave walls' real cost in its description | our patch `0013` | 2-4 fps outdoors on a fan-cooled Adreno 830 and up to 40 ms of CPU a frame on a hot phone, not "about 2 fps" |
| A notice at a start on a warm phone: with thermal status 2 or more, or a headroom of 0.85 or more, the start shows the readings, follows them every 2 s and says when the phone has cooled; **Start anyway** is always there (`DM_START_HOT=0` leaves it out). Every start's log gets a `[nxlaunch] heat at start:` line | the launcher part of [report 12](../research/12-fold7-heat-fix/04-build-changes.md)'s governor, our patch `0014` | All three Fold 7 sessions of 1 Dec started hot (status 2, 3, then 4), and nothing said so before the start. The governor's host parts are not taken: patch 0005's floor already covers menus (*corrected 4 Dec 2026:* build 5 replaces it with PR #710's floor, off by default, which covers menus and play), a held prewarm moves compiles onto the frame path, and a 20 fps step locks nothing below 20. *Corrected 3 Dec 2026 ([the Ocarina manifest](../kit/manifests/oot-switch2.json), results, 2 Dec):* the floor covers the GPU clock in menus, not their heat as a whole. On build 4 the 2 Dec session still reached thermal status 2 at the title and menus, heated by the prewarm compiles (45 % of the CPU time), the USB cable and swapping, which the floor does not touch; the one-off warm-up and a cool, unplugged start deal with those. *Corrected 3 Dec 2026 (chain D5.4, D5.27; [report 12, 01](../research/12-fold7-heat-fix/01-log-analysis.md), section 8):* "locks nothing" holds for the 23:20 session of 1 Dec, which stayed under 20 fps at thermal status 3 (17.9 at most); the 08:05 session ran a median 20.7 fps at status 3 [F7], so there a 20 fps step would have had a little to hold. Patch 0015's Automatic settings (the next row, off by default) now give that step while the phone is warm |
| **Automatic settings** (Settings › Display › Automatic settings, **off by default**; *corrected 3 Dec 2026*: it sits under Display, chain D18.21): in an open area (1,800 draws a frame or a GPU busy median of 28 ms, 10 s in a row) or while the phone is warm (thermal status 2, headroom 0.85, or the GPU cap cut below 85 %) the frame step holds 20 fps; in Ocarina's open areas Draw distance goes to 150 (80 while warm) with Fog at the cut Light. Your own settings come back after 30 s of calm; a distance or fog you set lighter is never overridden (`DM_VK_ADAPT`) | our patch `0015` | The research's "which settings to use when" ([objects/README.md](../research/objects/README.md)), done by the app. Off by default so test runs keep the settings as set |
| **The battery on the five-second pace line** (from 5 Dec 2026, always on): every 2 s while the game is on screen the launcher reads the battery's level, temperature, voltage, status and plug, and Android's `CURRENT_NOW`, and the pace line ends `; battery 78 % discharging, unplugged, current_now -523000, 3870 mV, 31.4 C` (`(N s old)` when stale). `current_now` is logged raw: its sign and unit on the Fold 7 are unchecked (chain D7.37). `f7 heat log` sorts each GPU cap cut by what moved with it: the heat, the current, both, a charger change or unclear | our patch `0016` | The pace line's GPU cap (`max_gpuclk`) shows every limit at once: the kernel's GPU cooling device, which Samsung's S25 and S25+ trees move only at an SoC overcurrent trip, three battery current-limit levels, a PMIC at 95 °C or 78 °C (chain D11.49; the Fold 7's tree is unread), and PM QoS votes such as Samsung's own cap, which held a Galaxy S25 at 222 MHz with every cooling device at 0 (D11.10). The line had only the heat beside the cap; with the current beside it a cut can be read against both. Not yet built or run |

Left out on purpose: shader, translator and code-rewriter changes (they make the app ask to Prepare again); #523 (mesh look-ahead across render conditions: about 1 ms, a flicker risk) and #525 (Turnip only). PR #620 (an arena per batch) is held back: patch 0006 removes most arena overflows first, and #620 is the fallback if its memory cost shows in the image cache. PR #655 (pause Prepare while a game runs) is not needed here: the launcher updates shaders by itself only when the pack's library is older than the app's, and every F7 build's pack-fit check rules that out.

## Your prepared game keeps working (no new Prepare)

Banana Native decides whether a pack is current with two keys, computed from the packer tools inside the APK:

- **Code** (`<module>.android.key`, `scripts/pack_android.py` `rewrite_keys`): the rewriter files in `dm/tools`, the game's module, the profile's `patches.py`, and only the `build` and `fps_decouple` rows of `game.tsv`.
- **Shaders** (`v-<DMSH_VK_CHAIN>` and `inputs.tsv`, `dm/gfx/tools/dmsh_chain.py`): the chain version, the profile's shader tables, and only its `nvn_*` and `shader_*` rows.

The picks and patches change the host (`dm/gfx/vk_android`), the profile reader (`game.py`), two `game.tsv` rows that neither key reads (`occlusion_split_every`, a `recommend` row), and the switch lists. Every build runs [`scripts/check_pack_fit.py`](scripts/check_pack_fit.py), which compares every input of both keys between the official v0.3.54 APK and ours and fails the build if one differs. It also compares the whole APK entry by entry (`apk-compare.txt`), and the packer libraries are copied from the official APK byte for byte.

## Install

1. In the **official** app: Ocarina's page › **Saves** › **Back up saves** (to `/sdcard/Switch2/save-backups`), then **Storage** › **Export pack…**.
2. Install the F7 APK. The official app stays installed.
3. In **Banana Native F7**: **Add game** (the same dump), game page › **Storage** › **Import pack…**, then **Saves** › **Restore saves**.
4. Game settings › **GPU driver**: System. *Corrected 3 Dec 2026 (Banana Native v0.3.54 (41b24b42ee, public mirror github.com/Kaoz625/BananaNative), `android/app/src/main/java/dev/nxnative/android/GameSettings.java` lines 45–48, 353, 427 and 1031–1046, `Prefs.java` lines 339–340 and `MainActivity.java` lines 1539 and 1793, read 3 Dec 2026; no F7 patch changes that page; chain D3.22, D18.12, D18.20):* the full path is the game's page (tap its tile; the app's messages call it Game settings) › **Performance** › **Speed** › **GPU driver**, then **Recommended (System)**, which picks the phone's own driver on this phone, or **System (the phone's own driver)**. **Keep cave walls (Qualcomm)** shows as on by itself once the app has checked the driver (after the first start). It is live: during play, Back opens the in-game panel, and its **Performance** section has it as a checkbox, above the test sliders.
5. Check the game's log (⋯ › **Share log**):
   - the `switches:` line has `DM_VK_OQ_SPLIT_PASS=1`;
   - `[auto]` lines show `DM_VK_HOSTMEM_ARENA=1` and `DM_VK_PUSH_AFTER_SET=1` because of driver ID 8;
   - a `driver arena:` line follows each `memory maps:` line;
   - there is no red line saying a switch is not part of this build.

**Before the first save load in F7** (its pipeline cache starts empty): restart the phone and open nothing else, and consider turning Samsung's RAM Plus off (Settings › Device care › Memory). *Corrected 3 Dec 2026 ([report 12, 05](../research/12-fold7-heat-fix/05-samsung-settings.md), section 7; [its evidence W11-10](../research/12-fold7-heat-fix/evidence/W11-hidden-heat-sources-and-cooling-down.md); [report 11](../research/11-claude-fact-check-of-gemini-f7rk-unified.md), section 3, D28c; chain D10.55, C10.5):* leave RAM Plus at its default, and record `/proc/swaps` (`adb shell cat /proc/swaps`) before the session. Off does not end compression: a Galaxy S25 Ultra kept a 3 GB zram floor with it off [8E], and Android's own guide says less swap brings its memory kills sooner [doc]. Compare default against off only once cool starts work, one change per run. The first load builds hundreds of pipelines; later ones reuse them.

The F7 app is a test build: it doesn't offer official updates, and the official app's updates don't touch it. When the new team's first release comes out, you can move to it the same way (export pack, back up saves).

**From an earlier F7 build** signed with the same key: install the new APK over it. Saves, the imported pack and the pipeline cache stay; no Prepare.

## Automatic settings (build 4)

Settings › Display › **Automatic settings**, in the Display section of the main settings page (*corrected 3 Dec 2026*, patch 0015's `MainActivity.java` hunk; chain D18.21: this named no section). It applies at the next start, to every game.

- **Off (the default):** everything stays as you set it. Keep it off for test runs: report 12's run A and the flicker A/B below.
- **On:** every 5 seconds the game reads its own draws, GPU time, thermal status and GPU cap.
  - In an open area (Kokiri village, Hyrule Field, Castle Town) it holds 20 fps and, in Ocarina, sets Draw distance Medium (150) with Fog at the cut Light.
  - When the phone warms, it holds 20 fps; outdoors and warm, Draw distance goes to Short (80).
  - After 30 s of calm it gives your own settings back. Your frame rate cap is never changed, only held lower for a while.
- **To see what it did:** the log has one `[vk] automatic settings:` line per change, with the reason.
- **For one game only:** `DM_VK_ADAPT=0` (or `=1`) under that game's Extra environment wins over the switch.

## Heat and frame rate on the Fold 7

The three logs of 1 Dec 2026 all started hot (thermal status 2, 3, then 4) and the phone set the clocks, not the app: at status 3 the GPU got 443-607 MHz in
gameplay and Kokiri ran 6-18 fps; at status 4 it got 160-222 MHz: 3.8-6.8 fps while a scene loaded, then 2.8-4.6 in the 3D scene. Dense village views need 45-63 million GPU cycles a frame, 2.5-4 times what
30 fps allows at the clocks this phone holds without a fan, so a steady 30 is reachable in menus, interiors and light views on a cool phone, not in dense outdoor
views. What helps most, in order: start cool (case off, not charging, nothing else open, a rest between sessions), Foliage distance Lowest (25%) in Kokiri,
Draw distance Medium or Short with Fog Light in Hyrule Field and Castle Town, and a clip-on cooler for long play. Build 3 stops holding the GPU at its top clock
in menus and loading (patch 0005). *Corrected 4 Dec 2026 (the 3-4 Dec runs, chain-inbox RL8):* in play, builds 3 and 4 held it at the top
clock in every window; build 5 leaves the clock to the driver's governor unless Keep GPU clock up is on (PR #710, the first row).

## Testing the flicker (A/B)

The fences and wooden things that still flash on the Fold 7 have candidate causes this build can tell apart. At a spot where they flash, stand still with the
camera fixed and the screen recorder on, and give each step about 45 s (the log's `occlusion flips` line comes every 5 s):

1. As it is (all Auto, Keep cave walls on).
2. In-game panel › Performance › **Hold occlusion zeros (test)** › 2 reports. Then back to Auto.
3. **Dynamic state resend (test)** › Each pass. Then Auto.
4. **Drop stale LRZ depth (test)** › On. Then Auto.
5. **Cave walls split spacing** › Every 2nd. Then Auto.
6. In-game panel › Performance › **Keep cave walls (Qualcomm)** off, then on again.

Note which steps the flashing stopped or got worse in (and a screenshot of a golden flash, if one comes), set everything back to Auto, and share the log
(game page ⋯ › **Share log**). The slider moves are in the log with their frame numbers, so each step's counts can be read from it.

**A second session** (another start, cool again), at a spot where Keep cave walls matters: the thin roots at the Kokiri Forest entrance, or the canopy seen
from the path. About 45 s each: Keep cave walls on; off; then, with it still off, one at a time: Hold occlusion zeros › 2 reports, Dynamic state resend (the
value that helped above), Drop stale LRZ depth › On. Then, in a busy village view, Keep cave walls on, off, on (30 s each) for its cost. Set everything back to
Auto and share that log too.

**What decides it:** Keep cave walls goes off by default in a later build only if, at that second spot, one test slider kept the roots and canopy whole with
Keep cave walls off, judged by the screen recording (frames with an object missing); and the same slider stopped the fences flashing. *Corrected 5 Dec 2026:* the log's "lost" count is no test of the hold slider (it counts before the hold acts) nor of an object that stays gone; for Hold, look at "zeros written 1" against the zero reports. *Added 8 Dec 2026 (audit of 3 Dec, chain D6.19):* "lost" within 10 % of Keep cave walls on stays the check for Dynamic state resend, Drop stale LRZ depth and the split; the log's 300-frame line (the share of reports that read 0) is a check on the recording, not the test. Fences alone never turn it off.
The full plan, with three restart arms, is in [research/2026-12-02-build3/README.md](research/2026-12-02-build3/README.md), user action 9 and steps 14-15.

## Signing

**With your own key, off GitHub:** every build pushes its APK to the ref `refs/builds/banana-f7` (not a branch or tag). Fetch it with `git fetch origin refs/builds/banana-f7` and sign it with `scripts/sign_apk_v2.py <apk> <signed.apk> <keystore.p12>` (needs `pip install cryptography`). The script swaps in a v2 signature and leaves every file in the APK where it is. Keep the keystore out of this repository: it is public.

**Or on GitHub:** set the repository secret `F7_DEBUG_KEYSTORE_B64` (the one the GameNative F7 build uses). Without either, every run signs with a new key, and you have to uninstall the old F7 app first (back up saves first).

## Changing the build

- **Another upstream fix:** add a line to `picks.tsv` (commit SHA, a tab, the paths to take, and optionally the ref to fetch it from and the row tables to merge keeping both sides). The comment at the top of `picks.tsv` lists what can't be taken without a new Prepare; `check_pack_fit.py` catches it if it is.
- **Our own change:** put a `git format-patch` file in `patches/` (applied after the picks, in name order).
- **Another base release, more games, another name:** edit `pins.env`.

Pushing a change to this folder runs `.github/workflows/banana-native-f7.yml`.

**The build job:**
1. Checks the base tag's commit and the official APK's SHA-256.
2. Applies the picks, then the patches. A row table named in a pick's fourth column is merged keeping both sides' rows, then filtered to the pick's own rows (`scripts/union_rows.py`); any other conflict stops the build.
3. Hands the patched source over on `refs/builds/banana-f7-review`.
4. Refuses changes to the packer stage's sources.
5. Builds with NDK 28.2.
6. Checks the package name, the signer, each game's host library, that each switch in `CHECK_SWITCHES` is in the Ocarina host, and that the stage libraries match the official APK.
7. Runs `check_pack_fit.py` and `compare_apks.py`.
8. Hands the APK over on `refs/builds/banana-f7`.

**The host-tests job** (arm64) runs upstream's host unit tests (`HOST_TESTS`) and Python consistency checks (`PY_TESTS`, `recommend.py`), each on the plain base and on the patched tree, so a failure the base already had isn't blamed on a pick.

## Files

| File | What |
|---|---|
| `pins.env` | Upstream repository, base tag and commit, official APK and its SHA-256, NDK, games, app suffix and label, switches and tests to check |
| `picks.tsv` | Upstream commits to apply, path by path |
| `patches/` | Our own patches (`git am`) |
| `scripts/apply-picks.sh` | Applies `picks.tsv` and `patches/` to a checkout and writes the combined diff |
| `scripts/union_rows.py` | Keeps a both-sides merge of a row table to the pick's own rows |
| `scripts/stage_from_apk.py` | Rebuilds the packer stage (`android/ondevice/build.sh`'s output, a Mac-only build) from the official APK |
| `scripts/check_pack_fit.py` | Fails if any input of the pack's code or shader key differs from the official APK |
| `scripts/compare_apks.py` | Lists every APK entry that differs from the official APK |
| `scripts/run-host-tests.sh` | Builds and runs upstream host unit tests |
| `scripts/sign_apk_v2.py` | Re-signs an APK with v2, in place |
| `research/2026-12-02-build3/` | The analysis behind build 3 (heat, frame rate, flicker on the Fold 7) and the patches' reviews |
