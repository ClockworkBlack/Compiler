# rexglue-sdk

<!-- Written by kit/pool (python -m sourcepool). Edits here are overwritten; change research/pool/registry/ instead. -->

[doc] GitHub · https://github.com/rexglue/rexglue-sdk · checked weekly · followed because in kit/watch/projects.json

**Why it matters:** SDK update: games built on its template inherit its release matrix (Linux ARM64, no Android)

## Releases

- [**nightly-20261204-890687a8**](https://github.com/rexglue/rexglue-sdk/releases/tag/nightly-20261204-890687a8) “Nightly 0.13.0-dev.g890687a8” · 4 Dec 2026 · pre-release · 3 files
  - Changes since previous nightly (d8a4ee05): · docs: app.cache\_root meaning clarification (890687a8) · ci: take the release notes from the release pull request (4e38fc85) · fix(base): flush to disk only in settings Save, not on every host file write (798e6c87) · chore(base): raise the audio, …
- [**nightly-20261203-d8a4ee05**](https://github.com/rexglue/rexglue-sdk/releases/tag/nightly-20261203-d8a4ee05) “Nightly 0.13.0-dev.gd8a4ee05” · 3 Dec 2026 · pre-release · 3 files
  - Changes since previous nightly (c49dae94): · test(kernel): catch a stream failure in the title fixture destructor (d8a4ee05) · fix(base): catch ThreadStop at the Windows thread entry and return its exit code (1e9fe168) · fix(gpu): scale integer num\_format texture fetches to the guest range …
- [**nightly-20261202-c49dae94**](https://github.com/rexglue/rexglue-sdk/releases/tag/nightly-20261202-c49dae94) “Nightly 0.13.0-dev.gc49dae94” · 2 Dec 2026 · pre-release · 3 files
  - Changes since previous nightly (26f9a5cf): · feat(kernel): Allocate host functions a runtime helper (#703) (c49dae94) · fix: keep non-ASCII paths as UTF-8 on Windows (#673) (2c8e36eb) · fix(kernel): silence a title's audio as soon as it starts terminating (#700) (55dfbdd5) · fix(base): unlink a …
- [**nightly-20261130-26f9a5cf**](https://github.com/rexglue/rexglue-sdk/releases/tag/nightly-20261130-26f9a5cf) “Nightly 0.13.0-dev.g26f9a5cf” · 30 Nov 2026 · pre-release · 4 files
  - Changes since previous nightly (f160828d): · fix(build): install MoltenVK from its target file on macOS (26f9a5cf) · fix(build): include the Vulkan loader in the macOS package (bb768224)
- [**nightly-20261129-f160828d**](https://github.com/rexglue/rexglue-sdk/releases/tag/nightly-20261129-f160828d) “Nightly 0.13.0-dev.gf160828d” · 29 Nov 2026 · pre-release · 4 files
  - Changes since previous nightly (20341d0e): · refactor(hid): use rex::EnumSet for pad button masks (f160828d) · refactor(base): size the EnumSet mask from numeric\_limits (f12617ca) · feat(base): add rex::EnumSet for sets of index enum values (b8066d5d) · feat(ui): show messages through the platform …
- [**nightly-20261128-20341d0e**](https://github.com/rexglue/rexglue-sdk/releases/tag/nightly-20261128-20341d0e) “Nightly 0.13.0-dev.g20341d0e” · 28 Nov 2026 · pre-release · 3 files
  - Changes since previous nightly (dd16b5f4): · build(cmake): bump the SDK version to 0.13.0 (20341d0e) · fix(app): warn on a refused or unknown setting and keep the earlier value (a5594805) · fix(ui): show the allowed values of every setting type as a list in the settings overlay (a50ef05d) · …
- [**v0.12.0**](https://github.com/rexglue/rexglue-sdk/releases/tag/v0.12.0) · 28 Nov 2026 · 5 files
  - What's Changed · fix: add Vulkan VMA component for mac by @Graine25 in https://github.com/rexglue/rexglue-sdk/pull/578 · docs by @Graine25 in https://github.com/rexglue/rexglue-sdk/pull/635 · fix(gpu): estimate the extent of unclipped draws on the CPU by default by @WizardOfWor1969 in …
- [**nightly-20261127-dd16b5f4**](https://github.com/rexglue/rexglue-sdk/releases/tag/nightly-20261127-dd16b5f4) “Nightly 0.12.0-dev.gdd16b5f4” · 27 Nov 2026 · pre-release · 3 files
  - Changes since previous nightly (d0f5fccd): · fix(kernel): return pending for asynchronous unbuffered file reads and writes (dd16b5f4) · perf(codegen): generate function bodies on several threads with a codegen --threads option (eae80aa3) · perf(codegen): index pending functions and absorbed gap …
- [**nightly-20261126-d0f5fccd**](https://github.com/rexglue/rexglue-sdk/releases/tag/nightly-20261126-d0f5fccd) “Nightly 0.12.0-dev.gd0f5fccd” · 26 Nov 2026 · pre-release · 3 files
  - Changes since previous nightly (44b7fdc5): · fix(gpu): estimate the extent of unclipped draws on the CPU by default (d0f5fccd) · fix(kernel): find a recompiled module named through the game partition path (4dd9c9c1) · fix(xam): remap a bind to a privileged port to the port 10000 above it (e0add812) …
- [**nightly-20261122-44b7fdc5**](https://github.com/rexglue/rexglue-sdk/releases/tag/nightly-20261122-44b7fdc5) “Nightly 0.12.0-dev.g44b7fdc5” · 22 Nov 2026 · pre-release · 3 files
  - Changes since previous nightly (115171b4): · ci: install LLVM 22.1.8 for the Windows build (44b7fdc5) · fix(ui): apply numeric settings when editing ends in the settings overlay (5ac3d9f1) · fix(gpu): wait for Vulkan submission fences in chunks (0ea9f3b8) · fix(gpu): keep a texture outdated when …

## Issues and pull requests that match our questions

Reports, not facts: what users or developers say, unchecked.

- [#497](https://github.com/rexglue/rexglue-sdk/pull/497) “fix(xam): don't sleep in XMPGetPlaybackController” · closed 14 Nov 2026 · matches heat
- [#411](https://github.com/rexglue/rexglue-sdk/pull/411) “\[Feature\] Win-ARM64” · closed 13 Nov 2026 · matches d3d12-arm
