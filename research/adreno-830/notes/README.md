# Working notes behind the Adreno 830 report

These are the researchers' own notes of 2–3 December 2026, one file per angle, behind [the Adreno 830 report](../README.md). They hold far more than the report: every claim with its source, date and grade, measurement tables, dead ends (what was searched for and not found) and open questions.

**Status: raw researcher output.** The report in the parent folder is the checked text. Each note's decisive claims were re-checked at their sources by a second agent, working separately; the results are in [`verification/`](verification/README.md), one file per note, each ending with further findings the researcher had missed. Where a note and its fact-check disagree, the fact-check is right, and the report uses its wording. The notes themselves were not edited afterwards.

Nothing in these notes was measured on the owner's phone for this study. The phone's own facts come from its Banana Native log of 1 December 2026, the DirectX 12 probe of 2 December 2026 and `research/STATE.md`.

## Files

| File | Angle | What it covers |
|---|---|---|
| [silicon-architecture.md](silicon-architecture.md) | The chip | Identity and chip IDs; slices, waves and registers; the command processor, AQE and GMU; tile memory, FlexRender, binning and LRZ; UBWC, system cache, memory bus and address space; textures, sparse memory, ray tracing, VRS and mesh shading; peak rates; the Adreno 750, 840 and X1-85 compared. Tables 1–6, among them the clock and memory-vote steps and the tile counts |
| [stock-driver.md](stock-driver.md) | The phone's own driver | Qualcomm 512.800.39: identity, feature matrix, limits, memory heaps, formats, QCOM extensions; the workarounds apps apply to it; defects reported on 2026 builds; Samsung's build table; how (and whether) it can be updated |
| [custom-drivers.md](custom-drivers.md) | Drivers an app can load | Turnip Gen8 V30 and V38, R1, T30, Rutabaga, Banners-Turnip, R3, faux123, WinNative's builds; Qualcomm 891.x extractions; GameNative's two driver lists; `TU_DEBUG`, `FD_DEV_FEATURES` and the other variables; the `debug.mesa` properties |
| [translation-layers.md](translation-layers.md) | GameNative's graphics stack | DXVK, VKD3D-Proton, Zink and GameNative's Vulkan wrapper on the Adreno 830; the requirement tables and the `WRAPPER_*` variables; settings for GTA V Legacy and Enhanced; experiments, one per cool session |
| [performance-power-observability.md](performance-power-observability.md) | Speed, power and watching the GPU | Benchmarks and power on 8 Elite phones; the clock governor and the two heat-cap paths; the sysfs files, gpuservice, Perfetto and AGI; adb commands; what the kit could add |
| [platform-vendor-features.md](platform-vendor-features.md) | Android's and the vendors' features | Qualcomm's SGSR, AFME and the rest; Game Booster, Game Optimizing Service and Developer options; ADPF; Game Mode and `cmd game`; `setFrameRate`; swapchains, present modes and pre-rotation; ANGLE |
| [emulator-ecosystem.md](emulator-ecosystem.md) | What the emulator communities know | Dolphin; the Switch emulators; Winlator, GameNative, GameHub and DroidDeck; other emulators and Ship of Harkinian; fan-cooled handhelds against the bare phone |
| [horizon.md](horizon.md) | News and what is coming | A dated sweep from 4 September to 3 December 2026 (Qualcomm, Samsung, Android 17, Mesa, the translation layers and apps, the community drivers) and a forward look to about March 2027 |

The fact-checks are in [`verification/`](verification/README.md): 375 items checked across the eight notes, with the counts per verdict and per file.

## Grades

Every claim in a note carries one of these grades (the FPS research's set). The report uses the short labels:

| Grade | Report label | Meaning |
|---|---|---|
| measured-fold7 | [F7] | A measurement on the owner's Galaxy Z Fold 7 (SM-F966U1) and nothing else |
| measured-fold7-other | [F7-other] | A measurement on another Galaxy Z Fold 7 (a review unit, another owner's phone, a database or issue report), which the note names |
| measured-same-soc | [8E] | A measurement on another Snapdragon 8 Elite / Adreno 830 device that is not a Fold 7, which the note names |
| measured-other-device | [other] | A measurement on different hardware, which the note names |
| read-in-source-or-docs | [doc] | Read in a project's source, release notes, wiki or official platform documentation |
| vendor-statement | [vendor] | A vendor's claim about its own product |
| community-report | [report] | A user report without a stated method |
| inferred | [inferred] | The researcher's own reasoning from sourced facts, with the working shown |
| unverified-lead | [lead] | Seen only in a snippet, an aggregator or another unchecked place |

## Claim ids and cross-references

- Each note numbers its claims: `C01`… (silicon), `stock-driver-NN`, `custom-drivers-NN`, `translation-layers-NN`, `perf-power-obs-NN`, `pv-NN` (platform), `emu-eco-NN` and `horizon-NN`. The fact-checks use the same ids.
- `MESH-NN`, `translation-stack-NN` and `android17-platform-NN` point to the FPS research notes in [`research/fps/notes/`](../../fps/notes/README.md) (`ocarina-adreno830-driver-mesh.md`, `gtav-translation-stack.md`, `cross-android17-platform.md`).
- Inside this folder, `custom-drivers.md` cites its sibling notes as `TL-NN` (translation layers) and `SD-NN` (stock driver).
- Line numbers such as "L141" refer to the phone's own Banana Native log of 1 December 2026, kept with report 12's evidence (`research/12-fold7-heat-fix/`).

## How the sources were reached

- Some hosts could not be reached from some sessions: gitlab.freedesktop.org (Mesa's merge requests), docs.mesa3d.org, Qualcomm's own pages, vulkan.gpuinfo.org, FauxVkDB in places, Android Authority and Reddit. Each note's "Dead ends" section says which, and what was used instead.
- Mirrors used: `chaotic-cx/mesa-mirror` for Mesa's source; the LineageOS and GrapheneOS copies of AOSP and `aosp-mirror`, because android.googlesource.com refused raw downloads (HTTP 403).
- Source code was read from git clones of public repositories in scratch folders. The custom-drivers fact-check also downloaded driver packages into an empty scratch folder and read them as data only (zip listings, strings, disassembly). Nothing downloaded was run. GameNative's own download server was blocked, so its wrapper packages were never opened.
