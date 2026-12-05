# ---------- slice 09 logic and open items ----------
fold("WSL1", 12, "L", {"from": "WSD7, WSD8, WSD12, D12.24, L12.6, C12.6",
     "therefore": T("WSL1")},
     "follows from WSD7 (2 Dec), WSD8 and WSD12 (25 Nov), D12.24, L12.6 and C12.6. Staged text as is.",
     marks=[{"id": "C12.6", "how": "refined", "note": "a 24 Nov base lacks ir3's 25 Nov sync fixes and prefetch tuning and the 2 Dec jump-sync fix"}])
fold("WSL2", 12, "L", {"from": "WSD15, WSD16, WSD17, D15.16, C12.5",
     "therefore": "On V30, a shader whose wave size is left to ir3 runs 128-wide only if it is a small fragment or compute shader (at most 12 vec4 registers without much fp16 ALU, 48 with it), so most of a heavy game's shaders most likely run 64-wide; but a pipeline that requires full subgroups without a required size runs 128-wide whatever its size. V30's risk under C12.5 is therefore narrower than 'every shader' and concentrated in compute work that asks for full subgroups, while No Man's Sky shows the failure is real for a game that assumes 32/64 subgroups [inferred]."},
     "follows from WSD15, WSD16, WSD17 (corrected: the register rule applies only where the size is left open; full-subgroup pipelines without a size get 128), D15.16 and C12.5; assumes V30's ir3 and tu_shader keep upstream's rules of Jul 2025 (V30's base is later). The staged 'reach only small shaders' was too strong; corrected.",
     marks=[{"id": "C12.5", "how": "refined", "note": "on V30 the 128-wide risk is narrower: ir3 doubles only small shaders, plus full-subgroup pipelines"}])
fold("WSL3", 12, "L", {"from": "WSD31, D12.41, L12.14", "therefore": T("WSL3")},
     "follows from WSD31, D12.41 and L12.14. Staged text as is.")
fold("WSL4", 12, "L", {"from": "D12.83, WSD19, C12.7",
     "therefore": "A shader fault on a community Turnip most likely shows as a wrong picture, a hang or a closed app, not as a driver assertion: release builds compile ir3's validators out (D12.83), and a compute shader with a barrier that cannot get enough waves exits the process [inferred]."},
     "follows from D12.83 (held twin WSD5), WSD19 and C12.7. 'never' softened to 'most likely ... not', as a zip's build type is not read (WTD13).")
fold("WSO1", 12, "O", {
     "the missing data": "Which storage-buffer range V30 and the probed Turnips report (V30 most likely 128 MiB, current Mesa about 2 GiB), and whether VKD3D-Proton 3.1 or GTA V Enhanced needs more than 128 MiB.",
     "how to get it": "Read `maxStorageBufferRange` in the DirectX 12 probe's Vulkan dump or a vulkaninfo run under each driver (O12.1); read VKD3D-Proton's minimum in its source.",
     "needs": "phone, adb; a desk read",
     "we expect": "V30 reports 128 MiB, as its base predates `652864e385f` (10 Jun 2026, D12.117) and L12.29 reads it so; whether Enhanced needs more has no basis yet [inferred].",
     "it decides": "Whether V30's older limits are a fourth V30-versus-current difference for Enhanced (L12.4)"},
     "from D12.117, L12.29, O12.1, L12.4. 'We expect' added (the staged table had no column).")
fold("WSO2", 12, "O", {
     "the missing data": "Whether the Turnip zips named in link 12 (Banners-AIO, R3, DD-Turnip) carry ir3's 25 Nov and 2 Dec fixes.",
     "how to get it": "Read each release's Mesa base commit against `046f0aea54f` and `a4a7807c0c5` (git merge-base --is-ancestor in a Mesa clone).",
     "needs": "a desk read",
     "we expect": "By date, R3 (base 23 Nov) and a Banners-AIO of 24 Nov lack both, and builds of Mesa main from 2 Dec 2026, such as Banners-Turnip v27.0.0-20261202, have both; O12.16 asks the same for the 25 Nov fmadz fix [inferred].",
     "it decides": "The date in C12.6's import rule"},
     "from WSD7, WSD8, D12.29, D12.24, O12.16, C12.6. 'We expect' added.")
