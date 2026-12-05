# research/pool, link 18: what makes the source pool flag a change

> **Slice:** `research-pool-link18` · **Prefix:** `NT` · **Sections:** 1 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 1 of 1 data lines (marked `src` or `repo`)

The section lists what lands under "Needs a look". The one fact that bears on a chain line is the rule for Banana Native's new signing key, re-read in `research/pool/registry/rules.yaml`: it watches Banana Native's releases, tags and pull requests for words such as "signing key", "applicationId" and "reinstall", and points at open item 9 (the backup before the key change, L3.23). The rest of the section is a description of the tool's triggers.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| What "Needs a look" means | [pool/README](../../research/pool/README.md), "Needs a look" | NTD1 (the other triggers are method: the tool's 17 rules each name the STATE item they could overturn) | D18.3, L3.23 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| NTD1 | The pool's rule `signing-key` reads Banana Native's releases, tags and pull requests for the words signing key, new key, signature, keystore, package name, applicationId, reinstall and uninstall, and flags a match under "Needs a look" with open item 9 (back up saves and export the pack first) (`research/pool/registry/rules.yaml`, lines 74–78, read 4 Dec 2026) | [doc] | repo | [pool/README](../../research/pool/README.md), "Needs a look" | link 18; a watch for D18.3 (the next release installs as a new app under a new key) and L3.23 (the backup is due before about 12 Dec) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

None.
