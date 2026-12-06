# research/13-wine-proton, link 10: Samsung DeX with GameNative

> **Slice:** `research-13-wine-proton-link10` · **Prefix:** `XK` · **Sections:** 1 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 2 data lines
>
> **Folded into the chain on 5 Dec 2026:** XKD1 is chain D22.41, XKD2 is D22.42 and XKL1 is L22.13. Nothing left out.

DeX is not in the chain as a way to play: on a Galaxy S25 Ultra in DeX, GameNative with Turnip ran older, lighter PC games well, but One UI 8's rebuilt DeX stops a controller's analog sticks as soon as the phone's own screen turns off, a bug fixed in One UI 8.5. The owner's phone is on One UI 8.0, so a controller in DeX should be expected to lose its sticks with the phone's screen off; both facts come from press reports on another phone and are unchecked.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 20. Samsung DeX with Wine apps | [research/13-wine-proton/02](../../research/13-wine-proton/02-open-questions-answered.md), section 20 | XKD1, XKD2 | D10.4 (the phone's One UI 8.0 build) |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| XKD1 | On a Galaxy S25 Ultra (same chip) in Samsung DeX, GameNative with Turnip ran older and lighter PC games well (Android Authority, 14 Aug 2026). | [8E] | report | [research/13-wine-proton/02](../../research/13-wine-proton/02-open-questions-answered.md), section 20 | link 10; DeX is a usable desktop for GameNative on this chip, not a performance gain |
| XKD2 | One UI 8's rebuilt DeX stops a game controller's analog sticks as soon as the phone's own screen turns off, while keyboard and mouse keep working; Samsung fixed it in One UI 8.5 (press report, Galaxy S25-series). | [8E] [report] | report | [research/13-wine-proton/02](../../research/13-wine-proton/02-open-questions-answered.md), section 20 | link 10; the owner's One UI 8.0 (D10.4) predates the fix |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| XKL1 | On the owner's One UI 8.0, GTA V in DeX with a controller should keep the phone's own screen on, or use keyboard and mouse, until the phone is on One UI 8.5 or later; that update is held back by STATE.md's do-not-update rule [inferred]. | XKD2, D10.4 | link 10 |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

None.
