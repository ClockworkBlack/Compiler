# The Gemini fact-check ported onto the merged line (8 Dec)

**Result:** the fact-check of report 15 (commits `c7e9806c..1b697777` on the old branch, after the main merge) is on the merged line under merged IDs. 82 lines: 44 new, 6 already held, 25 edits, 5 dropped, 2 conflicts (both to the base). Mapping: [map-gemini-fact-check.tsv](map-gemini-fact-check.tsv). (Written by the orchestrator from the agent's report.)

## New IDs
- Link 4 (page 2): D4.72–D4.78, L4.23–L4.26
- Link 7 (page 4): D7.204, D7.205, L7.75, O7.11
- Link 10 (page 5): D10.311
- Link 11 (page 5): D11.287–D11.294, L11.73–L11.76
- Link 12 (page 6): D12.516
- Link 14 (page 6): D14.451, D14.452, L14.84
- Link 15 (page 2): L15.36 (also carries the partial replacement of L12.26, whose page is full)
- Link 18 (page 6): D18.404–D18.409, L18.54–L18.56, O18.27
- Link 20 (page 3): D20.99 (Perfetto v59.2, beside the base's version line D20.58)

## Already held (6)
D7.56 → D7.68; D7.58 → D7.52 (the kit already defaults to 21 minutes); D11.71 → D10.169; D11.73 → D10.217; D12.97 → D12.137; O11.17 → O11.17 and O11.27 (its library half answered by the phone read D11.108).

## Conflicts and changes from newer evidence
- **B18.1, C18.6 (the Banana Native F7 source): the base wins.** The owner's pointer route of 8 Dec stands; the fact-check's evidence went into new logic lines that call the `source_archive` switch "the safer form, the owner's call", and L18.56 drops "take the APK off the public places", as the owner decided the hand-overs stay public.
- **L11.74 rewritten:** the phone's read of 5 Dec (D11.108) already shows `libgpudataproducer.so` on the phone; only the property `graphics.gpu.profiler.support` is left to read.
- **L7.75 rewritten:** the base had already closed floor-test gap 8 (D7.51).
- **D7.205** marks D7.68 partly replaced (timestats is cleared at each statsd pull); **D4.74** also partly replaces the base's D4.43.
- Dropped: D7.14's mark (the base already marks it replaced by D7.52), O11.2, D11.58, D12.83 (the base holds each), L12.26's mark (no room; L15.36 carries it).

## Files
Added: report 15's `03-fact-check-security-and-gplv3.md`, `04-fact-check-adreno-830-profiling.md` and `work/r1a`–`r2d`; `chain-inbox/2026-12-08-gemini-security/` and `chain-inbox/2026-12-08-gemini-profiling/` (records, not slice files). The IDs in all 12 copied files were rewritten to merged IDs, each file saying so at its top. Edited: chain pages of links 4, 7, 9, 10, 11, 14, 15, 16, 18 and 20; STATE.md (30,893 bytes) and STATE.open-items.md; STALE-FIXED.md (a new top section, 17 rows); the corrections log (+2); research/README.md and report 15's README; chain-inbox/README.md. The staged prefixes GA–GH clash with nothing staged or folded; the prompts in `handoff/2026-12-05-gemini-primary-sources/` use GA–GC as examples, so future staging from them needs other prefixes (the inbox README says so).

Checks: chain check holds; `chain verify` 20 pass, 3 need the network; kit 418 tests OK.
