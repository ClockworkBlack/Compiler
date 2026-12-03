# 13.5 Game compatibility, and the owner's titles

> Part of [report 13](README.md). Read its status box first: where this file and [STATE.md](../STATE.md) disagree, STATE.md wins. Each title's status on the owner's phone is in STATE.md, "Each game".

## 5. Game Compatibility and Your Titles

### 5.1 Official Banana Native list (README and wiki, December 1–2, 2026; numbers from the developer's Adreno 840 phone unless stated)

| Game | Required version | Status | Notes |
|---|---|---|---|
| Donkey Kong Bananza | update 458752 | Supported | 30 fps; dynamic resolution |
| Fire Emblem: Fortune's Weave | update 131072 | Supported | 30 fps; native 4:3; "on Adreno 740 pick Turnip" |
| Mario Kart World | 1.8.0 | Supported | Needs 16 GB; cooler recommended; one Adreno 840 log median was 59.1 fps |
| Pokémon Pokopia | update 655360 (Ver. 2.0.1) | Supported | About 60 fps |
| Star Fox | update 131072 | Supported | Played start to finish by one player |
| Hyrule Warriors: Age of Imprisonment | update 196608 | Supported (README) / Experimental (wiki) | Current README: 35–56 fps (median 46) in field and battles on Turnip. An earlier README revision said "52-56 fps on Turnip" in menus, cutscenes and the first field, with "battles and the system driver… not tested yet". |
| **Zelda: Ocarina of Time** | **2.0** | **Experimental** | About 30 fps Kokiri / 50 indoors; system driver preferred |
| Mario Tennis Fever | update 327680 (1.1.1) | Experimental | About 60 fps on Turnip; system driver stalls |
| Fast Fusion | update 262144 | Experimental | About 60 fps in menus and races |
| Super Mario Bros. Wonder – NS2 Edition | 1.2.1, program 1 | Experimental | 30 fps first course (Turnip) |
| Orbitals | 1.1.2.0 | Experimental | About 20 fps split-screen |
| Splatoon Raiders | update 65536 | Experimental | Not playable (very low fps) |
| Kirby Forgotten Land NS2 Ed., Metroid Prime 4 (profile ported Dec 2), 87 Switch 1 profiles (from Peanuts Native 0.1.9) | various | Preview / untested | "These profiles still need testing on Banana Native." |

### 5.2 Your named titles

| Title | What it actually is | Best path on the Fold 7 | Banana Native? |
|---|---|---|---|
| **"Switch 2 Ocarina of Time recompile"** | Almost certainly the 2026 Switch 2 *Legend of Zelda: Ocarina of Time* (title `0400486024DEC000`), which Banana Native "recompiles" ahead of time from your own v2.0 dump | **Banana Native** (or Hokkaido's embedded engine). Expect 20–30 fps on Adreno 830 with a cooler; experimental. | **Yes**, the intended use |
| **GTA V** (Legacy / Enhanced) | x86-64 Windows, DX11 (Legacy) / DX12 (Enhanced) | Wine-based: GameNative / GameHub / Winlator (Box64 or FEX, DXVK or VKD3D-Proton, Turnip Gen8 or Qualcomm 8xx driver). Reference: ETA Prime measured "just above 40 FPS" at 720p Normal on an 8 Elite tablet (Tom's Hardware, Feb 21, 2026). **GTA Online is blocked by BattlEye.** *Repository:* the F7 Wine stack in GameNative, capped at 30 (STATE.md) | **No.** It cannot run x86 code. |
| **NFL Street Reborn** | A free fan mod of *NFL Street 2* (GameCube) that runs **in the Dolphin emulator**. Reborn 3.0 shipped September 12, 2026, with a roster update on November 27, 2026. Official installers cover Windows, macOS and Steam Deck. | **Dolphin for Android, run natively.** Copy the mod's game image and settings from a PC install. Do not run the Windows Dolphin build through Wine; that wastes translation overhead. Android support for the mod's launcher and online features is unverified. | **No** |

**On "native vs translated" for recompiles in general (inference):** N64Recomp-family ports (Zelda64Recomp, 2 Ship 2 Harkinian, Ship of Harkinian) are open source and can be built for Linux/ARM64. Native ARM64 Android builds, where they exist, will always beat running their Windows x86 builds through Wine/Box64, because they skip CPU translation and D3D→Vulkan translation. The research could not verify a current official Android build of Zelda64Recomp within its budget.

**Flag:** an AndroidSage article (September 9, 2026) and a YouTube video claim a "native GTA 5 Android port" reaching 58–80 fps on 8 Elite phones. These are **unverified and high-risk**: there is no official source, and "ported APKs" of AAA PC games are a common malware vector. Do not install them on a phone that holds your accounts.
