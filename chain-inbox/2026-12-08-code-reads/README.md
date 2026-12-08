# 8 Dec: the chain's [inferred] and [lead] lines, read in the code

> **Brought over on 8 Dec by the merge, not folded.** Copied as files from branch `ccr-7eef246f-mwlnrk` (commit `26fdabfb`); its generated `CHAIN-INDEX.md` and `CHAIN-QUEUE.json` were left behind. Every chain ID it names (D14.30, D16.2, D12.6 and the rest) is an ID of commit `95fce4bb`, which means the same on both lineages up to that commit; read each against today's chain before folding, as later lines may already answer it. The merge of 8 Dec did not fold this folder. Its staged prefixes `GD` and `TD` were used before (`GD3`–`GD6` and `TD1` are in `FOLDED.tsv`), so give its lines a two-capital prefix of their own (chain-inbox README, the form of a staged line) before folding.

The owner asked for every [inferred] data line to be turned into a code read where code can settle it, starting with DXVK. This folder holds the result: for each line, whether code can settle it, and, where it can, the code read as a staged line. Staged, not in the chain: folding in is a separate step (the link files are at their size budget, so a fold replaces lines rather than adding to them).

**Result first.**
- **The count.** `f7 chain depth` gives **136 [inferred] and 25 [lead]** standing data lines, 161 labels on 155 lines (the 142 and 26 quoted on 8 Dec counted some replaced lines too).
- **Most cannot be settled by code.** Of the 155 lines, code can settle 24 fully and 57 in part. The other 74 are predictions of speed or heat, plans and advice, a container's or the phone's state, closed drivers, or files on servers this session cannot reach. Those need the phone or a measurement, and are listed as such.
- **75 staged lines** come from the code read, each pinned to a commit and line numbers. **Two contradictions:** D14.30 (CD5) and D16.2 (ND7). The rest confirm or refine the lines they answer.
- **What code changed:**
  - **DXVK (link 14, done first).** The tiler-mode claim in D14.30 holds only from DXVK 3.0 (CD5). gplasync 2.4.1-1 has async on by default, and on Turnip it skips draws that upstream DXVK makes (CD4). In GameNative's Wrapper the container's Present Mode, mailbox by default, most likely overrides the game's VSync choice (CD8, CD9). DXVK 2.5's timeline waits run on Mesa's emulated timeline on V30's KGSL backend (CD2).
  - **GameNative 1.4.2 is a release now.** It was tagged on 7 Dec (5e5103b20d) with #2520, and the 20261204 wrapper archives (#2562) fix the 20261127 ones that failed on Samsung and Xiaomi. D16.2 and D12.6 are stale (ND7; see the Turnip file).
  - **Turnip (link 12).** The probe's 11,327 MB heap is exactly ¾ of the phone's 15,103 MiB, by V30's own code (`tu_get_system_heap_size`). V30 reports 32 KiB of compute shared memory on this chip.
  - **The GPU (link 11).** KGSL's own table multiplies by the 4 channels itself, and report 10's 85.3 GB/s cannot be reached from the GPU's memory-clock table (D11.7). The probe's 'device 0x0001' is not explained by Turnip or DXVK 2.4.1, which pass on the full 32-bit ID, so it stays open (D11.47).
  - **DXVK 3.2.1** was tagged on 8 Dec (CD13).
- **Checked here at the code:** the claims above were each read again at the source by this session (V30's heap rule and shared memory, the limiter's steps of 5, every CD line). The other staged lines were read at the code by the agent that wrote them and not read again.

## Files

| File | Link | Lines | Staged |
|---|---|---|---|
| [link14-dxvk.md](link14-dxvk.md) | 14, DXVK | 18 (15 inferred and 6 lead labels) | CD1–CD13 |
| [link4-what-to-build.md](link4-what-to-build.md) | 4, what to build | 19 | WD1–WD25 |
| [link11-gpu.md](link11-gpu.md) | 11, GPU and Qualcomm's driver | 12 | GD1–GD11 |
| [link12-turnip.md](link12-turnip.md) | 12, Turnip and driver loading | 11 | TD1–TD12 |
| [other-links-triage.md](other-links-triage.md) | 1–3, 5–8, 10, 13, 15–19 | 95 | ND1–ND14; the remaining yes and partly lines list the repository and file that would settle them |

Each file starts with a triage table (can code settle it: yes, partly or no, and why), then the staged lines in the inbox form. Each staged line names the chain line it answers and whether it confirms, refines or contradicts it.

## Sources read

All public, read on 8 Dec 2026 at a pinned commit:
- DXVK (doitsujin/dxvk: v2.4.1, v2.5, v3.0, v3.2.1);
- the gplasync fork (gitlab.com/Ph42oN/dxvk-gplasync, v2.4.1-1);
- Turnip V30's source (whitebelyash/mesa-tu8 at d185f62a24);
- GameNative (utkarshdalal/GameNative: v1.4.1, v1.4.2-prerelease, v1.4.2);
- GameNative's Proton build scripts (GameNative/proton-wine at 63a44331fa) and its public Wrapper source (GameNative/mesa at 43688d958c);
- AOSP through its GitHub mirror (android-16.0.0_r1), Banana Native, Dolphin, and the Turnip patch sets and libraries named in each file.

gitlab.freedesktop.org (upstream Mesa), GameNative's download host and the GitHub API for other repositories were blocked here; each line that needed them says so.

## Not done

- **The lines code cannot settle.** They stay [inferred] or [lead] until the phone or a measurement answers them. Each file's triage says what would answer each one.
- **The yes and partly lines in other-links-triage.md that need repositories not cloned here** (Banana Native v0.3.54, vkd3d-proton v3.1, the Samsung kernel, FEX, Dolphin's Vulkan code): each names its repository and file.
- **Folding in.** No `chain/` link and no line of `research/STATE.md` changed. The contradictions to fold first: D14.30 (CD5), D16.2 and D12.6 (GameNative 1.4.2 released), then the refinements to D14.12, D14.27, S17.33 and C7.3 (present mode and VSync).
