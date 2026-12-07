# Link 18, page 6: Banana Native, the app: lineage, settings, licence, the key change, continued

Page 6 of [link 18](18-banana-native.md), whose first page holds the question, what the link rests on and the earlier lines. Lines here continue link 18's numbering (`python3 kit/f7.py chain next 18` gives the next free IDs) and are never moved to another page.

## Data

| ID | Fact | Label | Source |
|---|---|---|---|

## Logic

| ID | From | Therefore |
|---|---|---|

## Conclusions

| ID | From | Conclusion | Status |
|---|---|---|---|

## Settings: what can be changed without building anything

| ID | Setting | Where | Effect | State | From |
|---|---|---|---|---|---|

## Builds: what could be made, and what would prove it

| ID | Build | Rests on | Proof | Status |
|---|---|---|---|---|

## Open items: the data still missing

| ID | The missing data | How to get it | Needs | We expect | It decides |
|---|---|---|---|---|---|
| O18.22 | How long this phone's Qualcomm driver (512.800.39) takes to compile Ocarina's first effect compute pipelines in Banana Native, and whether an effect stays missing after the 150 ms wait | In a warm-cache session, fire a Deku Seed shot once (an effect not yet used) and read the log's `not made in 150 ms (DM_VK_CS_WAIT_MS)` and `[vk] long compile` lines, and the compute-dispatch wait count in the `[nvn] pipelines up to frame N` lines | The phone | 1–4.5 s a compile, the range Banana Native's notes give for this game's compute compiles on Qualcomm drivers (D6.58), and the effect skipped after 150 ms on a v0.3.54 base (D18.333) [inferred]; the stored logs of 1–5 Dec count no compute dispatch that waited, but in places already played | Whether effects pop in on first use on this phone, and whether an effect compute seed would pay (D18.334, D18.333) |
| O18.23 | Which of Banana Native PRs #629, #659, #660, #697, #700, #772 and #776 the first release of the new maintainers carries, and whether the still-open #620, #524, #661 and #662 come with it | Read the release notes and its tag when it appears; compare them with the F7 build's picks (it carries #629, #776, #697, the 200 ms pipeline waits with the cache save, #661 and #662) | The forge | All the PRs merged into `android` by 2 Dec (D18.356); not #620 and #524, which the forge read as not mergeable (D18.346) [inferred]. Whether the still-open #661 and #662 come is open: the objects track read #661 not mergeable after its 1 Dec rebase and #662 mergeable, while a 4 Dec forge read the repository does not keep called both not mergeable | Whether the official app catches up with the F7 build, and what the F7 build must keep carrying (D18.356, D18.346) |
| O18.24 | Which driver object owns the `/kgsl-3d0` maps in Banana Native on the Fold 7 (Qualcomm's 512.800.39, arena on): image views (descriptors) or pipelines (shader code) | At one spot, compare the map readings across a scene that brings new images and no new pipelines, and across the prewarm's end; the 'maps outside' tables give the kgsl maps by size | the phone; a log with `DM_VK_MAPS_HIST` tables | Image views at least as much as pipelines [inferred]: in the 1 Dec log the kgsl maps rose about 0.42 for each new pipeline and about 0.7 to 1 for each new image view (D18.157, L18.39) | Whether image views or pipelines drive the kgsl maps (D18.157's open owner), and so which part an area load adds (L18.39) |
| O18.25 | What Banana Native's prewarm costs in memory maps on the Fold 7 (F7 build, arena on) | One session with `DM_VK_PREWARM=0`, the same route, read at the same times as a session with prewarm, with `f7 maps log` | the phone | The guest block, not prewarm, as the early riser [inferred]: in the 1 Dec log the guest block grew most (D18.176), while prewarm's pipelines brought about 0.42 kgsl maps and 0.63 to 0.68 arena blocks each (D18.157, D18.158) | Whether prewarm or the guest block is the early riser on the Fold 7 (L18.41) |

## Where the detail is

| ID | Topic | Read | What is there |
|---|---|---|---|
