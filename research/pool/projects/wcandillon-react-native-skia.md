# wcandillon/react-native-skia

<!-- Written by kit/pool (python -m sourcepool). Edits here are overwritten; change research/pool/registry/ instead. -->

[doc] GitHub · https://github.com/wcandillon/react-native-skia · checked monthly · followed because the research cites it 1 time

## Releases

- [**v3.14.0**](https://github.com/wcandillon/react-native-skia/releases/tag/v3.14.0) · 3 Dec 2026 · 1 file
  - 3.14.0 (2026-12-03) Bug Fixes · 🌐: build the React reconciler on the first render, not at import (#4546) (834a33f) · 🎨: reject an invalid update of a prop that may be unset (#4569) (bde4bf8) · 🐛: anti-alias Group clips on native, as the JS recorder does (#4548) (422bcd9) · 🐛: draw every glyph of a …
- [**skia-wasm-m158b**](https://github.com/wcandillon/react-native-skia/releases/tag/skia-wasm-m158b) “Skia wasm m158b” · 1 Dec 2026 · pre-release · 1 file
  - Skia Graphite for the browser's WebGPU, built with Emscripten 4.0.7: static wasm archives, the Skia headers, the emdawnwebgpu package and metadata.json. Consumed by https://github.com/wcandillon/skia-wasm. Re-spin of m158 with setjmp/longjmp as wasm exceptions (-sSUPPORT\_LONGJMP=wasm, #4567), so …
- [**skia-wasm-m158a**](https://github.com/wcandillon/react-native-skia/releases/tag/skia-wasm-m158a) “Skia wasm m158a” · 1 Dec 2026 · pre-release · 1 file
  - Skia Graphite for the browser's WebGPU, built with Emscripten 4.0.7: static wasm archives, the Skia headers, the emdawnwebgpu package and metadata.json. Consumed by https://github.com/wcandillon/skia-wasm. Re-spin of m158 with graphite-wasm-storage-buffers-immediates.patch: storage buffers and …
- [**v2.15.7**](https://github.com/wcandillon/react-native-skia/releases/tag/v2.15.7) · 26 Nov 2026 · 1 file
  - 2.15.7 (2026-11-26) Bug Fixes · 🌐: throw SkiaSurfaceUnavailableError when the web has no drawing surface (#4545) (cd8e9ce)
- [**v2.15.6**](https://github.com/wcandillon/react-native-skia/releases/tag/v2.15.6) · 26 Nov 2026 · 1 file
  - 2.15.6 (2026-11-26) Bug Fixes · 🌐: keep the surfaces of more view sizes on the shared WebGL context (2.x backport of #4523) (#4524) (12c5f24) · 🔤: accept a TypefaceFontProvider wherever a FontMgr is expected (2.x backport of #4541) (#4542) (0583a3d) · 🤖: reset Ganesh's texture binding after …
- [**v3.13.1**](https://github.com/wcandillon/react-native-skia/releases/tag/v3.13.1) · 25 Nov 2026 · 1 file
  - 3.13.1 (2026-11-25) Bug Fixes · 🍏: don't name build stamps .signature (ITMS-91063) (#4540) (13bdf30), closes #4539
- [**v3.13.0**](https://github.com/wcandillon/react-native-skia/releases/tag/v3.13.0) · 25 Nov 2026 · 1 file
  - 3.13.0 (2026-11-25) Bug Fixes · 🐛: log lost surface recordings and keep outputImage without a snapshot (#4531) (af44efc) Features · 🎞️: add Surface.flushAsync() (#4532) (6788bd6) · 🗿: one recorder per offscreen surface, add Skia.purgeGpuResources() (#4520) (1fad470)
- [**v3.12.0**](https://github.com/wcandillon/react-native-skia/releases/tag/v3.12.0) · 24 Nov 2026 · 1 file
  - 3.12.0 (2026-11-24) Features · 🍏: download Apple binaries from GitHub releases (CocoaPods/SPM) (#4521) (3cf0cde)
- [**v3.11.1**](https://github.com/wcandillon/react-native-skia/releases/tag/v3.11.1) · 24 Nov 2026 · 1 file
  - 3.11.1 (2026-11-24) Bug Fixes · 🌐: keep the surfaces of more view sizes on the shared WebGL context (#4523) (53ccb3a) · 🌐: keep the web SkiaViewApi setup in tree-shaken bundles (#4490) (2841a03) · 🎬: expose Skottie setOpacity and setTransform on native (#4506) (355eefa) · 🔤: expose SkFont …
- [**binaries-158.1.0**](https://github.com/wcandillon/react-native-skia/releases/tag/binaries-158.1.0) “Binaries 158.1.0” · 24 Nov 2026 · pre-release · 23 files
  - Prebuilt Skia Graphite (m158a) and Dawn binaries. Android libraries are grouped by ABI; Apple static libraries are grouped by SDK. Compatible npm packages are published alongside these archives. checksums.json holds the sha256 of every asset.

## Pull requests and issues the research follows

- [#4148](https://github.com/wcandillon/react-native-skia/issues/4148) issue: **closed** 16 Oct 2026 · “\[Android/Graphite\] Adreno 830 crashes in vkCreateFramebuffer; disabling MSAARenderToSingleSampled avoids the crash” · cited in research/adreno-830/notes/stock-driver.md, research/adreno-830/notes/verification/stock-driver.verify.md
