# Objects: every object and item drawn in Ocarina of Time on Banana Native

> *Corrected 3 Dec 2026:* 2 statements below were overturned by later work; each is marked where it stands.

Research compiled on 2 December 2026. How to make every object and item in the Nintendo Switch 2 *The Legend of Zelda: Ocarina of Time* (title ID `0400486024DEC000`, update 2.0, which is v131072; Banana's notes call the same build 1.1.1 in places) show properly on **Banana Native**, the Android runner, on a **Samsung Galaxy Z Fold 7** (Snapdragon 8 Elite for Galaxy, Adreno 830), in normal gameplay:

- no pop-in;
- no flicker;
- no objects turning gold and then back to normal.

It follows [report 06](../06-switch-2-games-natively-alongside-windows-stack.md) and [report 07](../07-closing-open-challenges-banana-anka.md), which chose Banana Native on the Fold 7's own Qualcomm driver and tuned it for speed. This folder tunes it for a correct picture instead.

## Update, 2 December: the owner's phone and the F7 build

This folder was written before the owner's own logs and before this repository's Banana Native F7 build 3 ([banana/README.md](../../banana/README.md)). Where the two differ, this section is right and the text below it describes the official app.

**The phone.** The owner's Fold 7 (16 GB, Android 16) runs Qualcomm's driver `0x80320027` (512.800.39, April 2025), by its own logs: older than the `0x80320040` this folder assumed, and older than the Odin 3's `0x80320048` on which every published fix was measured **[M, the owner's logs]**. All four logged sessions started hot.

**What the F7 build already has** (the official Stable and Preview do not):

| This folder says | In the F7 build |
|---|---|
| Keep cave walls is off by default and splits at every report | On by default with Qualcomm's driver, at every 3rd report (PR #629) |
| The sky-shard fix (PR #661) is not merged | Carried, on by default on Qualcomm |
| The white cloud at the Kokiri exit (PR #662) is not fixed | Carried, as a hand port |
| The memory-map fix (PR #776) is on `android` only | Carried |
| Graphics pipelines prewarmed first (PR #697) is on `android` only | Carried |
| Waits of up to 200 ms for a pipeline, and the cache saved after slow pipelines (described here under #660 and #659), are on `android` only | Carried, from upstream's commits of 24 November. The wait covers every draw into a target of at most 960×540 (`vka_psogate.h`), so at the Performance preset, whose 3D scene is 960×540, blended scene draws (particles, decals, overlays) wait too; the text below, which says they are always skipped, holds from Balanced up |
| Speckled or dropped mesh draws need PR #620 | Not carried. The build makes the mesh arena larger instead: it ran out in 1, 5 and 4 submissions in three sessions on the owner's phone, and each time every later mesh draw of that submission drew nothing for that frame **[M, the owner's logs]**. Which objects those were is not logged: mesh draws are grass, foliage, houses and parts of Castle Town, and the lost ones may be shadow-pass draws |
| "Compiling shaders" hold, 12 GB memory caps (#524), texture give-back (#700) | Not carried |

**What the owner sees.** With Keep cave walls on, fences and wooden things in Kokiri Forest, and some other objects, still flash; objects sometimes flash golden before returning to their correct colours; and objects pop in and out (the owner's words; there is no screenshot or recording, and no sighting is tied to one session or build). So this folder's step 1 does not settle it on this driver. No cause is proven. Two draw losses were measured in the logs: the mesh arena running out (above), and draws skipped while their pipelines compiled on a cold cache in the build without upstream's 200 ms waits (7,379 in one session before Android closed it; 62 by frame 1200 in another, as a running total), against none by frame 1800 in the build with them **[M, the owner's logs]**. The build has four live test sliders to tell the remaining candidates apart; the steps are in [banana/README.md](../../banana/README.md), "Testing the flicker", and the analysis in [banana/research/2026-12-02-build3/README.md](../../banana/research/2026-12-02-build3/README.md).

## Which settings to use when

Two sets of settings exist for this game. This folder's set draws everything (the picture profile). The frame-rate set in [FPS 01](../fps/01-action-plan.md) and [report 12](../12-fold7-heat-fix/03-runner-cool-profile.md) cuts distance to hold the frame rate and keep the phone cool. Neither is right everywhere.

**Always, in both:** System driver; Keep cave walls on; the whole shader library built; a warm pipeline cache; frame generation off; Upscaler SGSR 1; "Hidden layers off" switched off; RAM saver off on 16 GB; a start that passes the start check ([FPS 01](../fps/01-action-plan.md), section 1.1). A hot phone spoils the picture too: it compiles pipelines several times slower, so pop-in lasts longer.

| Where and when | Use | Settings that differ | Why |
|---|---|---|---|
| Houses, dungeons, menus and light scenes, cool phone | **Picture profile** | Distances on Auto, Fog at the cut off, Full vegetation on, cap 30 | These frames have room: 24–26 ms of GPU on a fan-cooled Odin 3 against a 33.3 ms budget **[M]**, and Full vegetation costs 0.3–1.7 ms **[M]**. Untested on the Fold 7 from a cool start |
| Open areas in normal play: Kokiri village, Hyrule Field, Castle Town | **Frame-rate profile** | Cap 20, Draw distance Medium (Short if the phone still warms), Fog at the cut Light | Even fan-cooled, these ran 20–22 fps at full distance with Keep cave walls off **[M]**. On the bare phone the full picture there means under 20 and more heat **[E]** |
| Open areas when the picture matters more than speed: looking around, screenshots, a short visit | **Picture profile at cap 20** | As the first row, cap 20 | Accept 20 or lower. Watch the five-second line and stop when the GPU cap falls below 1200 |
| Testing a flicker, flash or pop-in, or reporting one upstream | **Picture profile** | Everything on Auto | Reduced distances cut scenery off on purpose, which looks like the fault being hunted |
| Mid-session, when `thermal` passes 1 or the GPU cap falls | **Frame-rate profile**, or stop | Move the distance sliders in the in-game panel; they are live | Once the phone is hot the system sets the clocks, and no setting brings them back |
| First sessions after an install or a driver change (*corrected 3 Dec 2026*, chain D3.21: a change to a driver with no cache of its own yet, or to a new build of it; each driver keeps its own cache, so switching back to a driver already warmed needs no warm-up) | **Warm-up first** | Background pipelines on; prewarm left to finish at the title screen | Both profiles need the warm cache ([FPS 01](../fps/01-action-plan.md), section 2.2) |

Three details:

- **Full vegetation** applies at the next start, so choose it before the session: on for a picture session, off (as Recommended sets it) for an outdoor frame-rate session. At the one tight Kokiri spot the margin under 33.3 ms was 1.4–3.3 ms **[M, Odin 3]**; if play there steps to 20, turn it off first (*corrected 3 Dec 2026*, [chain link 7](../../chain/07-thirty-fps-floor.md), D7.33: at a 30 cap play does not step to 20; frames over 33.3 ms show late, unevenly under 30, so turn it off first if play there falls under 30).
- **Background pipelines.** This folder turns them off once the cache is warm, so a new pipeline holds the frame instead of leaving an object out. That suits the picture profile, at the price of a hitch (seconds for a new effect on an Odin 3 **[M]**). For the frame-rate profile leave them on: the F7 build already waits up to 200 ms for a pipeline before it skips a draw.
- **`DM_VK_PREWARM=0`.** Report 12 sets it only until the one-off warm-up is done; this folder says never to set it. After the warm-up both agree: prewarm stays on.

## Bottom line

**What to do now** (written for the official app; on the F7 build step 1 is already the default and step 5 is settled, see the update above):

1. **Turn on Keep cave walls (Qualcomm).** It is under Game settings › Game › Game options, or in the in-game panel. It fixes the best-documented cause of objects vanishing on Qualcomm's driver (measured on an AYN Odin 3 on the same 512.800 branch; not yet tested on the Fold 7's own driver build): walls, rocks, roots, trees and fences disappear or blink because the driver reads some occlusion counts as 0. It is off by default and expensive on current builds (Hyrule Field 20.1 → 12.5 fps on an Odin 3 **[M, Banana's game note]**). A build with PR #629 (merged 30 Nov, `android` branch only) splits only at every 3rd report, which costs less: in a later sweep on a warm phone, Hyrule Field ran 16.2 fps at every 3rd report against 11.9 at every report **[M, Odin 3]**. The new maintainers' first release should carry it, but its contents have not been announced.
2. **Build the whole shader library before playing.** Tick "Also build all shaders now" at Prepare, or tap Build all on the game's page; it takes about 15–20 minutes on the phone **[E]**. By default Banana translates missing shaders while you play, and until each one exists its objects are not drawn. Ocarina needs several sessions before that pop-in stops.
3. **Warm the pipeline cache, then turn Background pipelines off.** Stay on the System driver. Let the "Compiling shaders" screen finish on Preview; on Stable, which has no hold, wait a few minutes on the title screen before loading a save. Then visit the places you play and stay at least half a minute in each. After reaching a new area, keep playing about 20 s or press Home briefly so the pipeline cache is saved: until PR #659 ships, a low-memory kill loses slow pipelines and the same objects pop in again at every start, which was seen on a Fold 7. Then set Background pipelines Off for normal play. With it on, a draw whose pipeline is still compiling is skipped. The object is then missing, or its shape shows the sky drawn before it, brightened by fog and bloom. That is the most likely cause of objects briefly turning a bright colour and then back to normal.
4. **Keep the rest at full detail.**
   - Keep these at Auto: Draw distance, Foliage distance, Shadow range and Model detail distance. Lower values cut scenery off and make it pop in on purpose.
   - Turn Full vegetation on (Game settings › Game › Game options; next start). The Recommended card then shows Custom; don't tap Recommended afterwards, which turns it off again.
   - Leave the option "Hidden layers off" (the Speedhack) switched off.
   - Keep the Upscaler on SGSR 1.
   - Keep RAM saver off, and never use RAM saver: Strong, which reports 06 and 07 advised for the 12 GB model: Strong compiles one pipeline at a time, so pop-in lasts longer. Use plain RAM saver only if Android keeps killing the game.
   - Use a 30 fps cap.

   The full table for the 12 GB and 16 GB models is in [03](03-settings-profile.md).
5. **Pick the build knowingly.** Stable v0.3.54 is v0.3.51's code. Preview v0.3.55-preview adds the "Compiling shaders" hold, a fix for speckled grass in Hyrule Field (PR #620) and lower memory caps for 12 GB phones (PR #524), but it is labelled experimental ("may break a game"); Stable is the safe choice. The fixes merged since 30 November reach players only in the new maintainers' first release. They include Keep cave walls splitting at every 3rd report (cheaper; PR #629), a wait of up to 200 ms for opaque and depth draws instead of skipping them (blended effects such as particles, and most likely item glints, are still skipped; PR #660), and an early cache save after slow background pipelines (PR #659), so a low-memory kill no longer loses them. That release comes at least two weeks after 28 November, with its date announced first, and installs as a new app: back up saves and export the pack first, then import both into the new app.

**About items:** no source reports an item, pickup or token (rupees, hearts, chests, Gold Skulltula tokens, fairies) failing to draw on Banana. Their glints, sparkles, fairy glows, magic and fire are most likely blended draws **[U]**, which stay skipped until their pipeline exists, even with PR #660's wait; steps 2 and 3 cover them. Details are in [01 §2.9](01-symptoms-causes-fixes.md#29-items-and-effects).

**About the gold flashes:**

- No Banana Native report describes objects turning gold and back on Qualcomm's driver. The ranking in [02](02-gold-flash.md) is therefore built from mechanisms that produce bright, wrongly coloured objects.
- First rule out what the game itself makes gold or glowing: Gold Skulltulas, softly glowing trees where one hides, golden webs, the Echo Gem, Kokiri sunbeams and opened chests. Navi's light also tints nearby surfaces, but blue, green or red, not gold.
- If it happens only the first time something is seen, it is warm-up (steps 2 and 3 fix it).
- If it comes back at the same spot on every visit with a warm cache and a full shader library, and only on the System driver (check with Turnip), the leading suspect is a Qualcomm driver fault that draws an object with another object's data. The fix, pull request #661, is not merged. Until then only the slower Turnip driver avoids it.

**What settings cannot fix today:**

| Fault | Fix | State |
|---|---|---|
| Sky-coloured shards in place of objects (possibly also Link's tunic colour flips, untraced) | PR #661 | Not merged upstream; in the F7 build |
| Untextured or flat-coloured NPCs and awnings | Issue #267 | Open |
| A white cloud at the Kokiri Forest exit | PR #662 | Not merged upstream; in the F7 build |
| Characters' clothes changing colour with distance | Tracker #546 | Untraced |
| The whole frame white and gold from a lightmap-layer translation fault, seen in nx2android on the same GPU and driver branch | DroidPlay PR #147 / nx2android `5164b63`, not ported to Banana | Banana has the same code path; not yet seen or tested on Banana |
| Objects no longer drawn and the frame rate collapsing late in long sessions (memory maps run out on Qualcomm's driver) | PR #776, `android` branch only; restart the game meanwhile | Open in every release (#338, awaiting a retest); in the F7 build |

These need changes in Banana Native, listed in [05](05-upstream-work.md). The owner's flashing fences are the first Fold 7 observation of Ocarina's visuals, and a report made with the method in [04](04-test-and-diagnosis.md) is new information for the project.

## Files

| File | What it answers |
|---|---|
| [01-symptoms-causes-fixes.md](01-symptoms-causes-fixes.md) | Every known cause of vanishing, pop-in, flicker and wrong colours: what you see, why, status as of 2 Dec 2026, what to do, Fold 7 relevance and sources |
| [02-gold-flash.md](02-gold-flash.md) | The "gold, then back to normal" question: twelve candidates ranked, a step-by-step way to tell them apart, what is ruled out |
| [03-settings-profile.md](03-settings-profile.md) | The settings for a correct picture on the 12 GB and 16 GB Fold 7, what to leave alone, driver choice, first-run procedure, trade-offs |
| [04-test-and-diagnosis.md](04-test-and-diagnosis.md) | Tools in the release app, log lines, safe and diagnostic switches, test spots in the game, counting methods, how to report upstream |
| [05-upstream-work.md](05-upstream-work.md) | Fixes merged but unreleased, changes still needed (ranked), what other runners of the same game found and Banana's status |
| [sources.md](sources.md) | All sources, grouped |

## How this was researched

- **Primary sources.** Research sweeps read Banana Native's own primary sources at [git.eden-emu.dev/Wick3dPhant0m/BananaNative](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative). The project moved there on 30 Nov; old `git.eden-emu.dev/moceure` links redirect, and the older GitHub page no longer loads. Sources covered:
  - Ocarina's game note and profile;
  - the rendering, objects, shaders and memory references;
  - the settings tables and the wiki;
  - about 80 issues and pull requests (listed in sources.md), plus every issue opened from 20 Nov to 2 Dec;
  - the notes of all 37 releases from v0.2.0 to v0.3.55-preview;
  - the code, where docs were silent.
- **Wider sources.** The sweeps also read the sibling Android runners (Swap2-Native, DroidPlay, Anka Native, Hokkaido, nx2android), Banana's upstream nxnative (Mac, iPhone and iPad), the PC recompiles of the same game build (Hookshot, HeyListen, Longshot, ReLink, NX2navi/Triforce), yuzu and Eden, and console reviews and guides.
- **Merging.** About 300 raw findings were merged into 83 issues, plus 49 mechanisms from the other projects.
- **Checking.** Each issue was re-checked by a verifier told to try to disprove it from the sources. Separate passes then settled:
  - the release and pull-request state;
  - the Fold 7 settings;
  - the gold-flash ranking;
  - the on-phone test plan;
  - Banana's status for each outside mechanism;
  - the gaps left (items, the fold and cover screens, Samsung's Game Booster, long sessions).

  Many verifier corrections are folded into the text. Examples: which fix removed the white veil, which builds have which fix, and the Keep cave walls costs.
- **Limits.**
  - No Ocarina picture test has been run on a Fold 7, and this folder measured nothing itself. The Fold 7 figures come from Banana pull requests: one Ocarina pipeline rebuilt at every start after low-memory kills (PR #659), another game's 35,045 shaders built in about 14 minutes, and 10.9 GiB of RAM reported to apps on the 12 GB model. Most other numbers come from an AYN Odin 3 (same chip and 512.800 driver branch, but a later driver build and a fan). Galaxy S25 logs on driver `0x80320040` (newer than the owner's `0x80320027`; this folder first took it for the Fold 7's) add driver features and warm-start data.
  - Videos and screenshots attached to issues could not be viewed.
  - Console footage was not compared side by side.

Labels: **[M]** measured (source named), **[E]** estimate, **[U]** unverified.

## Ground rules

This folder holds original notes only. It contains no game files, shaders, pipeline caches, packs, keys, firmware or APKs. Shader hashes and switch names appear only as identifiers already published in Banana Native's own documentation, so a reader can match them to a log. Banana Native's Android app is GPL-3.0-or-later as a whole (files from nxnative keep their MIT licence); its docs are linked and paraphrased here, not copied.
