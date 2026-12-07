# expert/dxvk, link 14: DXVK's testing gaps, and its releases from 2.5 to the pin, read against the phone

> **Slice:** `expert-dxvk-link14-11` · **Prefix:** `VO` · **Sections:** 20 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 6 of 8 data lines (as staged: 11 of 20)

These sections add the release-by-release history behind C14.4's arms (what each of 2.5, 2.6, 2.7, 3.0, 3.1 and 3.2 changed for a tiler and for Qualcomm's driver), the 16 commits after 3.2, and upstream's open issues on the phone's path. The most important finding is DXVK issue #5899: on an Adreno 840 with Qualcomm's 842.xx driver, tiler mode (DXVK 2.6 and later) froze GTA V and The Witcher 3, and turning tiler mode off avoided it; on Qualcomm's driver, the chain's Direct3D 11 fallback (C14.3), a 2.6+ arm may need `dxvk.tilerMode=False`. Second: DXVK 2.7 removed the state cache on the ground that only "unsupported Android drivers" lack pipeline libraries, which is the phone's own driver (D14.8).

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 11. Testing: what exists, and how changes are checked | [expert/dxvk/10](../../expert/dxvk/10-config-debugging-testing.md), section 11 | VOD1 | — |
| Invariants | [expert/dxvk/10](../../expert/dxvk/10-config-debugging-testing.md), "Invariants" | nothing new: restates section 3's rules (user beats profile per key, one profile, read once, 259-character limit, dump turns off the cache), staged in slice `expert-dxvk-link14-10` in a sibling slice to in a sibling slice | — |
| Pitfalls | [expert/dxvk/10](../../expert/dxvk/10-config-debugging-testing.md), "Pitfalls" | VOD2 | — |
| How to change it | [expert/dxvk/10](../../expert/dxvk/10-config-debugging-testing.md), "How to change it" | nothing new: upstream recipe for adding an option or a profile entry (exemplars `6fd968e9`, `13f2afc3`, `f12a4348`); no fact about the phone | — |
| How to check | [expert/dxvk/10](../../expert/dxvk/10-config-debugging-testing.md), "How to check" | nothing new: grep commands over a DXVK log for "Found config", "Effective configuration"; the lines are in D14.32 | D14.32 |
| In flux at the pin | [expert/dxvk/10](../../expert/dxvk/10-config-debugging-testing.md), "In flux at the pin" | VOD3 | D14.34 |
| Terms | [expert/dxvk/10](../../expert/dxvk/10-config-debugging-testing.md), "Terms" | nothing new: definitions only | — |
| Not covered | [expert/dxvk/10](../../expert/dxvk/10-config-debugging-testing.md), "Not covered" | nothing new: whether GameNative overrides `DXVK_LOG_LEVEL` is answered in the chain (a typed value wins) | D17.42 |
| 1. The model in one screen | [expert/dxvk/11](../../expert/dxvk/11-bleeding-edge-2026.md), section 1 | VOD4 | D14.21, D17.19 |
| 2. Map of the instruments | [expert/dxvk/11](../../expert/dxvk/11-bleeding-edge-2026.md), section 2 | VOD5 | — |
| v2.5 (tag 56b7c8cd, 11 Nov 2024) | [expert/dxvk/11](../../expert/dxvk/11-bleeding-edge-2026.md), "v2.5 (tag 56b7c8cd, 11 Nov 2024)" | VOD6 | D14.21, D14.23, D14.41 |
| v2.6 (tag ad253b8a, 12 Mar 2025): tiler mode arrives | [expert/dxvk/11](../../expert/dxvk/11-bleeding-edge-2026.md), "v2.6 (tag ad253b8a, 12 Mar 2025): tiler mode arrives" | VOD7, VOD8 | D14.4, D14.5 |
| v2.7 (tag 54e9c1ba, 5 Jul 2025) | [expert/dxvk/11](../../expert/dxvk/11-bleeding-edge-2026.md), "v2.7 (tag 54e9c1ba, 5 Jul 2025)" | VOD9 | D14.19, D14.14 |
| v3.0 (tag 97fe0c66, 23 Jun 2026; release page 25 Jun) | [expert/dxvk/11](../../expert/dxvk/11-bleeding-edge-2026.md), "v3.0 (tag 97fe0c66, 23 Jun 2026; release page 25 Jun)" | VOD10 | D14.6, D14.20, D14.19 |
| v3.1 (tag 70d7508c, 26 Aug 2026) | [expert/dxvk/11](../../expert/dxvk/11-bleeding-edge-2026.md), "v3.1 (tag 70d7508c, 26 Aug 2026)" | VOD11 | D14.6 |
| v3.2 (tag 1011dd97, 26 Nov 2026) | [expert/dxvk/11](../../expert/dxvk/11-bleeding-edge-2026.md), "v3.2 (tag 1011dd97, 26 Nov 2026)" | VOD12, VOD13 | D14.28, D14.29 |
| 4. The architecture story, and what to unlearn | [expert/dxvk/11](../../expert/dxvk/11-bleeding-edge-2026.md), section 4 | VOD14 | D14.19, D14.20 |
| 5. After 3.2, up to the pin | [expert/dxvk/11](../../expert/dxvk/11-bleeding-edge-2026.md), section 5 | VOD15 | — |
| 6. Open pull requests and issues [web] | [expert/dxvk/11](../../expert/dxvk/11-bleeding-edge-2026.md), section 6 | VOD16, VOD17, VOD18 | D14.7 |
| 7. Who works on what | [expert/dxvk/11](../../expert/dxvk/11-bleeding-edge-2026.md), section 7 | VOD19, VOD20 | — |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| VOD1 | DXVK's tree has no runnable tests: the last were removed on 31 Aug 2022 (`a11fb568`), and its two CI workflows (`.github/workflows/artifacts.yml`, `test-build-windows.yml`) only build. Nothing checks the profile table or option names, so a dead key or a pattern that does not compile passes CI. | [doc] | src | [expert/dxvk/10](../../expert/dxvk/10-config-debugging-testing.md), section 11 | link 14; any DXVK change for the phone is proven only by runs on the phone (C14.4's per-session arms) |
| VOD3 | DXVK's `AGENTS.md` arrived on 1 Dec 2026 (`626ca91f`, after v3.2, in no release); five commits of Oct–Nov 2026 carry AI co-author trailers that it now forbids. | [doc] | src | [expert/dxvk/10](../../expert/dxvk/10-config-debugging-testing.md), "In flux at the pin" | link 14; dates D14.34's rule |
| VOD5 | Commits per DXVK release, no merges, at the pin: v2.4.1..v2.5 460, v2.7..v3.0 898, v3.1..v3.2 274, v3.2..pin 16 (`git log --no-merges --oneline`). v3.0's range took almost a year (July 2025 to June 2026). | [doc] | src | [expert/dxvk/11](../../expert/dxvk/11-bleeding-edge-2026.md), section 2 | link 14; GameNative's 2.4.1-gplasync is about 2,500 upstream commits behind the pin |
| VOD10 | DXVK v3.0's tiler and Qualcomm changes, with first releases: image barriers kept in tiler mode (`fd704f42`, Jan 2026), mapped allocations re-routed to cached memory on tilers (`e3d3f69f`, Apr 2026), the flush-drop heuristic back (`c276b56b`), and immediate constant buffers lowered on every driver outside a Mesa list, Qualcomm's included and Turnip not (`5264dcaa`, Sep 2025); all in v3.0, none in 2.4.1. | [doc] | src | [expert/dxvk/11](../../expert/dxvk/11-bleeding-edge-2026.md), "v3.0 (tag 97fe0c66, 23 Jun 2026; release page 25 Jun)" | link 14; refines D14.4 (its constant-array lowering on Qualcomm's driver applies from 3.0 only) and D14.6 |
| VOD11 | DXVK v3.0.1 turned secondary command buffers off on desktop GPUs (`8b751b0b`); v3.0.2 added `DXVK_DEBUG=hang` (`c8117237`); v3.1 records every render pass on tilers into secondaries ("Allows us to modify render area for trivial passes", `d92226b6`, Aug 2026) and marks ARM64EC entry points hot-patchable (`DXVK_HOTPATCHABLE`). | [doc] | src | [expert/dxvk/11](../../expert/dxvk/11-bleeding-edge-2026.md), "v3.1 (tag 70d7508c, 26 Aug 2026)" | link 14; matches D14.6 and D14.37 with commits |
| VOD13 | DXVK v3.2 holds the ARM64X cross file (`7dd5edc1`, 17 Sep 2026), present timing, Reflex rewritten, the legacy frame limiter and latency trackers removed (`e7162359`, `a248e216`), eviction keeping one chunk free (`9c51dd8b`) and xlib removed (`aabbf004`). | [doc] | src | [expert/dxvk/11](../../expert/dxvk/11-bleeding-edge-2026.md), "v3.2 (tag 1011dd97, 26 Nov 2026)" | link 14; matches D14.21, D14.29 |
| VOD16 | Open DXVK PR #5929, "Nuke descriptor buffer path", a draft by the maintainer (25 Sep 2026), would remove the descriptor-buffer binding model, which 3.0's notes called deprecated. | [doc] | report | [expert/dxvk/11](../../expert/dxvk/11-bleeding-edge-2026.md), section 6 | link 14; no effect on the phone: neither Adreno driver gets descriptor buffers (D14.7); strengthens B14.9's rejection |
| VOD19 | Of DXVK's 901 commits in 2026 (to the pin), Philip Rebohle wrote 688, Robin Kertels 82 and WinterSnowfall 40; ARM64X is Arkadiusz Hiler's, the ARM64EC hot-patch attribute Jacek Caban's. | [doc] | report | [expert/dxvk/11](../../expert/dxvk/11-bleeding-edge-2026.md), section 7 | link 14; whose commits to read for an ARM64EC or ARM64X arm (B14.5) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| VOO1 | How DXVK issue #5899 was closed (a later Qualcomm driver, a DXVK change, or tiler mode off as the answer), and whether Qualcomm's 512.800.39 shows the freeze | Read github.com/doitsujin/dxvk/issues/5899 to its close; then, only if a 2.6+ arm on Qualcomm's driver is ever run, one run with tiler mode Auto | a pc for the reading; the phone for the run | VOL1, and whether S14.5's Auto holds on the Qualcomm fallback |
| VOO2 | What DXVK PR #4358 ("performance on certain mobile GPUs", v2.5) changed | Read the PR on github.com/doitsujin/dxvk | a pc | Whether 2.5+ carries a mobile change that bears on L14.14's 2.5 break point |

## Corrections found

None. (D14.4's Qualcomm constant-array lowering and D14.6's tiler behaviour hold for DXVK 3.0 and later only; VOD7 and VOD10 add the versions, and the chain already places tiler mode at 2.6, D14.21.)
