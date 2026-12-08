# LE: resume 27's desk lines folded (resume 28, 8 Dec 2026)

**Result:** six lines in the chain, none held: D18.401 (LED1), D16.105 (LED2), D18.402 (LED3), D16.106 (LED4), D16.107 (LED5), L16.28 (LEL1). Marks: D4.23 and D8.75 refined.

- **New read (LED5):** in GameNative `c1dc119`, the Rockstar stand-in is fetched and placed only for the headless Steam host or Bionic Steam. With Launch Steam Client on and *Steam Type* Normal, GameNative starts Valve's client (`steam.exe ... -applaunch`) and no stand-in. A new container's Steam Type is Headless. This settles LEL1's open question: route B needs Steam Type Normal, set by hand, in the F7 app. The files and lines are in `chain-inbox/2026-12-08-desk/README.md`, now in the chain's sources.
- **Decisions:** `decisions.jsonl` (the dry run was clean, then written).
- **Verifier** (separate session, Sonnet/medium, given a copy with two planted errors, `PLANT-KEY.txt`): it found both plants and one real error, which was applied. LED2 said GameNative's Kotlin files carry no SPDX line, but `html5/asar/AsarArchive.kt` says MIT. Verdicts: `verdicts.tsv`.
