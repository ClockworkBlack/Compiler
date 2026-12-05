# research/pool, link 10: what the source pool reads, and what it cannot

> **Slice:** `research-pool-link10` · **Prefix:** `NS` · **Sections:** 1 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 4 of 6 data lines (marked `src` or `repo`)

The pool reads Samsung's firmware listing for the SM-F966U1 (regions XAA and USC) every day, as a watch on the update the project holds back (C10.1), and Steam's news for both GTA V editions. Five whole sites refuse automated reading (Mesa's and Wine's GitLab, dolphin-emu.org, SamMobile, Reddit), each with what it answered on 3 Dec 2026, so facts from them stay checked by hand. The registry's project count and the five refusals were re-read in the registry; the README's counts of cited repositories, pull requests, files and pages, and its note on NFL Street Reborn's bot check, are the README's own.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| What it reads | [pool/README](../../research/pool/README.md), "What it reads" | NSD1, NSD2, NSD3, NSD4, NSD5, NSD6 (the firmware the pool finds is staged as MD8, QBD10, PD15) | D10.4, C10.1 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| NSD1 | The source pool reads Samsung's firmware listing for the SM-F966U1, regions XAA and USC, daily (tier a), with the reason "do not update until a cool-start baseline exists" (`research/pool/registry/vendor.yaml`, read 4 Dec 2026) | [doc] | repo | [pool/README](../../research/pool/README.md), "What it reads" | link 10; a watch for C10.1 and D10.4: a new build shows in the digest, as F966U1UESECZK2 did (staged MD8, PD15) |
| NSD2 | The source pool reads Steam's news for GTA V Legacy (app 271590) and Enhanced (app 3240220) daily, as an update can change the launcher, activation or first start (`research/pool/registry/vendor.yaml`; rule `gtav-update` in `rules.yaml`) | [doc] | repo | [pool/README](../../research/pool/README.md), "What it reads" | link 8; adds to D8.9, D8.10 (activation) and D8.24 (Enhanced's first start) |
| NSD3 | Five whole sites refuse automated reading, as checked on 3 Dec 2026 (`research/pool/registry/settings.yaml`, `refused_hosts`): gitlab.freedesktop.org (robots.txt disallows the site; its API answered 403), gitlab.winehq.org (robots.txt disallows `/api/`; its API answers with a bot check), dolphin-emu.org (403), www.sammobile.com (a bot check, 403) and reddit.com (robots.txt) | [doc] | repo | [pool/README](../../research/pool/README.md), "What it reads" | no link: what the pool cannot watch; Mesa's merge requests, Wine's merge requests and SamMobile's firmware news stay checked by hand (Wine through its GitHub mirror, Dolphin through its GitHub tags) |
| NSD4 | The pool's registry lists 14 projects to follow closely (`research/pool/registry/projects.yaml`, 14 entries, read 4 Dec 2026), Banana Native, GameNative and its Wine daily, the others weekly | [doc] | repo | [pool/README](../../research/pool/README.md), "What it reads" | no link: the repository's own tool |
| NSD5 | Besides the registry, the pool follows about 140 other cited repositories monthly, about 230 cited pull requests, merge requests and issues, about 200 code files quoted from a branch, and checks about 930 other cited pages monthly (the README's own counts) | [doc] | report | [pool/README](../../research/pool/README.md), "What it reads" | no link: the repository's own tool |
| NSD6 | NFL Street Reborn's site sometimes answers the pool with a bot check (it did on the pool's third check, not its second); the pool then leaves it for a week | [doc] | report | [pool/README](../../research/pool/README.md), "What it reads" | link 19; the Reborn blog D19.26 cites may change unseen for a week |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

None.
