# Report 15, part 1 (Claude): fact-check of Gemini's "Android 14–16 Platform Security and GPLv3 Compliance Audit for a Multi-Engine Shell and CI Release Pipeline"

> The chain IDs in this file were rewritten to the merged chain's IDs by the merge of 8 Dec 2026; the old-to-new map is [map-gemini-fact-check.tsv](../../audit/2026-12-08-merge/map-gemini-fact-check.tsv) (this round's IDs) and the other `map-*.tsv` files beside it (the earlier line of work's).

> **Status: 8 Dec 2026.** Raw report: [01-raw-security-and-gplv3.md](01-raw-security-and-gplv3.md). Batches, each claim read at its primary source: [A, broadcasts and IPC](work/r1a-broadcasts-ipc.md); [B, pinning, signing and installers](work/r1b-pinning-signing.md); [C, GPLv3](work/r1c-gplv3.md); [D, the CI release checklist](work/r1d-ci-release.md). [STATE.md](../STATE.md) has what is true now; where it and this report disagree, STATE.md wins. Nothing here was run on the phone. The licence points are general information, not legal advice.

## 1. Bottom line

1. **Apps signed with different keys can talk to each other: this holds.** A broadcast, an activity launch or a bound service between the shell and an engine needs no shared key (the chain had this as D4.42). New: one key is needed only to share a user ID, to hold a plain signature permission, or to declare the same custom permission name. A `knownSigner` permission (Android 12+) or a broadcast that shares the sender's identity (Android 14+) can check another app's key without sharing one (chain D4.73, L4.24).
2. **`<queries>` is not needed to start an engine or to send it a broadcast.** It is needed only to look the engine up or to start or bind its service. Our chain said otherwise in an aside (D4.24); the aside is now corrected (D4.74). "Safer Intents" is off by default on Android 15 and 16, so the `-n` launches stay valid unless an engine turns it on.
3. **A broadcast can miss an engine.** It never reaches an engine that was force-stopped (which C3.11 tells the owner to do) or never opened, unless the sender sets a flag. Android 14 can also hold it back while the engine sits in the background. So the shell starts an engine by an explicit launch and reads its status from files. A broadcast is only a hint (D4.75, L4.23).
4. **Certificate pinning: Android already does most of it.** Android 16's own code refuses an update signed by another key unless a rotation record names the old key (D4.76). A shell's pin should look for the expected certificate in the APK's certificate history, never in the leaf alone (D4.77, L4.25). Banana Native's release under the new team's key is a new app, now confirmed in Android's code: back up saves first, as C18.5 says (L18.54).
5. **Update ownership prompts the user; it does not block.** It never touches adb installs. An update with no prompt needs a target SDK of at least 33 (Android 16's source) or 34 (Google's page), so GameNative's GitHub APK (target 28) would always ask (D4.78).
6. **Developer verification is narrower than the chain said.** Since 30 Sep 2026 Google checks only installs from seven app stores in four countries, not sideloads. All apps follow in 2027. adb installs need no verification at all, not only no wait. The owner's adb route from the Chromebook is untouched, now and in 2027 (D4.72 replaces part of D10.149; L4.26).
7. **The GPL core is right, the stakes are overstated.** Put complete source beside every APK, in the same place: the FSF says "complete sources, not just diffs" (D18.404). But section 8 lets the licence come back: a fix within 30 days of a first notice restores it for good (D18.405). Section 5(a) asks for a dated "modified" notice on the work, not in every file. No signing key has to be disclosed: this now rests on the FSF FAQ (#GiveUpKeys) and is [doc] (D18.406).
8. **The F7 APK is already public, with no source beside it.** Every build force-pushes it to `refs/builds/banana-f7` in this public repository, and it is kept as a 90-day Actions artifact. So STATE item 11's source duty most likely applies now, not only from a first release (D18.407, L18.56; [inferred], not legal advice).
9. **The source archive must hold the copied packer libraries' own source,** not only their versions (L18.55). GitHub's automatic "Source code" archive is not enough: it lacks the upstream tree, and its hash can change (D18.408). The F7 signing script writes v2 only, so a key rotation would need apksigner (D18.409).
10. **How useful the report is.** No claim is wrong, and the main points hold. About a third are only partly right, though: wrong block IDs and clause numbers, a FAQ anchor that does not exist, GPLv2 wording given as GPLv3, and "blocked" or "immediate" where the source says a prompt or a cure period.

## 2. Scorecard

| Batch | Claims | Confirmed | Partly | Wrong | Unverifiable here |
|---|---|---|---|---|---|
| A: broadcasts and IPC (raw lines 1–292) | 24 | 17 | 6 | 0 | 1 |
| B: pinning, signing, installers (lines 37–94, 293–527) | 25 | 14 | 9 | 0 | 2 |
| C: GPLv3 duties (lines 37–94, 528–703) | 25 | 12 | 11 | 0 | 2 |
| D: CI release checklist and assumptions (lines 704–809, 1128–1155) | 30 | 15 | 12 | 0 | 3 |
| **All, as checked** | **104** | **58** | **38** | **0** | **8** |
| **Section 3, after merging 8 duplicates** | **96** | **54** | **35** | **0** | **7** |

The report's five assumptions (lines 1128–1155) all fit the project: a user-space shell with no root, separate APKs over IPC, distribution over the network only, upstream signing the official engines, and upstream being GPL-3.0-or-later with no CC BY-NC-ND part. One caveat: there are two owner-signed forks (Banana Native F7 and GameNative F7), not one. Its open question, which CI runner the project uses, has an answer in the repository: GitHub-hosted runners, with the owner's key kept off GitHub.

**Usefulness:** good on Android's rules, which held up in AOSP's own code. It is weaker on the licence, where it treats good practice (a CI gate, a new applicationId, notices in every file) as a duty. Two findings are worth acting on: the copies of the F7 APK that are public now (point 8), and the packer libraries' source (point 9).

## 3. Claim-by-claim table

IDs: S1–S24 are batch A's rows 1–24, S25–S49 batch B's rows 1–25, S50–S74 batch C's rows 1–25, and S75–S104 batch D's rows 1–30. A merged duplicate keeps the lower ID and names the other. "Raw line" is the line in the raw report.

| ID | Claim (short; raw line) | Verdict | Evidence (source, exact quote or line) | What it changes |
|---|---|---|---|---|
| S1 | Apps with unrelated keys can talk by broadcast or other IPC; an exported receiver takes any sender that meets a non-signature permission (13–14, 39–43, 117–122) | Confirmed | Broadcasts overview (2 Dec 2026): "even other apps that you own—use the RECEIVER_EXPORTED flag"; Define a custom permission: certificates only "grant or deny apps access to signature-level permissions" | Nothing: D4.71 holds it |
| S2 | `sharedUserId` deprecated in API 29, `sharedUserMaxSdkVersion="32"` advised, barred in sandbox v2; sharing a UID needs one key (40–41, 235–243; also 723 = S81) | Confirmed | `<manifest>` page: "deprecated as of API level 29"; "provided that their certificate sets are identical"; level-2 sandbox: "Uid sharing isn't permitted" | D4.73 |
| S3 | `signature\|knownSigner` with `android:knownCerts` (API 31) grants a signature permission across keys, current signer or any in its v3 lineage (44–46, 163–169; also 724 = S84) | Confirmed | Defining page: "the system grants that permission to a requesting app if any signer in the requesting app's signing lineage, including the current signer, matches"; AOSP attrs_manifest.xml `knownSigner` 0x8000000; a multi-signer app needs all its signers listed (SigningDetails.java L418–433) | D4.73; partly replaces D4.71 |
| S4 | knownCerts digests are "lowercase, colon-free SHA-256" (165–166) | Partly | Colon-free is right (PackageUtils.java L153–161). Case does not matter: ParsedPermissionImpl.java L73–84, "Convert the provided digest to upper case". The digest is over the DER certificate | Nothing |
| S5 | `setShareIdentityEnabled(true)` (API 34) with `sendBroadcast(intent, permission, options)`; the receiver reads `sentFromPackage` (16, 170–174) | Confirmed | BroadcastOptions: "the receiver will have access to the broadcasting app's package name and uid. Defaults to false"; absent from android-13.0.0_r1's API, present in 14's; the system fills it from the caller's process (BroadcastController.java L741) | D4.73 |
| S6 | Shared identity is "cryptographic caller restriction" (14–17, 245–248) | Partly | It shares UID and package, checks no certificate, and only if the sender opts in; a key check needs `getSentFromUid()` plus `hasSigningCertificate(uid, sha256, CERT_INPUT_SHA256)` and a refused null identity | D4.73, L4.24 |
| S7 | Never authenticate a sender by extras or `PendingIntent.getCreatorPackage()` (174–176) | Confirmed | Google's permissions-security skill page, §9: "any app that acquires a trusted app's PendingIntent can attach and send it" | Nothing |
| S8 | Android 14 queues context-registered broadcasts while the app is cached; manifest receivers are not queued; repeats may merge (47, 104–105, 188–192) | Confirmed | Android 14 behaviour changes (4 Dec 2026): "the system can place context-registered broadcasts in a queue while the app is in the cached state … Manifest-declared broadcasts aren't queued" | D4.75 |
| S9 | Android 15: a force-stopped app loses its pending intents and stays stopped until user action (48–49, 105–107, 193–195) | Confirmed | Android 15 behaviour changes: "Apps should only be removed from the stopped state through direct or indirect user action … the system also cancels all pending intents" | D4.75; C3.11 unchanged |
| S10 | Android 16: ordered-broadcast priority only within one process (107–109, 195–197) | Confirmed | Android 16 behaviour changes: "Broadcast priorities will only be respected within the same application process" | Nothing (GAD7, staged) |
| S11 | `exported="false"` admits only the system, the same app or UID; target 34+ must pass an export flag to `registerReceiver()`, except system-only receivers (123–132) | Confirmed | `<receiver>`: "sent by the system, components of the same application, or applications with the same user ID"; registerReceiver: "either RECEIVER_EXPORTED or RECEIVER_NOT_EXPORTED must be specified … or a SecurityException will be thrown" | Nothing |
| S12 | Since API 26 manifest receivers get no implicit broadcasts except exempt ones; explicit, `setPackage()` and signature-permission broadcasts still arrive (133–142) | Confirmed | Broadcast exceptions page: "Other package-related broadcasts (such as ACTION_PACKAGE_REPLACED) are not exempted"; BroadcastSkipPolicy.java L347–353 | Nothing |
| S13 | Target 34+: implicit intents reach only exported components; a mutable PendingIntent needs a package or component (143–146) | Confirmed | Android 14 behaviour changes: "Implicit intents are only delivered to exported components" | D4.74 |
| S14 | "Safer Intents": from Android 15/16 explicit cross-app intents must match the target's intent filter (108–109, 147–153) | Partly | AOSP android15-release ships `ENFORCE_INTENTS_TO_MATCH_INTENT_FILTERS` and `BLOCK_NULL_ACTION_INTENTS` `@Disabled` (SaferIntentUtils.java L102–105, IntentFilter.java L198–201); Android 16: "Developers need to explicitly enable stricter intent matching using the intentMatchingFlags attribute" | D4.74 |
| S15 | A receiver and a sender can each limit the other by permission; one custom permission name needs one certificate; the definer installs first (154–162) | Confirmed | Defining, "Naming convention": "The system doesn't allow multiple packages to declare a permission with the same name unless all the packages are signed with the same certificate" | D4.73 |
| S16 | ActivityManagerService filters cross-app access with `filterAppAccess()`; a `setPackage()` broadcast without `<queries>` is unknown (177–179, 259–264) | Partly | True for services (ActiveServices.java L4802–4808, "not found"). Broadcasts are not filtered: ResolveIntentHelper.java L343–344, "queryingUid = forSend ? Process.SYSTEM_UID : filterCallingUid". `services/art-profile` is a compiler profile list | D4.74 |
| S17 | The installer, and an app that binds a service or queries a provider, become visible to the target (180–183) | Confirmed | Package visibility, automatic (4 Dec 2026): "The app that installed your app", "Any app that starts or binds to a service in your app" | Nothing |
| S18 | The shell must declare `<queries>` for each engine (183–187; action 1, 273–275) | Partly | Only to see an engine or use its service: "You can start another app's activity using either an implicit or explicit intent regardless of whether that app is visible to your app"; not for a broadcast (S16) | D4.74; partly replaces D4.24 |
| S19 | `onReceive()` runs 10 s at most, `goAsync()` included, and must not start activities because of background-start limits (198–203) | Partly | goAsync: "the broadcast execution limit still applies". The guide's reason is UX; change 296478951 is about PendingIntent creators, not receivers | D4.75; fits D4.21 |
| S20 | An explicit activity intent starts an engine without `<queries>`; Android 16 hardens intent redirection; `removeLaunchSecurityProtection()` opts out (204–211) | Confirmed | Package visibility, automatic (quoted in S18); Android 16: "default security against general Intent redirection attacks" | D4.74; supports D18.50 |
| S21 | A non-exported provider with a narrow `<grant-uri-permission>` shares files across keys (212–220) | Confirmed | Skill page §1, §6; UriGrantsManagerService.java L1409–1420: the patterns narrow a grant even when `grantUriPermissions` is true | Nothing |
| S22 | Bound services over broadcasts for low latency; implicit `bindService()` throws since API 21 (221–226) | Confirmed | Broadcasts overview: "delivery times of broadcasts are not guaranteed. Apps that need low-latency interprocess communication should consider bound services" | D4.75 |
| S23 | In AIDL use `enforceCallingPermission()` or `getCallingUid()` with `hasSigningCertificate`, never `checkCallingOrSelfPermission()` (227–234) | Confirmed | checkCallingOrSelfPermission: "it grants your own permissions if you are not currently processing an IPC. Use with care!" | L4.24 |
| S24 | Open: does `FLAG_INCLUDE_STOPPED_PACKAGES` from an ordinary app reach a force-stopped app? (252–258) | Unverifiable here | AOSP Android 16: BroadcastController.java L921–922, "By default broadcasts do not go to stopped apps"; INCLUDE overrides it (Intent.java L10023); no permission gate found; Samsung's build unread | D4.75; GAO1 (staged) |
| S25 | The platform rejects an update under another key (`INSTALL_FAILED_UPDATE_INCOMPATIBLE`) and honours v3/v3.1 rotation through INSTALLED_DATA (64–70) | Confirmed | AOSP android16-qpr1-release InstallPackageHelper.java L2045–2060, "New package has a different signature"; also upgrade-keysets; an app installer sees `STATUS_FAILURE_CONFLICT`. The report's PackageSessionVerifier citation is the APEX check | D4.76 |
| S26 | A pin adds protection only before the first install (72–75, 302–306) | Confirmed | Follows from S25; D4.29 already says so | Nothing |
| S27 | v4 (`.idsig`) adds nothing in user space: `setDataLoaderParams()` needs INSTALL_PACKAGES (77–82) | Partly | It needs two system permissions, INSTALL_PACKAGES and USE_INSTALLER_V2 (PackageInstaller.java L3478–3490); `adb install --incremental` does use v4 | Nothing (GBD8, staged) |
| S28 | Commit path PackageSessionVerifier → VerifyingSession → InstallPackageHelper → `verifySignatures()` (327–341) | Partly | VerifyingSession compares no signatures (it runs the verifier); the comparison is InstallPackageHelper L1753, L2047 and PackageManagerServiceUtils.java L529–582 | D4.76 |
| S29 | v3 "(0x3ba06f8c)" carries a linked proof-of-rotation (349–355) | Partly | ApkSignatureSchemeV3Verifier.java L73–74: v3 `0xf05368c0`, v3.1 `0x1b93ad61`; `0x3ba06f8c` is the proof-of-rotation attribute; "the certificate of each level signing the one of the next" | D4.76 |
| S30 | Capability flags INSTALLED_DATA 1, SHARED_USER_ID 2, PERMISSION 4, ROLLBACK 8, AUTH 16 (355–362) | Confirmed | SigningDetails.java L100–116, `checkCapability` L625; a multi-signer package cannot rotate | D4.76 |
| S31 | apksigner puts a rotated key in a v3.1 block (API 33+) by default, the original key in v3.0, with anti-stripping (364–370) | Confirmed | apksigner page (5 Mar 2026): "rotated signing keys … are used with the v3.1 signing block"; stripping check, ApkSignatureSchemeV3Verifier.java L479–500 | D4.76 |
| S32 | Android 17 adds a post-quantum v3.2 block `0x70e1c89f` (370–374) | Unverifiable here | source.android.com refused; Android 16 QPR1's verifier knows only v3 and v3.1 | Nothing (GBO2, staged) |
| S33 | `apksigner rotate` needs both old and new signer, so only for one's own apps (374–379) | Confirmed | apksigner page: `--old-signer --ks old-signer-jks --new-signer --ks new-signer-jks` | D4.76; L18.54 |
| S34 | A pin adds nothing against tampering when the signer is unchanged (381–384) | Confirmed | Follows from S25, S28 | Nothing |
| S35 | A leaf pin (`getApkContentsSigners()[0]`) rejects valid rotations; use `getSigningCertificateHistory()` (389–394; also 776–781 = S102) | Confirmed, narrow | SigningInfo.java L163–201: history "with the original signing certificate at index 0 … checked to determine if it is one of the entries"; `getApkContentsSigners()` "should not be used unless hasMultipleSigners() returns true". It bites only after a rotation; Banana Native's key change is not one (D18.3) | D4.77, L4.25, B4.2 |
| S36 | A key change with no rotation record is refused and needs an uninstall (table; also 782–784 = S103) | Confirmed | PackageManager.java L2162–2170: "a previously installed package of the same name has a different signature than the new package (and the old package's data was not removed)" | D4.76, L18.54 |
| S37 | A signed index protects same-key updates against freeze and rollback (table) | Partly | Android already refuses downgrades of non-debuggable apps (PackageManagerServiceUtils.java L971); an index adds freeze protection and a hash check only | Nothing (D18.33) |
| S38 | ENFORCE_UPDATE_OWNERSHIP plus `setRequestUpdateOwnership(true)` blocks other installers ("Blocked via OS API") (400–409) | Partly | A prompt, not a block: PackageInstallerSession.java L1154–1160 applies it only when `!isInstallerShell` (adb exempt; also root, system, a device owner); InstallPackageHelper.java L381: "Once the installer changes and users agree to proceed, clear the update owner" | D4.78; partly replaces D4.29 |
| S39 | Update ownership is set only at the first install (410–413) | Confirmed | PackageInstaller.java L3594–3595: "Set this to true on package update is a no-op" | D4.78 |
| S40 | An update with no prompt needs REQUEST_INSTALL_PACKAGES, UPDATE_PACKAGES_WITHOUT_USER_ACTION, ownership and a target-SDK floor (415–427) | Confirmed, plus one condition | PackageInstaller.java L3510–3559; a second silent update within 30 s prompts (SilentUpdatePolicy.java) | D4.78 |
| S41 | Floor 29 on 12 and 30 on 13 in code; 31/33/34/35 on 14–17 "not found in primary code" (427–434, 480–487) | Partly | Google's SessionParams page lists them ("API 34 or higher on Android B (API 36)"), so it is primary; but Android 16's source enforces 33: `@EnabledSince(targetSdkVersion = TIRAMISU)` in android16-release and -qpr1 | D4.78 |
| S42 | VerifyingSession holds the install for the system verifier (436–439) | Confirmed | VerifyingSession.java L524–529: "We don't want the copy to proceed until verification succeeds" | Nothing |
| S43 | Play Protect's "Uncommon" warning and its 5 %-of-500 "Hostile downloader" rule (439–446) | Unverifiable here | developers.google.com refused | Nothing |
| S44 | Developer verification launched Aug–Sep 2026, global in 2027, checks package name and key (447–451) | Partly | developer-verification page: "September 30, 2026: Protections begin for all users who install apps from participating stores in Brazil, Indonesia, Singapore, and Thailand"; FAQ: "If … users sideload your app directly, these new verification requirements won't apply to your app yet" | D4.72; partly replaces D10.149 |
| S45 | Limited distribution: free, no ID, 50 devices; an open-source registry for wider release (451–455, 524–527) | Partly | Limited distribution (1 Dec 2026): "up to 50 devices … you don't need to provide a government ID"; open-source registration still needs "a verified Android Developer Console account or Play Console account" | D4.72 |
| S46 | Unregistered apps install through an advanced flow (455–457) | Confirmed, plus adb | FAQ: "Apps installed using ADB won't require verification … The waiting period does not apply to ADB installs" | D4.72, L4.26 |
| S47 | Forks cannot register a package name upstream registered (457–460) | Partly | FAQ: "you can request to register the package name, but this will require an additional review"; the F7 builds use their own names | D4.72 |
| S48 | `setDataLoaderParams()` and DataLoaderService are system APIs (commit 2c8ee7eb) (456–462) | Confirmed | DataLoaderService.java L55 `@SystemApi`, L217 INSTALL_PACKAGES; 2c8ee7eb exists but is a 2021 branch snapshot; four other short IDs unchecked | Nothing |
| S49 | Design: read the APK's history before install, ask for ownership at the first install, update with no prompt after (499–513) | Confirmed | The APIs exist (PackageManager.java L9068–9070; PackageInstaller `requestUserPreapproval`, `commitSessionAfterInstallConstraintsAreMet`); missed: a history match also accepts an APK signed by an older key | L4.25, B4.2 |
| S50 | APKs on GitHub Releases are conveyed object code (531–533) | Confirmed | GPLv3 §0: "To 'convey' a work means any kind of propagation that enables other parties to make or receive copies" | Nothing (D18.39 assumes it) |
| S51 | §6(b)'s written offer is for physical products only (41–43, 572–576) | Confirmed | §6(b): "in, or embodied in, a physical product … accompanied by a written offer, valid for at least three years" | D18.404 |
| S52 | §6(c) only "occasionally, noncommercially, and without modifications" (576–578) | Partly | §6(c): "only occasionally and noncommercially, and only if you received the object code with such an offer"; "without modifications" is not there | Nothing |
| S53 | A download is §6(d): equivalent access, no charge, no password (579–583) | Confirmed | §6(d): "equivalent access to the Corresponding Source in the same way through the same place at no further charge"; FAQ #AnonFTPAndSendSources | D18.404 |
| S54 | §6(d) is "non-delegable", and a link to an outside repository "fails catastrophically" (549–553) | Partly | §6(d) allows "a different server (operated by you or a third party) … provided you maintain clear directions next to the object code", as long as the source stays available | Nothing (L18.16 holds it) |
| S55 | The FSF rejects diffs plus an upstream pointer (46–48, 584–590; also 762 = S99) | Confirmed, verbatim | FAQ #DistributingSourceIsInconvenient (a copy of revision 2026/01/13): "you need to provide complete sources, not just diffs, with the binaries"; #AnonFTPAndSendSources: "not an older version and not a newer version". Batch D could not reach gnu.org; batch C read the copy | D18.404, L18.55 |
| S56 | §6(d): "you remain obligated to ensure that it is available …" (590–592) | Confirmed, verbatim | GPLv3 §6(d) | Nothing (D18.83) |
| S57 | Relying on an upstream link ends the licence "the instant upstream moves", immediately; CC 4.0 has a 30-day cure (48–50, 75–87, 596–598, 657–658; also 764–765 = S101) | Partly | §8: rights "reinstated (a) provisionally … and (b) permanently, if the copyright holder fails to notify you … prior to 60 days", and for good if a first notice is cured "prior to 30 days after your receipt of the notice"; CC BY-NC-ND 4.0 §6(b) | D18.405, L18.56 |
| S58 | Corresponding Source covers scripts, `.aidl`, JNI headers and bundled `.so`; excludes System Libraries "(standard Android OS/SDK/NDK runtimes)" (555–560) | Partly | §1: "shared libraries … that the work is specifically designed to require"; a System Library must be "included in the normal form of packaging a Major Component", so libraries packed inside an APK need a look | L18.55, B18.1 |
| S59 | SFC: incomplete scripts are the typical violation, "averaging 15 rounds" (560–563) | Unverifiable here | sfconservancy.org refused; a search excerpt of its 17 May 2026 post: "approximately fifteen (on average)" | Nothing ([lead]) |
| S60 | No signing key needs disclosing; "#GiveSigningKeys" not found (564–572, 662–665) | Confirmed | FAQ #GiveUpKeys (the real anchor): "The only time you would be required to release signing keys is if you conveyed GPLed software inside a User Product" | D18.406; partly replaces D18.39 |
| S61 | SFC documented failures when upstream repositories were deleted; SFC on GitHub disruptions in mid-2026 (551–553, 598–603) | Unverifiable here | Refused; excerpts mention no deleted repositories, and the 3 Jul 2026 post is about a California AI law. The project's own case is stronger: Banana Native's first GitHub home is gone (D3.17, D18.83) | Nothing |
| S62 | §4: keep notices, give a copy of the GPL (604–607) | Confirmed | §4: "give all recipients a copy of this License along with the Program" | Nothing (B18.1 keeps COPYING) |
| S63 | §5(a): dated notices "in every modified source file" (607–608, 686–688; also 730–731, 803 = S85) | Partly | GPLv3 §5(a): "The work must carry prominent notices stating that you modified it, and giving a relevant date"; per-file notices were GPLv2's §2(a) | D18.406, B18.1 |
| S64 | §5(c) licenses the whole; §5(d) keeps Appropriate Legal Notices where upstream shows them (608–611) | Confirmed | §5(d): "if the Program has interactive interfaces that do not display Appropriate Legal Notices, your work need not make them do so" | D18.406, O18.27 |
| S65 | Honour §7 terms; a distinct applicationId, name and icon under "§7c/§7e" (611–613, 677–681) | Partly | §7(c) and (e) bind only if upstream added them (unread); the GPL asks for no new applicationId; F7 is already `dev.nxnative.android.f7` | O18.27 |
| S66 | A shell that starts GPL apps by intents is a separate program; cites FAQ #GPLAndNonfreeOnSameMachine (613–617) | Partly | That entry's answer is "Yes."; the relevant one is #MereAggregation, with its caveat on "exchanging complex internal data structures" | Nothing (D4.22 has the caveat) |
| S67 | LGPL-2.1 and LGPL-3.0 are compatible with GPLv3 (619–624) | Partly | Compatible (FSF list; LGPL-2.1 §3), but LGPL-3.0 §2(b) is the wrong clause to cite | Nothing |
| S68 | Apache-2.0 is one-way compatible with GPLv3; its §4 notices and NOTICE (624–631; also 731–732 = S86) | Confirmed | FSF list: "compatible with version 3 of the GNU GPL … not compatible with GPL version 2"; Apache-2.0 §4(d) | Nothing (D18.83, B18.1) |
| S69 | MIT is compatible if its notices are kept (631–633) | Confirmed | FSF list (#Expat): "compatible with the GNU GPL" | Nothing |
| S70 | MPL-2.0 is compatible through §3.3 unless Exhibit B or 1.1-only (633–641) | Confirmed | MPL-2.0 §1.5, §3.3 | Nothing |
| S71 | AGPLv3 and GPLv3 may be combined (641–644) | Confirmed | GPLv3 §13 | Nothing |
| S72 | CC is not for software; CC BY-SA 4.0 one-way into GPLv3 "for indistinguishable content"; the FSF calls BY-NC and BY-ND non-free and incompatible (645–648) | Partly | FSF list: BY-SA 4.0 "one-way compatible with the GNU GPL version 3"; NC and ND each "does not qualify as free" (as documentation licences; "incompatible" is not said); the "indistinguishable content" phrase is in neither source | Nothing (GCD7, staged) |
| S73 | CC BY-NC-ND 4.0 clauses "§1(1)", "§1(8)", "§3(a)(1)(A)" collide with GPLv3 §5(c) (648–656) | Partly | The conclusion holds (§2(a)(1)(B): "produce and reproduce, but not Share, Adapted Material"); the clause numbers are wrong; the cleanest clash is GPLv3 §12, "you may not convey it at all" | Nothing (confirms D18.48; GCD8, staged) |
| S74 | "The one fix": a CI gate (no CC BY-NC-ND, a distinct applicationId, full source on the same release); one APK without source "triggers automatic termination" (69–87, 689–692) | Partly | The source on the same release is what B18.1 plans; the gate and the new applicationId are practice, not duties; on termination see S57 | B18.1 |
| S75 | CC BY-NC-ND code cannot enter a GPLv3 work (717–721, 769–775) | Confirmed in substance | CC BY-NC-ND 4.0 §2(a)(1)(B); GPLv3 §7, §10 ("You may not impose any further restrictions"); the clause that forbids conveying is §12 | Nothing (D18.48) |
| S76 | MPL code with Exhibit B is "Incompatible With Secondary Licenses" (719) | Confirmed | MPL-2.0 §1.5(a) | Nothing |
| S77 | GPL-2.0-only beside Apache-2.0 is incompatible (720) | Unverifiable here | gnu.org refused | Nothing |
| S78 | A fail-closed CI scan for licence strings (715, 801) | Partly | A sound idea, but the F7 stage is copied binaries (D18.82) with no licence strings to find; the workflow has no scan | Nothing |
| S79 | The applicationId must be the fork's own (722–723) | Confirmed; the workflow meets it | Workflow step "Check the APK" fails unless the package is `dev.nxnative.android.$APP_SUFFIX` | Nothing (D18.33) |
| S80 | targetSdk must be 34–36 (723) | Partly | No Android rule asks it; the floor is 23 since Android 14; the F7 APK targets 35 | D18.409 |
| S82 | Every component sets `android:exported` (723–724) | Partly | Required only for components with intent filters (Android 12); without filters the default is false | Nothing |
| S83 | Every `registerReceiver()` passes an export flag (724–726) | Partly | Required for target 34+, except receivers for system broadcasts only (cf. S11) | Nothing |
| S87 | The About screen must embed the notices and a source download URL (733–734) | Partly | §5(d) asks for Appropriate Legal Notices only where the program received shows them; no clause asks for a source link in the app | O18.27 |
| S88 | A BUILD.md with signing commands is required (733) | Partly | §1 requires the build and install scripts; signing keys or steps only as Installation Information with a User Product | D18.406 |
| S89 | Build a complete-source `.tar.gz` from the exact tree, keystores outside the workspace, with its SHA-256 (737–742) | Confirmed (what it must hold) | GPLv3 §1. The workflow lacks the archive and meets "keystores outside the workspace"; the SFC "17 May 2026" date is unverifiable here | B18.1 |
| S90 | Rebuild from the extracted archive in a clean container (743–748, 805) | Confirmed, as a test | The workflow rebuilds fresh each run, but from upstream's server, not from an archive | B18.1 |
| S91 | Sign with apksigner (`--lineage`, `--next-signer`), verify with `--verbose` (749–753) | Confirmed | apksigner page: `--next-signer --ks release2.jks --lineage …`. CI verifies its own debug-signed APK with `--print-certs` only; the owner signs off GitHub with `sign_apk_v2.py`, a single v2 signer | D18.409, B4.2 |
| S92 | The apksigning v3.1 page was "updated 1 Dec 2026" (752) | Unverifiable here | source.android.com refused | Nothing |
| S93 | Keep the release a draft until the APK and source are attached, with "clear source directions next to the APK" (754–759, 799–800) | Confirmed | GitHub: "Only users with push access will receive listings for draft releases"; "create releases as drafts first, attach all assets, and then publish"; §6(d) "clear directions next to the object code". The workflow makes no release | B18.1 |
| S94 | GitHub's automatic "Source code" archive as the source (a question put to batch D) | Partly | GitHub: "the contents of the repository at the point of the tag's creation" (`git archive`): here `banana/` without the upstream tree or the stage's sources; "compression settings … may change" | D18.408, B18.1 |
| S95 | Release asset limits (a question put to batch D) | Confirmed | 1,000 assets a release, each under 2 GiB, no total limit; the APK is 18.5 MB | D18.408 |
| S96 | Actions artifacts as a home for the source or APK (a question put to batch D) | Confirmed | "By default, GitHub stores build logs and artifacts for 90 days"; downloadable by "People who are signed into GitHub and have read access"; the 8 Dec run's artifact expires 8 Mar 2027 | D18.407, D18.408, L18.56 |
| S97 | Attestations and provenance (a question put to batch D) | Confirmed, an option | `actions/attest` gives "SLSA v1.0 Build Level 2"; the workflow has none | Nothing (an option for B4.2) |
| S98 | Patches plus an upstream tag link, or a written offer, "directly contravenes" §6(d) (760–762) | Partly | Right on the written offer (§6(b), (c)); overstated on the link, which §6(d) allows while the source stays available; upstream's first home already vanished | Nothing (L18.16 holds it) |
| S100 | The §6 availability duty is "non-delegable" (763–764) | Confirmed, as a paraphrase | §6(d): "Regardless of what server hosts the Corresponding Source, you remain obligated" | Nothing |
| S104 | Reusing upstream's applicationId risks §7(c)/(e) and "prevents developer registration"; the shell installs through PackageInstaller (784–788, 1131) | Partly | §7 terms bind only if upstream added them; the FAQ: "You should consider using a different package name", or ask with an extra review; enforcement covers seven stores in four countries; "Apps installed using ADB won't require verification" | D4.72 |

Merged into a lower ID: S81 into S2, S84 into S3, S85 into S63, S86 into S68, S99 into S55, S101 into S57, S102 into S35, S103 into S36.

## 4. What changes in the chain

All in links 4 and 18. Every staged line is mapped to its chain ID in [chain-inbox/2026-12-08-gemini-security](../../chain-inbox/2026-12-08-gemini-security/README.md).

**Added**

- D4.72, `chain/04b-what-to-build-continued.md`, added: developer verification from Google's own pages (stores only, adb needs none).
- D4.73, `04b`, added: when one key is needed; knownSigner and shared sender identity across keys.
- D4.74, `04b`, added: what reaches another app without `<queries>`; Safer Intents off by default.
- D4.75, `04b`, added: broadcasts skip stopped apps, may wait while cached, 10 s limit.
- D4.76, `04b`, added: Android 16's update rule and signing blocks, read in code.
- D4.77, `04b`, added: the certificate-history APIs for a pin.
- D4.78, `04b`, added: update ownership prompts only; the target-SDK floor for unattended updates.
- L4.23, `04b`, added: launch engines explicitly, read status from files; a broadcast is a hint.
- L4.24, `04b`, added: a key check across keys works only between owner-built apps.
- L4.25, `04b`, added: pin the certificate history and its newest entry, never the leaf.
- L4.26, `04b`, added: the owner's adb route is untouched by ownership and verification.
- D18.404, `chain/18b-banana-native-continued.md`, added: §6(d) and the FSF FAQ: complete source, exact version, no exact hash needed.
- D18.405, `18b`, added: §8 termination and its 30-day cure.
- D18.406, `18b`, added: §5(a) notice on the work, §5(d), no signing key (FAQ #GiveUpKeys).
- D18.407, `18b`, added: the F7 APK is public on `refs/builds/banana-f7` and as a 90-day artifact, with no source beside it.
- D18.408, `18b`, added: GitHub's automatic source archive is not Corresponding Source; release and artifact limits.
- D18.409, `18b`, added: `sign_apk_v2.py` writes v2 only; the F7 APK targets SDK 35.
- L18.54, `18b`, added: the new team's key is a new app, by Android 16's code; C18.5 stands.
- L18.55, `18b`, added: the archive must hold the packer libraries' source.
- L18.56, `18b`, added: the public copies most likely convey the APK already; the fix, and the cure.
- O18.27, `18b`, added: upstream's §7 terms and licence screen, unread.

**Changed or marked**

- D10.149, `04b`, marked partly replaced by D4.72: store installs only, adb needs no verification.
- D4.42 and D4.71 (one line, `04b`, on the old line of work), marked partly replaced by D4.73 (knownSigner widens "one key"); its update rule now read in code (D4.76).
- D4.24, `chain/04-what-to-build.md`, marked partly replaced by D4.74 as well: the `<queries>` aside.
- D4.29, `04`, marked partly replaced by D4.77 and D4.78 as well: the pin searches the history; update ownership only prompts.
- B4.2, `04`, changed: the history pin, the session limits, apksigner for a v3.1 lineage; rests on D4.76–D4.78, L4.25, D18.409; proof names L18.54.
- D18.39, `chain/18-banana-native.md`, marked partly replaced by D18.406: no signing key now [doc]; a §5(a) notice is due.
- L18.16, `18`, marked partly replaced by L18.55 and L18.56: the packer libraries' source; the duty applies to the public copies now.
- B18.1, `18`, changed: packer libraries' source instead of "or at least their exact versions", a §5(a) line, an uploaded archive (not GitHub's automatic one), the public copies covered; rests on D18.404–D18.408, L18.55, L18.56, O18.27.
- C18.6, `18`, changed: "sources" instead of "sources or exact versions", and the public copies included; from L18.55, L18.56 too.
- C18.5, `18`, changed: from L18.54 too.
- `04b` and `18b`, "Changed by later links": one entry each for this round.

**Not folded** (staged in full, with why): GAD7, GAO1, GBD8, GBO1, GBO2, GCD7, GCD8.

## 5. Assumptions and limits

- **Sources read:** developer.android.com pages as served on 8 Dec 2026, with their update stamps; AOSP `frameworks/base` from the GitHub mirror (`android15-release`, `android16-release`, `android16-qpr1-release` = android-16.0.0_r3, and the tags of Android 12–14); the SPDX copies of the GPLv3, GPLv2, LGPL, Apache-2.0, MIT, MPL-2.0 and CC BY-NC-ND 4.0 texts; GitHub's documentation from its source repository; this repository's workflow, scripts and the `refs/builds/banana-f7` hand-over.
- **Refused from this session:** source.android.com, android.googlesource.com, developers.google.com (Play Protect), www.gnu.org, creativecommons.org and sfconservancy.org. The FSF GPL FAQ was read in a public copy at revision 2026/01/13, and the FSF licence list in a copy at revision 2025/04/08. A change after those dates would not show.
- **Source vintage:** the AOSP mirror stops at Android 16 QPR1 (31 Jul 2025). Samsung's Android 16 build for the SM-F966U1 was not read, so the stopped-app rule (S24) and the target-SDK floor (S41) are unconfirmed on this phone.
- **Not read:** Banana Native's upstream tree (for §7 terms, a licence screen and an upgrade-keyset), which is not in this repository (O18.27).
- **Licence points** (sections 1, 3 and the chain lines D18.404–D18.408, L18.55, L18.56) are general information, not legal advice. Readings of what "convey" and "System Library" mean for an APK are labelled [inferred].
- No personal details and no game material are in this report.

## Changes for other links

None. Every line this report moves is in links 4 and 18. C3.11 (link 3) stands: an explicit launch still starts a force-stopped engine (L4.23). D6.26 (link 6) and D16.8 and D16.47 (link 16) are named as grounds and stay as they are.

## 6. For the orchestrator

**(a) STATE.md sentences** (net about +70 bytes):

- Sideloading line, old: "Android's developer verification for sideloaded apps began on 30 Sep 2026 outside the US, global in 2027; adb installs stay exempt from its wait. Install F7 builds over adb from the Chromebook, and re-read Google's rules before 2027 (chain D10.149)." New: "Android's developer verification checks only installs from seven app stores in four countries since 30 Sep 2026, all apps in 2027; adb installs need none. Install F7 builds over adb from the Chromebook (chain D4.72)."
- Item 11, old: "and says the packer stage is copied as binaries from the official APK, with that APK's SHA-256 (chain D18.82, D18.83;" New: "and the copied packer libraries' source (chain D18.82, D18.83, L18.55;". After "06 and 08)." add: "Most likely due now: the APK is public on `refs/builds/banana-f7` and as a 90-day Actions artifact (chain L18.56)."
- Item 9 (optional, if bytes allow), after "installs as a new app under the new team's key": add " (so Android 16's code says: chain L18.54)".

**(b) STALE-FIXED rows** (a new table, "report 15's fact-check, part 1"):

| File | Said | Now |
|---|---|---|
| `chain/04b-what-to-build-continued.md` D10.149 | Developer verification "for sideloaded apps" began on 30 Sep 2026; adb installs exempt "from the waiting period" | Only installs from seven stores in four countries; sideloads not yet; adb installs need no verification at all; marked partly replaced by D4.72 |
| `research/STATE.md`, "Sideloading" | The same as D10.149 (chain D10.149) | Stores only, adb needs none (chain D4.72) |
| `chain/04-what-to-build.2.md` D4.42 | Only a signature-level permission limits a broadcast to apps signed with one key | `signature\|knownSigner` and a shared sender identity check other keys without sharing one; marked partly replaced by D4.73 |
| `chain/04-what-to-build.md` D4.24 | An app that calls GameNative's launch on Android 11+ lists `app.gamenative` under `<queries>` | Needed only to look it up or use its service, not to start its activity or send it a broadcast; marked partly replaced by D4.74 |
| `chain/04-what-to-build.md` D4.29, B4.2 | Install through sessions "with update ownership since Android 14"; pin each engine's certificate | Ownership only prompts and never touches adb (D4.78); pin the certificate history and its newest entry (D4.77, L4.25); a v3.1 lineage needs apksigner, as `sign_apk_v2.py` writes v2 only (D18.409) |
| `chain/18-banana-native.md` D18.39 | "No signing key has to be disclosed" [inferred] | [doc], FSF FAQ #GiveUpKeys; a dated §5(a) notice is due too; marked partly replaced by D18.406 |
| `chain/18-banana-native.md` B18.1, C18.6 | The packer stage's "pinned third-party sources or at least their exact versions" | Their source (L18.55); an uploaded archive, not GitHub's automatic one (D18.408) |
| `chain/18-banana-native.md` L18.16; `research/STATE.md` item 11 | The source duty attaches to a future release | Most likely already due: the APK is public on `refs/builds/banana-f7` and as an Actions artifact (D18.407, L18.56); marked partly replaced by L18.55, L18.56 |

**(c) Corrections-log rows:**

| Earlier assumption | Made in | Corrected by | Current position |
|---|---|---|---|
| Android developer verification for sideloaded apps began on 30 Sep 2026 in four countries; adb installs are exempt only from the waiting period | 11 (section 10, quoting Android Authority) | 15 (fact-check, part 1) | From 30 Sep 2026 Google checks only installs from seven app stores in Brazil, Indonesia, Singapore and Thailand, not direct sideloads; all apps in 2027; adb installs need no verification at all (chain D4.72) |
| "Explicit launches of named packages need `<queries>`" on API 30+ | Design study 03 (13-banana-native/design-patterns-and-engines, "Android mechanics") | 15 (fact-check, part 1) | `<queries>` is needed only to look an app up or start or bind its service, not to launch its activity or send it a broadcast (chain D4.74) |
