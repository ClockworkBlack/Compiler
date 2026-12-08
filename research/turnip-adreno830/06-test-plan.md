# 06 Test plan: one driver A/B on the Fold 7, without root

A small, safe test that answers one question: **is a current Turnip better than GameNative's default V30 for GTA V on this phone?** It follows this repository's rules ([STATE](../STATE.md), [report 12](../12-fold7-heat-fix/02-start-cool-checklist.md)):
- start cool;
- measure unplugged over wireless debugging;
- never test back to back;
- a run that starts at thermal status 2 or more is void.

Ocarina is not in this plan: it stays on the system driver ([04](04-what-to-use-in-each-app.md#2-banana-native-ocarina-of-time-switch-2)).

## 0. Before any run

- **The game must already run on V30.** Enhanced has never been launched; Legacy waits for a CD key ([STATE](../STATE.md)). Until one of them reaches gameplay, do only step 1 below.
- **Download the test driver on the phone**, without unzipping it:
  - **Arm B**, the main one: the newest **Banners-Turnip** release's `Turnip-v27.0.0-YYYYMMDD-Banners-AIO.zip`, dated 24 November 2026 or later, from `github.com/The412Banner/Banners-Turnip/releases`.
  - **Arm C**, optional: StevenMXZ's **Turnip v27.0.0-R3** (tag `v40`) from `github.com/StevenMXZ/Adreno-Tools-Drivers/releases`.
- **Check the file:** compare its SHA-256 with the one in the release notes, where the notes give one.
- **Import it:** GameNative **Settings › Emulation › Driver Manager › Import ZIP from device**.
- **Keep the drivers out of the repository.** No driver files go into it.

## 1. Probe each driver first (2 minutes each, no game needed)

Run the DirectX 12 probe ([kit/wine/tools/d3d12probe](../../kit/wine/tools/d3d12probe/README.md)) once per driver, in the same container, changing only **Edit container › Graphics › Graphics Driver Version**. Rename `Download/F7/d3d12-probe.txt` between runs. *Added 3 Dec 2026 ([chain link 12](../../chain/12-turnip-and-driver-loading.md), O12.1, C12.3):* before Enhanced's first start the probe list is longer than this plan's two test drivers: V30 (note **Use Adrenotools Turnip**), V30 with `FD_DEV_FEATURES=supports_double_threadsize=0`, **System**, Turnip Gen8 V38 and the AIO, R3 optional ([kit/wine/ENHANCED.md](../../kit/wine/ENHANCED.md), step 2, item 5). A pass makes a driver eligible, not better; V30 starts the game, and this plan's A/B follows.

| Line in the probe | V30 result on 2 Dec **[F7]** | What to look for with the new driver |
|---|---|---|
| `adapter 0:` | `Adreno (TM) 830 ()` | `Turnip Adreno (TM) 830` confirms the new driver loaded. A " (raytracing disabled)" suffix would mean the kernel fuse is off on this phone. *Corrected 3 Dec 2026 (chain D12.72, D12.56):* only builds with Mesa's !46694 (30 Nov) start the name with "Turnip": Banners-Turnip from v27.0.0-20261130-r4 on. Banners' -r3 (even of 30 Nov), R3 and V38 print `Adreno (TM) 830` (read in their code; not yet seen on this phone **[inferred]**), and V30 prints `Adreno (TM) 830 ()`, its "()" an empty version. So the name proves the driver only for an -r4 or later zip, and may not tell V38 from V30. Check the others by the lanes (next row), the heap (11,327 MB is Turnip's, three quarters of RAM; the phone's own driver shows about 15,103 MiB), the budget line (it needs an extension the phone's own driver lacks) and GameNative's log line "Falling back to System driver" ([Adreno 830 report](../adreno-830/README.md), section 9.2, test 6). GameNative lists an imported zip by its `meta.json` name, which for AIO and R3 lacks "gen8" |
| Highest feature level | 12_0 (real) | Must stay 12_0, or Enhanced will not start |
| `wave ops … (lanes …)` | 64–128 | **64–64** means Mesa's A830 wave setting, the one Banners checked with subgroup tests **[inferred]**. *Corrected 3 Dec 2026 (chain D12.74):* on gen 8 GPUs Banners-AIO keeps Mesa's 64-wide waves but adds WinNative's half-wave subgroups (a smallest subgroup of 32), and R3 (tag `v40`) does the same, so both most likely read **32–64** here **[inferred]**. 64–128 is 128-wide waves (V30, V38) |
| Tiled buffer and texture | ok | Must stay ok (*5 Dec 2026, chain-inbox GRD7:* "ok" means created; the probe maps no tile) |
| Present test | 180 frames in 3.00 s | About 60 per second |
| `TU_DEBUG=` | `noconform,nolrz` | Without `nolrz`, GameNative did not add it, because the name lacks "gen8" ([02](02-the-fold-7-as-a-turnip-target.md#34-two-gamenative-switches-that-do-less-or-more-than-they-say)) |

If the new driver fails any "must" line, stop there. V30 stays, and the finding goes in `kit/wine/results/`.

## 2. The game A/B

**Arms:**

| Arm | Graphics Driver Version | `TU_DEBUG` (Edit container › Environment) | Changes against A |
|---|---|---|---|
| A | Turnip Gen8 V30 | as GameNative sets it (`noconform`, plus automatic `nolrz`) | baseline |
| B | Banners-AIO ≥ 24 Nov | `noconform,nolrz` | the driver only. *Corrected 3 Dec 2026 (chain D12.74):* the driver with its own gen 8 patches: on the A830 an AIO also forces `nocb`, emulates mesh shaders in compute, halves the smallest subgroup and turns per-sample interpolation off. A difference between A and B is the build as a whole, not Mesa's version alone |
| B2 | Banners-AIO ≥ 24 Nov | `noconform` | the driver and LRZ on |
| C (optional) | Turnip v27.0.0-R3 | `noconform,nolrz` | the driver only. *Corrected 3 Dec 2026 (chain D12.74):* the driver with R3's own A830 patches, the same as B's without the forced `nocb` |

**Order:** A, B, A, B on one day, each from a cool start; then B2 against B on another day. *Corrected 7 Dec 2026 (chain L7.41, O12.2):* two runs an arm cannot decide; run four cool-start runs an arm in A B B A order, or six pairs, over several days, after one uncounted first run on each driver. Keep everything else the same as the working container: Wine 7014, VKD3D 3.1 for Enhanced or DXVK 2.4.1 for Legacy, a 30 fps cap, 1280 × 720 to start. The first start on each driver builds new shader caches, so count the **second** run of each arm.

**Record, per run** (the kit's `f7 bench` and heat logging where they apply): *Added 3 Dec 2026 ([chain link 8](../../chain/08-gta-v-on-the-phone.md), D8.47, L8.19; [link 11](../../chain/11-gpu-and-qualcomm-driver.md), C11.5):* start every arm by hand, with `f7 bench` run without `--launch` (or `f7 ab` and `f7 repeat` with `--no-launch`): a kit launch of GTA V sets Turnip Gen8 V30 for that start, so an arm B started by the kit would measure V30. The GPU clock and busy files below were not readable over adb on this firmware (`f7 doctor`, 2 Dec).
- the adapter name (step 1);
- frame rate and late frames from GameNative's HUD or the kit;
- GPU clock and busy from `/sys/class/kgsl/kgsl-3d0/devfreq/cur_freq` and `/sys/class/kgsl/kgsl-3d0/gpu_busy_percentage`, if readable on this firmware;
- thermal status at start and every five minutes, and battery temperature;
- any picture fault, with a screenshot. Torn or blocky frames that are not in the game point to the gralloc problem ([02](02-the-fold-7-as-a-turnip-target.md#31-snapalloc-the-buffer-allocator-mesa-cannot-read-yet)).

Turnip writes its own messages to logcat under the tag `MESA` (`adb logcat -s MESA`) when built for Android, as adrenotools builds are **[doc]**. Whether GameNative's container passes them through was not checked **[lead]**.

**Stop rules:**
- A GPU hang, "device lost" or a crash: stop and write it down.
- If it repeats, try `TU_DEBUG=noconform,nolrz,sysmem` once.
- Never continue on a phone at thermal status 2 or more.

## 3. What would change the default

- **Switch the game to the new driver** if B beats A on the late-frame verdict in both pairs, with no new picture fault, at the same thermal status **[inferred]**.
- **If B2 beats B**, LRZ is worth having on that driver **[inferred]**.
- **Otherwise V30 stays.** Note the result in `kit/manifests/gtav-legacy.json` (`results`) and in [STATE](../STATE.md).

## 4. Smaller checks worth one run each

1. **Ray-tracing fuse:** in arm B's probe, the adapter name with or without " (raytracing disabled)". It answers whether Turnip can offer ray queries on this phone (open item 7 in [05](05-known-issues-and-measurements.md#3-not-measured-anywhere-found)). *Corrected 3 Dec 2026 (chain D12.73):* partly answered already. V30's source offers the A830's ray queries only if the kernel reports the fuse on, and otherwise, or if the query fails, ends the GPU name " (raytracing disabled)". The 2 Dec probe's name, `Adreno (TM) 830 ()`, lacks it **[F7]**, so the fuse most likely reads on **[inferred]**. A direct read is still open.
2. **The `TU_DEBUG_FILE` trick** for quick LRZ or sysmem comparisons within one session. Mesa re-reads that file at run time for some options (`sysmem`, `gmem`, `nolrz` and others) **[doc]**. It needs a writable path inside the container. Untested in GameNative **[lead]**.
3. **After any One UI update**, repeat step 1 with V30 and the current test driver. A Samsung update could bring the KGSL fix for the alpha bug ([02](02-the-fold-7-as-a-turnip-target.md#32-the-kgsl-alpha-bug-on-every-a8xx-phone)), or break libadrenotools on Android 17 builds ([02](02-the-fold-7-as-a-turnip-target.md#5-android-16-now-android-17-later)).
