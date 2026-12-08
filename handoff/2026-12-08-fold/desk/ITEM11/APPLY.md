# Open item 11: applying Banana Native F7's licence files in one push

**The result first:** everything is ready here and nothing is applied. One commit puts it in place, and pushing that commit starts the Banana Native F7 build, which overwrites the hand-over ref that holds build 5. That push is your call (STATE open item 11; chain B18.1, B18.14).

## What is here

| File | Goes to | What it is |
|---|---|---|
| `LICENSES/` | `banana/LICENSES/` | GPL-3.0-or-later and MIT texts, upstream's `android/NOTICE.md`, the lsfg folder's licence and Ryujinx's MIT licence, copied from Banana Native v0.3.54; `SOURCES.md` names each source and its SHA-256 |
| `NOTICE.md` | `banana/NOTICE.md` | why every F7 APK is GPL-3.0-or-later, what the folder adds, where the source is |
| `COPYING` | `banana/COPYING` | the GPL text; the build copies it beside each APK |
| `SOURCE.md` | `banana/SOURCE.md` | a template; the build fills it in (upstream commit, picks and patches, this repository's commit and workflow, the packer stage's origin, the archives and their SHA-256) |
| `workflow.patch` | `.github/workflows/banana-native-f7.yml` | two new steps; the hand-over step gets one more `cp` line and a longer comment (below) |

## What the patch changes in the build

1. **Our changes and the recipe; the tree only by hand** (after "Online services' pinned sources"; reworked 8 Dec for the owner's choice to leave the ~100 MB tree out): `banana-native-f7-changes.tar.gz`, every commit on top of the base tag (the picks and our patches) as `git format-patch` files, so the picks need no upstream pull-request ref; `banana-native-f7-src.tar.xz`, a `git archive` of the patched tree, **only** when the build is run by hand with the new **source_archive** switch on (never on a push); `banana-native-f7-src-extra.tar.xz`, only if an earlier step put files into that tree outside git; and `banana-f7-recipe.tar.gz`, `banana/` and the workflow at the pushed commit. Each goes into `out/source/` with `SHA256SUMS`, and one over 45 MiB is split into parts, because GitHub refuses a file over 100 MB in a push.
2. **COPYING, NOTICE.md, LICENSES/ and SOURCE.md beside the APK:** copies `banana/COPYING`, `banana/NOTICE.md` and `banana/LICENSES/`, and fills in `banana/SOURCE.md`, into `out/`. It stops the build if a field has no value.
3. **The hand-over** (`refs/builds/banana-f7`) now holds `COPYING`, `NOTICE.md`, `LICENSES/`, `SOURCE.md` and `source/` beside the APK. The run artifact `banana-native-f7-apk` keeps all of `out/`, so it carries them too (chain D18.81).

## Steps (on the Chromebook's Linux, or a session with your go-ahead)

1. Check out the branch that holds this folder, then run:

```
I=handoff/2026-12-08-fold/desk/ITEM11
cp -r "$I/LICENSES" banana/
cp "$I/NOTICE.md" "$I/COPYING" "$I/SOURCE.md" banana/
git apply "$I/workflow.patch"
git add banana .github/workflows/banana-native-f7.yml
git commit -m "Banana Native F7: licence files, and the source beside each APK (open item 11)"
git push
```

2. On GitHub: **Actions › Banana Native F7 build**: the run the push started. It needs about the same time as before (the tree's archive is not made on a push; made by hand with **source_archive**, xz on the tree took 333 s (about 5.5 minutes, with a second xz running beside it) on this session's machine (MEASURED, one run), and a runner's time may differ).
3. When it has passed: `git fetch origin refs/builds/banana-f7 && git ls-tree -r --name-only FETCH_HEAD` lists `COPYING`, `SOURCE.md` and `source/...` (chain B18.14's proof). Read `build-info.txt` there before signing, as always.

## What that push starts, and what it costs

- **All three jobs run:** the build, the review export and the host tests, because the push changes `banana/` and the workflow (any branch).
- **`refs/builds/banana-f7` is overwritten.** Today it holds build 5 with patch 0016 (`16d7c53`, 7 Dec; STATE "Fixes"), never run on the phone. The new build has the same pins, picks and patches, so it should be the same build with the licence files added (ESTIMATED: Gradle builds are not checked to be byte-identical). Without the `F7_DEBUG_KEYSTORE_B64` secret it gets a new signing key, as every run does.
- **`refs/builds/banana-f7-review` is overwritten** by the same push (a review export, unchanged).
- **Size:** by default (every push) the tree's archive is left out, the owner's choice of 8 Dec: `source/` holds the changes as patches and the recipe, small (the recipe alone is about the size of `banana/`, as `git archive` packs it; ESTIMATED). `SOURCE.md` points to upstream's tag `v0.3.54` (commit `41b24b42ee`) at `git.eden-emu.dev`. Run by hand with **source_archive** on, the tree's archive is added: 95.6 MB (MEASURED on the v0.3.54 tree, xz -9, one thread), about 100 MB a build in three parts, reproducible.
- **The risk the pointer takes:** Banana Native is changing hands (the next release comes from a new team under a new key, STATE item 9), so upstream's repository could move or go. If `v0.3.54` stops being reachable while an F7 APK is offered, run the build by hand with **source_archive** on (the same commit gives the same archive).

## Your calls before the push

- **The licence line for our own files:** `NOTICE.md` says the patches, `picks.tsv`, `pins.env` and `scripts/` are offered under GPL-3.0-or-later. Change it before the push if you want otherwise (it cannot be less than the GPL for what goes into the APK).
- **The packer stage's third-party parts** (CPython, Capstone, python-lz4, SPIRV-Tools) are copied from the official APK and are not in the source archive; `SOURCE.md` says so (chain D18.82). Whether their sources and licence texts must also travel with the APK is open (the study's reading, not legal advice).
- **GameNative F7 is not covered:** chain B18.14 asks for COPYING and SOURCE.md in `refs/builds/gamenative-f7` too, and its workflow is untouched here.
- **Upstream's game profiles in a public ref:** only with **source_archive** on: then the archive is upstream's whole tree, `dm/games/` included (per-game profiles, shader key tables up to 24 MB, a cheats file), as upstream publishes it. By default they stay upstream's alone.
- **The alternative** B18.14 names: move the hand-over and the artifacts off the public repository instead. **Decided 8 Dec:** the hand-overs stay public, without the tree's archive by default (as for GameNative F7).
- **Checked 8 Dec** (the rework): the patch applies to the live workflow (`git apply --check`); the YAML parses and every shell step passes `bash -n`; both steps ran on a stand-in checkout in both modes, `SOURCE.md` filled with no marker left, and `git am` of the `changes/` patches on the base gave the built tree's id exactly (a binary change included). Not run on GitHub.

## In the same commit, or right after it (CLAUDE.md)

- `research/STATE.md` and `STATE.open-items.md` item 11, and STATE's "Fixes" line for `refs/builds/banana-f7` (it names `16d7c53`).
- The chain: B18.1 and B18.14's status (`decisions.jsonl` here), D18.63 (the refs will hold COPYING and SOURCE.md), and the workflow line numbers D18.63, D18.81 and D18.82 cite, which the patch shifts.
- `chain verify --refs`: check V41 in `kit/f7kit/verify.py` expects no COPYING in the refs and will fail once this build has run.
- `banana/README.md`, "The build job:": its list of steps gains the source archives and the notices in the hand-over.
