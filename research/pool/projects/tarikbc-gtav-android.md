# tarikbc/gtav-android

<!-- Written by kit/pool (python -m sourcepool). Edits here are overwritten; change research/pool/registry/ instead. -->

[doc] GitHub · https://github.com/tarikbc/gtav-android · checked monthly · followed because the research cites it 7 times

## Releases

- [**v0.2.1**](https://github.com/tarikbc/gtav-android/releases/tag/v0.2.1) “v0.2.1: Social Club renders in software” · 11 Oct 2026 · 5 files
  - Fourth libcef patch: Social Club's CEF renders in software (disable-gpu renamed to the always-passed disable-pinch). No more GPU helper crash loop at launcher start (the blank sign-in page in about half the starts), no X-server stalls from it, and the overlay no longer competes with the game for …
- [**v0.2.0**](https://github.com/tarikbc/gtav-android/releases/tag/v0.2.0) “v0.2.0: GPU top clock, core pin, Social Club parking” · 10 Oct 2026 · 5 files
  - GTA V on the AYN Thor: the built-in benchmark's pass 4 goes from 42 to 52 FPS (57 with FEX\_TSOENABLED=0). · EpicGamesLauncher.exe keeps GTA5.exe on the fast cores (GTA\_PIN\_MASK, default f8, 0 = off) and parks the Rockstar launcher and the Social Club helpers on the slow cores at below-normal …
- [**v0.1.0**](https://github.com/tarikbc/gtav-android/releases/tag/v0.1.0) “v0.1.0: GTA V (Epic) story mode on GameNative” · 10 Oct 2026 · 4 files
  - GTA V Legacy from the Epic Games Store plays in story mode on the AYN Thor with GameNative 1.3.0. Download: EpicGamesLauncher.exe, put it in Download/gtav-android and set the container's Executable Path to D:\\gtav-android\\EpicGamesLauncher.exe. Setup steps: README. What it does at each start: · …

## Code the research quotes

The latest commit that touched each file on its branch.

- [`README.md` on main](https://github.com/tarikbc/gtav-android/blob/main/README.md): 26 Nov 2026 “Docs: name proton-11.0-1-arm64ec-1 and where to get it” · quoted in research/fps/notes/verification/gtav-translation-stack.verify.md
- [`docs/guides/TESTING.md` on main](https://github.com/tarikbc/gtav-android/blob/main/docs/guides/TESTING.md): 11 Oct 2026 “Docs: Full HD measured (pass 4 50.1 FPS at 1920x1080 against 55.4 at 720p)” · quoted in research/fps/04-gta-v-in-gamenative.md, research/fps/05-frame-pacing-frame-generation-upscaling.md, research/fps/07-proving-a-30-fps-floor.md, research/fps/08-claims-ledger.md, research/fps/notes/gtav-measurements.md, research/fps/notes/verification/gtav-measurements.verify.md, research/fps/notes/verification/gtav-settings.verify.md
- [`docs/how-it-works/PERFORMANCE.md` on main](https://github.com/tarikbc/gtav-android/blob/main/docs/how-it-works/PERFORMANCE.md): 13 Oct 2026 “Docs: one benchmark run after the Thor's new thermal paste” · quoted in research/fps/04-gta-v-in-gamenative.md, research/fps/05-frame-pacing-frame-generation-upscaling.md, research/fps/06-memory-and-platform-stability.md, research/fps/07-proving-a-30-fps-floor.md, research/fps/08-claims-ledger.md, research/fps/notes/cross-memory-stability.md, research/fps/notes/gtav-measurements.md, research/fps/notes/gtav-settings.md, research/fps/notes/gtav-translation-stack.md, research/fps/notes/verification/gtav-measurements.verify.md, research/fps/notes/verification/gtav-settings.verify.md, research/fps/notes/verification/gtav-translation-stack.verify.md
