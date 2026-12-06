> The working record of one checker, 5 Dec 2026. The staged lines in [../README.md](../README.md) are the final form: times there are in UTC, pins read "repo at X", and later findings are added (for Banana Native, BBD10 answers the open item on `dm_thermal_now`).

# FEX claims FX1–FX10: checked at the sources (5 Dec 2026)

Method: blobless git clones of FEX-Emu/FEX and utkarshdalal/GameNative in `a scratch clone: `, files read at pinned commits (`git show`, raw.githubusercontent.com), line numbers counted by me. **`gh api` returned 403 for both repositories in this session** ("GitHub access to this repository is not enabled"), so PR state, merge time and the release-notes bodies come from git, not the API: GameNative squash-merges, and each PR's squash commit on `master` carries "(#N)" in its subject. A PR's "state: merged" below means "its squash commit is on master"; the API was not read.

Pins used:
- FEX `FEX-2611.1` = `4f9c1f1e36443d22d7655477e34f51b95b685bf1` (11 Nov 2026); `FEX-2611` = `8f92e80dccd043e5f9e2cec1be69f5168562eab9`; **`FEX-2612` = `76adaa0f69d5534cd4d6978983d3a165ae39242c` (annotated tag "FEX Release FEX-2612", 4 Dec 2026 14:23 −08:00)**; main = `18f5d523395020de468d61bccfbf7e790b8c416f` (4 Dec 2026, "Merge pull request #6203").
- GameNative v1.4.1 = `14c590537e29b0e31a02a69490e464db48ec7f53`; v1.4.2-prerelease = `f674209e7dc2130f4f1495d51a1d7cb7da7550b1`; master = `7230fa92a6d217163626cb90c8aee3f337da52d7` (5 Dec 2026, #2569).
- GameNative/FEX: tags are named `gn-7` `6e1003396e351e89ba9fbc04b4bf8a87ed004c99`, `gn-8` `1c5699f322ab52dbefc0a03eee8d64fd1256ea8e`, `gn-13` `1afd77deea6135c4f5985ffdf1cfec030918e7b2` (= branch `gamenative` head); default branch `main` = `555e8bd2d1f07fc7455e21324c9f9c7303c7ee7d`. GameNative's manifest names the packages `FEXCore-2611-gn-N.wcp` (id `2611-gn-13`); "2611-gn-13" is not a git tag.

## Verdicts

### FX10 (priority). GameNative master moved past f674209 on 4 Dec with #2562 (27468b6) and #2358 (bfc724a)
- **VERDICT: corrected.** #2562 is right; #2358 is wrong.
- Supported wording: master moved past `f674209` with four commits, 4–5 Dec 2026 (oldest first): `0cbeb249fe82cd411397d41115392247396e11e7` #2563 (Headless Steam presence), **`27468b677a2f4806f83d4d666005a27a4dd00781` #2562, committed 4 Dec 2026 14:40:34 +05:30 (09:10 UTC)**, `4e1ccf5a45055e41ea343388d725c31344776b5d` #2564 (store helper downloads), `7230fa92a6d217163626cb90c8aee3f337da52d7` #2569 (membership dialog); later on 5 Dec `da25a4185` #2570 (quick menu) and `41de9fdb3` #2567 (neuralscale), master at the fact-check's `git ls-remote`. Tag `v1.4.2-prerelease` still points at `f674209` (`git ls-remote`, 5 Dec). **#2358's squash commit `bfc724ae96f72ba514f6074ebddf2fd472428f31` is dated 7 Nov 2026 15:03 +05:30 and is an ancestor of v1.4.1 (`14c5905`)**: it is in the phone's own version, not after f674209. Gemini read the *last-commit* line wrongly; besides, the file's last commit on master is `f674209` (#2560), not bfc724a, and the file has 1,238 lines at f674209 and master (1,164 at v1.4.1), not 1,120.
- What #2562 changes (`git show --stat 27468b6`): 10 files, +144 −12: the five wrapper archives (`app/src/legacy/assets/graphics_driver/wrapper*.tzst`, `wrapper-gamenative`, `-leegao`, `-legacy`, `-v2`, `wrapper`), `app/src/main/assets/graphics_driver_download.json` (20 lines), `app/src/main/cpp/extras/container/CMakeLists.txt`, `tools/build-adrenotools-libs.sh`, new `tools/check-container-libs.sh` and `.github/workflows/wrapper-archives.yml`. Commit message, copied: "The libraries rebuilt for Android 17 listed libandroid.so as a dependency. A game process cannot load it on Samsung and Xiaomi devices, so the wrapper failed to create a Vulkan instance with a custom driver."
- Pin: GameNative `27468b677a2f4806f83d4d666005a27a4dd00781` (parent `0cbeb249…`), commit message lines 3–5 of the body.
- Gemini's quote ("Wrapper driver: custom drivers load again on Samsung and Xiaomi (#2562)") is the commit subject verbatim: appears.
- Label [doc]. Chain: **adds to D16.10, D16.3, D16.50 and the STATE risk** "one of c1dc119's 20261127 wrapper archives failed to load the driver on a Samsung tablet with a Mali GPU": the upstream fix names the cause (libandroid.so dependency on Samsung and Xiaomi). The archives #2520 brought, which v1.4.2-prerelease (`f674209`) and the F7 base `c1dc119` carry, are the ones #2562 replaces [inferred from the file list; the archive contents were not unpacked]. Agrees with D16.35/D16.49 (tag at f674209).

### FX1. VectorTSOEnabled false, MemcpySetTSOEnabled false, HalfBarrierTSOEnabled true
- **VERDICT: confirmed, and completed** (Gemini's read was unpinned and lacked TSOEnabled).
- At FEX-2611.1, `FEXCore/Source/Interface/Config/Config.json.in` (812 lines), the memory-ordering options, all in one block:
  - `TSOEnabled` L605–613, Default "true": "Controls TSO IR ops." / "Highly likely to break any multithreaded application if disabled."
  - `VectorTSOEnabled` L614–621, "false": "When TSO emulation is enabled, controls if vector loadstores should also be atomic."
  - `MemcpySetTSOEnabled` L622–630, "false": "When TSO emulation is enabled, controls if memcpy and memset should also be atomic." / "Only affects REP MOVS and REP STOS instructions"
  - `HalfBarrierTSOEnabled` L631–639, "true": "When TSO emulation is enabled, controls if unaligned loads and stores should be backpatched to half-barrier atomics." / "Can be dangerous due to aligned loadstores through the same code now become non-atomic."
  - `StrictInProcessSplitLocks` L640–648, "false" (FX8).
  - `KernelUnalignedAtomicBackpatching` L649–656, "true", AffectsCodeGen "false".
  - `VolatileMetadata` L657–665, "true": "Use volatile metadata in PE files to inform TSO instructions when available." / "When metadata is unavailable falls back to the currently enabled TSO options."
  - `ExtendedVolatileMetadata` from L735, str, default "": "Configuration provided volatile metadata. Only implemented for WoW64/arm64ec." … "Default disables TSO in the module, unless instructions overlap the range".
  - Also `Multiblock` L4–12, "true": "Controls multiblock code compilation" / "Can cause long JIT compilation times and stutter".
- Changed since: at main `18f5d52` the same blocks sit 2 lines lower (TSOEnabled L607); the only diff in the file is two added lines `ENABLESVE2P1`/`DISABLESVE2P1` (L66–67). FEX-2612 has the same diff.
- Gemini's quote of VectorTSOEnabled matches L614–620 verbatim. Its "TSOEnabled block omitted by the viewer" caveat is now closed.
- Which ARM instructions (the brief's question; Gemini did not reach it). FEX-2611.1, `FEXCore/Source/Interface/Core/JIT/MemoryOps.cpp` (file blob `d7b716ca…`, identical at FEX-2612 and main):
  - `DEF_OP(LoadMemTSO)` L767–854. Scalar loads use `ldapur*` with an offset when `HostFeatures.SupportsTSOImm9` (L779–800), else `ldaprb`/`ldaprh`/`ldapr` when `SupportsRCPC` (L801–815), else `ldar*` (L816–830), each but the 1-byte one followed by `nop()` "// Half-barrier once back-patched.". Vector loads are plain `ldr`/`ld1b` with `dmb(ARMEmitter::BarrierScope::ISHLD)` after them only `if (CTX->IsVectorAtomicTSOEnabled())` (L848–851).
  - `DEF_OP(StoreMemTSO)` from L1791: `stlurb`/`stlurh`/`stlur` with SupportsTSOImm9 (L1803–1824), else `stlrb`/`stlrh`/`stlr` (L1825–1839); vector stores get `dmb(ARMEmitter::BarrierScope::ISH)` before them only under IsVectorAtomicTSOEnabled (L1841–1844).
  - `Source/Common/HostFeatures.cpp` at FEX-2611.1 L500–501: `SupportsRCPC = Features.Supports(...LRCPC)`, `SupportsTSOImm9 = Features.Supports(...LRCPC2)`; L360–361 the `LRCPC`/`LRCPC2` override options; L464–472 switch SupportsTSOImm9 off only for listed ARM-designed cores (V2, V3, X3, X4, X925, V3AE, C1Ultra, C1Premium; erratum 3877900, L448–455).
  - So on a CPU with LRCPC and LRCPC2 and an implementer other than ARM, scalar TSO loads are `ldapur*`, stores `stlur*`; vector accesses are plain with no barrier under default VectorTSOEnabled=false [inferred: the Fold 7's Oryon cores are Qualcomm-implemented, so the ARM-core erratum list does not apply; the phone's MIDR is unread].
- Label [doc]. Chain: agrees with D13.57 (TSOEnabled text), L13.14; adds instruction-level detail L13 has not got.

### FX2. GameNative's default preset is Intermediate, via FEXCorePresetManager.getEnvVars
- **VERDICT: confirmed, and the per-preset values (Gemini: unchecked) are now read.**
- v1.4.1 `14c5905`, `app/src/main/java/com/winlator/xenvironment/components/BionicProgramLauncherComponent.java` L83 `private String fexcorePreset = FEXCorePreset.INTERMEDIATE;` and L308 `EnvVars fexPreset = FEXCorePresetManager.getEnvVars(context, fexcorePreset);` (at f674209: L85 and L322). `com/winlator/container/Container.java` L136 also defaults to `FEXCorePreset.INTERMEDIATE`.
- `com/winlator/fexcore/FEXCorePresetManager.java` (230 lines, **identical at 14c5905 and f674209**), `getEnvVars` L19–90. Values, copied:

| Preset (lines) | TSO | VECTORTSO | MEMCPYSETTSO | HALFBARRIERTSO | X87REDUCEDPRECISION | MULTIBLOCK | extra |
|---|---|---|---|---|---|---|---|
| STABILITY (22–29) | 1 | 1 | 1 | 1 | 0 | 0 | |
| COMPATIBILITY (30–37) | 1 | 1 | 1 | 1 | 0 | 1 | |
| INTERMEDIATE (38–45) | 1 | 0 | 0 | 1 | **1** | 1 | |
| PERFORMANCE (46–53) | 0 | 0 | 0 | 0 | 1 | 1 | |
| EXTREME (54–65) | 0 | 0 | 0 | 0 | 1 | 1 | `FEX_SMALLTSCSCALE=1`, `FEX_VOLATILEMETADATA=1` |
| DENUVO (66–79) | 0 | 0 | 0 | 0 | 1 | 1 | Extreme's two plus `FEX_SMCCHECKS=full`, `FEX_HIDEHYPERVISORBIT=1` |

  (Variable names are `FEX_TSOENABLED`, `FEX_VECTORTSOENABLED`, `FEX_MEMCPYSETTSOENABLED`, `FEX_HALFBARRIERTSOENABLED`, `FEX_X87REDUCEDPRECISION`, `FEX_MULTIBLOCK`.) Custom presets (L80–87) take their stored variables.
- Gemini's quote appears verbatim at L83 (v1.4.1) / L85 (f674209, master). Its "bfc724a" pin is wrong (see FX10).
- Label [doc]. Chain: agrees with D17.21 on TSO and Multiblock; **adds**: Intermediate, Performance, Extreme and Denuvo also set x87 reduced precision on (Stability and Compatibility off); Extreme and Denuvo are Performance's six values plus the extras listed. `FEX_VOLATILEMETADATA=1` equals FEX's own default "true" (FX1).

### FX3. At bfc724a neither FEX_ENABLECODECACHINGWIP nor FEXOfflineCompiler64 appears in BionicProgramLauncherComponent.java
- **VERDICT: refuted.** The variable is set in that file at v1.4.1, f674209 and master.
- v1.4.1 L478–484: comment "Code-map capture (input for offline code caches, uploaded after exit) is decided here, after every preset and container variable has been merged, so nothing can override the gate."; L480–481 remove `FEX_ENABLECODECACHINGWIP`; L482 `if (FexCodeMaps.captureEnabled(context, contentsManager, container)) {`; L483 `(fexContainerConfig ? fexConfig : envVars).put("FEX_ENABLECODECACHINGWIP", "1");`. At f674209 (= master's file) L463–495: the same plus `FEX_CODEMAPINDIRECTBRANCHES`, `FEX_CODEMAPEXTENSIONS`, `FEX_ENABLECODEMAP` removed first (L465–470), set from `FexCodeMaps` (L471–482), and `FEXCoreManager.writeAppConfigOverrides(...)` (L494–495).
- The `FEXOfflineCompiler64` test is not in that file but in `app/src/main/java/app/gamenative/utils/FexCodeMaps.kt` at v1.4.1 L52–53: `installDir != null && File(installDir, "system32/FEXOfflineCompiler64.exe").isFile`; `captureEnabled` L69–74 = `PrefManager.fexCodeMapUploadEnabled && supportsCodeMaps(...)`. Upload: `app/gamenative/api/CodeMapApi.kt` L14 "Uploads one gzipped FEX code map with its metadata to POST /api/code-maps." (URL `${GameNativeApi.BASE_URL}/api/code-maps`, L30).
- Gemini's "no quote" stands as an empty search; it is wrong.
- Label [doc]. Chain: **agrees with D13.53** (its lines 478–484 at 14c5905 match; "f674209 does the same" holds and f674209 adds three more code-map variables). Gemini's FX3 must not enter the chain.

### FX4. GameNative/FEX main has no gamenative/UPSTREAM, gamenative/series or patches
- **VERDICT: confirmed (narrow), and completed.** `main` = `555e8bd2…`, an upstream FEX commit of 18 Sep 2026 ("Merge pull request #5971 from Sonicadvance1/252", also on FEX-Emu's branch `FEX-2611_1`); `gamenative/series` and `gamenative/UPSTREAM` return 404 there.
- The series is on branch `gamenative` = tag `gn-13` `1afd77de…`: `gamenative/UPSTREAM` reads `FEX-2611.1`; `gamenative/series` lists 24 patches, 0001–0024 (0001 "windows-fixes-for-protected-launchers-that-decry" … 0013 "windows-honor-extendedvolatilemetadata-ranges-and-wh", 0014–0024 all "codemap-…"). At `gn-8` the series has 13 lines (0001–0013) and at `gn-7` 12 (0001–0012); neither has `gamenative/UPSTREAM` (404). The branch holds the patch files, not a patched tree (`Config.json.in` is absent there).
- Memory ordering in the series: only 0005 ("FEXCore: fence plain loads before volatile-metadata TSO loads", adds `OrderMetadataLoad(IsTSOEnabled(Class))` in `OpcodeDispatcher.h`) and 0013 (volatile-metadata ranges; touches `Config.json.in` for ExtendedVolatileMetadata) touch TSO paths; no patch's added or removed lines change a `*TSOEnabled` default (grep of `+`/`-` lines of all 24).
- Label [doc]. Chain: agrees with D13.17 (0001–0013 in gn-8) and M13.5; **adds** gn-7 = 0001–0012 and gn-13's base FEX-2611.1.

### FX5. FEX's 39-bit vs 47-bit address-space handling not found
- **VERDICT: unchecked** (a non-finding; a partial lead only). FEX-2611.1 `FEXCore/Source/Utils/Allocator/64BitAllocator.cpp` L186–196 `OSAllocator_64Bit::DetermineVASize()` sizes its range as `1ULL << FEXCore::Allocator::GetHostVABits()`, i.e. from the host's bits. This is FEX's Linux-side allocator; under GameNative's ARM64EC Wine the address space is Wine's, which I did not read. Label [lead].

### FX6. TPIDRRO_EL0 for RDPID/RDTSCP, from the FEX-2611 release notes
- **VERDICT: corrected (source moved).** The release notes were not readable (API 403). The commit itself confirms the mechanism and the numbers: `2d4f40bf7b6e5b69e6b2b7f8da26b49486ccd869`, authored 2 Nov 2026 13:40 −08:00, "Wire up support for using TPIDRRO as CPU core index on Linux", an ancestor of FEX-2611. Message, copied: "We have a prctl to tell if the TPIDRRO is filled with the CPU core index or not." and "This allows us to maintain compatibility with Arm64ec and also accelerate RDPID/RDTSCP."; its benchmark: `rdpid, 596166460, 4684500, 127.26, …` before and `rdpid, 596882100, 607743500, 0.98, …` after (cycles average 127.26 → 0.98). Code at FEX-2611.1 `Source/Common/HostFeatures.cpp` L607–612: `return prctl(PR_GET_TPIDRRO_CPU, 0, 0, 0, 0) == 1;`; L381 the `TPIDRRO` override option; `Config.json.in` L144 "{enable,disable}tpidrro: Will force enable or disable tpidrro for CPU index even if the host doesn't support it".
- Gemini's "CPUID core index" and the kernel-history sentence were not checked. Whether the Fold 7's 6.6 kernel answers the prctl is unread [inferred: unlikely]. Label [doc].

### FX7. FEX-2611.1 is the newest release; #6123 merged on main; FEX 2612 seen only on third-party pages
- **VERDICT: corrected.** **`FEX-2612` is tagged upstream**: `76adaa0f…`, annotated tag dated 4 Dec 2026 14:23:25 −08:00 ("Docs: Update for release FEX-2612"). (The GitHub Release object was not read: API 403.) #6123 (cjacek/ymmstate) merge commit `1800ddad5dfefe25bead77540b07e39056fc294a`, 11 Nov 2026 11:02 −08:00, is on main and in FEX-2612, not in FEX-2611.1. "WOW64: Enable AVX support" `5009290f7b3d9e4c806c4a264fc03479c0914d9d` (21 Nov) is in FEX-2612. FEX-2611.1 sits on a side branch (`FEX-2611_1`, 7 commits off FEX-2611); main has **156 commits (100 non-merge) since FEX-2611** at `18f5d52`, 2 of them after FEX-2612. `K1r0h/FEX-xla` exists (Gemini found "no repository"): branches `main` `3ee25399…`, `xla` `56435ea1…`, tag `FEX-2611.1-xla` `a1c2067e…`.
- Label [doc]. Chain: **contradicts D13.18** on today's state ("FEX-2612 was not out on 2 Dec" was true then; it is out since 4 Dec) and on its count: D13.18's "349 commits since" does not match 156 (with merges) / 100 (without) counted at main `18f5d52`; D13.18's source may have counted differently (unknown). Updates L13.16's watch item.

### FX8. StrictInProcessSplitLocks default false
- **VERDICT: confirmed.** FEX-2611.1 Config.json.in L640–648 (main L642–650): Default "false", AffectsCodeGen "false", "Strict global lock when handling an unaligned atomic that crosses a 16-byte or cacheline granularity" / "This is required to ensure a split-lock doesn't tear inside the process". Gemini's quote matches verbatim. Label [doc]. Chain: adds to the TSO option list (L13.14).

### FX9. MemStoreTSO emits stlrb/stlrh/stlr
- **VERDICT: confirmed, wording loose.** The lambda `MemStoreTSO` is at FEX-2611.1 MemoryOps.cpp L1914–1926 inside `DEF_OP(MemSet)` (from L1864), used for **REP STOS (memset) when `IsMemcpyAtomicTSOEnabled()`** (L1867), i.e. only with MemcpySetTSOEnabled on (off by default and in Intermediate). Copied: `stlrb(Value.W(), TMP2);` (1 byte), `case 2: stlrh(Value.W(), TMP2); break;`, `case 4: stlr(Value.W(), TMP2); break;`, `case 8: stlr(Value.X(), TMP2); break;`. Gemini's quote matches. General scalar TSO stores are `DEF_OP(StoreMemTSO)` (FX1): `stlur*` on LRCPC2 hosts, `stlr*` otherwise. Label [doc].

## Staged lines

Moved to [../README.md](../README.md), the only copy, so each ID is defined once.
