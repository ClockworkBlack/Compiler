# The runner's upstream source went offline: what that means for the public downloads

Staged 22 December. Not yet part of the chain.

| ID | Data | Label | Source | Belongs to |
|---|---|---|---|---|
| MCD36 | `skuza-oss/vodka` stopped answering on GitHub on 22 Dec, between the runner builds of 17:55 and 18:31 UTC. The 56 public `f7-runner` prereleases of Compiler name it, in their SOURCE.txt, as part of their source. A copy is in the owner's private repository; the source holds title material and stays out of Compiler | [doc] | The builds' logs, `git ls-remote`, the releases' SOURCE.txt, read 22 Dec | link 4 |

| ID | Logic | From |
|---|---|---|
| MCL16 | The public downloads now point at source nobody can fetch. GPL-3.0 section 6(d) keeps whoever offers the program bound to keep its source available, wherever it is hosted. A reading of the licence's text, not legal advice | MCD36, D4.23 |

| ID | Open | Needs | Expect |
|---|---|---|---|
| MCO11 | **Answered 22 Dec 22:38 UTC: drafts** (Compiler run 51188410926; all 56 hidden, nothing deleted; the old build copies stay). It asked: the owner chooses: turn the 56 runner releases into drafts (hidden from others, nothing deleted, reversible) and publish later ones the same way; or keep them public and find a complete public source | The owner's word | Drafts: the owner still downloads them signed in; the app fetches no runner by itself, so nothing on the phone changes |
