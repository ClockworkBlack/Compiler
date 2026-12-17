# Report 17: sources

Every outside source was read on 14 December 2026 at the commit, tag or file named. Nothing here was measured on the phone; the one [F7] item in the report is what the task spec quoted from a session (the `gn-vkshim` line, a start that ended with exit code 3), whose logs were not shared.

## GameNative (`utkarshdalal/GameNative`)

At `c1dc119eeb41a19a6a1616431e0855e0124d9482` (the F7 patches' base) and at master of 14 Dec.

| File or commit | What was read |
|---|---|
| `2be517fb5` (PR #2607, 11 Dec) | Adds to `manifest.json`, under `vkd3d`, the id `3.2-0`, name "VKD3D 3.2", file `vkd3d-proton-3.2.wcp` on GameNative's download host. No app code |
| `b4854de66` (PR #2615, 12 Dec) | One line of `app/src/main/assets/graphics_driver_download.json` (`wrapper-gamenative` from 20261204 to 20261212) and that one bundled archive. Its title names Mali, PowerVR and Xclipse |
| `27468b677` (PR #2562, 4 Dec) | All five wrapper archives rebuilt (20261127 to 20261204); its text: custom drivers load again on Samsung and Xiaomi phones, the wrapper no longer needs `libandroid.so` |
| `app/src/main/assets/graphics_driver_download.json` at `c1dc119` | All five archives are the 20261127 builds |
| `app/src/main/java/app/gamenative/utils/ManifestRepository.kt` | The component list is fetched from `manifest.json` on the master branch and cached for a day; the bundled copy is the fallback |
| `manifest.json` at master | DXVK's newest entry is 3.1.1; VKD3D's is `3.2-0` |
| `app/src/main/java/app/gamenative/utils/downloader/GraphicsDriverDownloader.kt`; `ui/screen/xserver/XServerScreen.kt` (`ALWAYS_REEXTRACT`) | A wrapper archive is fetched once, kept under its file name in the app's files, and unpacked again at every launch |
| `com/winlator/container/Container.java`, `DEFAULT_ENV_VARS` | Ends `… VKD3D_SHADER_MODEL=6_0 PULSE_LATENCY_MSEC=144`, at `c1dc119` and on master |
| `git log --all` for `99f4e55` | No such commit in GameNative |
| `app/src/main/java/app/gamenative/gamescope/GamescopePayload.kt` | `VERSION = "20261121.1"` at `c1dc119`; `20261213.3` on master after four bumps, each in a commit that also changes app code; `gn-vkshim` is named only in the payload's code |

## VKD3D-Proton (`HansKristian-Work/vkd3d-proton`)

At the tags `v3.1` and `v3.2`.

| File or commit | What was read |
|---|---|
| Tag `v3.2` | `16ff748bd71a8662ac993fdf66f79370357608c4`, 4 Dec 2026. `91320c71` is the next commit on master ("Disable UAV compression for 007 First Light") |
| `libs/vkd3d/device.c`, `d3d12_device_caps_shader_model_override` | `VKD3D_SHADER_MODEL` accepts 5_1 to 6_9 and sets `max_shader_model` to that value after the device's own level is worked out: it raises as well as lowers |
| `include/private/config_flag_decl.h` at both tags | 3.1 has `descriptor_heap`; 3.2 has `no_descriptor_heap`. Both have `nodxr`, `single_queue`, `skip_application_workarounds`, `skip_driver_workarounds` |
| `git log v3.1..v3.2`, subjects | `71cae091` removes the legacy structurizer; `de580e75` turns descriptor heaps on by default; `f8c1cae8`, `9b800ba0` wave32 workarounds for two named games; `87983f34` "Do not explicitly enable sample shading". No subject names Turnip, Adreno, Qualcomm or 619 |
| `libs/vkd3d/cache.c` | Each cached blob and the cache file's header carry `vkd3d_build`; a mismatch is refused and the cache starts again |

## DXVK and the packages (`Arihany/WinlatorWCPHub`)

DXVK v3.2.1's date (8 Dec) is from the project's source pool ([DIGEST.md](../pool/DIGEST.md), run of 14 Dec 01:20 UTC). The four packages were downloaded from the release named after each folder, unpacked in a scratch folder and deleted with it; none is in the repository.

| Package | SHA-256 | Read from it |
|---|---|---|
| `vkd3d-proton-3.2.wcp` | `402cad799bd44d06b27e1683257c58b5cdf81c5430fbf0c3c8d816861674c095` | `profile.json`: type VKD3D, versionName "3.2", versionCode 0; `d3d12.dll` and `d3d12core.dll` for `system32` (machine 0x8664) and `syswow64` (0x014c) |
| `vkd3d-proton-arm64ec-3.2.wcp` | `786e7a4328f49dd7f1f5d9794a2142d9cb24d3e2c3294c9e4cb506368cc63eeb` | versionName "3.2-arm64ec"; the 64-bit DLLs are ARM64EC images (header machine 0x8664, with ARM64EC metadata) |
| `dxvk-3.2.1.wcp` | `1dc6c01cb2a2e7d14ea71571a9f87ed323861999f1c4d580bfb110567b3df0e0` | type DXVK, versionName "3.2.1"; `d3d8`, `d3d9`, `d3d10core`, `d3d11`, `dxgi`, both widths |
| `dxvk-arm64ec-3.2.1.wcp` | `bdcf677c1def3ddee7012caf488a1f57841bb7b954adf412ea7588580dd297c5` | versionName "3.2.1-arm64ec"; the same ten files |

GameNative's own `vkd3d-proton-3.2.wcp` is on `downloads.gamenative.app`, which this session's network does not allow; it was not read. The menu installs it through GameNative's own installer, as Edit container does.

## Wine (`GameNative/proton-wine`)

At `a23e5548d1e4d8073f2a5a7ce5722cce05c4fda2`, the F7 Wine patches' base.

| File | What was read |
|---|---|
| `dlls/ntdll/unix/loadorder.c`, `get_load_order` | With no override for a DLL the order is the default: native, then builtin |
| `dlls/d3dcompiler_47/Makefile.in`, `dlls/d3dcompiler_43/Makefile.in` | `EXTRADLLFLAGS = -Wb,--prefer-native` |
| `dlls/ntdll/unix/loader.c`, `open_builtin_pe_file`, `find_builtin_dll` | The prefer-native mark of Wine's own build is passed to the mapping, which then keeps a native file that was found |
| `server/mapping.c` | A PE image's `Subsystem` is stored in the image record; no start is refused on it. Images for a processor Wine does not run are refused |

## Not read

- VKD3D-Proton 3.2's and DXVK 3.2.1's release notes (GitHub's release pages); the report's claims on them come from commit subjects and are marked [lead] where no commit was found.
- GE-Proton 11-18.
- Any log of the sessions the spec quotes.
