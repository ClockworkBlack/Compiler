# The other remote branches, against BASE and OURS (8 Dec)

**Result first.** BASE (`origin/ccr-5de7fa6e-ud0c6z`, `40ab3525`, the working tree) is now the complete branch. With OURS (`c7e9806c`) ported onto it, no other remote branch holds a fact that neither side has. One folder was missing and has been copied in as files: `chain-inbox/2026-12-08-code-reads/` from `ccr-7eef246f-mwlnrk`, staged and not folded. Nothing else was copied.

- **20 of the 44 remote branches seen at the start are inside BASE** (`git merge-base --is-ancestor` against `40ab3525`). The 45th, `ccr-c51c927a-rdkhdg-merge`, appeared during this check: it is the merge branch itself (`f8b38c77`, BASE plus the brief). They are the known list plus `ccr-592a8b59-jxolcf`, which the brief did not name. `ccr-efbcff19` and `claude/fold7-research` (`95fce4bb`) are inside OURS too.
- **3 branches of 8 Dec and 6 Dec are not inside BASE.**
  - `ccr-7eef246f`: its code reads were missing, and are now copied.
  - `ccr-db489040`: its links 20–22 hold no fact that is missing from BASE or OURS.
  - `claude/opus-session-setup`: one CI judge run of 6 Dec, superseded.
- **20 branches of 30 Nov – 4 Dec are pre-rewrite copies.** Their history holds commits made after `88578ae3` that BASE's rewritten history does not have, under different hashes. Some also have extra root commits: `639036b9`, `1aca1918`, `63808a5c`, `944e57a0` and `1b90e66a`. **Never merge them with git.**
  - None holds content that is missing. Every file at their tips was compared by blob, then line by line, then by the figures, IDs and code names in each unmatched line. What differs is only older wording of reports, STATE.md snapshots and README rows that BASE later rewrote.
  - Some paths moved since: `objects/` is now `research/objects/`, and `research/fps research/` is now `research/fps/`.
  - Some were removed on purpose. `f7 facts` was replaced by `f7 chain`. The 3 Dec `handoff/2026-12-03/` folder was deleted by its own branch once the handoff was finished.

**How it was checked.** For each branch I collected the files at its tip whose blob appears nowhere in the history of BASE or OURS. For those files, I took the lines the branch added since its merge base, or every line when there is none. I then looked for each line in all the text at the tips of BASE and OURS. A line that was not found had its figures, IDs, file names and code names looked up one by one. I also listed every path in each branch's whole history that never existed in BASE or OURS.

## The table

| Branch | Newest commit | Contained in BASE? | Pre-rewrite? | Unique content | Action |
|---|---|---|---|---|---|
| `ccr-7eef246f-mwlnrk` | 8 Dec (`26fdabfb`) | no (forks at `95fce4bb`) | no | `chain-inbox/2026-12-08-code-reads/`: code reads of the [inferred] and [lead] lines, 75 staged lines (CD, WD, GD, TD, ND), keyed on `95fce4bb` IDs. Some findings are already in BASE's chain, for example V30's heap rule (`tu_get_system_heap_size`). Its `AUDIT.md` and `audit.json` are generated | **Copied as files** (6 .md files; not its CHAIN-INDEX.md or CHAIN-QUEUE.json). A line at the top of its README says the IDs are `95fce4bb`'s and that the 8 Dec merge did not fold it. It also warns that its prefixes `GD` and `TD` collide with folded staged IDs (`GD3`–`GD6` and `TD1` in `FOLDED.tsv`), so they need a new prefix before folding. `chain inbox --check` passes (286 slice files) |
| `ccr-db489040-2u9jjn` | 8 Dec (`42ed2a5b`) | no (forks at `95fce4bb`) | no | None. Links 20–22 are a third fold of the same three staged folders (fold7-runs, expert-measurement-gaps, merged-branches; 148 staged IDs). BASE has a fold or hold decision for every one of them in `FOLDED.tsv` or `HELD.tsv`. Every figure in its 158 rows appears in BASE or OURS (only "about 3,243 draws" does not; BASE has "about 3,100–3,250"). B20.1–B20.3 are already in BASE's kit (`heatlog.py` scene split, `bench.py` reading `dumpsys battery`, `thermal_pwrlevel`). Its moves (`runs-2026-12-04/`, `derive.py` into report 14) are path changes only. Its four corrections-log rows are in OURS' README | Not copied. One finding, below |
| `claude/opus-session-setup-uyszu5` | 6 Dec (`3b638a13`) | no (forks at `c778f5c1`) | no | One CI commit: the judge's measure run 47706838431 of 6 Dec (golden gate passed; 94 calls, about 20.9 credits). BASE holds later runs (8 Dec), and its REPORT.md and verdicts are regenerated on every run | Not copied: generated output, superseded. Copying the run log alone would leave `runs.json` and `calls.jsonl` out of step |
| `ccr-d669c01f-dgqvka` | 3 Dec | no (base `88578ae3`) | yes | None (the adreno-830 track, FPS notes and kit at their 3 Dec wording; spot checks such as custom-drivers-77, translation-stack-25 and Adreno6850v2 are all in BASE) | none |
| `ccr-7e75265a-4r6wa4` | 3 Dec | no (base `88578ae3`) | yes | None. Its FULL-STEAM.md has a raw URL into its own branch | none |
| `ccr-5b0a1fd6-qe3sts` | 3 Dec | no (base `88578ae3`) | yes | None | none |
| `ccr-0aa5721a-d6xw9a` | 3 Dec | no (base `88578ae3`) | yes | None. Its history has `kit/f7kit/facts.py`, which it removed itself for `f7 chain` | none |
| `ccr-dbe302f5-rgy9m7` | 3 Dec | no (base `88578ae3`) | yes | None (`maps log` is in BASE's kit) | none |
| `ccr-12f6ec7e-spzl8x` | 3 Dec | no (base `88578ae3`) | yes | None | none |
| `ccr-f4fe357b-ypro8n` | 3 Dec | no (no merge base) | yes | None | none |
| `ccr-27d2290c-ra9qwe` | 2 Dec | no (base `88578ae3`) | yes | None | none |
| `ccr-61bde192-5ivz6k` | 2 Dec | no (base `88578ae3`) | yes | None | none |
| `ccr-84d428a5-4pxu2m` | 2 Dec | no (base `88578ae3`) | yes | None: the first FPS drafts, under the old path `research/fps research/` | none |
| `ccr-0f7df44a-xxjmj3` | 2 Dec | no (no merge base) | yes | None: `objects/`, now `research/objects/` | none |
| `claude/banana-native-research` | 2 Dec | no (base `88578ae3`) | yes | None | none |
| `claude/fold7-firmware-android` | 2 Dec | no (base `88578ae3`) | yes | None | none |
| `claude/gamenative-research` | 2 Dec | no (base `88578ae3`) | yes | None | none |
| `claude/turnip-adreno830-research` | 2 Dec | no (base `88578ae3`) | yes | None | none |
| `claude/upstream-dxvk-research` | 2 Dec | no (base `88578ae3`) | yes | None | none |
| `claude/vulkan-research` | 2 Dec | no (base `88578ae3`) | yes | None | none |
| `claude/wine-proton-research` | 3 Dec | no (base `88578ae3`) | yes | None | none |
| `claude/handoff-continuation-jub178` | 4 Dec | no (no merge base) | yes | None. `handoff/2026-12-03/` was deleted on the branch when its work finished. Its test `test_samsung_ceiling_is_a_note_at_status_0` is the old reading ("not heat"), overturned since | none |
| `claude/oot-fold7-first-session` | 1 Dec | no (no merge base) | yes | None. The key-redemption steps and Rockstar's support links are in BASE's `kit/gamenative/README.md` and chain link 8, in a later form | none |
| the 20 contained branches (`claude/fold7-research`, `ccr-f177fc09`, `ccr-5756739d`, both gold-brief branches, `compiler-knowledge-grading`, `ccr-efbcff19`, `8daea183`, `ecf8ad58`, `6bbf6e39`, `213a70d8`, `8084aa2a`, `8e486208`, `026eea70`, `980c8133`, `b427cbc5`, `2d5a9fc9`, `a0930d64`, `592a8b59`, `5de7fa6e` itself); the 44th is OURS, `ccr-c51c927a-rdkhdg` | 4–8 Dec | yes (OURS: no, it is being ported) | no | none | none |

## One finding from db489040 for the chain owner (not copied)

Link 9's record of predictions grades B8.2 differently on each side, and only db489040 has it right:

- **BASE and OURS** (`chain/09-next-data.md`, "Partly held") say: Show CD key "gives Steam's `Fail` in its own words, D8.46".
- **BASE's own D16.53** ([F7], 3 Dec) records that it answered *CancellationException*, neither a key nor `Fail`.
- **db489040's version** says the same as D16.53: "Steam did not answer".

The line in link 9 is stale and needs a fix by whoever owns link 9. It is not a missing fact.

Two smaller points, not facts:

- db489040 calls headroom = (skin − 15) / 30 "a fit to the thresholds, not a stated formula". BASE's D5.57 and D5.251 derive it from the same thresholds ("so headroom = …").
- Its corrections-log rows on 1/f against α 0.86, the encoder's 58–61 ms and the per-core watts are in OURS' `README.md`, not in BASE's. They come over when OURS' README is ported.
