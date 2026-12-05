# Report 13, part 2 (Claude research): Banana Native's design patterns, the engines, and a thin launcher on top

> **Status on 2 December 2026.** [STATE.md](../../STATE.md) has what is true now; where it and this study disagree, STATE.md wins. This study builds on the architecture decision already made (a thin shell over separately updated apps; no new Wine, Proton, JIT or translator). Where this repository's own work overrules or goes further than it, the summary on this page has been brought in line and the detail files carry a *Repository note*. The points:
> - **Already in the kit.** `f7 bench` and `f7 heat` already read `dumpsys SurfaceFlinger --latency` and `dumpsys thermalservice` over wireless adb, and `f7 doctor` already runs `cmd game list-modes` for GameNative. New here: `dumpsys gfxinfo <pkg> framestats`, Shizuku as an on-phone helper, and the same probe for the other engines.
> - **Frame caps.** The contract's `f7.cap` list (20, 24, 30, 40, 60, 120) is a superset. Each engine must refuse or round what it cannot hold: Ocarina's real caps are 60, 30 and 20 only (a 24 step is impossible there), and GameNative F7's caps are divisors of 120 Hz.
> - **Heat step at headroom 0.80.** Provisional until the Fold 7's own thresholds are read (STATE.md, open item 1). *5 Dec 2026:* read on 3 Dec: light 0.8333 (40 °C), moderate 0.90 (42 °C); judging 0.80 against them is still open (STATE.md, open item 1).
> - **GameNative F7 patch 0002 (Samsung Performance SDK declaration).** Not "still needed": the GitHub Standard APK targets SDK 28, where no declaration is needed, so the patch matters at most for the Play build ([FPS 04](../../fps/04-gta-v-in-gamenative.md)).
> - **GameNative Power Control** starts switched off on a Fold 7, and pinning and per-cluster tuning are unavailable on Samsung phones (FPS 04).
> - **The ladder.** The kit already routes by content type (`kit/f7kit/routes.py`): Switch 2 games to the Banana Native runner, disc images to Dolphin, N64 ROMs to native ports, and Windows releases down the rungs native APK → Windows ARM64 in GameNative → Windows x64 in GameNative (FEX) → Linux ARM64 → stream. Section 04's single ladder simplifies that.
> - **Zelda64Recomp on Android.** The kit already tracks linkzenic/Zelda64Recomp-Android as Majora's Mask's native port. This study found only a social-media claim and labels it [lead].
> - **Dolphin 2609b** is dated 8 November 2026 in this repository (report 08). This study's 7 November comes from third-party dating.
> - **Corrected 3 Dec 2026** (each marked where it stands): 01's P6 (of report 12's heat governor only the launcher part, patch 0014, was taken) and 03's and 08's "`f7 doctor` has not run" (it ran on 2 Dec; no game-mode answer is recorded); 01's P7 (the readiness check is under Settings › Help) and 06's section 1, with this page's licence lines (the GPL also enters through the mesh drawing through compute, in every `libnxhost.so`); and this page's Recommended button (only its driver pick is gated on the driver) and Banana Native's launch surface (an exported `.Launch` alias takes `-e game` or `-e title_id`).

> Research report compiled on 2 December 2026 by Claude's research mode from public sources, at the owner's request for research on Banana Native's design patterns and the several engines a launcher would sit on, including the MIT/GPL-3.0 question. Lightly edited for this repository: split into files, first-person phrasing removed, long quotations shortened or paraphrased (licence notices are quoted exactly, because their wording matters), repository notes added, and the source list moved to [sources.md](sources.md). It uses this repository's labels ([F7], [8E], [other], [doc], [vendor], [report], [inferred], [lead]). No [F7] or [8E] measurement was taken for it. General information, not legal advice.

The shell should copy Banana Native's patterns, not its code. That means per-game packs keyed to a code hash, per-version profiles with a "Recommended" button tied to the driver (*corrected 3 Dec 2026*, chain D18.12: only its driver pick is tied to the driver; the rest applies on every phone), a frame cap that also sets the GPU clock floor, a readiness check, a one-tap log digest, and pinned upstreams applied as patch files. Each pattern should be carried through a small, versioned intent contract that the owner's own F7 builds understand. Stock engines (Dolphin, official GameNative, ports) get only a launch intent plus Shizuku or adb telemetry. The licensing premise also needs a correction. Banana Native's official APK is GPL-3.0-or-later as a whole, not "MIT plus one GPL translator". The upstream Ryujinx translator is MIT. The GPL comes from one Eglantine file in the translator and from the frame-generation code ported through Eden. *Corrected 3 Dec 2026 (Banana Native v0.3.54 (41b24b42ee, public mirror github.com/Kaoz625/BananaNative), `android/NOTICE.md` lines 22–24, read 3 Dec 2026; chain D4.23):* it also comes from the mesh drawing through compute after Hokkaido's, in every `libnxhost.so`, so every F7 APK is GPL-3.0-or-later even without frame generation ([06](06-licensing-and-legal.md), section 1).

## Bottom line

- **Borrow the patterns, keep the engines separate.** Copy these into the shell: Hokkaido-style pinned upstream + patch files + SHA-256-checked release, a code-keyed incremental "pack", per-version profiles with a driver-gated Recommended button, a frame cap that also sets clocks, a readiness check and a log digest. *Corrected 3 Dec 2026 (Banana Native v0.3.54 (41b24b42ee, public mirror github.com/Kaoz625/BananaNative), `dm/games/0400486024DEC000/game.tsv` lines 98–106, read 3 Dec 2026; F7 patch 0002; chain D18.12):* in Banana Native only the button's driver pick (and, in the F7 build, Keep cave walls) is gated, on Qualcomm's own driver (ID 8) from 0x80320000; the Performance preset and Full vegetation off apply on every phone, to settings the player has not set. Only the launch request, the profile mapping, the release watcher and adb/Shizuku telemetry belong in the shell. Clock floors, LSFG and pipeline caches have to be patched into each engine, which this repo already does for Banana Native F7 and GameNative F7 [inferred].
- **Licence correction.** Banana Native's README (2 Dec 2026) says "The Android app is GPL-3.0-or-later as a whole". The reason given is frame generation ported from Eden / lsfg-vk, and task/mesh lowering from switch2mac / Eglantine. *Corrected 3 Dec 2026 (v0.3.54 `android/NOTICE.md` lines 22–24; chain D4.23):* the NOTICE.md also names the mesh drawing through compute after Hokkaido's, which makes every `libnxhost.so` GPL-3.0-or-later. Banana Native's `android/NOTICE.md` names the GPL file in the translator: "InstEmitAmpereMesh.cs, ported from switch2mac's nx2_lower (from Eglantine), GPL-3.0-or-later". Upstream Ryujinx and nxnative are MIT [doc]. The Banana Native F7 APKs must therefore ship with complete Corresponding Source. The shell can stay MIT, because it talks to the engines only through intents and files [inferred]. Details: [06](06-licensing-and-legal.md).
- **The integration surfaces exist today.**
  - GameNative: `am start -n app.gamenative/.MainActivity -a app.gamenative.LAUNCH_GAME --es game_source STEAM --ei app_id <id>` [doc].
  - Dolphin through ES-DE: `TvMainActivity` + `AutoStartFile=<SAF URI>` [doc].
  - Peanuts Native: `-n dev.nxnative.android.peanuts/dev.nxnative.android.peanuts.Launch -e game <path>` [doc].
  - Banana Native: no documented external launch extra in the sources this pass could read; report 13 lists v0.1.1 front-end launch [lead]. *Corrected 3 Dec 2026 (Banana Native v0.3.54 (41b24b42ee, public mirror github.com/Kaoz625/BananaNative), `android/FRONTENDS.md` lines 3–19 and 106, `android/app/src/main/AndroidManifest.xml` lines 40–52, `FrontendLaunch.java` lines 29 and 99, read 3 Dec 2026; chain D18.50, O18.7):* Banana Native documents one exported alias, `<application ID>.Launch` (no intent filter), which starts a game from `-e game <.nup path>` or `-e title_id <ID>` (a game on Home): `am start -n dev.bananative.android/dev.bananative.android.Launch -e title_id 0400486024DEC000` [doc]. For the F7 build the alias would be `dev.nxnative.android.f7/dev.nxnative.android.f7.Launch` [inferred]. Untested on the phone.
  - Build the contract on these, version it, and do not wait for upstream adoption.

## What changed since report 13 (all checked 2 Dec 2026)

| Item | Report 13 | Now | Label |
|---|---|---|---|
| Lead maintainer | moceure | Wick3dPhant0m from 30 Nov 2026; `git.eden-emu.dev/moceure/BananaNative` redirects once transferred | [doc] |
| Signing key | — | v0.3.54 is "the last release signed with the current key"; the next release "installs once as a new app" | [doc] |
| Scope | Switch 2 | "Switch 1 and 2 titles"; the default APK carries experimental profiles for 87 Switch titles from Peanuts Native 0.1.9 | [doc] |
| Licence of the app | MIT code + GPL translator | "GPL-3.0-or-later as a whole (android/NOTICE.md)" (the README's sentence, which links NOTICE.md; *corrected 5 Dec 2026*, 06 section 1) | [doc] |
| Repo size | — | 2,049 commits, 62 branches, 43 tags, 37 releases, 153 open issues, 30 open PRs (fetch on 2 Dec 2026); a search snapshot the same day showed 2,100 commits and PR #812 merged 15:15 +01:00 | [doc] |
| Ocarina (0400486024DEC000) | Experimental | Still Experimental on v2.0: about 30 fps in Kokiri Forest and 50 indoors, on both the system driver and Turnip (Adreno 840 phone) | [vendor] |

## What to do next, in order

1. **Rebase `banana/` onto the first Wick3dPhant0m-signed tag after v0.3.54.** Keep the F7 package ID, which is signed with the owner's key and was never tied to moceure's key, so the handover does not hit the F7 build [inferred]. Export the official app's pack and saves before the official app updates.
2. **Add `LICENSES/` and a `NOTICE.md` to `banana/`,** and make the CI that publishes F7 APKs also publish a source tarball of the exact commit plus patches ([06](06-licensing-and-legal.md)).
3. **Write `kit/contract/`** (the `f7.launch@1` and `f7.status@1` schemas in [04](04-contract-profiles-day-one.md)) and teach the three F7-owned builds (Banana Native F7, GameNative F7, F7 Wine via GameNative) to accept it. Treat Dolphin and ports as "launch-only + adb telemetry" engines.
4. **Extend the `f7` CLI's adb telemetry.** It already reads `dumpsys thermalservice` and `dumpsys SurfaceFlinger --latency`; add `dumpsys gfxinfo <pkg> framestats`, run `cmd game list-modes` for every engine, and consider Shizuku for use on the phone without the Chromebook. This works for every engine without patching any of them.

## Files

| File | Covers |
|---|---|
| [01 Design patterns](01-design-patterns.md) | Fourteen patterns (P1–P14): what each is, how Banana Native implements it, what it buys, failure modes, origin and prior art, licence, and whether it belongs in the shell or in each engine |
| [02 The engines](02-engines.md) | GameNative and the Winlator lineage, GameHub, Banana Native and its family (Hokkaido, Peanuts Native), Dolphin, native ports, streaming: launch surfaces, config, logs, drivers, thermal controls |
| [03 Launcher and Android](03-launcher-and-android.md) | Prior art (Hokkaido, ES-DE, Daijisho), what one Android app can and cannot do to another, and the cross-app levers available through Shizuku or adb |
| [04 Contract, profiles, day one](04-contract-profiles-day-one.md) | The `f7.launch@1` / `f7.status@1` contract, a manifest@3 sketch that maps one profile onto each engine, a day-one strategy, update management and key rotation |
| [05 Shared services](05-shared-services.md) | Drivers, frame generation, the heat-governor policy, caches as packs, fold handling, diagnostics |
| [06 Licensing and legal](06-licensing-and-legal.md) | Why Banana Native's app is GPL-3.0-or-later, what that means for the F7 build, the shell's licence, a compliance checklist, legal exposure |
| [07 Bleeding edge](07-bleeding-edge.md) | October–December 2026 changes in Banana Native, GameNative, Peanuts Native, Hokkaido and Turnip |
| [08 Roadmap](08-roadmap.md) | Nine items, each marked build, patch or test, within the decisions already made |
| [Sources](sources.md) | Every source the research used |

## Caveats

- The Forgejo releases page and individual Banana Native PR pages were not machine-readable in this pass. Several PR-level facts (#32, #548, #710, the 90 s warm-up, the 0x80320000 gate, the pack/meta.json layouts) are therefore carried over as [lead].
- No [F7] or [8E] measurements were taken for this study. Every performance number is the vendor's own claim or another device's.
- Third-party sites (switch2e, lovegame.space, tech-insider, jqjo) supplied dates only where no primary source was reachable, and are labelled [report].
