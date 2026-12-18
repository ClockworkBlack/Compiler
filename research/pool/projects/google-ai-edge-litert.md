# google-ai-edge/LiteRT

<!-- Written by kit/pool (python -m sourcepool). Edits here are overwritten; change research/pool/registry/ instead. -->

[doc] GitHub · https://github.com/google-ai-edge/LiteRT · checked monthly · followed because the research cites it 2 times

## Releases

- [**v2.5.0**](https://github.com/google-ai-edge/LiteRT/releases/tag/v2.5.0) · 17 Dec 2026 · 6 files
  - LiteRT Release Notes: Version 2.5.0 Release and packing · Desktop package: ai-edge-litert-sdk-nvidia and qwen4 support: Introducing ai-edge-litert-sdk-nvidia, the vendor SDK package for LiteRT's new NVIDIA TensorRT-RTX backend, which runs LLMs on NVIDIA RTX GPUs (RTX 30 series or newer). The …
- [**v2.4.2**](https://github.com/google-ai-edge/LiteRT/releases/tag/v2.4.2) · 11 Dec 2026
  - LiteRT Release Notes: Version 2.4.2 LiteRT Runtime Bug Fixes · Google Play services compatibility: Fixed compatibility issues with Google Play services runtimes. We recommend LiteRT in Google Play services clients using 2.4.0 or 2.4.1 upgrade to 2.4.2. · ProGuard/R8 keep rules: Added consumer keep …
- [**litert-quantizer-v0.12.0**](https://github.com/google-ai-edge/LiteRT/releases/tag/litert-quantizer-v0.12.0) “LiteRT Quantizer 0.12.0” · 4 Dec 2026
  - LiteRT Quantizer Release Notes: Version 0.12.0 · Old Revision: v0.10.0 of ai-edge-quantizer (Commit 7e6af26) · New Revision: v0.12.0 of litert-quantizer (Commit affc364 on release/2.4.0) · Repository: google-ai-edge/LiteRT, folder litert\_quantizer/ AI Edge Quantizer is now LiteRT Quantizer · New …
- [**v2.4.1**](https://github.com/google-ai-edge/LiteRT/releases/tag/v2.4.1) · 28 Nov 2026 · 6 files
  - LiteRT Release Notes: Version 2.4.1 LiteRT Runtime Bug Fixes · Fixed NaN output corruption in ML Drift's odml.fused\_sdpa\_cache\_update by zeroing out the past-attention term when the KV cache is empty on the first prefill chunk · Prevented Adreno 8xx OpenCL GPU watchdog timeouts on compute-heavy …
- [**v2.4.0**](https://github.com/google-ai-edge/LiteRT/releases/tag/v2.4.0) · 23 Nov 2026 · 6 files
  - LiteRT Release Notes: Version 2.4.0 LiteRT Runtime Performance and Memory · Mixture of Experts (MoE) on GPU and CPU: LiteRT now runs MoE models like Gemma 4 26B-A4B by executing only the active experts for each token. Sharing weights between prefill and decode and caching them on disk cuts repeat …
- [**v2.3.2**](https://github.com/google-ai-edge/LiteRT/releases/tag/v2.3.2) · 26 Oct 2026
  - LiteRT Release Notes: Version 2.3.2 · Minor bug fixes and stability enhancements.
- [**v2.3.0**](https://github.com/google-ai-edge/LiteRT/releases/tag/v2.3.0) · 7 Oct 2026 · 6 files
  - LiteRT Release Notes: Version 2.3.0 Summary The LiteRT 2.3.0 release represents a leap in on-device AI efficiency, particularly for Large Language Models (LLMs) and cross-platform GPU/NPU utilization. API and Platform updates · Swift Package for iOS & macOS - New type-safe Swift APIs to run LiteRT …
- [**v2.2.0**](https://github.com/google-ai-edge/LiteRT/releases/tag/v2.2.0) · 13 Aug 2026 · 3 files
  - LiteRT Release Notes: Version 2.2.0 Executive Summary & Scope API and Platform updates: · Rust Integration - Published google-ai-edge-litert crate on crates.io enabling C++ SDK capabilities in Rust · ABI Compatibility - Added ABI version tracking to key modules (libLiteRT.so, GPU accelerator, …
- [**v2.1.6**](https://github.com/google-ai-edge/LiteRT/releases/tag/v2.1.6) · 2 Jul 2026 · 3 files
  - Release 2.1.6 Major Features and Improvements · CC APIs now can be used without linking Abseil · Released ARMv7 prebuilts · Expanded Accelerator Test Suite (ATS) single op coverage to 43 ops across f16 and f32 data types. Bug Fixes and Other Changes · Improved built-in kernels to support high …
- [**v2.1.5**](https://github.com/google-ai-edge/LiteRT/releases/tag/v2.1.5) · 18 May 2026 · 3 files
  - Release 2.1.5 Major Features and Improvements · Python 3.14 Support: Added PyPI wheels for Python 3.14 · Make LiteRT C++ APIs header only · Support LiteRT environment and option APIs directly from Python · Removed libLiteRt.so dependency from GPU Accelerator and Dispatch API shared libraries. They …

## Pull requests and issues the research follows

- [#10192](https://github.com/google-ai-edge/LiteRT/issues/10192) issue: **closed** 15 Nov 2026 · “GPU accelerator (OpenCL / ML Drift) returns non-deterministic results for a single CONV\_2D on Adreno 830” · cited in research/12-fold7-heat-fix/evidence/W12-firmware-and-driver-state-of-the-sm-f966u1.md, research/12-fold7-heat-fix/sources.md, research/adreno-830/notes/stock-driver.md
