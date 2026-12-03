# GameNative proton-wine

<!-- Written by kit/pool (python -m sourcepool). Edits here are overwritten; change research/pool/registry/ instead. -->

[doc] GitHub · https://github.com/GameNative/proton-wine · checked daily · followed because in the registry

**Why it matters:** F7 Wine is patched onto proton-11.0-2-20261120: check whether a new tag already contains patch 0001 (the lowercase drive letter), 0003, 0006, 0008, 0009 or 0010, then rebase kit/wine/patches and rebuild (STATE open item 6, the lean build).

**On a new release (kit/watch):** builds marked 'testing purposes only' stay A/B arms; re-run the sync and fast-yield tests

**What the research learned:**
- The Wine SSBS fix is already in (PR #89, re-enabled by #123 on 8 Nov 2026); no backport needed (report 11).

Not read yet: it is read on the next run that has time for it.

**Pull requests and issues it will follow:** #102, #119, #121, #122, #142, #143
