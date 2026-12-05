# 08: a seeded random sample of 55 staged data lines from chain-inbox/2026-12-04-queue-labels/ (one line from each of 55 of its 106 slices; 1,345 data lines in all)

*The reviewer's report of 5 December 2026, as written, kept as the evidence behind the fixes. Only its scratch paths were shortened. This session read each finding again at its source before changing anything; the [README](README.md) says what changed and which findings were not taken up, and why.*

Reviewed 5 Dec 2026. Sources read: the clones `banana` (`origin/android` at `f906fa0b`, tags v0.3.54 and v0.3.55-preview, commit `dfbe300a`), `mesa` (`d6cc2dc2e495`, `origin/main`, mesa-26.3.0), `fex` (`01bcd23c8`, `b9fc587ac`, `efe2bb7`), `dxvk` (`8bca3646`, v2.4.1, v2.5), `gamenative` (`7db6dde` and its parent, v1.3.0, v1.4.0, v1.4.1, `origin/master`), `proton-wine` (`pr/142`), `gtav-android` (`4abe481`: README.md, docs/how-it-works/PERFORMANCE.md, docs/guides/TESTING.md); my own clones of GrapheneOS `platform_build_release` (branch 17, `ae3ffb8d`) and pavelgajdo/Hokkaido (android-0.8.0, android-0.8.1); the Gitea API of git.eden-emu.dev (BananaNative pulls 524, 620, 659, 660, 661, 662; issue 98; release v0.2.9); raw.githubusercontent.com (google/perfetto `docs/concepts/config.md`; GoRhanHee/android_kernel_samsung_sm8750_pa2q at `72b1dfeb`, three battery-driver files; AOSP frameworks/base android16-release `GraphicsEnvironment.java` through a mirror; LineageOS/android_device_google_caimito lineage-22.2 `power_profile.xml` and AOSP's default; AnkaNative README; mkerrisk/man-pages `sched_setaffinity.2`; GameNative v1.4.1 `PresentExtension.java`); developer.android.com (NDK `a-native-window`, `games/sdk/frame-pacing`, `topic/performance/rendering/inspect-gpu-rendering`); `git ls-remote` of GameNative/rgschost, WinNative-Emu/WinNative, GrapheneOS build_release, tarikbc/gtav-android; the phone's logs of 1, 2, 3 and 4 Dec (runs A and E) and their notes in `research/12-fold7-heat-fix/logs/`; the repository's reports each line cites; web search snippets (weak evidence, said where used) for hosts that are blocked (samsung.com, news sites, reddit, YouTube, notebookcheck, gamenative.app, dri-devel archives).

## Counts
| Verdict | Data lines |
|---|---|
| primary-ok | 29 |
| repo-ok | 20 |
| drift | 5 |
| wrong | 0 |
| stale | 1 |
| unverifiable | 0 |

**Estimate for the 1,345 lines.** Wrong or stale: 1 of 55 = 1.8 % (Wilson 95 % interval 0.3–9.6 %), about 24 lines (4–129). Weighted for slice size (one line was drawn per slice, and TXD11's slice holds 31 lines), 4.4 %, about 60 lines (bootstrap over slices, 95 %: 0–13 %). Counting drift too: 6 of 55 = 10.9 % (Wilson 5.1–21.8 %), about 147 lines (69–294); weighted 15.2 % (3.7–29.4 %).

**Which lines fail.** By the line's own source kind: lines restating a report's reading of an upstream source (`src`) fail 4 of 16 (TXD11, KRD6, KPD9, KMD5); `report` lines 2 of 30 (JQD1, TWD4); `repo` lines 0 of 9. By discipline: lines bound for the Banana Native links (3, 6, 18) fail 3 of 11 (TXD11, KRD6, KPD9: a project that changes daily, read weeks earlier or through a report that dropped a detail); everything else 3 of 44. By label: [doc] 2 of 24 (both Banana Native), [report] 2 of 8, [other] 1 of 3, [inferred] 1 of 7; [F7] 0 of 3, [8E] 0 of 2, [lead] 0 of 5, [vendor] 0 of 3. Every line read at a pinned commit (Mesa, FEX, DXVK, AOSP, the Samsung kernel mirror, GameNative tags) and every phone-log line held. The commonest failure is a lost qualifier of the source's own (a correction, a version, a device, "for beta testers"), not a wrong number. 20 of the 55 could be checked only against the repository (the primary host was blocked), so the true rate among those is less certain.

## Every data line
| ID | Verdict | Checked at | Note |
|---|---|---|---|
| KDD17 | repo-ok | `research/06-switch-2-games-natively-alongside-windows-stack.md` §2.2 | Matches the report with its hedges ("anecdotal", older than the system-driver advice); the YouTube comment itself could not be reached. |
| NRD3 | primary-ok | `research/pool/registry/settings.yaml` (`keep`); `kit/pool/sourcepool/registry.py:37`; `render.py:547`; `build.py:478` | The repository is the primary source: 45 days, 30 days and 6 months as set. |
| UAD2 | primary-ok | `git ls-remote` GameNative/rgschost (5 Dec: asks for credentials); gamenative `origin/master` `THIRD_PARTY_NOTICES:262–276` | Still unreadable: the source is "intentionally absent (maintained in separate private repositories, not committed here)". |
| KUD4 | primary-ok | Gitea API `BananaNative/pulls/659` (body; merged 30 Nov 2026) and `/pulls/660` | Odin 3, System driver, 2.0–2.5 s, force-stop at 5 s, longest frame 378 ms: as in the PR body. |
| JAD9 | primary-ok | google/perfetto main `docs/concepts/config.md` lines 239, 244, 258 | All three quotes exact; the page gives no power or heat figure. |
| JBD6 | primary-ok | Computed: 1−2·0.5⁵ = 93.75 %; 1−2·0.5⁶ = 96.875 %; n = 10, ranks 2–9: 97.85 % | The binomial coverage figures hold. |
| TFD1 | repo-ok | Report section cited; samsung.com blocked; search snippets (weak) | Snippets agree the Light profile is not applied to games; Samsung's two pages could not be opened. |
| KGD9 | primary-ok | `research/11-claude-fact-check-of-gemini-f7rk-unified.md` §8 | Grades as quoted (Ship of Harkinian's reads just "Unknown"); the report is the primary source of its own grades. |
| NLD1 | repo-ok | `research/vulkan/sources.md`; news sites blocked; search snippets (weak) | Snippets date Lepton and FEX on Steam to 2–3 Aug 2026; the line's missing dates could be filled once a page opens. |
| TED1 | primary-ok | pa2q mirror at `72b1dfeb`: `sb_pass_through.c` 135, 138, 147; `sb_full_soc.c` 511–514; `sec_charging_common.h` 340 | Every condition and line number matches; Galaxy S25+ source, named as such. |
| JED3 | repo-ok | 1 Dec log lines 1445 (45.8 / 52.5 ms) and 1518 (1,996 / 1,958 MHz); arithmetic | Inputs match; at the encoder's logged 1,958 MHz the scaling gives 3.09 GHz, not 3.15 (inside "about"). |
| UED17 | repo-ok | `research/adreno-830/notes/emulator-ecosystem.md` "Claims"; web search | Matches the report and its [lead] label; search did not find the guide. |
| TXD11 | stale | banana `origin/android` `f906fa0b` `dm/games/0400486024DEC000/README.md` 377, 389, 393; run A log line 343 | 7 Nov figures: the note now gives 42,848 shaders and, after fixes, 42,848 of 42,848; the phone's library logs 42,848. F2. |
| UWD2 | repo-ok | `research/adreno-830/notes/horizon.md` §3; Google's blog through search snippets (weak) | Quote matches the report; press of 1–2 Dec agrees; no graphics change named. |
| UYD3 | primary-ok | `research/10-gemini-fact-check-of-research-archive.md` §1 | The raw report says "15.5–61 µs per call vs. 0.1 µs native", sourceless; [lead] fits. |
| UXD8 | primary-ok | fex `01bcd23c8` (11 Nov 2026, branch FEX-2611_1, tag FEX-2611.1); main twin `b9fc587ac`, in `efe2bb7` | Subject, date and "Happens on Frame." match. |
| JKD1 | primary-ok | mesa `d6cc2dc2e495` `src/freedreno/vulkan/tu_lrz.cc` 40–43, 1452–1459; same on main and 26.3.0 | Matches; other invalidating cases (ALWAYS, NOT_EQUAL with write) are left out, not contradicted. |
| JFD4 | repo-ok | gtav-android `docs/guides/TESTING.md` 53–54 (57.1 / 52.5); JED4's watts | Inputs match; 9 % of 1.0–1.7 W is 0.09–0.15 W; an estimate, labelled [inferred]. |
| KWD4 | primary-ok | 1 Dec log line 183 (swapchain 1080x2520) and 1468 (2184x1968) | Both screen sizes are in the phone's log; that log also holds a mid-run unfold (table below). |
| ULD9 | repo-ok | `research/adreno-830/notes/verification/performance-power-observability.verify.md:24` (perf-power-obs-05); notebookcheck blocked | Figures match the fact-check row; the review could not be opened. |
| JVD3 | repo-ok | `research/13-banana-native/07-alternatives-comparison.md` §7; DroiX through search snippets (weak) | Snippet: DroiX's page updated 4 Sep 2026, FSR 3; 5.3.5 appears in another snippet. |
| KQD10 | primary-ok | Gitea API pulls 620, 524, 661, 662 (5 Dec) | All four still open and `mergeable: false` on 5 Dec. |
| URD1 | primary-ok | developer.android.com `ndk/reference/group/a-native-window` | API 37, the CPU-throttling stall and the advice to turn throttling off: as stated. |
| USD3 | primary-ok | `git ls-remote` WinNative-Emu/WinNative (5 Dec) | Newest tag still v0.8.0-beta; the FauxVkDB part only in the repository (site blocked). |
| KPD9 | drift | Gitea API `issues/98` (body); release v0.2.9 (10 Nov 2026, 17:11 +01:00) | Facts exact (~76 to ~31), but the issue names its device: Xiaomi M154FF, 8 Elite Gen 5 (Adreno 850), Android 17. F4. |
| UND1 | repo-ok | `research/adreno-830/notes/emulator-ecosystem.md`; reddit blocked | Matches the report as a lead; its link column overstates the probe (table below). |
| UTD1 | primary-ok | AOSP frameworks/base android16-release `core/java/android/os/GraphicsEnvironment.java` 392–499 (mirror) | Order, setting names and "Global.Settings values are invalid" match `queryAngleChoice`. |
| KZD19 | primary-ok | man-pages `sched_setaffinity.2` 140–148; banana `vka_worker.c` (`DM_VK_AFF_ALL`); GameNative `strings.xml:272` | EPERM rule as the man page states; both in-app affinity routes exist. |
| UMD5 | primary-ok | GrapheneOS `platform_build_release` branch 17 at `ae3ffb8d` (17 Nov 2026): cp2a and bp2a values | The five flags read ENABLED, READ_ONLY; the mutable-format flag as stated. |
| TJD8 | primary-ok | LineageOS caimito lineage-22.2 `caiman/.../power_profile.xml` 170–179, 187–193; AOSP default line 57 | Modem figures match; Pixel 9 Pro's declared values, device named in the label. |
| KED3 | repo-ok | `research/02-cutting-edge-fixes-build-vs-use-roadmap.md` §2.1; lore and lists blocked; search snippets (weak) | Snippets show a v3 in November 2025 and a later v4; merge status not read (the line claims none). |
| TZD11 | repo-ok | `research/fps/notes/gtav-measurements.md` "Dead ends" | Matches the report; an observation about search results, labelled [inferred]. |
| JQD1 | drift | `research/13-banana-native/03-fold7-hardware-thermals-oneui.md:21`; Android Headlines through search snippet (weak) | The 534.56 MB was the package for beta testers; the snippet credits Android Headlines, not SamMobile. F6. |
| KJD3 | primary-ok | AnkaNative README lines 32–33, 100 (raw.githubusercontent.com) | One package ID per game confirmed; no clash with Banana Native's or GameNative's IDs. |
| JWD2 | repo-ok | `research/13-banana-native/05-compatibility.md` §5.2; AndroidSage through search snippet (weak) | Snippet (9 Sep 2026): "60 to 80+ FPS"; the 58 may be the video's; no official source, as stated. |
| TKD14 | primary-ok | run E log line 18 and lines 12994–14549 | 15 replay lines, 907–912 passes (median 909), 3,076–3,091 draws, 76 split lines; thermal status 0. |
| UHD35 | primary-ok | mesa `src/freedreno/common/freedreno_devices.py` 1572–1579 (A830: 12 MiB GMEM, 3 slices) | Inputs match; the 4 MiB per slice is labelled [inferred]. |
| NYD2 | primary-ok | `kit/wine/tools/d3d12probe/f7d3d12probe.c` 19–20, 83–92; GameNative v1.4.1 `Container.java:74` | Both report paths in the source; D: is Downloads in GameNative's default drives. |
| TQD12 | primary-ok | GameNative v1.4.1 `PresentExtension.java` 43, 72–104, 142–190 (raw) | "back-pressure limiter" (43), `FIRE_EARLY_NS = 700_000L` (81), CPU pacer when no Choreographer (104). |
| JZD1 | repo-ok | `research/turnip-adreno830/sources.md`; lists blocked; search snippet (weak) | A snippet mentions an August 2026 A830 series; the posting itself unread, as the line says. |
| JRD4 | primary-ok | pavelgajdo/Hokkaido `android-0.8.0` RELEASE_NOTES line 11; README line 79 | "v0.3.45 to v0.3.55-preview" confirmed; 0.8.1 (4 Dec) still carries v0.3.55-preview. |
| TSD24 | primary-ok | developer.android.com `games/sdk/frame-pacing` | The 49/16/33 ms quote and the fps list match. |
| UCD5 | repo-ok | `research/01-windows-pc-games-on-galaxy-z-fold-7.md:264` | Report 01 dropped `-frameLimit 2` with no source for its behaviour, as the line says; [lead] fits. |
| NPD1 | repo-ok | `research/13-wine-proton/03-error-433-upstream-and-default-build.md:93`; proton-wine `pr/142` | Both variables are in PR #142's patches; the size and hash only in the report (server blocked). |
| KTD7 | primary-ok | Gitea API `pulls/620` (body) | Odin 2 (Adreno 740), V39, arena and fps figures as in the PR body. |
| KRD6 | drift | banana v0.3.54 `vka_pso.c:1539`, `env_switches.tsv:495`; `origin/android` `vka_pso.c:2004`, `env_switches.tsv:551`; commit `dfbe300a` | True for v0.3.54 (the phone's base); since 4 Dec on `android` the dispatch waits by default. F3. |
| KMD5 | drift | gtav-android `4abe481`: README 64, 131–132, 140; PERFORMANCE.md 92–98; TESTING.md 40, 45–46, 54 | Figures exact, but the source's own correction: that run kept TSO off; like for like 40.4 against 38.6. F1. |
| TWD4 | drift | developer.android.com `inspect-gpu-rendering`; run A log line 418; `kit/f7kit/bench.py` | The page never mentions gfxinfo, SurfaceView or Vulkan; Banana's own log is also a frame source. F5. |
| NND7 | repo-ok | `research/13-fold7-firmware-and-android/sources.md` "Samsung"; search snippets (weak) | Snippets carry seven OS upgrades and seven years of security updates; Samsung's page unreachable. |
| NVD2 | repo-ok | `kit/gamenative/README.md:111` (and :87, Fold 7) | Matches the README's third run; the raw Wine log is not in the repository; [F7] fits. |
| TDD22 | primary-ok | 1 Dec log lines 1467–1478 | 15 controls in 2184x1968, then 30.00, 30.01 and 120.05 Hz; no line names a connected game pad. |
| NBD1 | primary-ok | gamenative `7db6dde`, its parent, v1.4.0, v1.3.0: `manifest.json` | updatedAt 2026-11-04 with all four; parent 2026-10-13 without; V38 at v1.4.0, not at v1.3.0. |
| TYD3 | repo-ok | `research/fps/notes/gap-gtav-enhanced.md` "A."; gamenative.app blocked | Matches the report's telemetry figures; the site could not be opened. |
| UFD15 | repo-ok | `research/adreno-830/notes/performance-power-observability.md`; search snippets (weak) | Snippets carry "over 150 ... in 22 categories"; Qualcomm's page unreachable; [lead] fits. |
| JMD1 | primary-ok | dxvk `8bca3646` (10 Nov 2024); ancestor of v2.5, not of v2.4.1; `src/dxvk/dxvk_instance.cpp` at v2.5, lines 22–24 | Commit, date, tag scope and log order as stated. |

## Findings

### F1. KMD5: drift (overreach, a lost correction): the "+22 %" GPU-clock run kept TSO off by mistake
- **Says:** "setting GameNative's Power Control GPU power level to 8/8 (the top clock) lifted the overall rate from 38.6 to 47.0 fps (+22 %, "the single biggest gain measured") and pass 4 from 42.1 to 48.6 fps"
- **Source:** the README at the same commit still says it ("The Power Control values are the single biggest gain measured (+22 % overall)", tarikbc/gtav-android `4abe481` README.md:64), but the same source's PERFORMANCE.md corrects it: "Correction, found late: that run's variable stayed in the container, so every run after 17:52 (GPU clock, pin, parking, the profiles) ran with TSO off" (`docs/how-it-works/PERFORMANCE.md:94–95`). Its run table: run 9 "`FEX_TSOENABLED=0` again", run 10 "GPU held at its top clock (power profile) ... 47.0", run 4 (base, TSO on) 38.6, and run 18, GPU clock plus pin plus parking "with TSO at its default", 40.4 overall (`docs/guides/TESTING.md:40, 45, 46, 54`). Like for like the GPU floor's overall gain is nearer +5 % than +22 %. The chain's D1.9 already carries the correction; KMD5 drops it.
- **Fix:** `lifted the overall rate` → `with TSO left off by mistake (D1.9), lifted the overall rate`
- **Also stated in** (no caveat): `research/02-cutting-edge-fixes-build-vs-use-roadmap.md:257`, `:269`; `research/fps/notes/prior-device.md:100`; `research/fps/notes/prior-gtav.md:25`, `:58`, `:154`; `research/fps/notes/gtav-measurements.md:45`, `:190`; `research/fps/notes/gtav-translation-stack.md:35`; `research/08-claude-build-plan-fold7-runtime-layer.md:130`; `chain-inbox/2026-12-04-queue-labels/research-link8.md:5`, `:38`; `chain-inbox/2026-12-04-queue/research-link13.md:20` (XAD2). Already hedged: `README.md:218`, `research/02-cutting-edge-fixes-build-vs-use-roadmap.md:176`, `research/fps/04-gta-v-in-gamenative.md:65`, `:146`, chain D1.9.

### F2. TXD11: stale: the 7 Nov shader count; the library now holds 42,848 of 42,848
- **Says:** "Banana Native's shader library for Ocarina holds 42,766 of the game's 42,852 shaders: 74 vertex and pixel shaders fail validation, 7 compute shaders use unimplemented instructions and 5 mesh programs have no mesh layout (game note line 293, a phone run of 7 Nov 2026 on an Adreno 840)."
- **Source:** the game note (banana `origin/android` `f906fa0b`, `dm/games/0400486024DEC000/README.md`): line 377, the 7 Nov run: "The library has 42,766 of 42,852 shaders: 74 vertex and pixel shaders (68 and 6) fail spirv-val"; line 389: "`v-0035e16073bf` ... built from that split on the Mac: 42,848 shaders, 42,837 built and the same 11 failures as before less the false `68bbe98b3bfd9876` (5 mesh programs without a mesh layout, 6 compute shaders with unimplemented Ampere instructions)"; line 393: "With them the library has 42,848 of 42,848 shaders." (on the phone "not yet checked"). The phone's own logs: "shader library .../v-6eaa66f9f1e4/dmsh_vk.lib: 42848 shaders, 52863 modules, 695.5 MB" (`research/12-fold7-heat-fix/logs/2026-12-04-013335-fold7-oot-run-a.log:343`; the same count in the 2 Dec, 3 Dec and run E logs). Chain D18.34 already says 42,848. The note's line is now 377, not 293.
- **Fix:** `holds 42,766 of the game's 42,852 shaders:` → `held 42,766 of 42,852 shaders on 7 Nov (now 42,848 of 42,848):`; `game note line 293` → `game note line 377`
- **Also stated in:** `research/07-closing-open-challenges-banana-anka.md:97`; `research/fps/notes/prior-ocarina.md:194` (row prior-ocarina-108, marked "current"); `chain-inbox/2026-12-04-queue-labels/research-link12.md:31` (KED9, the same stale count); generated copies in `chain-inbox/STAGED.json`, `chain-inbox/audit.json`, `chain-inbox/judge/lines/2026-12-04-queue-labels.json` (rebuild after the fix).

### F3. KRD6: drift (version scope): wait-then-skip is v0.3.54's default; Banana Native's `android` branch made dispatches wait by default on 4 Dec
- **Says:** "Banana's Vulkan replay makes a compute pipeline it lacks in the background and the dispatch waits up to 150 ms for it (`DM_VK_CS_WAIT_MS`, live; one such wait at a time), then is skipped until it is made"
- **Source:** true at v0.3.54, the F7 build's base: `static int cs_async_on(void) { return VKA_ENV("DM_VK_CS_ASYNC", 1) && as_threads() > 0; }` (`dm/gfx/vk_android/vka_pso.c:1539`), with Background pipelines on by default (`Prefs.java:550`, `true`; the phone's run A log line 30: `DM_VK_PSO_ASYNC=2`). Commit `dfbe300a` (Wick3dPhant0m, 4 Dec 2026, "Fix Android shader publishing and Vulkan replay", on `origin/android`) changes it to `VKA_ENV("DM_VK_CS_ASYNC", 0)` (`vka_pso.c:2004` at HEAD); `docs/env_switches.tsv:551`: "`1` (Android, live, default 0, requires `DM_VK_PSO_ASYNC` threads) lets a dispatch skip after waiting up to `DM_VK_CS_WAIT_MS`"; rendering.md: "Compute replay now waits for the pipeline by default." The 3,587 effect programs are confirmed. The next release will most likely carry the change [inferred].
- **Fix:** `Banana's Vulkan replay makes` → ``Banana's Vulkan replay (v0.3.54; on `android` since 4 Dec only with `DM_VK_CS_ASYNC=1`) makes``
- **Also stated in:** `research/objects/01-symptoms-causes-fixes.md:122–124` (its "`DM_VK_CS_ASYNC=0` ... makes the frame wait" becomes the default); `research/objects/03-settings-profile.md:77`; `research/objects/04-test-and-diagnosis.md:38`, `:80`.

### F4. KPD9: drift (label): the issue names its device, an Adreno 850 phone on Android 17
- **Says:** label "[report] (a player's, device not named in the part read)"
- **Source:** issue #98's body (Gitea API, 5 Dec): "Phone: Xiaomi M154FF", "Chip and RAM: Snapdragon 8 Elite Gen 5 (Adreno 850), 16 GB", "Android version: Android 17 (SDK 37)", "GPU driver: System (Qualcomm), build 17fab2f4fc, Vulkan 1.4.351, driver 0x8037b00b". The rest holds: "mean luminance of the frame falls from ~76 to ~31 and back", "DM_VK_EVENT_WAIT=0 ... removes it completely"; release v0.2.9 (published 2026-11-10T17:11+01:00) lists "Ocarina of Time: dark frames for a moment while walking. [#98]".
- **Fix:** `(a player's, device not named in the part read)` → `(a player's Xiaomi M154FF: Adreno 850, Android 17)`
- **Also stated in:** `research/objects/01-symptoms-causes-fixes.md:95` (#98 with no device); `research/objects/02-gold-flash.md:105`.

### F5. TWD4: drift (overreach): SurfaceFlinger is not the only frame source, and the cited page does not say what the line credits to it
- **Says:** "a Vulkan game drawn into a SurfaceView does not pass through HWUI, so for these games only SurfaceFlinger's per-layer data (`--latency`, which the kit uses) is a frame source (read from Android's "Inspect GPU rendering" page, 2 Dec 2026)"
- **Source:** the page (developer.android.com/topic/performance/rendering/inspect-gpu-rendering) never mentions gfxinfo, SurfaceView or Vulkan; it says only "Note: This profiling tool doesn't work with apps that use the NDK." Banana Native's own log is a frame source: "[dm] [vk] fps: 34.2 game frames a second (29.2 ms), 34.2 presented" (run A log line 418); STATE open item 5 lists "a second frame source" as a gap, and GameNative's Export last run metrics is another. The kit's bench reads only `dumpsys SurfaceFlinger --latency` (`kit/f7kit/bench.py:4, 71, 233, 272`).
- **Fix:** ``only SurfaceFlinger's per-layer data (`--latency`, which the kit uses) is a frame source`` → ``gfxinfo is none; SurfaceFlinger's per-layer data (`--latency`, which the kit uses) is one``
- **Also stated in:** `research/fps/notes/cross-pacing-measurement.md:295`.

### F6. JQD1: drift (lost qualifier; weak evidence): 534.56 MB was the package for beta testers
- **Says:** "Korea's first stable One UI 9 build for the Galaxy Z Fold 7, F966NKSUCCZIH, was a 534.56 MB download in late September 2026 (report 13, from SamMobile's news pages)"
- **Source:** search snippet only (androidheadlines.com blocked): "The update arrives as build F966NKSUCCZIH for Fold 7 beta users, and the file weighs in as a quick 534.56MB download package." The figure is credited to Android Headlines in the snippet, not SamMobile; SamMobile's beta 3 page (F966NKSUCZZIF) gives about 538 MB for that beta.
- **Fix:** `was a 534.56 MB download` → `was a 534.56 MB download for beta testers`
- **Also stated in:** `research/13-banana-native/03-fold7-hardware-thermals-oneui.md:21`.

## Logic, conclusions, settings, builds and open items with a problem
| ID | Problem | Evidence | Proposed fix |
|---|---|---|---|
| UND1 (link column) | "contradicted ... (tiled resources tier 2 worked on Turnip V30)" overstates: the probe creates reserved resources and maps no tile; and the snippet's "full 12.0 feature level" agrees with D8.27's 12_0 rather than contradicting it | GRD7 (`kit/wine/tools/d3d12probe/f7d3d12probe.c` 598–618: no `UpdateTileMappings`); STATE: "tiled resources created (no tile mapped: inbox GRD7)" | `contradicted for the owner's phone by D15.5 and D8.27 (tiled resources tier 2 worked on Turnip V30)` → `its 12_0 agrees with D8.27 (tier 2 reported, no tile mapped: GRD7)` |
| KWD4 (its open question) | "whether folding mid-run causes glitches is untested": the 1 Dec log already holds one unfold mid-run, with the swapchain re-made three times (1968x2184 → 2184x1968, rotation 0x2 → 0x1 → 0x4) and no error line; only the picture is unrecorded | 1 Dec log lines 1468–1478 (TDD22) | `is untested (per the folder)` → `is untested (one unfold in the 1 Dec log re-made the swapchain with no error: TDD22)` |
| TXD11 (link column) | "narrows D3.12's 'about 42,300–42,850'" with the stale 7 Nov count, while D18.34 already holds 42,848 | F2 | `narrows D3.12's "about 42,300–42,850"` → `narrows D3.12 (42,848 now: D18.34)` |
| XAD2 (staged, not in the sample; overlaps KMD5) | "base 38.6, GPU at top clock 47.0, plus core pin ... 46.2, plus `FEX_TSOENABLED=0` 48.9" reads as if TSO went off only in the last run; it was off from the GPU-clock run on | gtav-android `docs/how-it-works/PERFORMANCE.md:94–95`; `docs/guides/TESTING.md:45–54` | `GPU at top clock 47.0` → `GPU at top clock 47.0 (TSO off by mistake from here: D1.9)` |
| objects/03:77 and objects/04:80 (rest on KRD6) | `DM_VK_CS_WAIT_MS=0` "brings back skipping at once" and `DM_VK_CS_ASYNC=0` as a test hold for v0.3.54 only; on `android` waiting is the default and CS_WAIT applies only with `DM_VK_CS_ASYNC=1` | `dfbe300a`; `env_switches.tsv:551` at `origin/android` | Add "(v0.3.54)" to both rows; re-read at the next release |

## Could not verify
Lines graded repo-ok because the primary source was out of reach (none settles against them; each matches the repository):
- KDD17: the YouTube comment; open the video's comments.
- TFD1: Samsung US answer ANS10002534 and Samsung Canada's page (samsung.com blocked); open both.
- NLD1: TechSpot, PC Gamer and hwbusters articles (blocked); snippets suggest 2–3 Aug 2026.
- JED3, JFD4: estimates; their inputs were checked (1 Dec log; gtav-android TESTING.md 53–54), report 12's GPU watts were not re-derived.
- UED17: the gamehelptech guide; search did not find it.
- UWD2: Google's security blog post (blocked).
- ULD9: Notebookcheck's S25 Ultra review (blocked).
- JVD3: DroiX's blog (blocked).
- UND1: the Reddit post (blocked).
- KED3, JZD1: dri-devel / lore archives (blocked); a Linux tree's drm/msm history would settle the series.
- TZD11: a search result of 2 Dec; not repeatable as the same result.
- JWD2: the AndroidSage article and the video (blocked).
- UCD5: no game-side reference for `-frameLimit` exists in the repository; needs one or a test.
- NPD1: GameNative's download server (blocked); the size and SHA-256 rest on report 13 alone.
- NND7: Samsung's policy page (blocked).
- NVD2: the 12:31 run's raw Wine log is not in the repository.
- TYD3: gamenative.app (blocked).
- UFD15: Qualcomm's Snapdragon Profiler page (blocked).
- Part of USD3 (FauxVkDB) and the source of JQD1's figure (one search snippet) are equally weak.

## Not reached
None: all 55 lines were checked.

## Leads (from your own knowledge; not facts)
- Banana Native's next release will most likely ship `dfbe300a`'s compute default (dispatches wait), which rewrites objects/01 §2.3's symptom and objects/03:77 (medium confidence; check the next tag's `vka_pso.c` `cs_async_on`).
- A full One UI 9 OTA for a phone still on One UI 8 is probably several GB, not 534.56 MB (medium-low; check the firmware size on a firmware site or Samsung's page for F966NKSUCCZIH).
- Search snippets suggest Valve later published Lepton's source (low; check Valve's announcement or a public repository).
- The drm/msm A8xx series of KED3 and JZD1 may have reached mainline Linux by now (low; read `drivers/gpu/drm/msm/adreno/a6xx_catalog.c` on torvalds/linux master for A830/A840 entries via raw.githubusercontent.com).
- Snapdragon Profiler may have a newer release or successor name than the report saw (low; check Qualcomm's developer site).
