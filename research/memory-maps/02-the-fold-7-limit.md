# 02 The Fold 7's limit

Part of [memory-maps](README.md). Fact ids in brackets point into [facts.json](facts.json).

## The answer

**65,530 memory maps per process** [inferred] (`maps-limit-fold7`). Four facts carry it:

- It is the kernel's default [doc].
- On Android only the system's own startup process (`init`) may change it, and stock Android's startup scripts do not [doc].
- Every published crash on Snapdragon 8 Elite phones, Samsung's Galaxy S25 among them, fits 65,530 once the lines that are not maps are taken out (section 4) [8E], [inferred].
- Nothing on the Fold 7 says otherwise [F7].

What would make it wrong: Samsung's own startup scripts setting another value. Their system image is Samsung's to change, and nobody has looked.

**It has not been read on this phone.** f7-maplimit reads it in about a second, with no root (section 6). Until then every "of 65530" in a log is the app's assumption, not a reading.

## 1. Where 65,530 comes from

Linux defines the default as 65,535 minus 5 (`include/linux/mm.h`, the same in Android's 6.6 kernel) [doc] (`maps-limit-kernel-default`, `maps-limit-why`):

> When a program's coredump is generated as ELF format, a section is created per a vma. In ELF, the number of sections is represented in unsigned short. This means the number of sections should be smaller than 65535 at coredump. … We use "5" as safe margin, here.
>
> ELF extended numbering allows more than 65535 sections, so 16-bit bound is not a hard limit any more.

So the number is a leftover from the crash-dump file format, not a memory or speed limit. Each map costs the kernel a little memory, a few hundred bytes [inferred]. Some desktop Linux distributions raise the limit for games [lead]. Android has not.

## 2. Who may change it on Android

- The file `/proc/sys/vm/max_map_count` carries its own SELinux type, `proc_max_map_count` (`genfs_contexts`). AOSP's policy lets `init` write it (`private/init.te`) [doc] (`maps-limit-who-may-set`).
- The vendor's startup process (`vendor_init`) may write only a few `/proc/sys/vm` files, such as `page-cluster`, and this one is not among them (`private/vendor_init.te`) [doc]. Qualcomm's and Samsung's vendor scripts therefore cannot raise it.
- AOSP's own `init.rc` writes other `vm` settings (`mmap_min_addr`, `overcommit_memory`, `min_free_order_shift`, `watermark_boost_factor`) and not this one [doc] (`maps-limit-aosp-not-set`).
- Samsung builds its own system image and could add a line there. Nothing published shows that it does [inferred]. The S25 crashes fit the default (section 4).

## 3. Why nobody can read it

The file is readable by everyone as far as plain Unix permissions go. SELinux is what refuses:

- **Apps.** No app domain may read `proc_max_map_count`. Banana Native's attempt on the Fold 7 failed [F7] (`maps-sysctl-app-denied`), log line 105:
  > vm.max_map_count: /proc/sys/vm/max_map_count could not be read (open, errno 13): 65530, the kernel's default, assumed

  The same refusal is recorded on an Honor and a Xiaomi phone ([FPS 08](../fps/08-claims-ledger.md) claim `memory-stability-11`) [other].
- **adb shell.** AOSP's `shell` domain is given read access to 15 named `/proc` types: `proc_asound`, `proc_cgroups`, `proc_filesystems`, `proc_interrupts`, `proc_loadavg`, `proc_meminfo`, `proc_modules`, `proc_pid_max`, `proc_slabinfo`, `proc_stat`, `proc_timer`, `proc_uptime`, `proc_version`, `proc_vmstat`, `proc_zoneinfo` (`private/shell.te`) [doc]. `proc_max_map_count` is not among them, and none of the other rules read for this folder grants it. So `adb shell cat /proc/sys/vm/max_map_count` is expected to print "Permission denied" on the Fold 7 [inferred] (`maps-sysctl-adb-expected-denied`). The owner's first `f7 doctor` reading (2 Dec) found it not readable [F7] (STATE.md, "Read by `f7 doctor`"; the raw output, with the exact error, was not shared); the doctor now reports a refusal as expected instead of printing the error as if it were the number (corrected 5 Dec 2026: this said the read had not been tried).
- **An app's own map list** (`/proc/<pid>/maps`) can be read only by the app itself, or by a debugger. That is why Banana Native counts its maps itself and logs the count.

## 4. Lines that are not maps

The Fold 7's kernel uses pages of 4 KiB: the log tracks dirty pages "by pages of 4 KiB" [F7]. Libraries built for newer Android are laid out to work with 16 KiB pages too [inferred]. Their segments are spaced 16 KiB apart, and on a 4 KiB kernel the gaps are padding.

Android's kernels (the common kernel's `mm/pgsize_migration.c`) record that padding in the map's flags. `/proc/<pid>/maps` then prints one extra line per padded segment, named `[page size compat]`. The source says of it [doc] (`maps-pad-lines-not-vmas`):

> pad does not belong to the VMA tree

So the line is printed from a copy on the stack, is not a VMA, and does not count against the limit. This is on by default on 4 KiB kernels (`/sys/kernel/mm/pgsize_migration/enabled`) [doc].

On the Fold 7, Banana Native's map table at line 1081 shows two groups of these lines, 463 of 64 KiB or less and 168 of 4 KiB or less: **at least 631** [F7] (`maps-pad-lines-fold7`). Their presence proves the Fold 7's kernel has this feature on [F7].

Banana Native counts *lines* (`maps-banana-counts-lines`). So [inferred]:
- its "N of 65530" is 631 or more too high;
- its percent reads about 1 point high;
- the first refusal comes at about 65,530 + 631 ≈ **66,160 of its lines**.

The published crash points fit this [8E], [inferred] (`maps-crash-points-fit`):

| Report | Device | Lines at the crash | Above 65,530 |
|---|---|---|---|
| Odin 3 long sessions, prewarm off | AYN Odin 3 (Android 15) | 66,071 and 66,084 | 541 and 554 |
| Issue #357 | as reported upstream | 66,085 | 555 |
| Pokopia, one long Qualcomm compile | as reported upstream | 66,083 | 553 |
| Galaxy S25 on Turnip | Galaxy S25 | 66,160 | 630 |
| Issue #236 | Galaxy S25 | 66,276 | 746 |
| Issues #265, #338 and #349, as upstream sums them up | several | 65,560 to 66,276 | 30 to 746 |

A raised limit would put crashes far above 66,300; a lowered one, below 65,530. None is. The excess, 30 to 746 lines, is the size of one phone's pad lines: 631 on the Fold 7, and the S25's 66,160 sits 630 above [inferred]. The S25 on Android 17 whose last reading was 57,807 lines (88 %) before it aborted [8E] (`ledger:memory-stability-10`) fits too if its count rose by about 8,000 after that reading. The app logs its count only now and then, and one rise between two readings on the Fold 7 was 8,955 [inferred].

## 5. What happens at the limit

- A split is refused once the process holds the limit (`map_count >= limit`). So a change of access rights, or unmapping the middle of a range, fails with `ENOMEM`. A new map is refused only above the limit (`map_count > limit`), so one more fits that way. The count can therefore end one above the limit [doc] (`maps-limit-check-split`, `maps-limit-check-mmap`).
- f7-maplimit saw exactly this on two Linux machines, x86-64 (this repository's test machine, Linux 6.18, and GitHub's runner, Linux 7.0): splits stopped at 65,530 with the limit at 65,530, and at 70,001 with it raised to 70,001; then one more new map fit each time [other] (`maps-probe-method`).
- In Banana Native the first refusal usually lands in a memory allocation: the driver's, or malloc's own new map. It surfaces as `std::bad_alloc` and an abort (SIGABRT), often at an area change, when many maps are made at once [8E] (`ledger:memory-stability-10`). A refused split in Banana Native's own write tracking fails the same way [inferred].
- The count belongs to one process. When the game is closed and started again, it starts from about 6,000 [F7] (the first reading, line 301: 6,431 lines).

## 6. How to measure it: f7-maplimit

[`kit/tools/maplimit`](../../kit/tools/maplimit/README.md) is a small C program, run from `adb shell` or Termux. It needs no root. How it works:

1. It reads `/proc/sys/vm/max_map_count` if it may (it will say `sysctl=unreadable errno=13` on the phone if not).
2. It counts its own lines in `/proc/self/maps`, and those that are not maps: `[page size compat]`, and `[vsyscall]` on x86-64 PCs.
3. It reserves one range with no access and gives every other page read access. Each step splits the range, until the kernel refuses with `ENOMEM`.
4. It counts its maps at the refusal. That number is the limit, because a split is refused at exactly the limit.
5. It checks that one more *new* map still fits.
6. It frees everything and prints `limit=N`.

It touches no other app, and it takes 0.2 s on the test machine. `f7 maps limit --probe f7-maplimit` pushes it to `/data/local/tmp`, runs it and reports. `f7 doctor` runs it too once it is on the phone.

**Expected on the Fold 7** [inferred]:
- `sysctl=unreadable errno=13 (Permission denied)`;
- `limit=65530`;
- `mmap_after_refusal=1`;
- some `pad_lines`, for the probe's own libraries.

If `limit` is anything else, that is the phone's real limit. Then:
- update `maps-limit-fold7` in [facts.json](facts.json): set its value, its status `measured` and its label `[F7]`, and keep the old record as `superseded`;
- change `FOLD7_LIMIT` in `kit/f7kit/maps.py`;
- update the phone section of [STATE.md](../STATE.md).

## 7. What could change it

- **A firmware update** to One UI 9 / Android 17 brings a new kernel, and with it possibly a new default. Re-run f7-maplimit after any update. STATE.md's rule stands: no update until a cool-start baseline exists.
- **Nothing an app or adb can do.** Raising it needs `init` or root.
- **Banana Native's own count** stays high by the pad lines whatever the limit. `f7 maps log` takes them out.
