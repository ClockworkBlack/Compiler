# Link 4, page 2: what should we build?, continued

Page 2 of [link 4](04-what-to-build.md), whose first page holds the question, what the link rests on and the earlier lines. Lines here continue link 4's numbering (`python3 kit/f7.py chain next 4` gives the next free IDs) and are never moved to another page.

## Data

| ID | Fact | Label | Source |
|---|---|---|---|
| D4.42 | Android's broadcast pages (read 4 Dec 2026): since API 26 apps "can't register broadcast receivers for implicit broadcasts in their manifest unless the broadcast is sent specifically to them"; an explicit broadcast is sent to its receiver, so it reaches an exported receiver with no signature-level permission in an app signed with another key. Untested on One UI Partly replaces D4.27: an explicit broadcast also works between apps signed with different keys. | [doc] (developer.android.com) | [02-verification](../research/14-gemini-measurement-gaps/02-verification.md), section L1 |
| D4.43 | Android's package-visibility page (read 4 Dec 2026): limited visibility "also affects explicit interactions with other apps, such as starting another app's service"; it names no rule for broadcasts, so a sender should declare its target in `<queries>` | [doc] (developer.android.com) | [02-verification](../research/14-gemini-measurement-gaps/02-verification.md), section L1 |

## Logic

| ID | From | Therefore |
|---|---|---|
| L4.16 | D4.42, D4.43, D4.27, D4.29 | The status feed (f7.status@1) can use an explicit broadcast between apps signed with different keys, with `<queries>` declared; one key for every F7 build is a convenience, not a need. A certificate pin guards against an uninstall and reinstall under the same package name, which is less than D4.29 claims, since Android already refuses an update signed with another key [inferred] |

## Conclusions

| ID | From | Conclusion | Status |
|---|---|---|---|

## Settings: what can be changed without building anything

| ID | Setting | Where | Effect | State | From |
|---|---|---|---|---|---|

## Builds: what could be made, and what would prove it

| ID | Build | Rests on | Proof | Status |
|---|---|---|---|---|

## Where the detail is

| ID | Topic | Read | What is there |
|---|---|---|---|
