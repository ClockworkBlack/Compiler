# ---------- slice 10 logic and open items ----------
fold("WTL1", 12, "L", {"from": "D12.150, D12.102, WTD22, WTD29, WTD7, D12.152, D12.42, D10.28",
     "therefore": "On the phone, a Turnip fault in GameNative leaves almost nothing behind: GameNative sets TU_DEBUG (so the property never applies), a release build passes the Vulkan error text only to an app's messenger, not logcat, and KGSL has no crash dump and no counters. To learn anything from a GTA V hang on Turnip, the container needs `MESA_VK_ABORT_ON_DEVICE_LOSS=1` (a tombstone) and `TU_DEBUG=startup` plus the flag under test, set before the game starts [inferred]."},
     "follows from D12.150 (held twin WTD12), D12.102 (held twin WTD19), WTD22, WTD29, WTD7, D12.152 (KGSL counters off), D12.42 and D10.28. Staged text kept; its From re-grounded on the chain lines its held twins became.")
held("WTL2", "L12.37", "the same step: TU_DEBUG_FILE cannot vary nolrz under GameNative's gen8 names, as TU_DEBUG already holds it, so the LRZ test needs a driver without forced nolrz (L12.37, phase 1, from D12.154, D12.174 and O12.5).")
fold("WTL3", 12, "L", {"from": "D12.105, L12.14, C12.7",
     "therefore": "V30 and the later Turnips differ in one more way that matters little: V30 (Mesa main of 25 Apr 2026) most likely still parses `noconform`, while builds of Mesa main from 23 Sep 2026 drop it silently; GameNative's TU_DEBUG line works on both [inferred]."},
     "follows from D12.105 (held twin WTD20: 82b868960e0 landed 23 Sep 2026), L12.14 and C12.7. 'V30 still parses' made 'most likely still parses' (by base date; V30's flag table not read here); 'valid' made 'works', as parse_debug_string() drops unknown names silently (WTD15).")
fold("WTO1", 12, "O", {
     "the missing data": "The phone's chip id, UBWC version and ray-tracing fuse as Turnip reads them.",
     "how to get it": "Under V30, read `deviceID` (Turnip reports the chip id there) and whether `VK_KHR_ray_query` is offered (Turnip offers it on the A830 only with the fuse on) in a vulkaninfo run or the probe's Vulkan dump. Turnip at Mesa's pin logs neither the chip id nor the UBWC version under `TU_DEBUG=startup`, and it maps UBWC 4, 5 and 6 alike, so the version needs a KGSL property read outside Turnip.",
     "needs": "phone, adb, no game running",
     "we expect": "Chip id 0x44050001, as L11.26 reads this phone as revision 2; UBWC 5, as D12.41 gives the A830; the fuse on, as D12.73 reads the probe's GPU name [inferred].",
     "it decides": "D12.52's open KGSL and UBWC versions and D11.46's chip revision"},
     "from L11.26, D12.41, D12.73, D12.52, D11.46. Corrected how: at the pin TU_DEBUG=startup prints only 'Created an instance' and 'Found compatible device' (mesa_logi, tu_device.cc 2040, tu_knl.cc 390, 513), no chip id or UBWC version (tu_knl_kgsl.cc 2240-2260 logs only an unknown version), and MESA_LOG_LEVEL=debug brings nothing from a release build (WTD18); deviceID = chip_id (tu_device.cc 1337); ray query gated on has_raytracing from KGSL_PROP_IS_RAYTRACING_ENABLED (tu_device.cc 219-284, tu_knl_kgsl.cc 2183). 'We expect' added.")
fold("WTO2", 12, "O", {
     "the missing data": "Whether a GameNative game process can write `FD_RD_DUMP_PATH` and `MESA_GPU_TRACEFILE` under a path the owner can pull.",
     "how to get it": "Set both to the Linux path of a folder in the container's drive (C:) in GameNative's storage, as Mesa reads them natively and a Windows path means nothing to it; run the probe and look for the files.",
     "needs": "phone, no game running",
     "we expect": "Writable: the container's drive lies in GameNative's own storage, which the game process owns; whether the owner can then pull the files without root is the open half [inferred].",
     "it decides": "Whether WTD28 and WTD30 are usable routes on this phone"},
     "from WTD28, WTD30. 'We expect' added (the staged table had no column); the how corrected to a Linux path, as Mesa reads the variables natively, not through Wine.")
