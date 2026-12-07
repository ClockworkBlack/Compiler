# Link 4, page 2: what should we build?, continued

Page 2 of [link 4](04-what-to-build.md), whose first page holds the question, what the link rests on and the earlier lines. Lines here continue link 4's numbering (`python3 kit/f7.py chain next 4` gives the next free IDs) and are never moved to another page.

## Data

| ID | Fact | Label | Source |
|---|---|---|---|
| D4.42 | Android's broadcast pages (read 4 Dec 2026): since API 26 apps "can't register broadcast receivers for implicit broadcasts in their manifest unless the broadcast is sent specifically to them"; an explicit broadcast is sent to its receiver, so it reaches an exported receiver with no signature-level permission in an app signed with another key. Untested on One UI Partly replaces D4.27: an explicit broadcast also works between apps signed with different keys. | [doc] (developer.android.com) | [02-verification](../research/14-gemini-measurement-gaps/02-verification.md), section L1 |
| D4.43 | Android's package-visibility page (read 4 Dec 2026): limited visibility "also affects explicit interactions with other apps, such as starting another app's service"; it names no rule for broadcasts, so a sender should declare its target in `<queries>` | [doc] (developer.android.com) | [02-verification](../research/14-gemini-measurement-gaps/02-verification.md), section L1 |
| D4.44 | The source pool (`kit/pool`) reads every cited project, pull request, page and feed and commits what changed. Its daily run is off until the repository variable `POOL_ENABLED` is `true`, and GitHub runs scheduled workflows only from the default branch | [doc] | [pool/README](../research/pool/README.md) |
| D4.45 | The source pool's labels: [doc] for a project's own release, tag, merge or file (what the project did, not what it means for the Fold 7); [vendor] for a company's own channel (Samsung's firmware server and security bulletins, Rockstar's Steam announcements, the Android blog); [report] for an issue, an open pull request or a user's page (a claim, not checked); [lead] for press, of which only the headline was read. None is a measurement on the phone; a figure becomes [F7] only when the phone's own logs show it | [doc] | [pool/README](../research/pool/README.md), "How far to trust each line" |
| D4.46 | Dolphin's own files open with `// Copyright <year> Dolphin Emulator Project` and `// SPDX-License-Identifier: GPL-2.0-or-later`. At the pin 2,357 files under `Source/` carry GPL-2.0-or-later; others carry MIT (49), CC0-1.0 (13), MPL-2.0 (5), BSD-3-Clause (3) and Apache-2.0 (2). Refines D4.23. | [doc] | [expert/dolphin/01](../expert/dolphin/01-tree-build-contributing.md), section 10 |
| D4.47 | Dolphin's `LICENSES/` holds texts for BSD-3-Clause, CC0-1.0, GPL-2.0-or-later and MIT only, none for MPL-2.0 or Apache-2.0. `Tools/update-license-headers.sh` is stale (old three-line header, not SPDX); new third-party code goes into `Externals/` with a line in `Externals/licenses.md` | [doc] | [expert/dolphin/01](../expert/dolphin/01-tree-build-contributing.md), section 10 |
| D4.48 | DXVK is under the zlib/libpng licence: changed versions are allowed if "plainly marked as such" and the notice stays. Its tree holds `src/util/sha1/sha1.c` (public domain, OpenBSD) and `include/openvr/openvr.hpp` (BSD, Valve), and submodules (Khronos headers, MinGW DirectX headers, libdisplay-info, dxbc-spirv under MIT), each with its own licence file | [doc] | [expert/dxvk/01](../expert/dxvk/01-tree-build-contributing.md), section 8 |
| D4.49 | The expert notes' rule: every statement about Mesa, FEX, DXVK or Dolphin code is read in the pinned tree of `expert/pins.json` (Mesa `d6cc2dc2e495`, FEX `efe2bb7c6373`, DXVK `736e80bedeb4`, Dolphin `44f6a703cbf2`, verified 3 Dec 2026) by the session that writes it. Labels `[src]`, `[log]` (a hash) and `[web]` are finer splits of the FPS research's `[doc]` | [doc] | [expert/CONVENTIONS](../expert/CONVENTIONS.md), section 2; `expert/pins.json` |
| D4.50 | The expert notes mark defaults, numbers, units, flag names, variables, versions, orderings and "always"/"never" as the claims to check; where source and documentation disagree the source wins. They cite a path and a symbol, never a line number (`check_anchors.py` errors on `file.ext:NN`), end with "Not covered", and log corrections in `expert/CHANGELOG.md` | [doc] | [expert/CONVENTIONS](../expert/CONVENTIONS.md), section 2 |
| D4.51 | `expert/tools/check_anchors.py` checks that a code-span path exists at the pin, an identifier occurs in the tree, a hash is in the history, a `src=` fence is verbatim and a link resolves. It checks an identifier only if `code_like()` accepts it (four or more characters after stripping underscores, with an underscore, a lower-to-upper change, or six or more capitals); it cannot tell whether a sentence is true | [doc] | [expert/CONVENTIONS](../expert/CONVENTIONS.md), section 2; `expert/tools/check_anchors.py` (`code_like`) |
| D4.52 | The expert notes exclude the owner's personal details, game material, GPU driver blobs and proprietary headers, long upstream code (excerpts at most 25 lines), AI model names and versions, people except as the tree names them, and rumour (a forum post is `[lead]` at most) | [doc] | [expert/CONVENTIONS](../expert/CONVENTIONS.md), section 6 (and the "Short excerpts" rule) |
| D4.53 | Mesa's licence (Mesa main at `d6cc2dc2e495`, `docs/license.rst`): the core Mesa library is under the MIT licence and most of Mesa's code is MIT, but "individual files may have their own licenses"; all the licences used are in the tree's `licenses/` folder (Apache-2.0, BSL-1.0, GPL-1.0-or-later, GPL-2.0-only, MIT, SGI-B-2.0 and exceptions). Turnip's files carry their own SPDX line (`tu_lrz.cc`: MIT). Refines D4.23: Mesa's licence, which a shipped Turnip build carries. | [doc] | [expert/README](../expert/README.md), "How it stays correct" |

## Logic

| ID | From | Therefore |
|---|---|---|
| L4.16 | D4.42, D4.43, D4.27, D4.29 | The status feed (f7.status@1) can use an explicit broadcast between apps signed with different keys, with `<queries>` declared; one key for every F7 build is a convenience, not a need. A certificate pin guards against an uninstall and reinstall under the same package name, which is less than D4.29 claims, since Android already refuses an update signed with another key [inferred] |
| L4.17 | D4.45 | A pool line can enter the chain only at its own label or lower: a press item stays [lead] until the article is opened and its claim checked at the source, and no pool line can carry [F7] |
| L4.18 | D4.46, D4.47, D4.23, C4.1 | A published F7 build of Dolphin, if one is ever made, ships GPL-2.0-or-later with its source plus the texts of the MIT, CC0, BSD-3-Clause, MPL-2.0 and Apache-2.0 files it contains, two of which Dolphin's own `LICENSES/` lacks |
| L4.19 | D4.48, D4.23, B14.5 | A DXVK package built here may ship from this public repository's CI if it carries DXVK's `LICENSE`, the licence files of its parts and, whenever a patch is applied, a note that it is altered. None of the parts the note names is GPL, so as a separate package loaded by GameNative it adds no copyleft duty [inferred] |
| L4.20 | D4.49, D4.50, D4.51 | An expert note's `[src]` is a writer's read at the pin and its anchor check proves only that names exist. When a chain line rests on an expert value (a default, a flag, an ordering), re-read it at the pin or keep it [doc] with "read in the expert note", as this link does |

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
