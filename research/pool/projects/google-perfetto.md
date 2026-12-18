# google/perfetto

<!-- Written by kit/pool (python -m sourcepool). Edits here are overwritten; change research/pool/registry/ instead. -->

[doc] GitHub · https://github.com/google/perfetto · checked monthly · followed because the research cites it 12 times

## Releases

- [**v59.1**](https://github.com/google/perfetto/releases/tag/v59.1) “Perfetto v59.1” · 27 Oct 2026 · 14 files
  - We’re excited to share Perfetto v59.1! This release brings traces that survive device reboots on Android, a much friendlier Trace Processor command line (rustc-style SQL errors, markdown output and a dedicated agent mode for AI coding tools), flamegraphs as call trees and function tables, sampled …
- [**v58.2**](https://github.com/google/perfetto/releases/tag/v58.2) “Perfetto v58.2” · 24 Aug 2026 · 14 files
  - We’re excited to share Perfetto v58.2! This release makes it possible to merge traces from different machines onto one timeline, introduces Memscope and Memory Overview for end-to-end memory investigations, lets you keep a parsed trace running and analyze it through lightweight remote clients, adds …
- [**v57.2**](https://github.com/google/perfetto/releases/tag/v57.2) “Perfetto v57.2” · 7 Jul 2026 · 13 files
  - v57.2 is a point release of Perfetto v57 which fixes an issue in Trace Processor where it failed to parse traces that embed their own proto descriptors after wire-compatible schema changes. Specifically, this addresses failures occurring after widening previous\_packet\_dropped from bool to uint32 …
- [**v57.1**](https://github.com/google/perfetto/releases/tag/v57.1) “Perfetto v57.1” · 2 Jul 2026 · 12 files
  - We're excited to share Perfetto v57.1! This release introduces an installable AI skill that teaches coding agents how to use Perfetto, a long-awaited fix for overlapping events in JSON traces (commonly affecting the PyTorch profiler), state tracks, a brand-new track type alongside slices and …
- [**v56.1**](https://github.com/google/perfetto/releases/tag/v56.1) “Perfetto v56.1” · 10 Jun 2026 · 12 files
  - v56.1 is a point release of Perfetto v56 which fixes a compile issue with the SDK which can appear on certain compilers. Note: For all other changes in Perfetto v56, please refer to the release notes for v56.0
- [**v56.0**](https://github.com/google/perfetto/releases/tag/v56.0) “Perfetto v56.0” · 3 Jun 2026 · 12 files
  - Perfetto v56.0 is out! This release adds more to the Heap Dump Explorer, a round of UI improvements, easier-to-read multi-machine traces, kernel-assisted stack sampling in traced\_perf, and a few new SDK knobs. 🔥 Heap Dump Explorer: flamegraphs & bitmaps The Heap Dump Explorer now has a built-in …
- [**v55.3**](https://github.com/google/perfetto/releases/tag/v55.3) “Perfetto v55.3” · 19 May 2026 · 12 files
  - v55.3 is a point release of Perfetto v55 which relaxes embedded proto descriptor loading to allow wire-compatible extensions re-declared under renamed packages and defaults the UI to the Heap Dump Explorer view for traces with heap graph data. It also includes the fix from v55.2 which addressed an …
- [**v55.2**](https://github.com/google/perfetto/releases/tag/v55.2) “Perfetto v55.2” · 14 May 2026 · 12 files
  - v55.2 is a point release of Perfetto v55 which fixes an issue with how the "classic" CLI interface of trace\_processor worked on Windows. This would cause breakage of the Python API on Windows. Note: For all other changes in Perfetto v55, please refer to the release notes for v55.1
- [**v55.1**](https://github.com/google/perfetto/releases/tag/v55.1) “Perfetto v55.1” · 13 May 2026 · 12 files
  - We're excited to share Perfetto v55.1! Highlights include GPU-accelerated trace rendering, a new Heap Dump Explorer, native Linux heap profiling, a redesigned trace\_processor shell, multi-GPU analysis, and a major docs refresh. Note: v55.0 was never released due to a build failure on Windows and an …
- [**v54.0**](https://github.com/google/perfetto/releases/tag/v54.0) “Perfetto v54.0” · 2 Mar 2026 · 12 files
  - v54.0 - 2026-02-27: Tracing service and probes: · Breaking change: Removed TraceConfig.no\_flush\_before\_write\_into\_file and replaced it with TraceConfig.write\_flush\_mode enum to provide more granular control over flushing behavior when streaming traces into a file. · Breaking change for traced\_relay …

## Code the research quotes

The latest commit that touched each file on its branch.

- [`CHANGELOG` on main](https://github.com/google/perfetto/blob/main/CHANGELOG): 17 Dec 2026 “tp: Flag merged classes for R8 mapping format 2.4 (#9503)” · quoted in chain-inbox/2026-12-05-expert-measurement-gaps/data.md, research/14-expert-measurement-gaps/README.md
- [`docs/concepts/config.md` on main](https://github.com/google/perfetto/blob/main/docs/concepts/config.md): 16 Nov 2026 “docs: document persist\_trace\_across\_reboots on Android (#8551)” · quoted in research/13-measurement-gaps/notes/gap-gpu-clock-readers.md
- [`docs/data-sources/battery-counters.md` on main](https://github.com/google/perfetto/blob/main/docs/data-sources/battery-counters.md): 23 Feb 2024 “docs.perfetto.dev: fix android codesearch links” · quoted in research/13-measurement-gaps/notes/gap-gpu-clock-readers.md
- [`docs/data-sources/cpu-freq.md` on main](https://github.com/google/perfetto/blob/main/docs/data-sources/cpu-freq.md): 14 Sep 2026 “docs: fix docs that no longer match the code (#7447)” · quoted in research/13-measurement-gaps/notes/gap-gpu-clock-readers.md
- [`docs/data-sources/gpu.md` on main](https://github.com/google/perfetto/blob/main/docs/data-sources/gpu.md): 17 Dec 2026 “gpu: Add standard render stage metadata (protos, TraceProcessor, docs) (#9306)” · quoted in research/13-measurement-gaps/claims-ledger.md, research/13-measurement-gaps/notes/gap-gpu-clock-readers.md, research/13-measurement-gaps/notes/verification/gap-gpu-clock-readers.verify.md
- [`docs/reference/perfetto-cli.md` on main](https://github.com/google/perfetto/blob/main/docs/reference/perfetto-cli.md): 10 Jul 2026 “perfetto: unify trace attributes across config, packets and manifest (#6651)” · quoted in research/13-measurement-gaps/notes/verification/gap-gpu-clock-readers.verify.md
- [`src/trace_processor/importers/common/tracks_common.h` on main](https://github.com/google/perfetto/blob/main/src/trace_processor/importers/common/tracks_common.h): 17 Dec 2026 “tp: Use sequence-independent GPU hardware queue IDs for render stages (#9465)” · quoted in research/13-measurement-gaps/claims-ledger.md, research/13-measurement-gaps/notes/gap-gpu-clock-readers.md, research/13-measurement-gaps/notes/verification/gap-gpu-clock-readers.verify.md
- [`src/trace_processor/importers/ftrace/ftrace_parser.cc` on main](https://github.com/google/perfetto/blob/main/src/trace_processor/importers/ftrace/ftrace_parser.cc): 3 Nov 2026 “tp: parse kernel track events that have a checked-in proto (#8404)” · quoted in research/13-measurement-gaps/notes/verification/gap-gpu-clock-readers.verify.md
- [`src/traced/probes/ftrace/predefined_tracepoints.cc` on main](https://github.com/google/perfetto/blob/main/src/traced/probes/ftrace/predefined_tracepoints.cc): 2 Jun 2026 “Add disp\_dpu\_line\_underrun ftrace (#6080)” · quoted in research/13-measurement-gaps/notes/gap-gpu-clock-readers.md
- [`src/traced/probes/sys_stats/sys_stats_data_source.cc` on main](https://github.com/google/perfetto/blob/main/src/traced/probes/sys_stats/sys_stats_data_source.cc): 1 Dec 2026 “perfetto: use FlatHashMap for SysStatsDataSource counter maps (#9029)” · quoted in research/13-measurement-gaps/notes/gap-gpu-clock-readers.md
- [`tools/record_android_trace` on main](https://github.com/google/perfetto/blob/main/tools/record_android_trace): 2 Dec 2026 “perfetto: Fill in remaining missing type annotations (#9085)” · quoted in research/13-measurement-gaps/notes/gap-gpu-clock-readers.md
- [`ui/src/plugins/dev.perfetto.Gpu/index.ts` on main](https://github.com/google/perfetto/blob/main/ui/src/plugins/dev.perfetto.Gpu/index.ts): 19 Oct 2026 “ui: Enable noUncheckedIndexedAccess in TS (#7910)” · quoted in research/13-measurement-gaps/notes/verification/gap-gpu-clock-readers.verify.md
