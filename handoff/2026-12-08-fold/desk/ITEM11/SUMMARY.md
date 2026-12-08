# Item 11, desk work of 8 Dec: summary

1. **What changed:** only this folder. It holds `LICENSES/` (five byte-for-byte copies from Banana Native v0.3.54, each SHA-256 in `LICENSES/SOURCES.md`), `NOTICE.md`, `COPYING`, a `SOURCE.md` template, `workflow.patch` and `APPLY.md`. Nothing under `banana/` or `.github/workflows/` changed, so no build ran.
2. **The patch** puts source archives of the exact tree, plus `COPYING`, `NOTICE.md`, `LICENSES/` and `SOURCE.md`, beside each APK in the hand-over ref and the run artifact (chain B18.1, B18.14; Banana Native F7 only, not GameNative F7).
3. **Tests' last line:** a local run of the three new or changed steps, on v0.3.54 plus one test commit, ended `banana-native-f7-src.tar.xz: OK` (`sha256sum -c` after joining the parts). `git apply --check` passes and the YAML parses (MEASURED).
4. **Size and time:** the tree is 4,058 files and 545.9 MB. Its archive is 132.4 MB with gzip and 95.6 MB with single-thread xz, split into 3 parts, and xz took 333 s on this machine with a second xz beside it (all MEASURED). That comes to about 100 MB a build in the public ref (ESTIMATED).
5. **Plants found:** 2 of 2 (MEASURED). The verifier (Opus/high) flagged the GPL-3.0-only licence row and the wrong `COPYING` path; it wrote 32 rows to `verdicts.tsv`: 17 OK, 4 ERROR, 11 WARN (MEASURED).
6. **Real findings:**
   - One real bug, now fixed: the placeholder pattern allowed no digits, so `@OFFICIAL_APK_SHA256@` was neither filled nor caught.
   - Applied: the notices now go beside the APK; the third-party list adds dav1d, MacNativeGames, deko3d and `nvn.h`; SPIRV-Tools is described as cloned at its tag, not pinned by SHA-256; NOTICE.md's GPL parts are corrected (lsfg left out by `-PnxLsfg=false`, the aspect files added); `APPLY.md`'s wording is fixed.
   - Added as owner's calls in `APPLY.md`: upstream's `dm/games/` in a public ref, and the follow-up edits that STATE, the chain, `verify` V41 and `banana/README.md` need.
7. **Dry run's last line** (`chain fold decisions.jsonl`, B18.1 and B18.14 status edits): `would write (add --write): 0 folded in (), 0 already in the chain, 0 held back, 2 edits, 0 pages opened, 0 problems` (MEASURED). A new D18 line (the archive sizes) is in `new-line.jsonl`; `chain fold` takes only staged lines, so the orchestrator has to stage it first.
8. **Budget:** 85 % of the 5-hour window before the verifier was launched, and 86 % after it (MEASURED by the probe); 23 % of the week (MEASURED). The verifier used about 211 k tokens (MEASURED, its own report).
