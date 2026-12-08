import json
E = []
def e(i, c, o, n, w): E.append({"edit": i, "column": c, "old": o, "new": n, "why": w})
# C15.7
e("C15.7", "conclusion", "other apps closed first.",
  "other apps closed first; before that, Settings › Developer options › Disable child process restrictions on and the five unrecorded settings written down (ENHANCED.md step 4, C17.5).",
  "kit/wine/ENHANCED.md step 4 (added 5 Dec) puts these first, before the first start; the line claimed to give steps 3 to 5")
e("C15.7", "from", "L15.19, D15.42", "L15.19, D15.42, C17.5", "the added precondition is C17.5's")
# S15.6
e("S15.6", "effect", "DXVK_CONFIG's two options make the game budget less;",
  "DXVK_CONFIG's two options lower only the adapter description DXVK reports, not QueryVideoMemoryInfo's budget (D14.63), so the game budgets less only if it sizes from the description (L14.47);",
  "D14.63 (expert/dxvk/10, section 6) and DXVK at the pin 736e80b, src/dxgi/dxgi_adapter.cpp lines 488-508 (caps only DedicatedVideoMemory/SharedSystemMemory) and 305-313 (Budget from the heaps' memoryBudget); S14.4 carries the same mark")
e("S15.6", "from", "L14.10, D14.43", "L14.10, D14.43, D14.63, L14.47", "the effect now rests on D14.63 and L14.47")
# B16.4
e("B16.4", "build", "0001–0006 apply there (`41de9fd`, git am, 5 Dec).",
  "0001–0006 apply there (`41de9fd`, git am, 5 Dec: [audit/2026-12-05](../audit/2026-12-05/README.md), \"What it found that matters most\").",
  "no chain line records the git am at 41de9fd; audit/2026-12-05 README lines 134 and 209 do")
e("B16.4", "rests on", "D16.23, D16.24, D16.51", "D16.23, D16.24, D16.51, D16.57",
  "D16.57 gives 41de9fd as master on 5 Dec, six commits past f674209")
# C16.3
e("C16.3", "status", "Open: no F7 GameNative APK has run (O16.1).",
  "Open: no F7 APK's first game start is logged (O16.1); one ran on the phone on 3 Dec, recorded only for patch 0004's Show CD key (D16.53; which APK: O16.7).",
  "D16.53 [F7] and kit/gamenative/README.md line 24: an F7 APK ran patch 0004 on the phone on 3 Dec; no record of a game start in it")
# D16.34
e("D16.34", "fact", "**0004 ran on 3 Dec and timed out (D16.53, D8.50).**",
  "**0004 ran on 3 Dec: *CancellationException*, a request Steam did not answer within JavaSteam's timeout or one cut by a dropped connection (D16.53, D8.50).**",
  "kit/gamenative/README.md line 24 and D16.53 give both mechanisms (timeout, or SteamClient.onClientDisconnected cancelling pending jobs); which one is not known")
# D16.38
e("D16.38", "source", "[GameNative 01](../research/gamenative/01-builds-and-versions.md), section 4",
  "[GameNative 01](../research/gamenative/01-builds-and-versions.md), section 4; [kit/gamenative README](../kit/gamenative/README.md), \"How they were checked\" (the install job) and \"Build\" (c0115b2 on the ref)",
  "the install check and c0115b2 on refs/builds/gamenative-f7 are in the kit README (lines 21 and 30), not in FULL-STEAM.md, whose Status still has 51f07a6 on the ref")
# D16.53
e("D16.53", "label", "[F7]; [doc] (JavaSteam's cancel, as the kit's README reads it)",
  "[F7]; [doc] (JavaSteam's cancel, as the kit's README reads it); [inferred] (the two possible causes)",
  "the two causes in the parenthesis are not in kit/gamenative/README.md (only the two mechanisms and 'To see why, run it again'); they come from the exam grading's own reading (chain/exam/grading/gamenative.md line 186)")
# S16.2
e("S16.2", "where", "c1dc119eeb41… by default (both APKs)",
  "c1dc119eeb41… by default (all three APKs so far: D8.22, D16.38, D16.54)",
  "three F7 APKs on c1dc119: 3686bc9 (D8.22), 51f07a6 (D16.38), c0115b2 (D16.54); workflow default c1dc119eeb41a19a6a1616431e0855e0124d9482 (.github/workflows/gamenative-f7.yml lines 15-17)")
e("S16.2", "effect", "41de9fd six more, #2562 among them (D16.51)",
  "41de9fd six more, #2562 among them (D16.57, D16.51)",
  "D16.57 names the six commits; D16.51 only #2562")
e("S16.2", "state", "untested: both APKs are on c1dc119 (B16.1)",
  "untested: all three APKs are on c1dc119 (B16.1, D16.54)", "as for Where")
e("S16.2", "from", "D16.49, D16.51, L16.12", "D16.49, D16.51, D16.57, D16.54, L16.12", "the cells now cite D16.57 and D16.54")
# D14.392 (outside the group: D17.38's side note)
e("D14.392", "fact", "Refines D17.38: which two Sarek builds the list holds.",
  "Refines D17.38: what Sarek's own options are (D14.393 names the list's two Sarek builds).",
  "D14.392's text names no Sarek build; D14.393 (upstream-dxvk/19, section 4) does: 1.10.9 and 1.12.0")
# O17.12
e("O17.12", "we expect", "On, as D17.31 says",
  "The flag empty or `true`, so the limit on [inferred], as no record has the switch turned on; `false` if it is on (FPS 06, section 5). D17.31 (replaced) read only the global setting, so it is no ground (L17.16)",
  "D17.31 is replaced by D17.57, L17.16: the doctor of 2 Dec did not read this flag; research/fps/06 line 187: 'false is expected with the switch on [inferred]'")
e("O17.12", "it decides", "D17.31", "L17.16, S17.32's state and C17.5's status (D17.31 (replaced))",
  "what the read now settles is L17.16's open point, S17.32's state and C17.5's status")
with open("edits.jsonl", "w") as f:
    for x in E: f.write(json.dumps(x, ensure_ascii=False) + "\n")
