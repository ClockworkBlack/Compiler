# 13.4 Setting Banana Native up on the Fold 7

> *Corrected 3 Dec 2026:* 2 statements below were overturned by later work; each is marked where it stands.

> Part of [report 13](README.md). Read its status box first: where this file and [STATE.md](../STATE.md) disagree, STATE.md wins. On the owner's phone the official app is the pack source and the [Banana Native F7 build](../../banana/README.md) is the one to play on; for caps and scenery settings use [FPS 03](../fps/03-ocarina-of-time-in-banana-native.md) and [objects/README.md](../objects/README.md).

## 4. Step-by-Step Setup on the Fold 7

### 4.1 Get a legitimate build

1. Download **only** from the official releases page: `https://git.eden-emu.dev/moceure/BananaNative/releases` (or Wick3dPhant0m/BananaNative after the transfer). *Corrected 3 Dec 2026 ([01](01-identity-and-history.md), section 1.1, and [banana/pins.env](../../banana/pins.env)):* the transfer took place on 30 Nov 2026, so the releases page is now `https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/releases`, where the F7 build downloads v0.3.54 from; the old address redirects. The README warns: "Nobody from the project will ask you for money, keys or game files." Mirror sites such as "switch2e.com", APK-hosting pages and GitHub copies are not official.
2. **Check the SHA-256** before installing:

| APK | Date | SHA-256 |
|---|---|---|
| banana-native-v0.3.54.apk (stable) | 2026-11-28 | `462157f548bbbd12fb632720333985899afcfc89e667e44beace58e508116ebc` |
| banana-native-v0.3.55-preview.apk | 2026-11-28 | `2a80095256c597b01d1576a45a6d5d8e5adcf917e3e556f79705ab3d25253757` |
| banana-native-v0.3.51.apk | 2026-11-22 | `859169aba9f4763ed672fde0e7072d4d5e07bff7b6e1afd0a2c012d35e0c569d` |

3. **Plan for the key change:** the new team's first release installs as a separate app. Before moving: on each game page, open Saves › **Back up saves** (to `/sdcard/Switch2/save-backups`, which survives an uninstall), then Storage › **Export pack…**. In the new app: add the game, **Import pack…**, **Restore saves**.

### 4.2 Recommended storage layout (1 TB device)

```
/sdcard/Switch2/
  0400486024DEC000/               # your OoT dump: base/, updates/<ver>/, dlc/ (each with exefs/ + romfs/)
  0400486024DEC000-work/
    android-pack/                 # prepared pack (~250–400 MB)
  save-backups/                   # created by "Back up saves"
/sdcard/Documents/Emulation/bios/Lossless.dll   # optional, your own copy (also searched: Switch2/, Download/)
```

Supported inputs: a dump folder, a `.nup` file, a plain NSP written by NSP Box, and NX archives (`.nx`, NXConvert) as of November 30. Not supported: XCI and encrypted retail NSP.

### 4.3 First run

1. Install the APK and grant **All files access**.
2. Settings › **Readiness check**: confirms the GPU, driver, RAM and Android version.
3. **Add game** → pick the folder or `.nup` → **Prepare**. Keep the phone charging and cooled; Prepare can pause itself when the phone is too hot ("Go on anyway" overrides this). For MKW, prepare on a PC or Mac instead (Mac is tested; the Windows packer is "new and not yet tested on a real PC").
4. Open the game's ⋯ page and tap **Recommended** if it is shown. For OoT on Qualcomm drivers from version 0x80320000 on, this picks the system driver, the Performance preset and Full vegetation off.
5. Let the first sessions run untouched. On a cold pipeline cache, OoT takes about 2.5–3 minutes to reach gameplay and stutters for a while; a warm start takes about 40 s. The wiki says: "Do not tune a game during this period."

### 4.4 GPU driver selection for Adreno 830

| Driver | Version / date | Use on the Fold 7 |
|---|---|---|
| System (Samsung/Qualcomm stock) | Ships with the firmware | **Default for OoT** (1.5–2× faster than Turnip there); fine for DK Bananza and Pokopia |
| **Qualcomm 891.14** (StevenMXZ/Adreno-Tools-Drivers, credited to OnickerMeow) | Released 2026-11-06 | The wiki's "best results we saw" and listed as "(recommended)" in the app; known fault: OoT cave walls on Death Mountain Trail (enable **Keep cave walls**); 16–49% of foliage draws skipped in one test |
| Turnip Gen8 **V39** / v27.0.0-R2 (patched and unpatched builds) | 2026-11-07, Vulkan 1.4.367 | **Mario Tennis Fever** (about 60 fps); Splatoon Raiders (white scene on System); fallback when System crashes |
| Turnip Gen8 V38 / v27.0.0-R1 | 2026-10-19 | Older; lists A830 explicitly |
| Qualcomm 891.11 / 891.17 / 886.6, Turnip v27.0.0-R3 | 891.11 from Xiaomi sources; others newer (dates not verified) | Untested in Banana Native docs; try only for testing |
| Banners-Turnip hourly A8xx (The412Banner) | e.g. `Turnip-v27.0.0-20261201-A8xx` | Bleeding edge, CI-checked only; on 2026-11-05 the maintainer found that a gen8-stack config caused wrong subgroup math on Adreno 830 and fixed it |

Install a driver: Settings › GPU driver › **Install… › Download…** (lists StevenMXZ releases) or **Pick a zip…**. Set it globally or per game. **Every driver change resets the pipeline cache**, so expect another slow first start.

### 4.5 Recommended per-game settings for the Fold 7

| Setting | Recommended starting value | Notes |
|---|---|---|
| Frame-rate cap | **30** (OoT ships with a 60 cap) | "A steady 30 beats 25 to 40"; since v0.3.51 the GPU clock floor follows the cap, so less heat. *Corrected 3 Dec 2026 ([report 12](../12-fold7-heat-fix/04-build-changes.md), section 1):* not on this phone's kernel, which takes only the highest clock: up to v0.3.54 the floor asked for the top GPU clock in every scene at the 30 cap. The F7 build's patch 0005 lets menus, the title and loading go to the governor. *Repository:* 20 before open areas |
| Resolution | **Performance** preset (OoT: 1280×720 window, about 960×540 scene) | Then try Balanced once the phone runs cool |
| Aspect | **10:9** or Screen shape (inner), **21:9** (cover) | Where the game supports it |
| OoT Draw distance | **Medium (150)** | The biggest saving: about 2,600 → about 1,400 objects drawn per frame (Hyrule Field, Adreno 840). *Repository:* it cuts scenery; see objects/README.md |
| OoT Full vegetation / Shadow range | Off / shorter | *Repository:* speed settings that leave plants out; see objects/README.md |
| Background pipelines | **On** (default) | Worst frame on a cold cache went from 8.1 s to 3.7 s (one measurement, DK Bananza) |
| Keep GPU clock up | Off; turn **on** only if a game starts stuck at about 20 fps after menus | Seen on Adreno 830 (Odin 3) |
| Instanced draws / Classic render passes | **Off** | A tester lost the GPU on Adreno 830 + Turnip in 1–2 of 5 starts |
| Fast FP16 (Turnip only) | Off unless testing | Community change, not verified by the maintainers |
| RAM saver / RAM saver: Strong | Off on 16 GB | Only if Android kills the game |
| Frame generation (LSFG) | Off while hot; try 2× toward 60 only if the base 30 is rock-steady and cool | Adds GPU load and one frame of latency; a GPU-bound game "gets no free frames" |
