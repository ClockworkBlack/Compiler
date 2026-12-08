# Link 22: GTA V after 3 December: Show CD key and Valve's own client

**Question.** On 3 December the F7 app's Show CD key ran for the first time and Valve's full Steam client was let update itself (route C). Did either get GTA V Legacy past "Activation Required"?

**Rests on:** [link 8](08-gta-v-on-the-phone.md) (B8.2, D8.46, C8.3, C8.6, O8.1) and [link 16](16-gamenative-app.md) (D16.34, D16.38). **Leads to:** [link 9](09-next-data.md) (O9.7) and back into links 8 and 16, whose rows name the lines here.

**Read in full:** [the GameNative kit's README](../kit/gamenative/README.md), "Build" and "How they were checked"; [FULL-STEAM.md](../kit/gamenative/FULL-STEAM.md), "C. No build: let Valve's client update itself (next, about 15 minutes)".

Folded in on 8 December 2026 from the facts of the branches merged on 4 December, each checked again at its source in the repository on 8 Dec. The sessions' own logs are the owner's and are not stored.

## Data

| ID | Fact | Label | Source |
|---|---|---|---|
| D22.1 | GameNative F7 patch 0004 (Show CD key) ran on the owner's phone on 3 Dec and answered *Could not get the CD key: CancellationException*. In JavaSteam that is a request Steam did not answer within 10 seconds (`AsyncJobSingle.setFailed` cancels the job on timeout); a refusal would read `Fail`. Why Steam did not answer is not known | [F7] (the answer); [doc] (JavaSteam's timeout) | [kit/gamenative/README.md](../kit/gamenative/README.md), "How they were checked" |
| D22.2 | Route C on 3 Dec: with `steam.cfg` replaced, Valve's client updated itself to manifest version 1769731672 (updater built 29 January 2026) and ran, but showed *steamwebhelper, a critical Steam component, is not responding*; `content_log.txt` and `gameprocess_log.txt` got no new lines, so it never reached a download or the launch | [F7] | [FULL-STEAM.md](../kit/gamenative/FULL-STEAM.md), "C. No build: let Valve's client update itself (next, about 15 minutes)", "Result of C (3 December)" |
| D22.3 | `GameNative-F7-c0115b2` was built on 3 Dec in CI: patches 0001–0004 and 0006 (keep the CPU awake while a download transfers) on `c1dc119`, without 0005; not yet signed | [doc] | [kit/gamenative/README.md](../kit/gamenative/README.md), "Build"; [patch 0006](../kit/gamenative/patches/0006-Keep-the-CPU-awake-while-a-download-transfers.patch) |

## Logic

| ID | From | Therefore |
|---|---|---|
| L22.1 | D22.1, D8.46, D8.10, B8.2 | Show CD key got no answer at all, where `steam-cdkey` got Steam's `Fail` (D8.10): B8.2's predicted *Steam answered Fail* did not appear, and the app shows neither a key nor a refusal. So it says nothing new about the key, and by itself it still gets none |
| L22.2 | D22.2, C8.6 | The `steam.cfg` route works for the update itself, so the December 2022 client was not the only fault: the current client stops at its web helper before it asks for any download. Route C is neither passed nor failed until the client gets past the helper |
| L22.3 | D22.3, D16.38 | Two F7 APKs now differ in what they carry: `51f07a6` has 0001–0005 (0005, the redistributables manifest, is route B's), `c0115b2` has 0001–0004 and 0006. Route B needs `51f07a6`, or a build with both 0005 and 0006 |

## Conclusions

| ID | From | Conclusion | Status |
|---|---|---|---|
| C22.1 | L22.1, L22.2, C8.3 | GTA V Legacy is still blocked by the account: neither Show CD key nor route C has got past it. Next: route C again with the client's GPU acceleration off (O22.2), else route B; Enhanced, with no CD key entry, stays the route to try (C8.4) | Holds, from one session of each on 3 Dec |

## Builds: what could be made, and what would prove it

| ID | Build | Rests on | Proof | Status |
|---|---|---|---|---|
| B22.1 | `GameNative-F7-c0115b2`: the F7 patches 0001–0004 plus 0006, which keeps the CPU awake while a download transfers | D22.3 | Signed with the owner's key, a large download in the F7 app finishes with the screen off | built: not signed, never run on a device |

## Open items: the data still missing

| ID | The missing data | How to get it | Needs | We expect | It decides |
|---|---|---|---|---|---|
| O22.1 | Why Steam did not answer Show CD key | The same tap with `adb logcat` running, the app logged on to Steam a minute before | phone, adb | A logon or connection state behind the timeout, not a refusal [inferred: a refusal would read `Fail`, D22.1] | Whether 0004 can ever show a key (L22.1) |
| O22.2 | Whether Valve's client gets past its web helper | In the client: *Restart Steam with GPU Acceleration disabled*, sign in by hand if asked, then send `connection_log.txt` and `content_log.txt` | phone, Steam (the owner's account) | Past the helper; then the 228980 download is refused again as on 2 Dec (`Failed to get CDN auth token`) [inferred: nothing here changes the account] | Route C (L22.2), then O8.3 |

## Where the detail is

| ID | Topic | Read | What is there |
|---|---|---|---|
| M22.1 | The full client's routes | [FULL-STEAM.md](../kit/gamenative/FULL-STEAM.md) | Routes A, B and C with their steps and results, and how to undo each |
| M22.2 | The F7 patches and builds | [kit/gamenative/README.md](../kit/gamenative/README.md) | Each patch, how it was checked, and which build carries which |
