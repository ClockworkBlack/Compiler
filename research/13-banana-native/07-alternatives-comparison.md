# 13.7 Alternatives on the Fold 7

> Part of [report 13](README.md). Read its status box first: where this file and [STATE.md](../STATE.md) disagree, STATE.md wins. The engines this repository already uses, and its architecture decision, are in STATE.md.

## 7. Alternatives on the Fold 7

| Tool | What it runs | Engine | Openness | Use it for |
|---|---|---|---|---|
| **Banana Native** v0.3.54 | Switch 2 / Switch, from your own dumps | Native ARM64 + HLE + NVN→Vulkan | MIT, full source. *Corrected 3 Dec 2026 ([design-patterns study, 06](design-patterns-and-engines/06-licensing-and-legal.md), section 1):* GPL-3.0-or-later as a whole, full source | OoT (Switch 2), DK Bananza, Pokopia, MKW |
| **Hokkaido** 0.8.0 | Switch 2 | Eden-lineage emulator **plus** embedded Banana Native | Open (GitHub) | One app with a per-game engine choice; Exynos/Xclipse focus but Snapdragon works |
| **Peanuts Native** (igawa6) | Switch 1 | Banana Native fork | Open | Switch 1 titles natively (dual-screen extras) |
| **GameNative** v0.8.x | Windows PC games | Wine + Box64/FEX + DXVK/VKD3D; Steam, Epic, GOG, Amazon integration; v0.8.1 added Steam achievements and a performance HUD | Open source | GTA V (owned on Steam/Epic), store-integrated library |
| **GameHub** (v5.3.5 per DROIX) | Windows PC games | Proprietary-leaning tuned DXVK/VKD3D, FSR 3 | Closed | Heaviest AAA titles when GameNative struggles |
| **Winlator Ludashi / Bionic forks** (StevenMXZ, Pipetto-crypto) | Windows PC games | Wine; x86_64 containers with Box64, or **Arm64EC with FEXCore** (WowBox64 for 32-bit) | Open | Tinkering, per-game components (WCPs) |
| **Bannerlator** v2.7.1 (The412Banner) | Windows PC games | Continuation of Winlator Star Bionic; Proton 10.0-4; vkBasalt/ReShade; wrapper manager | Open | Bleeding-edge Winlator with a Wayland Turnip path |
| **Dolphin (Android)** | GameCube/Wii | Native ARM64 JIT | Open | NFL Street Reborn |

*Repository note on versions:* the GameNative version numbers above come from the research's sources; this repository's reports track GameNative v1.4.1 (25 November 2026) and its Proton 11.0-2 arm64ec, which the F7 Wine patches build on ([FPS research README](../fps/README.md), [kit/wine/README.md](../../kit/wine/README.md)).

**Bottom line:** none of the Wine-based tools runs Switch 2 games, and Banana Native runs nothing else. A "unified" experience on the Fold 7 today means a front end (ES-DE, Daijisho or Pegasus can launch Banana Native games directly since v0.1.1) that sits above several engines.
