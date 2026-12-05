# Working notes behind the FPS research

These are the researchers' own notes from the study of 2 December 2026, one file per angle (the two `gap-` files come from a second round that filled gaps the first round left). They hold far more detail than the reports in the parent folder: every claim with its source and date, measurement tables, dead ends (what was searched for and not found) and open questions.

**Status: raw researcher output.** The reports in the parent folder are the checked text. Each note's decisive claims were re-checked at their sources by a second agent; the results are in [`verification/`](verification/README.md), one file per note, each ending with further findings the researcher had missed. Where a note and its fact-check file disagree, the fact-check file is right, and the reports follow it. The [claims ledger](../08-claims-ledger.md) lists every verdict.

Every claim in a note carries one of these grades:

| Grade | Meaning |
|---|---|
| measured-fold7 | A measurement on the owner's Galaxy Z Fold 7 (SM-F966U1) and nothing else |
| measured-fold7-other | A measurement on another Galaxy Z Fold 7 (a reviewer's unit, another owner's phone, a database or telemetry entry), which the note names |
| measured-same-soc | A measurement on another Snapdragon 8 Elite / Adreno 830 device, not a Fold 7 |
| measured-other-device | A measurement on different hardware, which the note names |
| read-in-source-or-docs | Read in a project's source, release notes, README, wiki, or official platform documentation |
| vendor-statement | A claim by Samsung, Qualcomm, Google, Rockstar, Valve and so on about their own product |
| community-report | A user report without a stated method |
| inferred | The researcher's own reasoning from sourced facts |
| unverified-lead | Seen only in a snippet, an aggregator, an AI-written page, or memory |

## Files

| File | Angle |
|---|---|
| [prior-ocarina.md](prior-ocarina.md) | Ledger of what reports 05–11 and the kit already said about the Switch 2 Ocarina remake's frame rate, with the inconsistencies between them |
| [prior-gtav.md](prior-gtav.md) | The same for GTA V in GameNative (reports 01–11 and the kit) |
| [prior-device.md](prior-device.md) | The same for the Fold 7 as a thermal, power and display platform, and for the kit's measurement rules |
| [ocarina-banana-state.md](ocarina-banana-state.md) | Banana Native and its sibling runners: where the project lives, releases, and every frame-rate setting |
| [ocarina-measurements.md](ocarina-measurements.md) | Measured frame rates of the remake on Snapdragon 8 Elite and neighbouring chips |
| [ocarina-adreno830-driver-mesh.md](ocarina-adreno830-driver-mesh.md) | Adreno 830 drivers on the Fold 7 and the mesh-shader problem |
| [gtav-gamenative-state.md](gtav-gamenative-state.md) | GameNative: current state and every performance-relevant feature and setting |
| [gtav-measurements.md](gtav-measurements.md) | Measured GTA V frame rates on Snapdragon 8 Elite devices under translation layers |
| [gtav-settings.md](gtav-settings.md) | GTA V settings, files and launch options by how much CPU and GPU work they remove |
| [gtav-translation-stack.md](gtav-translation-stack.md) | FEX, Box64, Proton ARM64EC, DXVK / VKD3D-Proton and Turnip settings that change frame rate or frame-time consistency |
| [gap-gtav-enhanced.md](gap-gtav-enhanced.md) | GTA V Enhanced on Snapdragon 8 Elite Android phones: whether it starts, in which container, at what frame rate |
| [device-fold7-thermal-envelope.md](device-fold7-thermal-envelope.md) | The Fold 7's sustained performance in numbers |
| [device-samsung-software-levers.md](device-samsung-software-levers.md) | One UI 9 and Android 17 switches that change sustained performance or pacing without root |
| [device-cooling-charging.md](device-cooling-charging.md) | Coolers, charging and passive measures, with measured effects |
| [gap-power-budget.md](gap-power-budget.md) | The Fold 7's sustained power budget in watts, and what frame-capped games draw |
| [cross-framegen-upscaling.md](cross-framegen-upscaling.md) | Frame generation and upscaling on an Adreno 830 phone |
| [cross-memory-stability.md](cross-memory-stability.md) | Memory and process stability over a 30-minute session on 12 GB and 16 GB |
| [cross-pacing-measurement.md](cross-pacing-measurement.md) | Frame pacing, where to cap, and how to prove a 30 fps floor without root |
| [cross-android17-platform.md](cross-android17-platform.md) | Android 17 / One UI 9 platform changes that help or break the two stacks |

No game files, dumps, keys, drivers or packages were downloaded for these notes: documentation only.
