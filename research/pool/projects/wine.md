# Wine

<!-- Written by kit/pool (python -m sourcepool). Edits here are overwritten; change research/pool/registry/ instead. -->

[doc] GitHub · https://github.com/wine-mirror/wine · checked weekly · followed because in the registry

**Why it matters:** Patch 0001 (the lowercase drive letter) is a real Wine bug not yet sent upstream (STATE open item 4). Watch for the same fix landing.

**What the research learned:**
- Read through WineHQ's official GitHub mirror (tags and the master branch): gitlab.winehq.org refuses automated reading (settings.yaml refused_hosts). Merge requests live only on gitlab.winehq.org.

**Official mirror of:** https://gitlab.winehq.org/wine/wine (its home, where merge requests and issues live; citations there count for this project)

**The research is built on:** wine-11.23. Nothing newer has been released.

## Tags (newest first)

- [wine-12.0-rc3](https://github.com/wine-mirror/wine/releases/tag/wine-12.0-rc3) · 18 Dec 2026
- [wine-12.0-rc2](https://github.com/wine-mirror/wine/releases/tag/wine-12.0-rc2) · 11 Dec 2026
- [wine-12.0-rc1](https://github.com/wine-mirror/wine/releases/tag/wine-12.0-rc1) · 4 Dec 2026
- [wine-11.23](https://github.com/wine-mirror/wine/releases/tag/wine-11.23) · 27 Nov 2026
- [wine-11.22](https://github.com/wine-mirror/wine/releases/tag/wine-11.22)
- [wine-11.21](https://github.com/wine-mirror/wine/releases/tag/wine-11.21)
- [wine-11.20](https://github.com/wine-mirror/wine/releases/tag/wine-11.20)
- [wine-11.19](https://github.com/wine-mirror/wine/releases/tag/wine-11.19)
- [wine-11.18](https://github.com/wine-mirror/wine/releases/tag/wine-11.18)
- [wine-11.17](https://github.com/wine-mirror/wine/releases/tag/wine-11.17)

## Code the research quotes

The latest commit that touched each file on its branch.

- [`dlls/ntdll/unix/env.c` on master](https://github.com/wine-mirror/wine/blob/master/dlls/ntdll/unix/env.c): 6 Nov 2026 “ntdll: Load the process mitigation options.” · quoted in research/adreno-830/notes/verification/translation-layers.verify.md
