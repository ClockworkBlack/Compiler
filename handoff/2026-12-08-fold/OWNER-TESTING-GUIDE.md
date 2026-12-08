# Testing guide: what to do next, easiest to hardest

Written 8 December 2026 for the owner. Each step says what you need, what to do (exact menu paths as the apps show them), what the result means and what to send back. Every step is read from the repository's own pages; the page is named at the end of each step, so you can open it for more.

**Send back, for every step:** the files the step names, or a photo or a copy of what the screen showed. Do not push logs into the repository yourself: logs can hold serial numbers, account names and paths, so a session reads each file for those before it goes in (CLAUDE.md).

**A correction to the earlier list.** I called step 2 "no game needed". Its script reads the GPU twice, 60 seconds apart, and the header says to run it **with Ocarina running**. Step 2 below says so. Heat does not void these reads, but a game must be in front.

---

## Before you start: one-time set-up

You need these for steps 1–2, 5, 7, 10–12.

**What you need:** the Chromebook (ChromeOS Linux) with `adb` installed, this repository cloned on it, and the phone on the same Wi-Fi.

1. On the phone: Settings › About phone › Software information, tap **Build number** seven times (it turns Developer options on).
2. Settings › Developer options › turn on **Wireless debugging**. Tap the words *Wireless debugging* (not just the switch) to open its page.
3. On that page tap **Pair device with pairing code**. It shows an IP address, a port and a six-digit code.
4. On the Chromebook, in the Linux terminal:
   ```sh
   adb pair IP:PORT        # use the pairing port from step 3, then type the six-digit code
   ```
5. Back on the Wireless debugging page, note the **IP address & Port** at the top (a different port from the pairing one), then:
   ```sh
   adb connect IP:PORT
   adb devices             # the phone should say "device"
   ```
6. Accept the "Allow wireless debugging?" prompt on the phone if it appears. Tick **Always allow on this network**.
7. In the repository folder, `python3 kit/f7.py doctor` should print the phone's baseline. If it does, you are set.

**Rules that apply to every measurement** (STATE.md, "Decisions"): unplugged, over wireless debugging (a USB cable charges the phone and adds heat), never two runs back to back, one change per session.

**If the connection drops:** the phone's Wireless debugging switch turns itself off after a Wi-Fi change. Turn it on again and repeat step 5 (the port changes).

---

## EASY: reads, about 15 minutes each, heat does not matter

### Step 1. The Adreno 830 report's read-only tests 1–5

**Needs:** the Chromebook and wireless adb. **Time:** about 15 minutes. **Game closed** for tests 1–3 and 4; test 5 comes after a Dolphin session.

Make a scratch folder so nothing lands in the repository by accident: `mkdir -p ~/f7-reads && cd ~/f7-reads`.

**Test 1. The phone and its driver** (5 minutes):
```sh
adb shell getprop ro.build.display.id
adb shell getprop ro.build.id
adb shell getprop ro.build.version.release
adb shell getprop ro.build.version.security_patch
adb shell getprop ro.build.version.oneui
adb shell getprop ro.boot.bootloader
adb shell getprop ro.gfx.driver.0
adb shell getprop ro.gfx.driver.1
adb shell settings get global updatable_driver_all_apps
adb shell pm list packages | grep -i -E "gamedriver|driver"
adb shell cmd gpu vkjson > vkjson.json
```
Do **not** run a bare `adb shell getprop` (the whole list): it holds serial numbers.

Most of this was already read on 5 Dec. What is new here is `vkjson.json`: the driver's full Vulkan profile. Open it and look for three things: the **device ID** (expected `0x44050001`, revision 2), the **number of extensions** (about 164 expected), and whether **`VK_KHR_performance_query`** is listed. Send `vkjson.json` back unopened; a session reads it for personal details first.

**Test 2. Can the shell read the GPU?** (1 minute, game closed):
```sh
adb shell 'k=/sys/class/kgsl/kgsl-3d0; for f in gpu_model clock_mhz max_clock_mhz min_clock_mhz max_pwrlevel min_pwrlevel thermal_pwrlevel freq_table_mhz gpu_busy_percentage gpu_clock_stats thermal_time temp throttling; do echo "$f: $(cat $k/$f 2>&1)"; done' > gpu-test2.txt
adb shell 'for d in /sys/class/thermal/cooling_device*; do echo "$d $(cat $d/type 2>&1) $(cat $d/cur_state 2>&1)/$(cat $d/max_state 2>&1)"; done' | grep -i kgsl > kgsl-cooling.txt
cat gpu-test2.txt kgsl-cooling.txt
```
This is the part still open: the **kgsl cooling device** line (open item O11.2). If `kgsl-cooling.txt` is empty, no cooling device has "kgsl" in its name on this phone, and that is itself a result. "A state of 0" does not mean "not capped" (the report explains why): read `max_clock_mhz` too.

**Test 3. Per-app GPU time and Perfetto** (2 minutes; wait at least a minute after boot):
```sh
adb shell cat /sys/kernel/tracing/events/power/gpu_work_period/format > gpu-work-format.txt
adb shell dumpsys gpu --gpuwork > gpuwork.txt
adb shell perfetto --query > perfetto-query.txt
```
Meaning: if `gpuwork.txt` lists apps, per-app GPU time can be read without root. If it is still empty, the service did not attach. If `perfetto-query.txt` lists a `gpu.counters` or `gpu.renderstages` source, that is new (none was found on any Samsung phone).

**Test 4. Which apps Android treats as games** (1 minute):
```sh
adb shell cmd game list-modes app.gamenative
adb shell cmd game list-modes app.gamenative.f7
adb shell cmd game list-modes dev.nxnative.android.f7
adb shell cmd game list-modes org.dolphinemu.dolphinemu
```
"Modes listed" means Android's Game Mode levers reach that app. "is not of game type" means they do not. For `dev.nxnative.android.f7` the chain expects modes (the manifest declares the category); a refusal would prove that wrong.

**Test 5. Does the system turn Dolphin's frames?** Only after you have played Dolphin once (so after step 9). Restart the phone, play Dolphin the way you mean to, then:
```sh
adb shell dumpsys gpu --gpustats > gpustats.txt
```
Find `appPackageName = org.dolphinemu.dolphinemu` and read `falsePrerotation`: 1 means the system had to turn the frames at least once (hold the phone the other way or use the inner screen), 0 means no turn. Read `app.gamenative` the same way.

**Send back:** `vkjson.json`, `gpu-test2.txt`, `kgsl-cooling.txt`, `gpuwork.txt`, `perfetto-query.txt`, the test 4 answers (copy the four lines), and later `gpustats.txt`.
*Source:* [research/adreno-830/README.md](../../research/adreno-830/README.md), section 9.1.

---

### Step 2. `next-reads.sh`: four missing reads in one sitting

**Needs:** the Chromebook, wireless adb, the repository folder, and **Ocarina running in a scene** (Link's house is fine). **Unplugged.** **Time:** about 5 minutes after the game is up.

What it reads: (a) the GPU's files twice, 60 seconds apart, **while the game runs** (O11.2); (b) the GPU clock files `gpuclk` and `max_gpuclk` (expected refused); (c) the driver's own Vulkan version line (O11.28); (d) the phantom-process limit's three settings (open item O17.12); (e) the battery's current, voltage and status, to settle the **sign and unit** of the battery current (FPS 07, gap 5).

1. Start Banana Native F7 (or the official Banana Native), open Ocarina and get into a scene you can stand in. Leave the phone **unplugged** and the screen on.
2. On the Chromebook, from the repository folder:
   ```sh
   bash handoff/2026-12-05-queue-fold/next-reads.sh
   ```
3. It takes a little over a minute (it sleeps 60 s between two GPU reads). It prints the five files it wrote into `research/12-fold7-heat-fix/logs/<date-time>-*.txt`:
   `kgsl-60s`, `gpuclk`, `vkjson-versions`, `phantom`, `power-units`.
4. Optional but useful for the battery sign: plug a charger in (the phone, not the Chromebook) and run it a second time. Discharging and charging then sit side by side, and the sign is certain.
5. Read the results: `cat` each file. In `power-units`, note whether `current_now` is a negative number while unplugged (and positive while charging, if you did step 4). In `phantom`, note the three values (`persist`, `global`, `max_phantom_processes`).

**The refresh rate with each app in front** (a separate read, no adb): Settings › Developer options › turn on **Show refresh rate**. A number appears on screen. Open Banana Native's game, then GameNative (a game or its library), then Dolphin; write the number you see in each. Turn it off afterwards.

**Send back:** the five new files from `research/12-fold7-heat-fix/logs/` (or paste them), and the three refresh numbers.
*Source:* `handoff/2026-12-05-queue-fold/next-reads.sh`; STATE.md, "The phone"; open items 1 and 13.

---

### Step 3. GameNative: the five settings nobody wrote down

**Needs:** the phone only. **Time:** 10 minutes. This is a pure read, apart from one switch.

1. Settings › Developer options › turn on **Disable child process restrictions**. (Its state is unread. Turn it on **before** the first Enhanced start.)
2. Open GameNative. Write down, with a photo each:
   - **Use Adrenotools Turnip:** open the game's menu › **Edit container** › **Graphics**. In GameNative 1.4.2 it is under **Advanced**.
   - **FEXCore Version:** **Edit container** › **Emulation**.
   - **Screen Size:** **Edit container** › **General**.
   - **Upload FEX code maps** and **Upload shader caches:** GameNative **Settings** › **Emulation** (FEX code maps) and **Settings** › **Performance** (shader caches).
   - **Auto-apply known config:** GameNative **Settings** › **Emulation**. It is on by default: at a game's first launch it can replace the container's settings with GameNative's own, so after any first **Play** check Graphics and Environment again.
3. Decide, as the owner, on the FEX uploads (open item 12): **Upload FEX code maps** (1.4.1) and **Upload FEX code data** (1.4.2, which also sends pages of the game's code) are on by default, and either turns FEX's code-map capture on at every launch.

**Send back:** the five values (a photo of each screen is enough).
*Source:* `kit/wine/ENHANCED.md`, step 4; open items 3 and 12.

---

## EASY–MEDIUM: a computer and a few minutes, no big runs

### Step 4. The Steam CD key, on a computer

**Needs:** a Windows, Mac or Linux computer with Valve's Steam client, signed in to the account that owns GTA V, with GTA V **Legacy** installed. **Time:** 15–30 minutes (the install is large; the key check is one minute). **Why:** Rockstar Support's own steps need this, and Steam has answered `Fail` for this copy's key on the phone (1 Dec). It tells us whether the block is the account.

1. Install and sign in to Valve's Steam client on the computer.
2. **Library**, find **Grand Theft Auto V Legacy**, and **Install** it if it is not installed (it can be stopped once it has started; the key check needs the game present).
3. Right-click the game › **Manage** › **CD Key**.
4. If a key shows, **copy it somewhere private** (do not share it in chat, in a log or in the repository). That is the key Rockstar's launcher asks for. Tell me only "key present" or "empty".
5. If it is **empty**:
   1. Right-click the game › **Properties...** › **Installed Files** › **Verify integrity of game files**.
   2. When it finishes, quit Steam fully and start it again.
   3. Look at **Manage** › **CD Key** once more.
6. If it is still empty, open a Steam Support request for the Legacy CD key, as report 13 and the GameNative reports describe.

**Result:** a key means you can type it into Rockstar's launcher's code screen on the phone (it asks for an activation code). Empty after a verify means ask Steam Support. A start on a Windows PC is **not** a known fix (chain L8.10); the key is the point.
*Source:* STATE.md, the Legacy row; `kit/gamenative/FULL-STEAM.md`, "Be clear about the odds first".

---

### Step 5. Rested values: the overnight loop

**Needs:** the Chromebook plugged into power, wireless adb, a room where the phone can sit still all night. **Time:** one night. **Why:** every heat start mark depends on what "rested" really reads (O9.15), and the whole start check (0.55) is provisional until it does.

1. Charge the phone to about 80 %, then **unplug** it. Screen off. Leave it on a table, not on a charger, not in a case with the cooler, not in sun. Note the room's temperature.
2. Leave defaults as they are (Wi-Fi on; Wireless debugging on).
3. On the Chromebook, from the repository folder, start this loop and leave it:
   ```sh
   mkdir -p ~/f7-reads
   while true; do
     echo "@@ $(date -u +%Y-%m-%dT%H:%M:%SZ)"
     python3 kit/f7.py heat check
     adb shell dumpsys thermalservice | head -60
     adb shell dumpsys battery | grep -E 'level|temperature|status|powered'
     sleep 900
   done 2>&1 | tee ~/f7-reads/rested-overnight.txt
   ```
   Every 15 minutes it records the heat check, the thermal service and the battery. If adb drops in the night, the loop prints errors for that round and carries on once the phone reconnects; reconnect with `adb connect IP:PORT` in the morning.
4. In the morning, press Ctrl+C. The file is the read.

**Expected:** skin 27–29 °C, headroom 0.40–0.47, battery within 2–4 °C of the room. If so, 0.55 is a fair start mark; if the rested number is higher, the start marks need moving.
**Send back:** `rested-overnight.txt` and the room's temperature.
*Source:* chain O9.15; STATE.open-items.md, item 1.

---

### Step 6. Valve's Steam client on the phone: restart without GPU acceleration

**Needs:** the phone, GameNative 1.4.1 (the official app, **not** yet 1.4.2), GTA V Legacy installed in it. **Time:** 20–30 minutes. **Do this before step 13**, because it assumes route C's state (the updated client and its `steam.cfg`), which lives in the official app's container. **Why:** route C's update worked but the new client stopped at *steamwebhelper is not responding*; this is the dialog's own suggested next move (open item 7).

1. GameNative › GTA V's menu › **Edit container**:
   - General: **Steam Type** **Normal**; leave **Launch Steam Client** on.
   - Environment: **no** `STEAMHOST_LAUNCH_PARAMS` row.
   - Emulation: **FEXCore Preset** Performance (as in the route C run).
   - **Wine Version** F7 Wine **7013**, as in route C (the launcher is untested on 7014).
   - Container-wide `WINEDLLOVERRIDES=dxgi,d3d9,d3d10,d3d10_1,d3d10core,d3d11=b` stays, as the 2 and 3 Dec runs had it (it is needed on 7013 for the launcher's window).
2. **Play** and wait. Valve's Steam window opens. If it shows *steamwebhelper, a critical Steam component, is not responding*, tap **Restart Steam with GPU Acceleration disabled**.
3. If a Steam **sign-in window** appears, sign in by hand (password, then approve in the Steam app on a second device). A real sign-in in Valve's own client is what a PC does, and it may also clear the refused download permission.
4. Leave it **15 minutes**. Watch for Steam downloading the redistributables (about 114 MB) and then starting GTA V; Rockstar's launcher may then open and ask for a code.
5. Then: set **Steam Type** back to **Headless** and remove the `WINEDLLOVERRIDES` before playing normally.
6. Share `bootstrap_log.txt`, `content_log.txt`, `gameprocess_log.txt` and `connection_log.txt` from the container (the files the route C notes name; `python3 kit/f7.py winediag collect --zip` collects them).

**Result:** if Steam signs in and downloads, the Legacy key route (step 4) may work from the phone too. If it still fails, **route B** is next, which means a **new GameNative F7 APK** (patch 0005, rebuilt on GameNative v1.4.2; it starts a workflow, so it waits for your word) and downloading GTA V again inside it, with **Steam Type** set to Normal by hand.
*Source:* `kit/gamenative/FULL-STEAM.md`, "C" and its result; open item 7.

---

## MEDIUM: the probes and the first run of other games

### Step 7. The DirectX 12 probe, once per driver

**Needs:** the phone, GameNative (1.4.1 is fine), Wine 7014 installed, a computer or a phone browser signed in to GitHub (to download the probe), the driver zips. **Time:** about 2 minutes a run, about 15–20 in all. Heat does not void it. **Why:** a driver that fails the probe's 12_0 or Tile mapping line is out for Enhanced; a pass makes it eligible, not better.

**Get the files**
1. **The newest probe** (it maps tiles and checks waves; the copy on the 7014 download link is the 2 Dec one and does neither): on GitHub, open the repository's **Actions** › **F7 proton-wine build** and the newest run on this branch. Under **Artifacts** download **f7d3d12probe**. Unzip it: `f7d3d12probe.exe` is what you need. Artifacts are kept 30 days.
2. **Wine 7014:** already installed if GameNative › **Settings** › **Emulation** › **Wine/Proton Manager** lists `proton-11.0-2-arm64ec-7014`. If not, import the `.wcp` from the 7014 release (**Import .wcp Package** › **Install Package**, **Install Anyway** if asked).
3. **A Banners-AIO Turnip:** from `github.com/The412Banner/Banners-Turnip/releases`, the newest `Turnip-v27.0.0-YYYYMMDD-Banners-AIO.zip` dated 24 Nov 2026 **or later** (2 Dec or later carries every upstream fix). Put the zip in the phone's Download folder.
4. In GameNative: **Settings** › **Emulation** › **Driver Manager** › **Import ZIP from device** › pick that zip.

**Set up the probe once**
5. In the phone's Files app, make a folder `F7probe` inside **Download** and put only `f7d3d12probe.exe` in it.
6. GameNative › **Library** › **Add custom game** (the **+**) › pick `Download/F7probe`.
7. Open it › **Edit container**:
   - General: **Wine Version** `proton-11.0-2-arm64ec-7014`.
   - Graphics: **DX Wrapper** VKD3D; **VKD3D Version** 3.1; **VKD3D Feature Level** 12_0; **Graphics Driver** Wrapper; **Graphics Driver Version** Turnip Gen8 V30.
   - Emulation: **FEXCore Preset** Intermediate.

**The five runs: change ONE thing between runs.** After each run, in the Files app **rename** `Download/F7/d3d12-probe.txt` (each run overwrites it), e.g. to `probe-1-v30.txt`.

| Run | Graphics Driver Version | Also |
|---|---|---|
| 1 | Turnip Gen8 V30 | write down **Use Adrenotools Turnip** (on or off) |
| 2 | V30 | **Edit container** › **Environment** › **+**, Name `FD_DEV_FEATURES`, Value `supports_double_threadsize=0` (copy it **exactly**: a misspelt name makes the driver exit and the probe close at start; remove the row afterwards) |
| 3 | **System** | keep **Graphics Driver: Wrapper** |
| 4 | Turnip Gen8 V38 | |
| 5 | the Banners-AIO you imported | |

For each: tap **Play**; three seconds of red, green and blue, then a summary box; tap **OK**.

**Read each report** (`Download/F7/d3d12-probe.txt`). The lines that decide:
- **Adapter name** (a "Wrapper(" in it means something different from Turnip; see the report's test 7).
- **Second pass: "without VKD3D_FEATURE_LEVEL … reaches"**: must be 12_0 or higher. Not the summary's first "Feature level 12_0: yes" line (that one always says yes).
- **Tile mapping: works** (a driver that says FAILS is out).
- **Wave ops (lanes …)** and the **Wave check** lines: right or wrong at the driver's width, at 64 and at 128.
- **Present test:** frames in about 3 s.

**V30's `maxStorageBufferRange` is not read by this probe** (open item O12.12): V30 most likely keeps the old 128 MiB limit, but the DirectX 12 probe prints no Vulkan property, so only a `vulkaninfo` run with V30 loaded would show it. That is a separate, harder read, left open here; the probe runs above do not answer it. (`vkjson.json` from step 1 is the **system** driver's, not V30's.)

**Send back:** the five renamed `d3d12-probe*.txt` files, `vkd3d-f7d3d12probe.log` and `wine-events.log` from `Download/F7`, and the "Use Adrenotools Turnip" state.
*Source:* `kit/wine/ENHANCED.md` step 2; `kit/wine/tools/d3d12probe/README.md`.

---

### Step 8. Rockstar's launcher once on Wine 7014

**Needs:** the phone, GameNative **1.4.1**, GTA V Legacy installed in it, F7 Wine 7014 installed. **Time:** about 30 minutes. **Why:** it proves patch 0010 (so the container-wide `WINEDLLOVERRIDES` can go) and unblocks the lean Wine build (open item 6).

1. GameNative › GTA V Legacy's menu › **Edit container**:
   - General: **Steam Type** **Headless** (the default); **Wine Version** `proton-11.0-2-arm64ec-7014`.
   - Emulation: **FEXCore Preset** Performance (the earlier launcher runs used it).
   - Environment: **delete** any `WINEDLLOVERRIDES` row (that is the point of the test; patch 0010 should make it unnecessary). Add `STEAMHOST_LAUNCH_PARAMS` with the Value:
     `-forceLauncherPath "C:\Program Files\Rockstar Games\Launcher\Launcher.exe" -skipInstallers -nobattleye`
2. **Play**. Rockstar's launcher should open and sign in, then ask for an activation code (that is the known block, not a failure of this test).
3. **If the launcher's window closes at once, stop.** Do not put `WINEDLLOVERRIDES` back to "fix" it; send the logs. (The old container-wide override also takes DXVK and vkd3d-proton from the game.)
4. Copy out from `Download/F7/`: `wine-events.log`, `launcher.log` and `service_log.txt`.

A second run, only if the first works, tests patch 0008: add `WINE_F7_SERVICE_FEX=inherit` in Environment and play once more.

**Result:** the launcher opening with no `WINEDLLOVERRIDES` means 0010 works, and the lean build can be made. A window that closes at once means patch 0010 is not enough and the lean build waits.
*Source:* `kit/wine/ENHANCED.md`, end of Step 5; STATE.open-items.md, item 6.

---

### Step 9. NFL Street Reborn in Dolphin: the first run

**Needs:** your own patched image of the US NFL Street 2 (game ID `GN7E69`, made with Reborn's own launcher on a PC from your own disc) and Reborn's texture pack (`GN7E69` folder). The kit does not patch, download or share game files. **Time:** about 45 minutes for the first set-up. **Nothing here is built.**

1. **Check the image** on the Chromebook, with the image copied to it:
   ```sh
   python3 kit/f7.py nfl check --image /path/to/your-patched.iso
   ```
   Heed its warning if the image does not read `GN7E69` (chain L19.20). A compressed image (RVZ/GCZ) must be converted to a plain ISO in Dolphin first.
2. **Install Dolphin 2609b or newer** on the phone (the installed one is 2603a). Note: 2609b lacks the hang fix, so back out of settings **only after the title screen** (chain D19.389, L19.40). Keep a copy of your Dolphin settings and saves first.
3. **Prepare the settings and textures:**
   ```sh
   python3 kit/f7.py nfl prepare --image /path/to/your-patched.iso --textures /path/to/GN7E69 --out ~/f7-nfl --scale 2
   python3 kit/f7.py nfl push --out ~/f7-nfl
   ```
   `push` writes into `/sdcard/Android/data/org.dolphinemu.dolphinemu/files/` (`GameSettings`, `Load/Textures`) over adb. If it prints that adb could not write, use the Files app route in the `README-NFL.md` that `prepare` wrote.
4. Copy the image to the phone, open Dolphin, add its folder, start **NFL Street 2**.
5. Keep **Skip EFB Access from CPU** **off** (long-press the game › **Edit Game Settings**), and leave the **GPU Driver** on the system driver (**Settings** › **Graphics Settings** › **GPU Driver**; this one is global and only changes with no game running). Turnip is the **last** A/B, not the first.
6. Play the first few minutes; note whether it holds 60 fps (turn on Dolphin's on-screen FPS display if you can), whether the picture is right, and any stutter in the first minute (that is shader compiling).
7. When done: run step 1's test 5 (`dumpsys gpu --gpustats`) after restarting and playing Dolphin once.

**Send back:** `nfl check`'s output, a description of what you see (the frame rate if you could show it), and Dolphin's log if it crashed.
*Source:* STATE.md, the NFL row; `kit/f7kit/nfl.py`; chain link 19.

---

## HARD: cool starts and several sessions

### The cool-start routine for steps 10–12

Every Ocarina run uses this. A run that starts at thermal status 2 or more is **void**. Status 0 is **not** a cool start.

1. **Restart the phone.** (A restart does not keep swap down, but it clears the rest.)
2. **Unplug** everything; connect adb over wireless.
3. Open the phone (unfolded) and let it **rest** on a table.
4. Open Banana Native, let the **title screen finish its one-off warm-up**: its end line reads `prewarm: N of M pipeline keys …`. The title screen raises headroom again, so after it:
5. **Cool again** until the kit says go, game **closed**:
   ```sh
   python3 kit/f7.py heat check            # exit 0 = ready
   python3 kit/f7.py heat wait --max-min 60  # waits until ready
   ```
   It wants thermal status 0 and **headroom 0.55 or lower** (about 31.5 °C skin) and the battery at 35 °C or lower. Do not judge by status alone: it clears about one threshold late.
6. Only then open the game and play. Never start a second run until the phone has been cool again.

**Reading a run afterwards:** in the game's page › **Storage** › **Share log** (the "This game's newest log" row). On the Chromebook: `python3 kit/f7.py heat log <the log file>`.

---

### Step 10. Ocarina run C: the village with less work a frame

**Needs:** the **Black Shark cooler** on its own magnetic sheet on the bare back (out of the rugged case; the phone has no magnets), its own 40 W charger **not connected during the run** (AC off), Intelligent mode, firmly mounted, and the cool-start routine. **Time:** two sessions of about 20 minutes plus the cool-down before each. **Why:** the outdoor 20 fps is set by the host's work a frame, not heat; run C tests whether less work gets there.

**Session 1: Arm 1 (less work a frame).** In the in-game panel (the Back button during play opens it) › **Performance**:
1. **Draw distance:** Short.
2. **Fog at the cut:** Light.
3. **Shadow range:** Short (100). (Medium, 200, would change nothing: the game's last shadow split is 160.)
4. **Frame rate cap:** 20 (in-game panel, or the game page › **Performance** › **Speed**).
5. On the game's page › **Performance** › **Advanced** › **Extra environment**, add `DM_VK_GPU_FLOOR=0`.
6. Stand on the **village porch facing the village**, camera still, play **20 minutes**.
7. **Share log**, then `python3 kit/f7.py heat log <file>`.

**Session 2 (restart, cool again): Arm 2.** Same spot, same cap. Turn **Keep cave walls (Qualcomm)** **off**: game page › **Game** › **Game options**, or live in the in-game panel › **Performance**. Leave Draw distance at Auto. Play 20 minutes. Share log.

**Read:** fps, draws a frame, GPU ms and the host's cost (the replay's recording, its encoder drain, the encoder thread's time) from the pace lines. **Expected:** Arm 1: GPU time falls from 48.6 ms to about 25–30 ms, but the host's 84 ms recording frame sets 20 fps, so about 16–19 fps unless draws fall to about 1,700 or fewer. Arm 2: about 18–20 fps. 20 outdoors needs about 1,740 draws a frame or fewer.

**Send back:** both Share logs and a one-line note of the start headroom (from `heat check`).
*Source:* chain O9.13, O9.40; STATE.md, the Ocarina row.

---

### Step 11. The clean cooler A/B

**Needs:** the cooler, eight cool starts (four per arm; three cannot get below p = 0.10), several days. **Time:** about 30 minutes a run plus the cool-down. **Why:** run E's cooler gain was confounded (charger on, mount); this is the clean test (O9.14).

**Design:**
- Arms: **A = bare**, **B = cooler on** (Intelligent mode, firmly mounted, own sheet on the bare back, **AC off**).
- Order **A B B A B A A B**, or **paired nights** (one A and one B a night, order AB, BA, BA, AB). Never two runs the same day back to back.
- Same start every time: **rested headroom about 0.50 at the home screen** before the game opens (the title screen raises it).
- Each run: house **12 minutes**, then porch **15 minutes**, cap as in your last run.
- Judge on what the cap does not hide: **late-frame share, watts, headroom slope and minutes to thermal status 2**. Not median fps.

**How to run one arm, from the Chromebook** (the cooler is physical, so `f7 ab`'s in-app tests do not apply; use `bench`):
```sh
python3 kit/f7.py heat wait --max-min 60
python3 kit/f7.py bench --package dev.nxnative.android.f7 --manifest kit/manifests/oot-switch2.json --label bare-1 --target 30 --floor 20 --minutes 27
```
Use the label `bare-1`…`bare-4` for A and `cooler-1`…`cooler-4` for B. Start the game and reach the house after `bench` asks you to. (Use `dev.bananative.android` instead of `dev.nxnative.android.f7` if you test the official build; use one build for the whole series.) Compare after: `python3 kit/f7.py compare --a <bare run folders> --b <cooler run folders>`.

**Expected:** in the house, bare reaches status 2–3 within minutes while the cooled arm holds 30 at status 0; the porch stays near 12 fps in both arms (the host sets it).
**Send back:** the run folders' summaries (or the folders) and `compare`'s output.
*Source:* chain O9.14, L7.41, O20.6.

---

### Step 12. The flicker A/B on the System driver

**Needs:** a cool start for each of two sessions, the screen recorder on, the System driver, Automatic settings **off**, the camera held still. **Time:** two sessions, about 45 s a step. **Why:** it decides whether **Keep cave walls** stays on by default.

**Session 1: at a spot where fences or wooden things flash.** Stand still, camera fixed, screen recorder on. Give each step about 45 s (the log's `occlusion flips` line comes every 5 s):
1. As it is (all Auto, Keep cave walls on).
2. In-game panel › **Performance** › **Hold occlusion zeros (test)** › **2 reports**. Then back to Auto.
3. **Dynamic state resend (test)** › **Each pass**. Then Auto.
4. **Drop stale LRZ depth (test)** › **On**. Then Auto.
5. **Cave walls split spacing** › **Every 2nd**. Then Auto.
6. **Keep cave walls (Qualcomm)** **off**, then on again.

Write down the steps in which the flashing stopped or got worse. Set everything back to Auto. **Share log** (game page › **Storage** › **Share log**).

**Session 2 (restart, cool again): at a spot where Keep cave walls matters:** the thin roots at the Kokiri Forest entrance, or the canopy seen from the path. About 45 s each: Keep cave walls **on**; **off**; then, with it still off, one at a time: **Hold occlusion zeros › 2 reports**, **Dynamic state resend** (the value that helped above), **Drop stale LRZ depth › On**. Then, in a busy village view, Keep cave walls on, off, on (30 s each) for its cost. Set everything back to Auto. Share that log too.

**What decides it:** Keep cave walls goes off by default in a later build **only if**, at the second spot, one test slider kept the roots and canopy whole with Keep cave walls off (judged by the screen recording: frames with an object missing) **and** the same slider stopped the fences flashing. Fences alone never turn it off.

**Send back:** both Share logs and both screen recordings.
*Source:* `banana/README.md`, "Testing the flicker (A/B)"; chain O9.3.

---

## HARDEST

### Step 13. GameNative 1.4.2 (one-way)

**Needs:** about 30 minutes, **between GTA V tests**. **Back up first.** **Why:** the release v1.4.2 holds the #2562 fix that `c1dc119`'s wrapper lacks, but its database is version 31 and **1.4.1 cannot open it**: going back means uninstalling, and **uninstalling deletes the containers**.

1. **Back up saves and containers** (GameNative's own backup/export, and copy anything you care about from the app's storage). Without this you cannot undo.
2. Download the APK from the **release page** `github.com/utkarshdalal/GameNative/releases/tag/v1.4.2`, **not** the prerelease (`f674209`, which lacks #2562) and not the `-legacy-xr` file. Compare its SHA-256 with the one on the release page (this session could not read it: GitHub's API refused).
3. Install it over the old one.
4. **Test 6 first** (before any GTA V test on it): start any game once, then on the Chromebook:
   ```sh
   adb logcat -d | grep -E "Found no drivers|libvulkan_wrapper.so|Falling back to System driver"
   ```
   - **No line:** the wrapper archive loads on this phone.
   - **"Found no drivers"** or **"Failed loading library … libvulkan_wrapper.so":** it fails here as #2562 describes. Report it; keep GTA V on 1.4.1 if you still have it (you will not: the step is one-way).
   - **"Driver not found: … - Falling back to System driver":** that run used the phone's own driver; pick the driver again under **Graphics Driver Version** before trusting any result.
   `python3 kit/f7.py winediag collect --zip` also keeps GameNative's logcat lines.
5. Keep **Enable Anti-Cheat** (Edit container › General) **off** in GTA V's container.
6. Its first launches fetch a Gamescope payload and five wrapper archives: allow time and Wi-Fi.
7. Decide on the FEX uploads (step 3).

**Send back:** the logcat result and anything unusual at first launch.
*Source:* STATE.open-items.md, item 12; chain D16.108, L16.29, D16.48.

---

### Step 14. GTA V Enhanced: the download and the first start

**Needs:** about 105 GB of free storage, **Wi-Fi and the charger** for the download, Steps 3 and 7 done, Step 13 done if you want 1.4.2. **Time:** a long day for the download; the first start compiles shaders for several minutes. **Why:** the whole point.

**Download (Step 3 of `ENHANCED.md`)**
1. GameNative › **Library** › **Grand Theft Auto V Enhanced** › **Install**. Keep the phone on the charger and Wi-Fi. Legacy stays installed.

**Set the container (Step 4)** (before the first **Play**; **Disable child process restrictions** on first, step 3):
- **General:** **Launch Steam Client** on, **Steam Type** Headless, **Wine Version** `proton-11.0-2-arm64ec-7014`, **Screen Size** 1280x720 (16:9). Leave **Upscaling Resolution** Disabled. **Exec Arguments** `-nobattleye`.
- **Graphics:** the driver that **passed the probe** (Step 7), by default **Turnip Gen8 V30**; **DX Wrapper** VKD3D; **VKD3D Feature Level** **12_0** (never 12_1 or 12_2); **Graphics Driver** Wrapper.
- **Emulation:** **FEXCore Preset** Intermediate.
- **Environment:** nothing. No `STEAMHOST_LAUNCH_PARAMS`, no `WINEDLLOVERRIDES`. Delete a `VKD3D_SHADER_MODEL=6_0` row **only if** the game stops with a shader or DirectX 12 error (that start counts as one of the three launches).

**First start (Step 5)**
1. Press **Play**. GameNative's Rockstar sign-in window may open; sign in there yourself. Enhanced needs **no code**: if a code screen appears, close it and send the logs instead of typing anything.
2. The first start compiles shaders and can sit on a black or loading screen for several minutes.
3. In the game: the lowest quality steps; **Enable Ray Tracing**, **Frame Scaling**, frame generation, **VSync** and **Frame Limit** all **off**. GameNative's FPS limiter **off** for the first, cold reading.
4. **Stop rules:** at most **three launches**. Stop at a launcher or activation failure with no setting to fix it, at two crashes or kills in one session, or when five minutes of uncapped city driving from a cool start stay under about 43 fps (a 30 fps floor needs about 30 / 0.7). Keep the uncapped reading short: it heats the phone more than any capped run.
5. If it passes: set the **FPS limiter to 30**, then the 25–30 minute floor test of FPS research 07.

**If GameNative's stand-in does not get the game started**, use Rockstar's own launcher (step 8's settings): one **Play** with `STEAMHOST_LAUNCH_PARAMS=-nobattleye` so `PlayGTAV.exe` installs it, then `STEAMHOST_LAUNCH_PARAMS=-forceLauncherPath "C:\Program Files\Rockstar Games\Launcher\Launcher.exe" -skipInstallers -nobattleye`.

**What to send after a run** (from `Download/F7/`): `wine-events.log`, `vkd3d-GTA5_Enhanced.log`, `GTA5_Enhanced_dxgi.log`, and if the launcher ran, `launcher.log` and `service_log.txt`.

| In the logs | Means |
|---|---|
| `msgbox.show` with `ERR_GFX_D3D_NOD3D12` | Enhanced did not get its DirectX 12 device: check DX Wrapper and the feature level |
| `dll.load` of `d3d12.dll` with `"kind":"builtin"` | The container is not on VKD3D: Graphics › DX Wrapper |
| `exception.unhandled` in `libvkd3d`, `d3d12` or the driver | A crash in the DirectX 12 path |
| Code screen or *Activation Required* | Rockstar did not activate Enhanced from the Steam link: not a graphics problem |

**Afterwards:** once Enhanced is activated, start Legacy once. If Rockstar's licence for Enhanced covers Legacy, the code screen is gone.

**After the first start passes**, these follow (each its own cool session, one change at a time): the driver A/B (V30 against the Banners-AIO, `nolrz` set the same on both, four cool-start runs an arm), the LRZ A/B, the DXVK step ladder (2.4.1-gplasync baseline, then 2.7.1-1, 3.1.1, 3.2), and one `DXVK_LOG_LEVEL=info` run at the first Direct3D 11 start.
*Source:* `kit/wine/ENHANCED.md`, steps 3–5; open item 3.

---

## Quick order, if you only have a weekend

1. **Saturday morning:** step 4 (the key, on a computer) and step 3 (GameNative settings, phone).
2. **Saturday midday:** step 1 (the Adreno tests), then step 2 (needs Ocarina running; play 2 minutes first).
3. **Saturday night:** step 5 (the overnight loop).
4. **Sunday:** step 7 (the probes), then step 8 (launcher on 7014).
5. **Next week:** steps 10–12 (Ocarina), one cool session at a time.
6. **Only after those:** step 13 and step 14.
