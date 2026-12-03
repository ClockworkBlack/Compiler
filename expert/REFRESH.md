# Keeping the expert files current

> **Read this when:** a file's pin is more than about four weeks old, a project has made a release, or the checker reports errors.

All four projects merge changes every day. A file here is a snapshot of one commit, named in its header (**Pin**). The steps below move a file to a newer commit without trusting memory.

## 1. The model in one screen

```
pins.json            the commit of each project that the checker runs against
a file's Pin line    the commit that file's statements were last re-read at
CHANGELOG.md         what moved and what was corrected, newest first
```

A file whose own pin is older than `pins.json` has only been checked by machine at the new commit: its names still exist, but nobody re-read its statements. The checker says so with `--notes`.

## 2. Steps

1. **Fetch the newest sources.** Nothing is written into the repository.

   ```bash
   expert/tools/fetch_sources.sh ~/expert-src --latest
   ```

2. **Read the rules first.** The AI rules changed several times in 2026. The commands are at the end of [00-ai-rules.md](00-ai-rules.md#how-to-check).

3. **See what moved in the area you need.** Each file's header has a **Covers** line. For a file pinned at `<pin>`:

   ```bash
   git -C ~/expert-src/mesa log --oneline --date=short --format='%h %ad %s' <pin>..HEAD -- src/freedreno/vulkan/
   ```

   No commits means the file still describes the code. Many commits means read them before relying on the file.

4. **Run the checker against the new commit.**

   ```bash
   EXPERT_SRC=~/expert-src python3 -I expert/tools/check_anchors.py --notes --all
   ```

   It prints a warning that the trees are not at the pinned commits: that is expected here. Every `ERROR` is a name that no longer exists. Each one marks a section to re-read.

5. **Re-read in this order:** the sections with errors; then each file's "In flux at the pin" section (it lists what was already moving); then the tables of defaults, flags and options (they change with every release); then the rest.

6. **Correct the file.** Follow [CONVENTIONS.md](CONVENTIONS.md). Change the file's **Pin** line to the commit you read it at.

7. **Move the pin** in `pins.json` (commit, date, version) once the checker passes for that project.

8. **Add a line to `CHANGELOG.md`:** the date, the file, what changed. When a statement was wrong and not merely out of date, say what it said.

## 3. What goes stale first

| Kind of content | Goes stale | Files |
|---|---|---|
| "What is new" and "in flight" | Within weeks | `*/1?-bleeding-edge-2026.md` |
| AI and contribution rules | Changed five times in Mesa between September and November 2026 | [00-ai-rules.md](00-ai-rules.md) |
| Option, flag and environment-variable tables | At each release | The configuration and debugging files of each project |
| Driver workarounds and device tables | At each release | `mesa/10`, `dxvk/09`, `dolphin/06` |
| How a subsystem is built | Slowly: a rewrite shows up as many checker errors at once | The architecture files |

## 4. Doing a large refresh with several agents

The first version was built this way, and it is the pattern to repeat:

1. One writer per area, each given the pinned sources, [CONVENTIONS.md](CONVENTIONS.md) and its files. A writer reads the code first and writes second.
2. An independent checker per two to four files, told to **refute**: it re-opens the source for every invariant, pitfall, table row and commit citation, corrects the file, and reports what it changed.
3. `check_anchors.py --all` at the end, with no errors.

Keep writers and checkers out of every file except their own, so that other sessions' work in this repository is not disturbed.

## How to check

```bash
EXPERT_SRC=~/expert-src python3 -I expert/tools/check_anchors.py --all   # exit status 0 means every name is real at the checked-out commits
```

## Not covered

- Moving to a different mirror for Mesa. `pins.json` records which mirror was used and why.
