# 13.6 Bleeding edge, December 2026

> Part of [report 13](README.md). Read its status box first: where this file and [STATE.md](../STATE.md) disagree, STATE.md wins. The upstream fixes already carried by the Banana Native F7 build are listed in [banana/README.md](../../banana/README.md).

## 6. Bleeding Edge, December 2026

- **Preview channel:** Settings › Updates › Update channel › Preview gives v0.3.55-preview, with a 46 MiB shared host library, Fast Fusion, Orbitals, Kirby and the 42-PR merge. Stable stays on v0.3.54.
- **`android` branch activity (Dec 1–2, 2026):** Metroid Prime 4 profile (#788), hardened C string handling (#718), online libraries built from verified upstream archives, cross-platform test fixes (#812), and a `linux/` host directory, which hints at a Linux target (inference).
- **Upcoming:** the first release from the new maintainer, at least two weeks after November 28, signed with a new key and announced in advance.
- **Driver front:** Turnip Gen8 (whitebelyash's `turnip/gen8` branch plus upstream Mesa 27.0.0-devel) is moving fast. Mesa upstream A825 support is tracked in MR 46716. Extracted Qualcomm 891.x blobs needed an AIBinder NDK stub on Android 15+ (PR #32, Nov 8). Qualcomm's Adreno 830 drivers still expose no `VK_EXT_mesh_shader`, so the compute fallback remains on the critical path. (*Repository note:* Turnip v27.0.0-R3 exposes mesh shaders by emulation and was still about 20% slower than Qualcomm's driver; FPS 03.)
- **Power-user techniques with measured effect:**
  - A fixed 30 fps cap. This also lowers the GPU clock floor and power hint (PR #548, v0.3.51).
  - OoT Draw distance Medium, which cuts draws by about 46% (in Hyrule Field, on an Adreno 840 phone).
  - Background pipelines on, plus the warm-up screen.
  - Keep GPU clock up, only for the Adreno 830 "stuck after menu" case.
  - Picking the driver per game rather than globally.
  - Advanced › GPU timing "Per segment", so dynamic resolution sees the real GPU time.
- **Developer switches** (for your own forks and tests): `DM_VK_EAGER_TEX`, `DM_VK_PSO_ASYNC`, `DM_VK_IMG_LIMIT_MB`, `DM_OPMODE` (0 = handheld), `DM_ONLINE`, `DM_NET_TRACE`; build options `-PnxPlay=true` and `-PnxMinSdk=31` (groundwork for Android 12; Android 13 is still required).
