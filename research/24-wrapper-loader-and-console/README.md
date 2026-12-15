# 24. The driver that never loaded, the breakpoint that is about sound, and the output Wine threw away

15 Dec 2026. Two task documents for an app "1.4.4" arrived after the run on F7 Wine 7032 (session `ahod`, app 1.4.3): "Fix Bionic `libcrypto.so` Shadowing Breaking `libadrenotools.so`…" and its shorter second form, "Fast Surgical Patch". Both quote the owner's Fold 7 logs; those logs are not in this repository and were not read here, so every quoted line is [F7, as quoted]. Everything else below was read at its source [doc] unless it says otherwise. Nothing in this report has run on the phone.

## 1. Result first

- **The crash is not a graphics crash.** `0x80000003` at `larp-image-b99f876b74d4a77f.dll+0x4dcbc9d` is in LARP's own table of known endings for this build of the game: *"the title could not set up the default playback device, went on without an audio output, and one of its audio command buffers filled"* [doc: `larpcity/larp` at `7a30928`, `crates/larp-loader/src/hooks.rs`, `KNOWN_ENDS`]. A different GPU driver, a smaller heap or a newer VKD3D-Proton will not get past it. What fails is the game's set-up of Windows' spatial sound (`ISpatialAudioClient`) on Wine's playback device; which step fails is not known yet (section 4).
- **The picked driver did not load because of this fork's own wrapper files, not because of the shim.** The fork's wrapper archives of 27 Nov hold a `libadrenotools.so` and a `libhook_impl.so` that list Android's `libandroid.so` as needed. Loading that inside a game process pulls in more system libraries, one of which finds the container's own `libcrypto.so` (OpenSSL 3) where it expects Android's, and the load fails. GameNative rebuilt all five archives on 4 Dec without that dependency (#2562). **App 1.4.4 makes the rebuilt archives the default for every game.** In 1.4.3 the same switch already exists: the game's menu › **Try a set-up (F7 tests)** › **Graphics parts…** › **Wrapper archives, for every game…** › *GameNative's newest*.
- **Console programs' output was thrown away by Wine, as the second document says.** The game's runner (`vodka.exe`) is a console program started from a window program, so Wine gives it a new console and its output goes to that console's hidden window. **F7 Wine 7033** (patch 0029) appends it to a file instead when `WINE_F7_CONSOLE_LOG` names one; app 1.4.4 sets that to `guest-stdout.log` in the session folder and puts its sound lines, warnings and last 60 lines into `ai-summary.md`.
- **Max Device Memory now works under Gamescope**, through a small Vulkan layer in the app (`libf7vkcap.so`), with no rebuild of GameNative's Gamescope payload. The same layer writes the line both documents asked the shim for: driver, subgroup sizes, mesh shaders, heap 0.
- **Built:** F7 Wine **7033** (prerelease `f7-proton-11.0-2-arm64ec-7033-run175`, `proton-11.0-2-arm64ec-7033.wcp`, SHA-256 `80f368fc0b5f7cdcc4ce21e5668c91af8e72a8081609184900f5400455ed857e`) and GameNative F7 **1.4.4** (versionCode 33, patch 0089; `GameNative-F7-46c1a27-app-modern-release.apk`, SHA-256 `ba2396d95e4e811431e868c25fbceec1b32132f05a8eff987ba3e4f0f276f93e`). VKD3D-Proton 3.2-f7relax3 is unchanged. 7032 still works with 1.4.4; only the console file stays empty on it.

## 2. The claims, checked

| Claim in the documents | What the sources say | Verdict |
|---|---|---|
| `gn-vkshim` logged `dlopen libadrenotools.so failed: … cannot locate symbol "OpenSSL_add_all_algorithms" referenced by "/system/lib64/libsqlite.so"` and fell back to Gamescope's Turnip (Mesa 26.2.3) | Quoted. The shim's source does `dlopen("libadrenotools.so")` by bare name and falls back to the payload's driver when it fails (`GameNative/gamenative-drm` at `38a73dc`, `icd_shim/src/lib.rs`) | [F7, as quoted]; the mechanism [doc] |
| The cause is `LD_LIBRARY_PATH`: the container's `libcrypto.so` shadows Android's | True as far as it goes. imagefs has `usr/lib/libcrypto.so → libcrypto.so.3` (OpenSSL 3.6.0-dev, no `OpenSSL_add_all_algorithms`), the launcher puts `imagefs/usr/lib` before `/system/lib64`; BoringSSL, Android's, exports that name as an empty function. That Samsung's `libsqlite.so` needs `libcrypto.so` is read only from the quoted error | [doc]; the Samsung library [inferred] |
| So fix it in the shim: pre-load Android's `libcrypto`, remove the symlink, or add a stub symbol | Not the root cause. `libadrenotools.so` is not the payload's file: it comes from the **wrapper archive** unpacked into `imagefs/usr/lib` (the payload carries only `libadrenotools_gamescope.so`). The 27 Nov archives' loader libraries list `libandroid.so` (`readelf -d` on `wrapper-20261127` and `wrapper-gamenative-20261127`); all five rebuilt archives need only `liblog`, `libdl` and `libc`. With no `libandroid.so` there is no `libsqlite.so` and nothing to shadow | **Fixed at the root instead** |
| Strip Gamescope's own library folder from the game's library path | Rejected again, as in [report 22](../22-ray-query-stub-and-dx-sync/README.md): the game finds its Vulkan shim through that folder | **Not done** |
| The shim should log driver, subgroup sizes, mesh shaders, heap 0 | Needs no shim rebuild: the layer writes it for every process | **Done, another way** |
| Clamp the heap to `WRAPPER_VMEM_MAX_SIZE` (2,048 MiB) in the shim; DXGI reported 11,327 MiB | The shim reads no such variable (source). GameNative itself puts Vulkan implicit layers (Fossilize, lsfg-vk) into the container's `$HOME/.local/share/vulkan/implicit_layer.d`, so a layer there reaches every process with no payload change | **Done, as a layer** |
| Wine 7032's fix worked; the real exception is `0x80000003` at `+0x4dcbc9d`, thread 392, 51.1 s in | Quoted. The address is LARP's known sound ending (section 1) | [F7, as quoted]; the cause [doc] |
| "Every run hits it on Frame 82 (`MEMORYINFO 0/0`, `PEDS 0/0`, `VEHICLES 0/0`)" | Quoted from the title's crash log. Pools at 0/0 fit a game that had not loaded a world yet; they do not point at memory | [F7, as quoted]; the reading [inferred] |
| `ai-summary.md` shows only the last 15 lines of `crashes.log` and the last 10 of the title's crash log | True of patch 0088. LARP writes a whole report per crash (`unix time N, process P`, the exception, `known cause:`, `what helps:`, registers, frames); its head is what matters | **Fixed** |
| `conhost.exe` (pid 304) takes `vodka.exe`'s output and discards it; 26 MB | The mechanism is Wine's: a console program started by a window program gets `CONSOLE_HANDLE_ALLOC`, `alloc_console` starts `conhost.exe` and replaces stdout and stderr with the console's (`dlls/kernelbase/console.c`, `process.c`). The 26 MB is the owner's figure | **True** [doc]; the figure [F7, as quoted] |
| Tee `vodka.exe` to `guest-stdout.log` | Done in Wine (7033) for every console program, not by wrapping the game's command in `cmd`: that would change how every game starts, untested | **Done, in Wine** |
| The `F7 graphics:` line showed a stale VKD3D name | It printed the name picked in the container while the app puts F7 build 3 over any 3.2 at every start | **Fixed**: "… as picked, run as 3.2-f7relax3" |
| "DO NOT rebuild Proton or VKD3D" (second document) | VKD3D is not rebuilt. Wine is, at the owner's later word ("do both or whatever is right"): without 7033 the console output cannot be kept at all | VKD3D kept; Wine 7033 built |

**A correction to this project's own earlier reading.** The staged line SYL2 (14 Dec) said the 27 Nov archives "already loaded V30 for GTA V on this phone's Android 16, so the rebuild's fault does not show here" [inferred]. That inference rested on runs in the *official* app 1.4.1, whose wrapper is an older archive. In the F7 app, which carries the 27 Nov set, the first line that shows a load attempt (session `ahod`) shows it failing. The X11 path uses the same `libadrenotools.so` under the same library path, so it most likely fails the same way and falls back to the phone's own driver [inferred]; no F7-app log shows a picked Turnip loading. This answers chain O16.5 (the Adreno archive does carry the entry) and makes B16.4 due; 1.4.4 does it by taking GameNative's rebuilt files instead of patching the old ones.

## 3. What 1.4.4 does (GameNative F7 patch 0089)

| Part | What happens | Where to see it |
|---|---|---|
| Wrapper archives | GameNative's rebuilt ones are fetched at the next Play (internet needed once; 1 to 6 MB per archive) and checked by SHA-256 before every use; a file that fails the check is deleted and fetched again. The 27 Nov ones stay selectable: the game's menu › **Try a set-up (F7 tests)** › **Graphics parts…** › **Wrapper archives, for every game…** | The same menu shows which set is in use |
| Loader check | At every start the app reads what the unpacked `libadrenotools.so`, `libhook_impl.so` and their kin need, and shows a notice when one needs anything outside `libc`, `libdl`, `liblog` and `libm` | `f7-launch-trace.txt`: `F7 driver loader …` |
| Shim advice | A `dlopen libadrenotools.so failed` line from the shim gets a notice that names the cause and the menu path | on screen, once per session |
| Heap cap | In a Gamescope session, the container's **Max Device Memory** is applied by the layer to every game process's device-local heaps and their budgets. Gamescope's own processes are never capped. Off: container variable `F7_VKCAP=0` | `F7 vkcap: in "…": driver "…", device "…", Vulkan x.y.z, subgroup=[a..b], mesh_shader=0 or 1, heap0 N MiB reported as M MiB (Max Device Memory)` |
| Crash report | Section 4 shows the last whole report of `crashes.log` with *known cause* and *what helps* first, the first 45 lines of the newest title crash log, and later pool lines only when their count is not zero. A known cause about sound gets a plain sentence saying it is not graphics | `ai-summary.md`, section 4 |
| Console output | `WINE_F7_CONSOLE_LOG` is set to `<session folder>/guest-stdout.log`. The file is kept under 24 MB (its first 1 MB and its last 2 MB before each trim are kept beside it). The summary shows its sound lines in full width, `host device` lines, warnings and errors, and the last 60 lines. Off: container variable `F7_CONSOLE_LOG=0` | `ai-summary.md`, section 4; the file itself |
| VKD3D label | Says what is picked and what really runs | `F7 graphics:` in the trace and the menu |

**A note on the figure.** Max Device Memory 2,048 MB is below the 2,860 MB the game was quoted as using at 61 s. If the game then refuses to allocate, try 4,096. A cap protects against a game that sizes itself by the 11,327 MiB heap; it is not known to matter for this crash.

## 4. The sound failure: what is known and what the next run will show

- LARP hooks the game's spatial-sound set-up (`crates/larp-hle/src/spatial_fallback.rs`). When it returns failure, LARP probes the playback device and logs, as a warning on its error output: `audio: spatial init failed on default endpoint` with `endpoint`, `form_factor`, `mix_format`, **`failing_step`**, **`hresult`** and `spatial_formats`. It then retries with stereo forced, and on other playback devices [doc].
- The steps it can name: `Activate(ISpatialAudioClient)`, `GetSupportedAudioObjectFormatEnumerator`, `IAudioFormatEnumerator::GetCount`, `GetFormat(0)`, `IsAudioObjectFormatSupported`, or "ActivateSpatialAudioStream or post-format setup" [doc].
- Wine has an `ISpatialAudioClient` (`dlls/mmdevapi/spatialaudio.c`) with limits: one 48 kHz mono float object format, no dynamic objects, `GetNativeStaticObjectTypeMask` not implemented, and `ActivateSpatialAudioStream` refusing several parameter shapes [doc]. Which of these the game trips over on the phone is not known.
- LARP's advice ("set Spatial sound on the playback device, Windows Settings…") is for Windows; Wine has no such setting. It also asks whether `play.log` holds `hook: audio mix lock not patched`.
- **None of these lines has been seen**, because LARP writes them only to its error output, which Wine discarded. With 7033 and 1.4.4 they land in `guest-stdout.log` and in the summary. The `failing_step` and `hresult` decide the fix: most likely a small F7 Wine patch to `mmdevapi` [inferred], not built until the line is read.

**Added 15 Dec 2026, after session `6ytd` (app 1.4.4, Banners-AIO, Wine 7033; the owner's quote, logs not read here).** The break came again with the registers LARP documents for this heading (`rax = 0x17fb0`, `rbx = 0x50`, `rsi = r8 = 0x6c0`) [doc; F7, as quoted]. LARP's source names the place: `aud_cmdbuf_write_q`, the write into an audio effect command buffer, which breaks when the buffer is full because the audio thread has stopped emptying it. The known way it stops: the mix takes the stream manager's lock and, with no output stream, returns without giving it back. **LARP has guarded that since commit `18229595` (5 Dec), first released in v1.1.3 (6 Dec):** the game then runs on without sound and warns `audio: the title found no audio output it could use`. So the next step is not a Wine patch: it is the owner's LARP version and three lines of `guest-stdout.log` (staged WLO3). An older LARP is fixed by updating it. On v1.1.3 or later, a `found no audio output` warning before the break means the guard failed (a LARP report); a successful `audio: spatial init` line and no such warning mean the audio thread stopped for another reason, and the container's Audio Driver (alsa against pulseaudio) is the A/B [inferred]. The game's code and the minidump were not read here: they are not in this session, and they never go into this repository.

## 5. What to do on the phone

1. Install **GameNative F7 1.4.4** over 1.4.3 (same key, nothing is lost).
2. In the app, import **F7 Wine 7033** and set it for the game: the game's menu › Edit container › General › Wine Version.
3. Press Play once with the internet on (the rebuilt wrapper files are fetched), let it reach the crash, then **Export AI Diagnostics**.
4. In `ai-summary.md`, section 4, read three things:
   - the `F7 vkcap` line of the game's process: the driver's name says whether the picked Turnip loaded this time;
   - under "What console programs printed": the line `audio: spatial init failed on default endpoint` with its `failing_step` and `hresult`;
   - whether `hook: audio mix lock not patched` appears.

## 6. Not checked

- Nothing here ran on the phone. Whether its Vulkan loaders load the layer from the container's folder is unproven; if no `F7 vkcap` line comes, the trace says so and that Max Device Memory was not applied.
- Whether a Banners-AIO Turnip loads with the rebuilt archives: expected, as #2562 was made for exactly this failure on Samsung phones [report], but unseen here.
- The layer was built and stress-tested on a desktop (lavapipe, with address and undefined-behaviour sanitizers); its Android build ran only in CI.
- Wine patch 0029 was compiled only in CI (build 7033), and no program has run on that build.
- The owner's logs (session `ahod`) were not read; every figure from them is as quoted.

## Sources

- GameNative `27468b677` (PR #2562, 4 Dec 2026) and the archives on its download host, read with `readelf -d` (data, not committed). SHA-256: `wrapper-20261204.tzst` `300cf9a5…8848`, `wrapper-v2-20261204.tzst` `afd8fed7…8497`, `wrapper-gamenative-20261212.tzst` `a6fb9e29…2557`, `wrapper-legacy-20261204.tzst` `c3b8a864…8981`, `wrapper-leegao-20261204.tzst` `fe5da21c…b6d2` (in full in patch 0089, `F7GraphicsRules.upstreamWrapperSha`).
- `GameNative/gamenative-drm` at `38a73dc`: `icd_shim/src/lib.rs`.
- `larpcity/larp` at `7a30928`: `crates/larp-loader/src/hooks.rs`, `crates/larp-hle/src/spatial_fallback.rs`, `crates/larp-loader/src/crash.rs`.
- GameNative proton-wine at `a23e5548d1`: `dlls/kernelbase/console.c`, `dlls/kernelbase/process.c`, `dlls/mmdevapi/spatialaudio.c`, `dlls/ntdll/unix/file.c`, `programs/cmd`.
- Chain D16.23, O16.5, B16.4, D16.50; staged SYD7, SYL2 (graphics sync), GPD2 (Gamescope payload), XSD6, XSD7 (report 23).
- A web search for the Samsung `libsqlite.so` and `OpenSSL_add_all_algorithms` pairing found no page that reports it.
