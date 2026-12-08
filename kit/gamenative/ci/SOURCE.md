<!-- kit/gamenative/ci/SOURCE.md: a template. The GameNative F7 build workflow fills in each @NAME@ and writes the result beside the APK as SOURCE.md. -->
# GameNative F7: where this APK's source is

`@APK@` is GameNative F7, a modified build of GameNative, conveyed under the GNU General Public License, version 3 or (at your option) any later version: GameNative's `LICENSE`, copied here unchanged as `LICENSE` and as `COPYING` (SHA-256 `@LICENSE_SHA256@`), is the GPL version 3 with its notice filled in, "either version 3 of the License, or (at your option) any later version"; its README says "GPL 3.0". The kit's patches are changes to GameNative and are offered under the same terms. `THIRD_PARTY_NOTICES` is upstream's list of third-party parts, copied unchanged. <!-- archive -->
The Corresponding Source is in `source/`, next to this file, and travels with every copy of this hand-over: the hand-over ref `refs/builds/gamenative-f7` and the run's `gamenative-f7-apk` artifact.
<!-- /archive -->
<!-- pointer -->
The Corresponding Source is in two places, and these directions say where; they travel with every copy of this hand-over (the hand-over ref `refs/builds/gamenative-f7` and the run's `gamenative-f7-apk` artifact). **Our part** (the patches, the build's edits and the workflow that applies them) is in `source/gamenative-f7-recipe.tar.gz`, next to this file, and in `@REPO@` at commit `@SHA@`. **GameNative's part** (the tree the patches apply to, its submodules and its prebuilt parts) is upstream's public commit and the submodules' public commits, named below, which anyone can fetch; it is not copied here, to keep each build small. If those commits ever stop being available, ask the repository's owner (an issue on `@REPO@`): the build can make a full archive of this exact tree again (the workflow's `source_archive` switch; the same tree gives the same archive).
<!-- /pointer -->

## What it was built from

- **Upstream:** GameNative commit `@UPSTREAM_COMMIT@`, from `@UPSTREAM_REPO@`.
- **Our changes, applied in this order with `git am`:** the patches in `kit/gamenative/patches/`, one commit each:

```
@PATCHES@
```

- **Then, not committed, edited by the build:** @MODIFIED@
<!-- archive -->
- **The tree as built** is git tree `@TREE@`, which `source/gamenative-f7-src.tar.xz` holds (as commit `@SRC_COMMIT@`, with no parent and dated like the upstream commit, so the same tree gives the same archive with the same xz), except the legacy flavours, `app/src/legacy/` and `app/src/legacyXr/`: this build compiles the modern flavour only, and those folders hold GPU driver packages, which this repository does not carry. They are in upstream's commit. The submodules the build checked out are in the archive at their own commits; `app/src/main/cpp/extras/adrenotools` and `app/src/main/cpp/lsfg-vk-android` are not checked out by the build and are empty folders in it:
<!-- /archive -->
<!-- pointer -->
- **The tree as built** is git tree `@TREE@`: fetch the upstream commit, apply the patches above with `git am`, make the workflow's "Build settings" edits, then `git add -u` and `git write-tree` print this id when the tree is the same. The submodules the build checked out, each at its commit and from its repository (`app/src/main/cpp/extras/adrenotools` and `app/src/main/cpp/lsfg-vk-android` are not checked out by the build):
<!-- /pointer -->

```
@SUBMODULES@
```

- **The recipe:** `kit/gamenative/` and `.github/workflows/gamenative-f7.yml` of `@REPO@` at commit `@SHA@`, built by run @RUN_URL@.
- **Prebuilt parts:** the tree carries prebuilt archives and libraries under `app/src/main/assets/`, `app/src/modern/assets/`, `app/src/main/jniLibs/`, `app/src/modern/jniLibs/` and `app/src/main/lib/`, which this build packs as they are and does not compile. They are in upstream's commit<!-- archive --> and in `source/`<!-- /archive --> as upstream ships them; `THIRD_PARTY_NOTICES` names the main ones and upstream's offer of their source. It lists four closed parts, with no source offered: `libredirect.so` (proprietary, all rights reserved by GameNative's maintainers), `libsteambootstrap.so` and `libkgslshim.so` (source withheld), and Samsung's Performance SDK, `app/src/main/lib/perfsdk-v1.0.0.jar` (Samsung's licence; "verify your right to redistribute the SDK").

## The archives

| File | What it holds | SHA-256 |
|---|---|---|
@SOURCE_TABLE@

<!-- archive -->
- A name ending in `.part00`, `.part01`, ... is one archive split into 45 MiB pieces (a file in a git commit must stay under GitHub's 100 MB limit). Join them first: `cat gamenative-f7-src.tar.xz.part* > gamenative-f7-src.tar.xz`, then check it with `sha256sum -c SHA256SUMS` in `source/`.
<!-- /archive -->

## To build it again

<!-- archive -->Unpack the two archives in one folder (they unpack as `gn/` and `compiler/`)<!-- /archive --><!-- pointer -->Fetch the upstream commit into `gn/` with the submodules listed, unpack the recipe archive beside it (`compiler/`), apply the patches<!-- /pointer --> and follow the workflow's steps from "Build settings" on: Java 17, Android build-tools 34.0.0 and `./gradlew :app:assembleModernRelease`. The APK will differ from this one in its signature, unless it is signed with the same key, and may differ in build timestamps.
