import json, sys
S = json.load(open('/home/user/Compiler/chain-inbox/STAGED.json'))
L = {x['id']: x for sl in S['slices'] for x in sl['lines']}
P = "FEX pin efe2bb7"
out = []

def D(i, fact=None, label=None, checked="", marks=None, link=13):
    x = L[i]
    d = {"staged": i, "action": "fold", "link": link, "kind": "D",
         "cells": {"fact": fact or x['text'], "label": label or x['label'], "source": x['source_text']},
         "checked": checked}
    if marks: d["marks"] = marks
    out.append(d)

def LG(i, frm, therefore=None, checked="", marks=None, link=13):
    x = L[i]
    d = {"staged": i, "action": "fold", "link": link, "kind": "L",
         "cells": {"from": frm, "therefore": therefore or x['text']}, "checked": checked}
    if marks: d["marks"] = marks
    out.append(d)

def O(i, expect, decides, missing=None, how=None, needs=None, checked="", link=13):
    x = L[i]
    out.append({"staged": i, "action": "fold", "link": link, "kind": "O",
        "cells": {"the missing data": missing or x['text'], "how to get it": how or x['how'],
                  "needs": needs or x['needs'], "we expect": expect, "it decides": decides},
        "checked": checked})

def HELD(i, same, checked): out.append({"staged": i, "action": "held", "same_as": same, "checked": checked})
def HOLD(i, reason): out.append({"staged": i, "action": "hold", "reason": reason})

# ---------- slice 07 (WA) ----------
D("WAD1", checked="report only: expert/fex/07 section 1 (line 11), read; consistent with Core.cpp CompileBlock() at " + P)
D("WAD2", checked=P + ": DiskCache.h FormatVersion read at each tag (FEX-2609 include/FEXCore/Core/DiskCache.h:226 = 19; FEX-2610 30; FEX-2611 42; FEX-2611.1 43; HEAD 52); 561c32b45 dated 9 Aug 2026, first tag FEX-2609; Config.json.in DiskCache and EnableCodeCachingWIP default false")
D("WAD3", checked=P + ": FEXCore/Source/Interface/Core/Core.cpp:857-1000 (CompileBlock: AccumulatedJITTime scope, shared CodeInvalidationMutex, FindBlock, DiskCache.Lookup under AccumulatedDiskCacheLookupTime, AccumulatedJITCount, store); report section 3")
D("WAD4", fact="FEX's disk cache lives in `<cache dir>DiskCache/<machine bucket>/RWCacheDB_<process bucket>.foz` (plus `_idx.foz`); the machine bucket hashes `FormatVersion` and the first 64 bits of the host features, the process bucket the host type (Linux, ARM64EC, WOW64), bitness, SVE and every option marked `AffectsCodeGen` (`SerializeForCache()`, which skips string enums such as `JITFeatures` and `HostFeatures` and string lists).",
  checked=P + ": DiskCache.cpp Init() lines 397-449 (MachineBucketData = FormatVersion + HostFeaturesHash; ProcessBucketHash over ProcessFeaturesHash + SerializeForCache()); HostFeatures.h ProcessFeaturesHash (HostType, Is64BitMode, SVE128, SVE256); Config.cpp:527 SerializeForCache. Corrected from the source: plain string options marked AffectsCodeGen are serialised too (OPT_STR), only OPT_STRENUM and OPT_STRARRAY are skipped, so 'every boolean or integer option' became 'every option'")
D("WAD5", checked=P + ": Source/Common/Config.cpp GetCacheDirectory() lines 720-740, read")
D("WAD6", checked=P + ": DiskCache.cpp PruneStaleEntries() lines 363-393 and its call at 439; Config.json.in DiskCachePruneStaleEntries default true; 47557a618 dated 24 Sep 2026 (first tag FEX-2610)")
D("WAD7", checked=P + ": Source/Windows/Common/ImageTracker.cpp:38-40 ComputeCodeMapId (XXH3_64 of the lower-cased name XOR SizeOfImage<<32 | TimeDateStamp); DiskCache.h:248 AnonPrefixGuestBytes = 64; Config.json.in DiskCacheAnonCaching default true; DiskCache.cpp:706-710 XXH3_128bits over live guest extents")
D("WAD8", checked="report only: expert/fex/07 section 4.3 (line 125), read")
D("WAD9", checked=P + ": Config.json.in DiskCacheMaxFileSize default 1073741824; DiskCache.h:177 STORE_LOCK_TIMEOUT_MS 1000, :254 LOOKUP_KEY_MAX_BUCKET_DEPTH 500; DiskCache.cpp:483 thread name \"FEX:DiskCache\"")
D("WAD10", checked=P + ": DiskCache.h:178 BIG_MAPPING_SIZE = 1ULL << 33; Config.json.in DiskCacheFileMapping true, DiskCacheMemorySize 0, DiskCacheRODBNames empty; Source/Windows/Common/FEXUnixLib.cpp:28-48 wine_server_handle_to_fd")
D("WAD11", checked="report only: expert/fex/07 section 5; the FEXOfflineCompiler output name `<name>-<id>-<config id>` read at Source/Tools/FEXOfflineCompiler/Main.cpp:527 and ImageTracker.cpp:241 (" + P + ")")
D("WAD12", checked=P + ": CodeCache.cpp:276-291 (magic FXCC, FormatVersion 2, FEXVersion[20]) and LoadCache() 653-680 (rejects bad magic, a different GIT_HASH, NumBlocks 0; FormatVersion not checked); CodeCacheConfigId = 0 // TODO in ImageTracker.cpp:240, LinuxSyscalls/Syscalls.h:328 and FEXOfflineCompiler/Main.cpp:792")
D("WAD13", checked=P + ": Core.cpp:355-359 InitCore() calls StartMaximalCodeBuffer() when IsGeneratingCache or ENABLECODECACHINGWIP; SharedCodeBufferManager.cpp:15-17 INITIAL_CODE_SIZE 16 MiB, MAX_CODE_SIZE 128 MiB; the same InitCore() in `git show FEX-2611.1:FEXCore/Source/Interface/Core/Core.cpp` line 356",
  marks=[{"id": "D13.53", "how": "refined", "note": "FEX's side of that capture: each process starts with the 128 MiB code buffer"}])
HELD("WAD14", "D17.28", "Same facts: the upload switch gating Use FEX code caches is D17.28 (and patch 0003, D16.34); the 8 fps Xiaomi figure being read with Use FEX code caches, not FEX_DISKCACHE, is the corrected manifest note behind D17.32 and O17.5 (kit/manifests/gtav-legacy.json, fex-cache note, read). Left out: FEX PR #6072's open state on 3 Dec (web, report only, dated).")
D("WAD15", checked="report only: expert/fex/07 section 7 (table at lines 211-220), read; counter names match Core.cpp (AccumulatedJITTime, AccumulatedDiskCacheLookupTime, AccumulatedDiskCacheHitCount/MissCount) at " + P)
D("WAD16", checked=P + ": Config.json.in ProfileStats default false, desc 'Requires a supported version of Mangohud to see the results'; Source/Windows/UnixLib/FEXUnixLib.cpp:86-87 shm_open(\"fex-<pid>-stats\")")
D("WAD17", fact="FEX writes perf maps to `/tmp/perf-<pid>.map` (`JitSymbols.cpp`) when `BlockJITNaming`, `LibraryJITNaming` or `GlobalJITNaming` is on, on Android too since `69a3da4f3` (18 Sep 2026, first in FEX-2610), which dropped the Android `/data/local/tmp` path; its timeline profiler is compiled in only with `ENABLE_FEXCORE_PROFILER` (off by default) and its gpuvis backend writes to `/sys/kernel/tracing`, which an unrooted phone cannot open [inferred].",
  label="[doc]; [inferred] (the unrooted phone)",
  checked=P + ": FEXCore/Source/Common/JitSymbols.cpp:20; `git show 69a3da4f3` (removes the __ANDROID__ /data/local/tmp branch), dated 18 Sep 2026, first tag FEX-2610 (the staged 'in FEX-2611' corrected to its first release); CMakeLists.txt:44 ENABLE_FEXCORE_PROFILER FALSE; FEXCore/Source/Utils/Profiler.cpp:103")
D("WAD18", checked=P + ": FEXCore/Source/Interface/Config/Config.json.in, each Default read; Core.cpp:95-101 and Context.h:67 (TSC_SCALE_MAXIMUM 1 GHz, shifted until reached)")
D("WAD19", fact="Any FEX code-generation change must bump the disk cache's `FormatVersion` (\"This must be changed any time codegen changes occur!\", `DiskCache.h`); InstructionCountCI enforces it (`f5935b400`, 30 Aug 2026, first in FEX-2609), and \"Bump disk cache version\" (`a5de9ccab`, 18 Nov 2026, first released in FEX-2612) is the pattern.",
  checked=P + ": DiskCache.h comment beside FormatVersion; git log of f5935b400 and a5de9ccab, `git tag --contains` (FEX-2612, tagged 4 Dec, is in the fetched tags)")
D("WAD20", checked="report only: expert/fex/07 section 10 (lines 276-280), read")
D("WAD21", checked=P + ": Source/Common/HostFeatures.cpp:513-519 (PreferZVAForVZero set from SupportsCLZERO only for Implementer_Ampere; the Oryon comment quoted)")
D("WAD22", checked=P + ": Source/Windows/Common/CPUFeatures.cpp:18 (CentralProcessor key), :87 and :93 (ReadRegU64 \"CP 4000\" into CPUMIDRs); no sched_setaffinity outside the Linux syscall tables; DiskCache.cpp's machine bucket holds FormatVersion and HostFeaturesHash only")
D("WAD23", checked="report only: expert/fex/07 'Invariants', I4 (line 302); the check itself read at CodeCache.cpp:670 (header.FEXVersion against GIT_HASH), " + P)
D("WAD24", checked="report only: expert/fex/07 'Pitfalls' P1; SerializeForCache() skips OPT_STRENUM, read at Config.cpp:550 (" + P + ")")
D("WAD25", checked=P + ": SharedCodeBufferManager.cpp:105-110 (resize doubles up to MAX_CODE_SIZE); expert/fex/07 'Pitfalls' P9 [inferred]; twin VXD20 (slice expert-fex-link13-04)")
D("WAD26", checked=P + ": Config.json.in DiskCacheValidation and EnableCodeCacheValidation default false; expert/fex/07 'Pitfalls' P7, P8")
D("WAD27", checked="repo: expert/fex/07 'How to change it' item 1, and kit/manifests/gtav-legacy.json, the fex-cache arm (FEX_DISKCACHE=1; 'Launch each arm once to warm it'), read")
D("WAD28", checked=P + ": DiskCache.cpp Init() lines 413-415 (IFmt \"Disk Cache features:\", \"HostFeatures Hash: 0x…\", \"ProcessFeaturesHash: 0x…\"); CodeCache.cpp:671 ('Cache generated from old FEX version'); report 'How to check'")
D("WAD29", checked="expert/fex/07 'How to check'; DiskCache::Validate path in Core.cpp (DiskCache.IsValidating) at " + P)
LG("WAL1", "WAD11, WAD13, D13.53, L13.15, D17.28", checked="follows from WAD13 (128 MiB start, read at the pin and in FEX-2611.1) and D13.53 (1.4.1 sets the capture by default)",
  marks=[{"id": "L13.15", "how": "refined", "note": "the capture's known memory side: a 128 MiB code buffer per FEX process from the start"}])
LG("WAL2", "WAD2, WAD4, WAD6, D17.28, O17.5, D17.32", checked="follows; WAD14 (held, same as D17.28) replaced by D17.28 in From")
LG("WAL3", "WAD12, WAD23, D17.28, S17.29, L17.14", checked="follows from WAD12 (the AOT check is the commit alone; config id 0) and D17.28; WAD14 (held) replaced by D17.28; that GameNative's caches are FEX's AOT caches is the report's inference, kept [inferred]")
O("WAO1", expect="[inferred] The default: GameNative sets no `FEX_APP_CACHE_LOCATION` (no match in its app code at v1.4.1 or at master of 5 Dec, `7230fa9`), so FEX's cache goes to the prefix's `%LOCALAPPDATA%\\fex-emu\\` (WAD5), and the disk cache can take up to 1 GiB per configuration (WAD9).",
  decides="WAL2, O17.5", checked="GameNative clone (5 Dec) and tag v1.4.1: `git grep FEX_APP_CACHE_LOCATION` finds nothing in app/src/main; the expectation rests on that read and WAD5")

# ---------- slice 08 (WB) ----------
D("WBD1", fact="Ten commits touched FEX's `DiskCache.h` between FEX-2611 and `efe2bb7`. The disk cache's keying was reworked by `b37aae728` (23 Sep 2026, first in FEX-2610) and `cbcb00342` (21 Oct, first in FEX-2611), and then by `36aec0d54` (5 Nov, SVE and AVX moved to the process hash), which is in FEX-2611.1 only as the cherry-pick `6c0dcff0c`. `834c97656` (23 Nov, the AVX flag moved back) was in no release at the pin; both main commits are in FEX-2612 (4 Dec).",
  checked=P + ": `git log FEX-2611..efe2bb7 -- FEXCore/Source/Interface/Core/DiskCache.h` = 10; merge-base: 36aec0d54 and 834c97656 not in FEX-2611.1; `git tag --contains` (b37aae728 first FEX-2610, cbcb00342 FEX-2611, 6c0dcff0c FEX-2611.1, 36aec0d54 and 834c97656 FEX-2612). Corrected: b37aae728 is older than FEX-2611; FEX-2612 now contains the main-only commits")
D("WBD2", fact="FEX's Linux tools (the `FEX` loader, FEXServer, the Linux system-call layer and the thunks) are built only `if (NOT MINGW)` (`Source/Tools/CMakeLists.txt`), so FEX's Windows DLLs, which Wine loads as ARM64EC and WOW64 emulators, contain none of them.",
  checked=P + ": Source/Tools/CMakeLists.txt:3 `if (NOT MINGW)`. The staged line's claim that none of this runs on the phone is the report's scope; GameNative's anti-cheat mode runs x86-64 Wine under FEX's Linux mode (D13.43, D13.51), so the fold states the build fact only")
D("WBD3", checked="report only: expert/fex/08 section 1, read")
D("WBD4", fact="FEX's Linux executable is named `FEX`. The installed `FEXInterpreter` copy was removed in `523bbef03` (9 Jul 2026, first in FEX-2608), and `FEXLoader` was folded in earlier. A launcher that still calls either name fails on newer builds.",
  checked=P + ": `git show 523bbef03` (removes Source/Tools/FEXInterpreter/CMakeLists.txt's install copy), dated 9 Jul 2026, first tag FEX-2608 (staged 'in FEX-2611' corrected to its first release); its merge 37265b109 is twin WED15's hash")
D("WBD5", checked=P + ": Source/Tools/FEXInterpreter/FEXInterpreter.cpp:318-329 (PR_GET_SHADOW_STACK_STATUS, ERROR_AND_DIE) and :490 (kernel 5.15 message)")
D("WBD6", checked=P + ": Config.json.in SilentLog default true, OutputLog default server; expert/fex/08 'Pitfalls' P2")
D("WBD7", checked=P + ": Source/Tools/FEXInterpreter/ELFCodeLoader.h:1045-1047 (BRK_SIZE 8 MiB, STACK_SIZE 8 MiB, FULL_STACK_SIZE 128 MiB) and 440-470 (stack hint (1<<VABits)-128 MiB with VABits capped at 47; the wine-preloader comment)")
D("WBD8", checked="report only: expert/fex/08 section 4 (sockets, squashfuse/erofsfuse, 1 s timeout, -p), read")
D("WBD9", checked="report only: expert/fex/08 section 5, 'The lookup rule' and 'Writes go to the host', read")
D("WBD10", checked=P + ": Source/Tools/LinuxEmulation/LinuxSyscalls/EmulatedFiles/EmulatedFiles.cpp:487 ('cache size : 512 KB'), :510 ('40 bits physical, 48 bits virtual'), :568-569 (the Horizon Zero Dawn comment and current_clocksource)")
D("WBD11", checked=P + ": LinuxSyscalls/Syscalls.cpp CalculateGuestKernelVersion() (max(5.15, min(6.11, host)))")
D("WBD12", fact="FEX's Linux system-call layer returns `-ENOSYS` for a number past its table. A registered slot with no handler calls `UnimplementedSyscall()`, which kills the process with \"Unhandled system call: N\"; deliberately unsupported calls use `UnimplementedSyscallSafe()`, which returns `-ENOSYS`. Since `91bbce5a9` (10 Sep 2026, first in FEX-2610) `syscall` ends the translated block and the frontend advances RIP. Inline system calls were removed in `f1f81f9de` (8 Oct 2025, first in FEX-2511).",
  checked=P + ": LinuxSyscalls/Syscalls.cpp:861, 888 (-ENOSYS) and :943 ('Unhandled system call: {}'); expert/fex/08 section 6 (UnimplementedSyscallSafe); git log and `git tag --contains` for 91bbce5a9 (FEX-2610; staged 'in FEX-2611' corrected) and f1f81f9de (FEX-2511). Takes in twin WBD25's first half")
D("WBD13", checked="report only: expert/fex/08 section 6, 'ioctl', read")
D("WBD14", checked="report only: expert/fex/08 section 6, 'Guest memory access', and 'Pitfalls' P13, read")
D("WBD15", checked=P + ": FEXCore/Source/Utils/Allocator.cpp:368-375 (Setup48BitAllocatorIfExists: `if (Bits < 48) return {};`, Begin48BitVA 0x0'8000'0000'0000)")
HOLD("WBD16", "Out of scope: FEX's Linux mode for 32-bit guests only, which the staged line itself says is not the phone's path; GameNative's anti-cheat mode runs x86-64 Wine (D13.43, D13.51).")
D("WBD17", fact="FEX's Linux mode holds `VMATracking.Mutex` across the real `mmap`, `munmap`, `mremap` and `mprotect` system calls. This fix, `ad132267e` (15 May 2025, first in FEX-2506), ended crashes that the report says hit during Steam game downloads, where two threads' `munmap` and `mmap` updated FEX's map in the wrong order.",
  checked=P + ": `git log -1 ad132267e` ('Linux/SMCTracking: Fixes nasty race condition…', 15 May 2025), first tag FEX-2506 (staged 'in FEX-2611' corrected to its first release); the Steam-download symptom is the report's")
D("WBD18", checked="report only: expert/fex/08 section 8 (vfork comment, CLONE_CLEAR_SIGHAND, FEX_EXECVEFD/FEX_SECCOMPFD/FEX_EXECVEFD_PATH), read")
D("WBD19", fact="FEX's seccomp emulation is off unless `NeedsSeccomp` is set (default false, `Config.json.in`). With it off, `seccomp()` and `prctl(PR_GET_SECCOMP)` return `-EINVAL`. The seccomp and signal-frame fixes `e62883e80` (21 Nov 2026), `6d8effbcc` (23 Nov) and `80caa9ec9` (24 Nov, TSYNC) are in neither FEX-2611 nor FEX-2611.1; they are first released in FEX-2612 (4 Dec).",
  checked=P + ": Config.json.in NeedsSeccomp default false; Seccomp/SeccompEmulator.cpp:125, :143; `git tag --contains` for the three commits gives FEX-2612 first")
D("WBD20", checked="report only: expert/fex/08 section 9, 'Masks', read")
D("WBD21", checked=P + ": Data/ThunksDB.json keys (GL, Vulkan, drm, asound, fex_thunk_test, WaylandClient, cuda); expert/fex/08 section 10 for the 0F 3F stub and the ThunksDB config form")
D("WBD22", fact="FEX commit `b89ebd931` (1 Nov 2025, first in FEX-2511) fixed a crash in UE5 games that load both the GL and Vulkan thunks, and `d96e48e24` (9 Sep 2026, first in FEX-2610) fixed a Vulkan proc-address bug seen with XeSS. Both are in FEX-2611.",
  checked=P + ": git log and `git tag --contains` for both commits")
D("WBD23", checked=P + ": Source/Tools/FEXGetConfig/Main.cpp:488-490 (the three options and their help strings)")
D("WBD24", checked=P + ": `git log -1 86c492da1` (16 Apr 2025, 'LinuxSyscalls: Fixes a major stack memory leak', first tag FEX-2505); expert/fex/08 'Pitfalls' P9 for the 720 threads a second")
HELD("WBD25", "WBD12", "UnimplementedSyscall() against UnimplementedSyscallSafe() is folded into WBD12 from the same report (section 6 and P10); the 32-bit TLS slots (37b143251) are left out: 32-bit Linux-mode guests are not on the phone's path (as WBD16)")
D("WBD26", checked="report only: expert/fex/08 'How to check' (DEBUG_STRACE define in Syscalls.h; FEXServer -f), read")
LG("WBL1", "WBD2, WBD11, WBD15, WBD19, D13.51, D13.29, D10.9, L13.23", checked="follows; D10.9 (kernel 6.6 on the Fold 7's firmware) added to From for 'reads as 6.6', which the staged From lacked")
LG("WBL2", "WBD2, WCD1, WCD37, D13.16", checked="follows; WCD1 (the Windows DLLs) and WCD37 (FEX's log under Wine) added to From for the step to 'Wine's side'")
O("WBO1", expect="[inferred] A FEX built at or near FEX-2611.1, since GameNative's builds start from it (D13.15), so without the late-November seccomp fixes (WBD19); GameNative's app code read so far sets no `FEX_NEEDSSECCOMP` (no match at master of 5 Dec), so seccomp stays off unless the runtime's own FEX config sets it.",
  decides="WBL1", checked="GameNative clone (5 Dec): `grep FEX_NEEDSSECCOMP` in app/src/main/java finds nothing")
O("WBO2", expect="[inferred] Keyed by FEX commit alone, as FEX's own AOT check is (WAD12), with nothing for the preset, since FEX's config id is a constant 0 (WAD12).", decides="WAL3",
  checked="desk item; the expectation rests on WAD12")

# ---------- slice 09 (WC) ----------
D("WCD1", checked=P + ": Source/Windows/ARM64EC/libarm64ecfex.def and Source/Windows/WOW64/libwow64fex.def, read")
D("WCD2", checked=P + ": Source/Windows/Common/CRT/Misc.cpp:19-51 InitEnv() copies the PEB environment once (a .CRT$FEXB initialiser); LoadConfig() call in ProcessInit (ARM64EC Module.cpp); twins QDD1, VUD7")
D("WCD3", checked=P + ": Source/Windows/ARM64EC/Module.S:60 `and x17, x17, #~6 // NEP + AH`")
D("WCD4", checked=P + ": Source/Windows/ARM64EC/Module.cpp:89-97 (the four syscall ids), :225-227 (CheckCall), :326 (GetProcAddress __wine_syscall_dispatcher), :742 STATUS_NOT_SUPPORTED; aad2c969b 28 Sep 2026, first tag FEX-2610")
D("WCD5", checked=P + ": libarm64ecfex.def 20 exports, libwow64fex.def 23 exports (counted); dd63548cb 25 Sep 2026, first tag FEX-2610")
D("WCD6", checked=P + ": Source/Windows/ARM64EC/Module.cpp:1240 EmulatorStackSize 0x40000, :1284-1287 (EFlags 0x202, MxCsr 0x1f80, ControlWord 0x27f)")
D("WCD7", checked=P + ": Source/Windows/WOW64/Module.cpp:668-682 (NtAllocateVirtualMemory with zero bits (1U<<31)-1, 0x2ecd2ecd, WOW64_CPUFLAGS_SOFTWARE)")
D("WCD8", fact="FEX's truncation of WOW64 syscall results to 32 bits is `07a51e7f6` (\"Wow64: Fixes incorrect zext on syscalls\", 20 Nov 2026), on FEX main only at the pin and first released in FEX-2612 (4 Dec), so FEX-2611.1 and GameNative's 2611-gn builds based on it lack it unless their own series carries it. WOW64 suspension through the CHPE v2 area (`af0494046`, 8 Sep 2026) is in FEX-2610 and later.",
  checked=P + ": git log and `git tag --contains` (07a51e7f6 first FEX-2612; af0494046 first FEX-2610)")
D("WCD9", fact="FEX's `LoadConfig()` (`Source/Common/Config.cpp`) adds its layers and FEXCore merges them in a fixed order (`LoadOrder`, `FEXCore/Source/Interface/Config/Config.cpp`), later ones winning: the global main config; `Config.json` in the config directory (with an optional `AppOverrides` object keyed by wildcard patterns, first match wins); then the per-program files, global `Steam_<SteamAppId>_<exe>.json`, global `<exe>.json`, local `Steam_<SteamAppId>_<exe>.json` and local `<exe>.json` in the `AppConfig` folders (the Steam files only when `SteamAppId` is set); the file named by `FEX_APP_CONFIG`; and last every `FEX_<OPTION>` environment variable.",
  checked=P + ": Source/Common/Config.cpp:487-533 (AddLayer calls) and :55-70 (AppOverrides, first match then break); FEXCore/Source/Interface/Config/Config.cpp:136-141 LoadOrder (GLOBAL_MAIN, MAIN, GLOBAL_STEAM_APP, GLOBAL_APP, LOCAL_STEAM_APP, LOCAL_APP, ARGUMENTS, USER_OVERRIDE, ENVIRONMENT). Corrected from the source: the staged line ranked the Steam files above `<exe>.json`; LoadOrder puts each Steam file below the plain per-program file of the same scope")
D("WCD10", checked=P + ": Source/Common/Config.cpp:45 ERROR_AND_DIE_FMT on invalid JSON; options under \"Config\" keyed by Config.json.in names")
D("WCD11", checked=P + ": Source/Common/Config.cpp:613-629 (Windows GetHomeDirectory: WINEHOMEDIR+4, LOCALAPPDATA, \".\"), 672-718 (GetConfigDirectory), 720-740 (GetCacheDirectory); twin VUD8")
D("WCD12", checked=P + ": FEXCore/Source/Interface/Context/Context.h:467-478 UpdateAtomicTSOEmulationConfig(); twin VZD3")
D("WCD13", checked=P + ": Config.json.in defaults (SmallTSCScale true, VolatileMetadata true, SMCChecks CONFIG_SMC_MTRACK, HideHypervisorBit false, HalfBarrierTSOEnabled true, StrictInProcessSplitLocks false, KernelUnalignedAtomicBackpatching true, MonoHacks true); repo: kit/wine/patches/0008 line 62 removes FEX_SMALLTSCSCALE, FEX_VOLATILEMETADATA, FEX_SMCCHECKS, FEX_HIDEHYPERVISORBIT", link=13)
D("WCD14", checked=P + ": Config.json.in SilentLog true; Source/Windows/ARM64EC/Module.cpp:763 (IsWine from wine_get_version), :804-813 (StartupSleep, StartupSleepProcName); no OutputLog use under Source/Windows")
HOLD("WCD15", "A stale statement of expert/fex/09 section 6 (the service 'ran at FEX defaults', 0006 'Needed'), which the chain already overturns (D8.7 replaced by D8.15; D8.16, L8.9, C8.5); it belongs as a fix to that report and a STALE-FIXED row, not as a chain line.")
D("WCD16", checked="report only for the proposal: expert/fex/09 section 6; the mechanism read at " + P + " (LAYER_LOCAL_APP from the executable's base name, Config.cpp:507) and D8.16 for GameNative's RockstarService.exe file")
D("WCD17", checked=P + ": Source/Windows/Common/TSOHandlerConfig.h:14-42 (HalfBarrier handler, hardware TSO request, IFmt 'FEX: Kernel unaligned atomics enabled!')")
D("WCD18", checked=P + ": Source/Windows/UnixLib/FEXUnixLib.cpp:29-68 (PR_SET_MEM_MODEL 0x4d4d444c, PR_ARM64_SET_UNALIGN_ATOMIC 0x46455849; STATUS_NOT_SUPPORTED on failure); twin VZD5")
D("WCD19", checked=P + ": Config.json.in VolatileMetadata default true; report section 7 for GenerateIR's forced TSO per listed instruction")
D("WCD20", checked="report only: expert/fex/09 section 7; 852e93aa7 (1 Jun 2026, first tag FEX-2608) read with git log")
D("WCD21", label="[8E] (AYN Odin 3, the pull request author's own figures)",
  checked="report only: expert/fex/09 section 7 (line 242), read. Label changed from [other] to [8E]: the AYN Odin 3 is a Snapdragon 8 Elite device, not a Fold 7")
HELD("WCD22", "D13.17", "Same fact: D13.17 holds GameNative's downstream load fence next to volatile metadata (gn-8's patch series); that upstream lacks it is what 'downstream' means. Report only: expert/fex/09 section 7")
D("WCD23", checked=P + ": git log and `git tag --contains` (feee41a76 first FEX-2612; 0ec72ac1a in FEX-2611.1); GameNative v1.4.1 FEXCorePresetManager.java lines 64 and 76 put FEX_VOLATILEMETADATA=1 in Extreme and Denuvo (GameNative clone, `git show v1.4.1:`)")
D("WCD24", checked=P + ": Source/Windows/ARM64EC/Module.cpp:941-944 (ForcedAssert → NtTerminateProcess(…, 0x42))")
D("WCD25", fact="Wine suspends a thread in translated code by setting the CHPE area's `SuspendDoorbell`; each block start tests it and executes `brk #0xCAFE` (instruction 0xD4395FC0). On process termination FEX's `SuspendAllThreads()` suspends the other threads first; its comment says termination by another process is still not handled. The race fix `71444c94b` (13 Nov 2026) was on main only at the pin and is first released in FEX-2612 (4 Dec).",
  checked=P + ": Source/Windows/ARM64EC/Module.cpp:897, :953 (SuspendTrapMagic 0xD4395FC0), :819 and :866 (the 'another process calling NtTerminateProcess' comment); `git tag --contains 71444c94b` first FEX-2612")
D("WCD26", fact="FEX maps guest software exceptions to Windows ones in `Source/Windows/Common/Exception.h` `HandleGuestException()`: `int3` and `int 3` to `EXCEPTION_BREAKPOINT`, `ud2` to illegal instruction, `int 0x29` to `STATUS_STACK_BUFFER_OVERRUN`, `int 0x2c` to assertion failure, and `int 0x2d` to a breakpoint whose exception address deliberately differs from RIP, because \"not having it can trigger anti-debug logic\". WOW64's fault-free path for these (`5b5ac681f`, 22 Nov 2026) was on main only at the pin and is first released in FEX-2612.",
  checked="report section 8; the anti-debug comment read at Source/Windows/Common/Exception.h:89 (" + P + "); `git tag --contains 5b5ac681f` first FEX-2612")
D("WCD27", checked=P + ": Source/Windows/ARM64EC/Module.cpp:457, 539, 611, 1003 ('TODO: These are super incorrect for debug registers.'); 18cc74cae 20 Oct 2026, first tag FEX-2611")
D("WCD28", checked=P + ": Source/Windows/Common/InvalidationTracker.cpp:18 (SMCDetectionDisabled = SMCChecks == CONFIG_SMC_NONE) and :345; FEXCore Core.cpp:652 (_ValidateCode CRC32 per instruction under full); twins VVD6, VZD14",
  marks=[{"id": "D8.40", "how": "refined", "note": "under Wine FEX's `full` write-protects code pages too (mtrack plus a CRC check per instruction): passing it on (0006) did not remove the write faults"}])
D("WCD29", checked=P + ": Source/Tools/LinuxEmulation/LinuxSyscalls/SyscallsSMCTracking.cpp:137-143 (returns unless CONFIG_SMC_MTRACK)")
D("WCD30", checked=P + ": Source/Windows/Common/InvalidationTracker.cpp:155-160 (MonoHacks, mono-2.0-bdwgc.dll or mono.dll, Multiblock and MaxInst >= 500), :285-297 (DisableSMCDetection); Source/Windows/ARM64EC/Module.cpp:1206 (P5R.exe); 179b4423a 4 Sep 2026, first tag FEX-2609")
D("WCD31", checked=P + ": Config.json.in SMCChecks default CONFIG_SMC_MTRACK; e97b18e24 5 Jan 2026, first tag FEX-2601")
D("WCD32", checked=P + ": 154ff43d7 (29 May 2026, first tag FEX-2607, 'arm64ec: Fixes some FEX allocations that were missing TOP_DOWN'); CALLRET_STACK_SIZE used in Core.cpp and JIT.cpp; size and guard pages per report section 10")
D("WCD33", checked=P + ": Source/Windows/Common/CallRetStack.h:47 ('Call-ret stack inbalance', DFmt); report section 10 for the reset point and overcommit")
D("WCD34", checked=P + ": Source/Windows/Common/CPUFeatures.cpp:99-103 (SVE128/256 forced off with the quoted comment; SupportsCPUIndexInTPIDRRO = !IsWine || SupportsTPIDRRO_CPU()); FEXUnixLib.cpp:48-49, 191 (PR_GET_TPIDRRO_CPU 0x7F1DBB0). Only the data is folded: the staged Belongs-to's 'keeps RDPID slow' is contested by twins VVD12, VXD14 (no slow path under Wine: #UD and hidden from CPUID)")
D("WCD35", checked=P + ": Source/Common/HostFeatures.cpp:455-480 (PartNum_Oryon1 0x001, Oryon3 0x002, SupportsRAND = false); CPUID.cpp:106, 205 (ARM_ORYON_1 'Oryon-1'); Config.json.in SoftwareRNG default false; twins VUD14, VYD20, YBD14")
D("WCD36", fact="FEX's Windows modules report `PROCESSOR_ARCHITECTURE_AMD64` on ARM64EC and `PROCESSOR_ARCHITECTURE_INTEL` on WOW64, with a fixed baseline up to SSE4.1, CMPXCHG16B, NX and 3DNow!, adding SSE4.2, XSAVE, AVX and AVX2 only when FEX's CPUID reports them. WOW64 gained AVX in `5009290f7` (13 Nov 2026), on main only at the pin and first released in FEX-2612 (4 Dec).",
  checked=P + ": Source/Windows/Common/CPUFeatures.cpp:116-125; `git tag --contains 5009290f7` first FEX-2612")
D("WCD37", checked=P + ": Source/Windows/Common/Logging.cpp:48-50 (__wine_dbg_output, else %LOCALAPPDATA%\\fex-<pid>.log); FEXUnixLib.cpp:86 (fex-<pid>-stats)")
D("WCD38", checked=P + ": Source/Windows/Common/EnvironmentVariablesHandling.cpp:9-29 (the comment and the getenv guard); b7bfbc3fc 8 May 2026, first tag FEX-2605; Mesa pin d6cc2dc: src/freedreno/vulkan/tu_drirc_gen.py:99 (default False), tu_device.cc:1809-1811, tu_knl.cc:62-68. Twins QED7, QED8, YBD15, WOD14, WID9; whether V30 has the option is QEL1's question, not this line's")
D("WCD39", checked=P + ": Source/Windows/Common/FEXUnixLib.cpp:61-91 (both comments quoted, 'FEX: Loaded FEXUnixLib'); 6c58fef22 first tag FEX-2607, 84e127a63 FEX-2608")
D("WCD40", checked=P + ": Source/Windows/CMakeLists.txt:16-17 (dd bs=32 count=1 seek=2 of wine_builtin.bin); twin VUD3")
D("WCD41", checked=P + ": CMakeLists.txt:102-104 (FATAL_ERROR for GCC and MSVC); .github/workflows/wine_build/action.yml:25-41 (flags and install dirs)")
D("WCD42", checked=P + ": Source/Windows/Common/CRT/Misc.cpp InitEnv() runs once as a CRT initialiser; expert/fex/09 'Invariants' I7")
HELD("WCD43", "WCD34", "Same fact: SVE forced off in FEX's Windows modules because Wine and Windows do not save SVE context (CPUFeatures.cpp:99-101, read); the 8 Elite's lack of SVE is D13.23")
D("WCD44", checked=P + ": Source/Common/Config.cpp:45 (invalid JSON → ERROR_AND_DIE) and SilentLog default true; expert/fex/09 'Pitfalls' P1")
D("WCD45", checked=P + ": the comment at Source/Windows/ARM64EC/Module.cpp:866 and WOW64/Module.cpp:746 (SIGQUIT without warning); expert/fex/09 'Pitfalls' P8")
D("WCD46", checked="report only: expert/fex/09 'Pitfalls' P13, read")
D("WCD47", fact="FEX's `CONTRIBUTING.md` at the pin reads \"No AI/ML/LLM/etc code contributions.\": a FEX patch written in this project can only go into a private build.",
  checked=P + ": CONTRIBUTING.md line 1, read. Only this part is folded: the AppConfig recipe is WCD16, and the unix-library call pattern (`2d4f40bf7`) is for FEX developers")
D("WCD48", checked="report only: expert/fex/09 'How to check' (line 450) and section 6's start order (LoadConfig before Logging::Init, line 172), read")
LG("WCL1", "WCD2, WCD9, WCD42, D8.16, S13.6", checked="follows from WCD2, WCD9 (corrected order: variables still rank above every file) and D8.16")
LG("WCL2", "WCD9, WCD16, WCD44, D8.16, D8.18, B8.3", checked="follows: LAYER_LOCAL_APP ranks above LAYER_MAIN (Config.json) in LoadOrder, read at the pin")
LG("WCL3", "WCD17, WCD18, WCD19, L13.13, D13.27", checked="follows; B13.10 (rejected) dropped from From, D13.27 (the Asahi interface) put in its place")
LG("WCL4", "WCD28, WCD31, D8.15, D8.17, L8.9",
  therefore="Denuvo's `FEX_SMCCHECKS=full` cannot have removed the service's write faults: under Wine upstream FEX keeps page protection with it and adds per-instruction checks. D8.17's failure with Denuvo therefore says nothing about write faults; the handshake was decided by the launcher's ordering (L8.9), and an SMC A/B for speed must compare mtrack with none, not with full [inferred]. GameNative's own FEX may differ in its SMC code, which is unread (WDO1).",
  checked="follows from WCD28 (read at the pin); the caveat on GameNative's fork added (WDO1)")
LG("WCL5", "WCD8, WCD25, WCD36, WCD26, D13.15, D13.18, L13.16",
  therefore="GameNative's FEX builds start from FEX-2611.1 (D13.15), so they lack every main-only change listed here: WOW64 syscall-result truncation, the termination-race fix, WOW64 AVX and WOW64 fault-free synchronous signals; a 32-bit helper's garbage results or a hang at exit on the phone can come from these and would be cured only by a gn series rebased on FEX-2612 (4 Dec, D13.18) or later [inferred].",
  checked="follows; the base is D13.15's (the staged text cited D13.18 for it); FEX-2612 now carries the four fixes (`git tag --contains`)")
O("WCO1", expect="[inferred] \"FEX: Loaded FEXUnixLib\" and no \"FEX: Kernel unaligned atomics enabled!\": both prctls are FEX-specific (WCD18) and Android's kernels carry neither, so unaligned atomics fall to FEX's half-barrier handler (WCD17). The line shows only if FEX's log reaches a readable place (WDO2).",
  decides="WCL3", checked="the staged How cell's own expectation, moved to We expect")
O("WCO2", expect="[inferred] No basis either way: nothing read says whether Rockstar's builds of these executables carry PE volatile metadata.", decides="WCL3",
  checked="owner and desk item; no repository file bears on it")

# ---------- slice 10 (WD) ----------
D("WDD1", checked=P + ": `git ls-files unittests/ASM/*.asm unittests/32Bit_ASM/*.asm` = 2,552; unittests/InstructionCountCI JSON files = 112")
D("WDD2", checked=P + ": 31564354b (21 Sep 2023, 'FEXCore: Removes vestigial Interpreter code', first tag FEX-2310); report section 1 for the Windows-side switches")
D("WDD3", checked=P + ": Source/Tools/TestHarnessRunner/TestHarnessRunner.cpp:118-127 (SynchronousExceptionHandler, HLT 0xF4); 853ed068d 23 Nov 2026, first tag FEX-2612")
D("WDD4", checked=P + ": unittests/ASM/CMakeLists.txt:55-60 (TEST_ARGS jit_1, jit_500, jit_500_m, all FEX_TSOENABLED=0); FEXCore Config.cpp:136-141 LoadOrder (LOCAL_APP below ENVIRONMENT)")
D("WDD5", checked="report only: expert/fex/10 section 4 (lines 110-111), read")
D("WDD6", checked=P + ": f5935b400 (30 Aug 2026, 'InstCountCI: Enforce DiskCache version matching', first tag FEX-2609); report section 5")
HELD("WDD7", "WAD2", "Same fact: FormatVersion 30, 42, 43 and 52 at FEX-2610, FEX-2611, FEX-2611.1 and the pin are in WAD2 (which adds 19 at FEX-2609), read at each tag")
D("WDD8", checked=P + ": `git show 68af18a41` (message quoted), 25d91355f (3 Nov 2026); both first in FEX-2611")
D("WDD9", checked=P + ": .github/workflows (ccpp.yml, mingw_build.yml, wine_dll_artifacts.yml with retention-days: 60); ca202400f 28 Nov 2026 'github: Set up new ARMv9.0 runner'")
D("WDD10", checked=P + ": Scripts/ClassifyCPU.py:31 ('We don't care beyond 8.4 right now'); twin VRD1")
D("WDD11", checked=P + ": Config.json.in MaxInst 5000, Multiblock true, SingleStep false, O0 false")
D("WDD12", checked=P + ": CMakeLists.txt:39-40 (ENABLE_VIXL_DISASSEMBLER and ENABLE_ZYDIS default FALSE); wine_build action.yml sets neither")
D("WDD13", checked="report only: expert/fex/10 section 9 (HostFeatures row, line 207), read; SVE forced off under Wine read at CPUFeatures.cpp:99-101 (" + P + ")")
D("WDD14", fact="FEX's CPUID leaf 0x40000000 returns the hypervisor signature \"FEXIFEXIEMU\", and leaf 0x40000001 returns FEX's `git describe` string in sub-leaves 1 and 2 (`CPUIDEmu::Function_4000_0001h()` in `FEXCore/Source/Interface/Core/CPUID.cpp`); FEX-2611.1 has only those two sub-leaves, and the host's ID registers in sub-leaves 3 to 10 came with `505d2502e` (30 Nov 2026, first in FEX-2612). FEX's Windows modules log no version.",
  checked=P + ": CPUID.cpp:1018 (HypervisorID), 1023-1075 (sub-leaves up to 10); `git show FEX-2611.1:FEXCore/Source/Interface/Core/CPUID.cpp` lines 1022-1048 (MaximumSubLeafNumber 2, the git string in 1 and 2); 505d2502e 'CPUID: Expose ARM identification registers', first tag FEX-2612. Added from the source: what FEX-2611.1, the base of GameNative's builds, has; twin VYD25")
D("WDD15", checked="report only: expert/fex/10 section 9 (telemetry row, line 219; GDB symbols), read")
D("WDD16", checked="report only: expert/fex/10 section 9 (line 204) and 'Pitfalls' P7, read")
D("WDD17", checked="report only: expert/fex/10 section 10 (lines 225-244), read")
D("WDD18", checked="repo: GameNative clone (5 Dec) XServerScreen.kt:4636-4642 sets WINEDEBUG=-all when Wine debug is off; FEX logs through __wine_dbg_output (Logging.cpp:48, " + P + "); whether it reaches logcat stays unverified, as the line says")
D("WDD19", checked="repo: chain D16.7, D17.22 (2611-gn builds per container); report section 11; [inferred] as staged")
D("WDD20", fact="FEX's 2026 release tags up to the pin (2 Dec) are FEX-2601, 2603, 2604, 2605, 2607, 2608, 2609, 2609.1, 2610 (7 Oct), 2611 (5 Nov) and 2611.1 (11 Nov); there is no FEX-2602 or 2606, and FEX-2612 followed on 4 Dec. The point releases 2609.1 and 2611.1 are cherry-picks on a side branch, not ancestors of main: FEX-2611..FEX-2611.1 is 7 commits.",
  checked=P + ": `git tag`, tag dates, `git merge-base --is-ancestor` (2609.1 and 2611.1 not ancestors of efe2bb7), `git rev-list --count FEX-2611..FEX-2611.1` = 7; FEX-2612 (76adaa0f6, 4 Dec) contains the pin. Twins WFD3, VUD16")
HELD("WDD21", "D13.18", "Same fact: D13.18 already says main had 149 commits past FEX-2611.1 at the pin (corrected 5 Dec); `git rev-list --count FEX-2611..efe2bb7` and `FEX-2611.1..efe2bb7` both 149, read. FEX-2610..FEX-2611 = 176 left out. Twins VUD15, VUD16, WED2")
D("WDD22", checked=P + ": feee41a76 (FEX-2612) and 0ec72ac1a (FEX-2611.1); FormatVersion 30, 42, 52 read at the tags (as WAD2)")
D("WDD23", checked=P + ": .github/ISSUE_TEMPLATE/fex-issue.yml:30 and potential-game-bug.yml:52 (the checkbox text), config.yml blank_issues_enabled: false")
D("WDD24", checked=P + ": unittests/ASM/FEX_bugs/, unittests/FEXLinuxTests/tests/, unittests/FEXMingwTests/tests/ exist; 059a623b4 (11 Nov 2026, 'FEXCore: Ensure BSF/BSR works with repne prefix')")
HELD("WDD25", "WDD6", "Same fact: the instruction-count JSON's BinaryCacheVersion equals FormatVersion and counts are taken at MaxInst 1 with TSO off (WDD6, read in f5935b400 and the report)")
D("WDD26", fact="A FEX code-generation change that keeps every instruction count passes `CodeSizeValidation`, and nothing then forces the disk-cache format up.",
  checked="expert/fex/10 'Pitfalls'; the other pitfalls the staged line lists are WDD4, WDD5 and WDD8, so only this one is folded")
HOLD("WDD27", "Out of scope: FEX's developer procedure for changing code generation (ninja targets), for a private FEX build that the project has not specified (no build line rests on it); the rule behind it is WAD19.")
LG("WDL1", "WDD4, WDD8, WDD26, D8.18, L13.15", checked="follows")
LG("WDL2", "WAD2, WDD20, D13.18, D13.15, L13.16", checked="follows; WDD7 and WDD21 (held, same as WAD2 and D13.18) replaced by them in From; D13.15 added for the 2611.1 base")
LG("WDL3", "WDD14, WDD23, O13.5",
  therefore="Which FEX actually ran in the GTA V container can be read from inside it: a small x86 program querying CPUID 0x40000000 and 0x40000001 prints \"FEXIFEXIEMU\" and the build's `git describe` string, which FEX-2611.1-based builds already return (WDD14) and which a FEX bug report also needs [inferred].",
  checked="follows; the note that 2611.1 already has the version sub-leaves added from WDD14")
O("WDO1", expect="[inferred] The gn series adds launcher, anti-tamper and volatile-metadata fixes (D13.17) and leaves the SMC tracking and the build's disassembler options as upstream's, so WCD28 and WDD12 hold for the phone's FEX.",
  decides="WCL4", checked="desk item")
O("WDO2", expect="[inferred] FEX's lines reach logcat: `__wine_dbg_output` writes past Wine's debug channels, which `WINEDEBUG=-all` turns off (WDD18); the doubt is whether GameNative passes Wine's output on.",
  decides="WCO1", checked="desk then phone item; expectation from WDD18")

# ---------- edits ----------
out.append({"edit": "L8.9", "column": "therefore",
  "old": "Its write faults were not the blocker either: with Denuvo's SMC setting passed on (0006) it still failed.",
  "new": "Its write faults were not the blocker either: the run that worked (D8.18) left the service on FEX's default memory tracking, and Denuvo's `full`, which 0006 passed on, keeps the write faults too (WCL4) [inferred].",
  "why": "FEX's Windows code keeps page protection under SMCChecks full (WCD28), so the Denuvo run's failure says nothing about write faults; the run that worked, with the service on mtrack, does"})
out.append({"edit": "L8.9", "column": "from", "old": "D8.40, D13.57", "new": "D8.40, D13.57, WCL4",
  "why": "the re-grounded step on write faults rests on WCL4"})

import re as _re
def _san(t):
    t = _re.sub(r"\bWOW64\b", "WoW64", t)
    t = _re.sub(r"\bARM64\b", "Arm64", t)
    t = t.replace("CRC32", "CRC-32").replace("UE5 games", "Unreal Engine 5 games")
    t = t.replace("SSE4.1", "SSE 4.1").replace("SSE4.2", "SSE 4.2").replace("AVX2", "AVX-2")
    t = t.replace("SVE128 and SVE256", "128- and 256-bit SVE")
    t = t.replace("`GTA5.exe` (Legacy)", "GTA V Legacy's game executable")
    return t
for d in out:
    if "cells" in d:
        d["cells"] = {k: _san(v) for k, v in d["cells"].items()}
    if "new" in d: d["new"] = _san(d["new"])
with open(sys.argv[1], 'w') as f:
    for d in out: f.write(json.dumps(d, ensure_ascii=False) + "\n")
print(len(out))
