> The working record of one checker, 5 Dec 2026. The staged lines in [../README.md](../README.md) are the final form: times there are in UTC, pins read "repo at X", and later findings are added (for Banana Native, BBD10 answers the open item on `dm_thermal_now`).

# Fact-check: Gemini P2 runner source lines, Turnip and Mesa (TU1–TU12)

Read 5 Dec 2026 at the sources. Pins used throughout:

- **V30 source:** `whitebelyash/mesa-tu8` branch `gen8` = `d185f62a24305a2ea0d2fa7f3d156e0595025d54` (ls-remote, 5 Dec). Raw files via raw.githubusercontent.com, and a blobless fetch of the last 40 commits for the commit list.
- **Mesa main:** `a3951e61ed484b0f153ab630a44d321d274c1dbe` (GitLab API branch `main`, 5 Dec). Raw files via gitlab.freedesktop.org/-/raw. Commits, tags and MRs via the GitLab API.
- **Banners-Turnip:** branch `A8xx` = `35d6904d18b73088aa67097b969e25b299da080a` (5 Dec 07:51 UTC).
- **GameNative v1.4.1:** `14c590537e29b0e31a02a69490e464db48ec7f53`.

Line numbers below are counted by me in the fetched files. Blocked: `gh api` refused `whitebelyash/mesa-tu8` (repository not enabled for this session), and github.com HTML returned 403, so I could not read the archive banner (TU12).

## Verdicts per claim

### TU1: V30's 128-wide waves (priority)

- **Gemini:** commit `1ebd39a498786be2c3acfc7729c2c5bf0c21d7c8` ("freedreno/common: update a8xx family configs", 15 Apr 2026) changes `a8xx_base` `supports_double_threadsize` from False to True, and this commit is in V30.
- **VERDICT: corrected.** The change is real and V30 has it, but **`1ebd39a` is not V30's commit**. That hash exists only as the `From` header of the rebased stack inside Banners' `a8xx_gen8.patch`.
  - In V30's tree the same commit is **`d4801efaff742406d71ed748e435115a5eb08367`**: author DVD, author date Wed 15 Apr 2026 23:44:38 +0300, committer date 26 Apr 2026 01:13:57 +0400, same subject. Its diff on `freedreno_devices.py` is hunk `@@ -1284,7 +1284,7 @@`, `-        supports_double_threadsize = False,` / `+        supports_double_threadsize = True,`.
  - Today's `whitebelyash/mesa-unified` `turnip/gen8` (`9c7e0226…`) has it as `031918eca47524cb6ef4b3e9365ce6ff8d9a9333`.
  - So our two readings name one commit under rebased hashes. `d4801efa` (custom-drivers.verify.md item 189) is the one in V30.
- **Pins:**
  - V30: `mesa-tu8@d185f62a24`, `src/freedreno/common/freedreno_devices.py` L1283–1289 (`a8xx_base`; L1287 `supports_double_threadsize = True,`). The A830 entry is L1406–1424; L1411 is `[a7xx_base, a7xx_gen3, a8xx_base, a8xx_gen1],`, so `a8xx_base` overrides `a7xx_base`'s True (L749).
  - Wave base: `freedreno_dev_info.py` L140 `threadsize_base = 64` (class `A6xxGPUInfo`, L130).
  - V30 `src/freedreno/vulkan/tu_device.cc` L890–891 `p->subgroupSize = pdevice->info->props.supports_double_threadsize ? pdevice->info->threadsize_base * 2 : pdevice->info->threadsize_base;` and L1044–1046 `p->minSubgroupSize = pdevice->info->threadsize_base;` / `p->maxSubgroupSize = pdevice->info->props.supports_double_threadsize ? …`.
  - **So on an A830, V30 reports subgroupSize 128, minSubgroupSize 64, maxSubgroupSize 128.** That matches the phone probe's "lanes 64-128" (kit/wine/results/2026-12-02-d3d12-probe-1.txt L53). V30 has no `restrict_subgroup_size_64` (0 hits in tu_device.cc and 00-mesa-defaults.conf).
- **Upstream:**
  - `eb43e95d61903da64ddb6ab55d6085954c11b646` "freedreno: Disable supports_double_threadsize for gen8" (Rob Clark; authored 11 Jan 2026, committed 20 Jan 2026 02:27 UTC; MR !39167). Message: "Gone is thread128.  Instead the hw can co-dispatch thread64." First tags: `mesa-26.0.0-rc1` and `mesa-26.0.0`; listed in docs/relnotes/26.0.0.rst L3733.
  - Main `@a3951e61`: `freedreno_devices.py` L1422–1426 (L1425 `supports_double_threadsize = False,`); A830 at L1571–1573.
  - `tu_device.cc` L203–207 `tu_subgroup_size()` = `threadsize_base * (expose_double_threadsize ? 2 : 1)`; L1790 `expose_double_threadsize = info.props.supports_double_threadsize && !instance->drirc.misc.restrict_subgroup_size_64`; L985 and L1121–1122. **So main gives 64/64/64.**
- **Gemini's quote** (`- supports_double_threadsize = False, + supports_double_threadsize = True,`) **appears** in `Banners-Turnip@35d6904d`, `patches/a8xx_gen8.patch` L257–258, inside the commit whose header is L168–171 (`From 1ebd39a4…`, `Date: Wed, 15 Apr 2026 23:44:38 +0300`).
- **Label:** [doc].
- **Chain:** agrees with D15.16 (the 15 Apr commit, upstream off on 20 Jan) and D12.9 (adds: the commit is eb43e95d, MR !39167, first in 26.0.0). Adds the exact values to L12.4 and C12.5.

### TU2: KGSL zero-timeout wait

- **Gemini:** could not open. 26.3.1 is dated 2026-11-18; 26.3.2 is not released.
- **VERDICT: corrected.** Gemini's two dates are confirmed. The rest is now read:
  - **The zero-timeout fix** is `e984ef294eaf5729d8434694f27de32a8922205c`, "tu/kgsl: Prevent indefinite wait times for 0 timeout waits" (Danylo Piliaiev; authored 30 Sep, committed 8 Oct 2026 11:06 UTC; MR !44838, merged 8 Oct 12:00 UTC). It is not `9dea49d1`, which is "Correctly interpret `poll` result in wait_any" from the same 13-commit series.
    - Message: "WAITTIMESTAMP_CTXTID is translating a 0 wait into the forever wait".
    - The brief's phrase is in the MR description, not in the commit: "Apparently due to incorrect handling of 0 timeouts we starved GPU."
    - Refs: `mesa-26.3.0-rc2`, `-rc3`, `mesa-26.3.0`, `mesa-26.3.1`, branches 26.3, staging/26.3 and main.
  - **The 21 Nov repair** is `baa85bd07822feb098bf94fdd3ce783e46b8c0d3` (MR !46332, merged 21 Nov 18:45 UTC). It is in main only. staging/26.3 (head `64d51cb7…`, 4 Dec 21:11 UTC) holds its pick as **`35b851c02483f91d6f7cf5871b3e65783e4934af`** "(cherry picked from commit baa85bd…)", Part-of MR !47078.
  - No `mesa-26.3.2` tag yet. docs/release-calendar.csv L1 still reads `26.3,2026-12-02,26.3.2`.
  - **V30 sends 0 ms:** `mesa-tu8@d185f62a24`, `tu_knl_kgsl.cc` L758–787 `wait_timestamp_safe`. L766 `.timeout = get_relative_ms(abs_timeout_ns),` goes straight into the ioctl at L770. `get_relative_ms` (L737–752) returns 0 when the deadline has passed.
  - The fix replaces this with `if (timeout_ms == 0) return kgsl_poll_timestamp(...)`, a `READTIMESTAMP_CTXTID` read of the retired timestamp (commit diff, hunk `@@ -853,25 +868,21 @@`).
- **Pin:** mesa@e984ef29 diff (API). mesa-tu8@d185f62a24 tu_knl_kgsl.cc L737–787.
- **Label:** [doc].
- **Chain:** agrees with D12.19 and D15.20 (D15.20 names the right title) and D12.69. **Corrects D12.66:** the staging pick is now `35b851c0` via !47078, where D12.66 has `9a9055f5`. staging/26.3 was most likely re-picked or rebased after 3 Dec [inferred].

### TU3: concurrent binning, nolrz, nocb, TU_DEBUG table

- **Gemini:** could not open.
- **VERDICT: corrected** (now read).
  - **Upstream default:** `5529f15f31b0cd9c13f611148fcf9b272efd6b56`, "tu: Disable concurrent binning by default due to perf regressions" (Danylo Piliaiev; authored 6 May, committed 14 May 2026; MR !41394). First tags `mesa-26.2.0-rc1` and `mesa-26.2.0`, so **it came after V30's base `642bed9e` (25 Apr)**.
    - Main `src/freedreno/vulkan/tu_drirc_gen.py` L31–33: `B("tu_allow_concurrent_binning", False,` / `"Allow concurrent binning on A7XX+, the CB is disabled by default because it regresses performance on desktop games",`.
    - Main tu_device.cc L1990–1993: nocb and forcecb override the option.
    - Main tu_cmd_buffer.cc L3262–3296 adds "partial LRZ fast clear" and "globally disabled" reasons.
  - **V30:** tu_cmd_buffer.cc L3052–3064. Binning is disabled only for `disable_cb`, `(!cmd->state.lrz.fast_clear && cmd->state.lrz.image_view), cmd, "LRZ fast clear disabled"`, or `TU_DEBUG(NO_CONCURRENT_BINNING)`. **So V30 bins concurrently by default.**
    - V30 has no forced nocb: the gen8 "HACK: tu: enforce TU_DEBUG=nocb" is dated 5 May 2026, and it is in Banners' patch L599–621 and mesa-unified (`4a067910`), not in mesa-tu8 gen8. grep finds no `NO_CONCURRENT_BINNING` in V30's tu_device.cc.
  - **TU_DEBUG table:** main tu_util.cc L21–60 (39 names, startup…gmem_warmup). V30 tu_util.cc L57–58 has nocb/forcecb.
  - **GameNative's gen8 nolrz:** v1.4.1 `app/src/main/java/app/gamenative/ui/screen/xserver/XServerScreen.kt` L4734–4737, in `setupXEnvironment` (L4510): `if (graphicsDriverConfig.get("version").lowercase(Locale.getDefault()).contains("gen8")) {` … `+ "nolrz"`. Gemini searched `BionicProgramLauncherComponent.java`, the wrong file.
- **Label:** [doc].
- **Chain:** agrees with D12.20, D12.59 and the gen8-only nolrz behind D8.27 and L12.10. Adds: commit 5529f15f / !41394, first released in 26.1.3 (a backport; 26.2.0 on main), after V30's base. That gives D12.59 its upstream reason.

### TU4: LRZ commits

- **Gemini:** could not open. It offered an adjacent 26.1.0 LRZ fix.
- **VERDICT: corrected** (now read).
  - **23 Jan:** `88ae2365b26cca549cfce5cfd5cec0b92af6c50c` "tu: Re-enable LRZ for gen8" (Rob Clark; committed 23 Jan 2026; MR !39375). First tags `mesa-26.1.0-rc1` and `mesa-26.1.0`, **not 26.0**.
  - **20 Apr:** `9931034dca07492b072ce3f4ef6f3bde4d2d0e1d` "tu/a8xx: remove enforced TU_DEBUG_FLUSHALL" (Zan Dobersek; committed 20 Apr 2026). The GitLab compare from `642bed9e` (V30's base) to `9931034d` returns 0 commits, so it **is in V30**.
    - Tags list it first in `mesa-26.2.0`, yet docs/relnotes/26.1.0.rst L4776 lists the same title. 26.1.0 most likely carries a backport under another hash [inferred].
    - V30 also carries an older fork version, `a746687e` "tu/a8xx: remove general TU_DEBUG_FLUSHALL" (authored 21 Feb 2026).
  - **4 Nov:** `2ce86eedc5d51fbfccc42cb3ec8afd1fa4649ba1` "tu/lrz: Fix partial LRZ fast-clear on A8XX" and `e1852a339beeaa7ff290c59e3aaf1af924e0783c` "tu/lrz: Align LRZ pitch to 32 instead of 64 on A8XX" (committed 4 Nov 2026 19:56 UTC; MR !45918, merged 20:27 UTC). No tag contains them: main only, not in V30.
- **Label:** [doc].
- **Chain:** agrees with D12.60. Adds the hashes. **Adds a correction of the brief:** gen 8 LRZ first shipped in 26.1.0, not 26.0.

### TU5: prefer_sysmem

- **Gemini:** could not open.
- **VERDICT: corrected** (now read).
  - V30: `src/util/00-mesa-defaults.conf` L1396 `<engine engine_name_match="DXVK|vkd3d">` … L1425 `<option name="tu_autotune_algorithm" value="prefer_sysmem" />`, with the comment "DX games almost always tend to prefer SYSMEM over GMEM, so we just hardcode this for DXVK and VKD3D-Proton." (L1422–1423). It matches on the Vulkan **engine name**.
  - V30 tu_autotune.cc L100: `PREFER_SYSMEM = 3, /* Always use SYSMEM unless we have strong evidence that GMEM is better. */`.
  - Main moved the block to `src/freedreno/vulkan/00-turnip-defaults.conf` L21 and L48.
  - Release: relnotes 26.1.0 L1013 "tu+util: Prefer SYSMEM for DXVK/VKD3D".
- **Label:** [doc].
- **Chain:** agrees with D12.61.

### TU6: run-time controls

- **Gemini:** could not open.
- **VERDICT: corrected** (now read).
  - **TU_AUTOTUNE_ALGO:** V30 tu_autotune.cc L277 `os_get_option("TU_AUTOTUNE_ALGO")`. It wins over the driconf value (L279–282) and accepts bandwidth, profiled, profiled_imm, prefer_sysmem and prefer_gmem (L284–295).
  - **TU_DEBUG_FILE:** tu_util.cc L143–162 in V30 and in main. The file is watched. Only `tu_runtime_debug_flags` can change while running (main L69–76: nir, nobin, sysmem, gmem, forcebin, layout, nolrz, nolrzfc, perf, flushall, syncdraw, rast_order, unaligned_store, log_skip_gmem_ops, 3d_load, fdm, noconcurrentresolves/unresolves, nobinmerging). A runtime flag also set in TU_DEBUG cannot change (L146–148).
  - **Android property:** main `src/util/os_misc.c` L161–218 and L251–254. `os_get_option` uses getenv first and falls back to properties only if the variable is unset. The name is lowercased, `_` becomes `.`, and "mesa." is prepended; prefixes are tried as `debug.mesa.`, `vendor.mesa.`, `mesa.`. So TU_DEBUG maps to `debug.mesa.tu.debug`.
    - Because GameNative sets TU_DEBUG in the environment, the property is ignored for it.
    - Whether an app without root can set a `debug.` property is unread. Most likely only `adb shell` can [inferred].
  - **GameNative's TU_DEBUG is not set unconditionally** on the Wrapper path. It appends `nolrz` only for "gen8" names (above).
    - In `extractGraphicsDriverFiles` (L6754), with graphics driver "turnip", it writes `sysmem` into the container's stored TU_DEBUG on every GPU that is not Adreno 6xx or 710/720/732 (L6830–6837), and `gmem` on the 710/720/732 (L6779–6783).
    - GameNative's 83x default is Wrapper, so this path is off for GTA V's container [inferred from chain D12.68].
- **Label:** [doc].
- **Chain:** agrees with D17.44 (the pick-list). Adds the property route and the TU_DEBUG_FILE runtime list.

### TU7: ray-tracing fuse and name

- **Gemini:** could not open.
- **VERDICT: corrected** (now read).
  - V30 tu_knl_kgsl.cc L1743–1752 `tu_kgsl_get_raytracing`: `get_kgsl_prop(fd, KGSL_PROP_IS_RAYTRACING_ENABLED, …)`, returns false on failure.
  - V30 tu_device.cc L1657–1672: suffix `" (raytracing disabled)"` when `has_sw_fuse && !has_raytracing`. The non-"FD" name format is `"%s%s"`.
  - Main tu_knl_kgsl.cc L2096 is the same check. Main tu_device.cc L1738–1749 now uses `"Turnip %s%s"`.
  - !46694 merged 30 Nov 2026 13:10 UTC as `2a1934e29b57018a86ec5aa9db2cf263db76de4d` "turnip: Always prefix device names with Turnip" (committed 12:47 UTC). Main only; no tag.
- **Label:** [doc].
- **Chain:** agrees with D12.72 and D12.73.

### TU8: release facts

- **Gemini:** 26.0.0 is 2026-02-11 and 26.1.0 is 2026-05-06. 26.1.0's notes do not mention A830, gen 8 LRZ, UBWC 5/6, prefer_sysmem or flushall.
- **VERDICT: corrected.**
  - Dates confirmed: relnotes/26.0.0.rst L1 "Mesa 26.0.0 Release Notes / 2026-02-11"; 26.1.0.rst L1 "/ 2026-05-06". New features L31–33 have `VK_QCOM_image_processing on Turnip` and `VK_EXT_present_timing on RADV, NVK, Turnip, ANV, Honeykrisp, panvk` (Gemini's quote appears at L33).
  - **But the same file's change list (from L226) lists all five**:
    - L1013 "tu+util: Prefer SYSMEM for DXVK/VKD3D";
    - L3746 "tu: Re-enable LRZ for gen8";
    - L3854 "tu/kgsl: Add UBWC_5 and UBWC_6 support";
    - L4767 "freedreno/common: set up a830 properties";
    - L4776 "tu/a8xx: remove enforced TU_DEBUG_FLUSHALL".
  - Gemini's "AGAINST" holds only for the New features and Bug fixes sections. The brief's summary stands.
- **Pin:** mesa@a3951e61, docs/relnotes/26.1.0.rst L1, L28–33, L1013, L3746, L3854, L4767, L4776; 26.0.0.rst L1, L3733.
- **Label:** [doc].
- **Chain:** agrees with the release facts behind D12.9 and D12.60.

### TU9: open MRs

- **Gemini:** could not open.
- **VERDICT: corrected** (now read, API, 5 Dec):
  - **!46687** "freedreno: Decode AQE-related PM4 opcodes and internal AQE state" (cwabbott0): opened, not a draft, created 24 Nov, updated 25 Nov 14:59 UTC. The description reads "This is the first step towards upstreaming mesh shader and RT pipeline support." It is not itself a mesh-shader MR.
  - **!45146** "turnip: VK_EXT_descriptor_heap": opened, not a draft, created 12 Oct, updated 16 Nov.
  - **!44464** "u_gralloc/fallback: detect UBWC on SnapAlloc buffer handles": opened, not a draft, created 15 Sep, updated 25 Nov 08:37 UTC.
  - **!39751** "Draft: tu/kgsl: timeline-based queue and sync primitives" (zdobersek): opened, draft, created 7 Feb, updated 25 Nov 13:50 UTC.
  - None is merged, so none is in a tag.
- **Label:** [doc].
- **Chain:** agrees with D12.14, D12.67 and D12.75.

### TU10: Banners' 660-test result

- **Gemini:** AYANEO Pocket FIT Elite, Android 16, 5 Nov. 0/660 with True; 629 with False; Qualcomm passes all.
- **VERDICT: confirmed.**
  - `Banners-Turnip@35d6904d`, `patches/a8xx_no_double_threadsize.py` L5–9. Gemini's quote matches L5–9 verbatim (my copy: "Found 2026-11-05 by leaving each of the 14 gen8 commits out in turn. Speed with it off, DriverLab 10 scenes: within +-1.5 %, compute unchanged.").
  - `docs/A8XX_DOUBLE_THREADSIZE.md` L6: "**Found:** 2026-11-05 on an AYANEO Pocket FIT Elite (Snapdragon 8 Elite, Adreno 830), Android 16."
  - Tables at L30–35 and L43–46: 0/660/0; Standard 629/20/11; with False 629/20/11. The tests ran on lab builds from Mesa `2008a72ead` (L28), "run as root on the device" (L81). Speed is at L52–55: GPU at 1100 MHz, −0.2 % … +1.5 % for AIO.
  - The fix commit `23292620` resolves to `2329262018d536540425aa3a849e58026147abc4` (5 Nov 2026 13:12 UTC). The docs commit is `c659d6a9675f94712dda20acf2ae14fc01a471d5`.
  - Gemini's 8-character hash caveat is now resolved.
- **Label:** [8E] (another 8 Elite device, rooted), [report] as a third-party test.
- **Chain:** **corrects D12.22 ("an unnamed Adreno 830") and D15.17 ("The patch does not name the device").** The patch does not name it, but the docs file beside it does.

### TU11: nocb/forcecb

- **Gemini:** `a8xx_gen8.patch` (commit `81c86101…`) maps nocb and forcecb to bits 35 and 36.
- **VERDICT: corrected (attribution).**
  - The lines appear at patch L63–64 and L75–76, but as **context lines** of the DECK_EMU commit (`From 81c86101…`, L1–4: "tu: Add DECK_EMU to advertise being a SteamDeck", dated 19 Oct 2024). That commit adds only `deck_emu` (bit 39).
  - The nocb/forcecb mapping is Mesa's own, present in V30 (`mesa-tu8@d185f62a24` tu_util.cc L57–58, tu_util.h L75–76) and in main (tu_util.cc L56–57, tu_util.h L74–75).
  - The gen8 "HACK: tu: enforce TU_DEBUG=nocb" is at patch L599–621 (dated 5 May 2026) and is not in V30.
- **Label:** [doc].
- **Chain:** agrees with D12.19 (V30 lacks the forced switch) and D12.64.

### TU12: repositories

- **Gemini:** mesa-tu8 archived on 29 Apr 2026; it moved to mesa-unified `turnip/gen8`; GameNative maintains GameNative/mesa-turnip.
- **VERDICT: unchecked** for the archive date: github.com HTML gave 403 and `gh api` refused this repository.
- **Confirmed:**
  - mesa-tu8 `gen8` (= HEAD) is still `d185f62a24` (committed 19 Apr 2026).
  - mesa-unified has `turnip/gen8` at `9c7e022677dfa3abb356c2b6732cbd2e25783d01`.
  - GameNative/mesa-turnip exists: HEAD = `turnip` at `c8bab41a1b67bdba56c45305f4e07f85c215c349` ("Move the Turnip CI into this repository", Utkarsh Dalal, 6 Oct 2026), and `upstream-main`. Its last commit is 6 Oct, so "maintains" is a stretch.
  - Banners README L63: d6007622 (2026-11-19) "`65 * 1024` instead of `64 * 1024` (large group: A830 / A831 / A840 / X2)", fixed by MR !46551 (merged 20 Nov 22:11 UTC, commit `901c006e`). The script path is `patches/common/mr46551_vpc_typos.py`, not `patches/mr46551_vpc_typos.py` (that path is 404).
- **Label:** [doc].
- **Chain:** agrees with D12.67 (VPC typo fix). No conflict on the archive.

## Staged lines

Moved to [../README.md](../README.md), the only copy, so each ID is defined once.
