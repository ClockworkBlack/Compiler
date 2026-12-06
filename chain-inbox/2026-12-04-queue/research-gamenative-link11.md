# research/gamenative, link 11: components for the Adreno 830, and where drivers come from

> **Slice:** `research-gamenative-link11` · **Prefix:** `YJ` · **Sections:** 2 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 0 data lines (as staged: 1 of 3)
>
> **Folded into the chain on 5 Dec 2026:** YJD1 is chain D17.53, YJD2 is D12.333 and YJD3 is D12.334. The FEX gn-13 correction is already in D17.2 and nothing more was folded for it.

The components table is held in the chain after its 3 Dec corrections (the driver order C12.3, DXVK's 1.3 gate D14.1, VKD3D 3.1 C15.4). One line in it is older than the chain: "2611-gn-13 for new containers" holds only for the prerelease; the phone's 1.4.1 gives new containers gn-7 (D17.2). New: the driver sources' newest builds as of 2 Dec, notably StevenMXZ's v891.17 and v886.6 that turn A8xx concurrent binning off, and that its A8xx set emulates mesh shaders with compute.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| The answer first | [gamenative/03](../../research/gamenative/03-components-for-the-adreno-830.md), "The answer first" | YJD1 | C12.3, O17.6, S12.7, D17.2, L1.19, D13.10, D14.1, C15.4, D15.41 |
| 4. Drivers for the Adreno 830 | [gamenative/07](../../research/gamenative/07-bleeding-edge-and-upstream.md), section 4 | YJD2, YJD3 | D12.20, D12.19, D12.26, D1.24, L12.19, S12.7, YFD22 (staged) |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|

## Logic

None new.

## Open items

None new (the driver probes are O12.1 and O12.2).

## Corrections found

- `research/gamenative/03-components-for-the-adreno-830.md`, "The answer first": "FEX: 2611-gn-13 for new containers". On the phone's GameNative 1.4.1 a new container gets 2611-gn-7, and gn-13 is the prerelease's default (chain D17.2; L1.19). The chain line is newer.
