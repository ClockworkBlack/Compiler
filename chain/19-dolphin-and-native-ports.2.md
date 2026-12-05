# Link 19, page 2: Dolphin and the native ports, continued

Page 2 of [link 19](19-dolphin-and-native-ports.md), whose first page holds the question, what the link rests on and the earlier lines. Lines here continue link 19's numbering (`python3 kit/f7.py chain next 19` gives the next free IDs) and are never moved to another page.

## Data

| ID | Fact | Label | Source |
|---|---|---|---|
| D19.58 | Dolphin (pin 44f6a703cbf2) reads a device's `driverID` only when the device reports Vulkan 1.2 or later: the `PhysicalDeviceInfo` constructor chains `VkPhysicalDeviceVulkan12Properties` only then, and `InitDriverDetails()` notes 'driver_id may be 0 on vulkan < 1.2' (`VulkanContext.cpp`). A Turnip reporting Vulkan 1.1 would have `driverID` 0, fall through to vendor 0x5143 and be classed as Qualcomm's driver, with Qualcomm's work-arounds. | [doc]; [inferred] (a Turnip reporting 1.1) | [expert/dolphin/06](../expert/dolphin/06-vulkan-backend.md), section 3.4 (the consequence is the note's [inferred]) |
| D19.59 | On Turnip, Dolphin (pin 44f6a703cbf2) applies only the Android precompile row of its Vulkan bug table: `Source/Core/VideoCommon/DriverDetails.cpp` has no `DRIVER_FREEDRENO` row, so the EFB depth buffer is D32F, reversed depth range and primitive restart are used, staging memory follows VMA's defaults, readbacks copy straight from the optimal image, and the TEV colour work-around is off. Refines D19.13: what each of Dolphin's missing Qualcomm rows changes on Turnip. | [doc]; [inferred] (what each missing row changes, read from the table) | [expert/dolphin/06](../expert/dolphin/06-vulkan-backend.md), section 4.3 |
| D19.60 | Dolphin's `EmulationActivity` (pin 44f6a703cbf2, `Source/Android/app/src/main/AndroidManifest.xml`) declares no `android:configChanges` (the settings activity declares `orientation\|screenSize`), so folding or unfolding the Fold 7 recreates the game screen while emulation keeps running; it declares `android:preferMinimalPostProcessing="true"`. | [doc]; [inferred] (the recreation, from the manifest) | [expert/dolphin/README](../expert/dolphin/README.md), "By symptom on the phone" |
| D19.61 | Dolphin (pin 44f6a703cbf2) on Android loads a custom driver only when GFX `DriverLibName` is set and `SupportsCustomDriver()` holds (`android_get_device_api_level() >= 28`), through `adrenotools_open_libvulkan()` with `ADRENOTOOLS_DRIVER_FILE_REDIRECT \| ADRENOTOOLS_DRIVER_CUSTOM`. If that load fails it logs 'Loading driver {} failed.' and goes on with the system driver, logging 'Loading system driver' (`Source/Core/VideoBackends/Vulkan/VulkanLoader.cpp`, log category HOST_GPU). Refines D19.10: a failed custom driver falls back to the system driver, seen only in the log. | [doc] | [expert/01](../expert/01-stack-on-the-fold7.md), section 6 |

## Logic

| ID | From | Therefore |
|---|---|---|
| L19.21 | D19.59, D19.14, L19.4 | NFL Street's driver A/B in Dolphin (S19.3) changes six Dolphin code paths besides the driver: depth format, depth range, primitive restart, staging memory, readback copies and the colour work-around. A picture or speed difference between the arms is not evidence about either driver until those are ruled out. Refines L19.4: all six work-arounds the Turnip arm drops. |

## Conclusions

| ID | From | Conclusion | Status |
|---|---|---|---|

## Settings: what can be changed without building anything

| ID | Setting | Where | Effect | State | From |
|---|---|---|---|---|---|

## Builds: what could be made, and what would prove it

| ID | Build | Rests on | Proof | Status |
|---|---|---|---|---|

## Open items: the data still missing

| ID | The missing data | How to get it | Needs | We expect | It decides |
|---|---|---|---|---|---|
| O19.8 | Which Vulkan version each Turnip the owner might load in Dolphin reports. | Dolphin's log line 'Using Vulkan 1.{}, supported: …' and the driver block, per driver. | phone | Vulkan 1.4 from every current Turnip for this chip: Turnip reports 1.4 on generation 7 and later (D14.3), and the Banners-AIO zip's meta.json says 1.4.368 (D19.54); so Dolphin reads the driver ID and classes it as Turnip [inferred]. | D19.58 |

## Where the detail is

| ID | Topic | Read | What is there |
|---|---|---|---|
