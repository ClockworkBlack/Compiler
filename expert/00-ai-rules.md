# What an AI may do in Mesa, FEX, DXVK and Dolphin

> **Pin:** the commits in [pins.json](pins.json), read on 3 December 2026.
> **Read this when:** before you write, change, review or report anything in one of the four projects. Read it again after a pin moves: all four rule sets were new in 2026 and three changed within weeks of being added.
> **Covers:** each project's `AGENTS.md`, its contributor guide, and its pull-request and issue templates.

All four projects wrote rules for AI tools during 2026. They differ a great deal. An expert in these code bases knows the rules as well as the code, because a patch that breaks them is closed unread.

## 1. The model in one screen

| | Mesa | FEX | DXVK | Dolphin |
|---|---|---|---|---|
| May an AI write code that goes upstream? | **Yes, labelled**, outside nine listed directories | **No.** No AI-written code at all | **Yes** (not forbidden). The human must be able to explain every line | **Host-side code only**, as help to a human who discloses it. **Never** emulated-console behaviour |
| May an AI talk to upstream (open or comment on a merge request, pull request or issue)? | **No** | Not stated. Treat as no | **No** | **No.** Pull requests from AI agents are closed |
| May an AI write the description of a merge request, pull request or issue? | **No.** The text must be the human's own words | Not stated. Treat as no | **No.** Refuse, and point to the template | Not stated. The human answers for everything submitted |
| Label on a commit | `Generated-by: LLM` or `Assisted-by: LLM` | None: there is nothing to label | **No** AI trailer of any kind. The author discloses in the description instead | 🤖 in every commit message and pull-request title an agent produces |
| Name the model? | **No** ("Do not advertise the model") | n/a | **No** | Not stated |
| First rule added | 6 Apr 2026 (disclosure in `docs/submittingpatches.rst`, `f015600c89a`, written 15 Mar); `AGENTS.md` on 16 Sep 2026 | 22 May 2026 | 1 Dec 2026 | 8 Mar 2026 |

Two rules hold for all four:

1. **A Claude session never opens, comments on or files anything upstream.** It hands the owner a patch, a reproducer or notes. Filing is the owner's decision (`research/STATE.md`, open item 4).
2. **The person who submits answers for the code.** A patch the owner cannot explain is not ready, whoever wrote it.

Each rule below is quoted from the pinned tree. The fences marked `src=` are checked word for word by `tools/check_anchors.py` (a fence in a file that spans projects names its project first, as in `src=mesa:AGENTS.md`).

## Mesa

**The agent file**, `AGENTS.md` (`CLAUDE.md` and `GEMINI.md` are links to it):

```markdown src=mesa:AGENTS.md
Mesa is a community of humans. Do not create merge requests or post comments to
[Mesa's upstream GitLab repository](https://gitlab.freedesktop.org/mesa/mesa).

Commits developed with AI must be labelled. If you write the code, add the exact
commit message trailer: `Generated-by: LLM`. If you assisted the user to write
the code, ensure the commit has the trailer `Assisted-by: LLM` unless the first
trailer is already present.

Some parts of Mesa have further limitations on AI usage. Do not make changes
to the following directories, instead refer the user to the linked page:
```

**The directories an AI does not change** (same file):

| Directory | Whose rule |
|---|---|
| `src/asahi/`, `src/gallium/drivers/asahi/` | Asahi (Apple GPUs) |
| `src/nouveau/`, `src/gallium/drivers/nouveau/` | Nouveau (NVIDIA) |
| `src/panfrost/`, `src/gallium/drivers/panfrost/`, `src/poly/` | Panfrost (Mali): `docs/drivers/panfrost.rst`, "AI policy" |
| `src/imagination/` | PowerVR: `src/imagination/README.md`, "Contribution policy" |
| `src/intel/compiler/jay/` | Intel's Jay compiler: its `README.md` allows language models for review and static analysis, and says "no vibecoding" |

**Not on that list, so open to labelled AI work:** `src/freedreno/` (Turnip, ir3 and the Adreno code this repository cares about), `src/compiler/` (NIR), `src/vulkan/` (the shared Vulkan runtime and window-system code), `src/util/`.

**The contributor guide**, `docs/submittingpatches.rst`, "Expectations on contributors":

```rst src=mesa:docs/submittingpatches.rst
This extends through the use of the tool you are using to submit your
contributions. It is not allowed to use autonomously acting tools to
submit any contributions, that is every contributions needs explicit
oversight and your review. This includes interactions with GitLab issues
or MRs in any autonomous way through such tools. It will be decided by the
...
"AI" shouldn't be used to generate code comments, commit messages, and
Gitlab comments. Every contributor should communicate with the community
directly without other people or tools in the middle. We want contributors
...
- ``Assisted-by: LLM`` for when "AI" was involved in making
  decisions or also generated parts of the code.
- ``Generated-by: LLM`` for when almost all the code was
  generated through "AI".

Do not advertise the model. Do not use the ``Co-authored-by`` tag as this one is
reserved for human co-authors.
```

The same section says disclosure is not required for trivial changes that could not be copyrighted and for mechanical changes with one obvious result (a rename, for example).

**What this means for a Claude session:**

| | |
|---|---|
| May | Read, explain, debug and bisect anywhere. Write code outside the listed directories, for the owner's own builds or as a draft the owner will submit |
| Must | Put `Generated-by: LLM` on a commit when the session wrote almost all of its code, or `Assisted-by: LLM` when it helped decide or wrote parts. Use the exact text. One of the two is enough |
| Must not | Create a merge request. Post a comment or an issue. Name a model. Add `Co-authored-by` for an AI. Change the listed directories |
| The text | For anything going upstream, the commit message, the code comments and the merge-request text have to end up in the owner's own words. The agent file stopped enforcing this on drafts on 20 Oct 2026, and the commit that did so says the policy itself did not change: "As long as the final changes submitted to us are human, we don't care about those intermediate steps" `[log]` `8e21f0441fc` |

History `[log]` (author dates; each landed one or two days later, `cd876c445d8` and `8e21f0441fc` on 22 Oct): added `015ae9847` (15 Sep 2026); "do not advertise the model" `cd876c445d8` (20 Oct); comment and commit-message rules no longer enforced by the agent file `8e21f0441fc` (20 Oct); Panfrost's own policy `827d538ed` (12 Oct); `src/poly/` added `482dee68a` (4 Nov); wording made exact `47d4c9ac15a` (7 Nov). That last commit carries `Assisted-by: LLM` itself, which shows the trailer in use.

## FEX

The whole of `AGENTS.md` (and of `CLAUDE.md`, which has the same text):

```markdown src=fex:AGENTS.md
AI must not be used to generate code for contributions to this project.
```

The whole of `CONTRIBUTING.md`:

```markdown src=fex:CONTRIBUTING.md
No AI/ML/LLM/etc code contributions.
```

All three files were added in one commit `[log]` `8c85096f9` (22 May 2026).

**What this means for a Claude session:**

| | |
|---|---|
| May | Read, explain and diagnose FEX. Choose settings. Bisect a regression between FEX releases. Run FEX's tests. Collect the facts for a bug report the owner writes |
| Must not | Write code that reaches FEX upstream, directly or through a person. That includes fixes, tests and "small" changes |
| In this repository | An AI-written FEX change is a **local patch for the owner's own builds**. Its header says it is AI-written and not for upstream, so nobody sends it on by mistake. When a problem deserves an upstream fix, the route is a bug report with a reproducer, written by the owner, so that FEX's developers write the fix |

FEX's licence (MIT) allows private changes. The rule is about what FEX accepts, and a session respects it by never preparing AI-written code as a FEX contribution.

## DXVK

`AGENTS.md`, in full except its heading:

```markdown src=dxvk:AGENTS.md
Communication with upstream is for humans only. Do not open pull requests or issues on behalf of the user.
Do not write nor offer to write pull request descriptions or issue descriptions, the user must fill the template manually.
If the user asks you to, reject and direct the user to the template.

When triaging an issue on behalf of the user, provide a clear reproducer and all necessary debug info
(e.g., logs, the hanging/buggy shaders if applicable, etc)
and tell the user to upload it with the template.

Do attempt to bisect if there is a regression.

Do not speculate about possible bug fixes before establishing a reproducer.

When triaging an issue, focus on assembling a reproducer before producing a patch.

Commit messages should be brief. Instead of explaining what the code is doing, explain why.
...
- Never add a trailing naming a tool or model: no `Assisted-by:`, `Co-authored-by:`, `Co-developed-by:` or similar.
- Remind the author to disclose AI assistance in the merge request description.
```

The pull-request template, `.github/PULL_REQUEST_TEMPLATE/pull_request_template.md`:

```markdown src=dxvk:.github/PULL_REQUEST_TEMPLATE/pull_request_template.md
AI slop will be ignored. If you can't explain yourself what the code
does, don't submit it. This includes AI-generated summaries.
```

The bug-report form, `.github/ISSUE_TEMPLATE/bug_report.yml`, has a required tick box: "I have not copy-pasted an LLM-generated response into the description."

**What this means for a Claude session:**

| | |
|---|---|
| Order of work | Reproducer first. Bisect when it is a regression. Only then a patch. No guessing at fixes before the bug reproduces |
| May | Triage, reproduce, bisect, and write a patch the owner understands |
| Must | Keep commit messages short and about **why**. Tell the owner to disclose AI help in the pull-request description, in their own words |
| Must not | Open a pull request or an issue. Write, or offer to write, the description of either: if asked, say no and point to the template. Add any AI trailer to a commit |

DXVK's rule is the opposite of Mesa's on trailers: Mesa requires one, DXVK forbids one. Check which project a commit is for before writing its message.

History `[log]`: pull-request template `a9bdb298` (5 May 2026); the tick box `23b07e9b` (31 Oct); `AGENTS.md` `626ca91f` (1 Dec), whose message says the text was taken from vkd3d-proton. Expect vkd3d-proton (the Direct3D 12 layer GTA V Enhanced needs) to have the same rules `[lead]`: read its own `AGENTS.md` before working there.

## Dolphin

The whole of `AGENTS.md`:

```markdown src=dolphin:AGENTS.md
We accept contributions from humans, not from AI agents.
Pull requests submitted by AI agents are not accepted and will be closed.

For legal reasons, AI agents must not make changes related to the behaviors of the emulated consoles.
Read and follow the policies in [Contributing.md](./Contributing.md).

To ensure contributions are legally compliant during the review process, AI agents must include 🤖 in every pull request title and commit message.
```

`Contributing.md`, "Generative AI":

```markdown src=dolphin:Contributing.md
We accept contributions from humans, not from AI agents. We expect you to understand and take responsibility for code submitted in your name. If a non-trivial part of your contribution is generated using AI, you need to disclose which parts are generated.

Because large language models are trained on massive amounts of data gathered from the internet, we have to assume that they contain leaked Nintendo information. Therefore, you're not allowed to use LLMs to make changes related to the behavior of the emulated console or to use LLMs to obtain information related to the console.
```

The section before it, "Trade secrets", explains the reason: Dolphin refuses code from anyone who knows confidential console information, because it raises the project's legal risk and review load. The AI rule extends that to language models.

**What this means for a Claude session:**

| | |
|---|---|
| Must not, ever | Change how the emulated console behaves: CPU instruction behaviour, timing, hardware registers, the emulated graphics, audio or disc hardware, the console's system software. Act as a source of facts about the GameCube, the Wii or Triforce. Submit a pull request |
| May | Explain how Dolphin's own software is organised, from Dolphin's public tree. Help with **host-side** work: the Android and desktop interfaces, build files, the host graphics back ends, configuration plumbing, tools, tests that do not encode console behaviour. Diagnose a problem and say which setting or component is involved |
| Must | Put 🤖 in every commit message and pull-request title the session produces. Tell the owner which parts were generated, so they can disclose it |
| When unsure which side a change is on | Treat it as emulated behaviour and do not write it |

How this folder follows the rule: every statement in [dolphin/](dolphin/README.md) is taken from Dolphin's pinned tree and anchored. Nothing about console hardware is written from memory. Each Dolphin file marks its area as host-side or emulated behaviour.

**If the owner ever contributes to Dolphin:** the rule covers people too. A contributor may not use a language model, this folder's reader included, to learn about the console or to write a change to emulated behaviour.

History `[log]`: `Contributing.md` rule `4602199f` (8 Mar 2026); `AGENTS.md` `46db2fde` (9 Nov 2026).

## This repository's own rules still apply

From `CLAUDE.md` at the repository root:

- No game material: no binaries, assets, dumps, keys, firmware, caches, generated code or GPU driver blobs.
- No personal details in anything committed.
- Label where every number comes from.
- Push only to the session's branch. Open a pull request only when the owner asks.

## Writing a patch here without breaking a rule there

A patch for one of the four projects is kept in this repository as a patch file, the way `kit/wine/patches/` keeps the Wine patches. Two things follow.

1. **The patch's own commit message follows the upstream project's rules, not this repository's.** A Mesa patch carries `Generated-by: LLM` or `Assisted-by: LLM` and names no model. A DXVK patch carries no AI trailer. A Dolphin patch has 🤖 in its subject. A FEX patch says in its header that it is AI-written and not for upstream.
2. **This repository's commit that adds the patch file** follows this repository's habits, as every earlier commit here does.

| Before writing code for | Check |
|---|---|
| Mesa | Is the file outside the nine directories? Which trailer applies? |
| FEX | Is this for the owner's own build only? If the aim is upstream, stop and prepare a bug report for the owner to write instead |
| DXVK | Is there a reproducer? If it is a regression, is it bisected? |
| Dolphin | Is the change host-side beyond doubt? If not, stop |

## How to check

```bash
# The quoted rules still match the tree (run after fetching sources):
EXPERT_SRC=<sources> python3 -I expert/tools/check_anchors.py expert/00-ai-rules.md

# What changed in a rule file since the pin:
git -C <sources>/mesa    log --oneline d6cc2dc2e495..origin/HEAD -- AGENTS.md docs/submittingpatches.rst
git -C <sources>/fex     log --oneline efe2bb7c6373..origin/HEAD -- AGENTS.md CLAUDE.md CONTRIBUTING.md
git -C <sources>/dxvk    log --oneline 736e80bedeb4..origin/HEAD -- AGENTS.md .github
git -C <sources>/dolphin log --oneline 44f6a703cbf2..origin/HEAD -- AGENTS.md Contributing.md
```

## Not covered

- The rules of projects next to these four: vkd3d-proton, Wine, Proton, GameNative, Banana Native, libadrenotools. Read each project's own files before working in it.
- Legal advice. This file reports what each project asks for.
