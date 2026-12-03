# Link 5: the phone's own logs: heat is the limit

**Question.** On 1 December the owner ran Ocarina four times and one session ran at 3–5 fps. Why?

**Rests on:** C3.1. **Leads to:** [link 6](06-ocarina-picture-and-build.md), [link 7](07-thirty-fps-floor.md), [link 9](09-next-data.md). This is the first link built on the phone's own measurements, and it overrules links 1–4 where they disagree.

**Read in full:** [report 12](../research/12-fold7-heat-fix/README.md), then its files 01 to 08 in number order; sources in [evidence/](../research/12-fold7-heat-fix/evidence/README.md).

## Data

| ID | Fact | Label | Source |
|---|---|---|---|
| D5.1 | The phone runs Android 16 (SDK 36) with Qualcomm driver 512.800.39 (`0x80320027`), not Android 17 | [F7] | 12, section 9 |
| D5.2 | The four sessions of 1 Dec started at thermal status 2, 2, 3 and 4. None started cool | [F7] | 12, section 2 |
| D5.3 | The system allowed the GPU, of its 1,200 MHz: 443–967 MHz at status 2, 389–660 at status 3, 160–222 at status 4 | [F7] | 12, section 2 |
| D5.4 | Frame rates: 08:05 (status 2 to 3) light scenes 29.7, open scenes 17.7; 23:20 (status 3) light 15.0, open 8.6; 23:30 (status 4) 3D scene 3–5. Menus held 27.7–30.2 at every status | [F7] | 12, section 2 |
| D5.5 | At 23:30 the 3D frame time equalled the GPU's busy time: 285–305 ms at 160 MHz | [F7] | 12, section 2 |
| D5.6 | From a start at status 2 the phone reached status 3 after 4.7 minutes of play | [F7] | 12, section 2 |
| D5.7 | Two and a half minutes of throttled play did not bring the phone out of status 4 | [F7] | 12, sections 2 and 6 |
| D5.8 | The Fold 7 has no vapour chamber. In ten published stress runs it kept 45–67% of its first loop after about 20 minutes (median about 52%), and 22% once in a warmer room | [vendor], [F7] (reviewers' phones) | [FPS 02](../research/fps/02-fold-7-heat-power-and-samsung-limits.md) |
| D5.9 | The body sheds an estimated 3–4 W; the chip can make 14–17 W | [inferred] | [12/07](../research/12-fold7-heat-fix/07-power-budget.md) |
| D5.10 | Estimated draw: menus 1.6–2.1 W; a 20 cap outdoors 3.6–5.6 W; 30 outdoors about 10 W or more | [inferred] | 12, section 5 |
| D5.11 | One compile thread used 29% of the app's CPU time all session; 1,930 of 3,469 pipelines were made; 7.6 GiB went into compressed swap in 150 s | [F7] | 12, section 3 |
| D5.12 | Android closed the 22:23 session for memory during its first save load | [F7] | 12, section 2 |
| D5.13 | Up to v0.3.54 the runner asked for the GPU's highest clock in every scene; upstream turned that off on 30 Nov (PR 710), having measured 832 against 342–443 MHz at the same 30 fps on another phone with this GPU | [doc], [8E] | 12, section 3 |
| D5.14 | On a Galaxy S25 Ultra's thresholds, Samsung's light and moderate lines sit at headroom 0.83 and 0.90 | [8E] | 12, section 7 |
| D5.15 | Thermal Guardian moves a threshold by 2 °C at most; the phone was about 4 °C past its severe line | [vendor], [inferred] | [12/05](../research/12-fold7-heat-fix/05-samsung-settings.md) |
| D5.16 | A Galaxy S25+ logged this app's CPU held at 1,996 / 1,958 MHz at thermal status 0 | [8E] | 12, section 3 |
| D5.17 | A One UI update cannot be undone, and a new driver empties Banana Native's pipeline cache | [doc] | STATE, the phone |

## Logic

| ID | From | Therefore |
|---|---|---|
| L5.1 | D5.2, D5.3, D5.4 | The frame rate followed the clock the system allowed, and the system set that clock from heat. The logs measured a hot phone, not the game and not the build |
| L5.2 | D5.5 | The scene is GPU-bound: 285–305 ms at 160 MHz is about 40 ms at 1,200 MHz, so the same scene on a cool phone would run at about 20 fps |
| L5.3 | D5.6, D5.7 | Heat builds in minutes and does not clear while playing. Only the start state can be controlled, so a session must start cool and a run that starts at status 2 or more shows nothing |
| L5.4 | D5.8, D5.9, D5.10 | Light scenes fit the body's budget; 20 fps outdoors sits at its edge and needs moving air or a cooler for 30 minutes; 30 fps outdoors does not fit |
| L5.5 | D5.11, D5.13 | The runner adds heat it can avoid: background compiles beside the game and a forced top GPU clock. A one-off warm-up and a clock floor that follows the frame remove both |
| L5.6 | D5.14 | A frame cap that steps down at headroom 0.85 acts after Samsung has already started cutting; step at 0.80 until this phone's thresholds are read |
| L5.7 | D5.15 | No Samsung setting lifts the limit |
| L5.8 | D5.1, D5.17 | Advice that assumed Android 17 does not apply, and updating mid-testing would destroy the baseline |

## Conclusions

| ID | Conclusion | Status |
|---|---|---|
| C5.1 | **Start cool, every session.** A run that starts at thermal status 2 or more is void. Never test back to back. Measure unplugged | Holds; a standing decision |
| C5.2 | Keep GPU clock up off; in the F7 build the clock floor follows the frame | Holds; unmeasured on a cool phone (O9.5) |
| C5.3 | The heat step sits at headroom 0.80 for now | Provisional until O9.1 |
| C5.4 | Ocarina targets: 30 in light scenes (likely, unproven); 20 outdoors (needs airflow or a cooler); 30 outdoors no | Unproven on the phone; refined in C7.1 |
| C5.5 | Do not update to One UI 9 until a cool-start baseline exists | Holds |
| C5.6 | Proof is one logged session per step, read with `f7 heat log`; run A (a cool start) comes first | Open: O9.2 |

## Changed by later links

Nothing yet. Every conclusion here waits on the first cool-start log.
