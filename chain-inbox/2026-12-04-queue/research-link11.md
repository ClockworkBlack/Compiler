# research, link 11: STATE.md's GPU and driver summary, checked against the log and Mesa

> **Slice:** `research-link11` · **Prefix:** `WZ` · **Sections:** 1 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 1 of 1 data lines (as staged: 4 of 4)

> **Folded into the chain on 6 Dec 2026:** WZD1 is chain D15.8, WZD2 D12.348, WZD3 D12.349; WZD4 is held by D12.66, D12.69 and L15.21, D12.368 (its seven commits and the 15 Nov writing date were not found in the reports). WZL1 is L11.40 and WZO1 is O12.34. Chain link 28 (`chain/28-q-gpu-a.md`).

Every claim in this summary is already a chain line, and those that could be checked here hold. The phone's 1 Dec log shows Qualcomm's driver without sparse aliasing (WZD1). Mesa dates the KGSL wait repair to 21 Nov by when it landed (WZD4). And Turnip treats both Adreno 830 revisions as one device with one feature set (WZD2). One thing is new: Turnip reports the kernel's chip id as its Vulkan device id (WZD3). So a Turnip without a layer in front of it would show the A830's revision, and the probe's 0x0001 is what revision 2's id would leave if a layer kept only its low 16 bits [inferred].

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| The GPU and its drivers (report research/adreno-830/, 3 Dec; nothing new measured on the phone) | [research/STATE](../../research/STATE.md), "The GPU and its drivers" | WZD1–WZD4 | D16.13, D17.1, S12.1 (Wrapper with V30 for the 830–839); D11.18, L11.9, L11.22, O11.6 (no sparse aliasing, 11_1 on the system driver); D12.9, D12.21, D12.22 (128-wide waves); D12.59, D17.40, D17.44 (concurrent binning, `nocb`); L12.4, L15.14, D12.69, S12.5 (V38); C15.3 (feature level 12_0); D11.29–D11.31, L11.12 (One UI 9's extensions); L11.26, D11.48, D11.49, D10.49, O10.9 (Samsung's kernel source); D11.47 (the probe's id) |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| WZD4 | Mesa's KGSL wait-any rework landed on main on 8 Oct 2026, seven `tu/kgsl` commits including `e984ef294e`, "Prevent indefinite wait times for 0 timeout waits". Its repair `baa85bd078`, "Fix single-queue timestamp waits in wait_any", was written on 15 Nov and landed on 21 Nov 2026. | [doc] | src | [research/STATE](../../research/STATE.md), "The GPU and its drivers" | link 11 and link 12; confirms D12.69 by landing date: V38's base (19 Oct) has the rework and lacks the repair |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

None. Every claim checked here held: sparse aliasing, the 21 Nov landing date and the revision's features.
