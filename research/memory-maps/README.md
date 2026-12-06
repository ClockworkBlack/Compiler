# Memory maps: what fills them, and the Fold 7's limit

Research compiled on 3 December 2026 for the owner's Galaxy Z Fold 7 (SM-F966U1, 16 GB, Android 16, Qualcomm driver 512.800.39). It explains the memory-map crash in Banana Native: why Qualcomm's driver fills the maps (the "about 2.6 per pipeline" figure), and what this phone's limit is. The facts are also in [facts.json](facts.json), one record per fact, each tied to its source.

## The answer

**The limit.** One process on the phone may hold **65,530 memory maps**, almost certainly [inferred]. That is Linux's built-in default [doc]. Android lets only its own startup process change it, stock Android does not change it [doc], and Galaxy S25 and Odin 3 crashes on the same chip fit 65,530 [8E]. **Nobody has read it on this phone yet**: Android refuses the read to apps (the Fold 7's log shows the refusal, errno 13 [F7]) and almost certainly to `adb shell` too [inferred]. A new kit tool, **f7-maplimit**, measures it without root in about a second ([04](04-what-to-watch-and-measure.md), step 2).

**Banana Native's count reads high.** It counts the lines of its map list, and on this phone at least **631 of those lines are not maps**. They are `[page size compat]` lines, which Android prints for libraries built for 16 KB pages [F7], [doc]. So "of 65530" in the log is about 1 point too high, and the crash would come near **66,160 lines** in the log, not 65,530 [inferred]. That matches where the published crashes happened, at 65,560 to 66,276 lines [8E].

**Why the driver fills them.**
- Qualcomm's driver keeps CPU-side blocks for every pipeline it builds: about **2.6 blocks of 64 KiB or more per pipeline**, measured on an AYN Odin 3, which has the same chip and a newer driver [8E].
- Android's memory allocator gives every block over 64 KiB its own map, with a guard page on each side, so each block costs about **two maps** [doc]. That makes about **5 maps per pipeline**.
- Banana Native never destroys a pipeline during a session, so the count only grows [report].
- On top of that, every piece of GPU memory the driver maps for the CPU is its own map. Those maps can never merge with their neighbours, because each piece is backed by its own hidden file [doc].

**On this phone the driver is no longer the biggest part.** The F7 build carries the fix, the driver arena (upstream PR #776). It serves the driver's 64 KiB to 1 MiB blocks from one map. In the logged session it held 2,236 blocks, about 4,500 maps saved, and it refused none [F7].
- What is left at 95 s, 31,694 lines (31,063 real maps, **47 %**):
  - **Banana Native's own guest memory, 18,271 (58 %)**;
  - 4,044 dma-buf maps (every guest memory allocation is mapped twice);
  - 3,613 driver GPU maps (`/kgsl-3d0`);
  - 1,771 maps of files and libraries;
  - smaller groups ([03](03-the-fold-7-map-budget.md)) [F7].
- On this driver the arena held **0.63 to 0.68 blocks per pipeline**, not 2.6, while pipelines were being made. It rose to 1.19 when an area loaded and hundreds of images arrived [F7]. So here the blocks follow images and views as well as pipelines.

**What it means for play.**
- Keep the F7 build and leave the arena on.
- The game restarts its count each time it starts, so a long session is the only real risk.
- The logged session had about 34,000 maps to spare. The largest rise between two log readings was 8,955 [F7], so about three more rises like it would fit [inferred].
- The owner's official v0.3.54 session, without the arena, reached 40,705 lines (62 %) [F7].
- Nobody has logged a 30-minute session with the arena on this driver: that is the open test.

## What to do

1. **After a session:** share the log (the game page > Storage > Share log) and run `python3 kit/f7.py maps log <file>`. It takes out the lines that are not maps and gives OK, WATCH (over half) or DANGER (over three quarters).
2. **Once:** measure the limit with `python3 kit/f7.py maps limit --probe f7-maplimit` ([kit/tools/maplimit](../../kit/tools/maplimit/README.md)). If it says anything but 65,530, update [facts.json](facts.json) `maps-limit-fold7` and [STATE.md](../STATE.md).
3. **If a log shows WATCH in the first minutes:** prewarm is the likely cause. Set `DM_VK_PREWARM=0` under **Extra environment** ([FPS 06](../fps/06-memory-and-platform-stability.md) §3.5).

## Files

| File | What it holds |
|---|---|
| [01 Why the maps fill](01-why-the-maps-fill.md) | What a memory map is, when the kernel merges two maps, the driver's host blocks and the 2.6 figure, Android's allocator and its guard pages, the arena, the GPU and dma-buf maps, Banana Native's guest memory |
| [02 The Fold 7's limit](02-the-fold-7-limit.md) | Where 65,530 comes from, who may change it on Android, why nobody can read it, the lines that are not maps, how the kernel refuses a map, and how f7-maplimit measures the limit |
| [03 The Fold 7's map budget](03-the-fold-7-map-budget.md) | Every reading of the 1 December session, what each group of maps is, the rates per pipeline and per image view, the other devices' figures, and a forecast with its limits |
| [04 What to watch and measure](04-what-to-watch-and-measure.md) | The log lines, the levels and what to do at each, the steps to measure the limit, and the tests that would settle the open questions |
| [facts.json](facts.json) | Every fact as one record: value, label, status, source, the facts it rests on, the older statements it replaces, and the kit code that uses it |
| [sources.md](sources.md) | Every source, with the passage that matters quoted |

## How this folder fits the repository

- **The chain.** Each record in [facts.json](facts.json) names its source (a line of a log in this repository, a source file, a document) and the facts it rests on (`rests_on`). Inferences can be checked link by link down to measurements and source code.
  - `supersedes` lists the older statements a fact replaces.
  - `used_by` lists the kit code that carries the fact.
  - Records may also rest on the claims ledger ([FPS 08](../fps/08-claims-ledger.md)), as `ledger:<claim id>`.
  - `kit/tests/test_maps.py` checks the chain: every link resolves, nothing rests on itself, the labels are the repository's, and the kit's constants equal the facts.
- **The kit.**
  - [`kit/f7kit/maps.py`](../../kit/f7kit/maps.py) carries the numbers.
  - `f7 maps log` and `f7 maps limit` use them.
  - `f7 doctor` now reports a refused read as expected instead of printing the error.
  - [`kit/tools/maplimit`](../../kit/tools/maplimit/README.md) is the probe.
- **The state.** [STATE.md](../STATE.md) carries the summary. FPS 06's statements that this folder corrects are listed in STATE.md's *Stale statements fixed on 3 December 2026* and in the corrections log in the root [README](../../README.md).

Labels: **[F7]** the owner's Fold 7, from its own logs · **[F7-other]** another Galaxy Z Fold 7, named in the text · **[8E]** another Snapdragon 8 Elite / Adreno 830 device, not a Fold 7 · **[other]** other hardware (including this repository's Linux test machine) · **[doc]** source code or documentation · **[vendor]** a maker's statement · **[report]** someone's write-up · **[inferred]** follows from the labelled facts it rests on · **[lead]** unverified.
