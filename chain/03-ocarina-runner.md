# Link 3: Ocarina of Time (Switch 2): which runner?

**Question.** Which Android route runs the Switch 2 remake of Ocarina best on this phone, and with which driver?

**Rests on:** C2.4. **Leads to:** [link 5](05-heat.md), [link 6](06-ocarina-picture-and-build.md), [link 7](07-thirty-fps-floor.md).

**Read in full:** [report 06](../research/06-switch-2-games-natively-alongside-windows-stack.md), [report 07](../research/07-closing-open-challenges-banana-anka.md).

## Data

| ID | Fact | Label | Source |
|---|---|---|---|
| D3.1 | Banana Native's own Ocarina page: about 26–30 fps in Kokiri Forest on Qualcomm's driver; 18 fps at the same spot on Turnip V39 Patched | [doc] (the project's own figures) | 06, TL;DR |
| D3.2 | Galaxy S25 phones (the same chip) log 30–48 fps medians on the system driver | [8E] | 06, TL;DR |
| D3.3 | The press figure of 25–30 fps was frame-generated from a base of about 15 | [report] | 06; corrections log |
| D3.4 | Anka Native needs Turnip and is slower, but has the only documented 18-minute session on a 12 GB Adreno 830 phone | [8E] | 06, section 2.3 |
| D3.5 | The PC recompiles of the remake need mesh shaders and AVX2, and no project ships an Android build | [doc] | 05; 08 |
| D3.6 | Banana Native v0.3.54 is of 28 Nov 2026; a new maintainer and signing key took over on 30 Nov | [doc] | 06; corrections log |

## Logic

| ID | From | Therefore |
|---|---|---|
| L3.1 | D3.1, D3.2 | For this game the phone's own Qualcomm driver beats Turnip, the reverse of the Windows games |
| L3.2 | D3.1, D3.4 | Banana Native first on the 16 GB phone; Anka Native is the stability fallback |
| L3.3 | D3.3 | Frame generation hides the real rate; judge by rendered frames, with it off |
| L3.4 | D3.5 | The PC recompile is reachable only by streaming from a PC |
| L3.5 | D3.6 | The next official release installs as a new app under a new key: back up saves and the pack first |

## Conclusions

| ID | Conclusion | Status |
|---|---|---|
| C3.1 | Banana Native on the system driver, frame generation off | Holds |
| C3.2 | Expect roughly 20–28 fps once the phone is hot (an estimate) | Replaced: the phone's logs show heat decides, C5.1 and C7.1 |
| C3.3 | Report 07's fixes for mesh shaders, memory, shader compiles and pacing, tuned for speed | Partly replaced: C6.2 separates the picture settings from the speed settings |

## Changed by later links

- "Keep GPU clock up helps thermals": it adds heat, C5.2.
- "Caps of 60/30/20/15, and a 24 step would help": only 60, 30 and 20 are real, D7.1.
- "Recommended settings are the setup to use": they are speed settings that remove scenery, C6.2.
- "RAM saver Strong on 12 GB": it makes pop-in last longer ([objects](../research/objects/README.md)).
- "No Adreno 830 driver exposes mesh shaders": Turnip v27.0.0-R3 does by emulation and is still about 20% slower (FPS 03).
