# 08 · Roadmap (build or patch, within the decisions)

> Part of the [design-patterns study](README.md) in [report 13](../README.md). Read its status box first: where this file and [STATE.md](../../STATE.md) disagree, STATE.md wins. STATE.md's open items come first; these items follow them.

| # | Item | Build / patch | Where |
|---|---|---|---|
| 1 | Rebase onto the first Wick3dPhant0m tag; keep the F7 package ID | patch | banana/ |
| 2 | Source tarball + NOTICE in CI | build | banana/, CI |
| 3 | `f7.launch@1` reader in Banana Native F7 and GameNative F7 | patch | banana/, kit/gamenative/ |
| 4 | adb/Shizuku telemetry (`thermalservice`, `gfxinfo`, `SurfaceFlinger`) | build | kit/ |
| 5 | `cmd game list-modes` probe per engine on the F7 | test | kit/ |
| 6 | Cert-pinned, SHA-256-checked updater; v3.1 key lineage for F7 builds | build | kit/, signing |
| 7 | ES-DE custom_systems export from manifests | build | kit/ |
| 8 | Hokkaido-style `UPSTREAM.txt` for every patched engine | build | repo |
| 9 | Dolphin GameSettings INI writer (via adb) | build | kit/ |

*Repository notes:*

- Item 1 waits for the new team's first release, no earlier than about 12 December (STATE.md, open item 9).
- Item 4 is partly done: the kit already reads `thermalservice` and `SurfaceFlinger --latency` over wireless adb. What is new is `gfxinfo framestats` and Shizuku.
- Item 5 is partly done: `f7 doctor` already probes GameNative. It still has to run on a cool phone (STATE.md, open item 1), and the probe still has to cover the other engines. *Corrected 3 Dec 2026 ([STATE.md](../../STATE.md), "The phone"):* the doctor ran on 2 Dec (thermal status none, skin 37.8 °C), with no game-mode answer recorded; test 4 of the [Adreno 830 report](../../adreno-830/README.md), section 9.1, covers every engine by hand.
