# 05 · Shared services

> Part of the [design-patterns study](README.md) in [report 13](../README.md). Read its status box first: where this file and [STATE.md](../../STATE.md) disagree, STATE.md wins.

- **GPU drivers:**
  - AdrenoTools zips (with `meta.json`) serve the bionic engines (Banana Native, Dolphin). GameNative loads Turnip inside its container.
  - The shell can keep one catalog on shared storage, but each app must import a driver itself.
  - Current A8xx Turnip: Banners-Turnip `Turnip-v27.0.0-20261201-A8xx.zip` [doc]. Its notes say a family-config change made subgroup math "return wrong results on an Adreno 830" until reverted (5 Nov 2026) [other, the Adreno 830 device is not named].
  - Banana Native's Ocarina row works on both the system driver and Turnip [vendor]. Start on the 512.800 system driver.
  - Driver files are never committed to this repository (its rules forbid GPU driver blobs).
- **Frame generation:**
  - Banana Native carries Eden's GPL-3.0 port.
  - GameNative downloads Lossless Scaling through Steam.
  - LSFG-Android (FrankBarretta) is MIT at the root and in `lsfg-vk-android/`, but its app subtree forbids Play Store and commercial use [doc].
  - Lossless.dll is user-supplied only.
  - Frame generation stays off while a floor is being proved (STATE.md).
- **Heat governor policy (common):** caps on divisors of 120 Hz; step down at headroom 0.80; Automatic 20 fps outdoors or when warm; start cool. This is already encoded in this repo's patches. The shell only distributes the thresholds. (*Repository note:* 0.80 is provisional until the Fold 7's thresholds are read, and Ocarina's own caps are 60, 30 and 20.)
- **Caches as packs:** Banana Native packs; GameNative 1.4.1's "shared shader and FEX caching" [doc]. `VK_KHR_pipeline_binary` on Adreno 830 was not verified [lead]. Caches stay on the phone: none go in this repository.
- **Fold handling:** Banana Native v0.3.1 added "foldable inner screen" [doc]. The contract field `f7.screen` lets each engine pick its aspect. Swapchain recreation on fold or unfold is engine-internal [inferred].
- **Diagnostics:** one digest format for every engine: engine version, driver, profile, the last 200 log lines and the thermal trace. Personal details come out before anything is shared (this repository's rules).
