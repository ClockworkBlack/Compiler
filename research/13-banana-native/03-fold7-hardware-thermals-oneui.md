# 13.3 Banana Native on the Fold 7: hardware, thermals, One UI

> Part of [report 13](README.md). Read its status box first: where this file and [STATE.md](../STATE.md) disagree, STATE.md wins. In particular, the owner's phone runs Android 16, not One UI 9 / Android 17 (section 3.2), and its own hot-start logs are in [report 12](../12-fold7-heat-fix/README.md).

## 3. Banana Native on the Galaxy Z Fold 7

### 3.1 Hardware that matters

| Factor | Fold 7 (SM-F966U1) | Relevance |
|---|---|---|
| SoC | Snapdragon 8 Elite for Galaxy, a slightly overclocked 8 Elite; Oryon CPU with **2 Prime + 6 Performance cores** (GSMArena) | Game code runs natively here. Wiki: the "Use fast cores" option is off by default and its effect is "not measured yet". |
| GPU | Adreno 830. The stock driver reported Vulkan 1.3.284 in an S25 Ultra log. **No `VK_EXT_mesh_shader`.** | Mesh/task shaders go through the compute fallback (v0.3.12+), which costs extra GPU time. |
| RAM | 16 GB | Meets the 12 GB minimum and MKW's 16 GB. An older OoT readiness check asked for about 14 GiB usable (issue #33, v0.2.4); v0.3.52-preview lowered OoT's memory caps for 12 GB phones. |
| Storage | 1 TB | Plenty of room: about 1 GB per prepared game, plus 2 GB of scratch space while preparing on the phone |
| Inner display | ~8-inch, 2184×1968, ≈1.11:1, 120 Hz | Close to the **10:9** aspect option (where a game supports it) or "Screen shape" |
| Cover display | 6.5-inch, ~21:9 | Use the **21:9** option where offered |
| Sustained GPU | 3DMark Wild Life Extreme stress: **45.4% stability** (HotHardware), **48.1%, 6,615 → 3,179** (Bandicoot Lab), 5,952 → 3,302 (BigGo) | Sustained GPU output is roughly half of peak. This is the single biggest limit on the Fold 7. |

### 3.2 Firmware status (December 2026)

- **One UI 9.0 / Android 17 is stable on the Fold 7.** Korea got build F966NKSUCCZIH (534.56 MB for beta testers, late September 2026). US carrier models got **F966USQUCCZIH** from about October 5, 2026, and global F966BXXUCCZIH followed. One UI 9.5 beta 1 began November 18, 2026 (per Wikipedia's One UI table); its availability for the Fold 7 is unverified.
- The research could not confirm the exact current **U1 (XAA)** build string. *Corrected 3 Dec 2026 ([report 13, firmware and Android](../13-fold7-firmware-and-android/01-firmware.md), sections 1.7 and 1.9):* Samsung's page gives it: US carrier models got One UI 9 from 2 Oct and the SM-F966U1 on 6 Oct 2026, as F966U1UEUCCZIH; the newest on 2 Dec is F966U1UESECZK2 (17 Nov). The owner's phone is on F966U1UES5AYJ3 (One UI 8.0, Android 16; `f7 doctor`, 2 Dec). Check Settings › About phone › Software information. Banana Native only needs Android 13+, and testers run it on Android 17 Samsung phones.
- *Repository note:* the owner's phone has not installed this update and runs Android 16 (SDK 36); see the status box and STATE.md.

### 3.3 Root and bootloader

- **Not possible.** According to SammyGuru's write-up of an XDA contributor's firmware analysis, One UI 8 sets `androidboot.other.locked=1` in all regions, so the OEM Unlock toggle is gone and the bootloader no longer contains the code needed to unlock itself. Android Authority confirmed the toggle is missing on its non-US Fold 7. US models (U/U1) were never unlockable anyway. Nothing in this report needs root.

### 3.4 Real data from the closest devices (issue tracker, November 2026)

| Device (GPU) | App / driver | Game | Result |
|---|---|---|---|
| Galaxy S25 Ultra SM-S938U (A830) | v0.3.26, system driver | OoT | Median **19.5 fps** (min 4.6, max 34.1); p95 frame time up to 88.7 ms; heat throttling flagged; log ends in a memory crash (#375) |
| Galaxy S25 Edge SM-S937B (A830, 12 GB) | v0.2.1–0.2.3 | OoT | Stock driver: black screen (missing `VK_EXT_map_memory_placed`, since worked around by PR #32). Turnip T30: 10–20 fps, then a crash. Turnip Gen8 V39: more complete scenes, major stalls, crashes (#34). |
| Same S25 Edge | Turnip Gen8 V39, 720p | Pokopia | "Approximately 60 FPS, apparently stable" (#34) |
| Galaxy S25 Plus (A830) | — | OoT | "Draws badly and very slowly" (#259, closed Nov 22) |
| Galaxy Z Fold 8 SM-F971B (A840) | v0.2.5, system | OoT | Log median 28.7 fps, Kokiri range |
| Galaxy Z Fold 8 SM-F971B (A840) | v0.3.1 system / v0.3.13 Turnip V39 | DK Bananza | Ran at 51–57 fps (system) or about 36 fps (Turnip), then "GPU driver lost" (#93) |
| nubia NX733J (A830) | Turnip V38 | DK Bananza | Reached the frame loop |
| AYN Odin 3 (A830) | — | OoT | 20 fps in 1 of 6 starts because the system lowered the GPU clock in a menu; fixed by **Keep GPU clock up** |

**Inference for the Fold 7:** on the current build with a cooler attached, OoT should run in the **20–30 fps** range on the system driver or 891.14, with the Performance preset, Full vegetation off and Draw distance at Medium. Pokopia should get close to 60 fps. DK Bananza should hold its 30 fps target. Treat MKW as "try it with the cooler". Without active cooling, expect the Fold 7 to fall below the S25 Ultra's numbers, because its sustained GPU stability is weaker.

*Repository note:* the owner's own sessions of 1 December, all started hot, are in [report 12](../12-fold7-heat-fix/README.md), section 2: on the official v0.3.54 from thermal status 2, a median 29.7 fps in light scenes and 17.7 in open ones **[F7]**.

### 3.5 Thermals: Black Shark Magnetic Cooler 6 Pro and the OtterBox Defender Pro XT

- **Cooler specs (retailer listings):** up to 35 W Peltier (TEC; one listing says 40×40 mm); claims a drop of up to 50 °C and surfaces down to −25 °C; **needs a 40 W+ charger, not included**; 12 N magnet; dual NTC sensors with anti-condensation logic; 0.71-inch status display; app control.
- **Project guidance:** a phone cooler is "recommended" in the README and "strongly" recommended for MKW. The Heat and Battery wiki says to "take the phone out of a case". Its logs show what heat does: DK Bananza with the prime core capped at 1.0–2.2 GHz, MKW with CPU caps of 2,227 and 1,862 MHz, and OoT dropping from 38–39 fps to 30–33 fps at thermal status 2.
- **The OtterBox problem (inference, high confidence):** a Peltier cold plate only works if it touches the phone's back glass, over the SoC area, directly. On a thick rugged case it ends up cooling the case's magnetic ring and the layers of polycarbonate and synthetic rubber, not the phone. The case also traps heat across the whole chassis. **Take the Defender off for long sessions** and put the cooler on the bare glass over the camera/SoC region of the main half, where reviewers say the Fold 7 heats up. The bundled magnetic ring plate gives non-magnetic phones grip; the Fold 7 itself has no built-in Qi2 magnets.
- **Condensation:** at maximum the cooler can go below the dew point. Use the app's automatic/medium modes, which rely on the NTC anti-condensation logic, and avoid "max" in humid rooms. (*Repository note:* report 12 uses low mode; proof-plan run E measures it.)
- **Power:** run the cooler from its own 40 W+ supply. If you play while charging, One UI's **Pause USB Power Delivery** (Game Booster) powers the phone straight from the charger and bypasses the battery to cut heat (described in reviews). (*Repository note:* the one readable test found a negligible effect, and runs here are measured unplugged; FPS 02.)

### 3.6 One UI settings (general Samsung guidance; Banana Native-specific behavior is marked)

| Setting | Recommendation | Why |
|---|---|---|
| Battery saver / Light performance profile | **Off** while playing | The wiki notes that battery saver and low-power modes cut clocks |
| Game Booster › Pause USB Power Delivery | **On** when charging | Less battery heat (see the repository note in 3.5) |
| Battery protection (80%/adaptive) | Optional | Helps battery lifespan; little effect on fps |
| App battery usage for Banana Native | **Unrestricted** | Prepare runs in the background and can take 20–45 minutes; keep the phone charging |
| All files access | **Allow** (the launcher card asks for it) | Lets dumps and `.nup` files be read in place; without it, dumps are copied into app storage |
| RAM Plus (virtual RAM) | Leave the default or turn it off (inference) | 16 GB is enough; swapping adds stutter. Use the app's own **RAM saver** only if Android kills a game. |
| Developer options | Not required | The app has its own ADB control switch, off by default |
| Gaming Hub / Game Optimizing Service | Leave on | Unverified whether it classifies Banana Native as a game; GameNative added a manifest attribute for this, which suggests classification matters |

### 3.7 Foldable-specific behavior

- **Inner screen:** v0.3.1 added "foldable inner screen" handling. Since v0.3.20 (OoT) and v0.3.21 (DK Bananza, MKW), Game settings › Aspect ratio offers **Screen shape** (fill the whole screen), **21:9, 4:3, 10:9, 1:1**. **10:9 matches the inner display (2184×1968) almost exactly.** Known problem: on near-square shapes, MKW's kart-select 3D preview runs past the right edge; menus and the HUD stay in a centered 16:9 area.
- **Cover screen:** pick **21:9** where a game offers it; otherwise use Fit (letterboxed) or Stretch.
- **Open issue #74** ("Render in the screen's own aspect ratio… foldables") is still open with "needs-retest", and #348 (DK Bananza stretching) is open. Fold/unfold continuity mid-game is not documented officially. Only the unofficial Raphix91 fork advertises live layout switching.
- **Rotation:** Landscape (default) or Automatic. For the inner screen, Landscape plus Screen shape or 10:9 is the practical setup.

### 3.8 Controllers on the Fold 7

- Any Android-recognized Bluetooth or USB-C gamepad works. **Each pad is its own player**, and the in-game panel lets you pick player 1. Per-game button mapping, rumble, gyro aiming (v0.3.26+), Xbox-label option, and on-screen touch controls set to Auto/On/Off.
- Open the in-game panel with the **Home button or by holding − and + for half a second**.
- **Telescopic USB-C controllers:** the Fold 7's unfolded width, thickness and camera bump make most clamp controllers awkward on the inner screen (inference). A Bluetooth pad with the phone on a stand is the most comfortable option, and it leaves the back free for the cooler.
