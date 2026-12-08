# Link 11, continued: The GPU and Qualcomm's own driver

The rest of [link 11](11-gpu-and-qualcomm-driver.md), whose own file reached its budget on 8 December 2026. Its lines belong to link 11 and number on from that file's (`python3 kit/f7.py chain next 11`); the two files are one link, read in order. `f7 chain link 11` shows both.

## Logic

| ID | From | Therefore |
|---|---|---|
| L11.27 | D5.67, D5.73, L11.3 | The village view is limited by work, not heat: at status 0 with every clock at its top it still ran 12 fps, with 48.5 ms of GPU and about 43 ms of host CPU a frame. Run A's 76 ms at 734 MHz scales to 46.5 ms at 1,200, which the cool measurement confirms: on this phone GPU time follows the clock, as L11.3 assumed |

## Where the detail is

| ID | Topic | Read | What is there |
|---|---|---|---|
| M11.1 | The chip | [Adreno 830](../research/adreno-830/README.md), section 2 | Identity, clock steps and memory, GMEM, waves, UBWC, the AQE, the 840, benchmarks |
| M11.2 | The phone's own driver | [Adreno 830](../research/adreno-830/README.md), section 3.1 | Features read from the log, DirectX 12 on it, updates, defects |
| M11.3 | Measuring the GPU without root | [Adreno 830](../research/adreno-830/README.md), section 6 | The one-minute shell test, per-run reads, Android's GPU service, Perfetto |
| M11.4 | One UI 9 | [Adreno 830](../research/adreno-830/README.md), section 7 | What Android 17's loader and the driver add; which firmware carries which build |
| M11.5 | The tests, cheapest first | [Adreno 830](../research/adreno-830/README.md), section 9 | Tests 1–5 read only; 7, the probe on System; 10, FauxVkTest |
| M11.6 | The stock-driver note | [Stock note](../research/adreno-830/notes/stock-driver.md), "Feature matrix" | Every feature, limit and QCOM extension of .39 and the One UI 9 build; other emulators' workarounds |
| M11.7 | Its fact-check | [Stock check](../research/adreno-830/notes/verification/stock-driver.verify.md), "Cross-note questions" | Which firmware has which build; why the six extensions are the loader's |
| M11.8 | Vulkan on the Adreno 830 | [Vulkan 08](../research/vulkan/08-android-and-adreno.md), section 2 | What the One UI 9 driver has and lacks; heaps and queues |
| M11.9 | Saving the phone's Vulkan list | [Vulkan 11](../research/vulkan/11-what-it-means-for-the-fold-7.md), section 1 | How to save a Vulkan Hardware Capability Viewer report |
| M11.10 | Coding for the GPU | [firmware 04](../research/13-fold7-firmware-and-android/04-coding-for-it.md), section 4.3 | What the driver offers and Qualcomm's advice; section 4.8 has the pre-release driver package |
| M11.11 | Drivers on an 830, side by side | [Turnip 03](../research/turnip-adreno830/03-community-builds.md), section 3 | Samsung's build, Qualcomm 891.14 and Turnip builds in FauxVkDB |
| M11.12 | Official drivers newer than .39 | [Wine and Proton 02](../research/13-wine-proton/02-open-questions-answered.md), section 7 | Where they are, and why there is no standalone channel |
| M11.13 | The phone's 1 December log | [the 1 Dec log](../research/12-fold7-heat-fix/logs/2026-12-01-233021-fold7-oot-banana-f7.log) | Driver lines 47 and 141–164, settings line 58, memory line 368, GPU clocks |
| M11.14 | Qualcomm's plans | [GameNative 07](../research/gamenative/07-bleeding-edge-and-upstream.md), section 5 | The DirectX 12 driver claim |
| M11.15 | Sustained GPU on the Fold 7 | [Banana Native 03](../research/13-banana-native/03-fold7-hardware-thermals-oneui.md), section 3.1 | Reviewers' stress runs and what limits the phone |
