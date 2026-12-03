# Link 4: what should we build?

**Question.** Should there be a "Wine/Proton-like" layer for the Fold 7, one combined app, or something smaller?

**Rests on:** C1.4, C2.3, C3.1. **Leads to:** every later link (the kit and the F7 builds are the tools they use).

**Read in full:** [report 08](../research/08-claude-build-plan-fold7-runtime-layer.md), [report 11](../research/11-claude-fact-check-of-gemini-f7rk-unified.md), [kit/README.md](../kit/README.md). Reports [09](../research/09-gemini-fact-check-of-report-08.md) and [10](../research/10-gemini-fact-check-of-research-archive.md) are raw Gemini output: read them only through report 11.

In the Source column, "11, claim D6a" means report 11's own number for one of Gemini's claims (its section 3), not a line of this chain.

## Data

| ID | Fact | Label | Source |
|---|---|---|---|
| D4.1 | GameNative's source already reads thermal headroom, runs an adaptive frame-cap ladder, has a Samsung Performance SDK driver and sets task affinity without root. Report 08's "no launcher uses ADPF or thermal headroom" was wrong | [doc] (GameNative master `c1dc119`) | 11, section 4 ("Report 08 items now out of date"); 11, claims D10b and D14a; corrections log |
| D4.2 | Banana Native ships weekly releases on Stable, Hotfix and Preview channels and changed maintainer and signing key on 30 Nov 2026; GameNative merges many pull requests a week, and merged its Android 17 fix two days after a release | [doc] | 11, claim D1b; 11, section 5 ("Upstream churn") |
| D4.3 | Gemini's reports 09 and 10 are committed as received, with their claims unchecked. For 10, Gemini says it could open the archive's file list but not the files' text | [doc] (the two reports' opening notes) | 09 and 10, opening notes; [research/README.md](../research/README.md) |
| D4.4 | The `com.tencent.ig` disguise: the DroidDeck blog behind its throttling numbers gave no method, and DroidDeck issue #64 found the clamp held whatever the package name (report 11 names no device). It would also break this repository's rule against disguising the app and clash with the real PUBG Mobile | [report] | 11, claims D6a, D6b and D9b; 11, section 7 |
| D4.5 | Why four more proposals fail. Vortek: GameNative PR #2520 says its renderer "has no source in this repo", so it can be hidden but not rebuilt. PC-side prepare: Banana Native has had PC and Mac packing since v0.2.0 (8 Nov 2026). `onTrimMemory`: since Android 14 only the UI-hidden and background levels are delivered, so nothing reaches a game in front. Mesh dispatch merging: Swap2-Native's own pack/fuse switches give at most about a tenth of the mesh compute, and its hoist experiment was dropped. Triforce or HOOKSHOT-ARM NDK port: the ARM repository was archived on 21 Nov 2026, nothing supports its 35–45+ fps target, and the runners already run the game's ARM64 code natively | [doc] | 11, claims D2e, D8b, D19, D16b, D18 and D20; 11, section 7 |
| D4.6 | The SSBS fix Gemini asked to backport (Wine MR 12262) is already in GameNative's proton-wine: PR #89, switched back on by PR #123 on 8 Nov 2026 | [doc] | 11, section 1 item 2; 11, claims D3d and D11a |
| D4.7 | Report 08's starting point: every piece of a "Proton for Android" already exists and moves fast. GameNative ships Proton 11 ARM64EC with FEX, DroidDeck ships Valve-style ARM64 Proton, Winlator Ludashi 5.0 ships a native X server. What is missing is work for this phone: pacing by heat, cache warm-up, DLL routing by machine type, and measurements on it | [doc] | 08, bottom line; 08, section 1 |
| D4.8 | Report 08 compared seven options. An own launcher around an own Proton would need a launcher, presentation, input, audio, store login and updates, "months to reach parity", with no performance evidence better than patching GameNative. A patch set for GameNative needs about six focused patches | [inferred] (report 08's estimates) | 08, section 2.1, options 1 and 2 |
| D4.9 | Report 08's build items: B0 Android 17 start-up check (its top priority), B1 DLLs chosen by the program's machine type plus a pure-ARM64 preset, B2 content-pack CI, B3 FEX disk cache, B4 ADPF hints plus a cap that follows thermal headroom, B5 core pinning, B6 sync probe and B7 presentation (measure only), B8 a mesh-shader layer (dropped), B9 the adb benchmark harness, B10 a 12 GB memory profile, B11 an Android target for Triforce (2–4 months, high risk), B12 an NFL Street helper, B13 a release watcher and classifier | [doc] | 08, section 3 |
| D4.10 | Report 11 checks a third Gemini document, "F7RK-Unified", which is not reproduced in the repository; report 11 restates it as 28 numbered claims. Its scores: 55/100 as a reading of reports 01–09, 30/100 as a build plan, with 23 listed errors | [doc] | 11, opening; 11, sections 2 and 4 |
| D4.11 | An ADPF hint session takes only threads of the calling process (NDK reference). The Switch 2 runner has its own game process, and Wine and FEX run as child processes, so no one governor can sit in one process | [doc] | 11, claim D10a; 11, section 5 ("Process model") |
| D4.12 | Licences and keys: GameNative is GPL-3.0, Dolphin GPL-2.0-or-later, the Banana/Swap2 app GPL-3.0-or-later with an MIT core, Wine LGPL-2.1+, FEX MIT; a combined APK would have to be GPL-3.0. With separate apps only GameNative needs our fork and our key | [doc] | 11, section 5 ("Licences", "Signing and saves") |
| D4.13 | A GameNative fork found that on a Galaxy S24 the Samsung Performance SDK failed to start because its library was not declared, and the app silently used a driver that does nothing; the fix was one manifest line. Whether upstream GameNative declares it was not verified | [other] (Galaxy S24) | 11, section 4 (niceandeevee/GameNative PR #25, 3 Nov 2026) |
| D4.14 | What Gemini's document got right: FEX 2611.1, `FEX_DISKCACHE`, DXVK 3.2, VKD3D-Proton 3.1 and ntsync-android layout v10 are real. K1r0h's lazy-AFP patch measured 7.3% → 0.75% on a Snapdragon 8 Elite, in FFXIV, not GTA V, and is in neither upstream FEX nor GameNative. `NTSYNC_SPIN_ITERS=250` as a default contradicts the library's own advice that 0 stays the default | [doc]; [8E] (a Snapdragon 8 Elite device, not named) for the lazy-AFP figure | 11, section 1 items 3 and 4; 11, claims D11b, D12a, D12b, D12d and D13a |
| D4.15 | Report 11's ranked build list: 1 the benchmark harness; 2 fork hygiene in GameNative (uploads off, Optimize off, Vortek hidden, PR #2520); 3 the Samsung SDK check; 4 a cap ladder on divisors of 120 Hz that steps down on heat; 5 a GTA V profile with an A/B matrix; 6 an Ocarina profile; 7 a memory-map investigation; 8 a PC-side NFL helper; 9 an on-device FEX cache workflow; 10 DLLs by machine type. Its first task is the harness and A/B tests "before writing any more code" | [doc] | 11, section 6; 11, section 1 item 10 |
| D4.16 | Report 11's targets for a bare phone over 20–30 minutes: GTA V Legacy 30 (40 a stretch), Ocarina 30 in light scenes with a 20 cap outdoors, NFL Street 60. None was measured on a Fold 7: the grades are "extrapolated", "measured elsewhere (Adreno 830 and 840 phones)" and "unknown" | [inferred] | 11, section 1 item 9; 11, section 8 |
| D4.17 | The kit as built: `f7 doctor` (device baseline), `f7 classify` and `f7 plan`, one manifest per game holding settings, cap ladder and A/B tests, `f7 bench`, `f7 repeat` (passes when two runs agree within 5%, report 11's acceptance test) and `f7 ab`, a daily `f7 watch`, `f7 nfl`, and GameNative patches for caps that divide 120 Hz and step down on heat, the Samsung SDK declaration, and FEX code uploads off by default | [doc] | [kit/README.md](../kit/README.md), opening and "Commands"; [kit/gamenative/README.md](../kit/gamenative/README.md) |
| D4.18 | The kit's README lists no content-pack CI and no DLL choice by machine type. It names as not yet measured on a Fold 7: every frame-rate target and the Samsung SDK's effect | [doc] | [kit/README.md](../kit/README.md), "What is checked and what is not" |

## Logic

| ID | From | Therefore |
|---|---|---|
| L4.1 | C1.4, D4.1, D4.7 | The work is patches to existing apps plus a small kit around them, not a new layer |
| L4.2 | D4.2, D4.12 | One combined app would mean rebasing three fast-moving trees, plus Dolphin, every week, each rebase a risk to the frame rate, and it would raise a licence question that separate apps avoid: keep a thin shell and let each app update on its own |
| L4.3 | D4.3, D4.10 | Nothing from Gemini is acted on until checked against its source; report 11 is that check |
| L4.4 | D4.4, D4.5, D4.6 | Each of those proposals is either already done upstream, impossible, or without evidence: do not build them |
| L4.5 | C1.4, D4.7, D4.8 | Report 08's choice: a patch set for GameNative, a pure-ARM64 preset and Android-native runners for the console games; an own Proton shrinks to content-pack CI; DroidDeck is tested, not rebuilt |
| L4.6 | D4.1, D4.11 | Report 08's governor (B4, B5 of D4.9) becomes patches inside GameNative's own cap and power code, not a new module. Each app paces itself; what is shared is a small policy, one profile per game |
| L4.7 | D4.13, D4.14 | The real options go in as checks and per-game A/B tests, not as defaults |
| L4.8 | D4.9, D4.15, D4.17, D4.18 | The kit follows report 11's order. Built: the harness (08 B9; 11 item 1), the watcher and classifier (08 B13), the NFL helper (08 B12; 11 item 8), the game profiles as manifests (11 items 5 and 6), and GameNative patches for item 2 in part (uploads off) and items 3 and 4. Not in the kit: pack CI (08 B2), DLLs by machine type (08 B1; 11 item 10), the Triforce target (08 B11, rejected in D4.5) |
| L4.9 | D4.15, D4.16 | No target is measured on the phone, so measuring comes before more building |

## Conclusions

| ID | Conclusion | Status |
|---|---|---|
| C4.1 | Architecture: a thin shell plus separately updated apps (GameNative, Banana Native, Dolphin, native ports) | Holds; a standing decision |
| C4.2 | Do not build: a new Wine, Proton, JIT or translator; a `com.tencent.ig` disguise; a Triforce or HOOKSHOT-ARM port; a Vortek rebuild; an `onTrimMemory` profile; a mesh dispatch merge | Holds; a standing decision |
| C4.3 | Build the kit: the `f7` command line, one manifest per game, a no-root benchmark with A/B | Built; its tests pass (the count is in STATE.md). Its floor verdict came from C7.6 |
| C4.4 | Patch the apps where the phone shows a need: F7 Wine, GameNative F7 patches, Banana Native F7 | Built; results in links [6](06-ocarina-picture-and-build.md) and [8](08-gta-v-on-the-phone.md). The GameNative F7 patches have no recorded run on the phone (STATE) |
| C4.5 | Measure before building more: the harness and A/B runs come first | Holds; no cool-start measurement exists yet (C5.1, O9.2) |

## Changed by later links

- Report 08 and 11 assumed Android 17; the phone runs Android 16, D5.1. So report 08's top item B0 and report 11's "take PR #2520" do not apply to the phone until it is updated (L5.8; corrections log, FPS 06).
- "GameNative's adaptive cap and Samsung SDK driver are ready to use": on a Fold 7 they start switched off and no gain is measured (FPS 04). The library declaration of D4.13 matters at most for the Play build (corrections log, FPS 02 and 04).
- "A heat step at headroom 0.85" (08 B4; 11 item 4): 0.80 until the phone's thresholds are read, L5.6, C5.3.
- Report 08's GTA V setup (section 4.1) capped at 40, called the game's VSync Half a 30 fps lock, used bypass charging and told the reader to stay off Enhanced. Now: cap 30 with the adaptive cap off (C7.3); VSync Half is half of whatever rate the game presents at (D7.8); play unplugged (C5.1); Enhanced is the route to try next (C8.4).
- Report 11's A/B items "ntsync off" and "keep GameNative's FEX caches local-only" (items 5 and 9 of D4.15): leave ntsync on (D7.7, L7.5); the app has no local-only cache mode (corrections log, FPS 04).
- Report 11's Ocarina items: the caps "60/30/20/15" and a 24 fps step are replaced by D7.1; "Keep GPU clock up" stays off (C5.2); the one speed profile became two profiles (C6.2); the memory-map owner it called unproven was measured and its fix is in the F7 build (C6.1; corrections log, FPS 06).
- The targets of D4.16: Ocarina's 20 outdoors needs moving air or a cooler for 30 minutes (C5.4, C7.1).
- Banana Native's address in reports 08 and 11 (`moceure`) moved on 30 Nov 2026 (corrections log, objects study).
