# GTA V Enhanced on the Fold 7 (DirectX 12)

> *Corrected 3 Dec 2026:* 11 statements below were overturned by later work; each is marked where it stands.

GTA V Legacy stops at Rockstar's activation code screen: Rockstar finds no licence on the account, and Steam has issued it no CD key to redeem (see *Device results* in [`README.md`](README.md)). GTA V Enhanced (Steam app 3240220) is part of the same purchase and Steam lists no CD key for it at all, so Rockstar should activate it from the Steam link alone. Enhanced is a separate download of about 105 GB and runs only on DirectX 12. This page is how to try it, in the order that wastes the least time.

## What is known

- **Enhanced asks for DirectX 12 at feature level 12_0.** Its start-up error, `ERR_GFX_D3D_NOD3D12`, asks for "DirectX 12 (feature level 12_0)" and a Windows that "supports DirectX 12 Agility SDK". It also ships Microsoft's DirectStorage (`dstorage.dll`).
- **In GameNative, DirectX 12 is vkd3d-proton** (Graphics > DX Wrapper > VKD3D), which translates it to Vulkan for the phone's Adreno 830 driver (Turnip, or Qualcomm's through a wrapper). The passing probe below ran on Turnip; Qualcomm's own driver would most likely give only 11_1 (no sparse aliasing).
- **vkd3d-proton's feature level can be claimed rather than real.** GameNative always sets `VKD3D_FEATURE_LEVEL` (12_1 unless changed). vkd3d-proton then reports that level and raises the matching abilities to it, whatever the GPU has: from 12_0, tiled resources tier 2, binding tier 2, shader model 6.0 and typed UAV loads; from 12_1 also rasterizer-ordered views and conservative rasterization. Turnip has been reported without the sparse memory that tiled resources need (on the Adreno 740), which keeps vkd3d-proton's own answer at 11_x. On the Fold 7's Adreno 830 it is the other way round: Turnip has tiled resources (the probe below), and Qualcomm's own driver lacks sparse aliasing. A game that only checks the level then starts; one that uses what is missing fails later. 12_0 claims no more than Enhanced asks for, so it is the setting to start with.
- **Story mode runs without BattlEye** (Rockstar's `-nobattleye`); GTA Online does not run under Wine at all.
- **Performance is unknown.** Nobody has shown Enhanced in gameplay in GameNative, on any phone. Legacy itself has no Fold 7 measurement, and nothing supports planning even on 40 fps there. Enhanced needs more CPU: on a Steam Deck at a 40 fps target, Legacy drew about 3 W of CPU power and Enhanced, at lower settings, 8–9 W ([FPS research 04](../../research/fps/04-gta-v-in-gamenative.md), section 8).
- **Use VKD3D 3.1.** The fix that gets Enhanced in-game on ARM hosts is vkd3d-proton PR #3217, merged 19 August 2026 and released in 3.1. GameNative offers 3.1, but its default 2.14.1 predates the game (FPS research 04). *Corrected 3 Dec 2026 (chain D15.37, D15.38, D15.39, L15.9, C15.4: `build-wcp.yml` on GameNative's vkd3d-proton branch `gn-3.1` at `2f5cbf0`, GameNative's manifest at `f674209`, vkd3d-proton commit `20c0ab2`):* use 3.1 for its Qualcomm and Wave32 fixes, and because the default 2.14.1 predates the game. PR #3217 fixes the hook crash only in ARM64EC builds: its attribute applies only under `#ifdef __arm64ec__`. GameNative's 3.1 (`vkd3d-proton-3.1-gn1.wcp`) is the x64 build by its build recipe and version id, run by FEX, so it cannot hit that crash; the fix is in its source but not compiled into it. Only the hosted file's own header is unread (chain O15.2).

## What this kit adds for it

Wine package **7014** ([`README.md`](README.md), patches `0010` to `0012`):

- Rockstar's own launcher gets Wine's Direct3D for its window by itself (patch `0010`), so a container should no longer need `WINEDLLOVERRIDES` and the game keeps DXVK and vkd3d-proton. Not yet tried with the launcher on the phone.
- vkd3d-proton's and DXVK's warnings for `GTA5_Enhanced.exe` (and Legacy's `GTA5.exe`) are written to `Download/F7/` (`vkd3d-GTA5_Enhanced.log`, `GTA5_Enhanced_dxgi.log`), where GameNative otherwise turns DXVK's log off.
- `wine-events.log` records every graphics library each program loads (`dll.load`: Wine's own or native, path), and every message box with its text (`msgbox.show`), which is how GTA V reports its fatal errors.
- `WINE_F7_FEX_EXACT=...,GTA5_Enhanced.exe:tso` gives the game alone FEX's TSO memory ordering, if it crashes at random on a fast FEX preset.

The **DirectX 12 probe** ([`tools/d3d12probe`](tools/d3d12probe)) answers, before the download, whether this phone's DirectX 12 can create the device Enhanced asks for, which of its abilities are real and which only claimed, and whether a swap chain presents.

## Step 1: install Wine 7014

On the phone: open the prerelease [f7-proton-11.0-2-arm64ec-7014-run46](https://github.com/ClockworkBlack/Compiler/releases/tag/f7-proton-11.0-2-arm64ec-7014-run46) and download `proton-11.0-2-arm64ec-7014.wcp` (and `f7d3d12probe.exe` for step 2; `SHA256SUMS` has both checksums). Then GameNative **Settings** > **Emulation** > **Wine/Proton Manager** > **Import .wcp Package** > **Install Package** (**Install Anyway** if asked). It is the same 7014 as before, rebuilt from unchanged patches on 2 December so it could be published.

*Corrected 3 Dec 2026 ([STATE.md](../../research/STATE.md), "Housekeeping"):* that prerelease's tag points at a commit from before the history rewrite of 2 December, so the owner is to delete the release and its tag; a session then publishes 7014 again. Until then the link above works; once it is gone, use the workflow artifact (next paragraph).

From a computer instead: the **F7 proton-wine build** run with `version_code` 7014 > artifact `proton-11.0-2-arm64ec-7014` > extract > GameNative **Settings** > **Emulation** > **Wine/Proton Manager** > **Import .wcp Package** > **Install Package** (**Install Anyway** if asked).

## Step 2: run the probe (about 10 minutes, no download)

1. Take `f7d3d12probe.exe` from the prerelease above (or, from a computer, the workflow run's artifact **f7d3d12probe**). Make a folder `F7probe` in **Download** and put only `f7d3d12probe.exe` in it.
2. GameNative > Library > **Add custom game** (+) > pick `Download/F7probe`.
3. Open it > **Edit container**:
   - General: **Wine Version** proton-11.0-2-arm64ec-7014.
   - Graphics: **DX Wrapper** VKD3D; **VKD3D Version** 3.1; **VKD3D Feature Level** 12_0; **Graphics Driver** Wrapper; **Graphics Driver Version** Turnip Gen8 V30 (GameNative's default for Adreno 830–839; the 840–849 get T26, the 850–859 Rutabaga).
   - Emulation: **FEXCore Preset** Intermediate (the container's default).
   - Environment: **+**, name `DXVK_LOG_LEVEL`, value `info`. *Added 8 Dec 2026 (audit of 3 Dec, fix 2; chain L14.20, C15.1, D14.31):* the probe loads DXVK's `dxgi.dll`, and at this level DXVK writes `Download/F7/f7d3d12probe_dxgi.log` with its adapter block: the adapter name, a `Driver :` line and the memory heaps. That names the driver the run really used, which `d3d12-probe.txt` cannot. Keep it for every driver run of item 5 (one run per driver is enough); it stays in this container and does not reach Enhanced's.
4. **Play**. Three seconds of colour, then a summary. Tap **OK**.
5. Change one thing and **Play** again, so there is a comparison: **VKD3D Version** 2.14.1, then **Graphics Driver Version** Turnip Gen8 V38. V38 most likely still runs 128-wide waves, like V30; for 64-wide waves keep V30 and add **Edit container** > **Environment** > **+**, name `FD_DEV_FEATURES`, value `supports_double_threadsize=0` (copy it exactly: a misspelt name makes the driver exit and the probe close at start). Each run overwrites `Download/F7/d3d12-probe.txt`; rename it in the Files app between runs. *Corrected 3 Dec 2026 (chain C12.3, O12.1, L15.14, D17.39, D12.26, S12.2):* the driver runs are not optional comparisons; they are the probe list of GTA V's one driver order. Before Enhanced's first start, probe, one change per run in the same container: Turnip Gen8 V30 (write down **Use Adrenotools Turnip**, on or off), V30 with the `FD_DEV_FEATURES` value above, **System**, Turnip Gen8 V38, and a Banners-AIO Turnip of 24 Nov 2026 or later (imported through Settings > Emulation > Driver Manager > **Import ZIP from device**; Turnip R3 optional). About 2 minutes each; heat does not void them. Read the adapter name, pass 2's feature level, the wave lanes, the **Wave check** lines (from probe version 2, 5 Dec 2026: right or wrong at the driver's wave width, at 64 and at 128; [the Adreno 830 report](../../research/adreno-830/README.md), test 8) and the tiled lines. A driver that fails a must line (12_0, tiled buffer and tiled texture ok) is out. *Changed 5 Dec 2026 (the grading of 4 Dec, fix queue item 8; staged TD1):* the probe now maps tiles, so the tiled must line is the summary's **Tile mapping: works** (a tile mapped, written and read back, and an unmapped tile reading zero, on a buffer and on a texture), not the creation lines; use a probe built from this commit or later (its summary has a "Tile mapping" line). "aliasing FAILS" after it is a note, not a stop: report it. V38 runs 128-wide waves too (its maker's build recipe), and against V30 it also changes the KGSL wait, forces nocb, raises compute shared memory to 64 KiB (conformance tests above 32 KiB fail on an Adreno 830) and turns per-sample interpolation off, on a newer Mesa, so a pass makes it eligible, not better. V30 starts the game either way.
6. Send the `d3d12-probe*.txt` files, `vkd3d-f7d3d12probe.log` and `wine-events.log`, and from each driver's run `f7d3d12probe_dxgi.log` (rename it with the matching `d3d12-probe.txt`, as each run overwrites it). *Added 8 Dec 2026 (chain L14.20, C15.1, D14.32):* from that log write down, per driver, the adapter name, the `Driver :` line and the heaps. On V30 a Mesa Turnip driver line is expected [inferred]. Two cautions: that DXVK prints this block when a program uses only its DXGI rests on reading its code (L14.20), not on a log anyone has seen; and DXVK 2.4.1 has no `Skipping:` line (that came in 2.7).

| Summary says | Then |
|---|---|
| Feature level 12_0: yes, present test passes | Go on to step 3 with the combination that passed. *Corrected 3 Dec 2026 ([the Adreno 830 report](../../research/adreno-830/README.md), section 4.1):* "Feature level 12_0: yes" rests on a create call that always says ok; go on only if the line under it says the GPU reaches 12_0 |
| 12_0 yes, but "only claimed" and tiled texture FAILS | Still worth trying: Enhanced may not use tiled resources. Go on, knowing a crash on loading the map points here. *Corrected 3 Dec 2026 ([the Adreno 830 report](../../research/adreno-830/README.md), section 4.1; the summary code in [`f7d3d12probe.c`](tools/d3d12probe/f7d3d12probe.c)):* "only claimed" does not print here, because it compares two creates that both say ok; this case shows as "the GPU reaches 11_0" or "11_1" on the line under "Feature level 12_0" |
| 12_0: NO, or the present test fails with every driver | Enhanced will not start on this driver stack. Do not download it yet |
| Tile mapping: FAILS (added 5 Dec 2026) | That driver is out: the game's streaming would bind tiles the driver cannot bind, or read garbage where it expects zeros. Try the next driver on the list; if every driver fails it, send the reports before downloading Enhanced |

### Device result, 2 December 2026, 15:38 (Fold 7, Wine 7014, first probe run)

**Passed.** The full output is [`results/2026-12-02-d3d12-probe-1.txt`](results/2026-12-02-d3d12-probe-1.txt). It is the first run on Wine 7014, so 7014 starts programs on the phone. The VKD3D version and driver version are not written in the file; the run was set as in step 2 above (VKD3D 3.1, Wrapper, Turnip Gen8 V30). The file itself proves only a "gen8" driver name (`TU_DEBUG=noconform,nolrz`, which GameNative sets for such names), not that this package loaded; the adapter name "Adreno (TM) 830 ()" is the one Turnip Gen8 gives.

- **Feature level 12_0 is real, not claimed, on Turnip Gen8 V30.** With GameNative's `VKD3D_FEATURE_LEVEL` and `VKD3D_SHADER_MODEL` removed, the Adreno 830 still reaches 12_0, and shader model 6.6 (GameNative's setting holds it at 6.0). That second pass's "highest feature level" is the measurement; the "create at … ok" lines are not tests, because vkd3d-proton hands back the same device for every later create on one adapter.
- **Tiled resources are created on Turnip; binding them is untested.** A tiled (reserved) buffer and a tiled texture are both created, at tier 2, but the 2 Dec probe mapped no tile (the tile test came on 5 Dec: step 2's Tile mapping line): it shows that Turnip accepts reserved resources, not that tiles bind or that unmapped tiles read zero (chain-inbox GRD7, GRL5; corrected 5 Dec 2026, as it said tiled resources work). The Adreno 740 report above (no sparse memory) does not apply to Turnip on the Fold 7. The phone's own Qualcomm driver lacks sparse aliasing, so this does not carry over to it.
- **Present test:** 180 frames in 3.0 s, so the swap chain presents at 60 per second. VSync caps it at the display rate, which suggests the panel ran at 60 Hz with GameNative in front (not yet read; see STATE.md, the phone). *Corrected 3 Dec 2026 (chain D7.32, D17.26, D16.27):* GameNative's FPS limiter is on at 60 in a new container, and the probe's set-up left it on, so 60 a second fits any panel; the panel's rate with GameNative in front is unread.
- **Missing, and not needed to start:** ray tracing (tier 0), mesh shaders (tier 0), rasterizer-ordered views. Enhanced's ray tracing is an option; keep it off.
- **Video memory:** 11,327 MB reported, a local budget of 4,805 MB (Enhanced lists 4,096 MB).
- **CPU as FEX presents it:** AVX and AVX2 yes, AVX-512 no; 8 processors; 5,334 MB of 15,102 MB free while the probe ran.
- **Not tested by the probe:** whether `D3D12Core.dll` is loaded before the first device. The probe lists it only after it has made one. On one Mac Wine stack Enhanced stopped with `ERR_GFX_D3D_NOD3D12` because the game looks for it first and vkd3d-proton loads it with the first device (mach9 issue 260, 30 November 2026; FPS research notes, `gap-gtav-enhanced.md`). Whether GameNative's layout trips the same check is unknown.

The comparison runs of step 5 (VKD3D 2.14.1, Turnip V38) are optional now: they only matter if Enhanced fails on these settings. *Corrected 3 Dec 2026 ([STATE.md](../../research/STATE.md), GTA V Enhanced row; [report 13, Wine and Proton](../../research/13-wine-proton/README.md), section 2, item 2):* those are item 5 of step 2, not *Step 5: play* below. The VKD3D 2.14.1 run stays optional; the V38 probe does not. Report 13 advises it before Enhanced's first start, and V38 for the game if it passes, because V30 lacks Mesa's 8 October fix to how Turnip waits on the GPU. The Adreno 830 report keeps V30, the set-up that was tested. A probe on each driver settles it. *Corrected again 3 Dec 2026 (chain C12.3, O12.1, O12.2, O17.6, D17.35, S17.3):* the reports' order is now one, GTA V's driver order. Before Enhanced's first start, probe V30, V38 and a Banners-AIO of 24 Nov 2026 or later (R3 optional; the full list, System and V30 with `FD_DEV_FEATURES` included, is in step 2, item 5); a driver that fails a must line (12_0, and since 5 Dec "Tile mapping: works" in place of the tiled buffer and texture lines) is out. V30 starts the game, since a pass makes a driver eligible, not better. Then one A/B, V30 against that Banners-AIO with `nolrz` set the same on both (O12.2); V38's own game A/B follows (O17.6). System is only Legacy's DirectX 11 fallback.

## Step 3: download Enhanced

*Added 8 Dec 2026 (audit of 3 Dec, fixes 2 and 3; chain D8.48, C8.4, O9.10):* before this download, do one launcher run on Wine 7014 with Legacy, which is already installed: open item 6 in [STATE.md](../../research/STATE.md) (Rockstar's own launcher, no `WINEDLLOVERRIDES`). It tests exactly what the fallback at the end of step 5 needs, so you learn whether the fallback works before spending 105 GB on it.

GameNative > Library > **Grand Theft Auto V Enhanced** > **Install**. About 105 GB: use Wi-Fi and keep the phone on the charger. Legacy stays installed; nothing of it is downloaded again.

## Step 4: set Enhanced's container

GameNative gives each game its own container, so Legacy's settings stay as they are.

**Before the first start** (*added 5 Dec 2026, expanded 8 Dec; audit of 3 Dec, fix 2; chain C17.5, D17.12, D17.25, D17.28, D17.29, S17.32, S17.30, O17.10*), about 10 minutes, all once:

1. **Android's child-process limit off.** Phone **Settings** › **Developer options** › **Disable child process restrictions** on, and leave **Developer options** itself on (on stock Android, turning Developer options off brings the limit back; not checked on Samsung's firmware). Its state on the phone is unread (chain L17.16: the doctor of 2 Dec read only the global setting, which the switch may not write); while the limit is on, Android may kill the game's extra processes. From the Chromebook instead: `adb shell settings put global settings_enable_monitor_phantom_procs false`.
2. **Auto-apply known config off.** GameNative **Settings** › **Emulation** › **Auto-apply known config** off. It is on by default, and at a Steam game's first launch it can replace this container's settings with a config GameNative keeps for the game: another Wine, driver or emulator than the probe tested (chain D17.29; on GameNative 1.3.0 its own pick for GTA V on an AYN Thor was Box64 with an x86-64 Proton [other]). The probe was a custom game, which that step never touches. If you leave it on, reopen **Edit container** right after the first launch and check every line of this step before the next one.
3. **Write down the five settings never recorded** (chain O17.10), in the probe's container and in this one, and send them with the logs:
   - **Edit container** › **Graphics** › **Use Adrenotools Turnip** (in 1.4.2 under **Advanced**). Set Enhanced's the same as the probe's (chain L17.6).
   - **Edit container** › **Emulation** › **FEXCore Version**.
   - **Edit container** › **General** › **Screen Size** (set **1280x720 (16:9)**, below).
   - The uploads: **Settings** › **Emulation** › **Upload FEX code maps** (1.4.2: **Upload FEX code data**), **Settings** › **Performance** › **Upload shader caches**, **Settings** › **Info** › **Usage analytics**. On or off is your call (chain S17.29).
   - **Settings** › **Emulation** › **Auto-apply known config** (item 2).

- General: **Launch Steam Client** on, **Steam Type** **Headless**; **Wine Version** proton-11.0-2-arm64ec-7014.
- Graphics: the DX Wrapper, VKD3D Version, Feature Level and driver that passed the probe; screen size 1280x720 to start. *Corrected 3 Dec 2026 (chain C12.3):* if more than one driver passes, the game still starts on Turnip Gen8 V30, the set-up that was tested; the others wait for the driver A/B after the first start ([Turnip test plan](../../research/turnip-adreno830/06-test-plan.md), section 2). *Corrected 3 Dec 2026 (GameNative's code at f674209, `GeneralTab.kt` and `GraphicsTab.kt`):* the screen size is not on Graphics. It is **General** › **Screen Size** › **1280x720 (16:9)**, in 1.4.1 too. Graphics has a look-alike, **Upscaling Resolution** (under Display in 1.4.2; shown with Gamescope): it lists the same sizes but sets the size Gamescope sends to the screen, not the size the game draws at. Leave it **Disabled**, its default, which follows Screen Size.
- Emulation: FEXCore Preset **Intermediate** (the default).
- General › **Exec Arguments**: `-nobattleye` (Rockstar's switch for story mode without BattlEye; untested for Enhanced). *Corrected 3 Dec 2026 (GameNative v1.4.1 `GeneralTab.kt` line 316):* Exec Arguments is a field on the General tab, not a tab of its own.
- Environment: nothing. No `STEAMHOST_LAUNCH_PARAMS`, so GameNative's own Rockstar stand-in signs in and starts the game (the quicker route), and no `WINEDLLOVERRIDES`.

**The stand-in is a risk** (*added 8 Dec 2026, audit of 3 Dec, fix 2; chain D8.48, C8.4*). Nobody has been seen starting Enhanced through it: GameNative's own pull request #2491 lists GTA V Enhanced as "wired but never run", and the one user report found (a Retroid Pocket 6 on 1.4.0-prerelease, before four later changes to GameNative's Rockstar code) ended on a black screen after the Rockstar sign-in, with "Please run GTA using Rockstar Games Launcher". GameNative's own crowd data of 5–6 Dec does count other people's Fold 7s running Enhanced (83, then 120 sessions, about 60 % playable, median 59 fps, rated Works) [report], but it does not say which route they used, and it counts launcher and menu frames too, so it is not a gameplay rate. If the stand-in fails, the way on is Rockstar's own launcher on Wine 7014 (end of step 5), which open item 6's run tests first (step 3).

## Step 5: play

- GameNative's Rockstar sign-in window may open; sign in there yourself if it does. Enhanced needs no code: if a code screen appears, close it and send the logs instead of typing anything.
- First start compiles shaders and can sit on a black or loading screen for several minutes.
- In the game: the lowest quality steps; **Enable Ray Tracing**, **Frame Scaling**, frame generation, **VSync** and **Frame Limit** off; GameNative's FPS limiter off for the first, cold reading (FPS research 04).
- **Stop rules:** at most three launches. Stop at a launcher or activation failure with no setting to fix it, at two crashes or kills in one session, or when five minutes of uncapped city driving from a cool start stay under about 43 fps (a 30 fps floor needs about 30 / 0.7). Keep the uncapped reading short: it heats the phone more than any capped run.
- **If the game stops with a shader or DirectX 12 error:** GameNative's default `VKD3D_SHADER_MODEL=6_0` line (the game's menu › **Edit container** › **Environment**) holds the shader model at 6.0; the probe reached 6.6 without it. Delete that line (the bin icon on its row) and start once more. That start counts as one of the three launches. *Added 3 Dec 2026 (chain L15.19, S15.15).*
- If it passes: FPS limiter 30, then the 25–30 minute floor test of [FPS research 07](../../research/fps/07-proving-a-30-fps-floor.md).

If GameNative's stand-in does not get the game started, use Rockstar's own launcher, which worked on 7013 (7014 carries the same fixes; on the phone it has run only the probe so far): one **Play** with `STEAMHOST_LAUNCH_PARAMS=-nobattleye` so `PlayGTAV.exe` installs it, then `STEAMHOST_LAUNCH_PARAMS=-forceLauncherPath "C:\Program Files\Rockstar Games\Launcher\Launcher.exe" -skipInstallers -nobattleye`. Patch `0010` should make `WINEDLLOVERRIDES` unnecessary; that is untested. If the launcher's window closes at once, stop and send the logs: the old container-wide `WINEDLLOVERRIDES` would also take DXVK and vkd3d-proton from the game.

## What to send after a run

From `Download/F7/`: `wine-events.log`, `vkd3d-GTA5_Enhanced.log`, `GTA5_Enhanced_dxgi.log`, and, if the launcher ran, `launcher.log` and `service_log.txt` copied out as before.

| In the logs | Means |
|---|---|
| `msgbox.show` with `ERR_GFX_D3D_NOD3D12` | Enhanced did not get its DirectX 12 device: the `dll.load` events show whether `d3d12.dll` was native (vkd3d-proton) or Wine's own, and whether and when `d3d12core.dll` loaded (see *Not tested by the probe*); check DX Wrapper and the feature level |
| `dll.load` of `d3d12.dll` with `"kind":"builtin"` | The container is not on VKD3D: Graphics > DX Wrapper |
| `exception.unhandled` in `libvkd3d`, `d3d12` or the driver | A crash in the DirectX 12 path; the vkd3d log says what it was doing |
| "Please run GTA using Rockstar Games Launcher", or a black screen after the Rockstar sign-in | GameNative's stand-in did not start Enhanced (chain D8.48). Use Rockstar's own launcher, as at the end of step 5. *Added 8 Dec 2026* |
| Code screen or *Activation Required* | Rockstar did not activate Enhanced from the Steam link: a different problem from the graphics, and the logs show which request answered what |

## Afterwards: Legacy once more

Once Enhanced has been activated, start Legacy once with the settings that reached the code screen. If Rockstar's licence for Enhanced covers Legacy, the code screen is gone. That costs one start and settles the question.
