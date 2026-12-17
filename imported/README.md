# Work from other chats, brought in on 15 Dec 2026

Between 4 and 12 Dec several Claude chats left work on branches the main line never merged. On 15 Dec every remote branch was compared file by file with `claude/awesome-bohr-i69w8v`. This page says what came in, where it went, and what was left out and why. Nothing here was re-checked at its sources on 15 Dec: each file is as its chat left it.

## Already in the main line

The research tracks of 2 Dec (`claude/banana-native-research`, `-fold7-firmware-android`, `-gamenative-research`, `-turnip-adreno830-research`, `-upstream-dxvk-research`, `-vulkan-research`, `-wine-proton-research`) and `ccr-d669c01f`, `ccr-61bde192`: every file they added is in the main line, under the history rewrite of 2 Dec, with later edits. The branches `claude/beautiful-knuth-ao3ker`, `-eloquent-carson-bjb6d9`, `-practical-ritchie-jdy5qb`, `-magical-rubin-qzwv9b`, `-f7-launcher-fg-floor-gt`, `-exciting-archimedes-3cv3hw`, `-fold7-research` and eight `ccr-…` branches have nothing the main line lacks.

## Brought in

| Where | What | From |
|---|---|---|
| [research/14-gemini-measurement-gaps/](../research/14-gemini-measurement-gaps/README.md) | A Gemini report on the measurement gaps, verified claim by claim | `ccr-2d5a9fc9` |
| [research/15-gemini-adreno830-methodology/](../research/15-gemini-adreno830-methodology/README.md) | A Gemini report on Adreno 830 methodology, checked | `ccr-91acaf26` |
| [research/15-gemini-platform-and-observability/](../research/15-gemini-platform-and-observability/README.md) | Two Gemini reports (security and GPL-3.0; Adreno 830 profiling) and their fact checks | `ccr-c51c927a` |
| [research/12-fold7-heat-fix/runs-2026-12-04/](../research/12-fold7-heat-fix/runs-2026-12-04/README.md) | The Fold 7 runs of 4 Dec as a timeline, with charging events | `ccr-c51c927a` |
| `research/14-expert-measurement-gaps/staged-2026-12-05/`, `derive.py`, `derived.tsv` | Derived figures from the expert measurement gaps | `ccr-c51c927a`, `ccr-db489040` |
| `audit/2026-12-04-grading/`, `audit/2026-12-08-fold-in/` | The grading of 4 Dec by discipline; the fold-in audit of 8 Dec | `claude/compiler-knowledge-grading-qjx2sm`, `ccr-c51c927a` |
| `banana/withdrawn/` | Banana Native patch 0005 (GPU clock floor follows the frame rate), withdrawn, with why | `ccr-980c8133` |
| `kit/vkd3d/`, `kit/frame-generation/README.md`, `kit/xbox-series/` | A VKD3D-Proton patch (ray tracing tier 1.1 without ray-tracing pipelines; never built here), notes on frame generation and on Xbox Series builds | `ccr-efbcff19` |
| `kit/wine/tools/d3d12probe/wavecheck.hlsl` | A wave-size check shader for the DirectX 12 probe | `ccr-026eea70` |
| `research/pool/registry/projects.yaml`, `temp-root-samsung` | A tracked [lead]: Samsung temporary-root tooling, watched for a payload matched to the owner's exact build. Not a plan: no Fold 7 can be rooted by any route the chain accepts (C10.2) | `claude/zealous-cerf-5aq750` |
| `imported/2026-12-0…/` (18 folders, this folder) | Staged facts from 4–8 Dec: Gemini research rounds 1 and 2, the grading, the exam of 5 Dec, the kernel source's CPU limiter, kit caps, probe tiles, predictive models, wave and battery tests, code reads of 8 Dec, an existing container, Adreno 830 methodology, profiling, security, upstream checks | twelve chats |

**Why the staged folders are here and not in `chain-inbox/`.** Their IDs clash with lines the main line staged later (246 of them: the prefixes UD, GO and others were reused), some cite chain lines that exist only in the rebuilt chain below, and two tables list changes rather than define lines. In `chain-inbox/` they would fail the audit and the kit's tests. To fold one in: give its lines a prefix no folder uses, point its citations at main-line IDs, move it to `chain-inbox/`, and run `python3 kit/f7.py chain audit`.

## Left out, and why

| What | Where | Why |
|---|---|---|
| **A rebuilt chain** (links split into `.2`–`.7` parts and "continued" files, links 20–22 for cool-start runs, measuring on the phone and GTA V after 3 Dec, a renumbering table, `FOLDED.tsv`, `HELD.tsv`, `PLAN.md`, `TRACES.md`) | `ccr-5de7fa6e`, `ccr-5756739d`, `ccr-f177fc09`, `ccr-c51c927a-rdkhdg-merge` (8 Dec), `ccr-db489040` | A second chain beside the main one, which kept 19 links and moved on for a week. Taking it in means choosing one chain: **the owner's decision** |
| **The judge and the hand-over** (`kit/judge/`, `chain-inbox/judge/`, `handoff/2026-12-05-fold/`, `handoff/2026-12-06-merge/`, about 2,000 files; the queue folders `chain-inbox/2026-12-04-queue*/`, 273 files) | the same branches, `ccr-8084aa2a`, `ccr-ecf8ad58`, `ccr-8daea183`, `ccr-213a70d8`, `ccr-6bbf6e39`, `claude/gold-brief-batch-processing-*`, `claude/opus-session-setup-uyszu5` | Working material of the rebuilt chain's process; it belongs with it |
| **Kit code that changes shared modules**: `f7 chain search`, `recall`, `verify` (with an exam's recall set), the battery and cap-cause lines of `heat log`, `gnrun.py` (GameNative run files), the pool's Wayback fallback, a GTA V Enhanced manifest | `claude/compiler-knowledge-grading-qjx2sm`, `ccr-026eea70`, `ccr-c51c927a` | Each needs edits to `kit/f7kit/chain.py`, `heatlog.py` or the pool that the main line never got; brought in as loose files they broke 26 tests. A port of its own |
| Banana Native patch 0016 (the battery on the five-second line) | `ccr-026eea70` | A file in `banana/patches/` changes the next CI build: needs the owner's go |
| Workflow files (`.github/workflows/`) | `ccr-213a70d8`, `ccr-5756739d`, `ccr-5de7fa6e` | They run on GitHub on their own (the judge, daily staging): not added without the owner's word |
