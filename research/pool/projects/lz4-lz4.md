# lz4/lz4

<!-- Written by kit/pool (python -m sourcepool). Edits here are overwritten; change research/pool/registry/ instead. -->

[doc] GitHub · https://github.com/lz4/lz4 · checked monthly · followed because the research cites it 1 time

## Releases

- [**v1.11.1**](https://github.com/lz4/lz4/releases/tag/v1.11.1) “LZ4 v1.11.1 - Point fix” · 10 Nov 2026 · 4 files
  - LZ4 v1.11.1 is a point release, whose main purpose is to fix LZ4\_resetStreamHC(), an obsolete symbol, on dirty memory. While reset functions are expected to reset valid states, LZ4\_resetStreamHC() has been working fine on dirty memory, which made it possible to employ it as an initializer instead. …
- [**v1.11.0**](https://github.com/lz4/lz4/releases/tag/v1.11.0) “LZ4 v1.11.0” · 4 Nov 2026 · 4 files
  - LZ4 v1.11.0 is a major update that integrates 850+ commits since v1.10.0. Its headline feature is multithreaded compression, which is now directly integrated into the liblz4 library. This version is also substantially faster on small data, especially when using dictionaries, and includes a large …
- [**v1.10.0**](https://github.com/lz4/lz4/releases/tag/v1.10.0) “LZ4 v1.10.0 - Multicores edition” · 22 Jul 2024 · 4 files
  - LZ4 v1.10.0 introduces major updates, integrating 600+ commits that significantly enhance its capabilities. This version brings multithreading support to the forefront, harnessing modern multi-core processors to accelerate both compression and decompression processing. It's a good upgrade for users …
- [**v1.9.4**](https://github.com/lz4/lz4/releases/tag/v1.9.4) “LZ4 v1.9.4” · 15 Aug 2022 · 4 files
  - LZ4 v1.9.4 is a maintenance release, featuring a substantial amount (~350 commits) of minor fixes and improvements, making it a recommended upgrade. The stable portion of liblz4 API is unmodified, making this release a drop-in replacement for existing features. Improved decompression speed …
- [**v1.9.3**](https://github.com/lz4/lz4/releases/tag/v1.9.3) “LZ4 v1.9.3” · 16 Nov 2020 · 2 files
  - LZ4 v1.9.3 is a maintenance release, offering more than 200+ commits to fix multiple corner cases and build scenarios. Update is recommended. Existing liblz4 API is not modified, so it should be a drop-in replacement. Faster Windows binaries On the build side, multiple rounds of improvements, …
- [**v1.9.2**](https://github.com/lz4/lz4/releases/tag/v1.9.2) “LZ4 v1.9.2” · 20 Aug 2019 · 2 files
  - This is primarily a bugfix release, driven by the bugs found and fixed since LZ4 recent integration into Google's oss-fuzz, initiated by @cmeister2 . The new capability was put to good use by @terrelln, dramatically expanding the number of scenarios covered by the profile-guided fuzzer. These …
- [**v1.9.1**](https://github.com/lz4/lz4/releases/tag/v1.9.1) “LZ4 v1.9.1” · 23 Apr 2019 · 2 files
  - This is a point release, which main objective is to fix a read out-of-bound issue reported in the decoder of v1.9.0. Upgrade from this version is recommended. A few other improvements were also merged during this time frame (listed below). A visible user-facing one is the introduction of a new …
- [**v1.9.0**](https://github.com/lz4/lz4/releases/tag/v1.9.0) “LZ4 v1.9.0” · 16 Apr 2019 · pre-release · 2 files
  - Warning : this version has a known bug in the decompression function which makes it read a few bytes beyond input limit. Upgrade to v1.9.1 is recommended. LZ4 v1.9.0 is a performance focused release, also offering minor API updates. Decompression speed improvements Dave Watson (@djwatson) managed …
- [**v1.8.3**](https://github.com/lz4/lz4/releases/tag/v1.8.3) “LZ4 v1.8.3 - maintenance quickfix” · 11 Sep 2018 · 2 files
  - This is maintenance release, mainly triggered by issue #560. #560 is a data corruption that can only occur in v1.8.2, at level 9 (only), for some "large enough" data blocks (\> 64 KB), featuring a fairly specific data pattern, improbable enough that multiple cpu running various fuzzers non-stop …
- [**v1.8.2**](https://github.com/lz4/lz4/releases/tag/v1.8.2) “LZ4 v1.8.2 - faster small data” · 7 May 2018 · 2 files
  - LZ4 v1.8.2 is a performance focused release, featuring important improvements for small inputs, especially when coupled with dictionary compression. General speed improvements LZ4 decompression speed has always been a strong point. In v1.8.2, this gets even better, as it improves decompression …

## Code the research quotes

The latest commit that touched each file on its branch.

- [`README.md` on dev](https://github.com/lz4/lz4/blob/dev/README.md): 29 Nov 2026 “README: move Packaging status under Installation and collapse Repology badge” · quoted in research/12-fold7-heat-fix/evidence/W11-hidden-heat-sources-and-cooling-down.md, research/12-fold7-heat-fix/sources.md
