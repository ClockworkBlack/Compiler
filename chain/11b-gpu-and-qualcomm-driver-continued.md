# Link 11, continued: The GPU and Qualcomm's own driver

The rest of [link 11](11-gpu-and-qualcomm-driver.md), whose own file reached its budget on 8 December 2026. Its lines belong to link 11 and number on from that file's (`python3 kit/f7.py chain next 11`); the two files are one link, read in order. `f7 chain link 11` shows both.

## Data

| ID | Fact | Label | Source |
|---|---|---|---|
| D11.53 | The window intervals behind runs A and E's GPU times (stationary block bootstrap over the five-second windows, 95 %): the porch at the 20 cap read 76.0 ms of GPU busy in run A (74.8–81.5, 191 windows; the window clock's median 734 MHz, quartiles 660–734) and 48.6 ms in run E at status 0 (48.5–48.6, 72 windows; 1,200 MHz throughout); Link's house 36.0 ms in run A (35.9–38.6, 127 windows; median 660 MHz) and 27.0 ms in run E (25.1–27.1, 155 windows; median 900 MHz). Draws a frame: about 3,240 and 3,080 at the porch, 1,055 and 1,022 in the house | [F7] (the owner's phone) | [expert gaps](../research/14-expert-measurement-gaps/staged-2026-12-05/data.md), "The phone's figures" (XD1–XD3); [derived.tsv](../research/14-expert-measurement-gaps/staged-2026-12-05/derived.tsv), written by [derive.py](../research/14-expert-measurement-gaps/staged-2026-12-05/derive.py) from the [timeline](../research/12-fold7-heat-fix/runs-2026-12-04/timeline.tsv); checked at the source 5 Dec |
| D11.54 | Report 13 (measurement gaps, 4 Dec): Android 16 opens the kernel's `power/gpu_frequency` trace event to adb on retail builds, and Qualcomm's KGSL in the Galaxy S25+ kernel source sends it at every clock change, so a Perfetto trace would most likely give the GPU clock for any app, GameNative and Dolphin included. It gives the clock now, not the cap, and 0 while the GPU sleeps; Perfetto's maintainers guarantee such events only on Pixels, and one older Qualcomm phone lacked it. Untested on this phone | [doc] (Android 16 source; Galaxy S25+ kernel source); [inferred] (for this phone) | [report 13, measurement gaps](../research/13-measurement-gaps/README.md), section 4; the same, section 1 (points 1–3) |

## Logic

| ID | From | Therefore |
|---|---|---|
| L11.27 | D5.67, D5.73, L11.3 | **Partly replaced by L11.28** (8 Dec): GPU time follows the clock, but more slowly than 1/f: α 0.86 (95 % 0.83–0.98); 1/f predicts 45.1 ms (44.3–48.0) against 48.6 measured, so "confirms" was too strong. The rest stands: the village view is limited by work, not heat. Was: "The village view is limited by work, not heat: at status 0 with every clock at its top it still ran 12 fps, with 48.5 ms of GPU and about 43 ms of host CPU a frame. Run A's 76 ms at 734 MHz scales to 46.5 ms at 1,200, which the cool measurement confirms: on this phone GPU time follows the clock, as L11.3 assumed" |
| L11.28 | D11.53, D5.67, D5.73, L11.3, D11.6, D11.5 | GPU time follows the clock, but more slowly than 1/f. With time ∝ clock^−α and each run's clock taken as the harmonic mean of its windows, α = 0.86 at the porch (95 % 0.83–0.98) and 0.81 in the house (0.72–1.06); per draw, as run E drew about 5 % fewer, 0.76 and 0.72. At α = 1 run A's porch predicts 45.1 ms at 1,200 MHz (44.3–48.0); run E measured 48.6, just outside, so L11.27's "confirms" was too strong. A GPU step also moves the memory vote (D11.6: 3,187 MHz at 734, 4,761 at 1,200), so α mixes core and memory clock. Scaled with α 0.86 instead of 1, L11.3's 2 Dec times from 443–607 MHz rise by about 10–15 %: dense views about 42–52 ms and light ones about 14–20 ms at 1,200 MHz, and run E's 48.6 sits inside [inferred]. The 2 Dec band is wider than these points: from the recorded ranges alone (86–118 ms at 443–607 MHz, D11.5; the per-line pairs behind 38–45 ms are not in the repository) dense views give about 32–60 ms at α 1 and 36–66 ms at α 0.86, 15–31 fps by the GPU [inferred]. And the step runs both ways: from 443 to 1,200 MHz the memory vote rises 3.1× (1,555 to 4,761 MHz) while the core rises 2.7×, so bandwidth-bound passes can gain more than the clock, and waits inside a submission gain nothing |
| L11.29 | D11.53, L11.28, O9.13 | A two-point fit, the house (27.0 ms at 900 MHz, about 21.1 ms at 1,200 by α 0.86, for 1,022 draws) and the porch (48.6 ms for 3,084 draws), gives GPU time ≈ 7.5 ms + 0.0133 ms a draw at 1,200 MHz. Run C's expected 25–30 ms of GPU (O9.13) would need about 1,300–1,700 draws, a cut of 45–58 %. The two scenes differ in pixels and passes, so this is a lead to test, not a forecast [inferred] |

## Conclusions

| ID | From | Conclusion | Status |
|---|---|---|---|
| C11.13 | L11.28, D11.53 | Scale GPU times between clocks as time ∝ clock^−0.86, not 1/clock, and carry the range (porch 0.83–0.98, house 0.72–1.06): a time scaled up from a low clock by 1/f reads up to about 15 % short; from the 2 Dec recorded ranges alone dense views span about 36–66 ms at α 0.86 (32–60 at α 1), and the memory vote rises 3.1× from 443 to 1,200 MHz against 2.7× for the core (L11.28) | Holds (two scenes of the 4 Dec runs, 8 Dec); how much of α is the memory clock is O11.14 |

## Open items: the data still missing

| ID | The missing data | How to get it | Needs | We expect | It decides |
|---|---|---|---|---|---|
| O11.14 | GPU time at two clocks that ask for the same memory speed | Two GPU steps from 1,050 MHz up, which both ask for 4,761 MHz of memory (D11.6), at the same spot, cool phone, cooler on, the GPU held at each step in turn | a way to hold the GPU at a chosen step (the app's clock floor is the only candidate); phone, cooler, cool start | α nearer 1 than 0.86, as the memory clock no longer moves with the core [inferred] | C11.13, L11.28: how much of α is memory-bound |

## Where the sources disagree

- **Is the 15-step clock table this phone's?** D5.20, D11.3, D11.4, D11.46, L11.26. open, narrowed: D5.20 said 'in this phone', but it was read in Samsung's S25 and S25+ trees, where only it fits the logged 1,200 and 160 MHz; O11.2 or O11.10 reads the Fold 7's own
- **Which chip ID?** D11.1 (partly replaced), D11.46, L11.26. resolved in the sources: one per chip revision; most likely 0x44050001 here; O11.1 reads it
- **Is the chip the SM8750-AC?** D3.2 (replaced), D11.2. resolved: most likely, by the press and Qualcomm's Rev D brief (D11.2); it changes nothing in code
- **Can the adb shell read the GPU clock?** D2.20, D11.12. resolved for this firmware: f7 doctor found it unreadable on F966U1UES5AYJ3; the other KGSL files: O11.2
- **Is there an updatable GPU driver on this phone?** D11.33, D12.49. open: the GPU report reads empty properties as none, report 13 two package names on another Fold 7; what Qualcomm's holds is unknown (L11.16); O11.1
- **Are the present-timing extensions the driver's?** D11.29, D11.30. resolved: Android 17's loader adds them for any driver (D11.30)
- **12_0 or 11_1 on the phone's own driver?** D8.27, L15.1. open: the probe's 12_0 ran on Turnip Gen8 V30 (the recorded set-up; the file names no driver); without sparse aliasing VKD3D-Proton gives the stock driver 11_1; O11.6
- **Which One UI is the phone on?** D11.14, D10.1. resolved: One UI 8.0, inferred from driver .39 and read by f7 doctor (bootloader 5) on 2 Dec
- **Does a driver update empty Banana Native's pipeline cache?** D5.17, D18.9. resolved for the builds read: six builds, six cache IDs; this phone's own ID is unread (O11.7)
- **Does KGSL have an AQE query?** D3.15 (replaced), D11.36. resolved: both kernels define it (D11.36), so D3.15's inferred 'no such query' is wrong; whether the phone enables the AQE: O11.10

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

## Changed by later links

- On 3 Dec links 3, 7 and 8 replaced four lines it rested on: L11.7 now on D3.19 (was D3.2), L11.14 on D7.29 and D16.5 (D7.24), L11.22 on D8.27 (D8.13), L11.23 on D12.15 (D3.15).
- L14.9 and L15.4 set the probe's memory and wave figures against D11.19 and D11.21: it most likely did not run on the phone's own driver. L17.6 adds a use for O11.6.
- Also on 3 Dec: D3.19 into L11.7; D18.30 and B18.9 into L11.13 and C11.9; in round 4c D7.33 into C11.9, D18.21 into S11.4, D18.29 into O11.4, D5.19 into L11.5.
