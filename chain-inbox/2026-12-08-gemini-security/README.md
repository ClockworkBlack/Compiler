# Gemini round of 8 Dec 2026, report 01: platform security and GPLv3 (staged)

> The chain IDs in this file were rewritten to the merged chain's IDs by the merge of 8 Dec 2026; the old-to-new map is [map-gemini-fact-check.tsv](../../audit/2026-12-08-merge/map-gemini-fact-check.tsv) (this round's IDs) and the other `map-*.tsv` files beside it (the earlier line of work's).

The staged lines of the fact-check of [report 15/01](../../research/15-gemini-platform-and-observability/01-raw-security-and-gplv3.md), from its four batches: [A, broadcasts and IPC](../../research/15-gemini-platform-and-observability/work/r1a-broadcasts-ipc.md) (GA), [B, pinning and signing](../../research/15-gemini-platform-and-observability/work/r1b-pinning-signing.md) (GB), [C, GPLv3](../../research/15-gemini-platform-and-observability/work/r1c-gplv3.md) (GC) and [D, the CI release](../../research/15-gemini-platform-and-observability/work/r1d-ci-release.md) (GD). The fact-check report is [15/03](../../research/15-gemini-platform-and-observability/03-fact-check-security-and-gplv3.md). Every line was checked at its outside source on 8 Dec 2026; none is [F7]. Licence lines are general information, not legal advice.

On 8 Dec, 36 of the 43 staged lines were folded into links 4 and 18. Their full text is in the batch files (each batch's table "What this changes in the chain"). The 7 lines below were not folded, and stay here in full.

## Where each line went

| Chain line | Staged lines folded into it | What |
|---|---|---|
| D4.72 | GBD6, GBD7, GDD1, GDD2 | Developer verification: store installs only since 30 Sep 2026; adb needs none (refines D10.149, which had the stores and adb's exemption) |
| D4.73 | GAD1, GAD2, GAD8 | When one key is needed; knownSigner and a shared sender identity across keys (refines D4.42) |
| D4.74 | GAD3, GAD6 | What reaches another app without `<queries>`; Safer Intents off by default (partly replaces D4.43 and D4.24's aside) |
| D4.75 | GAD4, GAD5 | Broadcasts skip stopped apps, may wait while cached, 10 s limit (refines D4.67) |
| D4.76 | GBD1, GBD2 | Android 16's update rule and signing blocks, read in code |
| D4.77 | GBD3 | The certificate-history APIs |
| D4.78 | GBD4, GBD5 | Update ownership prompts only; the target-SDK floor (with D4.77, partly replaces D4.29) |
| L4.23 | GAL1 | Launch engines explicitly; a broadcast is a hint |
| L4.24 | GAL2 | A key check across keys only between owner-built apps |
| L4.25 | GBL2 | Pin the history and its newest entry (B4.2 rewritten) |
| L4.26 | GBL3 | The owner's adb route is untouched |
| D18.404 | GCD1, GCD2, GCD6 | §6(d) and the FSF FAQ: complete source, exact version, no exact hash needed |
| D18.405 | GCD3 | §8 termination and its cure |
| D18.406 | GCD4, GCD5, GDD5 | §5(a), §5(d), no signing key (refines D18.83 and D18.39) |
| D18.407 | GDD3 | The F7 APK is public on refs/builds/banana-f7 and as an artifact |
| D18.408 | GDD4 | GitHub's automatic source archive, release and artifact limits |
| D18.409 | GDD6, GDD7 | v2-only signing script; target SDK 35 |
| L18.54 | GBL1 | The new team's key is a new app (C18.5 stands) |
| L18.55 | GCL1 | The archive holds the packer libraries' source (with L18.56 refines L18.16 and C18.6; B18.1 kept as the owner's pointer route of 8 Dec, so the full copy is the **source_archive** switch) |
| L18.56 | GDL1 | The public copies most likely convey the APK now |
| O18.27 | GCO1, GDO1 | Upstream's §7 terms and licence screen |

## Not folded

### Data

| ID | Data | Label | Source | Belongs to |
|---|---|---|---|---|
| GAD7 | Android 16: ordered-broadcast priority holds only within one app process, and priorities are clamped to (SYSTEM_LOW_PRIORITY + 1, SYSTEM_HIGH_PRIORITY − 1). Android 16 hardens intent redirection (an intent nested in another intent's extras) by default, with `Intent.removeLaunchSecurityProtection()` as the opt-out. Checked at source. Not folded: the shell sends no ordered broadcasts and nests no intents, so no chain line moves | [doc] | https://developer.android.com/about/versions/16/behavior-changes-all (4 Dec 2026); [batch A](../../research/15-gemini-platform-and-observability/work/r1a-broadcasts-ipc.md), row 10 | link 4; adds to D4.75 only if the shell ever uses ordered broadcasts |
| GBD8 | APK Signature Scheme v4: an ordinary app cannot use incremental installs (`setDataLoaderParams` needs INSTALL_PACKAGES and USE_INSTALLER_V2, both system-only). `adb install --incremental` does use a v4 `.idsig` file beside the APK, "only supported on certain devices". Checked at source. Not folded: B4.2 never planned v4, so no chain line moves | [doc] | AOSP android16-qpr1-release PackageInstaller.java L3478–3490, DataLoaderService.java L55 and L217; https://developer.android.com/tools/adb; [batch B](../../research/15-gemini-platform-and-observability/work/r1b-pinning-signing.md), row 3 | link 4; B4.2 (nothing to add) |
| GCD7 | FSF licence list: "Creative Commons NonCommercial, any version" and "Noderivatives, any version" each "does not qualify as free" (listed as documentation licences); CC BY-SA 4.0 "is one-way compatible with the GNU GPL version 3"; "like all CC licenses, it should not be used on software". Checked in a copy of the list (revision of 8 Apr 2025). Not folded: it confirms D18.48 and moves nothing | [doc] | FSF "Various Licenses and Comments about Them", #CC-BY-NC, #CC-BY-ND, #ccbysa; [batch C](../../research/15-gemini-platform-and-observability/work/r1c-gplv3.md), row 23 | link 18; confirms D18.48 |
| GCD8 | CC BY-NC-ND 4.0 grants only "reproduce and Share the Licensed Material … for NonCommercial purposes only" and "produce and reproduce, but not Share, Adapted Material" (§2(a)(1)(A)–(B)); GPLv3 §12: if a licence and another obligation cannot both be met, "you may not convey it at all". Checked at source. Not folded: it gives D18.48's "no code from today's lsfg-vk" its clauses, and moves nothing | [doc] | CC BY-NC-ND 4.0 and GPLv3 (SPDX texts); [batch C](../../research/15-gemini-platform-and-observability/work/r1c-gplv3.md), row 24 | link 18; confirms D18.48 |

### Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| GAO1 | On this phone (Samsung's Android 16 build): does a `setPackage()` broadcast with `FLAG_INCLUDE_STOPPED_PACKAGES` reach a manifest receiver of a force-stopped app, and is the same broadcast without the flag dropped? Expected: yes and yes, from AOSP's Android 16 source; Samsung's build is unread. Not folded: worth running only if the shell ever relies on broadcasts (L4.23 says it should not) | Two test APKs over adb: force-stop the receiver, send both broadcasts, read its log | adb; two small test APKs | D4.75 for this phone |
| GBO1 | Does the phone's Android 16 firmware enforce target SDK 33 (the source) or 34 (Google's page) for updates with no prompt? Expected: 33, as the firmware is a June 2025 build like `android16-release`. Not folded: only a shell that installs engines would need it | Install a target-33 test APK twice through a session with `USER_ACTION_NOT_REQUIRED`; see whether the second asks | a shell build | D4.78's floor on this phone |
| GBO2 | The v3.2 page (Android 17's post-quantum signing block `0x70e1c89f`, ML-DSA-65/87) as written. Not folded: it changes nothing on Android 16, and no update is planned (STATE) | Fetch source.android.com/docs/security/features/apksigning/v3-2 once the host is allowed | network access | D4.76, only after an update to Android 17 |
