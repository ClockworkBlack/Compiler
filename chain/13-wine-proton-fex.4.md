# Link 13, page 4: Wine, Proton and FEX: the Windows base under GameNative, continued

Page 4 of [link 13](13-wine-proton-fex.md), whose first page holds the question, what the link rests on and the earlier lines. Lines here continue link 13's numbering (`python3 kit/f7.py chain next 13` gives the next free IDs) and are never moved to another page.

## Data

| ID | Fact | Label | Source |
|---|---|---|---|
| D13.260 | What TSO does inside FEX: with TSOEnabled each integer load becomes an acquire (ldapur with LRCPC2, else ldapr with LRCPC, else ldar) and each store a release (stlur with LRCPC2, else stlr), and HalfBarrierTSOEnabled back-patches an unaligned access to a plain access plus a barrier, which FEX warns 'can be dangerous due to aligned loadstores through the same code now become non-atomic'; accesses through RSP (the stack) are never TSO. Off, they are plain loads and stores, and with half-barrier off the back-patched ones get no barrier (NonAtomic). Performance turns both off (D17.21). | [doc] | [expert/fex/06-memory-model-tso-smc-signals.md](../expert/fex/06-memory-model-tso-smc-signals.md): the options table (lines 68 and 71), line 62 (RSP) and section 4, 'GPR loads' and 'GPR stores' (lines 85–92) |
| D13.261 | FEX's HandleErrata() turns LRCPC2's LDAPUR off (SupportsTSOImm9 false) when any core is an Arm Neoverse V2, V3, V3AE, Cortex-X3, X4, X925, C1-Ultra or C1-Premium (Arm erratum 3877900: LDAPUR runs with full acquire ordering, a large slowdown). Qualcomm Oryon is not on the list, and the check also runs under Wine, so on the Fold 7 (the probe's CPU name 'Oryon-1') FEX's TSO loads use ldapur if its cores report LRCPC2, as the Snapdragon 8 Elite entries do (D13.23) [inferred; the phone's host features are unread]. | [doc]; the CPU name [F7] (the probe) | [expert/fex/01-tree-build-config.md](../expert/fex/01-tree-build-config.md) line 359; [expert/fex/06-memory-model-tso-smc-signals.md](../expert/fex/06-memory-model-tso-smc-signals.md) line 96; [expert/fex/05-flags-x87-and-vectors.md](../expert/fex/05-flags-x87-and-vectors.md) line 218 (HandleErrata on the Wine path); [expert/fex/07-code-cache-and-performance.md](../expert/fex/07-code-cache-and-performance.md) line 287; [kit/wine/results/2026-12-02-d3d12-probe-1.txt](../kit/wine/results/2026-12-02-d3d12-probe-1.txt) line 9 |
| D13.262 | FEX 2611-gn-8 (22 Nov) already holds patches 0001–0013 of GameNative's FEX series (gn-7 of 15 Nov, v1.4.1's default for new containers, D16.7, stops at 0012), among them fixes for protected launchers and anti-tamper stepping, volatile code regions made opt-in (FEX_EXP_VOLATILE=1), a load fence next to volatile metadata that fixed a Counter-Strike 2 crash, and WoW64 exception fixes. 0013, 'Windows: honor ExtendedVolatileMetadata ranges and whole-module entries', in every tag from gn-8 to gn-13, translates a block lying wholly inside a FEX_EXTENDEDVOLATILEMETADATA range or named module without TSO for its integer loads and stores; listed instructions and Unity's displacement accesses keep TSO, vector accesses follow the global vector setting, and a block crossing the boundary keeps TSO. Upstream FEX since FEX-2608, the pin included, and so gn-7, relaxes a block only if it also holds an instruction listed by the image's own PE volatile metadata or by the entry, so there a range-only or module-only entry changes nothing in an image without PE volatile metadata; FEX PR #6150 (open on 3 Dec) would bring 0013's logic upstream. Refines D13.17: which gn tag holds which patch, and what 0013 does. | [doc] | [research/13-wine-proton/02-open-questions-answered.md](../research/13-wine-proton/02-open-questions-answered.md), section 2 ('honouring FEX_EXTENDEDVOLATILEMETADATA ranges' among the patches in gn-8); [expert/fex/09-wine-arm64ec-and-wow64.md](../expert/fex/09-wine-arm64ec-and-wow64.md), section 7, 'Extended volatile metadata' and 'In flight' (lines 235–243); [expert/fex/11-bleeding-edge-2026.md](../expert/fex/11-bleeding-edge-2026.md), section 9, item 1 (line 557); chain D16.7; github.com/GameNative/FEX, gamenative/series at tags gn-7, gn-8, gn-9, gn-10, gn-11 and gn-13 and patch 0013's commit message, read 5 Dec 2026 |
| D13.263 | The Sleep(0) throttle's one figure: in proton-wine PR #143, a closed draft, WINE_SLEEP0_THROTTLE=100,50 cut a Unity render thread on an AYN Odin 3 from 64.0 % to 42.8 % of a core (NtYieldExecution 30.6 % to 3.7 %) at an unchanged 60.0 fps, p95 16.9–17.0 ms, one launch each, the CPU at 96–100 °C in both. In GTA V on the AYN Thor one worker spent 99.6 % of its ntdll samples in NtDelayExecution, 'a polling loop that burns 42 % of a fast core'. Whether GameNative's builds, which carry PR #119's switch, honour the 100,50 form is not shown (S13.3). | [8E] (AYN Odin 3, another game); [other] (AYN Thor) | [research/fps/notes/gtav-translation-stack.md](../research/fps/notes/gtav-translation-stack.md), claims translation-stack-07 and -14 (lines 32 and 39) and the Odin 3 table (line 117); [research/STALE-FIXED.md](../research/STALE-FIXED.md) line 392 |
| D13.264 | On an AYN Odin 3 (8 Elite, fan; cpu_capacity 792 ×6, 1024 ×2, no little cores), proton-wine PR #121 moved one of DOOM 2016's eight worker threads (WorkerThread_02, about 21% of a core like each of the others; the main thread stayed on all cores) to the two prime cores at nice −10: 52.1 against 51.5 fps standing still (52.6 against 52.1 in motion), p95 23.1 against 22.8 ms, CPU 78.5 against 69.5 °C, one launch each. Two Mono games (Cult of the Lamb, Terraria) hung and the PR is parked; uclamp returns EPERM to an app, while sched_setaffinity and nice down to −20 work. | [8E] (AYN Odin 3, another game) | [research/fps/notes/gtav-translation-stack.md](../research/fps/notes/gtav-translation-stack.md), claim translation-stack-15 (line 40) and the Odin 3 table (line 118); [research/fps/notes/verification/gtav-translation-stack.verify.md](../research/fps/notes/verification/gtav-translation-stack.verify.md), translation-stack-15 (line 17) and 'New findings' item 7 (line 47) |
| D13.265 | At Wine's tag wine-12.0-rc1 (4 Dec 2026), `dlls/kernelbase/debug.c` still rejects a lowercase drive letter, and no WineHQ merge request changes that check (only !621 of 2022, on name length). | [doc] | gitlab.winehq.org wine/wine, tag wine-12.0-rc1, read 4 Dec 2026 |

## Logic

| ID | From | Therefore |
|---|---|---|
| L13.54 | B13.2, D8.41, D15.42, C15.7, L15.10, S15.12, S17.14, L8.11 | The lean build (B13.2) is for Legacy's play, not for Enhanced's first start: it drops 0011's dll.load events (d3d12.dll native or Wine's own, and when d3d12core.dll loads) and its DXVK and vkd3d-proton warnings, and 0012's message boxes, both written through 0002's event log (D8.41, D15.42), and Enhanced's first start is read from exactly those logs (C15.7, L15.10). So that start stays on 7014 (S15.12, S17.14) even once a lean build exists, and Enhanced moves to a lean build only after it has started [inferred]. |
| L13.55 | D13.261, D1.29, D13.23, L13.13, L13.14 | The AYN Thor's Snapdragon 8 Gen 2 has Arm Ltd cores on FEX's erratum list (D13.261), so its FEX either had no LDAPUR (an extra address step on every offset load) or ran it at full acquire cost; Oryon keeps it. So TSO should cost the Fold 7 less than the Thor's +3 to +9 % for TSO off (D1.29): that range is an upper bound to test with one Intermediate-against-Performance A/B on late frames, not an estimate, and gives no reason to leave Intermediate [inferred]. |
| L13.56 | D13.262, D1.10, D7.7, D13.57, L13.14, C7.3 | FEX_EXTENDEDVOLATILEMETADATA=GTA5.exe is no narrower TSO: on GameNative's FEX gn-8 or later it turns integer TSO off for nearly every block of the game's own image (D13.262), while TSO off crashed GTA V on two devices (D1.10, D7.7) and FEX expects it to break multithreaded programs (D13.57); on gn-7 it most likely does nothing, as Legacy's GTA5.exe most likely carries no PE volatile metadata (its load config is unread: llvm-readobj --coff-load-config). Keep it out of play; at most one A/B after a floor exists on Intermediate, judged on crashes and late frames [inferred]. |
| L13.57 | D17.50, D13.75, D13.242, D13.23, D13.57 | On the Fold 7's CPU (LRCPC and LRCPC2, no LRCPC3: D13.23) Intermediate's TSO costs acquire/release forms of scalar loads and stores (`ldapur`/`stlur`) and no barriers on vector work, since VectorTSO and MemcpySetTSO are off; Performance removes the scalar ordering too, which FEX's own text says is "Highly likely to break any multithreaded application". So TSO off is not a safe speed-up here, and Intermediate already skips the costliest (vector) part [inferred; that the Oryon cores are off the ARM-core erratum list is inferred from their implementer] |

## Conclusions

| ID | From | Conclusion | Status |
|---|---|---|---|

## Settings: what can be changed without building anything

| ID | Setting | Where | Effect | State | From |
|---|---|---|---|---|---|

## Builds: what could be made, and what would prove it

| ID | Build | Rests on | Proof | Status |
|---|---|---|---|---|

## Open items: the data still missing

| ID | The missing data | How to get it | Needs | We expect | It decides |
|---|---|---|---|---|---|

## Where the detail is

| ID | Topic | Read | What is there |
|---|---|---|---|
