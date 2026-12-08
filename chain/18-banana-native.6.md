# Link 18, page 6: Banana Native, the app: lineage, settings, licence, the key change, continued

Page 6 of [link 18](18-banana-native.md), whose first page holds the question, what the link rests on and the earlier lines. Lines here continue link 18's numbering (`python3 kit/f7.py chain next 18` gives the next free IDs) and are never moved to another page.

## Data

| ID | Fact | Label | Source |
|---|---|---|---|
| D18.400 | Runs A and E (4 Dec 2026) and A2 (5 Dec 2026) of Banana Native F7 build 4 on the owner's Fold 7 peaked at 33,247, 32,858 and 32,887 real memory maps (50.7, 50.1 and 50.2 % of the assumed 65,530); the app's own counts, 33,878, 33,489 and 33,518, include 631 `[page size compat]` lines that are not maps. In run A2 the app's count first passed half (32,765) at 33,250, line 1171, long after the prewarm list ended at line 494. None of the three logs has a `speculative pipeline compiles … wait` line. Refines D18.155 and D18.154: run A2 and the counts without the 631 lines of D10.135. Refines D18.155: run A2 and the real counts, without the 631 non-map lines. Refines D18.154: the 5 Dec log has no hold line either. | [F7] | [run A log](../research/12-fold7-heat-fix/logs/2026-12-04-013335-fold7-oot-run-a.log), lines 460 and 14241; [run E log](../research/12-fold7-heat-fix/logs/2026-12-04-030731-fold7-oot-run-e-cooler.log), lines 465 and 11200; [run A2 log](../research/12-fold7-heat-fix/logs/2026-12-05-140215-fold7-oot-run-a2.log), lines 494, 1171 and 5854; `f7 maps log` on each; [research/12-fold7-heat-fix/evidence/L4](../research/12-fold7-heat-fix/evidence/L4-where-the-runner-uses-the-cpu-and-the-cool-profile.md), "Open questions" |
| D18.401 | Banana Native v0.3.54's tree (`41b24b42ee`) holds 4,058 files, 545.9 MB; its `git archive` is 132.4 MB through `gzip -9` and 95.6 MB through `xz -9 -T1` (one thread, the workflow patch's setting; 97.1 MB with three threads, as xz splits its input into blocks per thread), read 8 Dec 2026 [measured on the public mirror, not on the phone]. GitHub refuses a file over 100 MB in a push, so a source archive in a hand-over commit has to be split: the prepared workflow patch splits each archive over 45 MiB into parts, about 100 MB a build (three parts) in the hand-over ref and the run artifact. | [doc] (measured on the public mirror, not on the phone) | [ITEM11 APPLY.md](../handoff/2026-12-08-fold/desk/ITEM11/APPLY.md), "What that push starts, and what it costs"; [ITEM11 SUMMARY.md](../handoff/2026-12-08-fold/desk/ITEM11/SUMMARY.md), item 4; `git ls-tree -r -l` and `git archive` of tag v0.3.54 on the mirror github.com/Kaoz625/BananaNative, read again 8 Dec 2026 |
| D18.402 | GameNative F7's source archive, as the workflow of `8585827` makes it, on `c1dc119` with the kit's six patches and the side-by-side edits [measured on a session's machine, not on the phone]: the tracked tree is 692.6 MiB; with the five checked-out submodules, `xz -9 -T1` gave 592.5 MB in 13 parts of 45 MiB in 558 s for the whole tree, and 154.1 MB in 4 parts in 173 s with the legacy flavours left out (4,543 entries; the parts joined pass `sha256sum -c`). Re-running `git am` 10 minutes later gave the same source commit id, so the same archive. Each run adds about 155 MB to the public hand-over ref and the artifact. | [doc] (measured on a session's machine, not on the phone) | [GNLIC SUMMARY.md](../handoff/2026-12-08-fold/desk/GNLIC/SUMMARY.md), "GNLIC, desk work of 8 Dec: summary"; [gamenative-f7.yml](../.github/workflows/gamenative-f7.yml), step "Source archive of the exact tree" |
| D18.403 | Banana Native merged #846, "vk_android: Keep GPU clock up is the floor only on host-DCVS KGSL", and #845, an Ocarina document comparing Turnip R3 with Banners-AIO on an AYN Odin 3 Ultra, on 7 Dec; only their titles were read (git.eden-emu.dev does not answer from here). Neither is in v0.3.54 or the F7 builds | [doc] (titles only) | https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/846 and /pulls/845; [DIGEST](../research/pool/DIGEST.md), "7 December 2026" |

## Logic

| ID | From | Therefore |
|---|---|---|
| L18.53 | D18.82, D18.379, C18.6 | Two ways close the packer stage's provenance, which today's checks (the APK's SHA-256, the refusal of changes to the stage's four source paths, three of six libraries compared, a mismatch only warning) cannot: rebuild the stage from upstream's android/ondevice scripts on a macOS runner and compare hashes, or obtain upstream's statement that v0.3.54's APK was built from 41b24b42ee and archive it with the source. Under GPLv3 the F7 publisher, not upstream, owes the source of what it conveys; the stage's permissive parts (Python, SPIRV-Tools under Apache-2.0 with its NOTICE, Capstone, zbic) need their notices either way [report: audit 04 of 4 Dec, medium expertise on the legal reading; not legal advice]. Refines C18.6: the two ways to show the copied stage's source. |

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
| O18.25 | What Banana Native's prewarm costs in memory maps on the Fold 7 (F7 build, arena on) | One session with `DM_VK_PREWARM=0`, the same route, read at the same times as a session with prewarm, with `f7 maps log` | the phone | The guest block, not prewarm, as the early riser [inferred]: in the 1 Dec log the guest block grew most (D18.176), while prewarm's pipelines brought about 0.42 kgsl maps each, and their 0.63 to 0.68 arena blocks each cost no maps (D18.157, D18.158, D11.259); the guest block rose +4,136 already in the interval of prewarm and menus (lines 301 to 550, D11.258) | Whether prewarm or the guest block is the early riser on the Fold 7 (L18.41) |
| O18.26 | What #846 changes in Keep GPU clock up on a host-DCVS kernel, and #845's R3 and Banners-AIO figures for Ocarina (AYN Odin 3 Ultra) | Read both merged pull requests at git.eden-emu.dev; check #846 against build 5's pick of PR #710, which replaced F7 patch 0005 on 4 Dec (D18.46), before any pick or the next release | desk | #846: on this kernel the setting holds only a floor, not the top clock, so it adds less heat [inferred from its title]; #845: both Turnips behind the system driver (L3.15) | C5.2, D18.46, C3.1 |

## Where the detail is

| ID | Topic | Read | What is there |
|---|---|---|---|
