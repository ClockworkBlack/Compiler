# rexglue-sdk

<!-- Written by kit/pool (python -m sourcepool). Edits here are overwritten; change research/pool/registry/ instead. -->

[doc] GitHub · https://github.com/rexglue/rexglue-sdk · checked weekly · followed because in kit/watch/projects.json

**Why it matters:** SDK update: games built on its template inherit its release matrix (Linux ARM64, no Android)

## Releases

- [**nightly-20261212-9882047b**](https://github.com/rexglue/rexglue-sdk/releases/tag/nightly-20261212-9882047b) “Nightly 0.15.0-dev.g9882047b” · 13 Dec 2026 · pre-release · 3 files
  - Changes since previous nightly (1f288172): · docs(kernel): document title.update\_root as the update: mount only (9882047b) · test(app): select another variant after a reload (00ff242a) · docs(app): document the module lists as sets (4603464f) · feat(kernel): require the XAM interfaces at Connect …
- [**nightly-20261212-1f288172**](https://github.com/rexglue/rexglue-sdk/releases/tag/nightly-20261212-1f288172) “Nightly 0.14.0-dev.g1f288172” · 12 Dec 2026 · pre-release · 3 files
  - Changes since previous nightly (47f1115b): · test(app): reload a title app to core twice (1f288172) · feat(app): reload the runtime above core in the same process with rex::app::RequestReload (a40b6280) · feat(base): keep core modules loaded across runs with Config::core\_modules and …
- [**v0.14.0**](https://github.com/rexglue/rexglue-sdk/releases/tag/v0.14.0) · 9 Dec 2026 · 4 files
  - Summary This release adds layered game mounts with packages, VFS overlays and project file trees, and tool actions that run headless. It also brings many fixes to GPU, kernel and filesystem issues. \[!CAUTION\] This release has breaking changes. Migration steps are at the bottom. Filesystem · Build …
- [**nightly-20261208-47f1115b**](https://github.com/rexglue/rexglue-sdk/releases/tag/nightly-20261208-47f1115b) “Nightly 0.14.0-dev.g47f1115b” · 8 Dec 2026 · pre-release · 3 files
  - Changes since previous nightly (1067d550): · docs: update and cleanup docs (47f1115b) · chore: retire scripts folder (2313c938) · feat: add standard exit codes (d624a315) · ci: start the nightly build by hand only (b493eebb) · docs: update the workflow names (cfe61275) · ci: build releases and …
- [**nightly-20261207-1067d550**](https://github.com/rexglue/rexglue-sdk/releases/tag/nightly-20261207-1067d550) “Nightly 0.14.0-dev.g1067d550” · 7 Dec 2026 · pre-release · 3 files
  - Changes since previous nightly (d6138745): · docs(app): reword comments in the action and app headers (1067d550) · docs(filesystem): add the statuses for a full disk, a read at the end of a file and a move across mounts (1ac3ee9b) · test: write the backslash in three guest and host paths (9e3cae72) …
- [**nightly-20261206-d6138745**](https://github.com/rexglue/rexglue-sdk/releases/tag/nightly-20261206-d6138745) “Nightly 0.13.0.13-dev.gd6138745” · 6 Dec 2026 · pre-release · 3 files
  - Changes since previous nightly (e912788a): · fix(gpu): merge the interlock sample mask after the alpha test and alpha to coverage (d6138745) · fix(gpu): begin the fragment shader interlock before the kill check (5e9b5c3a) · fix(gpu): take guest sample 1 from host sample 3 for 2x MSAA on the …
- [**v0.13.1**](https://github.com/rexglue/rexglue-sdk/releases/tag/v0.13.1) · 5 Dec 2026 · 4 files
  - Summary This release fixes the macOS packages of v0.13.0, which could not start Vulkan. Fixes · Fix the macOS package containing a static MoltenVK archive as lib/libMoltenVK.dylib. CMake picked the static MoltenVK XCFramework from the Vulkan SDK, so a program could not load MoltenVK at startup. The …
- [**nightly-20261205-e912788a**](https://github.com/rexglue/rexglue-sdk/releases/tag/nightly-20261205-e912788a) “Nightly 0.13.0.2-dev.ge912788a” · 5 Dec 2026 · pre-release · 3 files
  - Changes since previous nightly (890687a8): · cicd: add workflow dispatch to all builds (e912788a) · build: update ccache to 1.2.27 (895e6dfd) · test: catch a settings reset failure in the title and console test destructors (c6a2915b) · fix(build): disable Tracy crash handler on non-Windows …
- [**v0.13.0**](https://github.com/rexglue/rexglue-sdk/releases/tag/v0.13.0) · 4 Dec 2026 · 4 files
  - Summary This release fixes many kernel, XAM, GPU and macOS issues and adds new settings, input, and filesystem features. \[!CAUTION\] This release has breaking changes. Migration steps are at the bottom. Settings · A syntax error or invalid value in a setting file now logs a warning and keeps the …
- [**nightly-20261204-890687a8**](https://github.com/rexglue/rexglue-sdk/releases/tag/nightly-20261204-890687a8) “Nightly 0.13.0-dev.g890687a8” · 4 Dec 2026 · pre-release · 3 files
  - Changes since previous nightly (d8a4ee05): · docs: app.cache\_root meaning clarification (890687a8) · ci: take the release notes from the release pull request (4e38fc85) · fix(base): flush to disk only in settings Save, not on every host file write (798e6c87) · chore(base): raise the audio, …

## Issues and pull requests that match our questions

Reports, not facts: what users or developers say, unchecked.

- [#497](https://github.com/rexglue/rexglue-sdk/pull/497) “fix(xam): don't sleep in XMPGetPlaybackController” · closed 14 Nov 2026 · matches heat
- [#411](https://github.com/rexglue/rexglue-sdk/pull/411) “\[Feature\] Win-ARM64” · closed 13 Nov 2026 · matches d3d12-arm
