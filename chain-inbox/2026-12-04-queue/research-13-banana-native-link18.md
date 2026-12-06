# research/13-banana-native, link 18: Banana Native's engine patterns read in its source

> **Slice:** `research-13-banana-native-link18` · **Prefix:** `XE` · **Sections:** 8 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 1 of 1 data lines (as staged: 10 of 11)

> **Folded into the chain on 6 Dec 2026:** XED1 is chain D18.115, XED2 is chain D18.116, XED3 is chain D18.117, XED4 is chain D18.117, XED5 is chain D18.118, XED6 is chain D18.119, XED8 is chain D18.120, XED9 is chain D18.121, XED10 is chain D18.122, XED11 is chain D18.123; XEL1 is L18.28, XEL2 is L18.29, XEO1 is O18.13; XED7 is held by D10.23 and B18.10 (cited from M26.5); sections P7 and "Caveats" staged nothing new and are cited from M26.5. XED6's secret is optional (the run's own token stands in), corrected in D18.119; XED5 holds: `layer_watch.py` is absent from the v0.3.54 tree and the watcher is `LayerWatch.java`.

Read against Banana Native v0.3.54 (41b24b42ee), the design-patterns note's leads mostly hold, and the source adds what the chain lacks: the RAM saver's exact limits (a quarter of MemTotal, a sixth with Strong, never under the working set or 512 MiB), the file-backed memory pools that let the kernel drop clean shader pages instead of compressing them into zram, and the shader-request watcher (`LayerWatch.java`) with its timings. P4's "layer_watch.py" does not exist at v0.3.54 or at the android branch head (f0789b3, 28 Nov): the watcher is the Java class, which starts the packer's own process; no report contradicts its source beyond that name.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| P2. Code key + incremental re-prepare | [research/13-banana-native/design-patterns-and-engines/01](../../research/13-banana-native/design-patterns-and-engines/01-design-patterns.md), "P2. Code key + incremental re-prepare" | XED1 | D18.7, D3.21 |
| P3. Shader translation to SPIR-V with a vendored translator | [research/13-banana-native/design-patterns-and-engines/01](../../research/13-banana-native/design-patterns-and-engines/01-design-patterns.md), "P3. Shader translation to SPIR-V with a vendored translator" | XED2, XED3, XED4 | D18.37, D18.7 |
| P4. Background pipeline compile + warm-up | [research/13-banana-native/design-patterns-and-engines/01](../../research/13-banana-native/design-patterns-and-engines/01-design-patterns.md), "P4. Background pipeline compile + warm-up" | XED5 | D18.4 |
| P7. Readiness check | [research/13-banana-native/design-patterns-and-engines/01](../../research/13-banana-native/design-patterns-and-engines/01-design-patterns.md), "P7. Readiness check" | nothing new: the screen and its place in Settings › Help are held | D18.21, S18.14 |
| P8. Log digest and issue bot | [research/13-banana-native/design-patterns-and-engines/01](../../research/13-banana-native/design-patterns-and-engines/01-design-patterns.md), "P8. Log digest and issue bot" | XED6 | D18.20 |
| P9. Pinned upstream + patch files + verified archives | [research/13-banana-native/design-patterns-and-engines/01](../../research/13-banana-native/design-patterns-and-engines/01-design-patterns.md), "P9. Pinned upstream + patch files + verified archives" | XED7, XED8 | D10.23, D3.7 |
| P11. Memory patterns: placed mapping, fd aliasing, file-backed pools, RAM saver | [research/13-banana-native/design-patterns-and-engines/01](../../research/13-banana-native/design-patterns-and-engines/01-design-patterns.md), "P11. Memory patterns: placed mapping, fd aliasing, file-backed pools, RAM saver" | XED9, XED10, XED11 | D18.12 |
| Caveats | [research/13-banana-native/design-patterns-and-engines/README](../../research/13-banana-native/design-patterns-and-engines/README.md), "Caveats" | nothing new: the [lead] items it names (the 90 s warm-up, the 0x80320000 gate) have since been read and are held | D3.7, D18.4, D18.12 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| XED7 | This repository's `banana/pins.env` pins Banana Native's base at `BASE_COMMIT=41b24b42ee` (v0.3.54), the official APK by `OFFICIAL_APK_SHA256` (462157f5…) and the NDK at 28.2.13676358. | [doc] | repo | [research/13-banana-native/design-patterns-and-engines/01](../../research/13-banana-native/design-patterns-and-engines/01-design-patterns.md), "P9. Pinned upstream + patch files + verified archives" | link 18; the NDK is D10.23; the base commit is what D3.7 and D3.21 were read at |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

None.
