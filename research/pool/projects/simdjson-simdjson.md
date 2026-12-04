# simdjson/simdjson

<!-- Written by kit/pool (python -m sourcepool). Edits here are overwritten; change research/pool/registry/ instead. -->

[doc] GitHub · https://github.com/simdjson/simdjson · checked monthly · followed because the research cites it 1 time

## Releases

- [**v5.4.0**](https://github.com/simdjson/simdjson/releases/tag/v5.4.0) “Version 5.4.0” · 3 Dec 2026 · 3 files
  - What's Changed · perf: avoid redundant tail pointer reloads in stage 1 indexing on MSVC (#831) by @lemire in https://github.com/simdjson/simdjson/pull/3136 · dom: allow converting simdjson\_result lvalue to element (#1341) by @lemire in https://github.com/simdjson/simdjson/pull/3139 · from: parse …
- [**v5.3.0**](https://github.com/simdjson/simdjson/releases/tag/v5.3.0) “Version 5.3.0” · 22 Nov 2026 · 3 files
  - What's Changed · Add simdjson\_result::default\_if\_missing() for optional fields by @AceAryan in https://github.com/simdjson/simdjson/pull/3074 · ondemand: do not read a comma past an unbalanced root container by @jmestwa-coder in https://github.com/simdjson/simdjson/pull/3072 · windows: map …
- [**v5.2.0**](https://github.com/simdjson/simdjson/releases/tag/v5.2.0) “Version 5.2.0” · 15 Nov 2026 · 3 files
  - What's Changed · README: add companion libraries section by @lemire in https://github.com/simdjson/simdjson/pull/3010 · lsx, lasx: fix inverted simd8 ::any() by @mvanslobbe in https://github.com/simdjson/simdjson/pull/3011 · ondemand: user-provided default constructors by @lemire in …
- [**v5.1.1**](https://github.com/simdjson/simdjson/releases/tag/v5.1.1) “Version 5.1.1” · 1 Nov 2026 · 3 files
  - What's Changed · prettify: configurable indentation step, faster indentation (supersedes #2916) by @lemire in https://github.com/simdjson/simdjson/pull/2994 · README: add Apache Arrow to real-world usage by @lemire in https://github.com/simdjson/simdjson/pull/2993 · keep the parser's settings in …
- [**v5.1.0**](https://github.com/simdjson/simdjson/releases/tag/v5.1.0) “Version 5.1.0” · 30 Oct 2026 · 3 files
  - What's Changed · ondemand: accept exponents of more than 19 digits in get\_double by @jmestwa-coder in https://github.com/simdjson/simdjson/pull/2991 · builder: reject integers wider than 64 bits instead of truncating them by @lemire in https://github.com/simdjson/simdjson/pull/2992 Full Changelog: …
- [**v5.0.8**](https://github.com/simdjson/simdjson/releases/tag/v5.0.8) “Version 5.0.8” · 29 Oct 2026 · 3 files
  - What's Changed · bump the soversion to 35 for 5.0.8 (fixes #2989) by @lemire in https://github.com/simdjson/simdjson/pull/2990 Full Changelog: https://github.com/simdjson/simdjson/compare/v5.0.7...v5.0.8
- [**v5.0.7**](https://github.com/simdjson/simdjson/releases/tag/v5.0.7) “Version 5.0.7” · 28 Oct 2026 · 3 files
  - What's Changed · stage 1: do not drop the RS before an unclosed json\_sequence string by @jmestwa-coder in https://github.com/simdjson/simdjson/pull/2980 · ondemand: drop redundant per-type smart-pointer deserializers by @lemire in https://github.com/simdjson/simdjson/pull/2982 · do not read past a …
- [**v5.0.6**](https://github.com/simdjson/simdjson/releases/tag/v5.0.6) “Version 5.0.6” · 27 Oct 2026 · 3 files
  - What's Changed · stop On-Demand document\_stream source() at the end of an unclosed last document by @jmestwa-coder in https://github.com/simdjson/simdjson/pull/2936 · ondemand: split the JSONPath once in for\_each\_at\_path\_with\_wildcard by @lemire in https://github.com/simdjson/simdjson/pull/2937 · …
- [**v5.0.5**](https://github.com/simdjson/simdjson/releases/tag/v5.0.5) “Version 5.0.5” · 14 Oct 2026 · 3 files
  - What's Changed · Add SimdJson.Net to the bindings and ports list by @zcsizmadia in https://github.com/simdjson/simdjson/pull/2926 · escape keys when building pointer steps in parse\_wildcard\_json\_path by @jmestwa-coder in https://github.com/simdjson/simdjson/pull/2927 · Route fast\_float's raw …
- [**v5.0.4**](https://github.com/simdjson/simdjson/releases/tag/v5.0.4) “Version 5.0.4” · 12 Oct 2026 · 3 files
  - What's Changed · Preserve null values in fractured JSON table formatting by @aikhanjum in https://github.com/simdjson/simdjson/pull/2915 · Mark key\_selector describe() helpers inline (fix multiple-definition link error) by @lemire in https://github.com/simdjson/simdjson/pull/2918 · key\_selector: …

## Pull requests and issues the research follows

- [#2683](https://github.com/simdjson/simdjson/issues/2683) issue: **open** 28 Jul 2026 · “Support for Arm Scalable Vector Extension (SVE/SVE2)” · cited in research/04-native-arm64-builds-vs-avx-translation.md
