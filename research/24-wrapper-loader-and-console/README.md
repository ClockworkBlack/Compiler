# 24. The driver that never loaded, the breakpoint that is about sound, and the output Wine threw away

15 Dec 2026. Two task documents for an app "1.4.4" arrived after the run on F7 Wine 7032 (session `ahod`, app 1.4.3): "Fix Bionic `libcrypto.so` Shadowing Breaking `libadrenotools.so`…" and its shorter second form, "Fast Surgical Patch". Both quote the owner's Fold 7 logs; those logs are not in this repository and were not read here, so every quoted line is [F7, as quoted]. Everything else below was read at its source [doc] unless it says otherwise. Nothing in this report has run on the phone.

## 1. Result first

- **The crash is not a graphics crash.** `0x80000003` at `larp-image-b99f876b74d4a77f.dll+0x4dcbc9d` is in LARP's own table of known endings for this build of the game: *"the title could not set up the default playback device, went on without an audio output, and one of its audio command buffers filled"* [doc: `larpcity/larp` at `7a30928`, `crates/larp-loader/src/hooks.rs`, `KNOWN_ENDS`]. A different GPU driver, a smaller heap or a newer VKD3D-Proton will not get past it. What fails is the game's set-up of Windows' spatial sound (`ISpatialAudioClient`) on Wine's playback device; which step fails is not known yet (section 4).
- **The picked driver did not load because of this fork's own wrapper files, not because of the shim.** The fork's wrapper archives of 27 Nov hold a `libadrenotools.so` and a `libhook_impl.so` that list Android's `libandroid.so` as needed. Loading that inside a game process pulls in more system libraries, one of which finds the container's own `libcrypto.so` (OpenSSL 3) where it expects Android's, and the load fails. GameNative rebuilt all five archives on 4 Dec without that dependency (#2562). **App 1.4.4 makes the rebuilt archives the default for every game.** In 1.4.3 the same switch already exists: the game's menu › **Try a set-up (F7 tests)** › **Graphics parts…** › **Wrapper archives, for every game…** › *GameNative's newest*.
- **Added later on 15 Dec, after the minidump of session `fa1u` was read (section 7):** when the game breaks, Wine has no running audio stream at all, the game's own audio thread is alive and waiting, and the runner on the phone was built on 14 Dec, so "an older LARP" is not the answer. No log says which audio call went wrong. **F7 Wine 7034** (patch 0030) writes every audio call with its result to the event log and eases one error; **GameNative F7 1.4.5** (patch 0090) shows those lines in `ai-summary.md`.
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

**Added 15 Dec 2026, after session `6ytd` (app 1.4.4, Banners-AIO, Wine 7033; the owner's quote, logs not read here).** The break came again with the registers LARP documents for this heading (`rax = 0x17fb0`, `rbx = 0x50`, `rsi = r8 = 0x6c0`) [doc; F7, as quoted]. LARP's source names the place: `aud_cmdbuf_write_q`, the write into an audio effect command buffer, which breaks when the buffer is full because the audio thread has stopped emptying it. The known way it stops: the mix takes the stream manager's lock and, with no output stream, returns without giving it back. **LARP has guarded that since commit `18229595` (5 Dec), first released in v1.1.3 (6 Dec):** the game then runs on without sound and warns `audio: the title found no audio output it could use`. So the next step is not a Wine patch: it is the owner's LARP version and three lines of `guest-stdout.log` (staged WLO3). An older LARP is fixed by updating it. On v1.1.3 or later, a `found no audio output` warning before the break means the guard failed (a LARP report); a successful `audio: spatial init` line and no such warning mean the audio thread stopped for another reason, and the container's Audio Driver (alsa against pulseaudio) is the A/B [inferred]. The game's code and the minidump were not read here: they are not in this session, and they never go into this repository. *Corrected later on 15 Dec (section 7): the minidump of session `fa1u` was then read. The runner on the phone was built on 14 Dec, so it is not an older LARP, and a Wine patch (0030, build 7034) is the next step after all: it records which audio call fails.*

## 5. What to do on the phone

1. Install **GameNative F7 1.4.4** over 1.4.3 (same key, nothing is lost).
2. In the app, import **F7 Wine 7033** and set it for the game: the game's menu › Edit container › General › Wine Version.
3. Press Play once with the internet on (the rebuilt wrapper files are fetched), let it reach the crash, then **Export AI Diagnostics**.
4. In `ai-summary.md`, section 4, read three things:
   - the `F7 vkcap` line of the game's process: the driver's name says whether the picked Turnip loaded this time;
   - under "What console programs printed": the line `audio: spatial init failed on default endpoint` with its `failing_step` and `hresult`;
   - whether `hook: audio mix lock not patched` appears.

**From 7034 and 1.4.5 (section 7):** install **GameNative F7 1.4.5** over 1.4.4, import **F7 Wine 7034** (Settings › Contents) and pick it in the game's menu › Edit container › General › Wine Version; press Play once, let it reach the break (or not), then **Export AI Diagnostics**. In `ai-summary.md` read section 1's line that starts "sound" and section 4's list "Sound, from F7 Wine's audio events".

## 6. Not checked

- Nothing here ran on the phone. Whether its Vulkan loaders load the layer from the container's folder is unproven; if no `F7 vkcap` line comes, the trace says so and that Max Device Memory was not applied.
- Whether a Banners-AIO Turnip loads with the rebuilt archives: expected, as #2562 was made for exactly this failure on Samsung phones [report], but unseen here.
- The layer was built and stress-tested on a desktop (lavapipe, with address and undefined-behaviour sanitizers); its Android build ran only in CI.
- Wine patch 0029 was compiled only in CI (build 7033), and no program has run on that build.
- The owner's logs (session `ahod`) were not read; every figure from them is as quoted.

## 7. The `fa1u` minidump, and what 7034 and 1.4.5 add (15 Dec 2026)

The owner sent the minidump of session `fa1u` (app 1.4.4, Wine 7033), `crashes.log` and eleven of the game's own crash logs, with the baseline that memory pressure and FEX's ordering settings are ruled out, and asked for the exact trigger. The files were read here and are **not in this repository** (they hold game data and an account's ID). Everything from them is [F7].

**What the files hold.**

- **The game's crash logs** all say `Frame: 82`, game state "Game Running", 23 to 49 s of running time, every streaming pool 0 of 0, no mission and no script. Their lines 46 to 106 hold no error text, no assertion and no GPU or streaming fault: the world had not loaded yet.
- **The minidump has no game code and no heap.** Its memory list is the 111 thread stacks and 256 bytes of code around each thread's current instruction, all of those inside Wine's DLLs. So the function around `+0x4dcbc9d` cannot be disassembled from it, the object at `rcx = rdi = 0x948e15328` is not in it, and the game's binaries are not in this session (and never go into this repository). The function's name and role come from LARP's source [doc]: `aud_cmdbuf_write_q`.
- **The registers say what failed.** `rax = 0x17fb0` is how much of the buffer is used, `rbx = 0x50` how much is left (0x18000 less 0x17fb0), `rsi = r8 = 0x6c0` the write that does not fit. So the buffer is 96 KiB and full [inferred from the three values; LARP documents the same three]. `rdx = 0x65427a00` points into the thread's own stack: 108 commands of 16 bytes (an opcode, a parameter number, a value, a slot number 0 to 35), nine per group, such as parameter `0x258` = 0.55 and `0x64` = 2000.0. That is one frame's set of effect parameters, written every frame; at 1,728 bytes a frame the buffer lasts about 57 frames with nothing reading it.
- **Nothing reads it because no sound stream is running.** Wine starts a thread named `audio_client_timer` at the first successful `IAudioClient::Start` (`dlls/mmdevapi/client.c`) and keeps it until the client is released. The dump has `audio_client_main` and `wine_mmdevapi_notification` but no `audio_client_timer`: no stream was started, or it failed to start, or it had been released.
- **The game's audio thread is not stuck on a lock.** Thread 720 (entry title+0x1E9_5040, LARP's name for the audio thread) is inside `Sleep(1)`, called from its own entry function, with a 5.333 ms period among its locals (256 frames at 48 kHz). No thread has a return address in the title's lock code (title+0x4D9_Dxxx). So this is not LARP's known lock leak; the audio thread is pacing itself and waiting. The title's recovery thread (title+0x1DA_8740) and a thread just before `aud_engine_init_devices_q` are both in waits.
- **The runner is new.** `vodka.exe` in the dump carries a build time of 14 Dec 2026 17:30 UTC, nine days after LARP's guard (commit `18229595`). Its crash report in `crashes.log` prints no "known cause" lines, and no stack in the dump holds an audio error code.
- **Both `winealsa.drv` and `winepulse.drv` are loaded.** mmdevapi unloads the drivers it does not pick, and winepulse asks for winealsa as its MIDI driver, so the container most likely runs **pulseaudio**, not alsa [inferred].

- **The caller chain** is in `crashes.log`: the write is called from title+0x4e52a83, that from +0x4e529c4, +0x5ab13ed, +0x21b70b1, +0x1d83996, +0x81afb9 and the function that starts at title+0x53ec000 (frame +0x53ec079, also the value in `r14`). LARP's source names none of them; it places the mixer's per-group output step at title+0x4E5_9960, in the same stretch of code as the first two callers [doc].
- **Why no file holds the bytes at the break.** LARP's crash report prints an instruction's bytes for an illegal instruction or an access violation, not for a breakpoint, and Wine's minidump writer leaves out the data segments and referenced memory LARP asks for [doc]. Upstream LARP places no patch at or near this address, and treats a breakpoint as the title's own assertion (`int3`), so the trap is most likely the game's own [inferred; the bytes were not read]. A later request (15 Dec) asked for a disassembly of the prepared image, the original program and `vodka.exe`: those three files are on the phone only and were not read.

**What that leaves.** The failed check is "the write fits in the 96 KiB audio command buffer"; it fails because the game's audio mix never empties the buffer; and on the host side no sound stream is running. Which call of the game's set-up or first updates went wrong is not in any file: Wine's audio code reports failures only on debug channels that are off. That is the one missing fact, so that is what was built.

**F7 Wine 7034 (patch 0030).** `audio.` events in `session-events.jsonl`: the driver picked, each interface asked of the device, each stream's initialize, start, stop and release, the first refused render buffers, and every `ISpatialAudioClient` and render-stream call with its parameters and result ([`kit/wine`](../../kit/wine/README.md), row 0030). One change of behaviour, a guess and labelled so [inferred]: when the device's buffer is still full, `BeginUpdatingAudioObjects` gave the game the device's `AUDCLNT_E_BUFFER_TOO_LARGE`; it now gives an update of 0 frames. A game that reads that error as a lost output drops its sound for good, which would end exactly here; if that is the cause, 7034 gets past the break by itself. `WINE_F7_AUDIO_STRICT=1` (the game's menu › Edit container › Environment › **+**) gives Wine's answer back. Built as prerelease `f7-proton-11.0-2-arm64ec-7034-run178` (`proton-11.0-2-arm64ec-7034.wcp`, SHA-256 `7c2925ddf32b7f73e4f4cc8e9f7605e3b754ae1b527f9b15b1562bf39b8b7939`).

**GameNative F7 1.4.5 (patch 0090)** puts those events into `ai-summary.md`: one line in the verdict (no stream opened, a stream never started, the first failed call, or a full device buffer) and the list in section 4.

**What the next run shows.**

| In section 4's sound list | It means | Next |
|---|---|---|
| The game gets past frame 82, and `spatial.begin` lines show `eased` above 0 | The device stopped taking sound and Wine's error ended the game's output: the easing was the fix | Find why the device stalls: A/B the game's menu › Edit container › General › Audio Driver (pulseaudio against alsa) |
| A `spatial.stream`, `spatial.client` or `client.initialize` line marked **failed** | The set-up fails at that step with that result | A fix in F7 Wine at that step |
| A `spatial.stream` that succeeded, but no `spatial.start` | The game never started its stream: it gave up between the two, most likely on a `spatial.not_implemented` or `spatial.object` line | Implement or answer that call in F7 Wine |
| `spatial.start` succeeded, then `spatial.release` before the break | The game tore its output down; the `begin` and `end` lines before it say why | From those lines |
| No `spatial.` line at all, only `device.activate` and `client.` lines | The game takes another path to sound than LARP's notes say | From those lines |

## 8. Reading the code at the break: F7 Wine 7035 and app 1.4.5 (15 Dec 2026)

A request for a read-only disassembly of the prepared image, the original program and `vodka.exe` around `+0x4dcbc9d` and its four callers arrived the same day. Those files are in the app's private folder on the phone, which this session cannot reach, so nothing was disassembled. What the sources already read say [doc; F7]: the trap is most likely the game's own `int3` (upstream LARP places no patch near the address, and calls a breakpoint "a title assertion"); the failed check is "the write fits" with 0x50 bytes free and 0x6c0 asked; the caller chain is in `crashes.log` (section 7). The exact bytes are in no file: LARP prints code bytes only for an illegal instruction or an access violation, and Wine's minidump leaves out the memory LARP asks for.

**So 7035 writes them.** F7 Wine patch 0031 follows every `exception.unhandled` event with `exception.code` events: 80 bytes before and 80 from the fault, 80 before and 16 from each caller found (the frame chain and the stack values that point into code), each as hex with its `module+offset`; `WINE_F7_CODE_AT` names more places. App 1.4.5 lists them in full in `ai-summary.md`, section 4 ("Code bytes").

**To use it** (nothing has run on the phone):

1. Install **GameNative F7 1.4.5** over 1.4.4 and import **F7 Wine 7035**; pick it for the game (Edit container › General › Wine Version).
2. Edit container › Environment › **+**: Name `WINE_F7_CODE_AT`, Value `larp-image-b99f876b74d4a77f.dll+0x4dcbc9d,larp-image-b99f876b74d4a77f.dll+0x4e52a83,larp-image-b99f876b74d4a77f.dll+0x4e529c4,larp-image-b99f876b74d4a77f.dll+0x5ab13ed,larp-image-b99f876b74d4a77f.dll+0x53ec079`. This makes the callers certain; the fault and whatever the stack scan finds are written without it. Add `vodka.exe+0x…` entries to read the runner's own code at addresses of your choosing.
3. Play to the break, then **Export AI Diagnostics** and paste section 4's "Code bytes" lines into the chat. Do not commit them: they are the game's code.

**How the bytes are read** (the first line is `role fault`; its address is `before` = 80 bytes into the hex, so byte 80 is the instruction at the fault):

| What the bytes show | It means |
|---|---|
| Byte 80 of the fault's hex is `cc`, and the bytes around it match the original program's | The game's own `int3`: its assertion. The code before it (the compare of `0x50` with `0x6c0`) says which check, and the fix is the audio path (the sound list of 7034) |
| Byte 80 is `cc` but the original program has other bytes there | `vodka.exe` or the loader put a trap there: a LARP report with the bytes, and `vodka.exe`'s patch list |
| Byte 80 is not `cc` | The report points one instruction away: the exception is raised by a call just before (a helper that traps), and the bytes before the address show it |

The comparison with the original program needs the same range read from `game_scarlett_master.exe` on the phone (for example `xxd -s <file offset> -l 160`), which the owner or a session with the phone attached can do; the file offset is the RVA minus the section's virtual-to-raw difference.

## 9. A second dump, `vodka.exe` and an incomplete upload of the game's program (15 Dec 2026, evening)

The owner uploaded a newer minidump, `vodka.exe`, and two zip files meant to hold the prepared image and the original program, with another chat's reading of the game's code. None of it is in the repository.

**The two zips cannot be opened.** Each is the last piece (7.7 MB, disk 6 of 6) of a split archive of 57.7 MB: the first five pieces (`.z01` to `.z05`) are missing, so neither 120 MB file unpacks, and the tail alone would cover only the file's last megabytes, past the code [inferred from the sizes]. The other chat's code readings (the `int3` and the size compare at the break, a gate that wants 0x400 free in every output buffer, an output thread waiting 100 ms on events) are therefore **not checked here** [lead].

**What the new dump shows [F7]** (569,525 bytes; Wine's files in it were built on 14 Dec 23:14 UTC, so it is not a 7034 or 7035 run): the same picture as section 7. The exception record is a later access violation in `ntdll` on the game's main thread, during the crash report. One thread sleeps 1 ms from title+0x1e951bb (the audio loop), one waits from title+0x43adeda (called from +0x43add8d), `audio_client_main` runs inside the PulseAudio driver's loop, and there is again **no `audio_client_timer` thread**: no stream of Wine's was ever started. No stack holds an audio error code.

**What `vodka.exe` shows [F7; doc]** (30,202,880 bytes, built 14 Dec 17:30 UTC): it carries LARP's two sound hooks for this game build (the mix's unlocking exit and the spatial-sound initializer's fallback), LARP's host list (the game's COM calls pass to the host's `ole32`, so its sound goes to Wine's `mmdevapi` with no layer of the runner's between: `crates/larp-hle/src/host.rs`, `modules/audio.rs`), and at `vodka.exe+0x85b627` a handler that only logs a breakpoint as a "first-chance exception". So the runner has no sound shim to repair, and the side to look at is Wine's sound [inferred].

**What this leaves open.** With LARP's guard in place a game with *no* output runs silent (LARP's own note), yet here the audio loop idles and the buffer still fills. The likeliest reading is that the game's output set-up succeeded on Wine and the stream then never started or never called back [inferred]; which call is missing or failed is exactly what 7034's `audio.` events record, and no such run's lines have reached this session. Nothing was built.

**Next, either of:** the "Sound, from F7 Wine's audio events" lines (or `session-events.jsonl`) of one run on F7 Wine 7034 or 7035; or all six pieces of one of the two archives (the prepared image is enough).

## Sources

- GameNative `27468b677` (PR #2562, 4 Dec 2026) and the archives on its download host, read with `readelf -d` (data, not committed). SHA-256: `wrapper-20261204.tzst` `300cf9a5…8848`, `wrapper-v2-20261204.tzst` `afd8fed7…8497`, `wrapper-gamenative-20261212.tzst` `a6fb9e29…2557`, `wrapper-legacy-20261204.tzst` `c3b8a864…8981`, `wrapper-leegao-20261204.tzst` `fe5da21c…b6d2` (in full in patch 0089, `F7GraphicsRules.upstreamWrapperSha`).
- `GameNative/gamenative-drm` at `38a73dc`: `icd_shim/src/lib.rs`.
- `larpcity/larp` at `7a30928`: `crates/larp-loader/src/hooks.rs`, `crates/larp-hle/src/spatial_fallback.rs`, `crates/larp-loader/src/crash.rs`.
- The minidump, `crashes.log` and the game's crash logs of session `fa1u` (the owner's upload; read, not kept). Wine's `dlls/mmdevapi/client.c`, `main.c`, `spatialaudio.c` and `dlls/winealsa.drv/alsa.c`, `dlls/winepulse.drv/pulse.c` at `a23e5548d1`; the 7033 build's `kernelbase.dll`, disassembled to name `Sleep`.
- GameNative proton-wine at `a23e5548d1`: `dlls/kernelbase/console.c`, `dlls/kernelbase/process.c`, `dlls/mmdevapi/spatialaudio.c`, `dlls/ntdll/unix/file.c`, `programs/cmd`.
- Chain D16.23, O16.5, B16.4, D16.50; staged SYD7, SYL2 (graphics sync), GPD2 (Gamescope payload), XSD6, XSD7 (report 23).
- A web search for the Samsung `libsqlite.so` and `OpenSSL_add_all_algorithms` pairing found no page that reports it.
