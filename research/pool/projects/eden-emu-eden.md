# eden-emu/eden

<!-- Written by kit/pool (python -m sourcepool). Edits here are overwritten; change research/pool/registry/ instead. -->

[doc] Forgejo · https://git.eden-emu.dev/eden-emu/eden · checked monthly · followed because the research cites it 7 times

## Releases

- [**v0.2.1**](https://git.eden-emu.dev/eden-emu/eden/releases/tag/v0.2.1) “Eden v0.2.1” · 1 Jun 2026 · 30 files
  - Changelog This is a hotfix release for 0.2.0, addressing some crashes and bugs that occurred in certain situations. CPU and graphics performance will remain largely the same. This release does not use SDL3, and remains on SDL2. Universal · The Windows auto updater now accounts for the current build …
- [**v0.2.0**](https://git.eden-emu.dev/eden-emu/eden/releases/tag/v0.2.0) “Eden v0.2.0” · 13 May 2026 · 30 files
  - Changelog This is the first anniversary of Eden's inception, on May 10, 2025. It has been quite a hectic journey thus far, from drama, to server nukes, to DMCAs, to sysadmin nightmares, to exotic hardware/OS ports, to constant threats from all angles. Yet still, we survive, with countless …
- [**v0.2.0-rc2**](https://git.eden-emu.dev/eden-emu/eden/releases/tag/v0.2.0-rc2) “Eden v0.2.0-rc2” · 16 Mar 2026 · 30 files
  - Changelog This release contains a myriad of performance improvements and graphical fixes, alongside general UI and UX improvements, internal improvements, and much more. There are a ton of changes--far too many to go over here--so as always, go through the full changelog yourself for more details. …
- [**v0.2.0-rc1**](https://git.eden-emu.dev/eden-emu/eden/releases/tag/v0.2.0-rc1) “Eden v0.2.0-rc1” · 15 Feb 2026 · 30 files
  - Changelog This release contains several new features and UX improvements, notably: · Updates and DLC without installing to NAND · A grid and icon-only view for desktop · Direct mod import from a folder or zip file · Turbo and Slow mode toggles And, of course, your usual dose of performance …
- [**v0.1.1**](https://git.eden-emu.dev/eden-emu/eden/releases/tag/v0.1.1) “Eden v0.1.1” · 30 Jan 2026 · 30 files
  - Changelog This is a hotfix release that addresses several UI and platform-specific bugs present in the 0.1.0 release, alongside some bonus fixes and UX improvements. · Fixed several bugs with the profile manager, such as images not being able to be set, UUIDs not matching folder names, only being …
- [**v0.1.0**](https://git.eden-emu.dev/eden-emu/eden/releases/tag/v0.1.0) “Eden v0.1.0” · 27 Jan 2026 · 30 files
  - Changelog This is the stable release for v0.1.0. This release contains some UI improvements, regression fixes, and more of the usual performance and graphical improvements. As always, this list is not comprehensive, and we encourage you to read the full changelog. If you face any spurious visual …
- [**v0.0.4**](https://git.eden-emu.dev/eden-emu/eden/releases/tag/v0.0.4) “Eden v0.0.4” · 21 Dec 2025 · 30 files
  - Changelog This release contains many low-level and build system improvements, alongside game fixes and expanded platform support for macOS and Android/x86\_64. Additionally, the experimental Overlay Applet has been added, which can be accessed via "Enable Overlay Applet" and holding the home button …
- [**v0.0.4-rc3**](https://git.eden-emu.dev/eden-emu/eden/releases/tag/v0.0.4-rc3) “Eden v0.0.4-rc3” · 22 Nov 2025 · 30 files
  - Changelog This release has been focused on fixing overall regressions found since 0.0.3, in tandem to prepare for a full 0.0.4. We hope to offer users a more stable experience with this new release candidate. As always, clear your shader caches as the vulkan pipeline parameters continues to change. …
- [**v0.0.4-rc2**](https://git.eden-emu.dev/eden-emu/eden/releases/tag/v0.0.4-rc2) “Eden v0.0.4-rc2” · 12 Nov 2025 · 30 files
  - Changelog Critical A bug fix in v0.0.4-rc2 for Linux users that prevented any game from launching has been fixed. The issue was related to vtable handling being improperly typecasted from a pointer-to-pointer to a pointer. Also you can now play CTGPDX and stuff since ASLR is also now implemented …
- [**v0.0.4-rc1**](https://git.eden-emu.dev/eden-emu/eden/releases/tag/v0.0.4-rc1) “Eden v0.0.4-rc1” · 12 Nov 2025 · 30 files
  - Changelog Critical A bug fix in v0.0.4-rc1 related to improper handling of profiles may result in you losing save data if you're not careful. Read the following very carefully: If your NAND directory is configured to be anywhere other than the default, there is a good chance you will receive a …

## Pull requests and issues the research follows

- [#4587](https://git.eden-emu.dev/eden-emu/eden/pulls/4587) pull request: **open** 18 Nov 2026 · “\[shader\_recompiler, vulkan\] Back oversized compute shared memory with a storage buffer” · cited in research/objects/sources.md
- [#4736](https://git.eden-emu.dev/eden-emu/eden/pulls/4736) pull request: **open** 4 Dec 2026 · “\[video\_core\] preserve occlusion query publication order” · cited in research/objects/sources.md
- [#4759](https://git.eden-emu.dev/eden-emu/eden/pulls/4759) pull request: **open** 30 Nov 2026 · “\[video\_core\] Fence counter reports left over at the end of a command list” · cited in research/objects/sources.md
- [#4807](https://git.eden-emu.dev/eden-emu/eden/pulls/4807) pull request: **open** 3 Dec 2026 · “\[texture\_cache\] async ASTC-decode writes to an image already removed” · cited in research/objects/sources.md

## Code the research quotes

The latest commit that touched each file on its branch.

- [`docs/user/Architectures.md` on master](https://git.eden-emu.dev/eden-emu/eden/src/branch/master/docs/user/Architectures.md): 12 Nov 2026 “\[docs\]: intel macs are not supported (#4691)” · quoted in research/12-fold7-heat-fix/evidence/W8-what-the-emulation-community-does-about-heat.md, research/12-fold7-heat-fix/sources.md
- [`docs/user/Graphics.md` on master](https://git.eden-emu.dev/eden-emu/eden/src/branch/master/docs/user/Graphics.md): 13 Nov 2026 “\[docs\] miscellaneous typo fixes (#4681)” · quoted in research/adreno-830/notes/emulator-ecosystem.md
- [`src/common/settings.h` on master](https://git.eden-emu.dev/eden-emu/eden/src/branch/master/src/common/settings.h): 16 Nov 2026 “\[network\] Remove old multiplayer JWT/auth/token code and fix a few bugs (#4731)” · quoted in research/12-fold7-heat-fix/evidence/W8-what-the-emulation-community-does-about-heat.md, research/12-fold7-heat-fix/sources.md
