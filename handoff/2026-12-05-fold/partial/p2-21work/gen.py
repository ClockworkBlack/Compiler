import json,sys
sys.path.insert(0,'/tmp/claude-0/s/413540291416/scratchpad/p221')
from src import staged_rows
R=staged_rows()
S=lambda i: R[i][4]
FEXP="fex pin efe2bb7 (expert-src/fex)"
out=[]
def D(sid,link,fact,label,checked,source=None,marks=None):
    d={"staged":sid,"action":"fold","link":link,"kind":"D","cells":{"fact":fact,"label":label,"source":source or S(sid)},"checked":checked}
    if marks: d["marks"]=marks
    out.append(d)
def L(sid,link,frm,therefore,checked):
    out.append({"staged":sid,"action":"fold","link":link,"kind":"L","cells":{"from":frm,"therefore":therefore},"checked":checked})
def O(sid,link,missing,how,needs,expect,decides,checked):
    out.append({"staged":sid,"action":"fold","link":link,"kind":"O","cells":{"the missing data":missing,"how to get it":how,"needs":needs,"we expect":expect,"it decides":decides},"checked":checked})
def HELD(sid,same,checked): out.append({"staged":sid,"action":"held","same_as":same,"checked":checked})
def HOLD(sid,reason): out.append({"staged":sid,"action":"hold","reason":reason})
OOS="out of scope: FEX source internals for a private FEX build or for reading FEX's code, no setting, behaviour or version fact for running the games on this phone"
L14="belongs to link 14 (DXVK), outside the links this list folds into (13, 16, 17, 20); for the session's link-14 fold"

# ---------------- DATA: link 13 ----------------
D("WED4",13,"FEX's `FEXOfflineCompiler` has compiled Windows images ahead of time for the WOW64 and ARM64EC modules since `08ed4fb98` (#5546, merged 16 Jun 2026, first in FEX-2607), so every FEX-2611-based build has it; the WOW64 part of the code cache was still open upstream on 3 Dec 2026 as PR #6072 (opened 28 Oct 2026 by GameNative's author).","[doc]",
  f"src: {FEXP}, git log/tag --contains 08ed4fb98 (2026-06-16, merge of #5546, first tag FEX-2607); PR #6072 report only (expert/fex/11 sections 3.1, 6 and 7)")
D("WED6",13,"FEX's Windows modules talk to Wine's unix side only through the FEX unix library since `51c241d1f` (#5881, merged 30 Aug 2026, first in FEX-2609), which removed the old non-unixlib path; hardware TSO goes through that library (`24da43f82`, #5613, FEX-2607), and its legacy Proton path was fixed in `ebe7342d1` (#5677, FEX-2608).","[doc]",
  f"src: {FEXP}, each merge read with git log and git tag --contains (51c241d1f 2026-08-30 first FEX-2609; 24da43f82 2026-06-28 FEX-2607; ebe7342d1 2026-07-09 FEX-2608); adds dates to D13.147's loading paths")
D("WED11",13,"FEX issue #6073 (opened 28 Oct 2026, open on 3 Dec) reports an ARM64EC process hanging under thread churn with the code-invalidation `WritePriorityMutex` stuck at \"1 waiting writer\"; that mutex type took over code invalidation in `51144c99a` (#5408, merged 6 Apr 2026, first in FEX-2604), so every FEX-2611-based build has it.","[doc]",
  f"src: {FEXP}, 51144c99a (2026-04-06, #5408, first tag FEX-2604); the issue report only (expert/fex/11 sections 3.8 and 7)")
D("WED12",13,"FEX `856fb1e63` (\"Snapdragon X2 Elite fixes\", 19 Apr 2026, first in FEX-2605) added Oryon product names to CPUID; its message says \"No distinction between Oryon-1 and Oryon-2, both are partid 1\" and that Oryon-3 is part 2, and `CPUID.cpp` (lines 204–205) maps Qualcomm part 0x001 to \"Oryon-1\": FEX names any part-0x001 Oryon core \"Oryon-1\", whatever its generation.","[doc]",
  f"src: {FEXP}, git show -s 856fb1e63 (message read), FEXCore/Source/Interface/Core/CPUID.cpp lines 106-107 and 204-205; the RAND errata half of the staged line is D13.143 and D13.228, so only the naming is folded")
D("WED16",13,"FEX `15f30601b` (11 Nov 2026, first released in FEX-2612 of 4 Dec) drops the FEX-private `CONTEXT_ARM64_FEX_YMMSTATE` flag and relies on Wine's Windows-compatible ARM64 context flags; its message calls the flag redundant, with the same value as `CONTEXT_ARM64_FLOATING_POINT_LOW`. GameNative's Wine still keys YMM state on that flag (`dlls/ntdll/unwind.h` at `proton-11.0-2-20261120` and `proton-11.0-3-20261203`), so a FEX newer than 2611.1 in a GameNative Proton container is an untested pairing.","[lead]",
  f"src: {FEXP}, git show 15f30601b (message; 8 lines removed from ARM64EC/Module.cpp and include/winnt.h), git tag --contains: FEX-2612 only; GameNative/proton-wine clone: git grep CONTEXT_ARM64_FEX_YMMSTATE at both tags (unwind.h lines 39/42, 51/54, 229/232). The commit says the value is harmless, so the risk stays a lead, as the report labels it (expert/fex/11 section 5)")
D("WED17",13,"FEX-2610 (7 Oct 2026) brought CHPEv2 for WOW64 suspension and exceptions (`f18599d09`), the disk cache on by default under Steam, the software RDRAND/RDSEED fallback (`1405755a3`) and AVX-VNNI (`4b652eb91`); FEX-2611 (5 Nov) brought faster synchronous faults on ARM64EC (`741e146fd`), a `CheckCall` bounds fix (`94ff2b0c6`), SERIALIZE (`d7b8e1497`), the SHA256 peephole (`524a37c7a`), inline 128-bit division (`24987bed7`) and `46acbde3c` (#6074, guest loads with unused results kept, by GameNative's author). A FEX-2611 or 2611.1 build has all of them. Refines D13.21: the rest of FEX-2611's notable contents, and FEX-2610's.","[doc]",
  f"src: {FEXP}, git describe --contains for each merge (f18599d09, 1405755a3, 4b652eb91 in FEX-2610; 741e146fd, 94ff2b0c6, d7b8e1497, 524a37c7a, 24987bed7, 46acbde3c in FEX-2611)",
  marks=[{"id":"D13.21","how":"refined","note":"the rest of FEX-2611's notable contents and FEX-2610's, read in FEX's tree"}])
D("WED19",13,"FEX-2611.1 (`4f9c1f1e3`, 11 Nov 2026) is FEX-2611 plus 7 commits on a side branch: six cherry-picks from main (the disk-cache hash with SVE and AVX moved to the process hash and its instruction-count update, a CPUID crash fix, a forced assert on Windows fixed, the volatile-metadata switch `0ec72ac1a`, a FEXRootFSFetcher config fix) and its docs commit. That is all a 2611.1-based build has over FEX-2611.","[doc]",
  f"src: {FEXP}, git log --oneline FEX-2611..FEX-2611.1 (4f9c1f1e3, 5e18ae0dd, 0ec72ac1a, 16233b3b6, 01bcd23c8, 8f8c19f00, 6c0dcff0c)")
D("WED20",13,"Two more Windows-module changes were on FEX main only at the pin and are first released in FEX-2612 (4 Dec 2026): `63ff922e7` (30 Nov, `int 0x81` for WOW64) and `ba800514b` (16 Nov, reserve-only allocations no longer tracked on WOW64 and ARM64EC, \"Removes some overhead\"; merge `be66e03d6`, #6139). FEX-2611, 2611.1 and the 2611-gn builds based on them lack both unless their own series carries them.","[doc]",
  f"src: {FEXP}, git log and git tag --contains (FEX-2612 only) for 63ff922e7, ba800514b, be66e03d6; the staged line's other four items are already D13.118, D13.133, D13.134 and D13.144 (L13.34), so only these two are folded")
D("WED22",13,"Between FEX-2611 and the pin what a guest reads from FEX's CPUID changed, all first released in FEX-2612 (4 Dec 2026): CPUID faulting (`05293166c`), a claimed FRED (`9e860a852`), CPU-count and APIC-ID fixes (`eb7a9f233`, `65da98d64`), leaf 4 hidden when emulating AMD (`f00813de7`), the AVX flag moved (`834c97656`) and ARM ID registers exposed (`505d2502e`); a game's CPU detection can differ between a 2611-gn build and FEX-2612.","[doc]",
  f"src: {FEXP}, each commit's subject and git tag --contains (FEX-2612 only); the staged line was report only")
D("WED23",13,"GameNative's `c199d70` (2 Dec 2026, \"FEX 2611-gn-13 in the manifest and the default for new containers\", part of PR #2552, squash-merged as `6eec1799f`) changes `DefaultVersion.java`'s FEXCORE from 2611-gn-11 to 2611-gn-13 and adds a manifest entry whose package comes from `downloads.gamenative.app/FEXCore-2611-gn-13.wcp`; the manifest names no source repository for it.","[doc]",
  "src: GameNative clone (5 Dec), git show c199d70 (DefaultVersion.java, manifest.json +6 lines), git log --grep 2552 (6eec1799f); the gn-13 default itself is D16.7, so the line adds where the package comes from")
D("WED24",13,"GameNative's creator has a public fork of FEX, github.com/utkarshdalal/FEX, with branches `main`, `code-cache-wow64-fixes` (the head of open PR #6072), `ir-keep-unused-guest-loads` (merged as #6074) and per-release branches such as `FEX-2609_1`; read on 3 Dec 2026 the list was last updated 28–29 Oct and had no 2611 branch. Whether GameNative's `.wcp` packages are built from it is unknown.","[lead]",
  "report only: expert/fex/11 section 6 (a web page read 3 Dec); #6074's merge 46acbde3c from that branch confirmed in the FEX pin")
D("WED25",13,"On FEX PR #6150 (22 Nov 2026) GameNative's FEX author writes that their numbers come \"from our FEX-2611 based build carrying this same logic\" (extended-volatile-metadata ranges that take effect without listed instructions), that \"that build also carries a downstream patch that fences plain loads before metadata-forced TSO loads; upstream doesn't have that\", and that `ImageTracker.cpp` \"is only covered by our downstream CI on FEX-2611/2611.1\".","[doc]",
  "report only: expert/fex/11 section 6 (the PR page, read 3 Dec 2026); adds to D13.17 and D13.130 that GameNative's build differs from upstream where per-module TSO exemptions act")
D("WED28",13,"Open FEX issues on self-modifying code under Wine on 3 Dec 2026: #6197 (an execute access violation at a called block's entry with several threads in executable pages, `libwow64fex`), #6185 (DIRT 5: `NtReadFile` into a page write-protected for SMC tracking), #6107 (Dark Souls II: stutter from invalidation on `VirtualProtect` of unchanged code, ARM64EC), #6023 (the SMC write trap visible through `NtQueryVirtualMemory`) and #6022 (stepping through a rewritten RWX buffer costs a fault and a recompile per step).","[doc]",
  "report only: expert/fex/11 section 7 (GitHub's issue list, read 3 Dec 2026); the class nearest D8.15's write faults")
D("WFD6",13,"FEX `f256d97dd` (19 Oct 2026; merge `d7b8e1497`, #6043; in FEX-2611 and 2611.1) adds SERIALIZE: CPUID leaf 7 bit 14 set and the group 7 `/5` decoder row bound to `SerializeOp` (an instruction fence and a store fence), `FormatVersion` 31 → 32. Every 2611-gn build tells x86 code that SERIALIZE exists.","[doc]",
  f"src: {FEXP}, git log/tag --contains f256d97dd and d7b8e1497 (FEX-2611, 2611.1); git show f256d97dd -- DiskCache.h (31 to 32)")
D("WFD7",13,"`f256d97dd` bound the whole group 7 `/5` row, so reserved encodings next to SERIALIZE ran silently; `bfad5d692` (9 Nov 2026, \"Ensure serialize isn't covering too much of the instruction space\") narrows it through the second-level ModRM tables and returns `UNIMPLEMENTED_INST` for the reserved encodings. It was on main only at the pin and is first released in FEX-2612 (4 Dec), so a FEX-2611 or 2611.1 build executes those reserved encodings instead of faulting.","[doc]",
  f"src: {FEXP}, git log -1 bfad5d692 (subject read), git tag --contains: FEX-2612 only (the staged 'in no release tag at the pin' still held on 2 Dec)")
D("WFD8",13,"FEX `059a623b4` (11 Nov 2026, first released in FEX-2612 of 4 Dec) decodes `repne bsf` and `repne bsr` as BSF and BSR; before it they decoded as invalid. Its message: \"Turns out this is used in the wild by SecuROM. Helps get #6124 further, but doesn't quite fix the game. Just has SecuROM error 8016 now.\" A 2611-gn build still faults on that copy-protection code.","[doc]",
  f"src: {FEXP}, git show -s 059a623b4 (message), git tag --contains: FEX-2612 only")
D("WGD2",13,"Examples of FEX Windows-module fixes: `a69539e58` (1 Jan 2026, FEX-2601) fixed a wrong `RtlWaitOnAddress` signature that \"led to loops of segfaults that wine handled behind the scenes\"; `154ff43d7` (29 May 2026, FEX-2607) fixed FEX allocations missing TOP_DOWN that filled the low 4 GB on ARM64EC, so the game BELOW ran out of memory for its LuaJIT; `71444c94b` (13 Nov) fixed the termination race (D13.133).","[doc]",
  f"src: {FEXP}, git show -s a69539e58 and 154ff43d7 (messages), first tags FEX-2601 and FEX-2607; the staged count '14 of 21 since May' is the note's own classification and is left out")
D("WGD5",13,"The facts expert/fex lists for an upstream FEX report the owner writes: the launcher's FEX build name and the upstream `git describe` it reports (CPUID leaf 0x40000001), its downstream patches and whether upstream FEX-2611, 2611.1 or main reproduces the fault; ARM64EC or WOW64; Proton, Wine and the GPU driver; the one switch that changes the result; the CPU part as FEX names it (\"Oryon-1\" for Qualcomm part 0x001); a cool start; logs without personal details; nothing from the game.","[doc]",
  "report only: expert/fex/12 section 6; the FEX counterpart of B13.5's WineHQ report and B8.3's; the CPUID leaf is D13.168")
D("QED9",13,"On KGSL Turnip sets `has_cached_coherent_memory` only if `kgsl_is_memory_type_supported()` accepts `KGSL_MEMFLAGS_IOCOHERENT` (`src/freedreno/vulkan/tu_knl_kgsl.cc`, Mesa `d6cc2dc`), so the `tu_override_uncached_as_cache_coherent` FEX sets (D13.146) does nothing where the kernel refuses it, and nothing on Qualcomm's own driver. Whether the Fold 7's KGSL accepts IOCOHERENT is unread.","[doc]",
  "src: Mesa pin d6cc2dc (expert-src/mesa), tu_knl_kgsl.cc lines 2205-2206 (the probe) and 321, 685")
D("QED10",13,"Turnip's option `tu_override_uncached_as_cache_coherent` came in Mesa `103887766c` (\"turnip: Add an override to uncached memory type\", authored 1 May 2026, committed 8 May 2026) and moved to the generated drirc in `aa26be6ea9` (committed 2 Jun 2026); both are in Mesa 26.2 (26.2-branchpoint). FEX began setting it in `b7bfbc3fc` (8 May 2026, first in FEX-2605).","[doc]",
  "src: Mesa pin d6cc2dc: git log -1 --format='%ad %cd' 103887766cb and aa26be6ea94, git tag --contains (26.2-branchpoint, mesa-26.2.0); FEX pin: b7bfbc3fc first in FEX-2605. The 1 May of YBD15 is the author date")
D("QED11",13,"FEX's comment on why it sets `tu_override_uncached_as_cache_coherent`: on ARM \"we are expecting uncached memory to have marked overhead due to atomic memory usage\", as x86 emulation uses \"excessive load-acquire/store-release semantic memory operations\"; the one downside it names is that the GPU \"may need to snoop CPU cachelines\".","[doc]",
  f"src: {FEXP}, Source/Windows/Common/EnvironmentVariablesHandling.cpp lines 11-16; adds the reason to D13.146")
D("XLD2",13,"FEX's `DiskCache` option defaults to false (`FEXCore/Source/Interface/Config/Config.json.in`) at FEX-2611 and at the pin, while FEX's Steam compatibility-tool template `Source/Steam/ConfigTemplate.json` sets `\"DiskCache\": \"1\"` and `\"X87ReducedPrecision\": \"1\"`, since `63eb604b6` (\"Steam: Enable DiskCache by default\", 28 Sep 2026; merge `0df84d384`, #5995), first in FEX-2610.","[doc]",
  f"src: {FEXP}, Config.json.in line 182-184, Source/Steam/ConfigTemplate.json read whole, git log 63eb604b6 and 0df84d384 (2026-09-28), git tag --contains: FEX-2610 first. Twin WED5 (held)")
D("XLD4",13,"Wine's development releases: 11.21 (30 Oct 2026) added WoW64 buffer mapping for OpenGL (`c44867ad`); 11.22 (13 Nov) XState (AVX) support in the ARM64EC dispatchers (`394e3d00`, `fc0d79cf`), randomised executable, DLL and allocation addresses, and Unicode CLDR 49; 11.23 (27 Nov) XState in the WoW64 CPU area (`71fb0e36`, `8f3855d6`), vkd3d 2.2 and \"ntdll: Skip missing page protection tables in get_vprot_range_size\". The AVX work is Wine-side context plumbing for ARM64EC and WoW64 emulators, not translation, which FEX does.","[doc]",
  "src: Wine clone (4 Dec, 42c95e67): git describe --contains for c44867ad (11.21), 394e3d00 and fc0d79cf (11.22), 71fb0e36 and 8f3855d6 (11.23), 8eb8dd99/04e28911/0c1230b9 and e32cd034 (11.22), 4f6a0599 and a50195ea (11.23); tag dates 13 and 27 Nov. The raw report's version is the same in substance; its '[report]' OpenGL claim is the 11.21 commit")
D("XLD5",13,"Valve's Proton 11.0-3 (24 Nov 2026), by the raw report: FEX 2610, Wine Mono 11.3.0, Xalia 0.5.0.1, the Proton 11 branches of DXVK and vkd3d-proton, the FFXIV launcher fixed on the Steam Frame and early 32-bit OpenXR; it is the base of GameNative's 11.0-3 builds.","[lead]",
  "report only: research/13-wine-proton/01 section 2, the raw report, so [lead] (the staged [doc] cannot stand: the chain admits report 13's raw 01 only as [lead]); its FEX 2610 has a changelog source in YLD5")
D("XLD6",13,"Other Proton forks for Android, by the raw report: The412Banner/proton-wine publishes bionic ARM64EC ports of GE-Proton 11.0-3, -5, -6, -7 and -7.1 and of Proton-CachyOS 11; Vauzi-17/proton-wine ships proton-cachyos 11 with userspace ntsync (26 Sep 2026); mihsian77/wine-proton-builder builds GameNative's proton_11.0-3 automatically (`proton-11.0-3-auto-20261130`). No official GE-Proton ARM64 build exists. None has a result on a Fold 7.","[lead]",
  "report only: research/13-wine-proton/01 section 2 (raw), so [lead]; 'none has a Fold 7 result' from the chain (nothing of these is in it)")
D("XLD7",13,"GameNative/proton-wine's tags after `proton-11.0-2-20261120`: `proton-11.0-3-20261126` (`c26df91d172`, the first 11.0-3), `-20261127` (`8b41bf1c084`), `-20261130` (`adeddb9c2bd`), `-20261201` (`8baa1171d38`) and `-20261203`; GameNative PR #2548 (`34f3bdd`, 1 Dec) put `proton-11.0-3-arm64ec-1` in the manifest, and the default Proton did not change. ntsync-android v0.2.0 (shared-memory layout v10) and `PROTON_NO_KERNEL_NTSYNC=1` are not new in 11.0-3: `proton_11.0-2` pinned v0.2.0 in `7792b07b971` (24 Oct 2026, #102), and `proton-11.0-2-20261120` carries both.","[doc]",
  "src: GameNative/proton-wine clone: git rev-parse of each tag; git show proton-11.0-2-20261120:.github/workflows/build-proton.yml lines 119-121, 362, 371-373; git log -S'layout v10' (7792b07b971, 2026-10-24); GameNative clone: 34f3bdd adds proton-11.0-3-arm64ec-1 to manifest.json. Corrected from the raw report, which put the v9-to-v10 layout break at the first 11.0-3 tag; 'built from db338ed' for -20261127 did not hold (db338ed is not an ancestor of that tag) and is left out",
  source=S("XLD7")+"; GameNative/proton-wine tags and `7792b07b971`, read 5 Dec 2026")
D("XLD9",13,"In GameNative v1.4.1 Box64 0.4.4 and WOWBox64 0.4.4 are download-list entries (`manifest.json`, id `0.4.4-1`), while the Bionic container's Box64 version list marks 0.3.7 \"(Default)\" (`res/values/arrays.xml`, `box64_bionic_version_entries`). Refines D13.42: 0.4.4 is offered, not the default.","[doc]",
  "src: GameNative clone, v1.4.1: manifest.json lines 991-1009, res/values/arrays.xml lines 179-195, DefaultVersion.java (BOX64 \"0.4.2\", which the staged line does not mention: noted for the session). PR #2178 not found by git log --grep. The raw report's Box64 0.4.4 features and the 0.4.6 preview are left out ([lead] only)",
  marks=[{"id":"D13.42","how":"refined","note":"0.4.4 is a download entry; the Bionic list's default is 0.3.7"}])
D("XLD10",13,"WinNative-Emu/Components publishes automated FEXCore nightlies (for example `fex-nightly-2610-e9c103412`, 13 Oct 2026), a source of FEX newer than GameNative's packs, untried on the phone.","[lead]",
  "report only: research/13-wine-proton/01 section 4 (raw), so [lead]")
D("YBD2",13,"The AYN Thor's GTA V profile beyond D7.5 (GameNative 1.3.0, Legacy, all Low, 1280x720, 10 Oct 2026): the render thread used 49–59 % of a core, one worker in a sleep loop 42–49 %, the whole CPU about 380–400 % of one core, and no thread filled a core; 1920x1080 against 1280x720 gave 50.1 against 55.4 fps in the driving pass, one run each (10 % for 2.25 times the pixels).","[other] (AYN Thor)",
  "report only: research/fps/04 section 2, table lines 59-63, read again")
D("YBD3",13,"Two weaker reports agree that GTA V is CPU-bound on phones: a Motorola Edge 50 Pro user saw \"CPU 87-100 %, GPU only 50-66 %\" and no gain from a lower resolution; on the Xiaomi 17T Pro \"the frame rate follows the CPU clock\". Neither is an Adreno 830.","[report] (Motorola Edge 50 Pro); [other] (Xiaomi 17T Pro)",
  "report only: research/fps/04 section 2, line 65, read again")
D("YBD8",13,"`WINE_SLEEP0_THROTTLE=100,50` took a render thread from 64.0 % to 42.8 % of a core at a locked 60 fps in another game on an AYN Odin 3, one launch each on a test build, with no temperature gain shown; whether GTA V's sleeping worker calls Sleep(0) (caught) or Sleep(1) (not caught) is unknown. Refines S13.3: the one measured effect, on another device.","[8E] (AYN Odin 3)",
  "report only: research/fps/04 section 5, table line 147, read again",
  marks=[{"id":"S13.3","how":"refined","note":"the one measured effect, 64.0 to 42.8 % of a core on an AYN Odin 3"}])
D("XAD1",13,"The tarikbc/gtav-android container on the AYN Thor (Snapdragon 8 Gen 2, GameNative 1.3.0, GTA V Legacy 1.0.3889.0, Epic copy): a Bionic container, Wine proton-11.0-1-arm64ec, Graphics Driver Wrapper with turnip_v26.0.0_R6, DXVK 2.4.1 gplasync, FEXCore 2605 on the INTERMEDIATE preset, Power Control GPU power level min/max 8/8 (top clock) with the CPU left free, `WINEESYNC=1`, and in the game 1280×720 Windowed Borderless with VSync off.","[other] (AYN Thor)",
  "report only: research/02 section 3.2 and its table (lines 96, 157-159, 257), read again; on the Fold 7 the driver is V30 (C12.3), FEX 2611-gn-7 (D1.28), and Proton 11.0-2 has no esync (D13.56)")
D("XAD2",13,"The same Thor runs' overall-FPS column of GTA V's built-in benchmark (D1.9 holds pass 4): base 38.6, GPU at top clock 47.0 (TSO off by mistake from here on: D1.9), plus core pin and the launchers parked on small cores 46.2 (pass 4 56.4), plus `FEX_TSOENABLED=0` 48.9; the same at 1920×1080 50.1 in pass 4 and 46.6 overall.","[other] (AYN Thor)",
  "report only: research/02 section 3.2, table lines 168-171, read again; the report's 5 Dec correction (line 257: with TSO on, clock, pin and parking together 40.4 against 38.6 overall) agrees with D1.9")
D("YLD4",13,"Kernel-level anti-cheat stays impossible in GameNative: there is no Windows kernel in this stack (a guide of 16 Nov 2026); its anti-cheat mode serves only games whose developers enabled the Proton versions of Easy Anti-Cheat or BattlEye.","[report]; [doc] (the opt-in)",
  "report only: research/gamenative/05 section 4, line 43, read again")
D("YLD5",13,"Valve's changelog for Proton 11.0-3 (24 Nov 2026) includes \"Updated FEX to 2610\", as GamingOnLinux reports it; Proton 12 is not released, and GamingOnLinux expects it after Wine 12, next year. Refines D13.15: its FEX 2610 now has a changelog source, not only the raw report.","[doc]; [report] (Proton 12)",
  "repo: research/gamenative/07 section 3, table lines 40-41, read again",
  marks=[{"id":"D13.15","how":"refined","note":"the FEX 2610 is in Valve's 11.0-3 changelog as GamingOnLinux reports it"}])
D("YLD6",13,"Third-party Proton builds for Android: The412Banner's \"bionic layers v19\" (29 Nov 2026) packs Proton 11.0-3 and 11.0-2 with the DroidDeck-Proton 11.0-14.1 fixes, GE-Proton 11.0-14 and DroidDeck-Proton 11.0-14.1, for ARM64EC and x86-64, tested by their author on another device; they install through Import .wcp Package; none has a Fold 7 result.","[report]; [lead] (no Fold 7 result)",
  "report only: research/gamenative/07 section 3, line 48, read again")
D("YZD2",13,"Valve's Proton 11.0 pins upstream DXVK's `proton-11` branch at `4ea31ab2`, 3 commits behind the branch tip `05c76893` (24 Nov 2026, \"[dxvk] Disable compute mip gen on Nvidia\"); the branch's merge base with master is `3731c2f5` (9 Feb 2026) and it carries 56 commits after it. Its `RELEASE` and `meson.build` say 2.7.1.","[doc]",
  "src: DXVK pin 736e80b (expert-src/dxvk): origin/proton-11 tip 05c76893, git merge-base (3731c2f5, 2026-02-09), rev-list counts 56 and 3 (from 4ea31ab2), RELEASE and meson.build read; the pin 4ea31ab2 itself is the report's (Proton's tree not read)")
D("YZD3",13,"DXVK's `proton-11` branch (tip `05c76893`) holds `subprojects/dxbc-spirv`, `dxvk_descriptor_heap.cpp`, `dxvk_shader_cache.cpp` and no state cache, but still `src/dxso` and a 3,016-line `d3d9_fixed_function.cpp` (149 lines on master): its Direct3D 10 and 11 shaders go through dxbc-spirv, its Direct3D 9 shader-model 1–3 shaders through the old DXSO compiler, unlike DXVK 3.0 and later.","[doc]",
  "src: DXVK pin: git ls-tree origin/proton-11 (the three files present, 30 files under src/dxso/), wc -l of d3d9_fixed_function.cpp on the branch (3016) and at HEAD (149)")
D("YZD7",13,"Proton switches named by DXVK's wiki and README: `PROTON_USE_WINED3D=1` (wined3d in place of DXVK), `PROTON_ENABLE_NVAPI=1` (dxvk-nvapi, and DXVK stops hiding NVIDIA GPUs through `DXVK_ENABLE_NVAPI`), `PROTON_LOG=1` (writes `steam-<appid>.log`); all `DXVK_*` variables pass through Proton. They are Valve's Proton's switches, not GameNative's, which sets DX Wrapper and its own variables (D17.17).","[doc]",
  "report only: research/upstream-dxvk/16 section 3")
D("YZD8",13,"DXVK release-note couplings: DXVK 2.1 and later need vkd3d-proton 2.8 or later; Direct3D 11-on-12 (2.2) needs vkd3d-proton 26c4fed or later; dxvk-nvapi before ac00a42 broke Red Dead Redemption 2 with DXVK 2.1; NVAPI HDR (2.3) needs dxvk-nvapi c3a1c48 or later; Reflex (2.6) needed Proton Experimental at the time. GameNative's pair, DXVK 2.4.1-gplasync with VKD3D-Proton 3.1 (D17.3), meets the 2.8 floor.","[doc]",
  "report only: research/upstream-dxvk/16 section 3")
D("YZD9",13,"DXVK's README (master 736e80b): changing Direct3D libraries \"in multi-player games may be considered cheating and can get your account banned\", also for single-player games with a multiplayer part; the 3.0.2 and 3.1.1 notes record anti-virus tools flagging DXVK's 32-bit builds. GTA Online falls under the README's warning.","[doc]",
  "src: DXVK pin, README.md line 47 (the warning, read); the anti-virus notes and the Windows remarks report only (research/upstream-dxvk/16, 'The short version'); the staged Windows-only sentence is left out")
D("YZD12",13,"`ValveSoftware/dxvk` holds only historical branches (`proton_3.7` to `proton_7.0`, `experimental_5.13` to `experimental_7.0`, `d9vk-release-*`), by `git ls-remote` on 2 Dec 2026, and Proton 10.0's `.gitmodules` points DXVK at upstream directly: there is no current Valve DXVK fork; Valve's ARM64X builds (D2.22, D15.43) come from upstream branches.","[doc]",
  "report only: research/upstream-dxvk/19 section 2")
# ---------------- DATA: link 16 ----------------
D("XLD8",16,"GameNative pull requests, checked in its tree: v1.4.1 (25 Nov 2026) holds #2356 (shared shader cache with Fossilize: record, upload, replay before launch), #2363 (game optimisation, \"Optimize\"), #2430 (Steam client processes keep safe FEX settings under every preset), #2393 (Gamescope 20261116.1), #2491 (Rockstar launch without internet) and #2454 (Proton 11.0-2 rebuild 12 and FEX 2611-gn-7 as the defaults for new containers); after it, #2515 (28 Nov) makes Bionic Steam find the bundled lsteamclient by the proton 11.0-2 / 11.0-3 prefix.","[doc]",
  "src: GameNative clone (5 Dec): git log --grep for each PR (22032b857, 93e0b157e, 18b2e623f, 548c647c7, 3fa3e9dbb, 0b1567fff, 7b5faaab9) and git merge-base --is-ancestor v1.4.1 for the six; titles taken from the commits, where the raw report's wording differed (#2356 is the shader cache, not FEX caching; #2430's title)")
D("XAD7",16,"Three GameNative branches were still unmerged at `f674209` (the 1.4.2-prerelease tag) and on master `7230fa9` (5 Dec 2026): `dotnet-framework-install-step`, `xbox-store` and `power-control-gpu-floor`; `hybrid-in-process-sync` was merged on 3 Dec as #2555. A GPU floor in Power Control is in no APK.","[doc]",
  "src: GameNative clone (5 Dec): git branch -r and git merge-base --is-ancestor origin/<branch> origin/master for the three (none merged); #2555 is D13.49's. Possible twin YMD5 (p2-26, read 2 Dec): this reading is newer")
# ---------------- DATA: link 17 ----------------
D("YBD6",17,"Thread pinning measured off this phone: on an AYN Odin 3 one worker thread of DOOM (2016) moved to the prime cores gave 52.1 against 51.5 fps and +9 °C, with the main thread not pinned; on an AYN Thor GTA V pinned by hand gave 43.5 against 42.1 fps. Neither is outside the run-to-run spread of D1.9.","[8E] (AYN Odin 3); [other] (AYN Thor)",
  "report only: research/fps/04 section 5, table line 142, read again; Processor Affinity is S17.16")
D("YBD12",17,"GameNative's Display Server: Gamescope (the default) or X11; on X11 the container's Compatibility Mode is the lever, whose text says \"Turn off for better performance. Keep on to fix inverted colors and prevent crashes.\"; GameNative's release notes claim lower latency and less memory and CPU for Gamescope, with no numbers.","[doc]",
  "report only: research/fps/notes/gtav-gamenative-state.md, 'Levers' (line 189) and its strings.xml quote (line 81)")
D("YBD13",17,"GameNative offers a Community configs browser sorted by \"Highest rated\", \"Newest\" or \"Same device\", and a \"use known config\" action; a config can pin old components (driver, Wine, FEX), so applying one can change them under a test.","[doc]",
  "report only: research/fps/notes/gtav-gamenative-state.md, 'Levers' (line 195) and claim gamenative-state-25 (strings.xml at master, 2 Dec); adds to D17.29 and S17.30")
D("YBD17",17,"GameNative's FPS limiter, read in its source: under Gamescope it is a gate at swapchain acquire in GameNative's Vulkan shim; on X11 it delays the Present extension's idle notification; it never acts through DXVK.","[doc]",
  "report only: research/fps/notes/gtav-translation-stack.md, 'Open questions', question 8 (its 3 Dec correction, line 219); adds the mechanism to D17.26 and L14.13")
D("XAD8",17,"GameNative v1.4.1: Exec Arguments is a field on Edit container › General (`GeneralTab.kt`, about line 316), the app spells the Steam setting \"Steam Type\", and the Environment tab's bin icon on a row is \"Delete variable\" (`EnvironmentTab.kt` line 72).","[doc]",
  "src: GameNative clone at v1.4.1: GeneralTab.kt lines 310-320 (execArgs, R.string.exec_arguments), EnvironmentTab.kt line 72 (contentDescription \"Delete variable\"); 'Steam Type' report only (STALE-FIXED)")
D("XAD9",17,"GameNative v1.4.1's Quick Menu tabs, in order (`QuickMenu.kt` at v1.4.1 and `f674209`): Performance HUD, Power Control, Gamescope (Gamescope sessions only), LSFG-VK and Invite (when available), Screen Effects (outside Gamescope only), Controller, Task Manager; 1.4.2 adds Upscaler (NeuralScale).","[doc]",
  "report: research/STALE-FIXED.md (read in source on 3 Dec); QuickMenu.kt at v1.4.1 shows the Gamescope tab import and the effects tab only outside a Gamescope session (lines 115-116, 607-609)")
D("YLD1",17,"GameNative's FAQ: every Turnip driver option (for example `heap_memory_percent`) can be set as a container environment variable of the same name. Mesa's driconf takes an option's value from the environment under the option's own name (`src/util/xmlconfig.c`, about line 431, `os_get_option(name)`), and Turnip lists `heap_memory_percent` (`tu_drirc_gen.py`, read by `tu_device.cc` line 2163). A second route, besides `TU_DEBUG` (D17.44), for a driver option in a container's Environment tab.","[doc]",
  "src: Mesa pin d6cc2dc: src/util/driconf.h lines 510-512, tu_drirc_gen.py line 11, tu_device.cc line 2163, xmlconfig.c lines 425-435; the FAQ: research/gamenative/03 line 117. The option itself is D12.149")

# ---------------- LOGIC ----------------
L("WEL1",13,"WED20, D13.60, WED22, WED16, L13.36, L13.35, L13.16","Moving GTA V's container from a 2611-gn step to a FEX-2612-based one changes at once the disk-cache format (a cold cache, L13.36), what CPUID shows the game (WED22), WOW64 behaviour (WED20, L13.34) and the Wine context-flag contract (WED16): it is a new configuration that needs its own launcher run (L13.35), not an upgrade to take silently [inferred].",
  "follows from its From lines; WED21's cache-format fact is D13.60's, so D13.60 is named in its place")
L("WEL2",13,"WED25, D13.129, D13.17","On the phone an `ExtendedVolatileMetadata` range exemption may take effect, since GameNative's build carries #6150's logic by its author's words (WED25), while upstream FEX at the pin ignores range-only entries in images without PE metadata (D13.129); a result with that option is a GameNative-build result and cannot be reproduced on upstream FEX [inferred].",
  "follows from WED25 and D13.129 (WCD20 became D13.129)")
L("WEL3",13,"WED28, WED11, D13.133, D8.15, D13.136","The open FEX faults nearest the phone's game path are SMC under Wine and lock hangs, not instruction semantics: a GTA V failure with write-fault stalls (D8.15, D13.136) or a hang at exit should be compared first with #6197, #6185 and #6073 (WED28, WED11) and the `71444c94b` termination race (D13.133) [inferred].",
  "follows; WED20's race item is D13.133's, named instead")
L("WFL1",13,"WED25, D13.131, D13.129, O13.5, O13.16","Every FEX watch item on the phone's path depends on which build runs: the TSO-range and volatile-metadata switches behave differently in FEX-2611, 2611.1, GameNative's gn series and the pin (D13.131, D13.129, WED25). So no FEX option A/B in GTA V's container means anything until the container's FEX step (O13.5) and the gn series' patches (O13.16) are read [inferred].",
  "follows; the staged From named WFD1, WFD4 (held as summaries), WCD23 (became D13.131) and WEO2 (held as O13.16)")
L("WFL2",13,"WFD7, WFD8","A protected Windows program that probes reserved group-7 encodings for an invalid-instruction fault sees none on a FEX-2611 or 2611.1 build (they run as SERIALIZE), and SecuROM's `repne bsf`/`bsr` faults there; both are fixed only from FEX-2612. Neither is shown to matter for GTA V: they are candidates if a protected launcher dies on an illegal instruction [inferred].",
  "follows from WFD7 and WFD8")
L("WGL1",13,"WGD2, D8.15, D13.139, D13.136","On the phone a FEX Windows-module fault is likelier to show as a slow or stalled launcher than as a crash, since Wine absorbs FEX's faults in its own handlers (WGD2); D8.15's slow service messages have that shape, though they were traced to SMC write faults (D13.139, D13.136), not to a FEX bug [inferred].",
  "follows; WCD31 became D13.139")
L("WGL2",13,"VUD10, S13.5, D8.16","Every FEX switch typed by hand into a GameNative container (S13.5's `FEX_EXP_VOLATILE=1`, any TSO or SMC A/B) must be written `1` or `0`: FEX converts option text with `strtoull`, so `true` reads as 0 and silently means off (VUD10) [inferred].",
  "follows from VUD10 (twin of WGD8, held to it; in p2-18's list). The staged sentence on GameNative's own preset writer is dropped: GameNative v1.4.1's FEXCorePresetManager.java writes every value as \"0\"/\"1\" (only FEX_SMCCHECKS takes \"full\"), read now (see WGO1)")
L("QEL1",13,"QED10, D13.146, D12.60, QED9","GameNative's default Turnip Gen8 V30 is Mesa main of 25 Apr 2026 plus 15 fork commits (D12.60), and Turnip's uncached override was committed on 8 May (QED10), so V30 most likely ignores the `tu_override_uncached_as_cache_coherent` FEX sets (D13.146) unless a fork commit carries it, while a Turnip on a base of 8 May or later (a Banners-AIO of late November) honours it where KGSL accepts IOCOHERENT (QED9). A driver A/B in GameNative (O12.2) may therefore also change how DXVK's and VKD3D-Proton's host-visible memory is cached [inferred].",
  "follows; the commit date read again in Mesa (QED10). Twin YBL1 (held to this line)")
L("XLL1",13,"XLD2, D13.75, D13.53, L13.26","GameNative's FEX packs are not set up from FEX's Steam template, and GameNative's code (v1.4.1 and master `7230fa9`, 5 Dec) never sets `DiskCache` or `FEX_DISKCACHE`, so in GTA V's container FEX's disk cache is off unless `FEX_DISKCACHE=1` is set; GameNative's code-map capture (D13.53) is another system, and FEX's disk cache stays a per-game experiment whose first run is a warm-up (L13.26) [inferred].",
  "follows; checked now: grep -i diskcache over GameNative's app code at master 7230fa9 finds only an image loader's cache. The staged 'GameNative's own shared cache (#2356) is the one in use' is dropped: #2356 is the shader cache (Fossilize), not FEX's")
L("YLL1",13,"D1.4, YLD4, C13.10, D8.24","The anti-cheat mode is no route to GTA Online: Rockstar has not opted BattlEye in for Proton (D1.4), and the mode serves only opted-in games (YLD4). Its other use for GTA V, running Enhanced's programs as x86-64 Wine, stays a fallback behind the normal container (C13.10, D8.24).",
  "follows; D15.28 of the staged From is the hook crash, not needed for the step")
L("YZL1",13,"YZD2, YZD3, D14.25, D15.43, D2.22","A DXVK arm taken from Valve's Proton 11 (D15.43's ARM64X build) is neither 2.7.1 nor 3.x: it has 3.x's Direct3D 10/11 compiler, heaps and shader cache on a February base (YZD2, YZD3), so a result from it cannot be credited to a tagged DXVK version in D14.25's order, and its log's \"2.7.1\" must not be read as gplasync 2.7.1-1's base [inferred].",
  "follows")
L("XAL1",17,"XAD2, D1.9, D7.14","On the Thor the pin and parking raised pass 4 (48.6 to 56.4) but the whole benchmark fell (47.0 to 46.2), both arms with TSO off (D1.9), so a Processor Affinity A/B on the Fold 7 (S17.16) is judged on whole-run late frames (D7.14), not on one pass [inferred].",
  "follows; both arms kept TSO off by mistake (D1.9), so the comparison is like for like")

# ---------------- OPEN ITEMS ----------------
O("QEO1",13,"Whether Turnip Gen8 V30's 15 fork commits (mesa-tu8 `d185f62a24`) carry Mesa's uncached override","`git log` of whitebelyash/mesa-tu8 at `d185f62a24` for `override_uncached` or `tu_drirc`","a PC (desk)",
  "[inferred] No: V30's Mesa base predates the 8 May commit (QED10, D12.60), and nothing read ties the fork's 15 commits to memory types.","QEL1","decides QEL1; twin YBO2 held to it")
O("YBO1",13,"Whether GTA V's sleeping worker calls Sleep(0), which `WINE_SLEEP0_THROTTLE` catches, or Sleep(1), which it does not","One session with Wine's sync debug channel or a system-call trace on the worker (FPS translation note, question 2)","a launch that reaches gameplay",
  "[inferred] Unknown either way: the Thor's profile shows one worker in a sleep loop at 42–49 % of a core (YBD2), which fits a Sleep(0) loop, but the call was not read.","S13.3","the FPS translation note's question 2")
O("YLO1",13,"Whether any of The412Banner's bionic-layers Proton builds imports and starts a game on the Fold 7","Import one `.wcp` through Settings › Emulation › Wine/Proton Manager › Import .wcp Package into a spare container; start a small game; keep the log","the phone; a spare container",
  "[inferred] It imports, as a `.wcp` like GameNative's own, but whether a game starts is unknown: none has a Fold 7 result (YLD6), and Valve's 11.0-3 otherwise runs on Android only through DroidDeck (D13.14).","D13.10, C13.9","the menu path is the report's")
O("YZO1",13,"Which DXVK commit Valve's Proton 11.0-3 ARM64 build (D15.43) bundles: the `proton-11` pin `4ea31ab2` or a later one","Read `.gitmodules` and the `dxvk` submodule pointer at Proton's `proton-11.0-3` tag","nothing but reading",
  "[inferred] A commit of the `proton-11` branch (YZD2), so YZL1 applies whichever it is.","YZL1, S15.14","the pin 4ea31ab2 is the report's (research/upstream-dxvk); the branch read in the DXVK pin (YZD2)")
O("YBO3",17,"Whether keeping GTA V off the two prime cores lowers heat without losing a 30 floor (the reverse of PR #121)","A cool-start A/B at a 30 cap with Processor Affinity cpu0–5 (Edit container › Advanced) against all cores, `f7 bench` verdict and battery temperature","a launch that reaches gameplay",
  "[inferred] Less heat, as the two prime cores run to 4,473 MHz (L10.11), at some risk to the floor, since GTA V's pace was set by its main thread on the one profiled device (D7.5); a pinned worker on an AYN Odin 3 ran 9 °C hotter (YBD6).","S17.16","the menu path from S17.16")
O("XAO1",16,"Whether GameNative's `power-control-gpu-floor` branch is merged, and which GPU floor it sets","Watch GameNative's branches and releases after the 1.4.2 prerelease","desk",
  "[inferred] Not soon: it was still unmerged on master on 5 Dec (XAD7); until it is, Power Control can only send Samsung Performance SDK levels with timeout 0 (D17.45).","C1.5","rechecked in the GameNative clone on 5 Dec: origin/power-control-gpu-floor is not an ancestor of origin/master 7230fa9")


# ---------------- off-link lines (coordinator, 5 Dec) ----------------
DXP="DXVK pin 736e80b (expert-src/dxvk)"
D("YZD1",14,"A manual DXVK install copies the x64 DLLs to the prefix's `system32` and the x32 DLLs to `syswow64` and adds `native` overrides for d3d8, d3d9, d3d10core, d3d11 and dxgi (DXVK README at 736e80b); removing the DLLs and overrides and running `wineboot -u` restores Wine's own. The helper `setup_dxvk.sh` was removed in `64cb1ad2` (25 Nov 2022), first missing in v2.1. The five overrides are what a GameNative container's DX Wrapper sets and what the launcher's container-wide override took away (L14.19).","[doc]",
  f"src: {DXP}, README.md lines 12-31 read; git show -s 64cb1ad2 ('[meta] Remove setup script', 2022-11-25), git describe --contains: v2.1~101")
HELD("YZD4","D14.31","D14.31 holds DXVK's log behaviour under Wine (stderr through Wine's debug output, files only with DXVK_LOG_PATH) for GameNative's 2.4.1; the versions that brought it (2.1, 2.2) predate every DXVK GameNative offers, so they decide nothing")
D("YZD6",14,"Upstream DXVK keeps maintenance branches `v2.6.x` and `v3.0.x` and Proton branches `proton-9.0-4` and `proton-11` beside master (about 330 remote branches at 736e80b, most short-lived topic branches): a fix on `proton-11` need not be in any tagged release.","[doc]",
  f"src: {DXP}, git branch -r (332 lines; the four named branches present)")
D("YZD10",14,"DXVK's bug template (`.github/ISSUE_TEMPLATE/bug_report.yml`, master 736e80b) makes the reporter tick \"I have not copy-pasted an LLM-generated response into the description.\" and asks for a description, the game and its settings, GPU, driver, Wine and DXVK versions, an apitrace file when possible, and logs (under Proton `PROTON_LOG=1 %command%` and its `steam-xxxxx.log`): what the owner's hand-filed report of B14.7 must hold.","[doc]",
  f"src: {DXP}, .github/ISSUE_TEMPLATE/bug_report.yml lines 8, 30, 34 read")
D("ZMD1",14,"DXVK's annotated tags at 736e80b: v3.0 25 Jun 2026, v3.0.1 5 Jul, v3.0.2 18 Jul 00:30 +0200 (17 Jul UTC), v3.1 27 Aug, v3.1.1 15 Sep, v3.2 26 Nov 2026. Refines D14.21: the tag dates of 3.0.1, 3.0.2 and 3.1.","[doc]",
  f"src: {DXP}, git for-each-ref refs/tags/v3.* (taggerdate of each annotated tag)",
  marks=[{"id":"D14.21","how":"refined","note":"the tag dates of 3.0.1, 3.0.2 and 3.1, read in DXVK's tree"}])
HELD("YBD11","L15.12","option B, GameNative's default VKD3D 2.14.1 predating the game, is L15.12 and C15.4; option F, another app such as GameHub, is covered by D4.34 (no other front-end changes the choice), and its basis is only video titles")
D("XLD11",15,"Community graphics builds for the Adreno 830, by the raw report: VKD3D-Proton master 3.1-30b0eb9b (a SeaNaxxx build, 24 Nov 2026) and an arm64ec 3.1-bfdb811c (17 Nov); weltenaichaos/FEX-D2-reforged 3.0b-arm64ec-fex (Oct 2026, frame-pacing and latency patches for GameNative); ShineeX1/A8xx-Mesa-Turnip \"A830 Tuned\" (Sep-Oct 2026, Vulkan 1.4.363, \"EXPERIMENTAL\"), by its dates a Mesa 26.3.0-devel snapshot. Options for an Enhanced test only, beside VKD3D-Proton 3.1 and V30; none has a Fold 7 result.","[lead]; [inferred] (the Mesa base)",
  "report only: research/13-wine-proton/01 section 6, the raw report, so [lead] (the staged [doc] cannot stand)")
D("XAD10",12,"GameHub's extracted Qualcomm packages are dated 13 Sep 2025 (800.51) and 27 Oct 2025 (842.6 and 842.8) (eden-emulator/GameHub-8Elite-Drivers); report 02 section 2.3 had 25 Aug and 27 Sep 2026, corrected in place. Refines D12.48: 800.51's date.","[doc]",
  "repo: research/STALE-FIXED.md line 837 (the Adreno 830 report's emulators check, claim 34), read",
  marks=[{"id":"D12.48","how":"refined","note":"800.51 dates from 13 Sep 2025"}])
D("XAD3",5,"Banana Native F7 patch 0014 (the warm-start notice) compiles in `HeatStart.HEADROOM_WARM = 0.85f` and `warm(status, headroom)` true at thermal status 2 or more or headroom 0.85 or more; its `DM_START_HOT` switch (default 1) only turns the notice on or off, so moving the 0.85 mark needs a rebuild. No F7 build has `DM_VK_THERMAL_CAP`, `DM_VK_THERMAL_HEADROOM` or `DM_VK_TEST_THERMAL` (none occurs under `banana/`).","[doc]",
  "repo: banana/patches/0014 lines 155 and 161 (HEADROOM_WARM, warm()), line 248 (DM_START_HOT); grep -r of the three DM_VK_ names under banana/: none")
D("XAD4",6,"Banana Native F7 patch 0015 (Automatic settings), `vka_adapt.h`: `VKAD_OPEN_DRAWS` 1800, `VKAD_OPEN_GPU_MS` 28, `VKAD_CLEAR_DRAWS` 1300, `VKAD_CLEAR_GPU_MS` 22, `VKAD_ENTER_WINDOWS` 2, `VKAD_WARM_STATUS` 2, `VKAD_WARM_HEADROOM` 0.85 with `VKAD_HEADROOM_BAND` 0.05 (once warm, the line drops to 0.80, so the warm state ends after `VKAD_CALM_NS`, 30 s, below 0.80), `VKAD_CAP_SHARE` 0.85, `VKAD_DIST_OPEN` 150, `VKAD_DIST_OPEN_WARM` 80, `VKAD_FOG` 1, `VKAD_STEP_FPS` 20; an unknown status (-1) or a NaN headroom starts nothing. Refines D6.23: its 'ends after 30 s below' means below 0.80.","[doc]",
  "repo: banana/patches/0015 lines 106-133 (the defines and comments) and 160-161 (the warm test with the band), line 403 (the test that -1 and NaN start nothing)",
  marks=[{"id":"D6.23","how":"refined","note":"the warm state ends 30 s below 0.80, a 0.05 band under the 0.85 that starts it"}])
D("WGO1",17,"GameNative v1.4.1 writes FEX values as `0`/`1`, never `true`/`false`: `FEXCorePresetManager.java` sets every preset's `FEX_*` variable to \"0\" or \"1\" (only Denuvo's `FEX_SMCCHECKS` is \"full\"), `FEXCoreManager.java` writes the per-program files (`RockstarService.exe` and six others) with \"0\"/\"1\", and the container's FEX `Config.json` copies the preset's variable values as they are. So GameNative's presets and its Stability file for the service do what their names say (D8.16, D17.21); only a value typed by hand can be `true`, which FEX converts with `strtoull` and so reads as 0 (FEX pin efe2bb7, `StringConv.h`).","[doc]",
  "src: GameNative clone at v1.4.1: FEXCorePresetManager.java lines 23-77 (every put), FEXCoreManager.java lines 30-47 (APP_CONFIG_OPTIONS) and 83-93 (containerConfigContent copies the values); answers staged open item WGO1, read at its own named sources")

# ---------------- HELD ----------------
for sid,same,ch in [
 ("WED2","D13.18","D13.18 already says 149 commits since FEX-2611.1 (corrected today); re-read: rev-list FEX-2611..HEAD 96 + 53"),
 ("WED5","XLD2","the same Steam-template fact, folded from XLD2 (which also names the commit and X87ReducedPrecision)"),
 ("WED10","D13.204","the L1/L2 defaults are D13.204 and D13.205 (and D13.75); the commit date (957c1fc42, FEX-2604) only says every 2611 build has them. Noted: GameNative's env-var picker offers FEX_DISABLEL2CACHE and FEX_DYNAMICL1CACHE with defaultValue 0 (fexcore_env_vars.json at v1.4.1), not set unless added"),
 ("WED13","D13.228","SoftwareRNG (default false) and the Oryon RAND errata are D13.228 and D13.143; 1405755a3 first in FEX-2610 checked; PR #6195 is only a watch item"),
 ("WED14","D13.231","HideHybrid default true since 8bfa6b817 is D13.231"),
 ("WED21","D13.60","FormatVersion 42/43/52 is D13.60 and the machine bucket hashing it D13.62; so no cache is shared across them"),
 ("WED27","TUD25","the same FEX issue #6118 (ScriptHookVDotNet) is staged as TUD25 with the .asi result beside it (p2-18's list); fold it there"),
 ("WEO1","O13.11","where GameNative puts FEX's cache is O13.11; whether DiskCache is on is answered at the desk by XLL1 (GameNative never sets it)"),
 ("WEO2","O13.16","what GameNative's FEX series changes against FEX-2611.1 is O13.16; reading the base from inside is L13.37"),
 ("WFD2","D13.18","D13.18 and D13.174: FEX-2612 not out on 2 Dec, tagged 4 Dec"),
 ("WFD3","D13.174","point releases on a side branch are D13.174; 0ec72ac1a = feee41a76 is D13.131"),
 ("WFD10","D13.231","HideHybrid's default and effect are D13.231"),
 ("WFD14","D13.18","K1r0h's SHUFPS lowering (#6169) on main only is in D13.18 (and D13.19); first released in FEX-2612"),
 ("WFD15","D13.60","one of the bumps between 43 and 52 (D13.60); verified 47 to 48 in 257703d10"),
 ("WFD16","D13.76","InstructionCountCI's enforcement of FormatVersion is D13.76 (and D13.178)"),
 ("WFD19","D13.118","07a51e7f6, main only, first in FEX-2612, is D13.118"),
 ("WFD20","D13.162","the MinGW tests built and never run in CI are D13.162; L13.35 draws the consequence"),
 ("WGD7","D13.111","the two Windows DLLs are D13.111; the anti-cheat mode's Linux FEX is D13.51"),
 ("WGD8","VUD10","the same strtoull fact is staged as VUD10 (expert/fex/01 section 5.4, p2-18's list); verified at the FEX pin (StringConv.h lines 10-24: bool is std::integral, so strtoull)"),
 ("WGD9","D13.222","SVE forced off under Wine is D13.222 and D13.142"),
 ("WGD10","D13.64","a format bump deletes the old cache (D13.64), with D13.60's versions"),
 ("WGD11","D13.129","range-only and module-only entries change nothing without PE metadata: D13.129"),
 ("QED1","D13.111","the two DLLs and their export counts are D13.111 and D13.115"),
 ("QED2","D13.12","the probe's machine and CPUID reading is D13.12 (and D2.9)"),
 ("QED3","D13.222","the SVE force-off under Wine is D13.222 (refines D2.9 already)"),
 ("QED4","D14.17","the AYN Thor's ARM64EC DXVK figures are D14.17; its open question is answered by D15.41"),
 ("QED5","D13.75","FEX's TSO, Multiblock and other defaults are D13.75; VolatileMetadata true in D13.131"),
 ("QED7","D13.146","FEX's setting of the Turnip option through __wine_set_unix_env is D13.146 (folded from WCD38 with this twin named)"),
 ("QED8","D13.146","Turnip's mapping of uncached allocations to cached-coherent is D13.146's second sentence"),
 ("QEL2","L13.45","under Wine FEX's AVX is always 128-bit pairs, whatever the cores' SVE: L13.45"),
 ("QEO2","D15.41","answered: D15.41 read the headers of every DXVK package GameNative bundles or lists, all x86-64"),
 ("XLD1","D13.174","the tags and dates are D13.174; the commit hashes (verified) add nothing a decision rests on"),
 ("XLD3","D14.21","v3.2 on 26 Nov is D14.21; its commit 1011dd9 is named in D14.28's source"),
 ("YBD4","YMD2","the Xiaomi 17T Pro's 8 fps loss with Use FEX code caches is staged as YMD2 (research/gamenative/04, p2-26's list); fold it there"),
 ("YBD5","D13.3","#142's Odin 3 figures are D13.3; PROTON_NO_NTSYNC turning it off is D7.39"),
 ("YBD7","D14.17","the AYN Thor's ARM64EC DXVK about 4 % slower is D14.17"),
 ("YBD9","D17.45","GameNative asks Samsung's SDK with timeout 0: D17.45"),
 ("YBD10","D15.20","MR 44838 and its V30 consequence are D15.20; the 378 to 1,422 fps figure is D12.23 and D15.21"),
 ("YBD14","D13.143","Oryon-1 naming and the RAND errata are D13.143 and D13.228; D10.19 has the part"),
 ("YBD15","D13.146","FEX's setting is D13.146; Mesa's commit date (committed 8 May, not 1 May) is QED10"),
 ("YBD16","D13.75","DiskCache default false is D13.75 and D13.60; whether it works and collides with GameNative's caches is L13.26 and XLL1"),
 ("YBL1","QEL1","the same confound; QEL1 has the right commit date (8 May, after V30's base) where YBL1 says V30 was built that day"),
 ("YBO2","QEO1","the FEX half is answered (b7bfbc3fc is in FEX-2605, so in every 2611 build); the V30 half is QEO1"),
 ("YLD3","D17.24","Enable Anti-Cheat's needs and GameNative's ban warning are D17.24 (and S15.13); the author's one Odin 3 try adds nothing a decision rests on"),
 ("XAD5","D12.170","the VPC typo fix 901c006e67 is D12.170; the A830 and 831 chip IDs are D12.168"),
 ("XAD6","D13.42","x86-64 Wine under Box64 in Bionic containers is D13.42; FEX's Linux mode only for the anti-cheat mode is D13.51"),
 ("XAL2","C5.3","C5.3's status already names both marks: GameNative F7 patch 0001 at 0.80 (D16.32), build 4's Automatic settings at 0.85 (D6.23)"),
 ("XAL3","L13.21","Box64 for all of Wine with an x86-64 Proton, the route on which the launcher failed on the Thor: L13.21 (and D13.42, D13.51)"),
 ("YZD5","D14.36","a visible DXVK_HUD shows DXVK is drawing: D14.36"),
 ("YZD11","D14.34","DXVK's AGENTS.md bars agents from opening issues or pull requests: D14.34 (C14.11, B14.7)"),
 ("ZMD2","D13.16","Proton 11's betas with FEX-2604 and 2605 are D13.16; the Steam Frame is in D13.15"),
]: HELD(sid,same,ch)

# ---------------- HOLD ----------------
for sid,why in [
 ("WED1",OOS+" (how FEX's release tags carry their notes; FEX-2605 a lightweight tag). Verified: git cat-file -t FEX-2605 prints commit"),
 ("WED3",OOS+" (commit counts per release range; verified 113/55, 122/54, 96/53)"),
 ("WED7",OOS+" (FIST operations avoiding TSO, and FEXGetConfig, a Linux tool not in a GameNative container; verified 788959a98 in FEX-2605)"),
 ("WED8",OOS+" (the 2026 x87 exactness and reduced-precision work; the engine choice itself is D13.219; consistent with VYD11's hold)"),
 ("WED9",OOS+" (the allocator switch from jemalloc to rpmalloc and its RLIMIT_DATA commit; verified 57504f235 FEX-2603, 5285020de FEX-2611)"),
 ("WED15",OOS+" (the list of removals that old notes and patches name; verified each commit; 065ea01e1 is also in D13.211)"),
 ("WED18",OOS+" (an IR rule that keeps faulting guest loads for HotSpot's null checks, in every build the phone can run; verified 46acbde3c in FEX-2611). Twin WFD13"),
 ("WED26","too thin to fold: a count of FEX's open pull requests and issues on 3 Dec and five titles, report only; #6150 is D13.130, #6072 is in the WED4 line, the rest name no fault on the phone's path"),
 ("WED29","too thin to fold: titles of open FEX issues on other games (AION 2, Planet Zoo 2, PGA TOUR 2K25, non-canonical pointers, debug registers), report only, no consequence for the phone named; consistent with VCD10's hold"),
 ("WED30","out of scope: who wrote FEX's 2026 commits; no setting, behaviour or version fact for running the games on this phone"),
 ("WFD1","a list that repeats watch items the chain holds line by line (D13.129-D13.131, D13.60, D13.211, L13.34, D13.133, D13.143, D13.204, D13.205, D13.18) or that this list folds (WED11, WED28)"),
 ("WFD4","method notes for dating FEX fixes whose facts the chain holds (D13.131 for the switch, D13.129 for range-only entries, L13.36 for cache-on timings); the one new detail, that FEX-2611.1's tag notes read only 'FEX Release FEX-2611.1', decides nothing"),
 ("WFD5",OOS+" (FEX's own change pattern for upstream commits; no F7 FEX patch is planned, C13.5)"),
 ("WFD9",OOS+" (an SHLD flags fix of FEX-2609, in every build the phone can run; verified 6646a5cc7)"),
 ("WFD11",OOS+" (the AffectsCodeGen field every option must carry since 8ccc8dab4; its cache-key effect is D13.62)"),
 ("WFD12",OOS+" (the VXar IR op, taken only with SVE128, which FEX turns off under Wine, D13.222)"),
 ("WFD13",OOS+" (guest load ops marked HasSideEffects so faulting loads are kept, for HotSpot; in every 2611 build; verified 4e1ad46b1). Twin WED18"),
 ("WFD17",OOS+" (FEX's unit test for the SHUFPS change)"),
 ("WFD18",OOS+" (how FEX's assembly-test harness compares results)"),
 ("WGD1","the classification into fourteen classes is the note's own and its base count did not reproduce (353 non-merge subjects with 'fix' since 1 Jan 2025 at efe2bb7, not 356); no fact for the phone beyond WGD2's examples"),
 ("WGD3",OOS+" (2025 fixes in every build the phone can run: CPUID as an instruction fence, ARM64EC inline SMC in one page, FP_XSTATE_MAGIC; 07a51e7f6 is D13.118)"),
 ("WGD4",OOS+" (the note's checklist for a private FEX patch; none is planned, C13.5; consistent with VWD3's hold)"),
 ("WGD6",OOS+" (a pitfall for private FEX patches, restating WFD11 and D13.211)"),
 ("WGD12","out of scope: how the files of expert/fex/ were written and checked, a note about the report folder, no fact for the chain"),
 ("WGD13","nothing left to fold: the two older statements it lists were corrected in place on 4 Dec (research/STALE-FIXED.md, expert/CHANGELOG.md), and D8.16, L8.9 and D13.136 hold the newer reading"),
 ("QED6","overtaken: its premise, that some DXVK package in C14.4's order might be ARM64EC, is answered by D15.41 (every package GameNative bundles or lists is x86-64), so the A/B changes one thing"),
 ("XLL2","wrong at its source: proton_11.0-2 already pins ntsync-android v0.2.0 (layout v10) since 7792b07b971 (24 Oct 2026, #102), and proton-11.0-2-20261120 carries it (build-proton.yml lines 119-121, 373, read in the clone), so moving a container from that 11.0-2 build to 11.0-3 crosses no v9-to-v10 break"),
 ("YBD1","contradicts the chain as written: FPS 01's undo list (delete STEAMHOST_LAUNCH_PARAMS and WINEDLLOVERRIDES, Wine back to proton-11.0-2-arm64ec-13) would remove what the only working launcher start used (D8.18: F7 Wine 7013 with both), so a measured GTA V run could not start; what the measured container keeps is the session's decision"),
 ("YLD2","out of scope: GameNative's WebView runtime for Chromium-based games (#1570) and 1.4.2's RPG Maker and CrossCode fixes; no game of this project uses it (verified #1570 in v1.4.1)"),
]: HOLD(sid,why)

ids=[l.split('\t')[0] for l in open('/tmp/claude-0/s/413540291416/scratchpad/fold/lists/p2-21.tsv')]
got=[d['staged'] for d in out]
missing=set(ids)-set(got); dup=[x for x in got if got.count(x)>1]
print("missing",missing,"dup",set(dup),"total",len(got),file=sys.stderr)
# order: data, logic, open; held/hold after
order={'D':0,'L':1,'C':2,'O':3}
def key(d):
    if d['action']=='fold': return order[d['kind']]
    return 5
out.sort(key=key)
with open('/tmp/claude-0/s/413540291416/scratchpad/fold/decisions/p2-21.jsonl','w') as f:
    for d in out: f.write(json.dumps(d,ensure_ascii=False)+'\n')
