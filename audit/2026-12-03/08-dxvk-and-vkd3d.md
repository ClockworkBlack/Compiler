# Audit 08: DXVK and VKD3D-Proton (links 14, 15)

**Result.** I checked 88 data lines, 61 logic and conclusion lines, 24 settings, 13 builds and 14 open items. Of the data lines, 78 match their sources, 3 drift slightly (D14.3, D14.31, D15.5), none is wrong or unsupported, and 7 cannot be checked offline; 6 logic or conclusion lines say more than their grounds. Ratings, out of 5: depth 4, accuracy 4, extensiveness 4, thoroughness 4. The most important finding is the DXVK version ladder for GTA V (L14.15, L14.21, C14.4, STATE open item 3):
- it claims "one change per step", but its second step changes the DXVK version and drops async together;
- its rule after a loss waits for an unreleased Mesa change, instead of first using the packages GameNative already lists to find the cause.

How I checked: every line against the repository's own sources. A line whose only repository record is a 3 Dec copy of the line itself (a "Corrected 3 Dec 2026 (chain D…)" note) counts as Not checkable offline, because checking it against its own copy would prove nothing. I did not re-read upstream code or web pages.

## Findings, most important first

**1. The DXVK ladder changes two things at once, and its loss rule skips the cheap tests.** Severity: **high** (changes a test and a decision).
- **Where:** L14.15, L14.21, C14.4, B14.3, O14.6, the "In which order" bullet (chain/14-dxvk.md:164), STATE open item 3, kit/manifests/gtav-legacy.json:161–163, and the source, research/upstream-dxvk/20 section 7.
- **Problem:**
  - **Step 2 changes two things.** L14.15 says "File 20's order changes one thing per step: gplasync 2.7.1-1 keeps async, 3.1.1 drops it" (chain/14-dxvk.md:87). Going from gplasync 2.7.1-1 to plain DXVK 3.1.1 changes the DXVK version (2.7 to 3.1: dxbc-spirv, the shader cache, every pass in a secondary) and drops async, both in one step. The manifest's own note rejects the old arm B because it "changes the version and drops async in one step" (gtav-legacy.json:163), then keeps a step that does exactly that.
  - **The loss rule blames one cause.** Step 1, from 2.4.1-gplasync to gplasync 2.7.1-1, spans three releases' changes (research/upstream-dxvk/20-dxvk-on-the-fold-7.md:148–150; D14.19, D14.41):
    - 2.5: timeline semaphores, a new allocator and the staging throttle;
    - 2.6: the tiler path;
    - 2.7: the state cache removed.
    
    Still, L14.21 reads a loss as 2.5's: "3.x keeps all that 2.5 brought, so the loss most likely carries over" (chain/14-dxvk.md:93). That ignores L14.8's reason to expect 3.x to help a game bound by its main thread: "DXVK 3.x takes translation off the game's thread entirely" (line 80).
  - **C14.4 drops part of its ground.** C14.4 leaves out L14.21's last sentence, the V38 or Banners-AIO arm that tests Mesa's zero-timeout fix with 2.5 and later. It says only: "If 2.7.1-1 loses, stay on 2.4.1-gplasync until a Turnip carries Mesa's !39751" (line 102). STATE item 3 copies it. !39751 is "still a draft, in no Mesa release" (L14.21, D12.75), so the rule can park the ladder for months. The exam's grader had already said that the "not throttled" result "does not follow for DXVK 2.5+" (chain/exam/grading/dxvk.md:134).
  - **No step checks for pipeline libraries.** Without them, a DXVK without async compiles every new state in full at its first draw (D14.11, L14.5). The plain 3.1.1 arm is fair only if O14.2's log shows "Graphics pipeline libraries supported" on V30.
  - **The verdict favours async.** f7 bench's late-frame verdict cannot see a draw that gplasync skipped. gplasync "skips a draw whose pipeline is still compiling" (D14.11), at the price of "objects missing for a frame or two" (D14.12). So on first visits, an async arm judged against an arm without async looks better than it is [inferred].
- **Evidence that cheap arms exist:**
  - GameNative already lists plain DXVK 2.7.1, 2.6.2 and 2.5.3, and gplasync 2.6.2-1 and 2.5.3-1 (research/gamenative/03-components-for-the-adreno-830.md:91–92; DXVK 20:29).
  - dxvk-gplasync has a `v3.1.1-1` tag (research/upstream-dxvk/19-forks-and-ecosystem.md:41), and the WCP hub publishes it (DXVK 19:70).
- **Fix:**
  - **The ladder:**
    1. 2.4.1-gplasync, the baseline;
    2. gplasync 2.7.1-1;
    3. plain DXVK 2.7.1, so that async is the only change (only if O14.2 shows libraries on V30);
    4. plain 3.1.1, so that the version is the only change;
    5. 3.2 from the hub.
    
    If V30 lacks libraries, keep async and import the hub's gplasync 3.1.1-1 for the version step (the route of O14.7).
  - **After a 2.7.1-1 loss:**
    1. Run 2.7.1-1 once more with `DXVK_CONFIG=dxvk.tilerMode=False`. That option name was read in master's code (D14.5), so check in the log that 2.7.1 takes it.
    2. Try gplasync 2.5.3-1, which isolates 2.5. If 2.5.3-1 holds, try 2.6.2-1.
    3. If the loss sits in 2.5, run the V38 or Banners-AIO arm on 2.5.3-1 (MR 44838).
    4. Only then wait for !39751.
  - **Judging async steps:** use the second pass of an area and S14.2's compiler item, and look for missing objects.
  - **Cost:** each arm is one run to fill the caches plus three measured runs (D14.19, C7.8), each from a cool start. The bisect runs only after a loss.

**2. The probe can already say which driver it ran on.** Severity: **medium** (adds a cheap step that settles an open question).
- **Where:** kit/wine/ENHANCED.md step 2, item 6 (line 45); C15.1; O12.1's probe runs; link 15's "Which driver ran the probe?".
- **Problem:** C15.1's status says "the probe file names no driver" (chain/15-vkd3d-proton.md:95), and ENHANCED.md:55 says the file "proves only a "gen8" driver name". But the repository already holds the pieces of an answer:
  - the probe loaded DXVK's dxgi.dll (D14.15);
  - patch 0011 lists `f7d3d12probe.exe` (patch 0011, line 281), writes its DXVK logs to Download/F7, and keeps a typed `DXVK_LOG_LEVEL=info` (D14.31);
  - by L14.20, a program that uses only DXVK's DXGI logs "the adapter and the gate" (chain/14-dxvk.md:92), and D14.32's device block "names the driver that ran".
  
  ENHANCED.md still asks only for "the `d3d12-probe*.txt` files, `vkd3d-f7d3d12probe.log` and `wine-events.log`" (line 45).
- **Fix:** for one probe run per driver, add `DXVK_LOG_LEVEL=info` (Edit container › Environment › +) and send `Download/F7/f7d3d12probe_dxgi.log`. Record its adapter block: the name, the "Driver :" line and the heaps. On V30, expect a Mesa Turnip driver line [inferred]. This settles C15.1's driver question without the 105 GB download. Two caveats:
  - that DXVK prints the adapter block when only DXGI is used rests on L14.20, not on a log anyone has read;
  - on 2.4.1 there is no "Skipping:" line, which exists only from 2.7 (D14.1).

**3. The DXVK ladder means something only on Legacy, and no Direct3D 11 program is in reach.** Severity: **medium**.
- **Where:** O14.6 "Needs"; STATE item 3 (the DXVK step A/B "once a game runs"); B14.6; C14.10.
- **Problem:** O14.6 needs "a GTA V edition in gameplay" (chain/14-dxvk.md:150).
  - **Enhanced is the wrong game for it.** Enhanced uses only DXVK's DXGI (L14.20), so a DXVK step there changes none of the Direct3D 11 machinery that L14.14–L14.21 reason about.
  - **A hub package may not even reach Enhanced.** Under DX Wrapper VKD3D, GameNative unpacks dxgi.dll "from the .tzst of the container's DXVK version …, never from an installed .wcp" (D15.40). D14.40 says the same of an imported .wcp. The hub's 3.1.1 and gplasync 2.7.1-1 are .wcp files (D15.41).
  - **Legacy is blocked.** Legacy is "Blocked by the account" (STATE, the Legacy row). That leaves B14.6's Direct3D 11 probe, still an idea, as the only near-term way to get DXVK's lines for O14.1 and O14.2.
- **Fix:**
  - Change O14.6's Needs to "GTA V Legacy (DX Wrapper DXVK) in gameplay".
  - Say that in Enhanced's container a DXVK change reaches only DXGI.
  - Move B14.6 up.

**4. The tiler paths in 3.x have a history of GPU hangs that the chain leaves out.** Severity: **medium**.
- **Where:** D14.6, S14.5, O14.6.
- **Problem:** S14.5 keeps `dxvk.tilerMode=False` "only to find a rendering fault" (chain/14-dxvk.md:119). The sources record hangs as well:
  - "3.0.1 turned secondaries **off on desktop GPUs**: they had caused rendering faults and GPU hangs that were hard to debug, and they mainly help tilers" (research/upstream-dxvk/04-command-stream-context-and-submission.md:54);
  - "a constant source of hard-to-debug rendering issues and GPU hangs" (research/adreno-830/notes/translation-layers.md:316);
  - since 3.0, Flush calls are ignored while a multisampled pass waits for its resolve (c276b56), "a heuristic whose author says it may or may not cause deadlocks" (DXVK 20:72). This matters only with MSAA on.
  
  From 3.1, every pass goes into a secondary command buffer (D14.6). Turnip draws DXVK games straight to memory anyway (D15.15, L14.4), so the tile-memory gain is small while the risk stays [inferred].
- **Fix:**
  - D14.6: add the hang history.
  - S14.5: "a rendering fault, a GPU hang or DEVICE_LOST".
  - O14.6: a hang or a misdrawn frame in the 3.1.1 or 3.2 arm gets one more run with `dxvk.tilerMode=False` before the arm is scored, with `DXVK_DEBUG=hang` on Turnip (finding 8).

**5. "With any version", for DXVK's frame limiter and its log line, rests on today's code.** Severity: **medium**.
- **Where:** S14.3, B14.4, O14.3, L14.20.
- **Problem:** S14.3 says DXVK's own limiter works "with any version: it sleeps on dxvk-frame and logs 'Enabling frame rate limiter (30.0 FPS)'" (chain/14-dxvk.md:117). The option `dxgi.maxFrameRate` is old, but the mechanism and the log line were read in master:
  - DXVK 09 was "Compiled … from DXVK `master` at `736e80b`" (research/upstream-dxvk/09-presentation-pacing-latency-hdr.md:3);
  - "the old limiter class was deleted on 2 Nov 2026" (line 9), after 3.1.1;
  - DXVK 20:112's "Every DXVK version" comes from the same reading of master.
  
  D14.32 itself says "in today's code", and O14.2 expects that "some of D14.32's lines … may be missing" on 2.4.1-gplasync (line 146). L14.20's "the gate" has the same gap: "Skipping:" exists only from 2.7 (D14.1).
- **Fix:**
  - S14.3: "the option works in every listed version; the sleep on dxvk-frame and the limiter line are master's. On 2.4.1-gplasync, judge the cap by frame times (HUD, f7 bench) and by the lines 2.4.1 actually prints."
  - The same caveat goes in B14.4's proof and O14.3's method.
  - L14.20: "on 2.4.1, a clean log says nothing about the gate in 3.x" (as L14.2 says).

**6. O14.1 and B14.2: the capability viewer sees neither Turnip nor what DXVK sees.** Severity: **medium**.
- **Where:** O14.1, B14.2.
- **Problem:** O14.1's method is "A Vulkan Hardware Capability Viewer report of each driver" (chain/14-dxvk.md:145). Turnip loads per app only, inside GameNative (D12.3), so a separate viewer app reads only the system driver [inferred]. And DXVK sees either driver through GameNative's Wrapper, which changes what is listed (translation-layers.md:138–139, the wrapper's source at HEAD). For every driver it:
  - always adds textureCompressionBC, depthClamp and others;
  - sets "`exts->KHR_present_wait = exts->KHR_timeline_semaphore`";
  - fakes `KHR_push_descriptor` for DXVK and vkd3d.
  
  On Qualcomm's driver it also:
  - logs "Disabling VK_EXT_line_rasterization" for DXVK;
  - logs "Faking VK_KHR_pipeline_library" for DXVK 2.7+;
  - blanks the float controls.
  
  No chain line records these changes, and L12.22 leaves open which wrapper code the phone runs.
- **Fix:**
  - O14.1 and B14.2: check DXVK's 53 rows against the info log's adapter and "Enabled extensions:" lines, which are what DXVK saw. Keep the viewer for the system driver's raw list (STATE item 1).
  - Add a data line on the Wrapper's DXVK changes: [doc] for the source at HEAD, [lead] for the package on the phone (L12.22).

**7. The kit collects the logs but drops the fields the first start is read by.** Severity: **medium**.
- **Where:** kit/f7kit/winediag.py; D15.42; B14.1.
- **Problem:** `f7 winediag` pulls .log and .txt files from Download/F7 (winediag.py:31–32). Then:
  - Its timeline prints only the keys in `_DETAIL_ORDER` (lines 103–104, used at line 113). They leave out dll.load's `name`, `kind` and `machine` (patch 0011, lines 82–83) and msgbox.show's `caption` and `text` (patch 0012, lines 77–88). D15.42's key reads exactly these: the box text with ERR_GFX_D3D_NOD3D12, and `"kind":"builtin"`.
  - Its error count matches only Wine's `err:channel:function` form (`\berr:([\w]+):([\w]+)`, line 356), so DXVK's and vkd3d-proton's own lines go unread.
  - No kit code parses `d3d12-probe.txt`.
- **Fix:**
  - Add `name`, `kind`, `machine`, `style`, `caption` and `text` to `_DETAIL_ORDER`.
  - Flag message boxes whose text holds "ERR_GFX" or "ERR_SYS".
  - Build B14.1 on the same input.

**8. Small fixes in link 14.** Severity: **low**.
- **S14.6** lists `DXVK_DEBUG=hang` without a version. Hang mode needs 3.0.2 or newer: "`hang` (find the command that hung the GPU, 3.0.2)" (research/upstream-dxvk/17-debugging-and-profiling.md:8; D14.37). The default 2.4.1-gplasync and gplasync 2.7.1-1 are older.
- **S14.4's** 2048 and 1024 would tell Enhanced less than the 4,096 MB it lists ("Enhanced lists 4096 MB", probe file line 85), and Enhanced reads DXVK's DXGI (L14.20). A game may refuse to start, or lower its settings, below its listed memory [inferred]. Write "Legacy only".
- **L14.6:** "the driver's own" cache is shown only for Turnip: Mesa's cache is on in GameNative's default environment (`MESA_SHADER_CACHE_DISABLE=false MESA_SHADER_CACHE_MAX_SIZE=512MB`, kit/f7kit/manifest.py:30). For Qualcomm's pipeline cache, "No source was found" (translation-layers.md:376), so an arm of 2.7 or later on Qualcomm's driver may compile on every run.
- **D14.30:** the tiler reading needs "from 3.0". Cached mapped memory came with 3.0 (`e3d3f69`, DXVK 20:74). The default 2.4.1-gplasync has no tiler mode at all, so GTA V's built-in profile does matter there. L14.16 already says "from 3.0".
- **The frame-rate bullet** (chain/14-dxvk.md:159) says "the track's README (finding 3) and STATE still speak of the field". But STATE item 3 now says "GameNative 1.4.1 has no DXVK frame-rate field". Keep the README (research/upstream-dxvk/README.md:11) and drop STATE.
- **O14.10** says "No basis", but the mechanism is known. DXGI passes the cap "through `IDXGIVkSwapChain2::SetTargetFrameRate`; without that interface no limit is applied" (research/upstream-dxvk/claims-ledger.md:37, C-13). It is vkd3d-proton's command queue that makes the swap chain DXGI wraps (research/upstream-dxvk/11-dxgi.md:58). So expect the cap to work only if vkd3d-proton's swap chain implements that interface, which nobody has read.

**9. Labels and sources.** Severity: **low**.
- **D14.3's label** "[8E] (FauxVkDB, three dumps)": the three Qualcomm dumps are capability files that other 8 Elite phones posted on GitHub (translation-layers.md:22, 444–445), and that note could not reach FauxVkDB (line 354). The facts match ("256 (3 dumps)", line 183).
- **[F7] for another owner's phone:** D14.3, D14.9, D14.28 and D14.37 label another owner's Fold 7 [F7]. The chain README allows that if the line says whose phone. This audit's rule keeps [F7] for the owner's phone, and "[8E] (another owner's Fold 7)" would keep the two apart.
- **D14.31** leaves out `trace`: "`none`, `error`, `warn`, `info` (default), `debug`, `trace`" (research/upstream-dxvk/13-configuration-reference.md:31). DXVK 17:16 leaves it out too.
- **D15.5** cites the probe file for "Wine 7014", but the file says "Wine: 11.0" (line 5). The 7014 comes from ENHANCED.md's device result ("the first run on Wine 7014", line 55).

**10. The probe's summary and the log key.** Severity: **low**.
- **B15.1:** the summary's tiled-texture and rasterizer-ordered-view lines come from pass 1 (`configured`, kit/wine/tools/d3d12probe/f7d3d12probe.c:903–906), like the shader-model line it already plans to fix (line 901). C15.5 says to read pass 2's tiled lines, so print pass 2's in the summary too.
- **D15.42** and ENHANCED.md's log key have no row for ERR_SYS_SYSREQ_GPU, a stop that the Enhanced note lists: "an ERR_GFX_D3D_NOD3D12 or ERR_SYS_SYSREQ_GPU box" (research/fps/notes/gap-gtav-enhanced.md:163).

**11. L15.18 weighs only vkd3d-proton.** Severity: **low**.
- **The choice:** L15.18 picks Proton Experimental or bleeding-edge for a DroidDeck A/B by their vkd3d-proton alone.
- **What it leaves out:**
  - Valve's Proton builds DXVK as ARM64X too (D15.43).
  - The FEX wiki says Enhanced "hooks dxgi vtable functions" (D15.28).
  - DXVK's own hot-patchable swap chain came only in the 3.2 tree, for Shrek 2 Remastered (research/upstream-dxvk/15-build-packaging-native-arm64x.md:64).
- **Why it most likely does not matter:** PR #3217 names the command queue as the only vtable Enhanced needs [inferred].
- **Fix:** record Experimental's DXVK version beside its vkd3d-proton.

## Every data line

D: data. L: logic. C: conclusion. S: setting. B: build. O: open item. The numbers are the line IDs of each link.

| ID | Verdict | Note |
|---|---|---|
| D14.1 | Match | DXVK 03, "The short version". |
| D14.2 | Match | data/vulkan-features.tsv: 53 required, 117 optional. |
| D14.3 | Minor drift | Label credits FauxVkDB with three dumps that came from GitHub posts (translation-layers.md:22, 354, 444–445); [F7] for another owner's phone (finding 9). Facts match line 183. |
| D14.4 | Match | DXVK 20 §2. |
| D14.5 | Match | DXVK 03 §7; claims ledger. |
| D14.6 | Match | DXVK 20:70–75. Leaves out the hang history and c276b56's warning (finding 4). |
| D14.7 | Match | DXVK 20 §2; DXVK 08:39, 54. |
| D14.8 | Match | Banana Native log, line 154. |
| D14.9 | Match | A830 lists. [F7] label: finding 9. |
| D14.10 | Match | DXVK 03 §3–4. |
| D14.11 | Match | DXVK 07. |
| D14.12 | Match | DXVK 20 §5; [inferred] as labelled. |
| D14.13 | Match | DXVK 11 §3; claims ledger. |
| D14.14 | Match | DXVK 05 §4; DXVK 20 §6. |
| D14.15 | Match | Probe file lines 28, 36–38. |
| D14.16 | Match | DXVK 04. |
| D14.17 | Match | DXVK 20:170 [other: AYN Thor]. |
| D14.18 | Match | Probe file line 8, "Processors: 8"; DXVK 07 §4. |
| D14.19 | Match | DXVK 20 §5; DXVK 19:41 (gplasync's cache option gone in v2.7-1). |
| D14.20 | Match | DXVK 20 §5, §7. |
| D14.21 | Match | data/releases.tsv; DXVK 01 §3. |
| D14.22 | Match | DXVK 20:147. |
| D14.23 | Match | DXVK 20:148, 155; DXVK 19:70. |
| D14.24 | Match | DXVK 20:155. |
| D14.25 | Match | DXVK 20:157–163. The order itself is the problem (finding 1). |
| D14.26 | Match | DXVK 09 §3–4, read in master (finding 5). |
| D14.27 | Match | DXVK 09 §1; DXVK 20 §4. Applies to DXVK's own presenter (Coverage, item 6). |
| D14.28 | Match | DXVK 09 §5; DXVK 20 §2, §4. [F7] label: finding 9. |
| D14.29 | Match | The part that stands, against DXVK 15 §4. |
| D14.30 | Match | data/app-profiles.tsv:76; DXVK 14:41. Needs "from 3.0" (finding 8). |
| D14.31 | Minor drift | Leaves out `trace` (DXVK 13:31). Patch 0011:325–332 matches. |
| D14.32 | Match | DXVK 20:179–186, "in today's code" as stated. |
| D14.33 | Match | DXVK 17 §6; DXVK 18 §1. |
| D14.34 | Match | DXVK 20 §10; DXVK 15 §7. |
| D14.35 | Match | Claims ledger, "On the Fold 7". |
| D14.36 | Match | DXVK 17 §2; DXVK 16 §6. |
| D14.37 | Match | DXVK 17:8 (3.0.2); A830 lists. [F7] label: finding 9. |
| D14.38 | Match | Claims ledger; config-options.tsv:99 (enablePresentTiming true, dxvk.conf False). |
| D14.39 | Match | DXVK 10 §8; DXVK 21 §3. |
| D14.40 | Match | GameNative 03:95 and the Enhanced check, row 05 (the hub's .wcp, PR #2343); DXVK 20:29 (3.2 not offered). "x86-64" rests on D15.41, and the import path on code reads; neither can be checked offline. |
| D14.41 | Match | DXVK 18 §4; DXVK 04 §5. |
| D14.42 | Not checkable offline | CI page. DXVK 15:70 is a copy of this line. |
| D14.43 | Match | Measurements check, row 28: "Budget 512 or 2048 (vs 1024): both run into the memory wall again"; FPS 04:192. |
| D14.44 | Not checkable offline | Fits the Enhanced check, line 49 (RP6, "GPU-limited at ~47 fps in both runs"). The fps and cycle figures appear only in DXVK 20:170, a copy. |
| D15.1 | Match | Vulkan 07 §3. |
| D15.2 | Match | Stock check, verdicts (row 35). |
| D15.3 | Match | Vulkan 11 §2; Vulkan 07 §3. The source's list is open-ended ("and more"). |
| D15.4 | Match | Translation check verdicts; probe README. |
| D15.5 | Minor drift | Cites the probe file, which says "Wine: 11.0" (line 5); 7014 comes from ENHANCED.md:55. Values match lines 50–58 and 66–73. |
| D15.6 | Match | Adreno 830 report. |
| D15.7 | Match | Probe file lines 7, 37–38. 0.9 × 5,334 = 4,801 against 4,805, "about 90 %"; the translation check notes the gap. |
| D15.8 | Match | Stock note; log line 141. |
| D15.9 | Match | Log lines 157, 164. |
| D15.10 | Match | Translation check rows 13, 15, 16 (512.800.72). |
| D15.11 | Match | Stock check verdicts. |
| D15.12 | Match | Stock check, verdicts and corrections. |
| D15.13 | Match | A830 table. |
| D15.14 | Match | Custom check; Turnip 02 §1. |
| D15.15 | Match | Adreno 830 report; custom check. |
| D15.16 | Match | Adreno 830 report; Turnip 01 §1. |
| D15.17 | Match | Silicon check; Turnip 03 §4. |
| D15.18 | Match | Adreno 830 report; silicon check. |
| D15.19 | Match | Turnip 02 §6, [lead]. |
| D15.20 | Match | Adreno 830 §3.2; custom check; translation-stack check row 28. |
| D15.21 | Match | Adreno 830 §3.2 [other: AYANEO Pocket FIT]. |
| D15.22 | Match | Turnip 01 §1, §3; Turnip 03 §5. |
| D15.23 | Match | Turnip README; Vulkan 10 §1; translation check row 10. |
| D15.24 | Match | A830 table. |
| D15.25 | Match | Vulkan 03 §5–6; Turnip 01 §4. |
| D15.26 | Match | Adreno 830 §8.4; Horizon check. |
| D15.27 | Match | As a record; replaced by D15.44. |
| D15.28 | Match | Wine and Proton 02 §1 (lines 42–53); Enhanced note, claim 01. |
| D15.29 | Match | Wine and Proton 02 §1. |
| D15.30 | Match | DXVK 11 §5; DXVK 16 §1. |
| D15.31 | Match | ENHANCED.md; Enhanced note; Wine and Proton 01, [lead] as labelled. |
| D15.32 | Match | DXVK 19:77. |
| D15.33 | Match | Firmware 02 §2.1. |
| D15.34 | Match | Probe file lines 50, 66. |
| D15.35 | Match | As a record; Enhanced check; GameNative 03 §5. |
| D15.36 | Match | Wine and Proton 01, [lead]. |
| D15.37 | Not checkable offline | The build recipe is recorded only in copies of this line (Enhanced note:207; check row 05's 3 Dec note). The branch and base are quoted on their own in row 05. |
| D15.38 | Match | Enhanced check, row 05: id 3.1-gn1-0, the hosted file name, review comments quoting the dropped "DXVK 3.1.1 (ARM64EC)" entry, no arch field. |
| D15.39 | Match | Enhanced check, row 07 ("commit text and `#ifdef __arm64ec__`"). The count of 18 entries is not quoted. |
| D15.40 | Not checkable offline | Only copies of this line (STALE-FIXED.md:253; check row 07's 3 Dec note). |
| D15.41 | Not checkable offline | Wine and Proton 02:344 is the desk read's own record. |
| D15.42 | Match | ENHANCED.md, "What to send after a run"; patch 0011:82–83; patch 0012:77–88. |
| D15.43 | Not checkable offline | Wine and Proton 02:293's 3 Dec note is a copy. That file's own line said ARM64EC, as link 15's list of disagreements notes. |
| D15.44 | Not checkable offline | Translation check:192 and the STALE-FIXED rows are copies. |

Totals: link 14, 40 Match, 2 Minor drift, 2 Not checkable offline; link 15, 38 Match, 1 Minor drift, 5 Not checkable offline.

## Logic and conclusions

I checked 61 lines (L14.1–L14.21, C14.1–C14.11, L15.1–L15.19, C15.1–C15.10). The other 55 follow from their grounds, and their statuses are no stronger than those grounds. Six have a problem:

| ID | Problem | Severity |
|---|---|---|
| L14.15 | "Changes one thing per step" is false for its second step, which changes the version and drops async. The manifest's own note says the same of the old arm B (gtav-legacy.json:163). | high (finding 1) |
| L14.21 | Reads a 2.7.1-1 loss as 2.5's, although the step also holds 2.6's tiler path and 2.7's removal of the state cache (DXVK 20:148–150). "Carries over" ignores L14.8's reason why 3.x may help. | high (finding 1) |
| C14.4 | Narrower than its ground: it drops L14.21's V38 or Banners-AIO arm, and no step checks for pipeline libraries. STATE item 3 copies it. | high (finding 1) |
| L14.6 | "The driver's own" cache is shown only for Turnip (manifest.py:30); Qualcomm's is unknown (translation-layers.md:376). | low (finding 8) |
| L14.20 | "Answers … the gate" holds only from 2.7, when "Skipping:" appears (D14.1). On 2.4.1, a clean log says nothing about the gate in 3.x, as L14.2 itself says. | low (finding 5) |
| L15.18 | Weighs only vkd3d-proton; Valve's DXVK is ARM64X too (D15.43). | low (finding 11) |

## Preparedness: settings, builds, open items

**Settings (24 checked).**
- **What holds:**
  - The menu paths match ENHANCED.md steps 2–4 and links 16–17: Edit container › Graphics, Environment or General; Settings › Emulation › Contents Manager.
  - Each setting's state says what was run. Only the defaults are "in use" for DXVK. S15.1, S15.2, S15.12 and S15.15 are "in use for the probe" by the record of its set-up, and none is in use with the game.
  - The environment variables are spelled as their sources give them: `DXVK_CONFIG` without quotes and joined by ';' (D17.17), and `FD_DEV_FEATURES=supports_double_threadsize=0`.
- **Problems:**
  - S14.3: finding 5.
  - S14.4: Legacy only (finding 8).
  - S14.5: hangs (finding 4).
  - S14.6: 3.0.2 or newer (finding 8).
  - S14.7: its `dxvk.tearFree`, and the present-mode order it rests on (D14.27), belong to DXVK's own presenter. Direct3D 12 frames go through vkd3d-proton's swap chain (DXVK 11:58), so for Enhanced S14.7 most likely applies only in part [inferred].

**Builds (13 checked).**
- **What holds:** the rejected builds (B14.8–B14.11, B15.2) each say what would reopen them.
- **Problems:**
  - B14.3 is the only DXVK build marked built, and its arms carry finding 1.
  - B14.1, B14.2, B14.4, B14.5, B14.6 and B15.1 are ideas.
  - B14.6 should move up (finding 3), B14.2's method is wrong for Turnip (finding 6), B14.4's proof leans on a log line read in master (finding 5), and B15.1 should print pass 2's tiled line (finding 10).

**Open items (14 checked).**
- **What holds:** each item has a method, its needs and, before the run, an expectation with a reason.
- **Exceptions:**
  - O14.6: only "No basis" for speed.
  - O14.10: "No basis", though the claims ledger's C-13 gives one (finding 8).
- **Problems:**
  - O14.1's method (finding 6).
  - O14.3's limiter line (finding 5).
  - O14.6 needs Legacy, a hang rule, a check for pipeline libraries and a fair judge for async (findings 1, 3, 4).

**What the kit captures.**
- **The DXVK log run (S14.1, O14.2):**
  - F7 Wine 7014's patch 0011 writes DXVK's logs to Download/F7: warn by default, or info when typed (lines 325–332).
  - `f7 winediag` collects them, but nothing reads DXVK's lines (finding 7), and B14.1 is an idea.
  - No Direct3D 11 program can produce the lines today (finding 3).
- **The probes (O12.1, O15.1, O15.3, O15.4):**
  - The probe writes `d3d12-probe.txt`, but no kit code reads it, so four or five driver probes get compared by hand.
  - ENHANCED.md does not ask for the probe's DXGI log (finding 2).
- **The DXVK version A/B (O14.6):**
  - The manifest's dxvk test holds the arms (gtav-legacy.json:154–163), and they carry finding 1.
  - f7 bench's late-frame verdict judges each run; `f7 ab` decides on medians (STATE item 5), which suits the cap A/B badly and an async arm worse (finding 1).
  - There is no Enhanced manifest.

## Coverage: what the sources hold that the chain lacks

1. **The packages a bisect needs:** plain DXVK 2.7.1, 2.6.2 and 2.5.3, and gplasync 2.6.2-1 and 2.5.3-1, are in GameNative's list (GameNative 03:91–92; DXVK 20:29). No chain line names them (finding 1).
2. **The hub's x86-64 gplasync 3.1.1-1** (DXVK 19:41, 70) is the async step into 3.x. D16.18 names only its ARM64EC twin.
3. **The Wrapper's DXVK changes** (translation-layers.md:138–139) have no chain line (finding 6).
4. **The hang history of 3.x** on tilers (DXVK 04:54; DXVK 20:72; translation-layers.md:316) is missing (finding 4).
5. **`dxvk.enableDescriptorUpdateTemplates`:** the one write option on the legacy binding path that both Adreno drivers use. It is off by default and missing from dxvk.conf (DXVK 08:37, 62; config-options.tsv:92). DXVK 08:94 adds that FEX makes CPU time costlier on this phone. It is worth one A/B only if O14.4 finds dxvk-cs to be the limit.
6. **vkd3d-proton's own swap chain:** only Direct3D 11 swap chains own DXVK's presenter; vkd3d-proton's command queue makes the Direct3D 12 one (DXVK 11:58). So for Enhanced, D14.27, L14.11 and S14.7 apply only in part, and O14.10 has a known mechanism (C-13).
7. **vkd3d-proton issue #2399:** black textures on distant objects in Enhanced, fixed on 26 Mar 2025 by PR #2416, after 2.14.1 (research/fps/notes/gap-gtav-enhanced.md:55). That is a reason, specific to this game, for 3.1 over 2.14.1, and L15.12, C15.4 and S15.1 do not cite it.
8. **The RayQuery tier check:** D15.44 records the commit (166ff4e, after 3.1) without weighing it. The translation check leaves open "whether Enhanced uses inline ray queries behind a runtime check" (translation-layers.verify.md:101), and V30 has ray queries (D15.23) [lead].
9. **ERR_SYS_SYSREQ_GPU** (gap note:163) has no row in the log key (finding 10).
10. **The RP6 run's process CPU:** the Enhanced check, line 49, quotes 132.7 % for x86-64 against 108.5 % for ARM64EC; D14.44 leaves it out. With the cycles per frame about level (D14.44), the drop in CPU time most likely reflects clock speeds, since power control was off, not less work [inferred]. It does not change C14.9.
11. **Files never linked from the chain:**
    - DXVK 02 (architecture) adds nothing beyond D14.16;
    - DXVK 08 backs D14.7 and adds item 5;
    - DXVK 12 (Direct3D 9 and 8) has no use for GTA V;
    - DXVK 22 is a glossary;
    - data/ backs D14.2, D14.21, D14.30, D14.31 and D14.38 (app-profiles.tsv:76 has GTA5.exe only; config-options.tsv:104 and 108 hold `dxvk.maxFrameRate` and `dxvk.tilerMode`).

## Expert review

**(a) Wrong or outdated claims.**
- **L14.15**, "one thing per step": wrong for its second step. High confidence (finding 1).
- **L14.21**, "the loss most likely carries over": a leap from one cause among several. High confidence.
- **C14.4 and STATE item 3**: narrower than L14.21. High confidence; it is a reading of the text.
- **S14.3**, "with any version": not supported beyond master's code. Moderate confidence (finding 5).
- **S14.5**, "only to find a rendering fault": leaves out hangs. Moderate to high confidence (finding 4).
- **S14.6**: hang mode does not exist before 3.0.2. High confidence.
- **The frame-rate bullet** (chain/14-dxvk.md:159) is stale about STATE. High confidence.
- **Beyond what I can check:** everything dated after mid-2026: DXVK 3.0–3.2, vkd3d-proton 3.1 and its master, Mesa's merge requests of October and November 2026, Proton 11.0-3, GameNative 1.4.x, and Turnip V30 and V38. I judged those only against the repository's own reading of them.
- **What fits my own knowledge (to mid-2026):**
  - DXVK 2.5's memory rework, 2.6's tiler work and 2.7's removal of the state cache fit D14.21.
  - The feature-level rules of D15.2–D15.3 fit Direct3D 12's own definitions: 12_0 needs tiled resources tier 2, resource binding tier 2 and typed UAV loads; 12_1 adds rasterizer-ordered views and conservative rasterization.

**(b) Missing considerations that would change a test or setting.**
1. **The ladder:** check for pipeline libraries before a step without async, and do not judge async by late frames alone (finding 1). Moderate to high confidence.
2. **The probe's DXGI log at info level** names the driver now, without the download (finding 2). Moderate confidence: it rests on L14.20.
3. **The MR 44838 arm belongs in any test of DXVK 2.5 or later.** Every submission from 2.5 signals and waits on a timeline (D14.23), and the zero-timeout fix changes how Turnip waits on KGSL (D15.20) [inferred]. Moderate confidence.
4. **A later A/B on compile time** with GameNative's ARM64EC build of vkd3d-proton 3.1 (`vkd3d-proton-arm64ec-3.1-gn1.wcp`, built but not listed, D15.37). There the hook fix is active (D15.39), and vkd3d-proton's own shader translation would run natively instead of under FEX [inferred]. D15.35's Hades II run (equal CPU at a 60 fps cap, AYN Odin 3) did not measure compile time. Low priority: only after a first start works.
5. **S14.4** must stay off Enhanced (finding 8).

**(c) Ratings (1–5).**
- **Depth 4.**
  - For: link 15 reaches the source code (D15.2's tier rules, D15.4's single device, D15.39's macro, L15.4's test of four numbers), and link 14 reads DXVK's gate row by row (D14.1, D14.2).
  - Held back by: the version reasoning stops at file 20's single cause (L14.21).
- **Accuracy 4.**
  - For: 78 of the 81 checkable data lines match, 3 drift slightly (D14.3, D14.31, D15.5), and none is wrong.
  - Held back by: S14.3, S14.5, L14.15, L14.21 and C14.4 claim more than their grounds.
- **Extensiveness 4.**
  - For: the gate, binding, the tiler path, memory, pacing, logs, ARM64EC and ARM64X, versions, tiers, the hook and the fallbacks are all there.
  - Missing: the Wrapper's DXVK changes, the hang history of 3.x, the packages a bisect needs, vkd3d-proton's own swap chain, #2399 and ERR_SYS_SYSREQ_GPU.
- **Thoroughness 4.**
  - For: every L, C, S, B and O line traces to IDs and states its status, and the open items carry expectations.
  - Held back by: O14.1's method, O14.6's choice of edition, O14.10's "No basis", and no kit code that reads DXVK or probe output (B14.1, B14.2 and B14.6 are ideas).

## Fix queue

| Where | Change | Evidence |
|---|---|---|
| L14.15; chain/14-dxvk.md:164; research/upstream-dxvk/20 §7 | Drop "one thing per step". Ladder: 2.4.1-gplasync, gplasync 2.7.1-1, plain 2.7.1 (only with libraries on V30), plain 3.1.1, 3.2; without libraries, keep async through the hub's gplasync 3.1.1-1 | gtav-legacy.json:163; GameNative 03:91–92; DXVK 19:41, 70 |
| L14.21, C14.4, STATE item 3 | After a 2.7.1-1 loss: one run with dxvk.tilerMode=False, gplasync 2.5.3-1 (then 2.6.2-1), the V38 or Banners-AIO arm, and only then !39751. C14.4 should carry L14.21's arm | DXVK 20:148–150; chain/14-dxvk.md:93, 102; exam grading dxvk.md:134 |
| B14.3, O14.6, gtav-legacy.json dxvk test | The same arms. Needs: "GTA V Legacy (DX Wrapper DXVK)". Judge async on second passes and with S14.2's compiler item. Hang rule | L14.20; D15.40; D14.11, D14.12 |
| ENHANCED.md step 2 item 6; O12.1's probes; C15.1 | One probe run per driver with DXVK_LOG_LEVEL=info; send f7d3d12probe_dxgi.log; record the "Driver :" line | L14.20; D14.15; D14.32; patch 0011:281; ENHANCED.md:45, 55 |
| D14.6, S14.5, O14.6 | The hang history; "a rendering fault, a GPU hang or DEVICE_LOST"; one run with tilerMode=False before scoring a 3.x arm | DXVK 04:54; DXVK 20:72, 76; translation-layers.md:316 |
| S14.3, B14.4, O14.3, L14.20 | The mechanism and log lines are master's; on 2.4.1 judge by frame times and by the lines 2.4.1 prints | DXVK 09:3, 9; D14.32; O14.2 |
| O14.1, B14.2; a new data line in link 14 | The viewer reads only the system driver; DXVK's view is in its info log; record the Wrapper's DXVK changes ([doc] HEAD, [lead] on the phone) | D12.3; translation-layers.md:138–139; L12.22 |
| B14.6 | Move up: the only Direct3D 11 program in reach while Legacy is blocked | STATE, Legacy row; C14.10; O14.2 |
| kit/f7kit/winediag.py | Add name, kind, machine, style, caption, text to `_DETAIL_ORDER`; flag ERR_GFX and ERR_SYS boxes; read DXVK's own lines | winediag.py:103–104, 356; patch 0011:82–83; patch 0012:77–88; D15.42 |
| S14.6 | "DXVK_DEBUG=hang (3.0.2 or newer)" | D14.37; DXVK 17:8 |
| S14.4 | "Legacy only" | Probe file line 85 |
| L14.6 | "Mesa's cache on Turnip; Qualcomm's unknown" | translation-layers.md:376; manifest.py:30 |
| D14.30 | "from 3.0" | DXVK 20:74 |
| chain/14-dxvk.md:159 | Drop "and STATE" | STATE item 3 |
| O14.10 | Expect: works only if vkd3d-proton's swap chain implements IDXGIVkSwapChain2 | claims-ledger.md:37; DXVK 11:58 |
| D14.3 | Say where the three dumps come from | translation-layers.md:22, 354, 444–445 |
| D14.3, D14.9, D14.28, D14.37 | "[8E] (another owner's Fold 7)" in place of [F7], if [F7] is kept for the owner's phone | chain README, "How to read it" |
| D14.31 | Add `trace` | DXVK 13:31 |
| D15.5 | Cite ENHANCED.md for 7014 | Probe file line 5; ENHANCED.md:55 |
| B15.1 | Print pass 2's tiled-texture and ROV lines in the summary too | f7d3d12probe.c:901–906 |
| D15.42; ENHANCED.md log key | Add ERR_SYS_SYSREQ_GPU | gap-gtav-enhanced.md:163 |
| L15.12, S15.1 | Cite #2399's fix as a reason for 3.1 | gap-gtav-enhanced.md:55 |
| L15.18, S15.14 | Note Experimental's DXVK version beside its vkd3d-proton | D15.43; D15.28; DXVK 15:64 |
| research/STALE-FIXED.md; research/STATE.md | A row for each corrected statement; STATE item 3 in the same commit | CLAUDE.md, "Keep the memory current" |

## Outside my scope

- kit/f7kit/winediag.py:262 still tells the reader to use Wine "proton-11.0-2-arm64ec-7001"; 7014 is current.
- research/upstream-dxvk/17-debugging-and-profiling.md:90 names CI artifacts `dxvk-win-<branch>-<sha>`, which DXVK 15:70 corrects to one merged artifact.
- research/upstream-dxvk/README.md:11 (finding 3) still describes "the container's DXVK frame-rate field"; D17.42 says no screen sets it.
- research/adreno-830/notes/translation-layers.md:315 says to avoid a typed DXVK_CONFIG because it replaces "the dialog's memory, device and compiler-thread values". D17.17 says GameNative's own value is unreadable to DXVK, so nothing is lost (link 17).
- research/fps/notes/gap-gtav-enhanced.md:14: GameNative's Rockstar stand-in is "wired but never run" for Enhanced, and C15.7's plan relies on it (links 8 and 16).
- chain/07, D7.13 labels other owners' telemetry [F7] (link 7).
