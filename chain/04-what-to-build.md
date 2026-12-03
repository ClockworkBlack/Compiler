# Link 4: what should we build?

**Question.** Should there be a "Wine/Proton-like" layer for the Fold 7, one combined app, or something smaller?

**Rests on:** C1.4, C2.3, C3.1. **Leads to:** every later link (the kit and the F7 builds are the tools they use).

**Read in full:** [report 08](../research/08-claude-build-plan-fold7-runtime-layer.md), [report 11](../research/11-claude-fact-check-of-gemini-f7rk-unified.md), [kit/README.md](../kit/README.md). Reports [09](../research/09-gemini-fact-check-of-report-08.md) and [10](../research/10-gemini-fact-check-of-research-archive.md) are raw Gemini output: read them only through report 11.

## Data

| ID | Fact | Label | Source |
|---|---|---|---|
| D4.1 | GameNative already has thermal headroom, an adaptive frame cap, a Samsung Performance SDK driver and no-root affinity | [doc] | 11; corrections log |
| D4.2 | Banana Native ships releases weekly on three channels and changed maintainer and signing key on 30 Nov 2026; GameNative merges many changes a week | [doc] | 11, row D1b |
| D4.3 | Gemini's reports 09 and 10 are unchecked; for 10 it could not read the files' text | [report] | [research/README.md](../research/README.md) |
| D4.4 | The `com.tencent.ig` disguise has no method behind its numbers, and a measured Samsung clamp held whatever the package name | [report] | 11; corrections log |
| D4.5 | Vortek has no source in GameNative; Banana already packs on a PC; foreground apps get no memory-trim levels since Android 14; close mesh-merge experiments gained little; a Triforce or HOOKSHOT-ARM NDK port has no basis | [doc] | 11; corrections log |
| D4.6 | The SSBS fix Gemini asked to backport is already in GameNative's Wine | [doc] | 11 |

## Logic

| ID | From | Therefore |
|---|---|---|
| L4.1 | C1.4, D4.1 | The work is patches to existing apps plus a small kit around them, not a new layer |
| L4.2 | D4.2 | One combined app would always trail apps that change weekly: keep a thin shell and let each app update on its own |
| L4.3 | D4.3 | Nothing from 09 or 10 is acted on until checked against its source |
| L4.4 | D4.4, D4.5, D4.6 | Each of those proposals is either already done upstream, impossible, or without evidence: do not build them |

## Conclusions

| ID | Conclusion | Status |
|---|---|---|
| C4.1 | Architecture: a thin shell plus separately updated apps (GameNative, Banana Native, Dolphin, native ports) | Holds; a standing decision |
| C4.2 | Do not build: a new Wine, Proton, JIT or translator; a `com.tencent.ig` disguise; a Triforce or HOOKSHOT-ARM port; a Vortek rebuild; an `onTrimMemory` profile; a mesh dispatch merge | Holds; a standing decision |
| C4.3 | Build the kit: the `f7` command line, one manifest per game, a no-root benchmark with A/B | Built; its tests pass (the count is in STATE.md). Its floor verdict came from C7.6 |
| C4.4 | Patch the apps where the phone shows a need: F7 Wine, GameNative F7 patches, Banana Native F7 | Built; results in links [6](06-ocarina-picture-and-build.md) and [8](08-gta-v-on-the-phone.md) |

## Changed by later links

- Report 08 and 11 assumed Android 17; the phone runs Android 16, D5.1.
- "GameNative's adaptive cap and Samsung SDK driver are ready to use": on a Fold 7 they start switched off and no gain is measured (FPS 04).
- "A heat step at headroom 0.85": 0.80 until the phone's thresholds are read, C5.3.
