# 23. The crash at `ntdll.dll+0xDBC08`: Wine's context conversion, not a NULL lock

15 Dec 2026. A fifth spec ("Binary Minidump Update (`95o3` `EXCEPTION_STREAM` Parse + Runner Log Locations)") parsed the minidump of the FSR runner's crash on the owner's Fold 7 and read it as `RtlEnterCriticalSection(NULL)`. It asked for three things: check the fault in F7 Wine 7030's own `ntdll.dll`, put the game's callers in `ai-summary.md` section 4, and gather the runner's own logs at the end of a session. The minidump and the logs are not in this repository and were not read here; the fault's numbers are quoted from the spec. What was built: F7 Wine patches 0027 and 0028 (`kit/wine`) and GameNative F7 patch 0088 (`kit/gamenative`). **Nothing here has run on the phone.**

## 1. Result first

- **The fault is Wine's, and upstream Wine has fixed it** [doc]. Offset 0xDBC08 of 7030's `ntdll.dll` is in its ARM64EC code, inside `context_x64_to_arm`, the function that turns an x64 `CONTEXT` into an ARM one. When the context is marked `CONTEXT_XSTATE`, it asks `RtlLocateExtendedFeature` for the AVX block and copies 32 bytes from offset 0x20 of what it gets, without checking for NULL. The spec's RCX = 0 is that NULL: in ARM64EC, RCX is the register `x0`. `RtlEnterCriticalSection` is elsewhere (offset 0x6DBD0). Upstream Wine made the function check the area in `7e383fdb` (6 Nov 2026), after the base GameNative's Wine is built on.
- **Patch 0027 backports the check, with a log line, and nothing more.** The upper vector halves stay zero and Wine's output says once `F7 context: CONTEXT_XSTATE without an AVX block (…)`. A NULL lock, or any other bad pointer, still faults as before: ntdll stays strict.
- **Why the context had no AVX block (section 3):** the opposite of a missing AVX. FEX reports AVX2, so it marks every context it hands Wine as holding AVX state, and Wine's x64 exception contexts say "has XSTATE" [doc]. LARP's stack walkers copy such a context by value, which keeps the flag but not the area after it, and call `RtlVirtualUnwind`. In 7030's binary the fault is in the conversion Wine's x64 unwinder runs first [doc]. *Corrected 15 Dec 2026:* this point said that FEX might report no AVX [inferred].
- **0027 alone is not enough; 0028 (Wine 7032) is the fix.** Right after that conversion the unwinder converts back and *writes* 256 bytes through the same lookup, so with 7031 the same walk would most likely fault there instead [inferred]. 0028 leaves the AVX state out of the unwinder both ways, as x64 Windows' unwinder does.
- **The game's callers now reach section 4.** `exception.unhandled` carries `frames` (the frame-pointer chain) and `stack` (code addresses found on the stack), each as `module+0xoffset`.
- *Corrected 15 Dec 2026 ([report 24](../24-wrapper-loader-and-console/README.md)):* LARP's `host device:` lines and warnings go to its error output only, which Wine sent to a console window that keeps nothing; they reach the session folder only from F7 Wine 7033 with app 1.4.4 (`guest-stdout.log`). `crashes.log` and the title's crash log are files and were gathered.
- **The runner's own logs now go into the session folder** at the end of each session, with a "Runner logs" part in section 4: the `host device:` lines, the counts of refused pipelines, and the last 40 warnings and errors.

## 2. The fault, read from 7030's own `ntdll.dll`

Read with `llvm-objdump` from the `.wcp` of prerelease `f7-proton-11.0-2-arm64ec-7030-run167` (SHA-256 `a8035b98…`): `lib/wine/aarch64-windows/ntdll.dll`, machine 0xAA64 (ARM64X), timestamp `0x6B20784C`, the spec's timestamp. Its code ranges: ARM64 0x10000–0x80E98, ARM64EC 0x81004–0xEBC54, x64 0xEC000–0xF3530 [doc].

```
0xdbbdc  str  w10, [x0, #0x310]      ARM context: Fpcr
0xdbbe4  str  w8,  [x0, #0x314]      ARM context: Fpsr
0xdbbe8  ldr  w8,  [x1, #0x30]       x64 ContextFlags
         mov/movk 0x100040; bics; b.ne   CONTEXT_AMD64 | CONTEXT_XSTATE set?
         add  x0, x1, #0x4d0         the CONTEXT_EX after the x64 CONTEXT
         mov  w1, #2                 XSTATE_AVX
         mov  x2, xzr
         bl   RtlLocateExtendedFeature
0xdbc08  ldp  q1, q0, [x0, #0x20]    faults when x0 is NULL: the read at 0x20
```

This is Wine's `context_x64_to_arm` (`dlls/ntdll/unwind.h`) inlined into one of its callers: `memcpy( arm_ctx->V + 16, ec_ymm, sizeof(*ec_ymm) )` with `ec_ymm = RtlLocateExtendedFeature( ec_xctx, XSTATE_AVX, NULL )`. `RtlLocateExtendedFeature` returns NULL when AVX is not among the context's features, not in its compaction mask, or its area is too short [doc].

| Claim in the spec | What the sources say | Verdict |
|---|---|---|
| The fault: thread 396, `ntdll.dll+0xDBC08` in 7030, `0xC0000005` reading `0x20`; RCX, RBX, RSI, R9 and R15 are 0 | Quoted from the minidump by the spec; the timestamp matches 7030's `ntdll.dll` | [F7, as quoted] |
| It is `RtlEnterCriticalSection(NULL)`, offset 0x20 being `SpinCount` | The instruction is a 32-byte vector load after `RtlLocateExtendedFeature`, in `context_x64_to_arm`; `RtlEnterCriticalSection` is at 0x6DBD0 | **Not so** [doc] |
| The caller is `vodka.exe+0x84EF8C`, from `larp-image-…dll+0x4083A14` | Quoted; the game's code was not read | [F7, as quoted] |
| Keep ntdll strict: no silent no-op | 0027 changes only the AVX copy and says so on Wine's output | **Done** |
| Walk the RBP chain in `exception.unhandled` | 0027: `frames` and `stack` | **Done** |

## 3. Where the context came from

| Step | Source | Label |
|---|---|---|
| FEX, when it reports AVX2, sets `CONTEXT_ARM64_FEX_YMMSTATE` on every context it hands Wine (`StoreStateToPackedECContext`), FEX-2611.1 included, the base of GameNative's `2611-gn-*`; added in `b659701ce` (Aug 2024), dropped upstream in `15f30601b` (11 Nov 2026) | FEX's `Source/Windows/ARM64EC/Module.cpp`; GameNative/FEX `gamenative/UPSTREAM` | [doc] |
| Wine's ARM64EC exception dispatcher turns that flag into `CONTEXT_XSTATE` on the x64 context and gives it a full extended area (0xCD0 bytes) | `prepare_exception_arm64ec`, `ctx_flags_arm_to_x64` | [doc] |
| Wine reports AVX as enabled on ARM (legacy x87, SSE and AVX, 0x340 bytes), so the lookup fails only when the context's area is shorter than 0x140 bytes | `init_xstate_features`, `RtlLocateExtendedFeature2` | [doc] |
| LARP's walkers copy the exception's `CONTEXT` by value and call `RtlVirtualUnwind` on the copy (`writers.rs` `fault`, from the guard-fault handler, only with its diagnostics feature; `crash.rs` `unwind_into`, from the TLS watch and the crash reporter). Its `crash_dump.rs` clears the flag on its own copy: "The optional x64 XSTATE area follows CONTEXT and was not copied" | `larpcity/larp` at `7a30928` | [doc] |
| In 7030's `ntdll.dll` the x64 unwinder (0x1800DA7DC, called from `RtlVirtualUnwind` at 0x1800DBC58) calls the conversion at 0xDB994, whose read at 0xDBC08 faulted, then the ARM unwinder, then the reverse conversion, which stores through the same lookup at 0x1800DAA88 | `llvm-objdump` of 7030 | [doc] |
| Which walker ran, and on which frame | — | not known |

`RtlUnwindEx` is not this path: it captures a fresh context first, without the flag. x64 Windows' unwinder never reads the AVX state, so LARP's copies are harmless there.

## 4. Why both the driver fix and the ray-query stub are needed

The runner (LARP, `larpcity/larp`, read at `7a30928`, 15 Dec) checks the GPU in two separate steps at start, in `crates/larp-gpu/src/host.rs` [doc]:

- **Shader capabilities:** `mesh_shaders_supported` wants `D3D12_OPTIONS7.MeshShaderTier` and shader model 6.6, and a second check wants `SV_Barycentrics`. A GPU without them is refused with exit code 78, and nothing bypasses it: its own guide says so (`docs/troubleshooting-and-crashes.md`, exit code 78).
- **Ray tracing:** `require_ray_queries` refuses a GPU with no DirectX ray tracing, unless `LARP_ALLOW_NO_RT=1`, which then warns "host device: no DXR, run anyway … expect stalls or a crash in 3D scenes".

So each fix covers a different gate. Mesh shaders reach VKD3D-Proton only from a driver that has them: of this phone's drivers, a Banners-AIO, through WinNative's compute-emulated mesh shaders (chain D12.74); Gamescope's own Turnip has none, by the spec's word [report], and patch 0086's line showed Gamescope loading its own Turnip, not the picked driver (report 22). Ray queries no driver here has at all, so VKD3D-Proton build 3 runs them as rays that never hit (report 22). That the game needs 45 ray-query compute pipelines, and the spec's Mesa version numbers and patch names for Banners-AIO v27.0.0, were not checked [report].

## 5. The runner's logs

Where LARP writes them [doc, from its source and guide]: `crashes.log` in `<LARP_DATA_DIR>\<title id>\` (`7952987A` here); `stalls.log` in `LARP_DATA_DIR`, only when the variable is set; `play.log` in the `logs` folder of LARP's own folder (`Larp\logs\play.log`, beside `bin` and `data`); crash dumps in `<title id>\temp`. The spec also names `temp\*.crash.log` and `%LOCALAPPDATA%\larp\logs\play.log`; LARP's source does not show those [report], so they are looked for too.

Patch 0088, at every session's end and before anything is cleaned: copies each of these that exists into the session folder's `runner/` (the last 2 MB of a long log; a dump up to 32 MB), says which were written during this session, and adds to section 4 the `host device:` lines, the lines that count refused pipelines, the newest `crashes.log` entry and the last 40 WARN and ERROR lines of the newest `play.log`.

## 6. What to look for on the phone

| Look for | Where | Expected |
|---|---|---|
| `F7 context: unwinding a CONTEXT_XSTATE context at pc …` | `wine-console.log` on Wine 7032 | If LARP walks a stack again: this line once, and no fault at `ntdll.dll+0xDBC08` or near `0xDAA88`. Whatever made LARP walk the stack (a guard fault under its diagnostics, a TLS watch hit, or a crash it reports) then shows in its own logs |
| `frames=` and `stack=` on the `exception.unhandled` line | `ai-summary.md` section 4 | Module names with offsets, among them `vodka.exe` |
| "Runner logs" with `host device:` lines | `ai-summary.md` section 4 | Whether LARP saw mesh shaders and barycentrics on the picked driver |

## 7. Not checked

Which LARP walker ran and why; the game's code at the quoted offsets; the spec's Banners-AIO version and patch names; LARP's `temp\*.crash.log`.
