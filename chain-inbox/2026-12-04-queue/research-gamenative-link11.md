# research/gamenative, link 11: components for the Adreno 830, and where drivers come from

> **Slice:** `research-gamenative-link11` · **Prefix:** `YJ` · **Sections:** 2 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 1 of 3 data lines
>
> **Folded into the chain on 5 Dec 2026:** YJD1 is chain D22.46, YJD2 is D22.47 and YJD3 is D22.48. The FEX gn-13 correction is already in D17.2 and nothing more was folded for it.

The components table is held in the chain after its 3 Dec corrections (the driver order C12.3, DXVK's 1.3 gate D14.1, VKD3D 3.1 C15.4). One line in it is older than the chain: "2611-gn-13 for new containers" holds only for the prerelease; the phone's 1.4.1 gives new containers gn-7 (D17.2). New: the driver sources' newest builds as of 2 Dec, notably StevenMXZ's v891.17 and v886.6 that turn A8xx concurrent binning off, and that its A8xx set emulates mesh shaders with compute.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| The answer first | [gamenative/03](../../research/gamenative/03-components-for-the-adreno-830.md), "The answer first" | YJD1 | C12.3, O17.6, S12.7, D17.2, L1.19, D13.10, D14.1, C15.4, D15.41 |
| 4. Drivers for the Adreno 830 | [gamenative/07](../../research/gamenative/07-bleeding-edge-and-upstream.md), section 4 | YJD2, YJD3 | D12.20, D12.19, D12.26, D1.24, L12.19, S12.7, YFD22 (staged) |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| YJD1 | GameNative 03's "leave alone" list for the Fold 7: drivers for Adreno 6xx/7xx, 840 and 85x; Wine's x86-64 builds except as a last resort; FEX older than 2611; VKD3D older than 2.13. | [doc] | report | [gamenative/03](../../research/gamenative/03-components-for-the-adreno-830.md), "The answer first" | link 12 and link 13; adds the floors to S12.7 and S17.15 |
| YJD2 | StevenMXZ's Adreno-Tools-Drivers, newest seen on 2 Dec 2026: `v40` (23 Nov), one package for A6xx, A7xx and A8xx from Mesa main; Qualcomm driver packages `v886.6` (A7xx) and `v891.17` (A8xx) (24 Nov), tagged at the repository's commit "restore Gen8 profiles and disable A8xx concurrent binning", which no Turnip release carries yet; its A8xx patch set emulates mesh shaders with compute shaders. Qualcomm 800.72 appears in WinNative's notes, not in GameNative's list. | [doc]; [report] (WinNative) | repo | [gamenative/07](../../research/gamenative/07-bleeding-edge-and-upstream.md), section 4; [FPS note](../../research/fps/notes/ocarina-adreno830-driver-mesh.md), claim 13 (v40 of 23 Nov, one driver for a6xx, a7xx and a8xx) | link 12; with D12.20 (upstream keeps concurrent binning off) and D12.19 (V30 bins concurrently by default): the repository's build scripts now turn it off, in no Turnip release yet |
| YJD3 | Banners-Turnip published `v27.0.0-20261202` on 2 Dec 2026, several builds a day, automated and "not guaranteed stable" by its own notes; whitebelyash's freedreno_turnip-CI `tu_v32` is the A8xx "gen8" stack the community builds are based on. | [report] | report | [gamenative/07](../../research/gamenative/07-bleeding-edge-and-upstream.md), section 4 | link 12; why the Banners-AIO pick is dated (24 Nov or later, C12.3) and why each run records the file (YAD34) |

## Logic

None new.

## Open items

None new (the driver probes are O12.1 and O12.2).

## Corrections found

- `research/gamenative/03-components-for-the-adreno-830.md`, "The answer first": "FEX: 2611-gn-13 for new containers". On the phone's GameNative 1.4.1 a new container gets 2611-gn-7, and gn-13 is the prerelease's default (chain D17.2; L1.19). The chain line is newer.
