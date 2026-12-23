# App-side speed levers after the first Max FPS run

Staged 23 December. Not yet part of the chain.

| ID | Data | Label | Source | Belongs to |
|---|---|---|---|---|
| MCD40 | **The F7 app 1.4.32 is declared a game** (`android:appCategory` game, `isGame` true), targets SDK 36 (min 29) and declares Samsung's `libperfsdk.performance.samsung.so`, not required. Game Booster's per-game settings (Gaming Hub › ⋮ › Game Booster) should therefore list it; whether Performance there lifts Samsung's caps is unmeasured | [doc] the manifest, parsed; [vendor] Samsung's UK support page for the menu (written for One UI 7) | The APK of release `gamenative-f7-1.4.32-7f95347-run138`; `research/pool/registry/pages.yaml` `samsung-game-booster-settings` | link 16; open item 8 |
| MCD41 | **Samsung's Performance SDK starts in the F7 app** (in the run of 22 Dec, 22:35 UTC: "Samsung Performance SDK initialized successfully", "Using Samsung Performance Driver"); no requested performance level appears in that log | [F7] | That run's app log, in the private workbench | link 17 (O17.9, partly answered) |
| MCD42 | **Samsung's CPU caps follow heat within one run** (22 Dec, 22:35 UTC): the full 3,532 / 4,473 MHz for the first 2 s, cut from 3 s; 2,227 / 2,246 at thermal status 1; mostly 1,363 / 1,401 at status 2; 960 / 1,017 at status 3 (66 s of the run) | [F7] | That run's `f7-run.jsonl`, in the private workbench | link 5 (C5.13, L5.26) |
| MCD43 | **The hint session (ADPF) has never run on the phone:** all 32 F7 run logs uploaded so far record `adpf_mode` off. It is on by the game menu's More tests… › Hint session or Hint session A/B, or `F7_ADPF=on` or `ab` | [F7] the run logs; [doc] GameNative F7 patch 0076 | Those logs, in the private workbench | link 16 (GD18, GO3) |
| MCD44 | **Game mode did not run in any of the 12 uploaded runs from 21 Dec 19:14 UTC to 22 Dec 22:35 UTC:** each launch trace says Shizuku was not running. On 19 Dec it ran (one launch stopped 200 apps). Shizuku's manual says a wireless-debugging start must be done again after every reboot | [F7] the launch traces; [doc] Shizuku's manual | Those traces in the private workbench; `research/pool/registry/pages.yaml` `shizuku-setup-guide` | link 16 (the F7 app's Game mode) |
| MCD45 | **An app on this phone can read the GPU clock, so the F7 run log could:** Banana Native reads `gpuclk` and `max_gpuclk` under `/sys/class/kgsl/kgsl-3d0/` (chain D11.12), the F7 app already reads GPU busy from that folder (99 % in the world), and the adb shell cannot read `gpuclk`. The run log records no GPU clock today | [F7] chain D11.12 and the 22 Dec app log; [doc] Banana Native's source as report 12 quotes it | Chain D11.12; that run's app log | link 11; link 16 (patch 0076) |
| MCD46 | **The runner's upscaler is on unless `LARP_UPSCALER` is `off`, and the owner's `settings.ini` already asks for FSR at Performance** (22 Dec, 22:35 UTC). Its choices are off, DLSS, FSR, XeSS and DittoSR, so setting it to an "on" value adds nothing there | [inferred] from the runner's source; [F7] that run's settings line | The runner source and that run's log, in the private workbench | link 8 and 9, the frame-rate levers |
| MCD47 | **The runner's shadow-mesh skip acts only on the mesh shader stand-in.** `LARP_SKIP_SHADOW_MESH=all` drops the stand-in's draws into the square depth-only shadow targets; with real mesh shaders it does nothing, so a run with them keeps every shadow | [inferred] from the runner's source; [doc] its own runtime note | The runner source, read in the private workbench | link 9, the native mesh try |

## Logic

| ID | Follows from | Says |
|---|---|---|
| MCL17 | MCD44 | The run steps restart the phone, which most likely stopped Shizuku, and Game mode with it, in every run since 21 Dec [inferred]. A step "after restarting, open Shizuku and tap Start" would bring Game mode back; the launch trace must then say it is on |

## Open

| ID | Question | Needs | We expect |
|---|---|---|---|
| MCO12 | Whether the first Max FPS run (23 Dec, about 01:33 UTC) ran without Game mode too | Its launch trace, once uploaded | Yes: no Game mode [inferred] |
