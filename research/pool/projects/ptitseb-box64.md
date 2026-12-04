# ptitSeb/box64

<!-- Written by kit/pool (python -m sourcepool). Edits here are overwritten; change research/pool/registry/ instead. -->

[doc] GitHub · https://github.com/ptitSeb/box64 · checked monthly · followed because the research cites it 5 times

## Releases

- [**v0.4.4**](https://github.com/ptitSeb/box64/releases/tag/v0.4.4) · 2 Aug 2026 · 3 files
  - What's Changed · A new box64-configurator is now present (a python app) to help managing custom RCFILE profiles. It is available in both english and chinese. · DynaCache is now enabled by default. It will compress the files and use up to 2GB of disk space. · You can use box64-configurator on the …
- [**v0.4.2**](https://github.com/ptitSeb/box64/releases/tag/v0.4.2) · 20 Apr 2026 · 2 files
  - What's Changed · This version add lots on unconnected new things, like a PPC64LE backend, Vulkan overlay support or more Dynarec finetuning! =\> Vulkan x64 overlay support. That means using the linux version of Steam, Fossilize & GameOverlayUI will work. =\> Many dynarec refactors, especially on …
- [**v0.4.0**](https://github.com/ptitSeb/box64/releases/tag/v0.4.0) · 3 Jan 2026 · 2 files
  - What's Changed This version added many important refactors: the opcode prefix decoder for Dynarec, libGL and Vulkan, the FSGSBASE support, making segments handling easier and faster. =\> Improved compatibility across all architecture, allowing more DRM protected game to run =\> the prefix refactor …
- [**v0.3.8**](https://github.com/ptitSeb/box64/releases/tag/v0.3.8) · 13 Oct 2025 · 2 files
  - What's Changed · This version introduce DynaCache, a disk cache for the generated native code. It's not enabled by default for now (but it will use cache file if present by default). It can dramaticaly speedup the load of program (try with linux factorio for example). This version also improve in …
- [**v0.3.6**](https://github.com/ptitSeb/box64/releases/tag/v0.3.6) · 6 Jun 2025
  - What's Changed · This version introduces wowbox64.dll for Hangover; the ability to use the Volatile Metadata of Windows executables for x64 wine; and some better x87/SSE/AVX handling =\> WowBox64 can be built directly from Box64 repo, and can be found in the CI artifacts also =\> it also supports a …
- [**v0.3.4**](https://github.com/ptitSeb/box64/releases/tag/v0.3.4) · 10 Mar 2025
  - What's Changed · This version is Faster and more compatible: · =\> The RV64 backend got faster and more stable, with lots of RVV 1.0 / xThreadVector support to emulate SSE/SSE2+ opcode (no AVX yet) · =\> On ARM64, Box64 now support more DRM types than before. · =\> BOX32 can run steam now. At least on …
- [**v0.3.2**](https://github.com/ptitSeb/box64/releases/tag/v0.3.2) · 6 Dec 2024
  - What's Changed · Introduced Box32 to run 32bits apps on 64bits OS · =\> Box32 is a build option for Box64, and is disabled by default · =\> Optionnal binfmt integration available for Box32 =\> Wrapped some basics libs, including graphics and sounds so a few games already works · =\> Work In Progress, …
- [**v0.3.0**](https://github.com/ptitSeb/box64/releases/tag/v0.3.0) · 9 Jul 2024
  - What's Changed · AVX and AVX2 implemented, along with BMI1, BMI2, ADX, FMA, F16C and RDANDR extension! · Introduced BOX64\_AVX env. var. to enable/disable AVX extension: =\> BOX64\_AVX=1 enable AVX, BMI1, F16C and VAES extension =\> BOX64\_AVX=2 also enable AVX2, BMI2, FMA, ADX,VPCLMULQDQ and RDRAND · …
- [**v0.2.8**](https://github.com/ptitSeb/box64/releases/tag/v0.2.8) · 21 May 2024
  - What's Changed =\> Linux Games can now load even on a 16K pagesize machine like a mac M1, and games (including Unity3D ones) can be played with no issues. =\> Hack to enable Vulkan driver on Wine/WOW64 games to allocate 32bits compatible memory, allowing dxvk on 32bits games. =\> RiSC-V can run more …
- [**v0.2.6**](https://github.com/ptitSeb/box64/releases/tag/v0.2.6) · 15 Dec 2023
  - What's Changed =\> More hadware support, more functions wrapped for an improve compatibity =\> More CPU extension, with ARM64 hardware support when possible, and improved CALLRET optimisation for an improved speed of emulation =\> Some work also to reduce the memory footprint · X64Libs: Updated …

## Pull requests and issues the research follows

- [#4632](https://github.com/ptitSeb/box64/pull/4632) pull request: **merged** 30 Oct 2026 · “\[ARM64\_DYNAREC\] Fixed YMM upper half lost with VPCLMULQDQ fallback” · cited in research/04-native-arm64-builds-vs-avx-translation.md

## Code the research quotes

The latest commit that touched each file on its branch.

- [`docs/CHANGELOG.md` on main](https://github.com/ptitSeb/box64/blob/main/docs/CHANGELOG.md): 2 Aug 2026 “Bumped version to v0.4.4” · quoted in research/02-cutting-edge-fixes-build-vs-use-roadmap.md
- [`docs/USAGE.md` on main](https://github.com/ptitSeb/box64/blob/main/docs/USAGE.md): 30 Nov 2026 “\[DYNAREC\] Removed useless weakbarrier and volatilemetadata env vars (#4802)” · quoted in research/fps/notes/gtav-translation-stack.md
