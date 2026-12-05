# ---------- slice 08 logic and open items ----------
fold("WRL1", 12, "L", {"from": "WRD3, WRD4, D12.115, D12.60",
     "therefore": "V30's base (Mesa main of 25 Apr 2026) predates `9a247643ebd` (13 May 2026), and DXVK, 2.4.1 included, enables `customBorderColorWithoutFormat` when offered, so under DXVK on V30 sampled D24S8 depth images likely run without UBWC, a cost V38 and later do not pay; whether GTA V pays it depends on the depth format it uses (WRO1) [inferred]."},
     "follows from WRD3 (DXVK 736e80be and 2.4.1 enable the feature), WRD4 (9a247643ebd, 13 May), D12.115 (the DXVK drirc entries; held twin WRD15) and D12.60 (V30's base). Staged text kept; 'DXVK, 2.4.1 included' added from WRD3's 2.4.1 check.")
held("WRL2", "L15.5", "the same conclusion: the phone's DirectX 12 probe created tiled resources under Turnip, so its KGSL virtual-BO probe passed (L15.5 rests on D8.27 and D15.14, has_sparse from kgsl_is_virtual_bo_supported()).")
fold("WRL3", 15, "L", {"from": "D12.117, D12.118",
     "therefore": "In Mesa main from 10 Jun 2026 (`652864e385f`), Turnip's vkd3d texel-buffer and SSBO range emulation is gated off on every A8XX, so the drirc entries that turn it on (UE5 and named games) are inert on the A830 and GTA V Enhanced on VKD3D-Proton neither needs nor gets them; builds older than 10 Jun 2026, V30 among them, have neither the raised A8XX ranges nor the emulation option (`9b32234726`, same day) [inferred]."},
     "follows from D12.117 and D12.118 (phase 1; held twin WRD12). Qualified from the staged text: true at the pin; git log 652864e385f and 9b32234726 both committed 2026-06-10, after V30's base (25 Apr).")
fold("WRL4", 12, "L", {"from": "D12.83, WRD18",
     "therefore": "Community Turnip builds are most likely release builds, so ir3's IR validation (D12.83) does not run in them; an ir3 miscompile on the phone shows only as wrong output, a fault or a hang, and is chased with a debug build or by comparing drivers [inferred]."},
     "follows from D12.83 (held twin WRD21) and WRD18. Rewritten from the staged text: WMD3 (NIR debugging, another list's line) dropped, D12.83 already holds NIR_DEBUG compiled out; 'are release builds' softened to 'most likely', as no recipe's build type is read here (WTD13 says so).")
fold("WRO1", 12, "O", {
     "the missing data": "Which depth-stencil format GTA V's renderer gets through DXVK and VKD3D-Proton (D24S8, D32S8 or depth-only), and whether those images are sampled, which decides whether WRL1 costs V30 anything.",
     "how to get it": "One launch to the first scene with `TU_DEBUG` plus `layout` on V30 (WRD16), reading the layout dump for D24S8 images without UBWC; or the same scene's GPU time on V30 and V38 under f7 bench.",
     "needs": "game running, cool start",
     "we expect": "No basis to expect a format: which depth format GTA V asks for, and which DXVK and VKD3D-Proton map it to on Turnip, is unread [inferred].",
     "it decides": "Whether WRL1 is a reason to prefer V38 over V30 for GTA V (C12.3)"},
     "from WRL1, WRD16, C12.3. 'We expect' added (the staged table had no column).")
