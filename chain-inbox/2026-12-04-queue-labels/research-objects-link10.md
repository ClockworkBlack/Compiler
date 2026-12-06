# research/objects, link 10: the Fold 7 and its Galaxy S25 relatives as Banana Native sees them

> **Slice:** `research-objects-link10` · **Prefix:** `KW` · **Sections:** 2 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 3 of 6 data lines (marked `src` or `repo`)

The most important finding: a Galaxy S25's Banana Native log (attached to issue #248, System driver `0x80320040`, build `f61dec9117` of 26 Mar 2026) shows the same CPU cap pair as this phone, 1,996 / 1,958 MHz, at thermal status 1 with headroom 0.92, about 12 s into the run, after a status-1 reading with both clusters at full clock (KWD2): a second phone of the family capped at the same row. The same log has no pipeline libraries, no mesh shading, 32 push descriptors, no placed maps and 11,113 MiB of MemTotal (KWD1). A contributor's own Fold 7 (SM-F966W, Android 16) reported 10.9 GiB of RAM to Banana (KWD3). The rest of section 8 is held (the owner's driver D6.4, the heat cuts D5.3, the compile times D6.10) or staged (the carrier Fold 7's `0x80320040`, XZD21); Game Booster's per-game settings rest on secondary sources (KWD5).

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 8. Fold 7 specifics | [objects/03](../../research/objects/03-settings-profile.md), section 8 | KWD1, KWD2, KWD4, KWD5; the 10.9 GiB as KWD3; the cache loss on a Fold 7 as KUD3; the Lon Lon kills are held (D7.11); the carrier Fold 7's driver staged as XZD21 | D6.4, D5.3, D6.10, D7.11, D18.26 |
| Samsung and the Fold 7 | [objects/sources](../../research/objects/sources.md), "Samsung and the Fold 7" | KWD3, KWD6 | — |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| KWD1 | The log attached to Banana issue #248 (Galaxy S25, Android 16, v0.3.20, System driver): Qualcomm driver `0x80320040`, build `f61dec9117` dated 26 Mar 2026, compiler E031.47.18.50, Vulkan 1.3.284; `graphics pipeline libraries: not on this device`, no mesh shading (mesh draws through compute), `push descriptors yes (32)`, placed maps not advertised, MemTotal 11,113 MiB | [8E] (Galaxy S25) | src | [objects/03](../../research/objects/03-settings-profile.md), section 8 | link 11; adds to D11.14 (`f61dec9117` is One UI 8.5's build), D11.13 |
| KWD2 | The same #248 log: the overlay's throttle line read thermal status 1, headroom 0.78 with CPU caps at full (3,532 and 4,473 MHz), then about 12 s into the run status 1, headroom 0.92 with caps of 1,996 / 3,532 and 1,958 / 4,473 MHz (a red throttle dot) | [8E] (Galaxy S25) | src | [objects/03](../../research/objects/03-settings-profile.md), section 8 | link 5; adds to C5.13, D10.51 |
| KWD3 | A Banana contributor's Galaxy Z Fold 7 SM-F966W (Android 16, API 36, Adreno 830) reported 10.9 GiB of RAM and a 2184×1968 screen to Banana Native, with Turnip Mesa 26.2.3 as its driver (Pokopia work, PRs #216, #218 and #219, November 2026; PR descriptions read through the forge) | [F7-other] (a contributor's SM-F966W, not the owner's) | src | [objects/sources](../../research/objects/sources.md), "Samsung and the Fold 7" | link 10; adds to D3.10 (the 10.9 GiB) |
| KWD4 | The Fold 7's cover screen is 2520×1080 (21:9) and pillarboxes Banana's 16:9 picture, as the inner screen's 2184×1968 letterboxes it; whether folding mid-run causes glitches is untested (one unfold in the 1 Dec log re-made the swapchain with no error line: TDD22; the picture is unrecorded) | [doc] | report | [objects/03](../../research/objects/03-settings-profile.md), section 8 | link 10; adds to D18.26 |
| KWD5 | Samsung's Game Booster in One UI 8.5 and 9 can set per-game resolution, frame rate and Frame Booster (SammyGuru and Technastic, secondary sources); nobody has tested it with Banana Native | [report] | report | [objects/03](../../research/objects/03-settings-profile.md), section 8 | link 10; adds to D5.47 |
| KWD6 | No Banana Native record the folder found (PRs #216, #218, #219, #220, #268, #280, #412, issue #177, PR #659) gives a Fold 7's Qualcomm driver version, as of 2 Dec 2026; the Fold 7 work in them ran on Turnip or names no driver | [doc] | report | [objects/sources](../../research/objects/sources.md), "Samsung and the Fold 7" | link 11; adds to D6.4 (only the owner's logs give `0x80320027`) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| KWL1 | A Galaxy S25 on another driver build shows the same 1,996 / 1,958 MHz pair at a low thermal status that this phone showed at status 0; with the pair a row of Samsung's S25 limiter table, this supports a Samsung policy applied to the app rather than heat, as C5.13 holds, now seen on a second phone of the family | KWD2, C5.13, D10.51 | link 5 (C5.13) |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

- KPD7 (slice research-objects-link6-01) says issue #248 carries no log; its log is an attachment of the opening post, read here (KWD1, KWD2).
