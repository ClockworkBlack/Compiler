# 15 Dec: the 27 Nov wrappers load no driver, the breakpoint is LARP's sound ending, Wine discards console output; F7 Wine 0029 and GameNative F7 0089

Facts from [report 24](../../research/24-wrapper-loader-and-console/README.md), in the chain's form. Staged, not in the chain. IDs use a WL prefix (WLD data, WLL logic, WLO open items).

**Result first.**
- The F7 app's wrapper archives (27 Nov) hold a driver loader that needs `libandroid.so`; inside a game on this phone that load fails, so the picked Turnip was never loaded there. GameNative's rebuilt archives (4 Dec) need only `liblog`, `libdl` and `libc`; GameNative F7 1.4.4 (patch 0089) makes them the default. This answers chain O16.5 and does B16.4 another way.
- The runner's breakpoint at `larp-image-b99f876b74d4a77f.dll+0x4dcbc9d` is LARP's known ending for a failed sound set-up, not a graphics fault.
- Wine gives a console program started by a window program a new console and discards what it prints; F7 Wine 7033 (patch 0029) appends it to `WINE_F7_CONSOLE_LOG`.
- 1.4.4 also applies Max Device Memory under Gamescope through a Vulkan layer of its own.
- Built and checked at the desk; not run on the phone.

## Data

| ID | Data | Label | Source | Belongs to |
|---|---|---|---|---|
| WLD1 | Session `ahod` (app 1.4.3, Wine 7032, Gamescope): the shim logged `dlopen libadrenotools.so failed: dlopen failed: cannot locate symbol "OpenSSL_add_all_algorithms" referenced by "/system/lib64/libsqlite.so"` and ran Gamescope's own Turnip (Mesa 26.2.3); DXGI reported an 11,327 MiB heap. The logs are not in the repository | [F7] (as quoted) | report 24, section 2 | link 16; link 12 |
| WLD2 | `readelf -d` on GameNative's archives: in `wrapper-20261127` and `wrapper-gamenative-20261127`, `libadrenotools.so` and `libhook_impl.so` list `libandroid.so` as needed; in all five rebuilt ones (`wrapper`, `-v2`, `-legacy`, `-leegao` of 20261204, `wrapper-gamenative-20261212`) they need only `liblog.so`, `libdl.so` and `libc.so`. `libadrenotools.so` comes from the wrapper archive in `imagefs/usr/lib`; the Gamescope payload carries only `libadrenotools_gamescope.so` | [doc] | report 24, section 2 and Sources | link 16 (answers O16.5; adds to D16.23) |
| WLD3 | imagefs has `usr/lib/libcrypto.so → libcrypto.so.3` (OpenSSL 3.6.0-dev, without `OpenSSL_add_all_algorithms`); the launcher's `LD_LIBRARY_PATH` puts `imagefs/usr/lib` before `/system/lib64`; BoringSSL exports that name as an empty function | [doc] | report 24, section 2 | link 16 |
| WLD4 | `gn-vkshim` (`GameNative/gamenative-drm` at `38a73dc`, `icd_shim/src/lib.rs`) opens `libadrenotools.so` by bare name, falls back to the payload's driver when that fails, and reads no `WRAPPER_VMEM_MAX_SIZE` | [doc] | report 24, section 2 | link 12 |
| WLD5 | LARP (`larpcity/larp` at `7a30928`, `crates/larp-loader/src/hooks.rs`, `KNOWN_ENDS`): rva `0x4dcbc9d` of build `b99f876b74d4a77f` is "the title could not set up the default playback device, went on without an audio output, and one of its audio command buffers filled" | [doc] | report 24, sections 1 and 4 | link 16 |
| WLD6 | The run on Wine 7032 ended with `0x80000003` at `larp-image-b99f876b74d4a77f.dll+0x4dcbc9d`, thread 392, 51.1 s in; the title's crash log showed frame 82 and pools at 0/0 | [F7] (as quoted) | report 24, section 2 | link 16 |
| WLD7 | LARP's `spatial_fallback.rs` logs, on its error output only, `audio: spatial init failed on default endpoint` with `failing_step` and `hresult` (the steps: `Activate(ISpatialAudioClient)`, the format enumerator, `GetCount`, `GetFormat(0)`, `IsAudioObjectFormatSupported`, or stream activation), then retries with stereo forced and on other playback devices. LARP has no log file for these lines | [doc] | report 24, section 4 | link 16 |
| WLD8 | Wine's `ISpatialAudioClient` (`dlls/mmdevapi/spatialaudio.c` at `a23e5548d1`): one 48 kHz mono float object format, no dynamic objects, `GetNativeStaticObjectTypeMask` not implemented, `ActivateSpatialAudioStream` refuses several parameter shapes | [doc] | report 24, section 4 | link 13 |
| WLD9 | Wine (`dlls/kernelbase/process.c`, `console.c`): a console program started by a window program gets `CONSOLE_HANDLE_ALLOC`; `alloc_console` starts `conhost.exe` and replaces stdout and stderr with the console's unless the parent set `STARTF_USESTDHANDLES`. GameNative starts games through `explorer /desktop` and `winhandler.exe`, both window programs | [doc] | report 24, section 2 | link 13 |
| WLD10 | F7 Wine patch 0029 (7033, prerelease `f7-proton-11.0-2-arm64ec-7033-run175`, SHA-256 `80f368fc…857e`): with `WINE_F7_CONSOLE_LOG` set, such a program's stdout and stderr are appended to that file (append-only handle, inherited by children); unset, nothing changes. 0001–0029 apply on `a23e5548d1` | [doc] | kit/wine/README.md | link 13 |
| WLD11 | GameNative F7 patch 0089 (1.4.4, versionCode 33): the rebuilt wrapper archives by default, SHA-256 checked; a loader check at every start; `libf7vkcap.so`, a Vulkan layer written into the container's implicit-layer folder in Gamescope sessions, caps device-local heaps at Max Device Memory for game processes and writes one `F7 vkcap` line per process; the summary shows the last whole crash report and `guest-stdout.log` | [doc] | report 24, section 3; kit/gamenative | link 16; link 17 |
| WLD12 | GameNative puts its own implicit Vulkan layers (Fossilize, lsfg-vk) into `<container>/.local/share/vulkan/implicit_layer.d`, and its LsfgVkManager notes that Gamescope's own processes load layers from there too | [doc] | report 24, section 2 | link 16 |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| WLL1 | The shim's failure is the 27 Nov loader's `libandroid.so` dependency meeting the container's `libcrypto.so`; the fix is the rebuilt archive, not a shim change. **Replaces SYL2**, which held that the fault "does not show here" | WLD1, WLD2, WLD3, WLD4, SYD7 | link 16 |
| WLL2 | The X11 path in the F7 app uses the same loader file under the same library path, so it most likely failed the same way and ran the phone's own driver [inferred]; no F7-app log shows a picked Turnip loading. Runs in the official 1.4.1 (D8.27) used an older archive and are untouched | WLD2, WLD3, D16.23 | link 16; link 12 |
| WLL3 | No driver, heap or VKD3D change gets past the breakpoint: it is the game running without a sound output. The next fix is in Wine's spatial audio [inferred], chosen by the failing step | WLD5, WLD6, WLD7, WLD8 | link 13 |
| WLL4 | LARP's warnings and crash reports never reached any log before 7033, because they go to the console Wine made; `F7 context:` lines did, as Wine's own debug output goes to the Unix side | WLD7, WLD9, WLD10 | link 13 |

## Open items

| ID | What it needs | What we expect, and why |
|---|---|---|
| WLO1 | One start of the runner on Wine 7033 with app 1.4.4, then Export AI Diagnostics: section 4's `F7 vkcap` line, "What console programs printed" | The `F7 vkcap` line names the picked Turnip (WLL1; #2562 was made for this failure on Samsung phones). The same breakpoint (WLL3), now with `audio: spatial init failed on default endpoint` and its `failing_step`; most likely a step Wine does not implement or refuses (WLD8). If no `F7 vkcap` line comes, the phone's loader did not take the layer and the trace says so |
| WLO2 | The failing step and HRESULT from WLO1 | They decide an F7 Wine patch to `mmdevapi`; not built before the line is read |
