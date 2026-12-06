# 01 · Banana Native's design patterns

> Part of the [design-patterns study](README.md) in [report 13](../README.md). Read its status box first: where this file and [STATE.md](../../STATE.md) disagree, STATE.md wins.

How to read this section: **Source** is what the research read on 2 Dec 2026. Where only report 13's claim was visible and not the file itself, the label is [lead]. The Forgejo releases page blocks automated reading (robots), and individual PR pages were not reachable in this pass. PR numbers #548, #710, #32, #629, #776, #661 and #697 are therefore carried over from report 13 and from this repo's `banana/` notes, not re-verified.

## P1. Ahead-of-time code rewrite into a per-game "pack"

- **What:** the game's NSO modules are rewritten once, so its ARM64 code runs as an ordinary Android process with no JIT.
- **How Banana Native does it:** `dm/tools/patch_nso.py --target android`. The pack lives next to the game as `<title ID>-work/android-pack`. Desktop packing uses `scripts/bananative.bat` (Windows) or `scripts/bananative.command` (Mac), which install "about 400 MB" of tools on first run [doc, README].
- **What it buys:** the first Prepare on the phone takes "about 20–45 minutes (mostly translating shaders)". Later runs reuse existing shaders and rewrite code only when its key changes, which takes a few minutes [vendor].
- **Failure modes:**
  - A dump of the wrong version. The app warns, and Hokkaido 0.7.1 added "Try anyway" packs [doc].
  - Two apps sharing one `-work` folder. Hokkaido 0.7.1 fixed a clash with Banana Native installed alongside, where "each one could resume or overwrite the other's job" [doc].
- **Origin:** d2r-mobile → nxnative (seedds). nxnative "started as a copy of its generic parts", among them the NSO rewriter and the host that stands in for Horizon [doc, nxnative README].
- **Prior art:** static recompilation in N64Recomp. Dolphin's and Steam's caches are the nearest "prepare once" analogues for the shader half.
- **Licence:** MIT (nxnative files).
- **Shell or engine:** engine. The shell can only *trigger* Prepare (an intent) and *watch* it (a status file). Mapping:
  - GameNative has no equivalent; its FEX/Box64 caches are the analogue.
  - Dolphin has none (it interprets or JITs).
  - A native port's analogue is its asset extraction (`.o2r`/OTR generation).

## P2. Code key + incremental re-prepare

- **What:** a hash of the inputs (dump version + rewriter version) decides whether code must be rewritten. Shaders are kept if unchanged.
- **How:** v0.2.0 (8 Nov 2026) brought "shader updates that keep unchanged shaders". The key's field name and file are not visible in what this pass could read [lead].
- **What it buys:** minutes instead of tens of minutes after an app update [vendor].
- **Failure modes:** a translator fix that changes output without changing the key leaves stale SPIR-V. Hokkaido's "Build all shaders now" button exists for this reason [doc].
- **Prior art:** Fossilize/Steam shader pre-caching, keyed by pipeline state; DXVK's state cache, keyed by DXVK version.
- **Shell or engine:** the *key idea* belongs in the shell. The f7 manifest should record `engine_version`, `driver_version` and `pack_key` per game, so the release watcher can say "this update invalidates your pack" before you play [inferred].

## P3. Shader translation to SPIR-V with a vendored translator

- **What:** Maxwell/NVN shaders are translated ahead of time into SPIR-V in the pack.
- **How:** `dm/third_party/ryujinx` holds Ryujinx.Graphics.Shader, Ryujinx.Common and Spv.Generator 1.3.2 (nxnative README). In Banana Native, Switch 2 task/mesh support comes "after switch2mac (azmasm), with one GPL-3.0-or-later file from Eglantine (Eden Emulator Project)" [doc]. A few fixes are adapted from nx2android (MIT) [doc].
- **Failure modes:**
  - A long first Prepare: Mario Tennis Fever needs 35,045 shaders [vendor].
  - Ocarina's first starts are slow (minutes of loading, then low fps and black frames) until the GPU driver's pipeline cache fills [vendor].
- **Shell or engine:** engine. See [06](06-licensing-and-legal.md) for the licence consequences.

## P4. Background pipeline compile + warm-up

- **What:** Vulkan pipelines are built while you play, with a warm-up screen.
- **How:** v0.3.40: "shaders are built while you play". The Linux build has `layer_watch.py` beside the host for "Quick Prepare" [doc]. The 90 s warm-up screen comes from report 13 [lead].
- **Prior art:** Dolphin's ubershaders (hybrid mode) and asynchronous shader compilation; DXVK's async pipelines and graphics pipeline library.
- **Shell or engine:** engine. The shell's part is policy: "the first session of a new pack is a warm-up session; don't benchmark it" [inferred]. Encode that in the f7 benchmark as `session_kind: warmup`.

## P5. Per-game, per-version profiles + "Recommended"

- **What:** a profile row per title ID and update version, plus a one-tap device recommendation.
- **How:** `dm/games/<title>/README.md` per game. Per the README, a game with a recommendation for your phone shows it at the top of its ⋯ page, where one tap applies it [doc]. A fork commit, "Keep profile parsing independent of aspect recommendation" (26 Nov 2026), shows that profiles and aspect recommendations are parsed separately [doc]. The `>= 0x80320000` driver gate comes from report 13 [lead]. The owner's driver 512.800.39 reports 0x80320027, which passes that gate [inferred].
- **What it buys:** Fire Emblem Fortune's Weave's profile (`dm/games/04007EF01F8AE000/game.tsv`, its `recommend` driver row), not the Orbitals note, recommends an installed Turnip on Qualcomm's own driver 512.x below 512.800, repeating the host's `qcom_old` test (`dm/gfx/vk_android/vka.h`); Orbitals' profile has no `recommend` row (Banana Native v0.3.54, `41b24b42ee`) [doc]. The owner is on 512.800, so the system driver should be tried first.
- **Prior art:** Proton's protonfixes / umu-protonfixes (per-game Python fixes keyed by game ID), Lutris installers (YAML per game), Dolphin's GameSettings INI per game ID.
- **Shell or engine:** both. The *schema* lives in the shell ([04](04-contract-profiles-day-one.md)). Each engine keeps its own native settings file, and the shell writes or suggests values.

## P6. Frame cap that also sets clocks and power hints

- **What:** the cap is not just a sleep. It also sets the GPU minimum clock and the power hint to match.
- **How:** PR #548 introduced it and PR #710 (30 Nov 2026) changed the default [lead, report 13]. The v0.3.51 notes list "frame cap heat" among their hotfixes [doc]. This repo's patches 0001–0015 extend it with a thermal governor and the Automatic 20 fps hold. *Corrected 3 Dec 2026 ([report 12](../../12-fold7-heat-fix/04-build-changes.md), the table at the top, row 4; [banana/README.md](../../../banana/README.md), row 0014):* only the governor's launcher part was taken (patch 0014, the notice at a warm start); its host part was not. The build has a floor that follows the frame (0005) and Automatic settings (0015, off by default), which holds 20 fps while the phone is warm.
- **What it buys:** Banana Native has published no measurement of joules or temperature [lead]. GameNative's equivalent shows the size of the effect: Gardiner Bryant's Retroid Pocket 6 (12 GB) article cites GameNative's developer, Utkarsh Dalal, as saying Power Control left the device running much cooler and quieter, with about 20% less power draw [vendor, via press].
- **Shell or engine:** engine. One app cannot set another app's ADPF session ([03](03-launcher-and-android.md)). The shell supplies the *policy* (`cap`, `floor_policy`, `thermal_step_at`).

## P7. Readiness check

- **What:** a checklist of what the phone is missing, with one-tap fixes.
- **How:** Settings › **Readiness check** [doc]. *Corrected 3 Dec 2026 (Banana Native v0.3.54 (41b24b42ee, public mirror github.com/Kaoz625/BananaNative), `MainActivity.java` lines 902–905, read 3 Dec 2026; chain D18.21):* it is under Settings › Help › **Readiness check**.
- **Prior art:** Steam Deck Verified's per-check results; RetroArch's core info "required BIOS" check.
- **Shell or engine:** **shell.** Most checks can be read from outside the engine: All files access, free storage, RAM, the driver version through `dumpsys SurfaceFlinger` or `vulkaninfo`, and thermal status. The shell should run one readiness check across all engines before launch [inferred]. (*Repository note:* `f7 doctor` already covers part of this.)

## P8. Log digest and issue bot

- **What:** one button shares the log, and a CI job posts a digest on each issue.
- **How:** ⋯ › **Share log** [doc]. `.forgejo/workflows` contains "Issue digest: run by hand for every open issue" (12 Nov 2026) [doc].
- **Shell or engine:** shell. With adb or Shizuku, the shell can pull `logcat --pid` and the engine's own log file, then produce one digest format for every engine ([05](05-shared-services.md)).

## P9. Pinned upstream + patch files + verified archives

- **What:** dependencies come from checked release archives, not floating branches.
- **How:**
  - Banana Native commit "Build online libraries from verified upstream release archives" (1 Dec 2026) [doc].
  - Hokkaido: `src/android/banana/upstream/`, `src/android/banana/patches/` and `UPSTREAM.txt`, "checked by SHA-256", with `-PbananaApk=<file>` for a local copy [doc].
- **Shell or engine:** the repo already does this (`banana/` = v0.3.54 + PRs + patches 0001–0015). Adopt Hokkaido's `UPSTREAM.txt` + SHA-256 convention exactly, for every engine the repo patches [inferred].

## P10. Update channels, pack export/import, save backup before update

- **How:**
  - v0.2.1: "updates from GitHub or the git.eden-emu.dev mirror".
  - v0.3.50: "weekly releases with Stable, Hotfix and Preview update channels, save backup before updates" [doc].
  - Pack export/import as one .zip [doc, Raphix91 README].
- **Failure modes:** a signing-key change forces a new install (30 Nov 2026) [doc].
- **Shell or engine:** shell. See [04](04-contract-profiles-day-one.md), update management.

## P11. Memory patterns: placed mapping, fd aliasing, file-backed pools, RAM saver

- **How:**
  - v0.2.6: "dirty-page tracking follows mprotect, mem_map_limit for every game".
  - v0.2.8: "RAM saver".
  - v0.3.43: "a RAM saver Strong level" [doc].
  - The fd aliasing used when `VK_EXT_map_memory_placed` is missing (PR #32), and the Anka Native origin, come from report 13 [lead]. This pass found no public trace of Anka Native [lead]. (*Repository note:* reports 06 and 07 cite the author's repository, EddizEge/AnkaNative.)
- **Shell or engine:** engine.

## P12. Developer switches through a file

- **How:** Banana Native has `DM_*` switches, and v0.2.8 added an "ADB control switch" [doc]. Hokkaido reads `Android/data/<app id>/files/env.txt`, one `KEY=VALUE` per line, because "Android can't pass environment variables to an app" [doc].
- **Shell or engine:** the shell can write it only through adb or Shizuku, because other apps cannot read `Android/data` on Android 11+. This is the cleanest cross-app config channel the repo already has access to [inferred].

## P13. Engine selection per game ("Auto")

- **How (Hokkaido 0.7.0/0.7.1):**
  - Game properties › **Engine**: Auto, Hokkaido or Banana Native.
  - Auto runs "on the Hokkaido engine unless Banana Native has a playable profile for it" [doc].
  - The two engines share the GPU driver (the game's own, else the global one), the save folder and the resolution scale [doc].
- **Shell or engine:** shell. This is exactly the f7 ladder: Auto picks the first route whose profile status is `playable` for this title, version and device class [inferred].

## P14. AI-written code, hand-tested

- "Most of the code was written with an AI coding assistant (Claude) and tested by hand" [doc]. The project counters the risk with a clang-tidy ratchet in CI "that only shrinks" (PR #425, 30 Oct 2026) and hardening PRs such as #718 (bounded string calls, 1 Dec 2026) [doc].
- **What to copy:** the ratchet idea, for `kit/`.
