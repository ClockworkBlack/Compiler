# How the expert files are written

Read this before you add to or correct anything in `expert/`. It keeps every file checkable against the real source and quick for an AI session to use.

## 1. Who reads these files

An AI session (Claude) that has just been asked to diagnose, review or write code in Mesa, FEX, DXVK or Dolphin. It is a competent engineer but has not worked in this code base today. It can open files and search a checkout, and it has a few minutes of reading before it acts.

So each file says **what is true, where it lives, why it is built that way, what breaks it, and how to check**. A paragraph that could have been written without opening the source does not belong here.

The owner reads the folder's `README.md` on a phone. That one file is in plain words.

## 2. Rules of evidence

1. **Read it at the pin, in the session that writes it.** Every statement about code was read in the pinned source tree (`pins.json`) by the session that wrote the statement. Memory is where search terms come from. It is never where a fact comes from.
2. **Label what was not read in the source.** A statement with a source anchor next to it is `[src]` and needs no tag. Everything else carries one of these tags:

   | Label | Meaning | Must come with |
   |---|---|---|
   | `[src]` | Read in the pinned source tree (the default: the tag may be left off when an anchor is next to the statement) | The path, and the symbol where one exists |
   | `[log]` | Read in the project's git history | The commit hash in a code span |
   | `[doc]` | Read in the project's own documentation, release notes or wiki | The path in the tree, or the address and its date |
   | `[web]` | Read on any other web page | The address and the page's date |
   | `[F7]` | Measured on the owner's Galaxy Z Fold 7 | The file in this repository that holds the log |
   | `[other]` | Measured on different hardware | The device, named in the text |
   | `[inferred]` | The writer's reasoning from labelled facts | The reasoning, shown |
   | `[lead]` | Not verified. Worth checking, not safe to act on | What would verify it |

   `[doc]`, `[F7]`, `[other]`, `[inferred]` and `[lead]` mean what they mean in `research/fps/README.md`. `[src]`, `[log]` and `[web]` are finer splits of that file's `[doc]`.
3. **Check the claims that get invented.** Default values, numbers, units, flag names, environment variables, option names, version numbers, orderings ("A runs before B") and the words *always* and *never* are where an AI writer goes wrong. Each one is checked against the source line that sets it.
4. **When the source and the documentation disagree, the source wins.** Say that they disagree.
5. **Say what was not read.** Each file ends with "Not covered". An honest gap is worth more than a confident guess.
6. **No line numbers.** They rot within a week. Cite the path and a symbol.
7. **Newer evidence wins**, as everywhere in this repository. When a statement is corrected, the correction goes in `CHANGELOG.md` in this folder.

## 3. The shape of a file

Every topic file opens with this block:

```markdown
# <The subsystem, in plain words>

> **Project:** Mesa · **Pin:** `d6cc2dc2e495` (3 Dec 2026) · **AI rules:** [short form](../00-ai-rules.md#mesa)
> **Read this when:** <the tasks or symptoms that should send a reader here>
> **Read first:** <links to the files this one builds on, or "nothing">
> **Covers:** <the directories and files this was written from>
```

Then these sections, in this order. Leave one out only when it has nothing to say.

| Section | What goes in it |
|---|---|
| `## 1. The model in one screen` | The whole subsystem in 25 lines or fewer: the objects, the flow of control and data, one plain-text diagram if it helps. A reader who stops here should still act correctly |
| `## 2. Map` | A table: file, what lives there, the entry points to start reading from |
| `## 3.` and on | One mechanism per section: what it does, where (anchors), **why it is built this way**, when it does not apply |
| `## Invariants` | Numbered `I1`, `I2`, …: rules the code relies on. Each one gives the anchor that enforces or assumes it and the symptom when it is broken |
| `## Pitfalls` | Numbered `P1`, `P2`, …: mistakes that compile and pass a quick test. Taken from real fix commits where possible (`[log]` and the hash) |
| `## How to change it` | The common changes: the files to touch in order, an exemplar commit to imitate, the test that proves the change |
| `## How to check` | Commands, environment variables, tests, and what a pass looks like |
| `## In flux at the pin` | What was mid-change on the pin date, with commit hashes, so the reader re-checks before relying on it |
| `## Terms` | Terms of art this file introduces, one line each |
| `## Not covered` | What the file leaves out and what the writer did not read |

Keep a file between about 250 and 600 lines. Split it when it grows past that: two or three files should fit in one read.

## 4. Anchors, and the checker

An anchor is a name the reader can open or search for. `tools/check_anchors.py` proves each one exists at the pin.

| Write | Example | The checker verifies |
|---|---|---|
| A repository-relative path in a code span. End directories with `/` | `` `src/freedreno/vulkan/tu_lrz.cc` `` | The file or directory exists |
| A bare file name, after its full path appeared once in the section | `` `tu_lrz.cc` `` | Some file in the tree has that name |
| A symbol in a code span | `` `tu_lrz_begin_renderpass()` ``, `` `struct tu_cs` ``, `` `TU_DEBUG` `` | The identifier occurs in the tree |
| A commit hash in a code span, 8 to 40 hex digits | `` `d6cc2dc2e495` `` | The commit is in the local history |
| A verbatim excerpt: a fence whose first line names its file. In a file that spans projects, name the project first: `src=mesa:AGENTS.md` | ```` ```c src=src/freedreno/vulkan/tu_cs.h ```` | Every line is in that file (`...` on its own line marks a cut) |
| A link to another file here | `[07](07-turnip-tiled-rendering.md#invariants)` | The file and the heading exist |

Rules that keep the checker useful:

- Put the path and the symbol in **separate** code spans: `` `tu_cs.h` `` (`` `tu_cs_reserve_space()` ``).
- Only real names go in code spans. A name a recipe invents (a new flag, a new function) goes in a plain code fence that starts with a comment saying it is illustrative, or on the file's ignore line.
- A name that is right but cannot be found (built at compile time, or belonging to another project) goes on an ignore line at the end of the file, with the reason:
  `<!-- anchors-ignore: NAME_ONE NameTwo | generated from a6xx.xml at build time -->`
- Run the checker on every file you touch, until it reports no errors:
  `EXPERT_SRC=<sources> python3 -I expert/tools/check_anchors.py --notes expert/<project>/<file>.md`

The checker proves that names are real. It cannot prove that a sentence is true: that is the writer's job and the second reader's.

## 5. Writing for an AI reader

- **The claim first, then the anchor, then the reason.** "LRZ is disabled for the rest of the render pass once the depth compare direction flips (`tu_lrz.cc`, `tu6_calculate_lrz_state()`), because the low-resolution buffer only stores one bound."
- **Exact names.** Give the identifier as the code spells it. Give the full path the first time a file appears in each section, because sections get read alone.
- **One fact per sentence** where precision matters. Defaults come with their unit and the place they are set.
- **Tables for maps and lists, numbered steps for sequences, prose for causes.**
- **For every "X does Y", ask "when not?"** and state the exceptions.
- **Say why.** The reason is what lets a reader handle the case the file did not foresee.
- **Define a term once**, in the file's Terms section, and use the same word every time after.
- **Short excerpts.** At most 25 lines, only when the exact code is the point. Describe and anchor everything else.
- **No filler.** No history unless it explains a present constraint. No praise. No "simply", "obviously" or "just".
- **Each section stands alone.** A reader may land on it from a search.
- Prose follows this repository's spelling (British). Identifiers stay as the code has them.

## 6. Never in these files

- The owner's personal details: names, e-mail addresses, account names, serial numbers, device paths that hold a user name, time zones.
- Game material: binaries, assets, dumps, keys, firmware, shaders captured from a game, generated code. No GPU driver blobs and no proprietary headers.
- Long verbatim upstream code. Excerpts stay short; each project's licence is named in `README.md`.
- The name or version of any AI model.
- People, except as the tree names them (`CODEOWNERS`, commit authors) and only to tell the reader who reviews an area. Never an e-mail address.
- Rumour. A forum post is a `[lead]` at most.

## 7. Dolphin: one extra rule

Dolphin's contributor rules forbid using a language model to change the behaviour of the emulated console or to obtain information about the console ([00-ai-rules.md](00-ai-rules.md#dolphin)). So the files in `dolphin/`:

- describe **Dolphin's software**: how the program is organised, how its host-side machinery works, how to build, configure, test and debug it;
- take every statement from the pinned Dolphin tree, with an anchor. Nothing about how GameCube, Wii or Triforce hardware behaves is written from memory, from other emulators, or from any source outside Dolphin's own public tree;
- mark each area as **host-side** (an AI may help a human, who discloses it) or **emulated behaviour** (an AI reads it to diagnose and does not write changes).

## 8. Keeping the files current

[REFRESH.md](REFRESH.md) has the steps. In short: fetch the newest sources, run the checker, re-read every section whose anchors broke, move the pin, and add a line to `CHANGELOG.md`.
