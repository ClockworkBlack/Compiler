# research/fps, link 16: GTA V Enhanced in GameNative, the summary, and frame generation in brief

> **Slice:** `research-fps-link16` · **Prefix:** `YD` · **Sections:** 2 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 2 data lines
>
> **Folded into the chain on 5 Dec 2026:** YDD1 and YDD2 are chain D22.25 and D22.26; section 9 is cited by M22.3.

Almost all of the Enhanced note's summary is already in links 8 and 15 (the hook fix and its ARM64EC-only scope, D15.28, D15.37, D15.39, D15.41; GameNative never running Enhanced, D8.48; no CD key, D8.20; the telemetry, D7.13) or staged in the link-8 slice (XYD8, XYD9). New: the age of GameNative's default VKD3D 2.14.1 against the game, and how the game fares on x86 Linux. Nothing here contradicts the chain.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 9. Frame generation and scaling in brief | [fps/04](../../research/fps/04-gta-v-in-gamenative.md), section 9 | nothing new: LSFG, the cap rule and the counter are held, and PR #2484's rule is staged as YAD25 | D7.10, S16.8, D17.43, YAD25 (staged) |
| Summary | [fps/notes/gap-gtav-enhanced](../../research/fps/notes/gap-gtav-enhanced.md), "Summary" | YDD1, YDD2 | D15.28, D15.37, D15.39, D15.41, D8.48, D8.20, D7.13, D8.14, D13.43, D13.49, D1.10, D8.24, XYD8, XYD9 (staged) |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| YDD1 | GameNative's default VKD3D, 2.14.1, is a January 2025 release, older than GTA V Enhanced (released 4 Mar 2025); GameNative's "VKD3D 3.1" was added on 4 Nov 2026 (PR #2343) without changing the default. | [doc] | report | [fps/notes/gap-gtav-enhanced](../../research/fps/notes/gap-gtav-enhanced.md), "Summary", item 3 | link 15; adds the dates behind D8.12 and C15.4 (pick VKD3D 3.1 by hand) |
| YDD2 | On x86 Linux GTA V Enhanced works in story mode (ProtonDB gold, 421 reports; a November 2026 user finished the story); Valve rates it Unsupported on Steam Deck, SteamOS, Steam Machine and Steam Frame for its anti-cheat configuration, and story mode there starts with `SteamDeck=1 %command%`, which makes the game drop BattlEye. | [report] (ProtonDB); [vendor] (Valve's rating) | report | [fps/notes/gap-gtav-enhanced](../../research/fps/notes/gap-gtav-enhanced.md), "Summary", item 9 | link 8; the game's x86 path works, so a failure on the phone points at the ARM stack or the launcher, not the game; supports `-nobattleye` in D8.24 |

## Logic

None new.

## Open items

None new (Enhanced's first start is O9.4).

## Corrections found

None.
