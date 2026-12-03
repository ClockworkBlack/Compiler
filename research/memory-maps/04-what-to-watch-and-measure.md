# 04 What to watch and measure

Part of [memory-maps](README.md).

## 1. After every session: read the log

1. In Banana Native F7, open the game page > **Storage** > **Share log**, and send the file to the Chromebook.
2. On the Chromebook, in the repository folder:
   ```sh
   python3 kit/f7.py maps log ~/Downloads/<the log file>
   ```
3. It prints:
   - one line saying OK, WATCH or DANGER;
   - the highest real count and the maps to spare;
   - the largest rise between two readings;
   - a table of every reading.

   It also prints how many `[page size compat]` lines it took out, and whether the arena refused blocks. The exit code is 4 on DANGER, so scripts can stop.

What the levels mean, in real maps against 65,530 (the kit uses the limit the log states if the app could read it; `--limit N` uses N, for example the number f7-maplimit measured):

| Level | Real maps | What Banana Native does at this point | What to do |
|---|---|---|---|
| OK | under 32,765 (50 %) | From 40 %: tracks writes in blocks of 64 KiB instead of pages | Nothing |
| WATCH | 32,765 to 49,147 (50–75 %) | 50 %: blocks of 256 KiB, speculative compiles held. 60 %: 1 MiB. 70 %: 4 MiB | Note which group grew (the table). If it is the first minutes, prewarm is the likely cause: set `DM_VK_PREWARM=0` under **Extra environment** |
| DANGER | 49,148 or more (75 %) | Compacts its own maps | Save and restart the game: the count starts again from about 6,000. Keep the log: it is the long-session evidence that is missing |

Banana Native's steps go by its own count, which includes the pad lines, so they come about 1 point early [inferred].

**The log lines, for reading by eye:**
- `memory maps: N of L (vm.max_map_count, P %)`: the app's count of lines, with its parts: placed memory, guest block anonymous, outside the guest block, and kgsl.
- `driver arena: B blocks live, … R refused` (F7 build): R above 0 means the arena is full, and blocks go back to malloc at about two maps each.
- `memory maps outside the guest block:` and `maps outside #n:` (DM_VK_MAPS_HIST tables, from 41 % in this log): the largest groups by name, rights and size. `[page size compat]` rows are not maps.
- `vm.max_map_count: … could not be read (open, errno 13)`: normal; the limit is assumed.
- `std::bad_alloc` or an abort right after a count near 66,000 lines: the map limit [8E].

**What the counting costs.** Reading the map list takes Banana Native 16 ms at 6,000 maps and 63–99 ms at 27,000–32,000 [F7] (the `read in … ms` part of each line). Its `vk-maps` thread appears among the busiest threads of two long frames: 54 ms of 318 ms at frame 377, and 136 ms of 383 ms at frame 1662 [F7]. The count does not cause the long frames, but it competes with them when the phone is hot [inferred].

## 2. Once: measure the limit (about 5 minutes)

Do it on a cool phone, any time, with no game running. It needs adb over wireless debugging, as for the kit's other phone commands. Pick one way to get the program.

**a. Download it** (no compiler needed):
1. On GitHub, open the repository > **Actions** > **Kit tests**, then the newest run with a green tick.
2. Under **Artifacts**, download `f7-maplimit-android-arm64`, unzip it into the repository folder, and you have the file `f7-maplimit`. GitHub keeps it for 90 days; if the run has no artifact, open **Kit tests** > **Run workflow** on the web page and wait for the green tick.

**b. Build it on the Chromebook** (ChromeOS Linux):
```sh
sudo apt install -y gcc-aarch64-linux-gnu
aarch64-linux-gnu-gcc -O2 -static -o f7-maplimit kit/tools/maplimit/maplimit.c
```

**c. Build it on the phone in Termux** (if Termux is installed):
```sh
pkg install clang
clang -O2 -o f7-maplimit maplimit.c    # after copying maplimit.c into Termux
./f7-maplimit
```

Then, from the repository folder:

```sh
python3 kit/f7.py maps limit --probe f7-maplimit
```

The kit:
- tries the sysctl first, and that is expected to be refused;
- then pushes the program to `/data/local/tmp/f7-maplimit`, runs it, and prints the limit, the kernel version and the page size.

The program stays on the phone, so `f7 doctor` reports the measured limit from then on.

**What to expect** [inferred]: `65,530 memory maps per process, measured by f7-maplimit`. If the number differs, follow [02](02-the-fold-7-limit.md) §6: update `maps-limit-fold7` in [facts.json](facts.json), `FOLD7_LIMIT` in `kit/f7kit/maps.py`, and STATE.md. Then run `f7 maps log --limit N` on old logs.

## 3. Tests that would settle the open questions

| Question | Test | What it decides |
|---|---|---|
| Does the arena hold for 30 minutes on this driver? (`maps-open-long-session`) | One 30-minute session on the F7 build from a cool start, with the log shared and read by `f7 maps log` | Whether the Fold 7 needs anything beyond the arena |
| Who owns the `/kgsl-3d0` maps? (`maps-open-kgsl-owner`) | At one spot, compare the readings before and after a scene that brings new images but no new pipelines, and the reverse (the prewarm finish). The `maps outside` tables give kgsl by size | Whether image views (descriptors) or pipelines (shader code) drive them |
| Does destroying a pipeline free its blocks? (`maps-open-destroy-frees`) | Upstream only: the replay never destroys pipelines | Whether a pipeline cache limit could also cap maps |
| Is the limit 65,530? (`maps-limit-fold7`) | f7-maplimit, section 2 | Turns the inference into a measurement |
| Does prewarm cost the maps it seems to? | One session with `DM_VK_PREWARM=0`, same route, read at the same times | Whether prewarm or the guest block is the early riser on the Fold 7 |

Each of these is a [F7] measurement once done. Record it in [facts.json](facts.json) as a new record that `supersedes` the inferred one, and in STATE.md.

## 4. What does not work without root

- `adb shell cat /proc/sys/vm/max_map_count` and `adb shell sysctl vm.max_map_count`: refused by SELinux, most likely [inferred]. `f7 doctor` tries it and says so.
- Reading the game's own `/proc/<pid>/maps` from adb: only the app itself or a debugger may. That is why the count comes from the app's log.
- Raising the limit: only `init` or root may write it.
