# research/13-banana-native, link 18: Banana Native's relatives and what its design costs

> **Slice:** `research-13-banana-native-link18-01` · **Prefix:** `JR` · **Sections:** 3 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 0 data lines (as staged: 4 of 7) (marked `src` or `repo`)

Peanuts Native's own README (igawa6/peanuts-native, branch `main`, read 4 Dec 2026) now says its 0.1.11 holds 153 games, so the report's "unverified" aggregator figure of 153 for 0.1.10 was near the mark, one version off. nxnative's README confirms that its Switch 2 builds are tested on the Mac, and a fork's README shows the Fold layout the report names. The architecture quote (2.1) and the GPU-bound Adreno 840 figures (2.4) are already chain lines (D18.6, D3.8, D18.10). Hokkaido 0.8.0's bundled Banana Native version and the Peanuts launch count could not be opened here and stay `report`.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 1.3 Related projects (same lineage) | [13-banana-native/01](../../research/13-banana-native/01-identity-and-history.md), section 1.3 | JRD1, JRD2, JRD3, JRD4, JRD5, JRD6 (nxnative's MIT licence and Hokkaido's two engines since 0.7.0 are D18.1 and D4.32, also staged as KDD7; Peanuts Native's launch request is D4.24) | D18.1, D4.32, D4.24, B18.11 |
| 2.1 The official description (from docs/players/how-it-works.md, v0.2.0, November 8, 2026) | [13-banana-native/02](../../research/13-banana-native/02-architecture.md), section 2.1 | nothing new: the quoted description (own ARM64 code on the phone's CPU, the system interfaces reimplemented, NVN to Vulkan, shaders to SPIR-V ahead of time) is D18.6 | D18.6 |
| 2.4 What "Native" buys you, and what it costs (inference) | [13-banana-native/02](../../research/13-banana-native/02-architecture.md), section 2.4 | JRD7 (Ocarina for version 2.0 only is D18.10; 42.7 against 39.0 ms on an Adreno 840 is D3.8; "no CPU translation" is D18.6) | D18.10, D3.8, D18.6 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

- Section 1.3 calls the aggregator's 153 games for Peanuts Native v0.1.10 (2 Dec 2026) unverified; Peanuts Native's own README (read 4 Dec 2026) gives 153 games for version 0.1.11.
- Section 1.3 calls nxnative "the macOS/iOS original"; its README now names Apple-silicon Macs, iPhone and iPad (no difference of substance).
