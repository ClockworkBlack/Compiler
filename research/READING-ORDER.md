# Reading order: the research as one line of reasoning

[README.md](README.md) is the lookup index, newest first. This page is the same material in the order the thinking went: each step names the question it asked, what it settled, and what later work changed. Read it top to bottom to follow how the project got to where [STATE.md](STATE.md) is now.

Two rules while reading:

- **Later steps overrule earlier ones.** Steps 1–4 were written on 30 November without the phone's own logs. Each of those reports opens with a dated note of what was overturned, and the [corrections log](../README.md#corrections-log) lists every change.
- **The phone's logs overrule everything.** From step 5 on, the work is driven by measurements on the owner's Fold 7.

## Step 1. The question: can these games run on the Fold 7 at all?

| Read | It asks | It settles |
|---|---|---|
| [01](01-windows-pc-games-on-galaxy-z-fold-7.md) | GTA V, GTA VI and NFL Street on the phone: recompile, translate, emulate or stream? | GTA V through GameNative (Windows translation), NFL Street through Dolphin; GTA VI only by streaming from a console (no PC version) |
| [02](02-cutting-edge-fixes-build-vs-use-roadmap.md) | Which drivers, which translator, and should we build our own? | Use existing apps, don't build a translator; a driver order and a reliability playbook |

## Step 2. Recompiled ports: the faster route where it exists

| Read | It asks | It settles |
|---|---|---|
| [03](03-running-recompiled-ports-and-open-questions.md) | How do recompiled and decompiled ports run, and what about open questions B1–B14? | Native Android builds first, GameNative as the fallback; a manifest to pick the route per game |
| [04](04-native-arm64-builds-vs-avx-translation.md) | Does AVX translation hold these ports back? | Only a little; native ARM64 builds are the real answer |
| [05](05-day-one-system-for-new-recompilations.md) | How to run each new recompile on the day it ships? | A ranked runtime ladder and manifest v2 (later built as `kit/`) |

## Step 3. Ocarina of Time (Switch 2): choosing a runner

| Read | It asks | It settles |
|---|---|---|
| [06](06-switch-2-games-natively-alongside-windows-stack.md) | Which Android route for the Switch 2 Ocarina, and how does it sit next to the Windows stack? | Banana Native on the phone's own Qualcomm driver ranks first |
| [07](07-closing-open-challenges-banana-anka.md) | What is still broken in Banana Native and Anka Native, and how to fix it? | Fixes for mesh shaders, drivers, memory, shaders and pacing; tuned for speed |

## Step 4. What to build, and checking it twice

| Read | It asks | It settles |
|---|---|---|
| [08](08-claude-build-plan-fold7-runtime-layer.md) | Build a "Wine/Proton-like" layer for the phone? | A runtime kit on top of GameNative, not a new translator; plan B0–B13 |
| [09](09-gemini-fact-check-of-report-08.md), [10](10-gemini-fact-check-of-research-archive.md) | Gemini's view of 08 and of the archive | **Raw and unchecked.** Read only through 11 |
| [11](11-claude-fact-check-of-gemini-f7rk-unified.md) | Which of Gemini's claims hold? | **The architecture decision:** a thin shell plus separately updated apps; the "do not build" list; a ranked build list |
| [../kit/README.md](../kit/README.md) | (the result) | The `f7` command line, the per-game manifests and the benchmark, built from 05, 08 and 11 |

## Step 5. The phone's own logs: heat is the limit

On 1 December the owner ran Ocarina four times and shared the logs. They overturned several assumptions (Android 16, not 17; every start was hot).

| Read | It asks | It settles |
|---|---|---|
| [12-fold7-heat-fix/README.md](12-fold7-heat-fix/README.md) | Why did the phone run Ocarina at 3–5 fps? | The phone was hot before the first frame; the GPU was cut to 160–222 of 1,200 MHz. Start cool, every session |
| then its files 01 → 08 in number order | The log read line by line, the start-cool checklist, the runner's cool profile, build changes, Samsung settings, cooling and charging, the power budget, the proof plan (runs A–K) | |
| [12-fold7-heat-fix/evidence/](12-fold7-heat-fix/evidence/README.md) | (the sources behind 12, one file per angle) | |

## Step 6. Ocarina's picture, and the F7 build of Banana Native

| Read | It asks | It settles |
|---|---|---|
| [objects/](objects/README.md), then 01 → 05 | How to stop pop-in, flicker and gold flashes? | A cause catalogue, a gold-flash ranking, a settings profile, a test plan. Its opening update says what the F7 build already carries |
| [../banana/research/2026-12-02-build3/](../banana/research/2026-12-02-build3/README.md) | What do three Fold 7 logs say about heat, frame rate and flicker in our build? | The plan and patch reviews for build 3 |
| [../banana/README.md](../banana/README.md) | (the result) | Banana Native F7 builds 3 and 4, what each patch does, and the flicker A/B test |

## Step 7. Holding 30 fps: both games together

| Read | It asks | It settles |
|---|---|---|
| [fps/README.md](fps/README.md) | Can either game hold a 30 fps floor for a whole session? | The short answer: GTA V Legacy capped at 30; Ocarina 30 in light scenes, 20 outdoors; nothing proven yet |
| [fps/02](fps/02-fold-7-heat-power-and-samsung-limits.md) → [03](fps/03-ocarina-of-time-in-banana-native.md) → [04](fps/04-gta-v-in-gamenative.md) → [05](fps/05-frame-pacing-frame-generation-upscaling.md) → [06](fps/06-memory-and-platform-stability.md) | Heat and Samsung limits, then each game, then pacing, then memory | The reasoning behind the short answer |
| [fps/07](fps/07-proving-a-30-fps-floor.md) | How do we prove a floor without root? | What "holds 30" means, the run protocol, the kit's gaps |
| [fps/01](fps/01-action-plan.md) | So what do I do? | The steps, in order. Read it last: it draws on 02–07 |
| [fps/08](fps/08-claims-ledger.md), [fps/notes/](fps/notes/README.md) | (every claim with its check and source) | |

## Step 8. GTA V on the phone: the launcher, then activation

| Read | It asks | It settles |
|---|---|---|
| [../kit/wine/README.md](../kit/wine/README.md) | Why does Rockstar's launcher fail, and what fixes it? | Device runs 7001–7013 in order: the drive-letter bug, FEX settings for the service and TSO memory ordering. The launcher works on 7013 |
| [../kit/gamenative/README.md](../kit/gamenative/README.md), "Activation Required" | Why does the game then stop? | Steam has issued no CD key for this copy; blocked by the account, not by code |
| [../kit/tools/steam-cdkey/README.md](../kit/tools/steam-cdkey/README.md) | Ask Steam for the key directly | `Fail` for both app IDs |
| [../kit/gamenative/upstream-report-gta5-activation.md](../kit/gamenative/upstream-report-gta5-activation.md) | (two reports for GameNative, not filed) | |
| [../kit/wine/ENHANCED.md](../kit/wine/ENHANCED.md) and [results/](../kit/wine/results) | Can the Enhanced edition (DirectX 12) work instead? | The DirectX 12 probe passed on Wine 7014 (2 Dec); next is the download and first start |

## Step 9. Where it stands now

[STATE.md](STATE.md): the phone's facts, each game's status, which fixes work, the decisions already made, and the open items in order.

## Short paths for one question

| Question | Read, in order |
|---|---|
| Why is Ocarina slow? | Step 5 (12 README, 01, 02) → fps/03 → fps/01 |
| Why does Ocarina flicker? | objects/README → objects/02 → banana/README, "Testing the flicker" |
| Why won't GTA V start? | kit/wine/README "Device results" → kit/gamenative/README "Activation Required" → STATE.md |
| Why not build our own translator or one big app? | 02 → 08 → 11 |
| How do I run a test that counts? | 12-fold7-heat-fix/02 → fps/07 → 12-fold7-heat-fix/08 |
