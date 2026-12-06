# research/turnip-adreno830, link 12: upstream Mesa's summary, who does the work, the test plan's set-up, the builders and the source list

> **Slice:** `research-turnip-adreno830-link12-01` · **Prefix:** `JX` · **Sections:** 7 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 2 of 2 data lines (marked `src` or `repo`)

Nearly everything here is held: the A830's bring-up and first release (D12.7), its GMEM and shared memory (YVD1), Vulkan 1.4 (XPD13), no mesh shaders or ray-tracing pipelines (D15.23), the 26.3.0 KGSL and 1 GiB fixes (D12.10, D15.22), ray queries behind a fuse (YVD2, YVD13), upstream Turnip's `shaderFloat64` false (staged as VND7), the test plan's download, check and import steps (S12.2 to S12.4, O12.1) and the builders' cadence (D12.30). New: who writes freedreno, recounted in the pinned Mesa tree (about 30 % from Qualcomm addresses), and the two community developers whose A8xx fixes now land upstream, also read in that tree. The three source-list sections are citations only.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| In short | [turnip-adreno830/01-upstream-mesa](../../research/turnip-adreno830/01-upstream-mesa.md), "In short" | nothing new: bring-up D12.7, GMEM and shared memory YVD1, Vulkan 1.4 XPD13, no mesh or ray-tracing pipelines D15.23, the 26.3.0 fixes D12.10 and D15.22, ray queries YVD2 and YVD13, no 64-bit floats staged as VND7 | D12.7, D12.10, D15.22, D15.23 |
| 5. Who does the work | [turnip-adreno830/01-upstream-mesa](../../research/turnip-adreno830/01-upstream-mesa.md), section 5 | JXD1, JXD2; the kernel posting of 9 Aug is staged as JZD1 | D15.22, D12.72 |
| 0. Before any run | [turnip-adreno830/06-test-plan](../../research/turnip-adreno830/06-test-plan.md), section 0 | nothing new: the game must run on V30 first (O12.2), arm B and arm C (S12.3, S12.4), import (S12.2), the probe list (O12.1) | S12.2, S12.3, S12.4, O12.1, O12.2 |
| Community builders | [turnip-adreno830/07-watch-list](../../research/turnip-adreno830/07-watch-list.md), "Community builders" | nothing new: StevenMXZ's Gen8 naming and `nolrz` (L12.10), Banners' daily builds and A8xx choices (D12.74), DroidDeck weekly (D12.30), airidosas252's native mesh path only off the A830 (D12.15) | L12.10, D12.74, D12.30, D12.15 |
| Mesa (gitlab.freedesktop.org/mesa/mesa) | [turnip-adreno830/sources](../../research/turnip-adreno830/sources.md), "Mesa (gitlab.freedesktop.org/mesa/mesa)" | nothing new: a list of the files, merge requests and issues read; their facts sit in links 12 and 15 | D12.7, M12.5 |
| Turnip builders | [turnip-adreno830/sources](../../research/turnip-adreno830/sources.md), "Turnip builders" | nothing new: the release pages behind S12.3 to S12.6 and D12.30 | S12.3, S12.4, S12.6, D12.30 |
| Other pages | [turnip-adreno830/sources](../../research/turnip-adreno830/sources.md), "Other pages" | nothing new: the S25 Ultra Magisk Turnip and the bootloader pages are in links 10 and 12 (D10.6), the guides staged elsewhere (UED4) | D10.6 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| JXD1 | Commits under `src/freedreno` in Mesa main from 1 Jun to 2 Dec 2026, by author e-mail domain: igalia.com 349, oss.qualcomm.com 228, qti.qualcomm.com 46, gmail.com 121, collabora.com 89; the data file's rows sum to 889 against a stated 899. Recounted in the pinned tree (d6cc2dc2e4, by commit date): 900 commits, igalia.com 340, oss.qualcomm.com 228, qti.qualcomm.com 46, gmail.com 122, collabora.com 91. Either way about 30 % come from Qualcomm addresses (274 of 889 to 900). | [doc] | src | [turnip-adreno830/01-upstream-mesa](../../research/turnip-adreno830/01-upstream-mesa.md), section 5 | link 12; context for L12.6 (upstream A830 fixes arrive steadily; Qualcomm itself takes part) |
| JXD2 | Community developers land A8xx work in upstream Mesa (pinned tree, `git log` on `src/freedreno`): Artem Peshkov from 18 to 29 Nov 2026 (`39ab13b615` every descriptor set for vkd3d-proton, `901c006e67` A8XX VPC cache-size typos, `a4239c5bd9` A831 and `955dffdd67` A825 chip ids, `2a1934e29b` the "Turnip" name prefix) and airidosas252 (`5b2db4b8e3`, A8XX buffer descriptors, 4 Nov). The report's "SnapAlloc" work by the same developer was not found under `src/freedreno` in that range. | [doc] | src | [turnip-adreno830/01-upstream-mesa](../../research/turnip-adreno830/01-upstream-mesa.md), section 5 | link 12; adds to D15.22 and D12.72 (the fixes behind them come partly from builders who also ship their own Turnips) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

- Section 5's "SnapAlloc" credit for Artem Peshkov is not borne out by `src/freedreno`'s log from 1 Jun 2026 at the pin; it may sit elsewhere in the tree or in an open merge request (!44464). Not staged.
