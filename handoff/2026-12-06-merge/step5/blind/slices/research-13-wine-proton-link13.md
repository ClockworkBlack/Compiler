# research/13-wine-proton, link 13: Wine, Proton, FEX, Box64 and graphics-layer versions to December 2026

> A frozen copy of the rows below, taken on 6 Dec 2026 so that folds running at the same time do not move them. The slice's meta block and notes are in `chain-inbox/2026-12-04-queue/research-13-wine-proton-link13.md`.

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| XLD4 | Wine development releases: 11.21 (30 Oct 2026) better WoW64 OpenGL performance [report]; 11.22 (13 Nov) AVX in x86 emulation on ARM64 for 64-bit code, address-space randomisation, Unicode CLDR 49; 11.23 (27 Nov) AVX in 32-bit emulation on ARM64, vkd3d 2.2, ARM64 macOS, and "ntdll: Skip missing page protection tables in get_vprot_range_size". The AVX work is Wine-side plumbing (register state in thread contexts, exception handling for ARM64EC/WoW64 emulators), not translation, which FEX already does. | [doc] | report | [research/13-wine-proton/01](../../../../../research/13-wine-proton/01-deep-research-report.md), section 1 | link 13; adds contents to D13.46 and D13.47; none is in Proton 11 [inferred] |
