# For the Banana Native F7 build

Ready pieces for the F7 build (`banana/` on its own branch of this repository). What each one is for is in [../04-build-changes.md](../04-build-changes.md).

**What the F7 build took (2 December 2026, evening).** The launcher part of `0005` (the notice at a start on a warm phone) is in the build as `banana/patches/0014-…`. `picks-line-pr710.tsv` and `0004` were not used: the build's own patch 0005 makes the GPU clock floor follow the frame instead. The host part of `0005` (the governor) was not taken. Reasons for each in [../04-build-changes.md](../04-build-changes.md), "State on 2 December". The files below are kept as they were written.

| File | What | State |
|---|---|---|
| `picks-line-pr710.tsv` | One line for `banana/picks.tsv`: upstream commit `024b2509` (pull request 710), which turns the GPU clock floor off by default on this phone's kernel path | Preferred way to take the change. The four paths it takes were rebuilt here and match upstream's byte for byte |
| `0004-Banana-Native-F7-GPU-clock-floor-off-by-default-on-host-DCVS.patch` | The same change as a patch | Fallback only, if the build cannot fetch `refs/pull/710/head`. Never use both. Applies with `git am` on the F7 tree; patches 0001 to 0003 still apply after it |
| `0005-Banana-Native-F7-a-thermal-governor.patch` | A heat governor for Android: a notice at a hot start, and less work while the phone is hot (GPU clock floor off, compiles one at a time, prewarm held, frame step at 20 fps), each part with a switch | Applies with `git am` after either of the two above. Its policy test passes on a PC with address and undefined-behaviour checks on. **Not yet built for Android, not yet run on a phone** |
| `thermal-governor-design.md` | The governor's design: what each part does and where, the switches, the risks, how to prove it on the phone | Notes for whoever builds and tunes it |

## To use them

1. Add the pick line to `banana/picks.tsv` (or, failing that, copy the 0004 patch into `banana/patches/`).
2. Copy the 0005 patch into `banana/patches/`. Patches are applied in name order after the picks; any number after 0003 works.
3. In `banana/pins.env`: add `t_android_thermal` to `HOST_TESTS`, and `DM_VK_THERMAL_CALM_S DM_VK_TEST_THERMAL` to `CHECK_SWITCHES`.
4. Push. The build's workflow compiles it for Android and runs the host tests; that is the first real check of the launcher's Java part and of the two host files that could only be type-checked piece by piece here.

If the Java part fails to build, split the start notice (`GameActivity.java`, `HeatStart.java`) into a patch of its own and ship the host governor first.

## What the build's tests do not cover

- The frame-step change (`dm/host/hle_fpslock.c`: holding 20 fps while hot) is covered by `t_fpslock`, which the build's host-test job cannot run on plain Linux. It was run here only with stand-ins for the platform layer. Check it on the phone: with the governor's test switch on, the log's `frame step: game time … of real time` line must stay at 1.000.
- Upstream has an open pull request (703, into its `preview` branch) that edits the same two functions for a clock relief of its own. If it is merged, this patch will need rebasing.

## First run on the phone

No heat is needed to see it work. Add `DM_VK_TEST_THERMAL=3` to the game's Extra environment for one run: the governor then acts as if the phone were at thermal status 3, while the log's pace line keeps the phone's real status. Expect a `[vk] thermal governor:` line, `frame step cap 30 → 20 fps`, `GPU clock floor KGSL 0 % (0)` and `(governor: floor off, compiles one, speculative held, cap 20)` on the pace lines. Remove the line afterwards.
