# research, link 12: Turnip upstream and community builds, the runners' status board and report 10's driver plan

> **Slice:** `research-link12` · **Prefix:** `KE` · **Sections:** 7 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 1 of 4 data lines (as staged: 3 of 16) (marked `src`)

Three lines were re-read in the pinned Mesa tree (`d6cc2dc2e495`): Mesa's own freedreno page still calls Turnip "a Vulkan 1.3 driver for Adreno 6xx GPUs" (last changed 9 Oct 2025); the KGSL wait commit `e984ef29` carries no frame-rate figure, so report 10's "588 to 3,449 fps on Wayland" has no source in it and differs from the 378 to 1,422 already staged (YBD10); and the sync commit `1da50a1b` only fixes merging timestamps across queues and with sync files, with no word of the frame-1 crashes in Dolphin, Cemu and RPCS3 that report 10 credits it with. The other new lines are the runners' status board of report 07 (Anka's NDSR stand-in and ground-plant figures, a translator branch that cut a Turnip probe from 158 to 53 ms, Banana's shader build count and known issues) and report 02's notes on the community builders. Mesa's A830 dates, the KGSL fixes, Banners' patches, report 10's "Fold7-Turnip" and the rejected builds are already held or staged.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 2.1 Upstream Mesa (Turnip) | [02-cutting-edge-fixes-build-vs-use-roadmap](../../research/02-cutting-edge-fixes-build-vs-use-roadmap.md), section 2.1 | KED1, KED2, KED3 (26.0 and 26.1 dates D12.7, D12.8, WUD22; the VPC typo WTD8; MR 44838 YBD10; double threadsize and 32 KiB D12.26, L12.4; missing features WUD12) | D12.7, D12.8, D12.26, D12.35, D1.13 |
| 2.2 Community Turnip builds (A8xx), November 2026 | [02-cutting-edge-fixes-build-vs-use-roadmap](../../research/02-cutting-edge-fixes-build-vs-use-roadmap.md), section 2.2 | KED4, KED5 (Banners' builds D12.24, D12.26; V30 and V38 D16.2; ShineeX1 XLD11; faux123 D12.31, D12.52) | D12.24, D12.26, D12.31, D12.52, D16.2 |
| 2.7 What you could build or contribute (drivers) | [02-cutting-edge-fixes-build-vs-use-roadmap](../../research/02-cutting-edge-fixes-build-vs-use-roadmap.md), section 2.7 | nothing new: methods (build flags WKD3; dEQP over adb WUD3; bisecting by Banners' daily builds D12.24); whitebelyash's request is KED4; a Turnip of our own is rejected (B12.5) | D12.24, B12.5 |
| 2. Status board | [07-closing-open-challenges-banana-anka](../../research/07-closing-open-challenges-banana-anka.md), section 2 | KED6, KED7, KED8, KED9, KED10, KED11, KED12, KED13 (the hand-over D18.3; Anka's placed maps D3.4; issue #16 D3.18; the 891.x claim KCD12; the 1.2–1.4× L3.15; Turnip's slowness KCD20, KCD21; maps YOD1; heat D3.14) | D3.4, D3.14, D3.18, D18.3, L3.15, D7.23 |
| 5. Roadmap | [07-closing-open-challenges-banana-anka](../../research/07-closing-open-challenges-banana-anka.md), section 5 | nothing new: a plan whose builds were rejected (B4.18–B4.22, B4.10, B4.13) or done in v0.3.54 (D3.21); the private-memory report is C3.5 | C3.5, D3.21, B4.13 |
| 3. Custom Adreno 830 Mesa Turnip Driver via libadrenotools | [10-gemini-fact-check-of-research-archive](../../research/10-gemini-fact-check-of-research-archive.md), "3. Custom Adreno 830 Mesa Turnip Driver via libadrenotools" | KED14, KED15, KED16 (the "Fold7-Turnip" plan and its checks D4.39; the UBWC hint D12.41; the VPC typo WTD8; MR 44838's commits WID18, WOD21; adrenotools' namespace bypass D16.5, D12.5) | D4.39, D12.41, D16.5, D12.5 |
| Sequential Execution Roadmap | [10-gemini-fact-check-of-research-archive](../../research/10-gemini-fact-check-of-research-archive.md), "Sequential Execution Roadmap" | nothing new: raw report 10's build plan, rejected item by item (a Turnip of our own B12.5, D4.39; HOOKSHOT-ARM B4.10; Reborn's Dolphin fork B4.18–B4.22; the whole C4.2); its set-up steps are held (child processes XZD16, bypass D5.53) | D4.39, C4.2, B4.10, D5.53 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| KED2 | Mesa's own freedreno documentation is out of date for the A830: at the pin `d6cc2dc2e495` `docs/drivers/freedreno.rst` still says "Turnip is a Vulkan 1.3 driver for Adreno 6xx GPUs" (file last changed 9 Oct 2025) | [doc] | src | [02-cutting-edge-fixes-build-vs-use-roadmap](../../research/02-cutting-edge-fixes-build-vs-use-roadmap.md), section 2.1 | link 12; read Mesa's code and release notes, not that page (with ZID1, staged: Turnip reports 1.4 from gen 7) |
| KED3 | Qualcomm's Akhil P Oommen posted the drm/msm A8xx series (v3, November 2025) adding the A8xx GMU and the Adreno 840 / X2-85 to the upstream Linux kernel driver; it concerns Linux devices, not the Fold 7's KGSL | [doc] | report | [02-cutting-edge-fixes-build-vs-use-roadmap](../../research/02-cutting-edge-fixes-build-vs-use-roadmap.md), section 2.1 | link 12; with WVD8 (staged: Mesa's A830 names per kernel) |
| KED5 | XDA's community recommendation for the Snapdragon 8 Elite is StevenMXZ's Turnip from Winlator Ludashi (v33, "v26.2.0 R6"); K11MCH1, MrPurple666 and Weab-Chan builds are recommended for older chips (865/870, 8 Gen 2 and 3) | [report] | report | [02-cutting-edge-fixes-build-vs-use-roadmap](../../research/02-cutting-edge-fixes-build-vs-use-roadmap.md), section 2.2 | link 12; v24–v26 builds are not Adreno 8xx drivers (L12.9) |
| KED8 | A translator fix branch (`oot30-xlate`) cut a GPU probe from 158 to 53 ms on Turnip (report 07, labelled measured; runner and device not named, needs the branch's notes) | [lead] | report | [07-closing-open-challenges-banana-anka](../../research/07-closing-open-challenges-banana-anka.md), section 2 | link 12; with L3.15 (Turnip about 20 % behind here) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| KEO1 | Where the two Adreno 750 figures for MR 44838 come from (588 to 3,449 fps on Wayland in report 10; 378 to 1,422 on X11 in FPS 04) | Read MR 44838's discussion and Banners-Turnip's notes when they can be opened | a desk read | which figure, if either, a chain line may carry |

## Corrections found

- Report 10 credits `1da50a1b` with fixing frame-1 crashes in Dolphin, Cemu and RPCS3; the commit says only that merging timestamps and sync files was wrong (KED15).
- Report 10's 588 to 3,449 fps for `e984ef29` is not in the commit and differs from FPS 04's 378 to 1,422 (YBD10, staged); both stay unsourced figures until the merge request is read (KEO1).
- Report 02 (section 2.2) lists Banners-Turnip's A8xx with "32 KiB shared mem" among its fixes, while D12.26 has Banners' A8xx raising it to 64 KiB; report 02's own correction (section 2.6) already points to the AIO build for 32 KiB.
