# Handoff: chain fold-ins, stale passes and final pass (3 Dec 2026)

The owner stopped the session on 3 Dec 2026 and asked a new session to carry on at once. This page is the whole state. Read it, then `research/STATE.md` and `chain/README.md` (CLAUDE.md loads both).

**The owner's request, in their words:** "Updated research has been added to repo ensure All Data is logically arranged and mapped so that You can access this as if it is a native chain of thought. Synthesize updated data accurately and in best most efficient way specialized for AI to access this as if its a chain of thought so that inferences and novel implementations builds and knowledge can be attained easily." Then: "We want to be beyond expert level on All these subjects and interconnected disciplines…" (answered by the exam in `chain/exam/` and `f7 chain depth`), "Continue", and "Make sure we continue with our plan."

**Branch:** `ccr-6bbf6e39-nm2dsy`. Last work commit: `c880aee` (links 14 and 18). On it, `f7 chain check` holds and all 175 kit tests pass (`cd kit/tests && F7_LOG_DIR=/tmp/f7-logs python3 -m unittest`). Push: `git push -u origin ccr-6bbf6e39-nm2dsy`, retrying up to 4 times. No PR unless the owner asks.

## 1. What is done

- **Chain:** 19 links, each checked line by line at its sources. The desk reads, the exam's fixes and the cross-link items were folded into links 1–8, 10, 11, 13, 14, 15 and 18 (commits from `ed64a8f` to `c880aee`; `git log --oneline` shows the rounds).
- **Exam:** 52 questions, their grading and the first scores are in `chain/exam/` (commits `bdad40a`, `caee913`, `36c99f2`).
- **Stale statements, passes 1–4:** committed, last in `e4c676e` and `1f807dd`, with their rows in `research/STALE-FIXED.md` and the README corrections log.

## 2. What was running when the session stopped (all killed, nothing lost)

The saved edits are in `wip/`. Each patch applies cleanly to `c880aee` (`git apply --check`), and none was checked.

| Work | State | Saved as |
|---|---|---|
| Link 19, round 4a (brief: `queues/brief-integrate-4a.json`, key "19") | Agent killed mid-edit. The link was 57,330 bytes, under the 57,344 budget | `wip/link19-round4a-partial.patch` |
| Link 12, round 4b (`brief-integrate-4b.json`, key "12") | Killed. Only the detail moved into the custom-drivers verify note (items 14+ for D12.72–D12.75) was saved; **chain/12 itself was not changed**, so those D lines do not exist yet | `wip/link12-round4b-custom-drivers-partial.patch` |
| Links 16 and 17, round 4b (`brief-integrate-4b.json`, keys "16", "17") | Killed before any saved edit | nothing |
| Stale pass 5 (`queues/stale5-split.json`, groups A1, A2, B1, B2, C; script `scripts/stale-pass5.js`) | Only A1 had started editing (heat-fix report 12, the banana build-3 README); A2 made no edits; B1, B2 and C never started | `wip/stale-pass5-A1-partial.patch` |
| Round 4c for links 1–8, 10, 11, 13–15, 18 (`queues/brief-4c.json`; script `scripts/round-4c.js`) | Killed before any edit | nothing |
| `banana/README.md` correction from stale pass 4, group B | **Checked**, held back because any push under `banana/` starts a full Banana Native build that force-pushes `refs/builds/banana-f7` | `wip/banana-README-pass4B-checked.patch` |

## 3. The plan from here, in order

1. **Link 19:** apply `wip/link19-round4a-partial.patch`, or redo the round from `brief-integrate-4a.json` key "19". Check it at its sources, stay within the budget, then commit.
2. **Links 12, 16 and 17, round 4b:** use `brief-integrate-4b.json` (its "late" items L1–L5 and C included). For link 12, first apply the custom-drivers patch, since the new lines D12.72–D12.75 cite it.
3. **Round 4c:** for every link, apply the items in `queues/round4.md` (`brief-4c.json` lists them by link for the free links; items for 12, 16, 17 and 19 are in `round4.md` itself). Many were queued before a link's last round, so first check whether the link already does what the item asks. Most links are within 100–600 bytes of the 57,344-byte budget. To make room, shorten lines, or move detail into the cited report under "Added 3 Dec 2026 (chain link N)".
4. **Stale pass 5:** run it again from `stale5-split.json`. For A1, apply or redo `wip/stale-pass5-A1-partial.patch` first. Each group of files has one owner; the ownership map is in `scripts/stale-pass5.js`. Then run **pass 6** on `stale6-pending.json` (11 items in files A1 and A2 had already passed) plus the stale items that the remaining rounds report.
5. **Link 9 last** (task 18). Its items:
   - O9.7, as C13.3 has it: Wine 12.0's freeze takes patch 0001 with a description naming error 433 (D13.46, D13.48).
   - O9.3: on the System driver, naming D6.32.
   - O9.2 names L5.28 and waits for `prewarm: N of M` (D18.44).
   - O9.8 names D5.51, L5.27, D5.52 and L7.22.
   - O9.6: B7.1 touches only parts of gaps 7–9.
   - A new open item: can OoT: Recompiled's RT64 draw through Vulkan? The full text is in `round4.md`, "from link 2's fold-in".
   - Also: the exam fixes for link 9, and the Held/Failed records.
   - Then regenerate M9.1.
6. **Final pass** (task 16):
   - `research/STATE.md`: apply `queues/state-todo.md` items 1–84. Keep it at or under 32,768 bytes; it is about 32,600 now, so cut as you add. Update the **Last updated** line, and in Housekeeping say that all links are checked and name the exam.
   - `chain/README.md`: the "checked" note; spine rows 3 (the D3.19 wording), 7 and 8 ("C8.1–C8.6"); the tracing rows and the 09/10 rule from `round4.md` (final-pass items); a mention of the exam. Keep it at or under 14,336 bytes.
   - Mention `chain/exam/` in `research/README.md`, `README.md` and `CLAUDE.md`.
   - Add the `research/STALE-FIXED.md` rows and README corrections-log rows that each round returns. Fix the earlier nfl-street-reborn row (GN7.ini, D19.55).
   - Set the fold-in status in `chain/exam/README.md`.
   - Run the tests, commit and push.
   - Push all `banana/` changes once, together, so the Banana Native build runs only once: the `banana-README` patch plus pass 5 or 6's `banana/` edits.
7. **Report to the owner** in plain words, result first:
   - what changed, and the exam scores;
   - the predictions record: count Held and Failed. 23 are scored so far in `queues/predictions-so-far.json`: 8 held, 7 failed, 5 partly held, 3 no prediction;
   - what the owner has to do.

   Also tell the owner:
   - **Privacy:** report 12's W3 line 28 names a third-party commenter. "14:39" stands next to the public run 46927129077. Old commits carry the owner's UTC offset, and rewriting history is the owner's call.
   - **NDK pins:** `banana/pins.env` (r28c) and the Wine workflow (r27d) pin NDKs the NDK wiki lists as unsupported; B18.10 plans r30.
   - **nocb:** GameNative's Environment tab cannot set `TU_DEBUG=nocb`.

## 3a. Added 4 Dec 2026: the chain indexes

The owner asked that all researched data, staying in its folders, be formatted and ready to fold into the chain. Done as `python3 kit/f7.py chain index` (`kit/f7kit/chainindex.py`): a generated `CHAIN-INDEX.md` in each research folder. A kit test fails when an index is out of date, so **every round above must end with `chain index --write`** before its commit. The "not cited yet" sections (1,395 of 2,181 on 4 Dec) are the next work list after the plan above: for each, check whether a chain line already holds its facts through another citation, and add a line or a citation where not.

## 4. Rules this work has kept (beyond CLAUDE.md)

- Every claim is checked at its source before it is written. A chain line overturned by later evidence keeps its ID and text, marked "Replaced by" or "Partly replaced by". An answered open item keeps its We expect word for word, followed by Held: or Failed:.
- Before committing a link, check it against HEAD alone in a temporary worktree: `git worktree add --detach T HEAD`, copy the link in, then run `python3 kit/f7.py --no-log chain check` and the tests there.
- Never edit build inputs (`banana/patches/*`, `banana/pins.env`, `picks.tsv`, `banana/scripts/*`, `kit/gamenative/patches/*`, `kit/wine/patches/*`) for wording. Never cite scratchpad or `/tmp` paths. Leave third parties' account names out of prose; public repository URLs already cited are fine. Never put a local clock time or time zone next to a public CI time.
- Commit trailer used:

  ```
  Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
  Claude-Session: https://claude.ai/code/session_01CETHS5qsXrPsry3pvXHqjC
  ```

## 5. Sources the agents read, to set up again in a new container

The old session's clones are gone. In the queue files, `<scratch>/…` paths point to them.

- **GameNative:** `git clone --filter=blob:none https://github.com/utkarshdalal/GameNative`. v1.4.1 is `14c590537e29b0e31a02a69490e464db48ec7f53`; the moved 1.4.2 prerelease tag is `f674209e7dc2130f4f1495d51a1d7cb7da7550b1`; the tag on 2 Dec was `645da3f`; the F7 patches' base is `c1dc119`.
- **Banana Native v0.3.54:** commit `41b24b42ee94b833e90d25be37cd73d75e5926d5`, from the public mirror `github.com/Kaoz625/BananaNative`.
- **Proton wine:** `63a44331fa731813d55cea5f5e914c5995e4033b` (11.0-2), `4e69a3f` (11.0-3), `f7c016668` (proton_11.0).
- **Mesa:** through the mirror `chaotic-cx/mesa-mirror`, because gitlab.freedesktop.org refuses these sessions.
- **Network:** `git clone`, `git ls-remote`, raw.githubusercontent.com and release downloads work. github.com pages and the GitHub API for other repositories are refused; the OpenResearch fetch tool reads public pages.

## 6. Files here

- `queues/round4.md`: every cross-link item still queued, by the commit it followed.
- `queues/state-todo.md`: the STATE.md edits 1–84.
- `queues/stale5-split.json`: stale pass 5's items. 174 at the start; links 14 and 18 then added items to B1, B2 and C.
- `queues/stale6-pending.json`: the items for pass 6.
- `queues/brief-4c.json`: round 4c's items, by link.
- `queues/brief-integrate-4a.json` and `queues/brief-integrate-4b.json`: the briefs for the unfinished links 19, 12, 16 and 17.
- `queues/desk-results.json`: the desk reads the briefs cite.
- `queues/predictions-so-far.json`: the scored predictions, as `[link, outcome, item, note]`.
- `scripts/`: the three workflow scripts used. Their brief paths now point here.
- `wip/`: the patches in section 2.

Delete this folder in the final commit, once every item is done or recorded in STATE.md.
