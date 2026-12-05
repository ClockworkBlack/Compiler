# research/13-banana-native, link 18: Banana Native's relatives and what its design costs

> **Slice:** `research-13-banana-native-link18-01` · **Prefix:** `JR` · **Sections:** 3 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 4 of 7 data lines (marked `src` or `repo`)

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
| JRD1 | nxnative, Banana Native's upstream, runs Switch and Switch 2 games on Apple-silicon Macs, iPhone and iPad, and its Switch 2 builds are tested on the Mac only ("Switch 2 builds are tested on the Mac"; seedds/nxnative README, branch `main`, read 4 Dec 2026) | [doc] | src | [13-banana-native/01](../../research/13-banana-native/01-identity-and-history.md), section 1.3 | link 18; adds to D18.1 (the lineage): no upstream Switch 2 test covers an Android phone |
| JRD2 | Peanuts Native (igawa6) is a fork of Banana Native for Switch 1 games, developed and tested on the AYN Thor, a dual-screen handheld, with a live companion on the second screen; its README (branch `main`, read 4 Dec 2026) says "Peanuts Native 0.1.11 includes 153 games" | [doc] | src | [13-banana-native/01](../../research/13-banana-native/01-identity-and-history.md), section 1.3 | link 18; adds to D4.24 (its launch request) and to the 87 Switch 1 profiles Banana Native took from its 0.1.9 (JRD3) |
| JRD3 | Peanuts Native had 12 games at launch on 13 Nov 2026 (Android Authority) and 87 in version 0.1.9 (DroidPorts); Banana Native's `android` branch of 2 Dec 2026 took 87 experimental Switch 1 profiles from that 0.1.9 | [report] | report | [13-banana-native/01](../../research/13-banana-native/01-identity-and-history.md), section 1.3 | link 18; with JRD2 (153 games in 0.1.11) |
| JRD4 | Hokkaido 0.8.0 carries Banana Native v0.3.55-preview as its second engine (report 13, from Hokkaido's release notes; Hokkaido's README, branch `nx2`, read 4 Dec 2026, names 0.8.0 only for a Fast Fusion fix, not the Banana Native version) | [doc] | report | [13-banana-native/01](../../research/13-banana-native/01-identity-and-history.md), section 1.3 | link 18; adds to D4.32 and KDD7 (staged: two engines since 0.7.0); v0.3.55-preview shares v0.3.54's key (D18.3) |
| JRD5 | The Raphix91/BananaNative fork's README (branch `android`, read 4 Dec 2026) says its on-screen controls keep one layout per screen (outer and inner) and switch when the phone is folded or unfolded, with no restart; it is not an official release channel | [doc] | src | [13-banana-native/01](../../research/13-banana-native/01-identity-and-history.md), section 1.3 | link 18; prior art for B18.11 (Fold-aware layout) and O18.6 |
| JRD6 | An unofficial OoT debug build of Banana Native by kaminofilms installs under its own package, `dev.nxnative.android.ootdebug`; it is not an official release channel (report 13) | [report] | report | [13-banana-native/01](../../research/13-banana-native/01-identity-and-history.md), section 1.3 | link 18; adds to D18.2 (mirrors and forks are not release channels) |
| JRD7 | Banana Native refuses a game version its profile does not name: the README copied in the Raphix91 fork (branch `android`, read 4 Dec 2026) lists Mario Kart World for 1.8.0 and says "Other versions are refused with a message that says which version the app needs" | [doc] | src | [13-banana-native/02](../../research/13-banana-native/02-architecture.md), section 2.4 | link 18; adds to D18.10 (Ocarina for version 2.0 only): a dump of another Ocarina update will not start |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

- Section 1.3 calls the aggregator's 153 games for Peanuts Native v0.1.10 (2 Dec 2026) unverified; Peanuts Native's own README (read 4 Dec 2026) gives 153 games for version 0.1.11.
- Section 1.3 calls nxnative "the macOS/iOS original"; its README now names Apple-silicon Macs, iPhone and iPad (no difference of substance).
