# Gemini Deep Research prompts: primary sources (5 December 2026)

**Result first:** three prompts, one per topic. Each one stands alone (the rules and the task are both inside), so you paste one file per run. Run them one at a time.

| Prompt | Topic | Gemini fills this folder | What it closes |
|---|---|---|---|
| [A](PROMPT-A-fold7-kernel-and-firmware.md) | The Fold 7's own kernel and firmware source | `results/P1-fold7-kernel-and-firmware/` | Open items O10.9 and O11.10: the GPU steps, the CPU limiter and the cooling maps now come from S25 and S25+ trees |
| [B](PROMPT-B-runner-source-lines.md) | The runners' source, line by line: Banana Native, FEX, Turnip, DXVK | `results/P2-runner-source-lines/` | The audit's gap: about a quarter of data lines rest on a report's summary, not on the code |
| [C](PROMPT-C-qualcomm-gpu-driver-package.md) | Qualcomm's pre-release GPU driver package | `results/P3-qualcomm-gpu-driver-package/` | Open item 10, a lead since 3 Dec: what the package is and how Android lets an app use it |

## Reports received (5 December 2026)

| Folder | Holds | State |
|---|---|---|
| [results/P1-fold7-kernel-and-firmware](results/P1-fold7-kernel-and-firmware/) | `raw-report.md` as received; [checked-against-real-source.md](results/P1-fold7-kernel-and-firmware/checked-against-real-source.md), the claim-by-claim check against Samsung's real package | Checked; facts staged as FK lines in `chain-inbox/2026-12-05-fold7-kernel-source` |
| [results/P2-runner-source-lines](results/P2-runner-source-lines/) | `raw-report.md` (text of the PDF) and `original.pdf` | Checked 5 Dec at the code: of 46 claims 18 confirmed, 23 corrected, 1 refuted, 4 unchecked (blocked hosts). Staged as BX, BT, BF and BB lines in [chain-inbox/2026-12-05-gemini-b-c-checked](../../chain-inbox/2026-12-05-gemini-b-c-checked/README.md) |
| [results/P3-qualcomm-gpu-driver-package](results/P3-qualcomm-gpu-driver-package/) | `raw-report.md` (text of the PDF) and `original.pdf` | Checked 5 Dec at `android-16.0.0_r2`: of 34 claims 8 confirmed, 6 corrected, 1 refuted, 19 unchecked (listing sites and Android 17 not reachable). Staged as BG lines in the same folder |

**Why three runs and not one.** A research agent spreads its effort over everything in the prompt. One prompt that asks for a kernel tree, 34 code-line checks and an Android mechanism would make each shallower. If you want one prompt anyway, say so and I will make it.

## How to run one

1. Open Gemini, choose Deep Research, and paste everything below the line in the prompt file.
2. Read the research plan it shows. It should name the sources the task lists (A: `opensource.samsung.com` and code hosts; B: `git.eden-emu.dev`, GitHub, Mesa's GitLab; C: the Android source and its GitHub mirror). If a main source is missing, add a line saying so before you start it.
3. When it finishes, copy the whole report and paste it into a session on this repository, saying which prompt (A, B or C) it answers. If it comes back as one block without the `=== FILE: ... ===` marks, paste it anyway; I split it.

## What I do with a report

- Split it at the `=== FILE: ===` marks into one new research folder, so the three sub-folders sit side by side.
- **Check the quotes by machine.** Every claim also comes as a line of `claims.jsonl`: repository, commit, path, lines and the quoted text. I fetch the raw file at that commit and look for the quote at those lines. From this session today I can reach GitHub's raw files, Mesa's GitLab and the Forgejo server of Banana Native; Android's own source through GitHub's `aosp-mirror`; not Samsung's portal. What I cannot open stays marked unchecked.
- Re-read a sample of the rest myself.
- Stage only lines that passed, in the chain's form, with a prefix no staged folder uses (`f7 chain show` it first), mark the others unchecked, and change STATE.md and the chain only after your word. The project's rule stands: a raw Gemini report is unchecked until read at its sources.

## What we expect, so a result can surprise us

These are kept out of the prompts so they do not steer Gemini.

- **A.** The Fold 7's GPU files match the S25+ byte for byte (same chip: chain D10.50), and its limiter table has the same 23 rows, with each of the seven logged cap pairs a row. Any difference most likely sits in the board tree (thermal zones, cooling maps; a foldable has two displays and a hinge). No `/dev/ntsync` (a 6.6 kernel; ntsync was finished in 6.14). The useful surprise would be a cooling map that ties a clock cap to the skin sensor, or a limiter row that matches none of our pairs. Samsung's portal may refuse Gemini too (it refused us with HTTP 520); then A returns the S25-family reading plus an inventory, and the package has to be downloaded by you on a computer (Mobile, search `SM-F966U1`).
- **B.** Most data lines marked "read at the source" hold (they were read in code on 3 Dec) and the report-sourced ones are mostly right with some changes of wording. Most likely to move: TU1 (which fork turns on 128-wide waves: two of our lines read differently), BN2 (how the app paces a late frame), BN4 (what Recommended applies on every phone; our own two lines disagree), DX2 (which DXVK paths Qualcomm's driver and Turnip each take).
- **C.** Android's rules read as we recorded on 2 Dec (they already match at the Android 16 tag). We have no basis to guess whether the package holds a driver, and we expect no public report of one running on a Fold 7. The surprise that would matter: a rule that stops an ordinary app from opting itself in on a user build, or a Samsung rule that hides the pre-release slot.

## Care

- The prompts hold no name, e-mail address, serial number or account detail, and no link to this repository. Keep it that way if you edit them.
- The prompts forbid downloading APKs, firmware or archives, signing in, solving captchas and contacting anyone. If Gemini offers to do any of those, say no.
- The starting claims inside the prompts come from our chain and may be wrong; the prompts ask Gemini to refute them, not to confirm them.
- Phone-side checks of Task C (its section C6) are read-only commands for a later session. Nothing in these prompts changes the phone.
