# Objects: every object and item drawn in Ocarina of Time on Banana Native

Research compiled on 2 December 2026. How to make every object and item in the Nintendo Switch 2 *The Legend of Zelda: Ocarina of Time* (title ID `0400486024DEC000`, update 2.0) show properly on **Banana Native**, the Android runner, on a **Samsung Galaxy Z Fold 7** (Snapdragon 8 Elite for Galaxy, Adreno 830), in normal gameplay:

- no pop-in;
- no flicker;
- no objects turning gold and then back to normal.

It follows [report 06](../research/06-switch-2-games-natively-alongside-windows-stack.md) and [report 07](../research/07-closing-open-challenges-banana-anka.md), which chose Banana Native on the Fold 7's own Qualcomm driver and tuned it for speed. This folder tunes it for a correct picture instead.

## Bottom line

**What to do now:**

1. **Turn on Keep cave walls (Qualcomm).** It is under Game settings › Game › Game options, or in the in-game panel. It fixes the best-documented cause of objects vanishing on the Fold 7's driver: walls, rocks, roots, trees and fences disappear or blink because Qualcomm's driver reads some occlusion counts as 0. It is off by default and expensive on current builds (Hyrule Field 20 → 12.5 fps on an Odin 3, the closest measured phone). The next release makes it cheap (about 16 fps there).
2. **Build the whole shader library before playing.** Tick "Also build all shaders now" at Prepare, or tap Build all on the game's page; it takes about 15–20 minutes on the phone **[E]**. By default Banana translates missing shaders while you play, and until each one exists its objects are not drawn. Ocarina needs several sessions before that pop-in stops.
3. **Warm the pipeline cache, then turn Background pipelines off.** Stay on the System driver. Let the "Compiling shaders" screen finish (Preview builds) and visit the places you play once. Then set Background pipelines Off for normal play. With it on, a draw whose pipeline is still compiling is skipped. The object is then missing, or its shape shows the sky, fog and bloom behind it. That is the most likely cause of objects briefly turning a bright colour and then back to normal.
4. **Keep the rest at full detail.**
   - Keep these at Auto: Draw distance, Foliage distance, Shadow range and Model detail distance. Lower values cut scenery off and make it pop in on purpose.
   - Turn Full vegetation on.
   - Leave Hidden layers off (the "Speedhack") off.
   - Keep the Upscaler on SGSR 1.
   - Keep RAM saver off.
   - Use a 30 fps cap.

   The full table for the 12 GB and 16 GB models is in [03](03-settings-profile.md).
5. **Pick the build knowingly.** Stable v0.3.54 is v0.3.51's code. Preview v0.3.55-preview adds the "Compiling shaders" hold and a fix for speckled grass in Hyrule Field. The fixes merged since 30 November reach players only in the new maintainers' first release. They include the cheap Keep cave walls spacing, a 200 ms wait instead of skipped draws, and a cache save before Android kills the game, which was seen on a Fold 7. That release comes at least two weeks after 28 November and installs as a new app. Back up saves first.

**About the gold flashes:**

- No Banana Native report describes objects turning gold and back on Qualcomm's driver. The ranking in [02](02-gold-flash.md) is therefore built from mechanisms that produce bright, wrongly coloured objects.
- First rule out the game's own gold: Gold Skulltulas, golden webs, the Echo Gem, sunbeams, Navi's light, opened chests.
- If it happens only the first time something is seen, it is warm-up (steps 2 and 3 fix it).
- If it comes back at the same spot every visit, and only on the System driver, it is most likely a Qualcomm driver fault that draws an object with another object's data. The fix, pull request #661, is not merged. Until then only the slower Turnip driver avoids it.

**What settings cannot fix today:**

| Fault | Fix | State |
|---|---|---|
| Sky-coloured shards and colour flips | PR #661 | Not merged |
| Untextured or flat-coloured NPCs and awnings | Issue #267 | Open |
| A white cloud at the Kokiri Forest exit | PR #662 | Not merged |
| Characters' clothes changing colour with distance | Tracker #546 | Untraced |
| A shader-translation fault that turned the whole frame white and gold in another runner on the same GPU | Not ported to Banana | Banana still has the faulty code |

These need changes in Banana Native, listed in [05](05-upstream-work.md). No one has yet reported Ocarina's visuals from a Fold 7, so a report made with the method in [04](04-test-and-diagnosis.md) is new information for the project.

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

- **Primary sources.** Research sweeps read Banana Native's own primary sources at [git.eden-emu.dev/Wick3dPhant0m/BananaNative](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative). The project moved there on 30 Nov; the old `moceure` links redirect. Sources covered:
  - Ocarina's game note and profile;
  - the rendering, objects, shaders and memory references;
  - the settings tables and the wiki;
  - about 40 issues and pull requests;
  - every release from v0.2.0 to v0.3.55-preview;
  - the code, where docs were silent.
- **Wider sources.** The sweeps also read the sibling Android runners (Swap2-Native, DroidPlay, Anka Native, Hokkaido, nxnative, nx2android), the PC recompiles of the same game build (Hookshot, HeyListen, Longshot, ReLink, NX2navi/Triforce), yuzu and Eden, and console reviews and guides.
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
  - Nothing here was measured on a Fold 7. Most numbers come from an AYN Odin 3, the closest phone measured (same chip, same 512.800 Qualcomm driver branch, but fan-cooled).
  - Videos and screenshots attached to issues could not be viewed.
  - Console footage was not compared side by side.

Labels: **[M]** measured (source named), **[E]** estimate, **[U]** unverified.

## Ground rules

This folder holds original notes only. It contains no game files, shaders, pipeline caches, packs, keys, firmware or APKs. Shader hashes and switch names appear only as identifiers already published in Banana Native's own documentation, so a reader can match them to a log. Banana Native is GPL-3.0-or-later; its docs are linked and paraphrased here, not copied.
