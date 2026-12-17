# 15 Dec: the crash at `ntdll.dll+0xDBC08` is Wine's context conversion; F7 Wine 0027 and GameNative F7 0088

Facts from [report 23](../../research/23-xstate-context-fault/README.md), in the chain's form. Staged, not in the chain. IDs use an XS prefix (XSD data, XSL logic, XSO open items).

**Result first.**
- The fault the spec read as `RtlEnterCriticalSection(NULL)` is Wine's `context_x64_to_arm` reading a NULL AVX block; upstream Wine fixed it in `7e383fdb`.
- The bad context comes from LARP's stack walkers copying a context that FEX marked as holding AVX state; F7 Wine 0028 (7032) makes the unwinder ignore that state, as x64 Windows does, and 0027 adds the fault's callers to the event log; GameNative F7 patch 0088 gathers LARP's own logs into the session folder.
- LARP's mesh-shader gate and its ray-tracing gate are separate, so the driver under Gamescope and the ray-query stub each matter.
- Built and checked at the desk; not run on the phone.

## Data

| ID | Data | Label | Source | Belongs to |
|---|---|---|---|---|
| XSD1 | The spec's minidump of the FSR runner's crash on 7030: thread 396, `0xC0000005` reading `0x20` at `ntdll.dll+0xDBC08` (timestamp `0x6B20784C`), RCX, RBX, RSI, R9, R15 = 0, caller `vodka.exe+0x84EF8C`. The dump is not in the repository | [F7] (as quoted) | report 23, section 2 | link 13 |
| XSD2 | 7030's `aarch64-windows/ntdll.dll` (ARM64X, timestamp `0x6B20784C`): 0xDBC08 is in the ARM64EC range (0x81004–0xEBC54), `ldp q1, q0, [x0, #0x20]` right after `bl RtlLocateExtendedFeature` with feature 2 (AVX) on the `CONTEXT_EX` at context + 0x4D0, inside the inlined `context_x64_to_arm`; `RtlEnterCriticalSection` is at 0x6DBD0; RCX is `x0` in ARM64EC | [doc] | report 23, section 2 | link 13 |
| XSD3 | Upstream Wine `7e383fdb` (6 Nov 2026, "ntdll: Support CONTEXT_XSTATE in context_x64_to_arm") checks the XSTATE area and zeroes the upper halves instead of reading NULL; GameNative's Wine base `a23e5548d1` predates it | [doc] | report 23, section 1 | link 13 |
| XSD4 | F7 Wine patch 0027: in `context_x64_to_arm`, a NULL AVX block leaves the upper halves zero and writes `F7 context: CONTEXT_XSTATE without an AVX block (…)` once; `exception.unhandled` gains `frames` (frame-pointer chain, up to 16) and `stack` (first 12 module addresses above SP); the `f7` mark is 27. 0001–0027 apply on `a23e5548d1` | [doc] | report 23; kit/wine/README.md | link 13 |
| XSD5 | LARP (`larpcity/larp` at `7a30928`, `crates/larp-gpu/src/host.rs`): `mesh_shaders_supported` (`MeshShaderTier` and shader model 6.6) and the `SV_Barycentrics` check refuse a GPU with exit 78 whatever `LARP_ALLOW_NO_RT` says; `require_ray_queries` refuses a GPU without DXR unless `LARP_ALLOW_NO_RT`, then warns "host device: no DXR, run anyway" | [doc] | report 23, section 3 | link 15 |
| XSD6 | LARP's logs: `crashes.log` in `<LARP_DATA_DIR>\<title id>\`, `stalls.log` in `LARP_DATA_DIR` (only when set), `play.log` in `Larp\logs\`, dumps in `<title id>\temp`; no `.crash.log` in its source | [doc] | report 23, section 4 | link 16 |
| XSD7 | GameNative F7 patch 0088 (1.4.3, versionCode 32): at each session's end copies LARP's logs into the session folder's `runner/`, keeps a stale dump before `F7 larp` deletes it, and adds "Runner logs" (host device lines, refused-work lines, last 40 WARN and ERROR lines) and `frames`/`stack` lines to ai-summary.md section 4 | [doc] | report 23, section 4; kit/gamenative | link 16 |
| XSD8 | FEX-2611.1 (`Source/Windows/ARM64EC/Module.cpp`, `StoreStateToPackedECContext`) sets `CONTEXT_ARM64_FEX_YMMSTATE` on every context it hands Wine when it reports AVX2; the flag came in FEX `b659701ce` (Aug 2024) and left upstream in `15f30601b` (11 Nov 2026). GameNative's FEX series applies on FEX-2611.1 (`gamenative/UPSTREAM`) | [doc] | report 23, section 3 | link 13 |
| XSD9 | Wine on ARM reports AVX as enabled (`init_xstate_features`: x87, SSE, AVX, 0x340 bytes, no compaction); its ARM64EC dispatcher turns the FEX flag into `CONTEXT_XSTATE` with a full extended area; `RtlLocateExtendedFeature2` returns NULL for AVX only when the context's area is under 0x140 bytes | [doc] | report 23, section 3 | link 13 |
| XSD10 | LARP copies an exception's `CONTEXT` by value and calls `RtlVirtualUnwind` on the copy in `writers.rs` `fault` (guard faults, diagnostics feature only) and `crash.rs` `unwind_into` (TLS watch, crash reporter); its `crash_dump.rs` clears the XSTATE flag on its own copy | [doc] | report 23, section 3 | link 13 |
| XSD11 | In 7030's `ntdll.dll` the x64 unwinder (0x1800DA7DC, called by `RtlVirtualUnwind` at 0x1800DBC58) calls the conversion at 0xDB994 (fault at 0xDBC08), the ARM unwinder, then the reverse conversion, which stores through the same lookup (0x1800DAA88) | [doc] | report 23, section 3 | link 13 |
| XSD12 | F7 Wine patch 0028: `RtlVirtualUnwind2`'s ARM64EC path leaves the AVX area out both ways and restores the caller's flags (`F7 context: unwinding a CONTEXT_XSTATE context …` once); `context_arm_to_x64` never writes through NULL. 0001–0028 apply on `a23e5548d1` | [doc] | kit/wine/README.md | link 13 |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| XSL1 | The crash is not a NULL lock but Wine's conversion of an x64 context marked `CONTEXT_XSTATE` with no AVX block; it is a Wine bug, fixed upstream after F7 Wine's base | XSD1, XSD2, XSD3 | link 13 |
| XSL2 | **Replaced by XSL4.** Was: with 0027 the same context no longer faults in ntdll; whether the game then goes on is unknown, as why its context lacked AVX is unknown (FEX reporting no AVX is one possibility [inferred]) | XSL1, XSD4 | link 13 |
| XSL3 | Mesh shaders and ray queries are separate gates in LARP: the stub (RQD3) answers only the second; the first needs a driver with mesh shaders loaded under Gamescope, which the passed-over Banners-AIO is; that Gamescope's own Turnip has none is the spec's word [report] | XSD5, RQD3, D12.74, RQD2 | link 15; link 12 |
| XSL4 | The context lacked an AVX block because a LARP stack walker unwound a by-value copy of an exception context that FEX had marked as holding AVX state; Wine's unwinder trusted the flag. With 0027 alone the same walk would most likely fault in the reverse conversion, writing [inferred]; 0028 removes both, as x64 Windows' unwinder ignores the AVX state | XSD8, XSD9, XSD10, XSD11, XSD12 | link 13 |

## Open items

| ID | What it needs | What we expect, and why |
|---|---|---|
| XSO1 | One start of the FSR runner on Wine 7032 with the 0088 APK: `wine-console.log` for `F7 context:`, ai-summary.md section 4 for `frames` and "Runner logs" | No fault at `ntdll.dll+0xDBC08` or near 0xDAA88 (XSL4); `F7 context: unwinding …` once if LARP walks a stack. What made it walk (a guard fault, a TLS watch hit, or a crash it reports) shows in its own logs; the `host device` lines say whether LARP saw mesh shaders on the driver Gamescope loaded |
