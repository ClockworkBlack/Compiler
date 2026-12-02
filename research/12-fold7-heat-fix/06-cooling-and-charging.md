# The phone's body, posture, room, coolers and charging

The settings in the other files lower the heat the game makes. This file is about getting heat out of the phone, and about not adding any from the charger.

Nothing here has been measured on a Fold 7 with this game. Each section says what is measured elsewhere and what the proof plan has to test ([08-proof-plan.md](08-proof-plan.md)).

## 1. What the Fold 7's body can do

| Fact | Source |
|---|---|
| No vapor chamber. Samsung replaced it with a graphene sheet of more than twice the area; teardowns show a graphite film, a small thermal pad and an air gap between the sheet over the chip and the aluminium frame. Folds up to the Fold 6 had a vapor chamber | Samsung's head of product planning to T3, July 2025; two teardowns (PhoneRepairGuru; JerryRigEverything as reported by Gizmochina and Notebookcheck) |
| 4.2 mm thick open, 8.9 mm closed | Samsung |
| The heat sits in the top third, on the camera side near the hinge. Open, the inner screen over the chip passed 40 °C in about 80 seconds and the heat stayed mostly in that half over ten minutes, spreading slowly. Folded, the cover glass over the chip gets as hot as the back (42.1 against 42.5 °C) | Tom's Guide thermal camera, August 2026; Notebookcheck surface grid (22 °C room, bottom row 29 to 30 °C; fold state not stated, most likely folded) |
| From a cool start in a normal room it keeps 45 to 67 % of its first-loop speed after a 20-minute stress test | HotHardware 45.4 %, Notebookcheck 51.5 %, Tech Advisor 52 %, Android Headlines 55.3 %, SlashGear 64.3 %, Smartprix 66.9 % |
| In a warmer room one reviewer saw 22 % (one run, room temperature not stated) | Tech Advisor, July 2025 |
| Samsung slows the phone while its outside is only 40 to 43 °C | Notebookcheck, Android Headlines, SlashGear |
| The same half also holds one battery cell, the USB-C port and the wireless charging coil | iFixit teardown coverage; Samsung's wireless charging instructions |

Two readings follow.

First, heat is a fixed limit of this body. No Samsung update in the firmware notes read (May to November 2026) mentions heat, and none should be waited for.

Second, falling to about half is normal for this chip in a thin phone, not a fault of this unit. A Galaxy S25 Ultra, which has a vapor chamber, fell from about 6,200 to around 3,000 points in one stress test (a OnePlus 13 held nearly 4,500). An Oppo Find N5, a foldable with a vapor chamber, kept 55 to 56 %, beside the Fold 7's 51.5 to 55.5 % in the same two labs. Samsung keeps the skin cool and pays with speed. In two labs the Fold 7 sustains 10 to 16 % less than the S25 Ultra.

A cool outside does not mean an unthrottled chip: an open Fold 8 lying on a mat read 36 °C outside while its internal sensor rose from 35 to 45 °C and its score fell to 51 %. Judge every step by the thermal status, headroom and clock caps in the log, not by touch.

This game on Samsung phones, measured by a sibling runner project (DroidPlay Core):

| Phone | Run | Result |
|---|---|---|
| Galaxy S25 Edge (same chip, slab, vapor chamber) | 15 minutes standing in Kokiri Forest, from thermal status 0 and a battery at 30 °C or less, one run per setting | 21.0 to 30.0 fps by build and render scale; the GPU's thermal cap fell to 660–1,050 MHz within minutes |
| Galaxy Z Fold 8 (book-style foldable, graphite cooling, newer chip) | 13-minute forest route from a cool start; cooler use not stated | thermal status 2 within 2 minutes and 3 to 4 later; it still held 29 to 30 fps there with reduced settings |

The S25 Edge figures are an upper bound for a Fold 7. Nobody has published minutes 15 to 30 of this game on any Samsung phone.

Real games at capped frame rates run cooler than stress tests. After an hour of Genshin Impact at maximum settings one reviewer measured 38.4 °C at the hottest spot, against 43.4 °C after the 20-minute stress test.

## 2. Room

Room temperature decides how long the phone lasts: its skin temperature is the room's temperature plus a fixed rise per watt. Each degree of room heat removes about 0.2 W of what the phone can hold ([07-power-budget.md](07-power-budget.md)).

- Play in the coolest room available, out of sun.
- Write the room temperature into every test record, or runs cannot be compared.

## 3. Posture

**What is measured.** Only one folded-against-open comparison exists for a Samsung Fold, and it has pictures, not scores. On a Vivo X Fold 3 Pro, unfolding raised the worst stress-test loop by 33 % and halved the temperature rise (one run each, a different design).

**What follows from the heat pictures.** Folded, the chip's half is pressed against the other half, and after a long load the cover glass over the chip is as hot as the back: both outer faces are radiators, and both are where hands go. Open, both faces of the chip's half reach air and the other half stays cool to hold. The estimate in [07-power-budget.md](07-power-budget.md) is that open sheds about the same to a little more in still air (3 to 4 W against 3.3 W, with an error of a third or more), gains more from a fan, and cools down between runs about twice as fast.

**What it costs.** The main screen has 2.1 times the cover screen's area: about 0.1 to 0.4 W more at the same brightness. In the 1 December log the main screen's display mode also read 120 Hz where the cover screen had followed the game down to 30 Hz (the log reports the mode, not the panel's actual scan, so this is an upper bound).

**What to do until the A/B test has run:**

- Stand the phone open on a stand, or as a tent, with a separate controller. Keep hands, case, table and controller clamp off both faces of the camera-side half. If you play folded, keep fingers off the top of the cover screen as well as the back.
- A telescopic controller that grips the open phone clamps the top edge of the camera half and covers its back: that is the hot spot. Prefer a stand.
- Brightness matters more than which screen: the cover screen is about 0.35 W at 200 nits and 1.2 W at 700; the main screen about 0.6 W and 2.1 W (scaled from other Samsung panels, not measured here). That is about 0.9 W on the cover screen and 1.5 W on the main screen between 200 nits and the manual maximum. Turn Adaptive brightness and Extra brightness off and set the slider near the middle, on both screens.

The posture test is run D in the proof plan, after the three settings runs: same scene, same room, 15 minutes folded and 15 open, order A B B A, each start at headroom 0.70 or less.

## 4. Case

Take the phone out of its case for play and for cooling down. The evidence is mixed: on a Galaxy S26 Ultra an ordinary case and a rugged case both scored about 20 % below a thin vented one in a 20-minute stress test, while older tests found ordinary cases changed nothing. Samsung's own advice for a hot phone is to remove the case.

## 5. Coolers and fans

| Option | Evidence | Verdict for this phone |
|---|---|---|
| Peltier (thermoelectric) cooler on the back glass | The only accessory with measured sustained gains, all on other phones: ROG Phone 9 Pro (same chip family) 63 % to 98.5 % stress-test stability; ROG Phone 8 Pro 77–79 % to 91–93 %; a Pixel 8 from 43–44 °C to 31 °C with no frame-rate gain. The ROG figures include a performance mode that only unlocks with the cooler attached. Two Samsung reports cut the other way: a Galaxy A54 owner's clip-on cooler held the phone at status 3 instead of 4, and a Galaxy S24 Ultra owner still saw 366 MHz GPU with a cool battery, with the cooler not over the chip | Worth one purchase and one test, placed over the chip. Expect less than the ROG figures. Nobody has measured one on a Fold 7 |
| A desk fan across the open phone | A lab note on another thin foldable: a little airflow "restored some performance". Not measured here | Cheap; test it as its own arm |
| Fan-only clip coolers | Unmeasured on this phone. The only fan tests on this chip are of fans built into a phone, which changed stress results within the margin of error; heatsink-and-fan mods on other phones reached 90 to 99 % stability | Unproven. A desk fan tests the same idea for nothing |
| Passive "cooling" cases | A passive vapor-chamber case did nothing measurable | Skip |

Fitting a cooler to the Fold 7:

- Folded, the phone (72.8 mm wide) fits clip coolers, but its camera bump of about 5 mm probably stops a clip cooler lying flat over the chip. Open (143.2 mm), no clip fits.
- The phone has no magnetic ring for accessories, so a magnetic cooler needs one of two mounts, both untested here: the cooler's adhesive metal ring on the bare back glass beside or just under the camera bar (such rings are reported to peel off the Fold's matte glass), or a magnetic case (which insulates, goes against section 4, and sets the ring lower than the hot spot). Find the hottest patch by touch or with an infrared thermometer after five minutes of load.
- Use a cooler that only cools, not one that also charges the phone wirelessly. Take a metal ring or the cooler off before any wireless charging.
- Never mount anything on either screen. Samsung says not to press on the main screen, and documents magnets confusing fold sensors on the Z Flip; check the Fold's screen switching still works with the cooler on.

Risks, all with a source:

- **Condensation.** One reviewer found the gap between a Peltier cooler and the phone "dripping wet" after two stress tests. A strong cooler pulled an S25 Ultra's reported temperature to 10–13 °C, below the dew point of an ordinary room. Run the cooler in its low or smart mode so the glass stays near room temperature; stop if any moisture appears.
- **Power.** Do not power the cooler from the phone: one test saw 5 % of a phone's battery go in two minutes. Use a wall adapter or a power bank.
- **Cold battery.** Never pre-chill an idle phone and never charge a chilled one. Lithium cells must not be charged below 0 °C.
- **Fridge, freezer, ice.** Do not. Moisture condenses inside the phone.

Most cooler numbers in shops (0 °C in 30 seconds, a 40-degree drop) describe the cold plate, not the chip.

## 6. Charging

A 30-minute session needs no charger: the Fold 7's battery holds about 17 Wh, and 30 minutes even at 8 W uses under a quarter of it. Charging puts heat into the same half as the chip, and Samsung lists "using demanding apps while fast charging" as a cause of heating.

**The rule: charge earlier, unplug, start when the battery is at 35 °C or less.** A Galaxy S25 Ultra's battery peaked at 35.3 °C during a full fast charge (room temperature not stated), so a phone just off the charger is already at the start limit. The Fold 7's own figure after a charge, and how long it takes to settle, are not published: measure them once. Unplugged is the only state proven to add no heat.

Never play on a wireless charger. It is the hottest way to charge, and the Fold's coil sits in the chip's half.

If the phone must stay plugged in:

| Way | What it needs | Notes |
|---|---|---|
| **Battery protection, Maximum, 80 %** (Settings › Battery › Battery protection) | Start at or above the limit, on a wall charger | Samsung: after the limit "the device runs directly on charger power"; charging restarts 2 % lower. No game or charger condition. The phone is then fed through its ordinary charging converter, whose losses stay in the phone, and one Galaxy S24 owner reported more heat at the limit. Unmeasured: a fallback, not an equal of unplugged |
| **Pause USB PD charging when gaming** (Gaming Hub › More › Game Booster) | A USB PD charger with PPS rated 25 W or more, battery at 20 % or more, an app Samsung classes as a game, and a phone that is not overheating | One owner reports that adding a sideloaded app to Gaming Hub by hand is not enough ("it says it isn't a game"); Good Lock's Game Booster+ › Game category settings is the way to class it, but nobody has shown the pause engaging for an app classed that way. No Samsung page names the Fold 7 for this feature. It does not disconnect the battery: it steers the charger so the battery current stays near zero, and the phone keeps saying "charging". It cannot be combined with the charge limit |

No published test gives temperatures for playing on battery against charging against bypass on a Samsung phone. Only power was measured: on a Galaxy S22+ the charger's draw fell from about 18 W to about 6 W with bypass on. The proof plan has a three-way test (run G): unplugged, plugged with the 80 % limit holding, and plugged and charging. Pause USB PD is not in it, because it needs the app classed as a game first.

Limits for safety and battery life: Samsung states an ambient range of 0 to 35 °C. In Samsung's battery driver for this chip (Galaxy S25+ table) charge current is cut from a skin estimate of 38 °C, the charge voltage drops at a battery temperature of 42 °C, and charging stops at 50 °C. Keep the battery under 40 °C in play.

## 7. In order of worth

| Step | Cost | Confidence it helps | Measured on a Fold 7? |
|---|---|---|---|
| Start cool, unplugged, case off | free | high | only the hot start was: the 1 December session (charging and case state are not in that log) |
| Cool room, out of sun | free | high (one reviewer: 52 % against 22 %) | yes, by a reviewer |
| Brightness near the middle, Extra brightness off | free | medium (about 0.9 to 1.5 W between 200 nits and the manual maximum) | no |
| Open on a stand, hands off the camera half | free, or a stand | medium | no |
| Desk fan across the open phone | small | medium | no |
| Magnetic Peltier cooler by the camera bar, powered from the wall, low mode | about the price of a game | medium to high, with the risks above | no |
| Fan-only clip cooler | small | unknown: not measured on any phone like this one | no |
| Passive cooling case | — | low | — |
