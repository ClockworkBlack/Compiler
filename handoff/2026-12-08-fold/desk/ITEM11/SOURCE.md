<!-- banana/SOURCE.md: a template. The build workflow fills in each @NAME@ and writes the result beside the APK as SOURCE.md. -->
# Banana Native F7: where this APK's source is

`@APK@` is Banana Native F7, a modified build of Banana Native, conveyed under the GNU General Public License, version 3 or any later version (`COPYING`). <!-- archive -->
Its Corresponding Source is in `source/`, next to this file with the notices (`NOTICE.md`, `LICENSES/`), and travels with every copy of this hand-over: the hand-over ref `refs/builds/banana-f7` and the run's `banana-native-f7-apk` artifact.
<!-- /archive -->
<!-- pointer -->
Its Corresponding Source is in two places, and these directions say where; they travel with every copy of this hand-over (the hand-over ref `refs/builds/banana-f7` and the run's `banana-native-f7-apk` artifact), next to the notices (`NOTICE.md`, `LICENSES/`). **Our part**, every change on top of upstream's release (the upstream commits we picked and our patches) and the recipe, is in `source/`, next to this file. **Upstream's part** is Banana Native's public release `@BASE_TAG@` (commit `@BASE_COMMIT@`) at `@BANANA_REPO@`; it is not copied here, to keep each build small. If that release ever stops being available, ask the repository's owner (an issue on `@REPO@`): the build can make a full archive of this exact tree again (Run workflow with `source_archive`; the same commit gives the same archive).
<!-- /pointer -->

## What it was built from

- **Upstream:** Banana Native `@BASE_TAG@`, commit `@BASE_COMMIT@`, from `@BANANA_REPO@`.
- **Our changes, applied in this order:** the upstream commits in `banana/picks.tsv`, then the patches in `banana/patches/`. The tree after them is commit `@HEAD@` of the build's checkout; the commits, one a line:

```
@APPLIED@
```

- **The recipe:** `banana/` (`pins.env`, `picks.tsv`, `patches/`, `scripts/`) and `.github/workflows/banana-native-f7.yml` of `@REPO@` at commit `@SHA@`, built by run @RUN_URL@.
- **The packer stage** (`libpython3.14.so`, `libnxpack.so`, `libzbicdec.so`, `libcra.so`, `libdmsh_xlate.so`, `libSPIRV-Tools-shared.so` and the Python home) was not compiled by this build: `banana/scripts/stage_from_apk.py` copied it byte for byte from the official `@BASE_TAG@` APK (`@OFFICIAL_APK_URL@`, SHA-256 `@OFFICIAL_APK_SHA256@`), as upstream's `android/ondevice/build.sh` runs only on a Mac. Its sources are in the tree at the paths `build.sh` builds from (`android/ondevice/`, `dm/gfx/tools/dmsh_xlate*`, `dm/third_party/ryujinx/`, `dm/third_party/zstd-zbic/`, `dm/gfx/tools/cra_unscramble.c`), which the build refuses to change; the third-party downloads it fetches (CPython, Capstone and python-lz4, pinned by version and SHA-256; SPIRV-Tools, cloned at its Vulkan SDK tag) are not in `source/`. Nothing here shows that the official stage was built from `@BASE_COMMIT@`.

## The archives

| File | What it holds | SHA-256 |
|---|---|---|
@SOURCE_TABLE@

<!-- pointer -->
- `banana-native-f7-changes.tar.gz` holds `changes/`, one `git format-patch` file a commit from `@BASE_COMMIT@` to `@HEAD@`, in order. Applied to `@BASE_TAG@` with `git am`, they give the tree as built, git tree `@TREE@` (`git rev-parse HEAD^{tree}` prints it).
<!-- /pointer -->
<!-- archive -->
- `banana-native-f7-changes.tar.gz` holds the same commits as `git format-patch` files.
- `banana-native-f7-src.tar.xz` is `git archive` of commit `@HEAD@` (git tree `@TREE@`): every file the APK was compiled from, Banana Native's own licence files among them (`LICENSE`, `android/NOTICE.md`, `dm/gfx/vk_android/lsfg/`, `dm/third_party/*/`).
<!-- /archive -->
- `banana-f7-recipe.tar.gz` is `git archive` of `banana/` and the workflow at `@SHA@`.
<!-- archive -->
- A name ending in `.part00`, `.part01`, ... is one archive split into 45 MiB pieces (a file in a git commit must stay under GitHub's 100 MB limit). Join them first: `cat banana-native-f7-src.tar.xz.part* > banana-native-f7-src.tar.xz`, then check it with `sha256sum -c SHA256SUMS`.
<!-- /archive -->

## To build it again

<!-- archive -->Unpack the archives in one folder (they unpack as `bn/` and `compiler/`), and follow<!-- /archive --><!-- pointer -->Fetch `@BASE_TAG@` from `@BANANA_REPO@` into `bn/`, apply `changes/*.patch` with `git am`, unpack the recipe beside it (`compiler/`) and any extra files into `bn/`, and follow<!-- /pointer --> the workflow's steps from "Stage from the official APK" on: the same NDK (`pins.env`, `NDK_VERSION`), the stage from the same official APK, and `./gradlew apk` with the switches the workflow passes. The APK will differ from this one in its signature, unless it is signed with the same key, may differ in build timestamps, and differs in its build tag, as an archive has no `.git`.
