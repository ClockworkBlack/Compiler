# Link 16, continued: GameNative, the app: builds, defaults, uploads and the F7 patches

The rest of [link 16](16-gamenative-app.md), whose own file reached its budget on 8 December 2026. Its lines belong to link 16 and number on from that file's (`python3 kit/f7.py chain next 16`); the two files are one link, read in order. `f7 chain link 16` shows both.

## Data

| ID | Fact | Label | Source |
|---|---|---|---|
| D16.51 | GameNative-F7-c0115b2 (run 47146998748, 3 Dec): patches 0001–0004 and 0006 on c1dc119, not 0005, as app.gamenative.f7, target SDK 36, 168 MB, on refs/builds/gamenative-f7 in two parts; the install check beside the official app passed; signed only with CI's debug key; not run on the phone. Patch 0006 holds a partial wake lock (the CPU only) while a store's download transfers, as the app declared no WAKE_LOCK and downloads crawled with the screen off: checked every 30 s, each hold expiring after 10 minutes, let go after 20 minutes without progress | [doc] | [GameNative patches](../kit/gamenative/README.md), "Build"; the same, "Downloads in the background: patch 0006"; [patch 0006](../kit/gamenative/patches/0006-Keep-the-CPU-awake-while-a-download-transfers.patch) |

## Builds: what could be made, and what would prove it

| ID | Build | Rests on | Proof | Status |
|---|---|---|---|---|
| B16.12 | GameNative-F7-c0115b2: 0001–0004 and 0006 on c1dc119 (3 Dec), without 0005 | D16.51, D16.38 | Signed and installed, a long download (Enhanced, about 105 GB) keeps its speed with the screen off, and the wake lock is let go when it ends | built: signed only with CI's debug key; not run. Route B needs 0005 as well (B16.3) |

## Where the detail is

| ID | Topic | Read | What is there |
|---|---|---|---|
| M16.1 | Which GameNative, and how to get each build | [GameNative 01](../research/gamenative/01-builds-and-versions.md), "The answer first" | Releases, flavours, what 1.4.2 adds, installing over, the F7 builds, click paths. |
| M16.2 | Every default on a Fold 7 | [GameNative 02](../research/gamenative/02-what-gamenative-sets-on-a-fold-7.md), section 2 | The defaults table with each value's place in the code; the GPU name rules in section 1. |
| M16.3 | What GameNative sends | [GameNative 06](../research/gamenative/06-privacy-and-uploads.md), "The answer first" | The uploads and their switches, the session report's fields, and the run file's in section 6. |
| M16.4 | The action plan | [GameNative 08](../research/gamenative/08-action-plan.md), "The answer first" | Privacy switches, the run file, the F7 app on 1.4.2, moving the official app, one experiment per cool start. |
| M16.5 | Tags, pull requests and checks | [sources.md](../research/gamenative/sources.md), "GameNative pull requests cited" | Every tag and pull request cited, with commits; what was run. |
| M16.6 | The F7 patches and their APKs | [kit/gamenative README](../kit/gamenative/README.md), "Build" | The patch table, checks, build, hand-over, signing, side-by-side install. |
| M16.7 | Valve's full client and patch 0005 | [FULL-STEAM.md](../kit/gamenative/FULL-STEAM.md), "B. The build: GameNative patch 0005" | Routes A, B and C, the storage catch and the one-time start. |
| M16.8 | The F7 build workflow | [gamenative-f7.yml](../.github/workflows/gamenative-f7.yml) | Its inputs, the modern-flavour build, the empty analytics keys and the comment on games side by side. |
| M16.9 | How GameNative picks and loads a driver | [Adreno 830 report](../research/adreno-830/README.md), section 3.4 | Defaults by GPU name, the driver lists, the fallback and the variables GameNative adds. |
| M16.10 | Test 6 | [Adreno 830 report](../research/adreno-830/README.md), section 9.2 | The first-start grep for an F7 APK and what each line means. |
| M16.11 | 1.4.2, #2520 and FEX builds | [Wine and Proton 02](../research/13-wine-proton/02-open-questions-answered.md), section 18 | The prerelease's changes and its page as of 2 Dec (since then D16.46, D16.49); #2520 in section 4; GameNative's FEX builds in section 2. |
| M16.12 | The sandbox GameNative relies on | [firmware 02](../research/13-fold7-firmware-and-android/02-android-architecture.md), section 2.8 | The GPU node open to apps, the domain by target SDK, and W^X. |
| M16.13 | Turnip watch list | [Turnip 07](../research/turnip-adreno830/07-watch-list.md), "Dated" | GameNative's next stable release and the WRAPPER_ADRENO_8ELITE check. |
| M16.14 | GameNative's DXVK packages | [DXVK 20](../research/upstream-dxvk/20-dxvk-on-the-fold-7.md), section 1 | GameNative's DXVK list; the hub's ARM64EC builds in section 8. |
