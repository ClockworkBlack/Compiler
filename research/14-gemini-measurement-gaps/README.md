# Report 14 (Gemini, checked by Claude): error bars, the CPU side of the heat, three tools, platform and licence

**Status, 4 December 2026:** Gemini's raw answer to the four expert-depth gaps of the [3 Dec audit](../../audit/2026-12-03/README.md), with every finding checked against this phone's own runs, the chain and the primary sources. Nothing here was run on the phone. [STATE.md](../STATE.md) and the phone's logs win over this folder; this folder's check wins over Gemini's text. The checked facts are staged for the chain in [chain-inbox/2026-12-04-gemini-measurement-gaps](../../chain-inbox/2026-12-04-gemini-measurement-gaps/README.md).

## The result first

- **About half right; its three biggest claims are wrong or half wrong, each in a direction that would mislead the plan:**
  1. **C3, "the 2.0 GHz CPU cap at thermal status 0 is Samsung policy, and cooling won't lift it": wrong for this phone.** At status 0 the caps followed headroom (skin heat): the top clocks 3,532 / 4,473 MHz at headroom 0.73 and under, the 2.0 GHz pair near 0.80; with the cooler every clock was at its top **[F7]** (gm-14, gm-15).
  2. **C1, Banana Native's threads: wrong program.** It is not a Yuzu or Eden emulator; its frame work runs on a replay thread and an encoder **[F7]** (gm-10, gm-11).
  3. **T3, "FrameTimeline works for Vulkan games in a SurfaceView": wrong.** Perfetto's own page says SurfaceViews are not supported; `dumpsys SurfaceFlinger --latency` and `--timestats` are the tools, and they compare Turnip and Qualcomm's driver like for like (gm-23, gm-24).
- **Three more claims need correcting:** Perfetto's `counter` table has no `dur`, so Gemini's SQL cannot run (use `android_gpu_frequency`, gm-21); Qualcomm's 891.14 reports Vulkan 1.3.351, not 1.4, and has no mesh shaders on this chip (gm-22); the GPL's "three years" and "spare parts" belong to 6(b), not 6(d), and 6(d) allows a third party's server (gm-28, gm-29).
- **New for the chain:**
  - **An explicit broadcast works between apps signed with different keys**, which overturns chain D4.27 (gm-25), as audit 01 had said.
  - **Mainline Linux's `sm8750.dtsi` has no CPU power coefficients**; Qualcomm's `sun.dtsi` does, and report 13 has already read them (gm-18, gm-19).
  - **Samsung's CPU limit on this chip's kernel is `/sys/devices/system/cpu/cpufreq_limit/cpufreq_max_limit`**, not the `/sys/power/` path Gemini named (gm-13).
  - **Statistics:** two runs per arm already give a finite t (Gemini says three); a decision needs four per arm (gm-02, gm-03).
  - **Clock scaling held within 4 %** on this phone's village view, once (gm-06), so "physically invalid" is overstated; carry a ±10 % band (gm-07).
- **A stale line found:** [chain/01-routes.md](../../chain/01-routes.md), "Changed by later links", still calls the 2.0 GHz pair "Samsung's ceiling for the app, not heat" (gm-32). Fix it when the runs inbox is folded in.
- **Unusable as given:** E4's run-to-run figures (no source; gm-09).

## Files

| File | What it holds | Read it for |
|---|---|---|
| [01-gemini-report-as-received.md](01-gemini-report-as-received.md) | Gemini's text, one section per finding (E1–E4, C1–C6, T1–T3, L1–L3) and its summary lists; the wording unchanged, only the flattened tables restored | What Gemini said; never as a fact |
| [02-verification.md](02-verification.md) | Each finding: verdict (Holds, Partly, Wrong, Lead, No source), what holds, what is wrong, the statement as it should stand with its label, and the sources read on 4 Dec | Why a verdict is what it is |
| [claims-ledger.md](claims-ledger.md) | 32 checked claims, `gm-01`–`gm-32`, one row each: the statement, its label, the Gemini finding it checks, the verdict, the source and how it was checked | Retrieval: the facts as they stand |
| [CHAIN-INDEX.md](CHAIN-INDEX.md) | Written by `python3 kit/f7.py chain index --write` | Which chain lines cite which section |

## How it was checked

1. **Newest evidence first:** the phone's runs of 3–4 December, staged in [chain-inbox/2026-12-04-fold7-runs](../../chain-inbox/2026-12-04-fold7-runs/README.md) (RD, RL IDs); then the chain by ID; then report 13 ([13-measurement-gaps](../13-measurement-gaps/README.md)), which answers the same three gaps in the same days and whose decisive claims a second reader had confirmed at their sources.
2. **Primary sources read again on 4 Dec** where the repository did not settle a point: Perfetto's source and docs (main), mainline Linux's `sm8750.dtsi`, the GPL-3.0 text (SPDX's copy), and three developer.android.com pages. gnu.org and UL's support site were refused by the network; vulkan.gpuinfo.org was not tried. The list is at the end of [02](02-verification.md).
3. **Labels** are the project's: [F7] this phone, [8E] another Snapdragon 8 Elite device, [other], [doc], [vendor], [report], [inferred], [lead]. Gemini's own words (Documented, Verified in source) are not labels; every Gemini finding is [report] until checked.

## What it changes

Nothing in STATE.md's decisions. The labels of each change are in the [ledger](claims-ledger.md): [F7] for this phone's runs, [doc] for sources, [inferred] for the bands and rules. For the chain, through the inbox only (a session folds them in; nothing here edits `chain/`):

| Chain line | Change | From |
|---|---|---|
| D4.27 | Correct: an explicit broadcast works between apps signed with different keys | gm-25, gm-26 |
| D4.29, B4.2 | A certificate pin adds less than the plan says: Android already refuses an update signed with another key | gm-27 |
| L11.3, C11.6 | Carry a band of about ±10 % on clock-scaled GPU time; one cool check came within 4 % | gm-05–gm-07 |
| C5.13, L5.20, L5.26, chain/01's "Changed by later links" | Confirm the runs inbox's RL2: the caps follow headroom; the 2.0 GHz pair is a warm-skin step | gm-14, gm-15, gm-32 |
| O9.6, C7.6 | No A/B winner below four runs per arm | gm-03 |
| O11.3 | Use `android_gpu_frequency` for time at each GPU clock | gm-21 |
| D5.49 | The node's full path on the SM8750 kernel | gm-13 |
