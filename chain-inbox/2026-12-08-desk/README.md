# Desk work of 8 December, staged

Lines from resume 26's desk children (ITEM11, GNLIC: `handoff/2026-12-08-fold/desk/`) that were written as decisions but not staged, staged by resume 27 on 8 Dec 2026, with one fact that session found while checking them.

| Slice | Holds |
|---|---|
| [desk-licence](desk-licence.md) | The F7 apps' licence and source archives (LED1–LED4, LEL1) |

## GameNative's notices at c1dc119, read 8 Dec

Read in GameNative `c1dc119eeb41a19a6a1616431e0855e0124d9482`, `THIRD_PARTY_NOTICES`, section "Launcher Compatibility Helpers (Source Withheld)" (lines 260–328), on 8 Dec 2026, in a blobless checkout of that commit. The lines LED4 rests on, quoted:

- Components: `steamhost-*.tzst` ("`steam.exe` (32-bit) and `steamhost64.exe`, the headless host for Valve's Windows Steam client"), `eahost-*.tzst` ("the EA launcher stand-in"), `rgschost-*.tzst` ("`Launcher.exe` (built as `rgscstub.exe`), `scpatch.dll`, `bink2w64.dll`, `SocialClubVulkanLayer.dll`, `SocialClubD3D12Renderer.dll`, the Rockstar Games Launcher stand-in and its in-game adapter"), `ubihost-*.tzst` (the Ubisoft Connect launcher stand-in).
- "Binary location: not in this repository and not in the APK. They are downloaded from `https://downloads.gamenative.app/` only when the user turns on the headless "Launch Steam Client" option or launches an EA, Rockstar or Ubisoft title".
- "Source location in repo: intentionally absent (maintained in separate private repositories, not committed here)".
- "License of the binaries as distributed: Proprietary — all rights reserved by the GameNative maintainers."
- "Each binary also refuses to run outside the `app.gamenative` package."
- "GameNative is complete without these helpers. They are not needed for the normal, light or ultra-light Steam client modes".

The same file's other closed parts (`libredirect.so`, the Steam Client Bootstrap Shim, the KGSL Allocation Shim, Samsung's Performance SDK at lines 577–583) are LED2's.
