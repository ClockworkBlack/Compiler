# MastaG/linux-cachyos-bc250

<!-- Written by kit/pool (python -m sourcepool). Edits here are overwritten; change research/pool/registry/ instead. -->

[doc] GitHub · https://github.com/MastaG/linux-cachyos-bc250 · checked monthly · followed because the research cites it 1 time

## Releases

- [**rocm-pytorch**](https://github.com/MastaG/linux-cachyos-bc250/releases/tag/rocm-pytorch) “ROCm and PyTorch wheels for the BC-250” · 14 Nov 2026 · 19 files
  - Wheels for the bc250-pytorch package (ROCm + PyTorch built for gfx1013 by rocm/build-rocm.sh). Assets are prefixed with their build id; packages/bc250-pytorch/PKGBUILD names the one it uses. Not meant to be installed by hand: sudo pacman -S bc250-pytorch.
- [**bc250-game-presets**](https://github.com/MastaG/linux-cachyos-bc250/releases/tag/bc250-game-presets) “BC-250 game presets” · 30 Oct 2026 · 1 file
  - Per-game OptiScaler settings for the BC-250 Proton packages, rebuilt every night. The launcher downloads game-presets.json.gz (at most once a day) and applies it to a fresh prefix; see packages/bc250-fsr4-common/README.md, "Game presets". · 744 games, 21 tested on a BC-250, 358 settings, 6 wiki …
- [**repo**](https://github.com/MastaG/linux-cachyos-bc250/releases/tag/repo) “BC-250 kernels — stable 7.3.7, RC 7.4.rc5, BORE 7.3.7” · 8 Sep 2026 · 30 files
  - BC-250 CachyOS kernels + Mesa + AI repository Kernels Stable: linux-cachyos-bc250 · Upstream source: linux-cachyos · Version: 7.3.7-2.471 · Patch set: linux-cachyos · The Cyan Skillfish DP-audio spread-spectrum fix is omitted: it has been upstream since Linux 7.2. · Now built on Linux 7.3.1 …
- [**bc250-fsr4-payload**](https://github.com/MastaG/linux-cachyos-bc250/releases/tag/bc250-fsr4-payload) “BC-250 FSR4 payload mirror” · 8 Sep 2026 · 30 files
  - Pinned, checksum-verified mirror of the third-party payload used by the BC-250 FSR4 Proton packages (proton-cachyos-native-bc250, protonge-latest-bc250). These are mirrors, not our work. They exist because the upstream sources are not durable: · OptiScaler nightlies are pruned — the nightly …
