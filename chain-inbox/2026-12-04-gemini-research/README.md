# Gemini research of 4 December 2026, fact-checked and staged for the chain

Two research reports that Gemini wrote on 4 December 2026 about the Fold 7's heat: a PDF covering seven topics and a chat report covering topics 1 and 2 (both in [source/](source/), unchanged). Seven independent checkers, one per topic, checked them claim by claim: each opened every source it could reach, read the quoted lines, and checked every claim about our phone against our own logs. This folder keeps only what they established, in their corrected wording, written in the chain's format so a session on the chain's branch can fold it in line by line.

The reports themselves are context, never evidence. Every line in [data.md](data.md) traces to a row of a verify file in [verification/](verification/verify-T1.md), or to our own logs, where I re-derived each number on 4 Dec 2026 with grep and python3.

## Topics and counts

IDs in the verify files: P-Tx-yy = a claim of the PDF report, S-Tx-yy = a claim of the chat report. Where both reports made the same claim it was checked once and counted once. Counting rule: a row counts by the first word of its verdict ("confirmed for the Tab S8 Ultra only" is confirmed; "partly confirmed" is corrected; "fair" and "mostly confirmed" on a not-found note are confirmed). Many confirmed rows still carry a scope or wording fix; data.md always uses the checker's wording.

| Topic | Verify file | Confirmed | Corrected | Refuted | Unverifiable | Rows | Tests usable / with changes / not usable or unverifiable |
|---|---|---|---|---|---|---|---|
| T1 Samsung's SKIN sensor | [verify-T1.md](verification/verify-T1.md) | 10 | 17 | 0 | 3 | 30 | 1 / 5 / 0 |
| T2 Samsung's throttling rules | [verify-T2.md](verification/verify-T2.md) | 9 | 13 | 2 | 1 | 25 | 1 / 5 / 0 |
| T3 Profiling without root | [verify-T3.md](verification/verify-T3.md) | 4 | 4 | 1 | 5 | 14 | 3 / 5 / 1 |
| T4 Measuring power | [verify-T4.md](verification/verify-T4.md) | 2 | 11 | 2 | 3 | 18 | 1 / 3 / 1 |
| T5 Thermal mass and the cooler | [verify-T5.md](verification/verify-T5.md) | 7 | 8 | 0 | 0 | 15 | 0 / 4 / 0 |
| T6 zram and memory | [verify-T6.md](verification/verify-T6.md) | 4 | 11 | 0 | 1 | 16 | 4 / 4 / 0 |
| T7 Statistics and test design | [verify-T7.md](verification/verify-T7.md) | 2 | 8 | 1 | 0 | 11 | 0 / 2 / 1 |
| **All** | | **38** | **72** | **6** | **13** | **129** | **10 / 28 / 3** |

T7 also lists the PDF's "ten claims we are least sure of" (each covered in its own topic) and spot-checks the works cited; those rows are not counted.

## Sites that could not be reached

Each checker worked around blocks where it could: AOSP source through the GitHub mirror aosp-mirror, LineageOS mirrors for Qualcomm and Samsung trees, and a separate web reader (OpenResearch) for many news and forum sites. What stayed out of reach:

| Site | Checkers | What it cost |
|---|---|---|
| android.googlesource.com, chromium.googlesource.com, cs.android.com, source.android.com | T1–T4, T6 | Nothing lost for AOSP (mirror read instead). T1 could not open the Galaxy S24 test fixture on chromium; T2 read it through the other reader |
| All Qualcomm hosts (qualcomm.com, docs., developer., mysupport., dragonwingdocs.) | T1, T3 | Every Snapdragon Profiler and Adreno tool quote stays unverifiable (GX11–GX15, GX63) |
| scribd.com, community.samsung.com, stackoverflow.com, bebinary4n6.blogspot.com, browser.geekbench.com | T1 | SIOP-line and forensic-blog quotes unverifiable (GX7–GX9, GX20) |
| xdaforums.com individual posts, reddit.com (robots.txt) | T1, T2, T4, T6 | GX10, GX22, GX28, GX40, GX53. T2 read whole XDA threads through the other reader |
| perfetto.dev, renderdoc.org, issuetracker.google.com, sources.debian.org, developer.samsung.com | T3 | Read from GitHub copies instead (perfetto, renderdoc). T4 did open perfetto.dev's battery-counter page |
| gsmarena.com, samsung.com (T4), filmot.com, youtube.com pages | T4, T5 | GX41, GX42, GX45 |
| mouser.com PDF, Panasonic PDFs, ebay.com | T5 | GX46, GX49 (figures carried from another Panasonic copy) |
| scilit.com, GitHub API | T7, T1, T2 | Same papers read elsewhere; GitHub read as raw files |

## Where the checkers disagree

I kept the more conservative wording in each case.

1. **Where the CPU cuts start.** T1 says at status 0 the caps drop from about headroom 0.75; T2 says from 0.64. Both are in our data (GD40): cuts below the top pair appear from 0.64 (in run E's title-screen minutes), most at 0.74–0.78, and the top pair appears up to 0.77. No single start point is given.
2. **Which phone the pa2q kernel is.** T2 and T4 call it the Galaxy S25+, T1 the S25 Ultra. All agree it is a Samsung SM8750 kernel; data.md calls it "pa2q".
3. **Status 1 at 38.7 °C.** T1 reads it as Samsung's HAL holding status below LIGHT (40 °C). The runs folder (RD3) read it as status 1 from about 38 °C, where Samsung puts a value in the NONE slot; corrected 5 Dec: rising, status 1 came at 40 °C in both runs, so 38.7 °C is a cooling phone holding status 1. Only the 42.0 °C SEVERE case (3 °C under the trip) is carried as a measured hold (GD9); the rest is open (GO7).
4. **"2–3 °C" of hysteresis.** T1 gives 2–3 °C; our dumps show 3.0 °C for SEVERE and 1.3 °C for the status-1 case, which may not be a hold at all. GD9 states the two readings, not a range.

## How to merge into the chain

The chain (`chain/`) lives on another branch. The IDs here carry a G prefix so they cannot collide with the chain's own or with the run data's R prefix: GD data, GL logic, GC conclusions, GO open items, GX rejected. When folded in, each GD line becomes a D line, each GL an L line, each GC a C line and each GO an O line of the chain link named in the "What this changes" table of [logic-and-conclusions.md](logic-and-conclusions.md), with a new ID of that link. Never renumber an existing chain ID. GX lines are not merged; they stay here so the same claims are not picked up again. Merge the staged run data ([../2026-12-04-fold7-runs/](../2026-12-04-fold7-runs/README.md)) first, because several GD lines refine RD lines.

## Labels

[F7] measured on the owner's Fold 7. [8E] another Snapdragon 8 Elite device (named in the line). [other] different hardware (named). [doc] official documentation or source code (Android, Linux, Qualcomm reference code, Samsung's public kernel source, and our own runner and kit source). [vendor] a maker's own material. [report] a user's or the press's report (device named). [inferred] reasoning, naming the lines it follows from. [lead] a pointer not yet confirmed. A dash marks a line that records something not found. Gemini's "[Samsung]" label is replaced by [report], [other] or [doc] with the device named.

## Files

| File | What | For |
|---|---|---|
| [data.md](data.md) | GD1–GD116: what the checkers established, by topic, with label, source and the verify row | reading and merging |
| [logic-and-conclusions.md](logic-and-conclusions.md) | GL1–GL17, GC1–GC9, and the table of chain lines, staged run data and kit items each one changes | merging |
| [open.md](open.md) | GO1–GO19: the usable tests with the checkers' corrected commands, quick adb checks first | planning the next run night |
| [rejected.md](rejected.md) | GX1–GX68: refuted and unverifiable claims, refuted parts of corrected claims, unusable tests, and estimates held back | keeping them out of the chain |
| [verification/](verification/verify-T1.md) | verify-T1.md … verify-T7.md, the seven checkers' files, unchanged | auditing every line |
| [source/](source/) | The two Gemini reports (PDF, its text, the chat report), unchanged | context only |

## The five things that matter most

1. **Samsung's CPU limits are a lookup table, and it is public.** Every one of the 17 CPU cap pairs in our logs is a row of the limit table in Samsung's own SM8750 kernel source. Samsung picks a row while Android still says "no throttling" (status 0). We can log the limit as a row number (GD26, GD27, GL2).
2. **Android's thermal status runs late; headroom does not.** Only the SKIN sensor sets status, and Samsung's HAL still said "severe" at 42.0 °C, 3 °C under the 45 °C trip. Headroom is exactly (SKIN − 15) / 30 on this phone. Judge "cool enough" by headroom (GD1, GD9, GD42, GC1).
3. **Battery current is in microamps, and run E drew about 8 W.** The charge log steps in 312.5 µA units and covers both cells. Gemini's milliamp formula would give watts 1,000 times too high. The kit's bench records no power at all on this phone and needs a fix (GD59–GD68, GD76).
4. **The village view is held back by render passes on the CPU, not by waiting for the GPU.** The replay thread waits about 41 ms a frame for its encoder thread, which spends about 33 ms in some 1,820 pass calls a frame (begin, end and clear: about 909 render passes). Turning the occlusion split off or down is the cheapest next test (GD45, GD46, GO11).
5. **One run is one data point.** Noise inside a run (0.1–8 %) says nothing about noise between runs. Pairing two runs a night does not halve the work unless the two share noise, and fps at the cap cannot show a gain. A 30 % effect such as the cooler's needs 2–3 nights; a 5 % effect about 6 (GD113–GD115, GC7).
