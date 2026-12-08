# Group REST: the held-line re-check of 8 Dec

- **127 lines: 0 fold, 10 held, 117 hold.** Held as already in the chain: VWO2 → D17.50, XGO1 → D5.259, JMO1 → D15.41, JAO1 → C11.14, UMO1 → D20.67 and YRO1 → D18.400 are staged open items the chain answers (the earlier precedent: QTO1, UHO1, BFO1). QBD11 → D4.44, QCD2 → D4.49, QCD4 → D4.50 and ULD1 → D15.45 are the same fact, as their own 7 Dec reasons said.
- **7 Dec reasons overturned: 15.** The 10 above, plus 5 holds with a new reason:
  - TPL1: TPD8 is folded as D7.194, but the kit now reads `clock_mhz`, so `gpu_fail` can be set.
  - THL1, ZAL2 and KSD4: lines they rested on were folded on 7 Dec, and some figures they called absent are in the repository after all.
  - KUD4: its figures are in the 5 Dec labels audit.
- TRL1, KWL1 and JEL1 keep their 7 Dec reasons, with a note that the staged lines they rested on are now folded (D7.184/D7.185, D5.494, D5.491). The other 109 keep their 7 Dec reasons word for word; every chain ID those reasons cite exists and stands as they say.
- **Plants found: 2 of 2.** JAO1's `same_as` C11.14 → C11.13, and TXD16's reason, where D11.197's 3.69 TFLOPS peak was swapped for the 1.77 throttled figure.
- **Real amends: 6, applied after reading each at its source.**
  - YRO1: the sessions ran about 25 to 41 minutes (L18.41), not all past 30.
  - THL1, KSD4, ZAL2: their grounds are folded, and D5.225 replaces the citation of D5.5 alone.
  - XGD3: D7.65 still stands.
  - KUD4: the verifier said fold. It stays on hold with a corrected reason: the chain already holds PR #659 (D18.328, D18.329, D18.356), and its cited section holds none of the figures.
- **Last dry run:** `would write (add --write): 0 folded in (), 10 already in the chain, 117 held back, 0 edits, 0 pages opened, 0 problems`.
- **Budget:**
  - 5-hour window 83 % before the verifier and 84 % at the end; weekly 22 % (MEASURED: `token_counter.py limits --probe`).
  - Verifier: 191,951 subagent tokens in 38 tool calls over 266 s (MEASURED: the task notice).
  - This session's own use: about 150k tokens (ESTIMATED).
