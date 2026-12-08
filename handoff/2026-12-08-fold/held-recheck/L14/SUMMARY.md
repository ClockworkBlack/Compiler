# L14 held-line re-check (8 Dec): summary

- **107 lines: 0 fold, 0 held, 107 hold.** Every 7 Dec reason holds; **0 overturned**. Every chain ID the reasons cite still stands (116 checked with `chain show`), and none of the link 14 lines added after the 7 Dec holds (D14.445-D14.450) or the open items O14.1-O14.41 needs these facts. Most are Direct3D 8/9, build, CI or commit history, or code names for effects the chain already states.
- Re-checked with specific notes: ZFD7 (the source pool still shows only ValveSoftware/dxvk *tags* of 4-6 Dec, so the branch clause is still unsettled), ZAL1 (VKD3D-Proton's sparse queue family still unread), VKL3, VMD22.
- **Verifier** (Opus/high, 20 holds): 18 accept, 2 amend, 0 reject. **Plants found: 2 of 2** (VKL3's 32 changed to 16; ZAL1's sparse-only family flipped). Neither amend was a real error: both were the plants.
- **Real amends: 1, wording.** The stock note said "added since 7 Dec", but D14.445 was added late on 7 Dec. It now says "since the 7 Dec holds", in decisions.jsonl and notes.tsv.
- **Last dry run:** `would write (add --write): 0 folded in (), 0 already in the chain, 107 held back, 0 edits, 0 pages opened, 0 problems`
- **Budget:** 5-hour window 82 % used at the start and 84 % before the commit (MEASURED, `token_counter.py limits --probe`); weekly window 22 % (MEASURED); the verifier used 149,535 tokens in 27 tool calls over 4.7 min (MEASURED, its task notice); this session's own use is not separately metered (ESTIMATED: under 1 % of the 5-hour window).
