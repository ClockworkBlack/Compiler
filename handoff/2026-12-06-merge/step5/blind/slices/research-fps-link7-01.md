# research/fps, link 7: what to expect, the experiments, and the adaptive caps

> A frozen copy of the rows below, taken on 6 Dec 2026 so that folds running at the same time do not move them. The slice's meta block and notes are in `chain-inbox/2026-12-04-queue/research-fps-link7-01.md`.

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| XWL5 | Build 4's Automatic settings would hold 20 fps on this phone at thermal status 0: its warm rule fires on a GPU cap under 85 % of the highest seen (XWD2), and Samsung's cap sits at 900–967 MHz (75–81 %) from headroom about 0.76 (RD9). In run E that was Link's house at 29–30 fps (RD31). Its headroom line, 0.85, falls between this phone's light (0.83) and moderate (0.90) lines (RD1) and is not the problem; the cap-share rule is. Keep it off (C6.4) until that rule is changed or tested on this phone. | XWD2, D6.23, C6.4 | link 6: C6.4 (a reason beyond run A for keeping it off) |
| XWL1 | "Start cool" makes a run valid but does not keep the bare phone cool: from headroom 0.70 the game reached status 2 in 35 s and status 3 in under 3 minutes, and held it for the rest of a roughly 30-minute run (RD18–RD20, staged). So the reports' "30 in interiors and light scenes is likely from a cool start" (FPS 01 and 03, bottom lines) no longer holds on the bare phone (Link's house 21.9 fps, RD21); moving air or a cooler is what held 30 there (RD31). Same finding as XVL3 in this queue. | XWD5, D5.6, C5.4, C7.1 | link 5: contradicts C5.4's "30 in light scenes (likely)" (the chain line is older); link 7: C7.1 |
