# Link 1, page 2: which route for each game?, continued

Page 2 of [link 1](01-routes.md), whose first page holds the question, what the link rests on and the earlier lines. Lines here continue link 1's numbering (`python3 kit/f7.py chain next 1` gives the next free IDs) and are never moved to another page.

## Data

| ID | Fact | Label | Source |
|---|---|---|---|
| D1.29 | The one controlled GTA V test (tarikbc/gtav-android: AYN Thor, Snapdragon 8 Gen 2, fan-cooled, GameNative 1.3.0, a custom FEX build, Legacy 1.0.3889.0, Epic copy), by the author's own later correction: every run after the first TSO-off test, the GPU-clock, pin and parking runs among them, kept TSO off by mistake (the base run is not named among them). Like for like in benchmark pass 4, one run each: TSO off 57.1 fps and 102 frames over 50 ms, TSO on 52.5 and 401, TSO on with Social Club rendering in software 55.4 and 65. So TSO off was worth +3 % to +9 %, inside the run-to-run variance of up to 10 %, and the gap in long frames went with Social Club's renderer (59 % of a core in play), not with TSO [inferred]. A pin alone gained 3 %, inside the noise: it stops the 'bad mode' (3 of 11 runs at 24-27 fps, the game's heaviest threads parked on the little cores) rather than speeding up a good run, and the clock and pin gains over the base may partly be TSO's [inferred] Partly replaces D1.9: its 'about 9%' is +3 to +9 %, inside the noise, and the TSO-off runs are named. Refines D1.10: the TSO comparison like for like. | [other] (AYN Thor, Snapdragon 8 Gen 2); [inferred] (the readings) | D1.9's own sources; [research/fps/notes/gtav-translation-stack.md](../research/fps/notes/gtav-translation-stack.md): claim translation-stack-06 (line 31), the Thor table (lines 102–105) and refinement 8 (line 184); [research/fps/notes/gtav-measurements.md](../research/fps/notes/gtav-measurements.md), gtav-measurements-23 (line 48: Social Club's renderer helper 59% of a core); [research/02-cutting-edge-fixes-build-vs-use-roadmap.md](../research/02-cutting-edge-fixes-build-vs-use-roadmap.md) lines 176 and 256; [research/fps/notes/verification/gtav-translation-stack.verify.md](../research/fps/notes/verification/gtav-translation-stack.verify.md), 'New findings' item 5 (line 45: FEX aoe4-perf6-30, the Epic copy) |

## Logic

| ID | From | Therefore |
|---|---|---|

## Conclusions

| ID | From | Conclusion | Status |
|---|---|---|---|

## Where the detail is

| ID | Topic | Read | What is there |
|---|---|---|---|
