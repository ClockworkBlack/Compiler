# Report 16: sources

Every outside source was read on 14 December 2026 at the commit or tag named. Nothing here was measured on the phone; the [F7] lines in the report are the log lines the owner quoted in the task (F7 Wine 7029, `app.gamenative.f7` 1.4.1), whose files were not shared.

## Wine (`GameNative/proton-wine`)

At `a23e5548d1e4d8073f2a5a7ce5722cce05c4fda2`, the F7 patches' base.

| File | What was read |
|---|---|
| `dlls/icu/icu.spec` | 1,025 exports, every one a forward: 564 to `icuuc68.`, 461 to `icuin68.`; the DLL has no code of its own |
| `dlls/ntdll/loader.c`, `find_forwarded_export`, `load_dll`, `is_builtin_path` | The two places a forward gives up (the named library does not load; it loads and lacks the function), each with only an `ERR`; where a library found on disk is mapped; how a builtin is told from a native file (the "Wine builtin DLL" mark) |
| `dlls/kernelbase/sync.c`, `CreateFileMappingW`; `dlls/kernelbase/f7diag.c` (the fork's patch 0016) | `section.anon` is written for an unnamed section of 16 MB or more; `size_mb` is the size in bytes divided by 1,048,576 |

## Valve's Proton (`ValveSoftware/Proton`)

At `e91ca2be0df2cef4c230cbbc0b86604d73a0bbf6`, read through `raw.githubusercontent.com`.

| File | What was read |
|---|---|
| `Makefile.in`, the `icu` rules | The two prebuilt archives are unpacked into `lib/wine/icu/x86_64-windows` and `lib/wine/icu/i386-windows`, apart from Wine's own DLL folders |
| `proton`, the prefix set-up | `icuin68.dll`, `icuuc68.dll` and `icudt68.dll` are linked into the prefix's `system32` and `syswow64` at start |
| `icu/icu-6.8.2-x86_64.tar.xz`, `icu/icu-6.8.2-x86.tar.xz`, `icu/LICENSE` | SHA-256 `5fc3a5cf3af42d96f11c59db3033401ebd9488a2807175dd1931c873ca9a3387` and `baca946cfcd542ef6db86193660dfd65040673ce293ee46ad9442fdd3286b640`; each holds the three libraries; the Unicode licence. Fetched by the build workflow, never stored here |

## .NET (`dotnet/runtime`)

At the tag `v8.0.11`.

| File | What was read |
|---|---|
| `src/native/libs/System.Globalization.Native/pal_icushim.c`, lines 96–110 | On Windows: `LoadLibraryExW(L"icu.dll", NULL, LOAD_LIBRARY_SEARCH_SYSTEM32)`, then `icuuc.dll` and `icuin.dll`; a required symbol that is missing prints "Cannot get symbol" and calls `abort()` |
| `src/libraries/System.Private.CoreLib/src/System/Globalization/GlobalizationMode.Windows.cs`, lines 8–10 | `UseNls` is true when the mode is not invariant and either `System.Globalization.UseNls` / `DOTNET_SYSTEM_GLOBALIZATION_USENLS` is set or `LoadICU()` fails |
| `src/coreclr/minipal/Windows/doublemapping.cpp`, lines 15, 70–76 | `MaxDoubleMappedSize = 2048ULL*1024*1024*1024` on 64-bit; one section of that size is created with `PAGE_EXECUTE_READWRITE` and `SEC_RESERVE` |

## GameNative (`utkarshdalal/GameNative`)

At `c1dc119eeb41a19a6a1616431e0855e0124d9482`, with the fork's patches 0001–0076 applied where a line names them.

| File | What was read |
|---|---|
| `app/src/main/java/app/gamenative/utils/CustomGameImporter.kt`; `ui/model/LibraryViewModel.kt`, `importCustomGame`; `ui/screen/library/LibraryScreen.kt` | The modern flavour copies (or moves) a picked folder into `CustomGames/` file by file; no free-space check; the legacy flavour adds the folder in place |
| `app/src/main/java/app/gamenative/f7/F7Installer.kt`, `F7InstallerRules.kt` (the fork's 0065–0074) | The menu's pick armed the container for any program; the classifier's verdict was a warning; installer mode sets the strict FEX file, drops arguments and the pad, sets `WINE_F7_INSTALLER`, `WINE_F7_DETACH`, `WINE_F7_RESUME` |
| `app/src/main/java/com/winlator/container/Container.java`, line 41; `com/winlator/core/envvars/EnvVarInfo.kt`, lines 203, 239 | A new container's variables hold `TU_DEBUG=noconform` and `VKD3D_SHADER_MODEL=6_0`; the shader model has no picker outside the variable list |
| `app/src/main/java/app/gamenative/ui/component/dialog/GraphicsTab.kt`; `ui/screen/xserver/XServerScreen.kt` | **VKD3D Feature Level** (`vkd3dFeatureLevel`, default 12_1) becomes `VKD3D_FEATURE_LEVEL`; **Max Device Memory** becomes `WRAPPER_VMEM_MAX_SIZE`; **Present Modes** becomes `MESA_VK_WSI_PRESENT_MODE`; the session's top process is `explorer /desktop=shell` with `winhandler.exe`, and it ends when no Windows process that is not a helper remains |
| `app/src/main/java/com/winlator/container/ContainerManager.java`, `extractCommonDlls` | Every file of the Wine package's `lib/wine/aarch64-windows` and `i386-windows` is copied into a new prefix's `system32` and `syswow64`; an existing prefix is not refreshed |
| `app/src/main/java/app/gamenative/ui/screen/library/appscreen/SteamAppScreen.kt`, `BaseAppScreen.kt` (the fork's 0014) | The set-up switcher's entry was in the Steam screen only and for GTA V's two app IDs |

## The chain and the pool

- The chain held nothing on ICU, .NET or `DOTNET_SYSTEM_GLOBALIZATION_USENLS` (`f7 chain find icu`, `find dotnet`: no line). Used: C15.2, C15.3, D8.27 (the feature level), C14.5, L17.3 (the cap), D17.16.
- The pool (`state.json`, last run 14 Dec 2026 01:20 UTC) has nothing on ICU; its GameNative and proton-wine entries show no change to `icu` or the custom-game importer.
