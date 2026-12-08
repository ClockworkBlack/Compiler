# GNSRC: GameNative F7's hand-over without the 155 MB source copy (8 Dec 2026)

**The owner's decision, 8 Dec:** "Keep it public. Let's leave 155 MB out."

1. **Public.** `refs/builds/gamenative-f7` and the run artifact stay in the public repository. They carry GameNative's four closed parts as upstream ships them in every APK: `libredirect.so`, `libsteambootstrap.so`, `libkgslshim.so` and Samsung's `perfsdk-v1.0.0.jar` (chain D16.105).
2. **No 155 MB tree archive a run.** `.github/workflows/gamenative-f7.yml` has a new input, **source_archive**, off by default. With it off, the hand-over holds LICENSE, COPYING, THIRD_PARTY_NOTICES, SOURCE.md and `source/gamenative-f7-recipe.tar.gz`, the kit's patches and the workflow (about 50 KB, measured on this tree with `git archive`). SOURCE.md names upstream's public commit, each submodule's commit and repository, and the git tree id that a rebuild (`git am`, the workflow's edits, `git add -u`, `git write-tree`) must give. With it on, the workflow adds the tree archive exactly as before (reproducible, legacy flavours left out).

**Why this still meets the GPL** (the study's reading, not legal advice): GPL-3.0 section 6(d) lets the Corresponding Source sit on a different server, a third party's included, provided clear directions beside the object code say where to find it. GameNative's commit on GitHub is that server, and SOURCE.md gives the directions. The duty stays ours: if upstream's commit ever goes away while the APK is offered, run the build again with **source_archive** on. The same tree gives the same archive.

**Checked here:** SOURCE.md was filled by the workflow's own Python in both modes, with stand-in inputs, and no template marker was left. Every shell step passes `bash -n`, and the YAML parses. Not run on GitHub: the workflow is dispatch-only.

**Chain:** B18.14's status was edited (`decisions.jsonl`, dry run clean). **Not changed:** Banana Native F7's prepared patch (`desk/ITEM11`), which still adds about 100 MB of archive a build. Whether it should take the same pointer route is a separate call.
