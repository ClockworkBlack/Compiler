# Link 10, page 5: the phone as a platform: locked for good, read without root, continued

Page 5 of [link 10](10-phone-platform.md), whose first page holds the question, what the link rests on and the earlier lines. Lines here continue link 10's numbering (`python3 kit/f7.py chain next 10` gives the next free IDs) and are never moved to another page.

## Data

| ID | Fact | Label | Source |
|---|---|---|---|
| D10.304 | The kit writes local clock times no redactor touches: session folder names (`%Y%m%d-%H%M%S`, `log.py` line 64), console lines (line 103), `f7 bundle`'s default zip name (`f7-logs-%Y%m%d-%H%M%S.zip`, `cli.py` line 656), the bench's run.json `started` (no zone, `bench.py` line 469) and every logcat line (`-v threadtime`, line 402). Refines D7.44: the local clock times beside the offsets, and where each is written. Refines B10.11: where the local clock times sit. | [doc] (the kit's code) | [kit/f7kit/log.py](../kit/f7kit/log.py) lines 64 and 103; [kit/f7kit/cli.py](../kit/f7kit/cli.py) line 656; [kit/f7kit/bench.py](../kit/f7kit/bench.py) lines 402 and 469; read 8 Dec |
| D10.305 | `log.redact` has no rule for the runner's signer hash, game file names or phone storage paths (it covers serials, the PC's home path, e-mail, MAC and IPv4 addresses, SSIDs, account names); the committed runner logs had the signer and game file name removed by hand ('signer [removed]', '<game file>.nup'), as a runner log beside a bench run needs. Refines D10.115: the runner log's signer and game file names, which no rule covers. Refines B10.11: what scrubbing the runner's log as the committed ones were means. | [doc] (the kit's code; the committed run E log) | [kit/f7kit/log.py](../kit/f7kit/log.py) lines 225-255; [the run E log](../research/12-fold7-heat-fix/logs/2026-12-04-030731-fold7-oot-run-e-cooler.log) lines 1-3; read 8 Dec |
| D10.306 | The bundle's test (`test_session_files_redaction_and_bundle`, `test_tools.py` lines 99-121) checks only that a serial, an e-mail address, an IPv4 address, an SSID and a MAC address are removed and that version numbers are kept: no UTC offset, local time, token, Steam ID or package list. Refines D10.132: what the bundle's test checks, and what it leaves out. | [doc] (the kit's tests) | [kit/tests/test_tools.py](../kit/tests/test_tools.py) lines 99-121, read 8 Dec |

## Logic

| ID | From | Therefore |
|---|---|---|
| L10.51 | D5.37, D5.205, D5.293, D5.298, D5.334, C10.9, O9.8, L5.19 | No adb command, setting or tool tried has moved Samsung's CPU row without root: `cmd game` acts only for apps declared games, `cmd thermalservice override-status` only relabels the status, `cmd power`'s fixed-performance mode is for development and yields to throttling, and the published throttling switches need root or never shipped, as do the limit nodes (D5.37, D5.205, D5.293, D5.298, D5.334). The one untried lever that might lift it is classing Banana Native as a game (Good Lock's Game Booster+ › Game category settings): run H of O9.8, from a cool start and at one load, expected to move no cap (L5.19) [inferred]. Refines C10.9: what has been tried, and the one lever left. |
| L10.52 | D10.9, D10.126, D13.259, L13.12, L13.53 | An update to One UI 9 keeps the kernel on android15-6.6 (6.6.127 on the carrier SM-F966U's firmware, inferred for the SM-F966U1: D10.9), so it brings no working kernel ntsync driver, which came in Linux 6.14 (D13.259, L13.53), and GameNative keeps its userspace ntsync (L13.12): the update gives no Wine-side sync gain [inferred]. Refines L10.4: the update's kernel, and no kernel ntsync with it. |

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
| O10.35 | Whether the Fold 7's own device tree keeps Qualcomm's reference CPU values: the power coefficients 238 and 588, the idle states and the CPU trip points. Refines O10.19: the CPU's power coefficients, idle states and trip points too. | In the Fold 7's SM-F966U kernel package from a mirror (D10.120), read for its CPU limiter table on 5 Dec (D10.123), or Samsung's own SM-F966U1 package (O10.9): `sun.dtsi` and `sun-thermal.dtsi`, if the package holds them | A computer and the kernel package | The same as the reference [inferred]: the Galaxy S25 releases matched on every GPU item (D11.48) | D10.104, D10.208, D5.362, L5.95: whether the reference's coefficients, idle states and trips hold for this phone |
| O10.36 | Whether One UI 8 on the Fold 7 offers Developer options › System Tracing, and whether its frequency category records `power/gpu_frequency` | Developer options › System Tracing: tick the CPU-frequency and thermal categories, turn Long traces on, record a minute in a game, open the file at ui.perfetto.dev and look for a `gpufreq` track | The phone only | Shown, as devices on Android 9 or later include the app (D10.235), with a `gpufreq` track if Samsung's build keeps Perfetto's `freq` category, which holds `power/gpu_frequency` (D10.220) [inferred: L10.49] | L10.49: whether the GPU clock can be logged for GameNative and Dolphin with no computer |

## Where the detail is

| ID | Topic | Read | What is there |
|---|---|---|---|
