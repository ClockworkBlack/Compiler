# Link 1: which route for each game?

**Question.** Can GTA V, GTA VI and NFL Street run on the Fold 7, and by which route: recompile, translate, emulate or stream?

**Rests on:** nothing; this is the start. **Leads to:** [link 2](02-recompiled-ports.md), [link 4](04-what-to-build.md), [link 8](08-gta-v-on-the-phone.md).

**Read in full:** [report 01](../research/01-windows-pc-games-on-galaxy-z-fold-7.md), [report 02](../research/02-cutting-edge-fixes-build-vs-use-roadmap.md).

## Data

| ID | Fact | Label | Source |
|---|---|---|---|
| D1.1 | The phone: Galaxy Z Fold 7 SM-F966U1, Snapdragon 8 Elite for Galaxy, Adreno 830, 16 GB, no root | [F7] | [STATE](../research/STATE.md) |
| D1.2 | A closed-source Windows game such as GTA V cannot legally be recompiled into an Android app; a compatibility app (GameNative) runs your own PC copy, story mode only | [report] | 01, opening |
| D1.3 | GTA VI launched 19 Nov 2026 for PS5 and Xbox only; there is no PC version | [vendor] | 01 |
| D1.4 | GTA Online needs BattlEye, which Rockstar has not enabled under Wine/Proton | [report] | 02, table in section 1 |
| D1.5 | NFL Street Reborn's pre-3.0 release has been shown running in official Dolphin for Android | [other] | 02 section 5; 03, B6 |
| D1.6 | Working translation stacks exist: Wine/Proton with FEX or Box64; Adreno 830 support is in upstream Mesa since 26.1.0 | [doc] | 02 sections 2 and 6 |
| D1.7 | The stack's settings were measured on a Snapdragon 8 Gen 2, not on a Fold 7 | [other] | 02, table in section 1 |

## Logic

| ID | From | Therefore |
|---|---|---|
| L1.1 | D1.2 | GTA V can only run through a Windows translation layer, in story mode |
| L1.2 | D1.3 | GTA VI cannot run on the phone; only streaming from your own console |
| L1.3 | D1.5 | NFL Street goes through Dolphin, not through the Windows stack |
| L1.4 | D1.6 | The translators already exist and work, so building a new one would repeat finished work |
| L1.5 | D1.7 | Every frame-rate figure at this point is borrowed from other hardware and must be measured on the phone |

## Conclusions

| ID | Conclusion | Status |
|---|---|---|
| C1.1 | GTA V Legacy, story mode, in GameNative (bionic container, Proton 11 ARM64EC, FEX) | Holds. First tried on the phone in [link 8](08-gta-v-on-the-phone.md) |
| C1.2 | GTA VI: not locally | Holds |
| C1.3 | NFL Street Reborn offline in Dolphin 2609b or newer | Holds; nothing run on the phone yet |
| C1.4 | Use and extend the existing translators; do not build a recompiler or translator | Holds; a standing decision |

## Changed by later links

- "GTA V is held near 30 fps by translation" and "plan for a 40 cap": replaced by a 30 cap as the realistic target, C7.3.
- "The game's VSync Half locks 30 fps": it is half the presentation rate, D7.8.
- "The phone runs Android 16" was right here; reports 07–11 changed it to Android 17 wrongly; the phone's logs settled it, D5.1.
- "A clip-on cooler helps a lot": no Fold 7 measurement exists, O9.8.
