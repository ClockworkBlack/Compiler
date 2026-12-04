# f7-maplimit

Measures how many memory maps one process may hold on the phone (`vm.max_map_count`), without root. Android refuses to show the setting to apps and, almost certainly, to `adb shell`, so this program finds the limit by reaching it in its own process. It frees everything when it is done. No other app is affected.

Why it matters, and what the number means: [research/memory-maps/02](../../../research/memory-maps/02-the-fold-7-limit.md).

## Get it

- **Download:** on GitHub, open **Actions** > **Kit tests**, then the newest green run. Under **Artifacts**, download `f7-maplimit-android-arm64`, built with the Android NDK for arm64. GitHub keeps it for 90 days; if a run has none, open **Kit tests** > **Run workflow** on the web page and wait for it to finish.
- **Build on the Chromebook** (ChromeOS Linux, Debian): a static arm64 program, which runs from `adb shell`:
  ```sh
  sudo apt install -y gcc-aarch64-linux-gnu
  aarch64-linux-gnu-gcc -O2 -static -o f7-maplimit kit/tools/maplimit/maplimit.c
  ```
- **Build in Termux on the phone:** `pkg install clang`, then `clang -O2 -o f7-maplimit maplimit.c`.

## Run it

From the repository folder, with the phone on wireless debugging:

```sh
python3 kit/f7.py maps limit --probe f7-maplimit
```

That pushes it to `/data/local/tmp/f7-maplimit`, runs it, and prints the limit. Later runs, and `f7 doctor`, use the copy on the phone. By hand:

```sh
adb push f7-maplimit /data/local/tmp/
adb shell chmod 755 /data/local/tmp/f7-maplimit
adb shell /data/local/tmp/f7-maplimit
```

## What it prints

```
f7-maplimit 1
kernel=…                  the kernel version
page_size=4096
sysctl=unreadable errno=13 (Permission denied)    or the value, where it may be read
baseline_lines=… pad_lines=… gate_lines=… baseline_maps=…
splits=… stopped=ENOMEM
maps_at_stop=65530 lines_at_stop=… pad_lines=… gate_lines=…
mmap_after_refusal=1 peak_maps=65531
limit=65530
In words: …
```

- `limit` is the answer. `limit=at_least_N` means it stopped at its `--max` cap (default 4,194,304) before the kernel refused.
- `pad_lines` counts the `[page size compat]` lines in its own map list. Android prints them for libraries laid out for 16 KB pages, but they are not maps. `gate_lines` counts `[vsyscall]`, which x86-64 PCs print.
- `mmap_after_refusal=1`: Linux refuses a split at the limit but a new map only above it, so one more new map fits. A different number means the kernel counts differently.

## How it works

1. It reserves one range with no access, two pages for every map it may add.
2. It gives pages 1, 3, 5 and so on read access, one at a time. Each step splits the range, two maps more.
3. When the kernel refuses (`ENOMEM`), it counts its maps in `/proc/self/maps`, without the lines that are not maps, from a buffer it already holds, so counting needs no new map.
4. It maps a few single pages two apart in a free spot (`MAP_FIXED_NOREPLACE`), so none can merge, until that is refused too.
5. It frees everything and prints.

## How it was checked

On this repository's Linux test machine (Linux 6.18, x86-64), it found:
- 65,530 with the limit at 65,530;
- 70,001 after the limit was set to 70,001 (then put back);
- one more new map after the refusal, both times;
- the same answer in 40 runs out of 40;
- 0.2 s per run.

On GitHub's runner (Linux 7.0, x86-64, the *Kit tests* workflow, 3 December): 65,530 and 70,001 again, and one more new map after the refusal both times. The same job built the Android program with NDK r30: a 64-bit ARM program for Android 10 and later, which runs from `adb shell`.

An earlier version set its free spot aside before the large reservation, which the kernel could then place over it. It missed the extra-map check in 4 runs of 60. The spot is now chosen after the reservation.

Raw output: [the test machine](../../../research/memory-maps/results/2026-12-03-maplimit-linux-test-machine.txt) and [GitHub's runner](../../../research/memory-maps/results/2026-12-03-maplimit-github-runner.txt).

The *Kit tests* workflow does the same on GitHub's runner at two settings, then builds the Android program with the NDK. `kit/tests/test_maps.py` builds it with the local C compiler, where there is one, and checks a short run. It has not run on the Fold 7 yet.
