# research/adreno-830, link 3: Switch emulators on the Adreno 830, and Qualcomm's SGSR upscalers

> **Slice:** `research-adreno-830-link3` · **Prefix:** `UQ` · **Sections:** 7 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 4 of 6 data lines (marked `src` or `repo`)

The Switch-emulator findings are already staged from the note's Summary and Claims (UED3, UED4, XTD3 to XTD6), so little here is new. What is: Qualcomm's own cost figures for SGSR 1 and SGSR 2 and its licence and release dates, re-read in the project's raw READMEs (no Adreno 830 figure exists; SGSR 1 costs 0.16–0.48 ms on Snapdragon 888 to 8 Gen 2 at top clock); Eden's graphics guide on SGSR and Qualcomm's cubic filter, re-read in Eden's GitHub mirror; and Eden's driver fetcher recommending MrPurple's T30 for Adreno 711–899. Two GameNative SGSR facts (gamescope's filters, a closed pull request) could not be opened and stay `report`.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| If a Winlator fork or Eden is ever used | [adreno-830/notes/custom-drivers](../../research/adreno-830/notes/custom-drivers.md), "If a Winlator fork or Eden is ever used" | UQD1; the Winlator Bionic install path is context only (no Winlator fork is in use) | — |
| Takeaway | [adreno-830/notes/emulator-ecosystem](../../research/adreno-830/notes/emulator-ecosystem.md), "Switch emulators, and what carries over to Banana Native", under Takeaway | nothing new: summarises the Cited Findings below (staged as XTD4, XTD5) and D3.1's stock-faster, Turnip-more-compatible pattern | D3.1 |
| Cited Findings | [adreno-830/notes/emulator-ecosystem](../../research/adreno-830/notes/emulator-ecosystem.md), "Switch emulators, and what carries over to Banana Native", under Cited Findings | UQD2; Eden's fetcher (UED3), Kenji NX and Citron Neo (UED4), Gen8's start dates (XTD3), the Odin 3 Portal runs (XTD4), Eden's lead developer (XTD5), the Fold 8 issue (XTD6), GameHub's 842.x packages (XAD10, D12.48) are staged or held; the April 2026 "no Turnip for the 830" and Citron Neo's requirements page are stale | D12.48 |
| Inferences | [adreno-830/notes/emulator-ecosystem](../../research/adreno-830/notes/emulator-ecosystem.md), "Switch emulators, and what carries over to Banana Native", under Inferences | UQL1; "stock faster, Turnip more compatible" is D3.1 and C3.1; the flicker leads are a lead only (O9.3's A/B decides) | D3.1, C3.1 |
| Gaps | [adreno-830/notes/emulator-ecosystem](../../research/adreno-830/notes/emulator-ecosystem.md), "Switch emulators, and what carries over to Banana Native", under Gaps | nothing new: no Switch emulator result on a Fold 7 or any Adreno 830 Galaxy (an absence), and Eden's fetcher source unread (method) | — |
| Dead ends | [adreno-830/notes/emulator-ecosystem](../../research/adreno-830/notes/emulator-ecosystem.md), "Dead ends" | nothing new: method only (hosts that timed out or refused; snippets graded as leads) | — |
| Cited Findings | [adreno-830/notes/platform-vendor-features](../../research/adreno-830/notes/platform-vendor-features.md), "Cited Findings" | UQD3, UQD4, UQD5, UQD6; Banana Native's "Upscaler sgsr1 (default)" is D11.44 and S11.4; SGSR 2's rough cost is staged as TXD8 | D11.44, S11.4, L11.24 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| UQD1 | Eden's driver fetcher (its source, read by the custom-drivers note on 3 Dec 2026) recommends "Mr. Purple T30" for Adreno 711 to 899, an A6xx–A8xx Turnip of 17 Aug 2026 (26.3.0-devel), and lists MrPurple666, crueter, K11MCH1, Weab-chan and whitebelyash as sources. | [doc] | report | [adreno-830/notes/custom-drivers](../../research/adreno-830/notes/custom-drivers.md), "If a Winlator fork or Eden is ever used" | link 12; beside XPD19 (T30's own A8xx claim) and UED3 (heldgames' account of the same fetcher); git.eden-emu.dev not reachable here |
| UQD2 | Eden's graphics guide offers SGSR ("Uses Snapdragon Studios Game Super Resolution ... similar to FSR, but for Adreno devices") and "SGSR Edge" filters, and says its Zero-Tangent, B-Spline and Mitchell bicubic filters are hardware-accelerated only with `VK_QCOM_filter_cubic_weights`; it gives no driver advice for the Adreno 830 (eden-emulator/mirror, `docs/user/Graphics.md`, branch master, raw file read 4 Dec 2026). | [doc] | src | [adreno-830/notes/emulator-ecosystem](../../research/adreno-830/notes/emulator-ecosystem.md), "Switch emulators, and what carries over to Banana Native", under Cited Findings | link 11; another runner using the cubic-weights extension B11.4 proposes for Banana Native |
| UQD3 | Qualcomm's Snapdragon Game Super Resolution is BSD 3-clause licensed, with releases 1.0.0 (29 Jun 2023), 1.1.0 (29 Jan 2024) and 2.0.0 (21 Oct 2024) (README of SnapdragonGameStudios/snapdragon-gsr, branch main, raw file read 4 Dec 2026). | [doc] | src | [adreno-830/notes/platform-vendor-features](../../research/adreno-830/notes/platform-vendor-features.md), "Cited Findings" | link 11; adds to D11.44 and L11.24 (SGSR is the one Qualcomm feature open to an app, and its licence allows it in the GPL F7 builds, D18.37) |
| UQD4 | SGSR 1 cost by Qualcomm's figures, input 1,240×576 at top GPU clock: edge threshold 4 0.4756 ms (Snapdragon 888), 0.3563 ms (8 Gen 1) and 0.2952 ms (8 Gen 2, output 2,400×1,600); bilinear mode 0.2476, 0.1963 and 0.1558 ms; no Adreno 830 figure (sgsr/v1/README.md, branch main, raw file read 4 Dec 2026). | [vendor] | src | [adreno-830/notes/platform-vendor-features](../../research/adreno-830/notes/platform-vendor-features.md), "Cited Findings" | link 11; adds to S11.4 (Banana Native's default upscaler costs well under 1 ms a frame on older Adreno GPUs); overlaps UGD26 (Qualcomm's SGSR 1 timings at an input of 1,240×576) |
| UQD5 | SGSR 2 cost by Qualcomm's figures on a Snapdragon 8 Gen 3 at top GPU clock, 2.0× (630×1,400 to 1,260×2,800): 1.801 ms two-pass compute, 0.905 ms two-pass fragment, 2.015 ms three-pass compute; 1.5×: 1.998, 1.107 and 2.397 ms; the two-pass variant needs colour, depth and velocity (sgsr/v2/README.md, branch main, raw file read 4 Dec 2026). | [vendor] | src | [adreno-830/notes/platform-vendor-features](../../research/adreno-830/notes/platform-vendor-features.md), "Cited Findings" | link 11; refines TXD8 (about 0.9–1.1 ms: the fragment variant only; compute costs about twice that); staged again as UGD27 |
| UQD6 | GameNative 1.4.0's Gamescope filters include SGSR (VideoCardz, 7 Nov 2026), while a separate pull request adding SGSR to GameNative's OpenGL renderer (#2065) was closed on 22 Oct 2026 without a merge. | [report] | report | [adreno-830/notes/platform-vendor-features](../../research/adreno-830/notes/platform-vendor-features.md), "Cited Findings" | link 16; adds to D1.14 (v1.4.0's Gamescope); GitHub and VideoCardz pages not reachable here |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| UQL1 | Eden's crash fix on the Galaxy Z Fold 8, Asynchronous GPU Emulation off, does not carry over to Banana Native: it switches Eden's emulated GPU timing, and Banana Native runs recompiled code with no such setting. | XTD6, C3.1 | link 3 (C3.1) |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

- Platform note, Q1 Cited Findings: SGSR 1's costs are listed under "edge threshold 4" and "bilinear mode"; its fact-check (pv-60) adds that the README's default is RGBA mode with a suggested threshold of 8/255, whose figures (0.4754, 0.3543, 0.2939 ms) are nearly the same. No staged figure changes.
