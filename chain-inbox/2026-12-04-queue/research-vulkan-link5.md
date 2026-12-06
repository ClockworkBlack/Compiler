# research/vulkan, link 5: pacing, clocks and heat in the playbook

> **Slice:** `research-vulkan-link5` · **Prefix:** `ZG` · **Sections:** 1 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 2 of 2 data lines

> **Folded into the chain on 6 Dec 2026:** ZGD1 is chain D24.69, re-read in the pinned Mesa tree on 6 Dec (`d6cc2dc`; the header's `VK_HEADER_VERSION` there is 368); ZGD2 (Turnip lists no `VK_QCOM_queue_perf_hint`, also re-read there) is held by D28.63, so it was not kept as a row of its own. ZGL1 is L24.13.

The playbook's heat section adds no new measurement: the missing per-queue clock hint is already D11.19 [F7] and D11.35, and "sleep, don't spin" is the reason behind the caps the chain already holds. Re-read in Mesa main (d6cc2dc): `VK_QCOM_queue_perf_hint` entered the Vulkan headers with spec 1.4.348 (3 Apr 2026), and Turnip does not implement it, so neither driver choice gives this phone a per-queue clock hint.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 7. Pacing, clocks and heat | [vulkan/09-performance-playbook](../../research/vulkan/09-performance-playbook.md), section 7 | ZGD1, ZGD2, ZGL1 | D11.19, D11.35, L10.4; pacing with the display: L11.13, C11.9 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| ZGD1 | Mesa main (d6cc2dc) `include/vulkan/vulkan_core.h` defines `VK_QCOM_queue_perf_hint` (spec version 1, `vkQueueSetPerfHintQCOM`, `VkPerfHintInfoQCOM`); it entered the header with commit eff4c00112, "vulkan: update spec to 1.4.348" (3 Apr 2026). | [doc] | src | [vulkan/09-performance-playbook](../../research/vulkan/09-performance-playbook.md), section 7 | link 5 and link 11; dates the extension behind D11.19's "not on this device": it is a 2026 extension, newer than the .39 driver's 1.3 base |
| ZGD2 | No file under `src/freedreno` in Mesa main (d6cc2dc) mentions `queue_perf_hint`: Turnip does not offer the extension, so swapping the stock driver for Turnip does not add a per-queue clock hint either. | [doc] | src | [vulkan/09-performance-playbook](../../research/vulkan/09-performance-playbook.md), section 7 | link 5 and link 12; adds to D11.19 and D11.35 (Adreno 840 only, [report]): on the Fold 7 clock control stays with Android's performance hints and Samsung's settings, whichever driver runs |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| ZGL1 | With no clock hint in either driver, the only GPU-side heat lever a game has on this phone is doing less work per second: a frame that ends early should sleep to the next present, which is what the 30 and 20 caps do; the section's "sleep rather than spin" is [inferred] and adds no measurement. | ZGD1, ZGD2, D11.19 | link 5; supports the cap decisions in STATE.md; no new test |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

None.
