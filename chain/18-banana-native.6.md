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

## Where the detail is

| ID | Topic | Read | What is there |
|---|---|---|---|
