# 8 Dec: Gemini's Adreno 830 methodology report, checked

A Gemini research run ([report 15](../../research/15-gemini-adreno830-methodology/README.md)) on how to scale GPU times by clock, how to compare Turnip with Qualcomm's driver and how to judge the "+35 %" figure, checked claim by claim at its sources on 8 Dec 2026 and staged in the chain's form. Staged, not in the chain.

**Result first.**
- **The method is sound and its arithmetic checks.** Every ratio, collinearity figure, exact rank cut-off and sampled sample size reproduces ([check_math.py](check_math.py)). Use its plan: the run as the unit, log frame-time ratios with exact intervals, AB/BA blocks, a cool start before every run (GC1).
- **Its numbers about this phone are not measurements.** The 1,200 MHz band (0.422–0.544 of the 443 MHz time) comes from two assumed mixes of compute, memory and fixed time. Its table of GPU steps and memory votes is mainline Linux's: on Samsung's kernel 967 MHz does not get the top memory vote, and the vote moves within each step. Only 1,050–1,200 MHz and 160–222 MHz share a fixed vote (GD2, GL1).
- **The phone's own pair fits its model only at the low end.** At the porch, 76.0 ms at about 734 MHz and 48.6 ms at 1,200 MHz give 0.639, against report 15's 0.665–0.748 for 734 MHz (GL3).
- **Its two audits of our figures miss.** The +35 % is GameNative Wine's Win32 semaphore patch, not DXVK's binary-semaphore pool (GL6). The Odin 3 Turnip gap is GPU time, which shader compiles do not inflate (GL5).
- **Three things it found hold, with corrections:**
  - Mesa's shader cache is off by default on Android, but GameNative already turns it on (GD7).
  - Android 16 requires Perfetto's GPU frequency and render-stage traces only of phones that declare the GPU profiler (GD19).
  - Turnip's timestamps run at a fixed 19.2 MHz (GD4).
- **Of its 62 claims:** 28 confirmed or recomputed, 19 partly right, 8 corrected and 7 unreachable or not found ([ledger](claims-ledger.md)). It is reliable on the code it quotes and unreliable on dates and on the papers it summarises.

## Files

| File | Holds |
|---|---|
| [claims-ledger.md](claims-ledger.md) | All 62 claims of report 15, each with the source as read, a verdict and the link |
| [data.md](data.md) | GD1–GD26: the facts that survived, as their sources say them |
| [logic-and-conclusions.md](logic-and-conclusions.md) | GL1–GL13, GC1–GC5, and what each changes when folded in |
| [open.md](open.md) | GO1–GO5, each with what we expect |
| [check_math.py](check_math.py) | Recomputes every number of report 15 that follows from arithmetic, and the phone's pair (GL3). Run from the repository root; needs numpy and scipy |
| [derived.txt](derived.txt) | Its output |

## How it was checked

- Six passes on 8 Dec: four by area (kernel and KGSL; Mesa and Turnip; DXVK, Wine and community logs; heat, Android and papers), then two more once the session's network allowed arXiv, the Android CDD, LWN, Mesa's and Wine's GitLab, zeux.io, Chips and Cheese, Igalia, Chris Banes's blog and Qualcomm's docs.
- Mesa's code (`disk_cache_os.c`, `os_misc.c`, `tu_autotune.cc`, `tu_device.cc`, `freedreno_devices.py`) and the Linux device tree were read on Mesa main and Linux master as of 8 Dec.
- Still unread: PhoneArena (Cloudflare), Reddit, Arm's developer pages, the IEEE TMC page and the PMC copy of Fay and Malinovsky refused automated reads, and lore.kernel.org refused the patch search. Rows that rest on a search excerpt say so in the ledger.

## Where this overrules report 15

- **The plateau table:** report 15's {967, 1,050, 1,100, 1,200} plateau is mainline's; on Samsung's kernel 967 MHz votes 4,224 MHz DDR by default, and the bus governor can move each vote (GD2, GL1).
- **The property name:** `mesa.shader.cache.disable` without a prefix is read only below Android 13; use `debug.mesa.shader.cache.disable` (GD7).
- **The CDD:** the GPU frequency and render-stage traces are conditional on `graphics.gpu.profiler.support`, not mandatory on every 64-bit handheld (GD19).
- **The "+35 %":** a Win32 semaphore patch (PR #142), so the BinSem audit does not apply (GL6).
- **vkd3d-proton #2918:** an NVIDIA driver bug, not evidence that swapping drivers wipes caches (GD11).
- **Dates and devices:**
  - The S24 Ultra's 231 MHz floor is in arXiv:2603.23640 v1 only; v2 withdraws it (GD22).
  - The 378 → 1,422 fps is an Adreno 750 (GD8).
  - droidplay-core #457 is an Adreno 735 (GD14).
  - one_gpu_gates.py's fix is of 12 Nov, not 7 Dec (GD10).
  - Further corrections are in GD26 and the ledger.

## Checks

`python3 kit/f7.py chain audit` (the inbox audit) and `chain index --write`, 8 Dec.
