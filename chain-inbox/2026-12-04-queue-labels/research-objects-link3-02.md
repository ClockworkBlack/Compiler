# research/objects, link 3: upstream fixes waiting for a release, other runners' findings, and the folder's source lists

> **Slice:** `research-objects-link3-02` · **Prefix:** `KS` · **Sections:** 10 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 5 of 5 data lines (marked `src` or `repo`)

The most important finding: by the forge's API on 5 Dec 2026 Banana Native still has no release after 28 Nov (37 releases, v0.2.0 to v0.3.54 and v0.3.55-preview), while eleven of the folder's "fixed, waiting" pull requests were merged between 30 Nov and 2 Dec (KSD1, KSD2). PR #700's Lon Lon Ranch work found the game remaking the same images over and over (960×540 targets up to 1,414 times a run, 34 GiB of images in 15.6 minutes) on an AYN Odin 2 (KSD4). PR #660's own table shows 8 pipelines a run still outlasting the 200 ms wait and a 16–36 s frame at the scene's opening that the wait does not touch (KSD3). Already held or staged: PR #629's costs (D6.5), #660's skip counts (KRD4), #697 (KRD8), #620, #524, #661 and #662 being open (KQD10). The eight source-list sections hold links only.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 2. Fixed, but waiting for a release | [objects/05](../../research/objects/05-upstream-work.md), section 2 | KSD1, KSD3, KSD4, KSD5; #629's cost: nothing new (D6.5); #660's counts staged as KRD4, #697 as KRD8; open PRs staged as KQD10; the #576 hold is staged as KUD1 | D6.5, D6.22, D6.27, C6.1 |
| 5. What other runners of this game found, and Banana's status | [objects/05](../../research/objects/05-upstream-work.md), section 5 | nothing new: a classification of mechanisms each staged elsewhere (uniform snapshot KTD21, foliage switch range KVD1, sun visibility KRD12, a texture filled after the submit KRD10, exposure meter and local memory KRD11, cube faces KPD17, KPD18, compute mesh forms KPD11) | D6.13, D6.30 |
| Banana Native: Ocarina of Time's own files | [objects/sources](../../research/objects/sources.md), "Banana Native: Ocarina of Time's own files" | nothing new: a source list | — |
| Banana Native: reference docs | [objects/sources](../../research/objects/sources.md), "Banana Native: reference docs" | nothing new: a source list | — |
| Banana Native: code read where the docs were silent | [objects/sources](../../research/objects/sources.md), "Banana Native: code read where the docs were silent" | nothing new: a source list (method) | — |
| Banana Native: wiki | [objects/sources](../../research/objects/sources.md), "Banana Native: wiki" | nothing new: a source list | — |
| Banana Native: releases | [objects/sources](../../research/objects/sources.md), "Banana Native: releases" | KSD2 | D18.3 |
| Banana Native: pull requests | [objects/sources](../../research/objects/sources.md), "Banana Native: pull requests" | nothing new: a source list; the states of the PRs it names are KSD1 and KQD10 | — |
| Banana Native: issues | [objects/sources](../../research/objects/sources.md), "Banana Native: issues" | nothing new: a source list and the search words used | — |
| PC recompiles of the same game build, and emulators | [objects/sources](../../research/objects/sources.md), "PC recompiles of the same game build, and emulators" | nothing new: a source list | — |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| KSD1 | Banana Native's forge API, read 5 Dec 2026: PRs #575, #576, #629, #640, #653, #659, #660, #697 and #700 merged into `android` on 30 Nov 2026, #772 and #776 on 1 Dec, #790 on 2 Dec; no release carries any of them | [doc] | src | [objects/05](../../research/objects/05-upstream-work.md), section 2 | link 18; adds to D18.3, C6.1 (the F7 build carries #629, #776, #697 and the waits) |
| KSD2 | On 5 Dec 2026 the forge lists 37 Banana Native releases, from v0.2.0 (8 Nov 2026) to v0.3.54 and v0.3.55-preview (both 28 Nov 2026); none has come since 28 Nov (releases API, `limit=50`) | [doc] | src | [objects/sources](../../research/objects/sources.md), "Banana Native: releases" | link 18; adds to D18.3, KQD14 (the release was targeted for the week after 2 Dec) |
| KSD3 | PR #660 on an AYN Odin 3 (System driver, fresh cache): with the 200 ms waits 54–66 draws waited a run, 8 of them at the 200 ms limit (pipelines in the `.heavy` list); one frame of 16–36 s at the scene's opening, from compute pipelines made on the frame path, was unchanged in both arms; Turnip (Mainline v32) on a fresh cache showed no veil, 57 waited pipelines, 50.2 ms a frame (PR description, forge API) | [8E] (AYN Odin 3) | src | [objects/05](../../research/objects/05-upstream-work.md), section 2 | link 18; adds to D6.22, KRD4 |
| KSD4 | PR #700 (merged 30 Nov 2026, all parts off by default), AYN Odin 2 (12 GB, Adreno 740): at Lon Lon Ranch the game made 0.9–2.6 GiB of images in 10 s while the texture cache gave back 26–800 MiB; it remakes the same images many times a second, 960×540 targets up to 1,414 times a run, and one 15.6-minute run made 34 GiB of images, 19 GiB of them over a storage and shape made before (PR description) | [other] (AYN Odin 2, Adreno 740) | src | [objects/05](../../research/objects/05-upstream-work.md), section 2 | link 7; adds to D7.11, KRD17 |
| KSD5 | What PRs #653, #640 and #772 change, by their titles: #653 sends depth, stencil, bounds and bias state again after every pipeline bind, because Qualcomm's driver drops them (a GPU hang in another game); #640 reads absent vertex attributes as (0, 0, 0, 1.0), as on NVN; #772 reuses command memory and fixes texture and uniform replay. The folder found none tested on Ocarina | [doc] | src | [objects/05](../../research/objects/05-upstream-work.md), section 2 | link 18; adds to D6.20 (#653 is the resend arm's upstream fix) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| KSL1 | The first official release after the hand-over will be a large jump: at least eleven merged pull requests that touch Ocarina's picture or memory, none tested together on a Samsung driver. Run A and the flicker A/B on F7 build 4 stay the baseline; an official release is a new arm, not an update to slip in between runs | KSD1, KSD2, C6.1 | link 18 (C18.1) |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| KSO1 | Which of #629, #659, #660, #697, #700, #772 and #776 the first new-maintainer release carries, and whether #620, #524, #661 and #662 come with it; expected: all the merged ones, #661 and #662 not, as both still read unmergeable | Read the release notes and its tag when it appears; compare with F7 build 4's picks | The forge | Whether the official app catches up with the F7 build, and what the F7 build must keep carrying |

## Corrections found

None. (#790, which section 3 lists under work still needed, was merged on 2 Dec 2026 as an opt-in import: staged as KTD22.)
