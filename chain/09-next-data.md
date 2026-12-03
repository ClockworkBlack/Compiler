# Link 9: the next data, and what each piece would move

**Question.** Where does the chain stop today, and which measurement moves it forward?

**Rests on:** every link. The current facts and the full open list are in [STATE.md](../research/STATE.md); this page ties each open item to the conclusions it would confirm or overturn. When one of these is answered, add the answer as data to its link, redo the logic that used it, and update STATE.md in the same commit.

## Open items

| ID | The missing data | How to get it | It decides |
|---|---|---|---|
| O9.1 | The phone's own heat thresholds, read cool | `python3 kit/f7.py doctor` and `adb shell dumpsys thermalservice` (5 minutes) | C5.3, C5.7: whether the heat step at 0.80 and the start check's marks (headroom 0.70, battery 35 °C) fit this phone (L5.9); read the rested values too ([report 12's proof plan](../research/12-fold7-heat-fix/08-proof-plan.md), section 2) |
| O9.2 | One logged Ocarina session from a cool start (run A), on build 4 with Automatic settings off | [The proof plan](../research/12-fold7-heat-fix/08-proof-plan.md) | C5.1, C5.4, C5.6, C5.9, C6.1, C6.4, C7.1: the first number that is the game's and not the heat's |
| O9.3 | The flicker A/B at two fixed spots | [banana/README.md](../banana/README.md), "Testing the flicker" | C6.3, C6.5: whether Keep cave walls stays on by default (two spots and a rule, L6.9), and what the build after the A/B adopts |
| O9.4 | GTA V Enhanced's first start | [ENHANCED.md](../kit/wine/ENHANCED.md), steps 3–5 | C8.4 and C7.7, then C7.3: the first GTA V frame rate on this phone; it also shows the start-up check the probe cannot see (L8.6) |
| O9.5 | Whether Samsung holds the app's CPU near 2.0 GHz on a cool phone, and what the GPU clock floor costs there | The first two minutes of run A's log | C5.2, L7.9 |
| O9.6 | The kit's remaining floor-test gaps (checked 3 Dec): 2 and 4 partly closed; 3 and 5–9 open | [FPS 07](../research/fps/07-proving-a-30-fps-floor.md), section 3 | C7.6 (L7.11): how far a verdict can be trusted |
| O9.7 | Whether Valve's Steam client shows a Legacy CD key once the game is installed there, after a file check and a restart if not (L8.13); if not, Steam Support's answer; whether to file the two GameNative reports and send patch 0001 to Wine | The owner | C8.2, C8.3 |
| O9.8 | Cool-down time, folded against open, a fan or a cooler, the GPU work per frame outdoors on a cool phone | Runs after run A ([report 12](../research/12-fold7-heat-fix/README.md), section 8) | C5.4, C5.10, C7.1: whether 20 outdoors holds for 30 minutes, and how long to cool between runs |
| O9.9 | NFL Street Reborn and Ship of Harkinian have never run on the phone | `f7 nfl prepare`, then Dolphin 2609b or newer | C1.3, C7.4 |
| O9.10 | Rockstar's launcher on Wine 7014, without the container-wide `WINEDLLOVERRIDES`; then one run with `WINE_F7_SERVICE_FEX=inherit` | [kit/wine/README.md](../kit/wine/README.md), the install steps | C8.5, L8.11: whether 0010 works and the override can go, and whether the service needs 0008; it comes before any lean build |
