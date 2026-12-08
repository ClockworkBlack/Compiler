<!-- kit/gamenative/ci/SOURCE.md: a template. The GameNative F7 build workflow fills in each @NAME@ and writes the result beside the APK as SOURCE.md. -->
# GameNative F7: where this APK's source is

`@APK@` is GameNative F7, a modified build of GameNative, conveyed under the GNU General Public License, version 3 or (at your option) any later version: GameNative's `LICENSE`, copied here unchanged as `LICENSE` and as `COPYING` (SHA-256 `@LICENSE_SHA256@`), is the GPL version 3 with its notice filled in, "either version 3 of the License, or (at your option) any later version"; its README says "GPL 3.0". The kit's patches are changes to GameNative and are offered under the same terms. `THIRD_PARTY_NOTICES` is upstream's list of third-party parts, copied unchanged. The Corresponding Source is in `source/`, next to this file, and travels with every copy of this hand-over: the hand-over ref `refs/builds/gamenative-f7` and the run's `gamenative-f7-apk` artifact.

## What it was built from

- **Upstream:** GameNative commit `@UPSTREAM_COMMIT@`, from `@UPSTREAM_REPO@`.
- **Our changes, applied in this order with `git am`:** the patches in `kit/gamenative/patches/`, one commit each:

```
@PATCHES@
```

- **Then, not committed, edited by the build:** @MODIFIED@
- **The tree as built** is git tree `@TREE@`, which `source/gamenative-f7-src.tar.xz` holds (as commit `@SRC_COMMIT@`, dated like the upstream commit, so the same tree gives the same archive). The submodules the build checked out are in it at their own commits:

```
@SUBMODULES@
```

- **The recipe:** `kit/gamenative/` and `.github/workflows/gamenative-f7.yml` of `@REPO@` at commit `@SHA@`, built by run @RUN_URL@.
- **Prebuilt parts:** the tree carries prebuilt archives and libraries under `app/src/*/assets/` and `app/src/main/jniLibs/`, which this build packs as they are and does not compile. They are in `source/` as upstream ships them; `THIRD_PARTY_NOTICES` names the main ones and upstream's offer of their source. It lists `libredirect.so` as proprietary, all rights reserved by GameNative's maintainers, with no source offered.

## The archives

| File | What it holds | SHA-256 |
|---|---|---|
@SOURCE_TABLE@

- A name ending in `.part00`, `.part01`, ... is one archive split into 45 MiB pieces (a file in a git commit must stay under GitHub's 100 MB limit). Join them first: `cat gamenative-f7-src.tar.xz.part* > gamenative-f7-src.tar.xz`, then check it with `sha256sum -c SHA256SUMS` in `source/`.

## To build it again

Unpack the two archives in one folder (they unpack as `gn/` and `compiler/`) and follow the workflow's steps from "Build settings" on: Java 17, Android build-tools 34.0.0 and `./gradlew :app:assembleModernRelease`. The APK will differ from this one in its signature, unless it is signed with the same key, and may differ in build timestamps.
