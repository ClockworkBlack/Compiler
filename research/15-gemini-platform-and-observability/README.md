# Gemini round of 8 December 2026: platform rules and observability (raw, fact-checked)

Two Gemini Deep Research reports the owner received on 8 Dec 2026, on the two expert gaps the [3 Dec audit](../../audit/2026-12-03/README.md) named ("Expert depth": 3, observability; 4, platform rules). They are raw model output, like reports 09 and 10: the chain cites only the fact-checks below, which read each claim at its own source on 8 Dec (198 claims: 100 confirmed, 82 partly, 2 wrong, 1 not found, 13 unverifiable from here).

| File | What | State |
|---|---|---|
| [01-raw-security-and-gplv3.md](01-raw-security-and-gplv3.md) | Broadcasts between independently signed apps, certificate pinning against Android's own installer checks, GPLv3 §6 for publishing patched APKs on GitHub Releases | Raw, unchecked |
| [02-raw-adreno-830-profiling.md](02-raw-adreno-830-profiling.md) | Perfetto GPU frequency and counters without root, stock 512.800.39 against Turnip capabilities, display timing under adrenotools, five low-cost kit additions | Raw, unchecked |
| [03-fact-check-security-and-gplv3.md](03-fact-check-security-and-gplv3.md) | Part 1: report 01 checked claim by claim; folded into links 4 and 18 | Checked |
| [04-fact-check-adreno-830-profiling.md](04-fact-check-adreno-830-profiling.md) | Part 2: report 02 checked claim by claim; folded into links 7, 9–12, 14, 15 and 20 | Checked |
| [work/](work/) | The eight batch files (R1a–R1d, R2a–R2d) with each claim's source and quote | Evidence |

The prompt that produced them is not in this repository; each report restates its questions in its opening. The fact-check was folded on the other line of work and ported by the merge of 8 Dec, which rewrote its chain IDs to the merged chain's ([map-gemini-fact-check.tsv](../../audit/2026-12-08-merge/map-gemini-fact-check.tsv)).

Lines not folded in wait in [chain-inbox/2026-12-08-gemini-security](../../chain-inbox/2026-12-08-gemini-security/README.md) and [chain-inbox/2026-12-08-gemini-profiling](../../chain-inbox/2026-12-08-gemini-profiling/README.md).
