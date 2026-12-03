# Sources

The sources for [memory-maps](README.md), with the passage that carries each fact. The keys in brackets are the `sources` keys of [facts.json](facts.json). Source code was read on 3 December 2026.

## The owner's phone [F7]

- **[f7-log-2026-12-01-2330]** [`research/12-fold7-heat-fix/logs/2026-12-01-233021-fold7-oot-banana-f7.log`](../12-fold7-heat-fix/logs/2026-12-01-233021-fold7-oot-banana-f7.log): Ocarina of Time on the Banana Native F7 test build `775548b` (before build 3), 1 December 2026, 23:30, started at thermal status 4. The lines used:
  - 105: `vm.max_map_count: /proc/sys/vm/max_map_count could not be read (open, errno 13): 65530, the kernel's default, assumed`
  - 143: `DM_VK_HOSTMEM_ARENA: the driver's blocks of 64 KiB to 1 MiB come from one 8192 MiB range (one memory map) instead of a map each`
  - 144: `placed maps: not advertised by the driver; a placed map does not work`
  - 163: `device Adreno (TM) 830, Vulkan 1.3.284, driver 0x80320027 …`
  - 301, 453, 550, 888, 1077, 1488: the six `memory maps: N of 65530` readings, each followed by `Vulkan objects live`, `driver arena:` and `malloc in use:` lines
  - 365: prewarm, 3,469 keys on 4 threads
  - 384, 1124, 1487: the `[mem] rss` lines (maps by kind: driver, guest, files, other)
  - 1076: `dirty-page tracking: in blocks of 64 KiB from now on (684 regions protected so far)`
  - 1081–1103, 1315–1326, 1492–1514: the map tables (DM_VK_MAPS_HIST): `[page size compat]` at 1086 and 1091; the guest block at 1504
  - 622, 1181: `[longframe]` lines naming the `vk-maps` thread among the busiest
- [FPS 06](../fps/06-memory-and-platform-stability.md) §3.4: the owner's other two sessions of 1 December (official v0.3.54, and the F7 build at 22:23). Those logs are not in the repository.

## Test machines [other]

- **[probe-run-2026-12-03]** [`results/2026-12-03-maplimit-linux-test-machine.txt`](results/2026-12-03-maplimit-linux-test-machine.txt): f7-maplimit at the machine's limit (65,530) and at 70,001, and with its cap; the arm64 build without warnings.
- **[ci-run-2026-12-03]** [`results/2026-12-03-maplimit-github-runner.txt`](results/2026-12-03-maplimit-github-runner.txt): the Kit tests workflow on GitHub's runner (Linux 7.0, run 47126711369): the same two limits found exactly, one more new map after the refusal both times, and the Android arm64 build (NDK r30) that the owner downloads.

## Linux and Android's kernel [doc]

- **[ack-6.6-mm.h]** [Android common kernel android15-6.6, `include/linux/mm.h`](https://android.googlesource.com/kernel/common/+/refs/heads/android15-6.6/include/linux/mm.h):
  > When a program's coredump is generated as ELF format, a section is created per a vma. In ELF, the number of sections is represented in unsigned short. This means the number of sections should be smaller than 65535 at coredump. Because the kernel adds some informative sections to a image of program at generating coredump, we need some margin. The number of extra sections is 1-3 now and depends on arch. We use "5" as safe margin, here.
  >
  > ELF extended numbering allows more than 65535 sections, so 16-bit bound is not a hard limit any more. Although some userspace tools can be surprised by that.
  >
  > `#define MAPCOUNT_ELF_CORE_MARGIN (5)` · `#define DEFAULT_MAX_MAP_COUNT (USHRT_MAX - MAPCOUNT_ELF_CORE_MARGIN)`
- **[linux-6.6-mmap.c]** [Linux v6.6 `mm/mmap.c`](https://github.com/torvalds/linux/blob/v6.6/mm/mmap.c):
  - `do_mmap()`: `if (mm->map_count > sysctl_max_map_count) return -ENOMEM;`
  - `split_vma()`: `if (vma->vm_mm->map_count >= sysctl_max_map_count) return -ENOMEM;`
  - `do_vmi_align_munmap()`: the same test before the first split of a middle unmap ("let map_count go just above its limit temporarily")
  - `is_mergeable_vma()` and its callers: the merge rules of [01](01-why-the-maps-fill.md) §2
- **[ack-6.6-pgsize_migration.c]** [Android common kernel android15-6.6, `mm/pgsize_migration.c`](https://android.googlesource.com/kernel/common/+/refs/heads/android15-6.6/mm/pgsize_migration.c):
  - the ELF padding page count is stored in the map's flags;
  - `show_map_pad_vma()` prints the `[page size compat]` line from a copy: "pad does not belong to the VMA tree";
  - `DEFINE_STATIC_KEY_TRUE(pgsize_migration_enabled)`, switched by `/sys/kernel/mm/pgsize_migration/enabled`.
- **[linux-6.6-dma-buf.c]** [Linux v6.6 `drivers/dma-buf/dma-buf.c`](https://github.com/torvalds/linux/blob/v6.6/drivers/dma-buf/dma-buf.c):
  - `dma_buf_mmap()`: `vma_set_file(vma, dmabuf->file);`
  - `dmabuffs_dname()`: `dynamic_dname(buffer, buflen, "/%s:%s", dentry->d_name.name, ret > 0 ? name : "")`
- **[kgsl-sm8250]** [kgsl in an older Qualcomm kernel tree (Snapdragon 865, LineageOS `android_kernel_oneplus_sm8250`, branch `lineage-21`)](https://github.com/LineageOS/android_kernel_oneplus_sm8250/tree/lineage-21/drivers/gpu/msm). The Fold 7's driver module is newer; the map name it shows is the same.
  - `kgsl_sharedmem.c`, `kgsl_memdesc_file_setup()`: `memdesc->shmem_filp = shmem_file_setup("kgsl-3d0", size, VM_NORESERVE);`
  - `kgsl.c`, `kgsl_mmap()`: `vma->vm_ops = &kgsl_gpumem_vm_ops;` … `vma->vm_file = get_file(entry->memdesc.shmem_filp);`
  - `kgsl.c`: `static const struct vm_operations_struct kgsl_gpumem_vm_ops = { .open = kgsl_gpumem_vm_open, .fault = kgsl_gpumem_vm_fault, .close = kgsl_gpumem_vm_close, };`

## Android's policy and startup [doc]

- **[aosp-sepolicy-genfs]** [`private/genfs_contexts`](https://android.googlesource.com/platform/system/sepolicy/+/refs/heads/main/private/genfs_contexts): `genfscon proc /sys/vm/max_map_count u:object_r:proc_max_map_count:s0`
- **[aosp-sepolicy-init.te]** [`private/init.te`](https://android.googlesource.com/platform/system/sepolicy/+/refs/heads/main/private/init.te): `init` gets `w_file_perms` on `proc_max_map_count`
- **[aosp-sepolicy-vendor_init.te]** [`private/vendor_init.te`](https://android.googlesource.com/platform/system/sepolicy/+/refs/heads/main/private/vendor_init.te): under `/proc/sys/vm` only `allow vendor_init proc_page_cluster:file w_file_perms;`; elsewhere only `open read setattr map` on file systems' files
- **[aosp-sepolicy-shell.te]** [`private/shell.te`](https://android.googlesource.com/platform/system/sepolicy/+/refs/heads/main/private/shell.te): `shell` reads `proc_asound`, `proc_cgroups`, `proc_filesystems`, `proc_interrupts`, `proc_loadavg`, `proc_meminfo`, `proc_modules`, `proc_pid_max`, `proc_slabinfo`, `proc_stat`, `proc_timer`, `proc_uptime`, `proc_version`, `proc_vmstat` and `proc_zoneinfo`
- **[aosp-init.rc]** [`rootdir/init.rc`](https://android.googlesource.com/platform/system/core/+/refs/heads/main/rootdir/init.rc): writes `/proc/sys/vm/mmap_min_addr`, `overcommit_memory`, `min_free_order_shift` and `watermark_boost_factor`; not `max_map_count`

## Android's allocator, Scudo [doc]

- **[scudo-config]** [`config/custom_scudo_config.h`](https://android.googlesource.com/platform/external/scudo/+/refs/heads/main/config/custom_scudo_config.h), `AndroidNormalConfig`, 64-bit:
  - the largest primary size class is `0x10010` (65,552 bytes, including the 16-byte header);
  - the secondary cache keeps `DefaultMaxEntriesCount` 32 entries, each at most `DefaultMaxEntrySize` 2 MiB;
  - `DefaultReleaseToOsIntervalMs` 0.
- **[scudo-secondary]** [`standalone/secondary.h`](https://android.googlesource.com/platform/external/scudo/+/refs/heads/main/standalone/secondary.h):
  - "Blocks allocated will be preceded and followed by a guard page";
  - the reservation is made with no access, then the committed part is remapped read-write under the name `scudo:secondary`;
  - `MapSize = RoundedSize + 2 * getGuardPageSize()`.

## Vulkan [doc]

- **[vulkan-spec-memory]** [Vulkan specification, *Host memory*](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-host): `VkAllocationCallbacks` and `VkSystemAllocationScope` (`COMMAND`, `OBJECT`, `CACHE`, `DEVICE`, `INSTANCE`).

## Banana Native upstream [doc], [8E], [report]

- **[banana-memory.md]** [`docs/reference/memory.md`](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/memory.md), the `android` branch. The Odin 3 measurements are [8E]:
  - the host blocks by scope at the Castle Town gate (2,629 object, 253 cache, 24 instance; 997 pipelines);
  - the 400 sampled blocks;
  - the crash session (5,197 pipelines, 10,438 secondary blocks, about 28,000 of 66,084 maps);
  - the 3-minute walk and the long sessions with and without the arena;
  - Turnip's 27,000 blocks;
  - the map accounting (counting the lines of `/proc/self/maps`, the `of 65530` fallback, the 40–75 % levels);
  - that the replay never destroys pipelines.
- **[banana-pr776]** [PR #776](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/776), `dm/gfx/vk_android/vka_hostmem.c`: the arena. The F7 build carries it ([`banana/picks.tsv`](../../banana/picks.tsv)).
- **[banana-env-switches]** [`docs/env_switches.tsv`](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/env_switches.tsv): `DM_VK_HOSTMEM`, `DM_VK_HOSTMEM_ARENA`, `DM_VK_MAPS`, `DM_VK_MAPS_HIST`, `DM_VK_MAPS_BUDGET`, `DM_VK_SPEC_MAPS_PCT`, `DM_VK_PREWARM`.
- **[banana-issue-357]** [Issue #357](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/357): 66,085 maps, with scudo 14,060, kgsl 9,069 and dma-buf 3,360; blocks jump at area changes. Issues #236, #265, #338 and #349 give the other crash points, as summed up upstream and in the claims ledger.

## This repository's earlier work

- [FPS 06](../fps/06-memory-and-platform-stability.md) §3.4–3.5 and the claims ledger [FPS 08](../fps/08-claims-ledger.md): claims `memory-stability-07`, `-08`, `-10` and `-11`, written `ledger:<id>` in facts.json.
