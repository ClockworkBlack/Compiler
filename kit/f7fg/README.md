# F7 frame generation: our own, no Lossless Scaling

Written 10 Dec 2026; the picture part was reworked on 12 Dec ("Second round" below). **On the phone it has run on the launcher's picture (10 Dec), in front of moving frames (12 Dec: "all types of artifacts and glitches") and, with the frame meter, in GTA V Enhanced for about 6 minutes (12 Dec 21:39 UTC; "Third round" below). The pacing was reworked after that run, and then rebuilt around a queue ("Fourth round" below); neither has run on the phone yet.**

**First APK with it:** `GameNative-F7-9ee955d` (SHA-256 `9d4152481c7d8dfe4c8162f5d309c0e58b1faf6459949f89a3fa1353ebc945b5`), built from this repository's commit `0070390` on 10 Dec 2026 and handed to the owner; `libf7fg.so` and the menu text were checked inside the APK, and the daemon in that APK has the import layout described at the end of this page.

## First run on the phone (10 Dec 2026, 17:58 UTC, APK 9ee955d)

What the launch trace shows [F7]. The game itself never started (Rockstar's launcher stayed on screen and went still after about 2 minutes), so every number below is from the launcher's own picture:

- **It is in.** `stand-ins taken 5 of 5`: the daemon's five look-ups all went through ours.
- **The pacing is right.** The game frame landed 16.8 to 16.9 ms after its in-between frame, which is one refresh at 60 Hz, every 30 s window.
- **It shows twice what is drawn.** Drawn 24.9 to 25.0 fps, shown 48.4 to 48.7 fps (in-between 23.5 to 23.7 a second, game frames after one 23.5 to 23.7, direct 1.3 to 1.5). No frame overtaken, none failed.
- **CPU cost:** 0.61 to 0.91 ms of work a frame in our code (submitting the drawing; the GPU time is not in that number, and the next build reads it).
- **Quality: no reading.** Match error 0.000, 0 % badly matching blocks, 0 of 71 sampled taken for a cut: the launcher picture was almost still. Whether it smears in a game is still unknown.
- **Power:** 3.4 to 3.6 W in the launcher phase with it on against 2.2 to 2.7 W in the same phase of the earlier run with it off. The two runs differ in battery (38 % against 74 %), network and pad, so this is a lead, not a cost [inferred]. A fair reading needs the game running, once with it on and once off.

## Second round: the picture part, 12 Dec 2026

The owner's report after the first run with moving frames: it works, with "all types of artifacts and glitches". No trace or picture came with it, so the faults below were found on the desk, with eleven new drawn scenes built like a driving game (a fixed car over a moving scene, posts and signs crossing fast, fences, a see-through HUD, a turning camera) and a second measure, the worst 2 % of 32x32 squares, which shows local faults that the whole-picture figure averages away. Nothing here is measured on the phone or on game frames.

**Three faults found, two fixed:**

- **A smeared band along the screen's edges in every pan or turn.** At the edge a moving picture is in one of the two frames only, so the search had nothing to compare and returned chance vectors. Now a pixel near the edge takes the vector found further inside, whenever that vector would have taken one of its two samples off the frame, and is drawn from the one frame that shows it. This was the largest fault: a pan of 90 px a frame went from 27.9 to 38.4 dB.
- **Fine regular detail tearing, and motion "between two steps" coming out soft.** The two middle search stages stepped in whole texels (8 and 4 px). A motion that fell between two steps settled on either neighbour by chance, often with a sideways error, and a fence was matched one bar off. Both stages now step in half texels.
- **Not fixed: thin things that cross faster than the scene behind them** (posts, poles, a sign on a post). Where the post is in the middle frame, the scene behind it shows in both frames and matches perfectly, so the post vanishes and leaves two faint ghosts. See "Tried and left out".

| Scene (dB against the true middle frame; worst 2 % of squares after the slash) | Before | After | Plain mix |
|---|---|---|---|
| Camera pan, 12 px a frame | 38.0 / 24.4 | 42.0 / 34.1 | 28.0 / 18.4 |
| Camera pan, 40 px | 33.9 / 18.1 | 43.8 / 30.9 | 22.5 / 13.2 |
| Camera pan, 90 px | 27.9 / 13.1 | 38.4 / 23.9 | 18.7 / 11.8 |
| Camera pan up, 40 px | 33.9 / 20.0 | 45.8 / 35.0 | 22.2 / 13.0 |
| Pan with a fixed HUD, 60 px | 30.8 / 14.7 | 35.0 / 20.0 | 20.7 / 13.0 |
| A fixed car over a scene moving 24 px | 36.8 / 22.4 | 40.9 / 27.1 | 25.1 / 15.2 |
| The same, 56 px | 31.0 / 15.3 | 38.6 / 23.4 | 21.3 / 13.1 |
| A turning camera (2 degrees) behind the car | 31.0 / 16.1 | 34.3 / 18.9 | 22.4 / 13.9 |
| A fence, bars 24 px apart, moving 40 px | 23.1 / 10.8 | 36.6 / 21.4 | 20.3 / 11.7 |
| A see-through HUD over a moving scene | 34.7 / 21.0 | 34.8 / 21.5 | 23.0 / 13.9 |
| Thin posts crossing at 48 px over a scene at 12 px | 24.1 / 11.0 | 23.9 / 10.9 | 21.0 / 9.6 |
| A street: posts, a sign, the car | 23.9 / 11.3 | 24.9 / 12.5 | 20.4 / 8.8 |

**Cost:** the finer steps add about a quarter more texture look-ups per in-between frame [inferred from counting them; the phone read 3.1 to 3.3 ms of GPU time before, on the launcher's picture]. Expect about 4 ms; the `F7 fg` line will say.

**Tried and left out** (so nobody repeats them blind):

- *A second, one-sided search for small fast things*, per frame, with a cross-check between the two frames. It brought the posts back in part (+1 to +3 dB) but also drew pieces of a repeated HUD mark where none was (a see-through HUD lost up to 5 dB), and a narrow window that fits a thin post matches any plain area of the same brightness. Not robust enough for a game picture.
- *Using the frame before to tell which side of a hidden strip is in front* (the strip beside a thing that moves differently from what is behind it; two frames alone cannot tell). Right on paper, but on the scenes gains and losses cancelled (between -0.5 and +1.7 dB), and a wrong choice replaces a soft ghost with a hard error. After the edge rule most of what looked like this fault was gone.

**What the desk cannot show**, and the next phone run should: whether the game holds 30 with it on. Under 30 the in-between frame stays on screen longer than the game frame and motion stutters; above about 36 game frames overtake each other on a 60 Hz screen. The `F7 fg` line gives the drawn rate and the frames overtaken. Both look like "glitches" and neither is a fault of the picture part.

## What it is

A frame generator of our own inside the F7 GameNative app. For a game capped at 30 it draws the frame halfway between every two game frames and shows it one screen refresh before the later one, so the screen shows 60; when game frames are further apart or uneven it draws as many in-between frames as the screen has refreshes to fill (fourth round, below). It needs no Lossless Scaling and uses no code, shader or file from it or from lsfg-vk. Everything here is this project's own code, GPL-3.0-or-later like the app it goes into.

It works only in a **Gamescope session** (GTA V's set-up C), because it works on the frames GameNative's display daemon puts on the screen.

## In the app

the game's menu › **Try a set-up (F7 tests)** › **Frame generation…** › **F7 frame generation 2x**, or **FG 60 profile** (Cool 30 plus this). It sets the frame cap to 30 and holds the screen at 60 Hz. The app's own counter keeps counting drawn frames (30); the trace gets an `F7 fg` line every 30 s with both rates. To see both rates and the smoothness on screen, with and without it, use the frame meter (next section).

## Third round: pacing, 12 Dec 2026

The first game run with the meter (GTA V Enhanced, cap 30, 60 Hz) [F7]: with frame generation the game drew 23 to 29 fps and the screen got 41 to 49, against 19 to 29 without; even 73 to 93 % with it, 41 to 81 % without. Not the doubling and not even, for three reasons found in the timing code:

1. **Two refreshes for the in-between frame under 25.4 fps.** The game frame was asked for half the smoothed game-frame gap after its in-between frame, less 3 ms. Over a 39.3 ms gap that fell past the first refresh, so the in-between frame stayed up two refreshes and the game frame one: judder, and an in-between frame (the one that can smear) on screen twice as long. The game drew 25 fps or less in most windows. Now the wait is whole refreshes, rounded down: one refresh at 60 Hz up to a 58 ms gap, two at 120 Hz for a 33 ms gap as before. The refresh is learnt from the frames on screen (the shortest of the last 32 intervals), 60 Hz until then.
2. **Game frames dropped.** When the game sent two frames close together, the first was dropped before its turn (50 in a 30 s window, a jump in the motion each time). Now it is carried: the next frame's transaction shows it, in order, and the next frame waits one refresh in its place, with no in-between frame. Only one frame waits at a time, so the delay never grows past one refresh. The `F7 fg` line counts these as `carried`.
3. **Smear at low rates.** At 9 to 18 fps (the last minutes of that run) an in-between frame spans more motion than the search reaches. Frame generation then took frames 22 to 60 ms apart (17 to 45 a second), down from 80 ms; slower frames passed as they are. (From 13 Dec: 22 to 100 ms, after a run that sat at 15 fps got almost no in-between frames; see the queue's first run below.)

What it cannot fix: a game frame that comes late leaves a gap no in-between frame can fill without holding every frame back longer. The fall to 9 fps after 5 minutes was in both halves of the test, with free RAM under 1 GB and 12 GB in swap: most likely memory (chain inbox ERO17), not frame generation.

## Fourth round: a new frame every refresh, and the books on why not (12 Dec 2026)

Built and tested on a desktop; **not yet run on the phone**. It replaces the third round's timing.

The owner's two asks: when game frames come unevenly, give the screen as many frames as it takes to stay at 60 smooth ones; and when it is not smooth at 60, be able to say why.

**How it works now.** For each game frame the timing part counts how many screen refreshes the gap to the frame before holds (2 at 30 fps on a 60 Hz screen, 3 at 20 fps, 2 or 3 in turn at 25 fps) and has the picture part draw that many frames less one between the two, plus a copy of the game frame, all from one motion search. They go into a short queue (six at most). The screen gets one queued frame every refresh: the daemon's own transaction carries the first when nothing is on its way, and each time Android reports a frame on screen, a transaction of ours sends the next.

**Frames kept in hand.** The queue is steered so it stays about one refresh ahead of the screen: a game frame that comes a little late then finds the screen still fed. When the lead is short by a refresh or more, one game frame gets one in-between frame more than its gap needs (the motion runs a touch slower for that one frame and the queue fills); when it is long, one fewer. After a game frame that came too late anyway, the lead aimed for grows by a quarter refresh, up to two refreshes; after about 8 s without one it shrinks again, down to half a refresh. The cost is delay: what the player sees is one or two refreshes (17 to 33 ms at 60 Hz) older than with the third round.

**Why the time asked for went.** The third round asked Android to show a frame at a time worked out in advance. Android reads such a time against the moment the frame will light up, not the moment it takes the frame, and how far apart those two are on this phone is not known: asked a little too early, two frames land in one refresh and the first is never seen. Now a frame is only sent once the one before it is reported on screen, with no time asked for, so two of ours cannot land in one refresh. While a frame of ours is on its way the daemon's transaction carries that same frame again, which changes nothing whichever refresh it lands in. What this depends on: Android's report must reach the app early enough to send the next frame for the next refresh. The `F7 fg` line states it ("a frame on screen is heard of N ms later"); at 60 Hz it must stay under about 12 ms. **This is the first thing to read in the next phone run.**

**The panel's refresh rate** now comes from Android (the app passes `Display.getRefreshRate` at the start, every 30 s and on a screen change), not from the shortest interval seen, which read 33 ms whenever nothing reached the screen one refresh apart and then stopped generation for good. If frames are seen clearly closer together than the stated rate (Android can state a lower rate to one app than the panel runs), the seen value is used.

**The books: why a refresh got no new frame.** Every refresh that goes by without a new frame is counted against a cause:

| Cause in the report | What happened | What helps |
|---|---|---|
| game frame late | the game's frame came after the frames in hand had run out, or under half a refresh before its turn | a frame cap the game holds all the time, lower settings, a cool phone |
| game too slow for in-between frames | game frames over 100 ms apart (under 10 fps, or a stall; 60 ms until 13 Dec): they pass as they are | a cool start, lower settings; memory, if free RAM is low |
| ready but shown late | the frame was handed over in good time and still reached the screen a refresh or more late | the report says which: Android's report came too late (a limit of this timing), the in-between frames take too long on the GPU, or the phone was hot or busy |

Also counted: frames in hand thrown away (the queue fell too far behind: a jump in the motion), two frames in one refresh (one never seen), the refreshes given to a game frame (2.00 is one in-between frame each), how often one more or one fewer was made, the lead and its aim. The `F7 fg` and `F7 meter` trace lines carry them, the panel shows the last 3 s ("missed: game late 3, too slow 0, shown late 0"), and the report's first lines name the main cause and what helps.

**What it cannot do.** It cannot make a frame the game has not drawn yet: a game frame later than the frames in hand still leaves a repeat. In-between frames at a third or a quarter of the way are drawn from the same motion search as the halfway one. On four drawn pans with a HUD (12 to 48 px a frame; Mesa's software renderer on a desktop, no game frame) they come out like the halfway frame: 32.7 to 35.6 dB against the true frame at a third, two thirds and a quarter, where halfway reads 32.7 to 37.4 and a plain mix 21 to 29. The game-like scenes (a fixed object over a moving street, posts) are measured only halfway. At 120 Hz a 30 fps game would need three in-between frames a game frame, three times the GPU work.

Desktop tests (`test/host_present.c`, 25 cases, with ASan and UBSan): this file now plays Android refresh by refresh (a transaction is taken at the first refresh at least 4 ms after it was applied, in order, and reported 3 ms later), and the picture part's stand-in buffers carry the game's time, so the screen's order and every repeat are checked.

| Case (60 Hz unless said) | Result |
|---|---|
| steady 30 fps | a new picture every refresh, half a game frame at a time, no repeat |
| steady 20 fps | two in-between frames a game frame, no repeat |
| steady 25 fps | 89 game frames in two steps, 60 in three, no repeat |
| 33 and 50 ms gaps in turn | the count follows the gap, no repeat |
| gaps of 24 to 46 ms at random (900 frames) | 3 of 1,768 refreshes repeat (0.2 %); lead aimed for 31 ms by the end |
| one game frame 25 ms late | 2 repeats, booked to the game, then smooth again |
| frames that always come 2 ms before a refresh | one repeat, then a refresh in hand |
| two frames 12 ms apart, then a 55 ms wait | none dropped, no repeat |
| Android misses two refreshes | 2 booked as shown late, then smooth again |
| Android's report 14 ms late | no doubling possible: the game's own frames are shown, every refresh booked as shown late, the delay named |
| the drawing takes 7 ms, frames reach the screen meanwhile | their reports are handled at once (the drawing is done outside the timing's lock): steady 30 no repeat; uneven gaps, 5 of 1,080 refreshes repeat |
| panel at 120 Hz, Android states 60 | found from the screen; three in-between frames a game frame |
| 7.5 fps game | frames pass as they are; 133 refreshes booked to the game |
| steady 15 and 12 fps (from 13 Dec) | three and four in-between frames a game frame, a new picture every refresh |
| game frames 55 to 95 ms apart at random (from 13 Dec) | 7 of 1,356 refreshes repeat, none dropped |

These are a model of Android, not the phone: the model's 4 ms and 3 ms are assumptions.

## Fifth round: how right the frames are, and a longer search (12 Dec 2026)

Not yet run on the phone. Two things: a check of the generated frames against real ones, which logs and never holds a frame back, and the first fix it pointed to.

**The check.** About once a second (while in-between frames are being made) the library holds a real game frame out, makes it again from the game frames before and after it, and compares the two in 32 px squares. That is the only measure against a true picture a generator can take of itself. It spans twice the motion of a frame shown on screen, so it reads harsher than the screen is. When the game's frames come unevenly, the frame held out is not exactly halfway in time between its neighbours, which also makes it read worse than true. It costs one more search and drawing a second, and one small read-back (40x23 values) a frame later.

What it logs, in the `F7 fg` trace line (since the last line) and through the meter (per 30 s window and in the report, GameNative patch 0058):

| Figure | Meaning |
|---|---|
| off by x % | the average difference from the real frame, in % of full brightness; beside it, what a plain mix of the two frames would give |
| worst areas | the same for the worst 2 % of squares |
| clearly wrong | the share of squares off by 4 % or more |
| whole areas lost | wrong squares whose surroundings (80 px around) are mostly wrong too, or whose motion was at the search's reach: the picture moved too fast for the search, or was too busy to follow. Seen as a doubled picture |
| edges or wobble | wrong along a line: neighbouring blocks moved differently by over 3 px. The edge of a thing that moves differently from what is behind it; where wobbly and doubled lines come from |
| wrong match | vectors agree, yet the result is worse than a plain mix: a repeating pattern matched one step off |
| appeared or hidden | none of these: something came into view, was covered, or the light changed. Two frames cannot show it |
| worst most often | which ninth of the picture held the worst square (top left to bottom right) |

**Nothing is held back for it.** A poor reading changes no frame on screen: it is written down so the cause can be fixed. The top and bottom of "worst most often" assume the stored frame's first row is the picture's top [inferred from the buffer's layout, not checked on the phone].

Against the truth on the drawn scenes (Mesa's software renderer, a desktop): the check reads 0.7 to 0.9 of the true error and ranks the scenes the same; a still picture reads 0; posts and a street of thin things read 18 % wrong, nearly all "edges"; a 400 px pan reads 86 % wrong, nearly all "whole areas lost".

**The fix it pointed to: a long search.** The first reading on drawn scenes was a 150 px pan with 75 % of the picture wrong: the first search reaches 96 px a game frame, and past it every frame came out as a plain mix. A fast turn or fast driving at 20 to 30 fps moves the picture further than that. A new first pass searches one level coarser over a wider window (6 by 4 blocks of 32 px each way: about 380 px sideways and 250 px up and down, roughly), and the old first search then also looks around what it found. It only adds candidates, and a longer vector must match better to win. The edge rule (a strip at the frame's edge takes the vector from further inside) widens with the motion found.

| Pan a game frame (1280x720) | Before (dB) | After (dB) | A plain mix (dB) |
|---|---|---|---|
| 90 px | 38.4 | 38.7 | 18.7 |
| 120 px | 28.7 | 32.2 | 17.6 |
| 150 px | 18.7 | 24.4 | 16.8 |
| 200 px | 16.0 | 24.9 | 15.5 |
| 130 px across and 70 px down | 21.1 | 26.0 | 15.7 |
| 120 px up | 25.2 | 28.1 | 17.1 |
| 300 px | 13.8 | 15.4 | 13.8 |

Drawn scenes on a desktop, not the game. The check's reading of the 150 px pan fell from 75 % wrong to 15 %; what is left sits beside the fixed HUD and in a patch of thin bars near the frame's edge. Slow scenes are unchanged to 0.05 dB, but for three: a turn 0.3 dB lower (34.3 to 34.0), a diagonal chase 0.2 higher, and a cut between two look-alike pictures 0.7 lower (the test's allowance for that case went from 2.0 to 2.5 dB under a mix). 300 px a frame is still a mix. The drawing took 15 to 20 % longer on the software renderer; on the phone it is unmeasured (the `F7 fg` line's GPU ms per in-between frame shows it). If the phone's driver cannot build the long search's shader, the library says so in its trace line and works as before it.

## The queue's first run on the phone, and a wider range (12 Dec 2026, 23:55 UTC, APK 49dcb41)

One session of GTA V Enhanced, 6.5 minutes, with the meter's with and without test. **It started warm** (thermal status 1, heat headroom 0.85, battery 35.2 °C; status 2 from 93 s, 3 from 336 s) and ran short of memory (free RAM 8.4 GB to 1.2 GB, swap 1.7 to 11.0 GB), so its speed is a hot phone's: the game drew 12 to 19 fps. What it does show [F7]:

| What | Reading |
|---|---|
| Android's report of a frame on screen | 2.8 to 3.9 ms after it is shown (5.4 ms in the last, slowest line): the every-refresh pacing has the time it needs (under about 12 ms) |
| Two frames in one refresh, frames never seen, queue thrown away, failures | 0 in every window |
| Stand-ins taken | 5 of 5; the long search's shader built (no fall-back note) |
| GPU time for an in-between frame | 2.7 to 5.2 ms (worst 6.2) |
| Refreshes with a new frame | 42 % (26.6 a second with, 17.6 without) |
| Why not more | nearly all booked as "game too slow": game frames usually 65 ms apart, just over the 60 ms limit, so most got no in-between frame. Late game frames 27, shown late 39, of about 3,900 |
| Accuracy check, 27 checks | off by 1.17 % against a plain mix's 1.54 %; 7.9 % of the picture clearly wrong, 5.7 % as whole areas lost, 2.0 % as edges |
| The same by window | 0.5 % wrong with the game near 16 fps in a calm scene; 13.6 % and 39 % wrong (worst check 64 %) in windows at 12 to 18 fps |

The accuracy check spans two game frames, so at 15 fps it compares pictures 130 ms apart: far past what the search follows. It says the search loses whole areas at that span; it does not say how a frame shown (65 ms span) looks. The report's cause counts did not add up to its total (4,317 of 3,893): the causes are counted where they happen and the total from the frames reported on screen; the report now gives causes as shares (GameNative patch 0059).

**What changed after it.** The range is now game frames 22 to 100 ms apart (10 to 45 a second), with up to five in-between frames a game frame (`F7FG_STEPS_MAX` 6, the queue 10, 14 buffers of our own). At the 15 fps this run sat at, each game frame gets three in-between frames instead of none. Timing tests: a steady 15 and 12 fps give a new picture every refresh; frames 55 to 95 ms apart at random, 7 of 1,356 refreshes repeat. What it cannot do: a stall (one frame 100 ms or more late) still shows as a freeze, because the frames that would fill it do not exist until the late frame arrives; and in-between frames across 65 to 100 ms of motion will be wrong more often than at 33 ms. The accuracy lines of the next run say how often.

## Sixth round: a floor, and a 30 goal (13 Dec 2026)

Written after the 13 Dec 00:52 UTC run on the 0059 app [F7]: 10 minutes of GTA V Enhanced from a warm start (thermal status 2 throughout), with the meter's with and without test. The game drew 22 to 26 fps for its first two minutes in play and then 8 to 12, as free RAM fell from 8.6 GB to 0.7 GB and swap grew to 12.2 GB. The accuracy check (two game frames apart, so harsher than the screen) followed the rate: 5 to 9 % of the picture clearly wrong at 22 to 26 fps, 24 to 46 % at 10 to 15 fps, nearly all "whole areas lost" and "edges". The 13 Dec range (down to 10 fps) filled the screen at those rates with frames that were wrong more than a third of the time. Not yet built or run on the phone.

**The floor.** Generation stands aside while the game is under a chosen rate, 20 fps unless the owner picks 25, 15 or 10 (GameNative patch 0060, **F7 frame generation: goal and floor…**): the game's own frames are shown, and the books put those refreshes on "game too slow". It goes by the game's frame gap smoothed over about eight frames, with a stall counted as 200 ms at most, and comes back at nine tenths of that gap (off under 20, on again at 22), so it does not switch frame by frame and one long stall does not hold it for seconds. A single frame may still be half as long again as the floor's gap (75 ms at a floor of 20) before it passes as it is. `f7fg_present_tune(hold_gap_ms, pace)`; the `F7 fg` line says whether it holds now and how many game frames it passed.

**The 30 goal.** With a pace of 2 each shown frame stays up two refreshes of the 60 Hz screen: the queue carries the frame again for the second refresh (a transaction of ours with the same buffer, whose report still tells the panel's refresh but is not counted as a new frame). A game at 15 fps gets one in-between frame a game frame instead of three, from the same search; at 12 fps the pictures stay up two or three refreshes; at 17 fps or more the game's own frames are shown. Lateness is counted in turns of two refreshes. With this goal the floor is 10.

**What it does not change:** the picture part. An in-between frame across 65 ms of motion is no more right than before; the 30 goal makes fewer of them and the floor makes none under 20.

Desktop timing tests added (`test/host_present.c`, 27 cases now, ASan and UBSan; the 22 earlier cases print exactly what they printed before): a game at 18 fps under a floor of 20 passes as it is with every repeat booked to the game; 30 fps is filled as before; a 900 ms stall holds generation for 4 frames; 30, then 15, then 30 fps: held within eight frames, back within a second, no frame dropped; the 30 goal at 15 fps: one in-between frame a game frame, every picture up two refreshes, the meter reads 30.0 shown and even over 97 %; at 12 fps two or three refreshes; with no rate from Android the refresh is still learnt; frames 55 to 95 ms apart: none dropped or unseen.

**Tried on the desk and left out: the vector at the screen's edge carried on as the motion changes.** In a zoom or a turn the motion changes across the picture, so the vector found further inside is wrong at the edge, and 47 to 82 % of the error in drawn zooms (4 to 25 %) and turns (4 to 12 degrees) sat in the 64 px border. Carrying the vector on along its slope made those scenes worse by 0.0 to 1.2 dB (a 8 % zoom 30.5 to 29.6 dB; a 4 degree turn 28.7 to 27.4), so it is not in.

## The frame meter: fps and smoothness, with and without (12 Dec 2026)

Built and tested on a desktop; ran on the phone on 12 Dec (21:39 UTC run). It is in APK builds from GameNative patch 0055 on; 0056 adds free RAM and swap to each window, keeps the panel through a fold or unfold, and leaves windows from before the game out of the summary; 0057 (not yet run) adds why a refresh got no new frame, as in the fourth round above.

the game's menu › **Try a set-up (F7 tests)** › **Frame meter…**, then one of:

- **Panel over the game (top left)**: measures whatever the session runs, frame generation or not.
- **With and without test**: frame generation runs 30 s, is held 30 s, and so on, in one session, at the same heat and in the same place. Choose **Frame generation…** › **F7 frame generation 2x** first. Stay in one place or drive one road for 4 minutes or more.
- **Last report** › **Share**: the report as text, into any app.

Each applies from the next Play. With F7 frame generation on, the trace lines and the report are written even with the meter set to Off.

What it shows:

| Word | Meaning | Good, at a 30 cap on the 60 Hz screen |
|---|---|---|
| drawn | frames the game made each second | 30 |
| shown | frames that reached the screen each second | 60 with frame generation (the screen's own rate), 30 without |
| even | share of shown frames that stayed up the usual time, within 3 ms | near 100 % |
| hitches | shown frames that stayed up at least a quarter longer than usual | few |
| longest | the longest any frame stayed up | 17 ms with, 33 ms without |
| the strip | one bar per shown frame, newest on the right: green the usual time, amber longer, red twice as long or more | all green, all one height |

Where it goes:

- **The panel**: the last 3 s, renewed twice a second. In the test it also says which half is running and each half's result so far. It hides when the game's frames stop.
- **The trace**: one `F7 meter` line every 30 s (the last 28 s, so the 2 s after a switch are not judged).
- **`Download/F7/frame-report.txt`**, rewritten every 30 s: a summary with and without (middle values of the 30 s windows), a few plain sentences as a rule of thumb, and one line per window with the time between game frames (usual, 95 %, 99 %, longest), in-between frames made, game frames overtaken, GPU ms per in-between frame, the share of badly matching blocks, heat and the screen's rate. It holds no names or paths. Windows with fewer than 30 frames (loading, a paused game) are left out.

How it measures: the library sees every game frame on its way to the screen. "Drawn" is counted when a game frame arrives; "shown" from the time Android reports for each frame it put up (the latch time of that frame's transaction), the same way with generation on, held or off. Held, every frame passes straight through and the picture part keeps its memory.

What it cannot show: what the picture looks like. Smears and double edges need a screen recording; the share of badly matching blocks is only a hint. Outside a Gamescope session the panel falls back to the app's own counter (drawn only).

## How it works

Three parts, each small enough to test alone (`src/`):

| File | Part | What it does |
|---|---|---|
| `f7fg_core.c` | The picture | OpenGL ES 3 shaders. A coarse-to-fine, two-sided block search on brightness finds, for each 8x8 block of the middle frame, where it was in the earlier frame and where it is in the later one. The middle frame is the average of those two places. Fall-backs: a pixel that did not change stays as it is (keeps the HUD steady); where the two places disagree, a plain mix; near the frame's edge, the vector of the picture further inside and the one frame that shows the pixel; at a cut, the later frame. A long search ahead of it follows fast motion, and about once a second a real frame is held out and made again to measure how right the result is (fifth round). |
| `f7fg_present.c` | The timing | Stands in for the calls the daemon makes to show a frame. For each game frame it has the picture part draw as many frames as the screen has refreshes to fill and queues them; the screen gets one every refresh, each sent when the one before is reported on screen. It keeps the books on every refresh without a new frame. The daemon's bookkeeping stays true: queued frames are copies in buffers of ours. |
| `f7fg_hook.c` | The way in | The daemon (`libgamenative_drm.so`, prebuilt) finds Android's surface functions with `dlsym`. Its `dlsym` import is pointed at ours, which hands it stand-ins for five of them. The file on disk is not changed. |
| `f7fg_android.c` | The glue | The OpenGL ES context, reading the game's `AHardwareBuffer`s, four buffers of our own for the in-between frames, fences, and the JNI calls of `app.gamenative.f7.F7Fg`. |

Switched off, every call passes straight through.

## What it costs and what it cannot do

- **Two to three refreshes of delay** (33 to 50 ms at 60 Hz): the game frame is shown after its in-between frame, and the queue keeps one to two refreshes in hand so uneven game frames do not leave a gap.
- **GPU work** for every in-between frame, on the phone's own driver: unmeasured here, and the accuracy check adds one more search and drawing a second. The `F7 perf` lines show GPU load and heat; compare with a run without it.
- It helps most a game that **holds its cap**. Between 10 and 45 fps it fills every refresh (17 to 45 until 13 Dec); under 10 fps it stands aside by itself. It cannot hide a stall.
- Motion is estimated from two pictures, so it can be wrong: expect a faint double edge beside a thing that moves differently from what is behind it (the character or car when the camera turns), and thin things that cross faster than the scene (posts, poles) vanish or flicker. Motion past the search's reach comes out as a mix: on drawn pans the long search (fifth round) follows about 200 px a game frame at 1280x720 with losses and 120 px well; 300 px is a mix. The HUD should stay steady.
- Meant for 60 Hz. At 120 Hz a 30 fps game gets three in-between frames a game frame (three times the GPU work), and a slower game runs past the four steps it can make.

## Tests (desktop)

`cd kit/f7fg/test && python3 -m unittest test_f7fg` (needs a C compiler; the picture test also needs Mesa's EGL and OpenGL ES 3 development files, numpy and Pillow). No workflow runs them (12 Dec: the repository has none named for `kit/f7fg`): run them by hand after any change here; on Debian or Ubuntu the picture test needs `apt-get install libegl-dev libgles-dev libegl1 libgles2 libgl1-mesa-dri libegl-mesa0`. The APK workflow compiles the library for Android with the NDK.

- **Picture** (`host_core.c`, `scenes.py`, `run_scenes.py`): 29 drawn scenes and five fast pans (120 to 200 px) with a known true middle frame, on Mesa's software renderer; the accuracy check is run on nine of them and must read between 0.55 and 1.15 of the true error and name the cause (a 400 px pan as whole areas lost, posts as edges); `python3 run_scenes.py /path/to/host_core [folder for PNGs]` prints every scene's dB and its worst areas. The test holds each scene a few dB under what it reaches today (table in "Second round" above). A cut to an unlike picture shows the later frame exactly; a cut between two look-alike pictures gives a mix for one frame, which is accepted.
- **Timing** (`host_present.c`): this file plays the daemon, Android (refresh by refresh) and the picture part. Checked: a new picture every refresh at a steady 20, 25 and 30 fps and with uneven gaps, the order on screen, no frame dropped or unseen, every repeat booked to its cause, recovery after a late frame or missed refreshes, a panel faster than stated, a small plane (the pointer) passes untouched, a released layer gets no late frame, an unapplied transaction leaves nothing behind, a failing picture part passes frames through and switches itself off, and the meter with generation off, on and held. The cases and results are in the fourth round's table.
- **Hook** (`host_hook.c`): one library's `dlsym` import is redirected, nothing else.

What the desktop cannot show: whether the phone's driver takes the shaders, whether Android paces the two transactions one refresh apart, and what it costs. The `F7 fg` trace line reports each: `stand-ins taken 5 of 5`, `game frame 16.7 ms after its in-between frame`, `ms of work a frame`, and the last problem. From APK builds after 9ee955d the line also carries `GPU x ms per in-between frame`, read from the driver's timer query (EXT_disjoint_timer_query) on one frame in 32: multiply by the frames a second for the GPU share it takes. About once a second it also reads back how well the motion search did (`match error`, `badly matching blocks`, how often a frame was `taken for a cut`): the numbers to tune from after the first run. The cut test is cautious on purpose (60 % of blocks must fail): calling ordinary motion a cut would switch the generation off without a word.

## Building it into the app

Patch `kit/gamenative/patches/0043` adds the app side and `tools/build-f7-fg.sh`. The APK workflow runs that script with `F7FG_SRC` pointing at `kit/f7fg/src`. To rebuild the tree by hand: clone GameNative at `c1dc119`, `git am` the patches, then `F7FG_SRC=<this repo>/kit/f7fg/src bash tools/build-f7-fg.sh`.

Checked on GameNative `c1dc119`'s daemon (build 20260926-1): it imports `dlsym` through one jump slot and has no `JNI_OnLoad`, so the stand-ins are in place before its first look-up. A different daemon build may differ; the app then says frame generation is not possible and nothing is changed.
