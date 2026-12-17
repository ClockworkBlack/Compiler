# Raw Gemini report: Android 14–16 platform security and GPLv3 compliance

> **Raw, unchecked Gemini Deep Research output**, received 8 Dec 2026 as a PDF (28 pages, "Android_Security_and_GPLv3_Compliance.pdf") and kept here as its text (`pdftotext -layout`). Like reports 09 and 10, nothing here enters the chain until a fact-check reads it at its sources: see [README.md](README.md).

```text
Android 14–16 Platform Security and
GPLv3 Compliance Audit for a
Multi-Engine Shell and CI Release
Pipeline
This audit evaluates three disputed architectural and licensing claims for a thin Android "shell"
launcher/updater application targeting Android 14–16 (API levels 34–36) and its
continuous-integration (CI) pipeline publishing patched builds of a GPL-3.0-or-later Android app
[inference: yours]. First, inter-app broadcasts on Android 14–16 do not require a shared signing
key, and cryptographic caller restriction across independently signed apps is supported without
key sharing via signature|knownSigner (android:knownCerts, API 31+) or
BroadcastOptions.setShareIdentityEnabled(true) (API 34+) (Android docs updated 2–4 Dec
2026) [primary: doc]. Second, hard-pinning an engine app's leaf signing certificate
(getApkContentsSigners()[0]) adds no cryptographic protection beyond
PackageManagerService during routine same-key updates and breaks legitimate v3/v3.1
apksigner rotate updates unless the Shell verifies SigningInfo.getSigningCertificateHistory()
instead (SigningInfo, undated/older than 1 Nov 2026; apksigning/v3-1, updated 1 Dec 2026)
[primary: doc]. Third, publishing modified binary APKs on GitHub Releases constitutes
object-code conveyance over a network server under GPLv3 Section 6(d), which disallows
relying on a three-year written offer and renders a patch-plus-upstream-tag pointer infringing if
the upstream repository moves or disappears (GPLv3 §6b, §6d, published 29 June 2007, older
than 1 Nov 2026; FSF GPL FAQ, undated/older than 1 Nov 2026) [primary: licence text]
[primary: doc].
Every claim below cites its underlying AOSP documentation or code path, canonical license
section, or Free Software Foundation (FSF) / Software Freedom Conservancy (SFC) guidance,
carries an explicit source label ([primary: code], [primary: licence text], [primary: doc],
[secondary: article], [secondary: forum], or [inference: yours]), and notes wherever a source
predates the 1 November 2026 freshness benchmark [inference: yours]. This report provides
technical platform-security and open-source licensing analysis rather than formal legal advice;
uncertain or unverified points are explicitly marked "not found" along with the repositories and
documents inspected [inference: yours].

1. Executive Summary
Three Most Decision-Relevant Findings
  1.​ Cross-App IPC Without Shared Keys on Android 14–16: Separate apps signed with
      independent developer keys do not need a shared signing certificate—nor
      android:sharedUserId, deprecated since API 29 (<manifest> guide, undated/older than 1
      Nov 2026)—to communicate by broadcast or any other Android IPC mechanism
      (Broadcasts Guide, updated 2 Dec 2026) [primary: doc]. When silent cryptographic
      access control is needed across distinct keys on Android 14–16, declaring
      android:protectionLevel="signature|knownSigner" with android:knownCerts (updated 4
      Dec 2026) grants signature-level access to allowlisted partner SHA-256 certificate digests
      [primary: doc]. However, because Android 14+ queues context-registered broadcasts to
      cached processes and Android 15+ strictly keeps force-stopped apps in
      FLAG_STOPPED until direct or indirect user interaction, explicit Activity intents,
      non-exported ContentProvider scoped URI grants, and Bound Service connections are
      markedly more reliable than broadcasts for a launcher shell
      (versions/14/behavior-changes-all, undated/older than 1 Nov 2026;
      versions/15/behavior-changes-all, updated 4 Dec 2026; Permissions & IPC Security Skill
      Guide, updated 2 Dec 2026) [primary: doc].
  2.​ Certificate Pinning Delta vs. Native PackageInstaller: Android's
      PackageManagerService already verifies v2/v3 APK digests and rejects mismatched-key
      updates with INSTALL_FAILED_UPDATE_INCOMPATIBLE while honoring v3/v3.1
      proof-of-rotation lineages via SigningDetails.CertCapabilities.INSTALLED_DATA
      (InstallPackageHelper.java, PackageSessionVerifier.java, and SigningDetails.java,
      copyright 2021/older than 1 Nov 2026) [primary: code]. A Shell-side certificate check adds
      genuine security before initial installation—eliminating Trust-On-First-Use (TOFU) risk if
      an engine's third-party download page or mirror is compromised [inference:
      yours]—whereas pinning only the leaf signer rejects valid apksigner rotate updates, and
      APK Signature Scheme v4 (.apk.idsig) adds nothing in user space because
      SessionParams.setDataLoaderParams() requires the privileged @SystemApi permission
      INSTALL_PACKAGES (SigningInfo, undated/older than 1 Nov 2026;
      PackageInstaller.java and DataLoaderService.java, older than 1 Nov 2026) [primary: doc]
      [primary: code].
  3.​ Self-Contained GPLv3 Section 6(d) Source Tarballs and License Quarantine: Under
      GPLv3 Section 6(d) (published 29 June 2007, older than 1 Nov 2026), publishing a
      modified binary APK on GitHub Releases requires offering equivalent download access to
      the Complete Corresponding Source (exact patched source tree, populated
      submodules, and Gradle/CMake/CI build scripts) alongside the binary; the three-year
      written offer in Section 6(b) applies solely to object code embodied in a physical product
      [primary: licence text]. Publishing only a patch series plus a link to an upstream Git tag
      contradicts FSF's explicit diff rule (gpl-faq.html, undated/older than 1 Nov 2026) and
      breaches Section 6(d) the instant upstream moves or disappears, while mixing any CC
      BY-NC-ND 4.0 code into the tree or APK violates both licenses (CC BY-NC-ND 4.0 Legal
      Code, 2013/2014, older than 1 Nov 2026) [primary: doc] [primary: licence text].

The One Fix to Make First
Gate your CI release workflow immediately so that no patched GPL-3.0-or-later binary
APK can be published unless CI simultaneously verifies the source tree free of CC
BY-NC-ND 4.0 code, assigns a distinct fork applicationId, and uploads a complete,
self-contained Corresponding Source archive (.tar.gz) of the exact build tree and build
scripts onto the same GitHub Release page as the .apk [inference: yours, from primary:
licence text and primary: doc]. Whereas Shell IPC choices or certificate-pinning adjustments
can be iterated in subsequent app updates, distributing a single binary APK without complete
Corresponding Source or containing CC BY-NC-ND 4.0 material triggers automatic
copyright-license termination under GPLv3 Section 8 and Creative Commons 4.0 termination
rules (gpl-3.0.txt, 29 June 2007; CC version4 guide, undated — both older than 1 Nov 2026)
[primary: licence text] [primary: doc].

2. Technical and Licensing Audit
Section a: Inter-App Broadcasts and IPC on Android 14–16
The internal study's claim that apps require an identical signing key to communicate via
broadcast conflates component export and intent routing with same-key signature permission
gating [inference: yours]. On Android 14–16, cross-app communication is governed by four
independent platform layers: receiver export flags, package visibility (<queries>), background
process-state delivery gates, and optional caller/receiver authentication (Android docs updated
2–4 Dec 2026) [primary: doc].
Even though cross-key broadcasts are straightforward to authorize on Android 14–16,
broadcasts are poorly suited as a primary Shell-to-Engine control bus [inference: yours].
Android 14 defers context-registered broadcasts while target processes sit in the cached state
(versions/14/behavior-changes-all, undated/older than 1 Nov 2026) [primary: doc], Android 15
keeps force-stopped apps in FLAG_STOPPED until direct or indirect user interaction
(versions/15/behavior-changes-all, updated 4 Dec 2026) [primary: doc], and Android 16
removes cross-process ordering guarantees for sendOrderedBroadcast() while introducing
opt-in enforceIntentFilter matching on explicit intents (versions/16/summary and
behavior-changes-16, undated/older than 1 Nov 2026) [primary: doc]. Consequently, foreground
Activity launches paired with scoped ContentProvider URI grants or Bound Service RPC provide
deterministic execution without shared signing keys (Permissions & IPC Security Skill Guide,
updated 2 Dec 2026; Broadcasts Guide, updated 2 Dec 2026) [primary: doc].

Findings

  ●​ Cross-app broadcasts do not require a shared signing key: Any app can deliver a
     broadcast to a separate app signed by an unrelated key whenever the target receiver is
     exported (android:exported="true" in AndroidManifest.xml, or
     Context.RECEIVER_EXPORTED / ContextCompat.RECEIVER_EXPORTED at runtime)
     and any non-signature permission on the receiver is satisfied (Broadcasts Guide, updated
     2 Dec 2026) [primary: doc].
  ●​ Exported vs. non-exported receivers on Android 14–16: Setting
     android:exported="false" on a manifest <receiver> blocks all broadcasts from outside the
     app—even from other apps signed by the same developer—unless they share a Linux
     UID (Broadcasts Guide, updated 2 Dec 2026; android:exported risk doc, undated/older
     than 1 Nov 2026) [primary: doc]. Apps targeting Android 14 (API 34) or higher must pass
     RECEIVER_EXPORTED or RECEIVER_NOT_EXPORTED when calling
     Context.registerReceiver() for non-system broadcasts (throwing an exception if omitted),
     whereas dynamic receivers registered exclusively for system broadcasts should omit the
     flag (behavior-changes-14, undated/older than 1 Nov 2026; ActivityManagerService.java,
     older than 1 Nov 2026) [primary: doc] [primary: code].
  ●​ Manifest vs. runtime rules for explicit and implicit broadcasts: Apps targeting API
     26+ cannot register manifest <receiver> components for implicit broadcasts except for
     specific exempted system actions such as ACTION_LOCALE_CHANGED and
     ACTION_PACKAGE_FULLY_REMOVED (ACTION_PACKAGE_REPLACED is not
     exempted); however, manifest receivers remain valid for component-explicit broadcasts
     (ComponentName), package-scoped broadcasts (Intent.setPackage(String)), and implicit
     broadcasts restricted by a signature permission, while runtime Context.registerReceiver()
     accepts both implicit and explicit broadcasts (oreo/background, updated 3 Mar 2026,
     older than 1 Nov 2026; broadcast-exceptions, undated/older than 1 Nov 2026; Broadcasts
     Guide, updated 2 Dec 2026) [primary: doc].
●​   Android 14–16 intent-matching hardening (Safer Intents): Apps targeting Android 14+
     (API 34+) cannot deliver implicit intents to non-exported components (even internal to
     their own package) and cannot create mutable PendingIntent objects without an explicit
     package or component (behavior-changes-14, undated/older than 1 Nov 2026) [primary:
     doc]. Under Safer Intents in Android 15 (targeting API 35+) and Android 16 (API 36,
     where receiving apps can enforce strict resolution via
     android:intentMatchingFlags="enforceIntentFilter" on <application> or individual
     components), cross-app explicit intents must match the target component's
     <intent-filter> and cannot have a null action unless allowNullAction is declared
     (versions/15/summary and behavior-changes-16, undated/older than 1 Nov 2026)
     [primary: doc].
●​   Bidirectional android:permission mechanics and custom-permission collision rule:
     A receiver restricts permitted senders via android:permission on <receiver> (or the
     permission argument of registerReceiver()), while a sender restricts permitted recipients
     by passing a receiverPermission argument to sendBroadcast(Intent, String) (Broadcasts
     Guide, updated 2 Dec 2026; <receiver> guide, undated/older than 1 Nov 2026) [primary:
     doc]. Android blocks installation of any second package declaring (<permission>) an
     identical custom permission name unless signed with the exact same certificate, and the
     permission-defining app must be installed before apps requesting it (Defining Permissions
     Guide, updated 4 Dec 2026; Broadcasts Guide, updated 2 Dec 2026) [primary: doc].
●​   Cross-key cryptographic permissions via signature|knownSigner (API 31+): On all
     Android 14–16 devices, declaring android:protectionLevel="signature|knownSigner"
     paired with android:knownCerts="@array/trusted_partner_certs" (lowercase, colon-free
     SHA-256 certificate digests) instructs Android to grant a silent signature-level permission
     to partner apps signed with different keys whenever any signer in the partner app's
     current or v3 lineage history matches knownCerts (Defining Permissions Guide, updated
     4 Dec 2026; Permissions & IPC Security Skill Guide, updated 2 Dec 2026) [primary: doc].
●​   Android 14+ broadcast sender identity sharing (setShareIdentityEnabled): On API
     34+, a sender can attach BroadcastOptions.makeBasic().apply {
     setShareIdentityEnabled(true) }.toBundle() to sendBroadcast(intent, receiverPermission,
     options), enabling the receiver to inspect sentFromPackage in onReceive(); apps must
     never authenticate broadcast senders via Intent string extras or
     PendingIntent.getCreatorPackage() / getCreatorUid() (Permissions & IPC Security Skill
     Guide, updated 2 Dec 2026) [primary: doc].
●​   <queries> and asymmetric package visibility: ActivityManagerService filters cross-app
     component access via PackageManagerInternal.filterAppAccess()
     (ActivityManagerService.java and services/art-profile, older than 1 Nov 2026) [primary:
     code]. An installer app is automatically visible to any app it installed (making the Shell
     visible to engines it installs), and a caller binding a service, querying a provider, or using
     startActivityForResult() becomes visible to the target (package-visibility/automatic,
     updated 4 Dec 2026) [primary: doc]. Because pre-installed or user-sideloaded engines
     are not automatically visible to the Shell, the Shell must declare <queries> with explicit
     <package android:name="..." /> entries (or <intent> with a single <action>, or <provider
     android:authorities="..." />) rather than broad QUERY_ALL_PACKAGES
     (package-visibility/declaring, updated 4 Dec 2026) [primary: doc] [inference: yours].
●​   sendBroadcast runtime restrictions across Android 14–16: On Android 14+,
     context-registered broadcasts targeting cached processes are queued (and repeated
     system/custom broadcasts may be merged) until the process becomes active, whereas
     manifest-declared broadcasts wake cached apps (versions/14/behavior-changes-all,
     undated/older than 1 Nov 2026; Broadcasts Guide, updated 2 Dec 2026) [primary: doc].
     On Android 15+, force-stopped packages (FLAG_STOPPED) have all pending intents
     canceled and remain stopped until direct or indirect user action
     (versions/15/behavior-changes-all, updated 4 Dec 2026) [primary: doc]. On Android 16,
     sendOrderedBroadcast() priority (android:priority / setPriority()) applies only within the
     same app process, not globally across apps (versions/16/summary, undated/older than 1
     Nov 2026) [primary: doc]. Furthermore, onReceive() runs on the main thread (capped
     under 10 seconds even with goAsync()) and must not launch activities due to Android
     14–15 background activity launch restrictions
     (DEFAULT_RESCIND_BAL_PRIVILEGES_FROM_PENDING_INTENT_CREATOR on
     API 35+) (Broadcasts Guide, updated 2 Dec 2026; compat-framework-changes,
     undated/older than 1 Nov 2026) [primary: doc].
●​   Alternative 1 — Explicit Activity Intents: Calling startActivity() or startActivityForResult()
     launches an engine's exported Activity regardless of whether <queries> visibility is
     declared (package-visibility/automatic, updated 4 Dec 2026) [primary: doc], cleanly
     transitions FLAG_STOPPED engines out of the stopped state via user-initiated launch
     [inference: yours, from primary: doc], and benefits from Android 16's default Intent
     Redirection exploit protections (removeLaunchSecurityProtection() opt-out only if strictly
     required) (versions/16/behavior-changes-all and summary, undated/older than 1 Nov
     2026) [primary: doc].
●​   Alternative 2 — Non-exported ContentProvider with scoped URI grants: Setting
     <provider android:exported="false" android:grantUriPermissions="true"> with narrow
     <grant-uri-permission android:pathPrefix="/shared/" /> subpaths (never wildcard "/"),
     passing Intent.FLAG_GRANT_READ_URI_PERMISSION, and calling
     Context.revokeUriPermission() upon completion shares ROMs, patches, or configs
     securely across different signing keys without exposing the provider globally (Security
     Best Practices, updated 4 Dec 2026; Permissions & IPC Security Skill Guide, updated 2
     Dec 2026; <provider> and <grant-uri-permission> guides, undated/older than 1 Nov 2026)
     [primary: doc].
●​   Alternative 3 — Bound Services (Messenger or AIDL): Official Android guidance
     recommends Bound Services over broadcasts for low-latency IPC (Broadcasts Guide,
     updated 2 Dec 2026) [primary: doc]. bindService() requires an explicit Intent (implicit
     intents throw an exception since API 21) and serializes calls automatically when using
     Messenger (intents-filters, <service>, and bound-services guides, undated/older than 1
     Nov 2026; Launcher[span_66](start_span)[span_66](end_span)Activity reference flags,
     undated/older than 1 Nov 2026) [primary: doc]. Inside AIDL stubs, services must never
     call checkCallingOrSelfPermission() or enforceCallingOrSelfPermission() (Confused
     Deputy bypass); they must call enforceCallingPermission() or verify Binder.getCallingUid()
     during an active Binder transaction (rejecting callingUid == Process.myUid(), and never
     checking inside onBind() or onStartCommand()) via
     PackageManager.hasSigningCertificate(callingUid, certBytes,
     PackageManager.CERT_INPUT_SHA256) (security-tips, undated/older than 1 Nov 2026;
     Permissions & IPC Security Skill Guide, updated 2 Dec 2026) [primary: doc].
  ●​ Exact boundary — when a shared signing key IS required vs. NOT required: A
     shared signing key is required only when (1) enforcing pure
     android:protectionLevel="signature" without knownSigner, (2) declaring (<permission>)
     the exact same custom permission name across multiple packages, or (3) sharing a Linux
     UID/process via android:sharedUserId—which was deprecated in API 29, disallowed in
     targetSandboxVersion="2", capped for legacy installs via
     android:sharedUserMaxSdkVersion="32" (API 33), and strongly discouraged (Defining
     Permissions Guide, updated 4 Dec 2026; <manifest> guide, undated/older than 1 Nov
     2026) [primary: doc]. A shared signing key is not required for
     unpermissioned/normal-permission exported broadcasts (insecure-broadcast-receiver
     doc, undated/older than 1 Nov 2026), signature|knownSigner permissions,
     BroadcastOptions.setShareIdentityEnabled(true) validation, Activity launch intents,
     non-exported ContentProvider URI grants, or Bound Services verifying caller UIDs via
     hasSigningCertificate() (Android docs updated 2–4 Dec 2026) [primary: doc].

What I Could Not Verify

  ●​ Third-party FLAG_INCLUDE_STOPPED_PACKAGES behavior on Android 15–16:
     Whether an unprivileged user-space Shell passing
     Intent.FLAG_INCLUDE_STOPPED_PACKAGES on an explicit broadcast is blocked by
     BroadcastSkipPolicy from waking a force-stopped engine on Android 15–16 was not
     found (looked in developer.android.com/about/versions/15/behavior-changes-all and
     AOSP services/core/java/com/android/server/am/BroadcastSkipPolicy.java directory
     listings).
  ●​ Exact filterAppAccess failure mode for package-explicit broadcasts lacking
     <queries>: The internal method body showing whether BroadcastQueue silently drops or
     logs an exception when a caller invokes sendBroadcast(intent.setPackage(...)) without
     <queries> visibility into the target was not found (looked in ActivityManagerService.java,
     OverlayManagerService.java, and
     developer.android.com/training/package-visibility/declaring).
  ●​ Complete Android 16 Intent Redirection block specification: While default Intent
     Redirection hardening and Intent.removeLaunchSecurityProtection() were verified in
     versions/16/behavior-changes-all and versions/16/summary, the full list of nested-Intent
     conditions blocked by default was not found (full text extraction of
     developer.android.com/about/versions/16/behavior-changes-all was unavailable).

Recommended Actions

  1.​ Add explicit <queries><package android:name="..." /></queries> declarations in the
      Shell's AndroidManifest.xml for each supported engine app rather than requesting
      QUERY_ALL_PACKAGES [primary: doc].
  2.​ Keep separate signing keystores for the Shell and each engine app, avoiding
      android:sharedUserId completely [primary: doc].
  3.​ Launch engine workloads using explicit Activity intents (startActivity) combined with a
      non-exported FileProvider (android:exported="false", android:grantUriPermissions="true",
      scoped <grant-uri-permission android:pathPrefix="/shared/" />, and
      Intent.FLAG_GRANT_READ_URI_PERMISSION), revoking URI grants once
      consumption finishes [primary: doc].
  4.​ For background control or status RPC with cooperative engines, replace broadcasts with
      an exported Bound Service (Messenger or AIDL) gated either by
      android:protectionLevel="signature|knownSigner" (android:knownCerts) or by
      active-transaction Binder.getCallingUid() + PackageManager.hasSigningCertificate(...,
      CERT_INPUT_SHA256) checks that reject callingUid == Process.myUid() [primary: doc].
  5.​ For any remaining lightweight broadcasts, always set both intent.setPackage(enginePkg)
      and a matching <intent-filter> action string (satisfying Android 16 enforceIntentFilter),
      enable BroadcastOptions.setShareIdentityEnabled(true), and validate sentFromPackage
      in onReceive() [primary: doc].

Section b: Update-Integrity Design and Certificate Pinning Delta
The earlier study's update design pulls in opposite directions: refusing updates whenever an
engine's signing certificate changes conflicts directly with Android's v3/v3.1 apksigner rotate
lineage model, while APK Signature Scheme v4 incremental installation (IncFS) is inaccessible
to unprivileged user-space installers (SigningInfo, undated/older than 1 Nov 2026;
apksigning/v3-1, updated 1 Dec 2026; PackageInstaller.java, older than 1 Nov 2026) [primary:
doc] [primary: code] [inference: yours].
Quantifying the exact security delta across every lifecycle stage shows that certificate pinning in
the Shell solves a first-install authenticity problem (fetching from third-party release pages
where TLS proves only transport to GitHub/mirrors, not whether a release account was
hijacked), whereas PackageInstaller already enforces post-install continuity [inference: yours,
from primary: code]. Conversely, hard-coding a leaf-certificate equality check inside the Shell
APK turns both cryptographic key rotation (apksigner rotate) and administrative maintainer
transitions (unchained key replacement) into self-inflicted denial-of-service events [inference:
yours, from primary: doc].
Lifecycle Scenario        Native PackageInstaller Study's Naive Leaf-Cert Recommended Signed
                          Enforcement              Pin                      Index + Lineage History
                                                   (apkContentsSigners[0] (signingCertificateHisto
                                                   )                        ry)
First install from        Verifies APK v2/v3       + Adds high value:       + Adds high value:
third-party release       internal digest only;    Stops trojanized APK Stops substituted APK
page                      accepts any valid        before user prompt if + enforces expected
                          self-signed key on user release page or mirror versionCode and
                          approval (TOFU).         is compromised           apkSha256 [inference:
                                                   [inference: yours].      yours].
Routine same-key          Enforces full APK        0 (Adds nothing          + Moderate value:
update                    digest + SigningDetails cryptographic):           Signed index prevents
                          match; aborts            Duplicates               freeze/rollback attacks
                          mismatches with          ApkSignatureVerifier     or updates signed by a
                          INSTALL_FAILED_UP (only aborts before             stolen key [inference:
                          DATE_INCOMPATIBLE writing session bytes). yours].
                          .
Legitimate apksigner Validates singly-linked − Harmful (False               + Seamless: Matches
rotate (v3 / v3.1)        proof-of-rotation and    rejection): Leaf cert    pinned ancestor cert
Lifecycle Scenario  Native PackageInstaller Study's Naive Leaf-Cert Recommended Signed
                    Enforcement             Pin                      Index + Lineage History
                                            (apkContentsSigners[0] (signingCertificateHisto
                                            )                        ry)
                    CertCapabilities.INSTA changed, so Shell         inside OS-verified
                    LLED_DATA (1);          blocks a valid upstream getSigningCertificateHi
                    updates seamlessly.     update [inference:       story().
                                            yours].
Unchained key       Rejects in-place update − Harmful if static in + Controlled
change (upstream    (INSTALL_FAILED_UP APK: Permanently              migration: Signed
team change / lost  DATE_INCOMPATIBLE blocks engine updates remote index
key)                ); requires uninstall   until a new Shell APK is authorizes new root
                    (wiping data) +         shipped [inference:      cert and guides backup
                    reinstall.              yours].                  -> uninstall -> install
                                                                     [inference: yours].
Silent overwrite by Permitted if competing 0 (Adds nothing):         + Blocked via OS API:
competing app store store holds             Shell code is bypassed setRequestUpdateOwn
                    INSTALL_PACKAGES, when another installer ership(true) on initial
                    unless update           runs the session         install forces explicit
                    ownership was set on [inference: yours].         user consent.
                    initial install.
Findings

  ●​ Native same-signature enforcement in PackageInstaller: Committing a
     PackageInstaller.Session triggers PackageSessionVerifier.verifyAPK() -> VerifyingSession
     -> InstallPackageHelper / ReconcilePackageUtils ->
     PackageManagerServiceUtils.verifySignatures(), which verifies the v2/v3 Merkle tree via
     ApkSignatureVerifier and compares the incoming APK's SigningDetails against the
     installed package (PackageInstallerSession.java, PackageSessionVerifier.java on
     android16-release, InstallPackageHelper.java, ReconcilePackageUtils.java,
     PackageManagerServiceUtils.java — copyright 2014–2021, older than 1 Nov 2026;
     apksigning & apksigning/v2, undated/older than 1 Nov 2026) [primary: code] [primary:
     doc]. Any unauthorized key change fails closed in the OS with
     PackageManager.INSTALL_FAILED_UPDATE_INCOMPATIBLE
     (ReconcilePackageUtils.java and InstallPackageHelper.java, older than 1 Nov 2026)
     [primary: code].
  ●​ v3 and v3.1 proof-of-rotation mechanics and capability flags: APK Signature Scheme
     v3
     (0x3b[span_156](start_span)[span_156](end_span)[span_158](start_span)[span_158](en
     d_span)a06f8c, updated 1 Dec 2026) embeds a singly-linked proof-of-rotation structure
     inside signed data where each older X.509 certificate signs the next and attaches uint32
     capability flags (apksigning/v3, updated 1 Dec 2026) [primary: doc]. In AOSP
     SigningDetails.java, @CertCapabilities defines INSTALLED_DATA = 1,
     SHARED_USER_ID = 2, PERMISSION = 4, ROLLBACK = 8, and AUTH = 16;
     PackageManager permits a rotated key to upgrade an existing install only if
     checkCapability(..., CertCapabilities.INSTALLED_DATA) (or ROLLBACK for rollbacks)
     succeeds (SigningDetails.java, InstallPackageHelper.java, PackageSessionVerifier.java,
     PackageManagerServiceUtils.java, older than 1 Nov 2026) [primary: code].
●​   Why v3.1 works natively on Android 14–16—and why the Shell cannot run
     apksigner rotate on third-party engines: By default, apksigner places rotated keys in a
     v3.1 signing block (recognized on Android 13 / API 33+, and thus on all Android 14–16
     targets) while signing the v3 block with the original key for older platforms and embedding
     rotation-min-sdk-version stripping protection (apksigning/v3-1, updated 1 Dec 2026;
     apksigner, updated 5 Mar 2026, older than 1 Nov 2026) [primary: doc]. (Android 17 / API
     37 introduces hybrid post-quantum v3.2 block 0x70e1c89f pairing classical keys with
     ML-DSA-65/87, which Android 14–16 safely skips in favor of v3.0/v3.1; apksigning/v3-2,
     updated 1 Dec 2026 [primary: doc]). Because apksigner rotate requires possession of
     both --old-signer and --new-signer private keys (apksigner, updated 5 Mar 2026, older
     than 1 Nov 2026) [primary: doc], you can create a v3.1 lineage only for apps you sign
     yourself (the Shell and your CI-built GPL fork), never for externally signed third-party
     engine APKs [inference: yours].
●​   Where certificate pinning adds nothing, adds something, and causes harm: Pinning
     adds nothing against in-place tampering of an already-installed engine when the signer
     has not changed, because PackageManager already blocks mismatched signatures
     (InstallPackageHelper.java, older than 1 Nov 2026) [primary: code]. Pinning adds critical
     protection on first install (defeating TOFU if a third-party GitHub release or download
     mirror is compromised) and, when paired with an APK SHA-256 check inside a signed
     metadata index, blocks version-freeze/downgrade attacks or rogue builds signed by a
     compromised upstream key [inference: yours]. Pinning causes harm if implemented as a
     naive leaf check (getApkContentsSigners()[0]), which rejects legitimate v3/v3.1 rotations
     (SigningInfo explicitly states getSigningCertificateHistory() should be used for
     single-signer packages; undated/older than 1 Nov 2026) [primary: doc], or if baked
     statically into the Shell APK when an upstream project changes maintainers/keys without
     old-key access (requiring a remote index override plus user-consented backup, uninstall,
     and fresh install) [inference: yours, from secondary: article and primary: code].
●​   Android 14 Update Ownership (setRequestUpdateOwnership) is initial-install only:
     Declaring normal permission
     android.Manifest.permission.[span_163](start_span)[span_163](end_span)[span_166](sta
     rt_span)[span_166](end_span)ENFORCE_UPDATE_OWNERSHIP and calling
     SessionParams.setRequestUpdateOwnership(true) marks the Shell as update owner so
     any competing installer—including privileged stores holding INSTALL_PACKAGES—must
     pass an explicit user confirmation prompt to overwrite the engine (Manifest.permission
     and versions/14/features, undated/older than 1 Nov 2026; CTS diff 4b7e9de7, older than
     1 Nov 2026) [primary: doc] [primary: code]. Crucially, AOSP PackageInstaller.java
     specifies that "update ownership enforcement can only be enabled on initial installation.
     Set this to true on package update is a no-op" (PackageInstaller.java and commit
     3b84abda, older than 1 Nov 2026) [primary: code].
●​   Unattended update conditions since Android 12 (setRequireUserAction): Since API
     31 (versions/12/features, undated/older than 1 Nov 2026) [primary: doc], silent updates
     via SessionParams.setRequireUserAction(USER_ACTION_NOT_REQUIRED) require all
     of the following simultaneously: (1) user-granted REQUEST_INSTALL_PACKAGES on
     the Shell; (2) UPDATE_PACKAGES_WITHOUT_USER_ACTION declared in the Shell's
     manifest; (3) the Shell is the existing app's update owner (if update ownership is active),
     its installer of record (if not), or is self-updating; and (4) the target engine APK meets
     Android's advancing targetSdkVersion minimum (PackageInstaller.SessionParams,
   undated/older than 1 Nov 2026; PackageInstaller.java, PackageInstallerSession.java, and
   CTS diffs 4981550e/4b7e9de7, older than 1 Nov 2026) [primary: doc] [primary: code].
   Primary AOSP PackageInstaller.java directly confirms API 29+ on Android 12 and API
   30+ on Android 13 alongside an advancing floor (PackageInstaller.java and
   PackageInstallerSession.java, older than 1 Nov 2026) [primary: code], which a secondary
   distribution analysis (Forasoft, undated/2026) reports as API 31+ on Android 14, API
   33+ on Android 15, API 34+ on Android 16, and API 35+ on Android 17 [secondary:
   article]. Installers must always handle fallback
   PackageInstaller.STATUS_PENDING_USER_ACTION (PackageInstaller.SessionParams,
   undated/older than 1 Nov 2026) [primary: doc].
●​ Play Protect and 2026–2027 Android Developer Verification: During VerifyingSession,
   Android blocks file copy (mWaitForVerificationToComplete = true) and sends
   ACTION_PACKAGE_NEEDS_VERIFICATION to the system verifier
   (VerifyingSession.java, copyright 2021/older than 1 Nov 2026) [primary: code]. Google
   Play Protect runs real-time non-Play install scans, offline checks, and daily scans across
   all apps, displaying "Uncommon" developer warnings on unfamiliar signing keys and
   classifying apps as "Hostile downloaders" if at least 5% of 500+ observed downloads (25+
   downloads) are Potentially Harmful Applications (client-protections, updated 15 Aug 2025,
   older than 1 Nov 2026; cloud-based-protections, phacategories, warning-strings,
   undated/older than 1 Nov 2026) [primary: doc]. Play Protect checks for malware, not
   whether a benign APK matches an expected upstream author [inference: yours].
   Separately, Android Developer Verification (launched Aug–Sep 2026; expanding
   globally to all certified Android 8+ devices in 2027) verifies package name +
   signing-key hash at install time (developer-verification, undated/2026) [primary: doc]
   [secondary: forum]. Hobbyists distributing outside Play can use the Android Developer
   Console (offering zero-fee, no-ID Limited Distribution Accounts for up to 50 devices,
   or an Open-Source Registry), while unverified apps trigger an Advanced Sideload
   Flow (developer-verification, undated/2026) [primary: doc]; as noted in a secondary
   developer-community Q&A (agnostic-apollo gist, undated/2026), open-source forks
   cannot register a packageName already registered on Google Play by upstream
   [secondary: forum].
●​ APK Signature Scheme v4 and incremental installs cannot be used by a user-space
   Shell: While apksigner generates a v4 .apk.idsig Merkle tree (fs-verity 4 KB SHA-256
   blocks anchored to a required v2 or v3 apk_digest) for IncFS (apksigning/v4, updated 30
   Sep 2026, older than 1 Nov 2026) [primary: doc],
   SessionParams.setDataLoaderParams() and DataLoaderService are @SystemApi
   interfaces gated by @RequiresPermission(Manifest.permission.INSTALL_PACKAGES)
   (PackageInstaller.java, DataLoaderService.java, and commit 2c8ee7eb, older than 1 Nov
   2026) [primary: code]. Because a non-system Shell cannot hold INSTALL_PACKAGES,
   shipping .apk.idsig files adds zero value [inference: yours].
●​ Recommended minimal update-integrity design: Sign a compact remote JSON update
   catalog with an offline Ed25519/ECDSA key pinned in the Shell; for each engine list
   packageName, versionCode, apkSizeBytes, apkSha256, allowedRootCertSha256s, and
   keyMigrationAuthorized [inference: yours]. Download over HTTPS, verify apkSizeBytes
   and apkSha256, inspect PackageManager.getPackageArchiveInfo(apkFile,
   GET_SIGNING_CERTIFICATES) against signingInfo.getSigningCertificateHistory() (or all
   getApkContentsSigners() if hasMultipleSigners() is true) (SigningInfo, undated/older than
   1 Nov 2026) [primary: doc], and commit a standard MODE_FULL_INSTALL
     PackageInstaller.Session using requestUserPreapproval() +
     setRequestUpdateOwnership(true) on first install, and
     setRequireUserAction(USER_ACTION_NOT_REQUIRED) +
     commitSessionAfterInstallConstraintsAreMet() (Gentle Updates) on subsequent updates
     (versions/14/features and PackageInstaller.SessionParams, undated/older than 1 Nov
     2026; PackageInstaller.java and PackageInstallerSession.java, older than 1 Nov 2026)
     [primary: doc] [primary: code].

What I Could Not Verify

  ●​ Primary AOSP Javadoc lines for Android 14–16 USER_ACTION_NOT_REQUIRED
     targetSdk thresholds: While primary AOSP PackageInstaller.java and
     PackageInstallerSession.java confirm the advancing target-SDK rule and directly show
     API 29 (on Android 12) and API 30 (on Android 13) alongside references to API 31/33/34,
     the complete diff lines mapping Android 14 (31+), Android 15 (33+), and Android 16 (34+)
     were not found in primary code (direct access to
     android.googlesource.com/.../b9340486... was blocked) and therefore rely on the
     secondary Forasoft article.
  ●​ Full method body of PackageManagerServiceUtils.verifySignatures(): Direct text
     retrieval of PackageManagerServiceUtils.java failed on android.googlesource.com, so its
     signature-verification behavior was verified through its callers
     (PackageSessionVerifier.java, InstallPackageHelper.java, ReconcilePackageUtils.java)
     and SigningDetails.java.
  ●​ Detailed Open-Source Registry vetting terms beyond 50 devices: While
     developer.android.com/developer-verification confirms the free, no-ID 50-device Limited
     Distribution Account and links to an Open-Source Registry guide, the downstream guide's
     exact requirements for public open-source hobby apps exceeding 50 devices were not
     found in the archived pages.

Recommended Actions

  1.​ Remove APK Signature Scheme v4 (.apk.idsig) and IncFS logic from the Shell and CI
      pipeline, retaining standard v2 + v3/v3.1 APK signatures [primary: doc] [primary: code].
  2.​ Replace static in-code certificate pins with a signed JSON update manifest (verified by
      an offline Shell maintainer public key) specifying packageName, versionCode,
      apkSizeBytes, apkSha256, allowedRootCertSha256s, and keyMigrationAuthorized
      [inference: yours].
  3.​ Verify downloaded APKs before session creation by checking apkSizeBytes and
      apkSha256, then matching allowedRootCertSha256s against any entry in
      PackageManager.getPackageArchiveInfo(...,
      GET_SIGNING_CERTIFICATES).signingInfo.getSigningCertificateHistory() (falling back
      to exact-set getApkContentsSigners() only when
      hasMulti[span_144](start_span)[span_144](end_span)pleSigners() is true) [primary: doc].
  4.​ Call SessionParams.setRequestUpdateOwnership(true) (with
      ENFORCE_UPDATE_OWNERSHIP in the Shell manifest) and requestUserPreapproval()
      only on initial installation of an engine, and use
      setRequireUserAction(USER_ACTION_NOT_REQUIRED) plus
      commitSessionAfterInstallConstraintsAreMet() on updates while always handling
      STATUS_PENDING_USER_ACTION [primary: doc] [primary: code].
  5.​ When an upstream engine changes team/signing key without v3 proof-of-rotation
      (keyMigrationAuthorized = true in your signed index), prompt the user to back up engine
      data before running PackageInstaller.uninstall() followed by a fresh install [inference:
      yours, from primary: code and secondary: article].
  6.​ Register the Shell and your patched GPL fork (under a distinct applicationId) in the
      Android Developer Console (Limited Distribution Account for up to 50 devices, or
      Open-Source Registry for broader public distribution) prior to 2027 global enforcement
      [primary: doc] [secondary: forum].

Section c: GPL-3.0-or-later CI Release Obligations and License
Compatibility
Publishing CI-built binary APKs of a patched
[span_225](start_span)[span_225](end_span)GPL-3.0-or-later Android app on GitHub Releases
is an act of conveying a modified work in object-code form under GPLv3 Sections 0, 5, and 6
(GPLv3 text, published 29 June 2007, older than 1 Nov 2026) [primary: licence text]. Because
this upstream project's original GitHub home has already vanished once, any compliance
posture that depends on upstream's continued hosting—or that mixes incompatible CC
BY-NC-ND 4.0 files into the build—exposes the project to immediate copyright-license
termination [inference: yours, from primary: licence text and primary: doc].
Two structural rules in GPLv3 govern CI releases on GitHub [primary: licence text]. First,
network binary distribution operates strictly under Section 6(d), which makes the binary
distributor non-delegably responsible for continuous availability of the exact Corresponding
Source—a duty that fails catastrophically when pointing to external repositories that get deleted
or DMCA-removed, as SFC documented in real enforcement cases (Use The Source, Feb
2024–Apr 2025, older than 1 Nov 2026) [primary: licence text] [primary: doc]. Second, under
Section 5(c), the entire combined APK must be licensed as a whole under GPLv3 without any
Section 7/10 "further restrictions", permitting LGPL-2.1/3.0, Apache-2.0, MIT/Expat, and
unmarked MPL-2.0 modules (provided their attribution and file-level notices are preserved)
while strictly forbidding CC BY-NC-ND 4.0 material (GPLv3 §5c, §7, 29 June 2007; FSF License
List, undated; CC BY-NC-ND 4.0 Legal Code, 2013/2014 — all older than 1 Nov 2026) [primary:
licence text] [primary: doc].

Findings

  ●​ Corresponding Source scope includes all required code and compilation/packaging
     scripts (GPLv3 §1): Under GPLv3 Section 1 (29 June 2007, older than 1 Nov 2026),
     "Corresponding Source" means all source code needed to generate, install, run, and
     modify the object code, "including scripts to control those activities", interface
     definitions (.aidl, JNI headers), and source for all bundled shared libraries (NDK .so
     modules) and linked subprograms specifically required by the app, excluding only
     "System Libraries" (standard Android OS/SDK/NDK runtimes), unmodified
     general-purpose build tools (JDK, Clang, Gradle binary, apksigner), and files automatically
     regenerated from other Corresponding Source parts [primary: licence text] [inference:
     yours]. SFC emphasizes that omitting or substituting incomplete "scripts used to control
     compilation and installation" is the hallmark modern "incomplete-ccs" violation, averaging
     15 rounds of compliance reports to resolve (SFC blog, 17 May 2026; Use The Source,
     through Jan 2026; Copyleft Guide, 2018 — all older than 1 Nov 2026) [primary: doc].
●​   Installation Information and why private APK signing keys need NOT be disclosed
     (GPLv3 §6): GPLv3 Section 6 requires "Installation Information" (methods, procedures,
     authorization keys to install and execute modified versions on a "User Product") only
     when object code is conveyed in, with, or specifically for a User Product "and the
     conveying occurs as part of a transaction in which the right of possession and use
     of the User Product is transferred to the recipient in perpetuity or for a fixed term"
     (GPLv3 §6, 29 June 2007; Quick Guide to GPLv3, undated — both older than 1 Nov
     2026) [primary: licence text] [primary: doc]. Publishing a standalone APK on GitHub
     transfers no physical device, and users can sign modified APKs with their own key
     (apksigner sign --ks debug.keystore) and install them on standard Android hardware
     without your private signing key (apksigning/v4 test procedure, 30 Sep 2026; FSF GPL
     FAQ, undated — both older than 1 Nov 2026) [primary: doc] [inference: yours].
●​   Simultaneous source offering (§6d) vs. the inapplicable three-year written offer
     (§6b): Under GPLv3 Sections 6(a) and 6(b) (29 June 2007, older than 1 Nov 2026),
     accompanying binaries with a three-year written offer is permitted only when conveying
     object code "in, or embodied in, a physical product (including a physical distribution
     medium)", and Section 6(c) allows passing along a received written offer only
     occasionally, noncommercially, and without modifications for binaries originally received
     under Section 6(b) (GPLv3 §6a–6c, 29 June 2007; SFC blog, 17 May 2026; Copyleft
     Guide, 2018 — all older than 1 Nov 2026) [primary: licence text] [primary: doc]. Because
     GitHub Releases distributes binaries over a network server, Section 6(d) requires offering
     equivalent no-charge download access to the machine-readable Corresponding Source
     (in a publicly documented, password-free archive) alongside the APK [primary: licence
     text].
●​   Upstream repository disappearance and why a patch series + upstream tag pointer
     is insufficient: FSF's GPL FAQ
     (#D[span_259](start_span)[span_259](end_span)istributingSourceIsInconvenient,
     undated/older than 1 Nov 2026) explicitly rejects shipping diffs plus an upstream
     reference: "The standard distribution site may have a newer version, but the same diffs
     probably won't work with that version. So you need to provide complete sources, not
     just diffs, with the binaries." [primary: doc]. Moreover, GPLv3 Section 6(d) mandates
     that "Regardless of what server hosts the Corresponding Source, you remain obligated
     to ensure that it is available for as long as needed to satisfy these requirements"
     (GPLv3 §6d, 29 June 2007, older than 1 Nov 2026) [primary: licence text]. Because this
     upstream project's first GitHub home already disappeared—mirroring real enforcement
     failures documented by SFC when upstream Git repositories were deleted (Use The
     Source: Google Nest Hello, 2 Feb 2024 / 30 Apr 2025, older than 1 Nov 2026) [primary:
     doc]—relying on an upstream link breaches Section 6(d) immediately if upstream moves
     or is removed, triggering automatic rights termination under GPLv3 Section 8 (29 June
     2007, older than 1 Nov 2026) [primary: licence text]. (Mirroring your complete source
     tarballs to a second forge also insulates compliance against GitHub account/platform
     disruptions highlighted by SFC in June–July 2026, older than 1 Nov 2026 [primary: doc]
     [inference: yours]).
●​   Mandatory notice, license-file, and UI duties (GPLv3 Sections 4, 5, and 7): You must
     preserve all upstream copyright notices and warranty disclaimers and include a verbatim,
     complete copy of GPLv3 (COPYING, including preamble) (§4; licenses.html,
   gpl-howto.html, gpl-faq.html, undated/older than 1 Nov 2026) [primary: licence text]
   [primary: doc]; place prominent modification notices and dates in every modified
   source file (§5a); license the whole work under GPLv3 (§5b–c); preserve and update
   interactive UI "Appropriate Legal Notices" (copyright, no-warranty, GPLv3 conveyance
   notice, and how to view GPLv3 in a prominent menu/About screen) if upstream has them
   (§0, §5d); and honor upstream Section 7(a)–(f) additional terms such as author
   attributions (§7b), distinct marking of modified versions (§7c), and trade-name/trademark
   exclusions (§7e) (GPLv3 §0, §4, §5, §7, 29 June 2007, older than 1 Nov 2026) [primary:
   licence text]. (Your separate Shell app, launching the GPLv3 app as a distinct process
   via standard Android Intents without linking GPL code, qualifies as a separate program /
   "aggregate" rather than a derivative work; GPLv3 §5 final paragraph, 29 June 2007; FSF
   FAQ #GPLAndNonfreeOnSameMachine, undated/older than 1 Nov 2026 [primary: licence
   text] [primary: doc] [inference: yours]).
●​ Bundled component compatibility (LGPL, Apache-2.0, MIT, MPL-2.0, and AGPLv3
   note): LGPL-2.1 (Feb 1999) and LGPL-3.0 (29 June 2007) are fully compatible with
   GPLv3 (LGPL-2.1 §3 allows relicensing copies to GPLv2+/GPLv3; LGPL-3.0 §2b and §4
   combine directly when shipping both COPYING and COPYING.LESSER plus UI copyright
   notices if displayed) (FSF License List & gpl-howto, undated; LGPL texts — all older than
   1 Nov 2026) [primary: doc] [primary: licence text]. Apache-2.0 (Jan 2004) is one-way
   compatible with GPLv3 (though incompatible with GPL-2.0-only), requiring a copy of
   Apache-2.0, modification notices on changed Apache files, retained source
   copyright/patent/trademark/attribution notices, and reproduction of readable attribution
   notices from any upstream NOTICE file under Apache-2.0 Section 4 (FSF License List,
   undated; Apache-2.0 §4, Jan 2004 — older than 1 Nov 2026) [primary: doc] [primary:
   licence text]. MIT / Expat is GPLv3-compatible provided its copyright and permission
   notices are preserved (FSF License List, undated; MIT text, undated — older than 1 Nov
   2026) [primary: doc] [primary: licence text]. MPL-2.0 is indirectly compatible with GPLv3 in
   a "Larger Work" under MPL-2.0 Section 3.3 only if the files do not carry Exhibit B
   "Incompatible With Secondary Licenses" notices (and were not upgraded from straight
   MPL 1.1-only), requiring unmodified MPL-2.0 Exhibit A file headers to remain intact so
   files are additionally distributed under both MPL-2.0 and GPLv3 (FSF License List,
   undated; MPL 2.0 FAQ, 30 Jan 2024; Mozilla combining/differences guides, undated — all
   older than 1 Nov 2026) [primary: doc]. (Note: AGPLv3 and GPLv3 also explicitly permit
   linking with each other, though adding AGPLv3 modules would trigger network-interaction
   source duties; FSF FAQ #AGPLGPL, undated/older than 1 Nov 2026 [primary: doc]).
●​ Why CC BY-NC-ND 4.0 code must NEVER be mixed in: Creative Commons
   recommends against using CC licenses for software (except CC0, while CC BY-SA 4.0
   has one-way GPLv3 compatibility for indistinguishable content), and FSF classifies CC
   BY-NC and CC BY-ND as non-free and GPL-incompatible (CC FAQ, updated 13 May
   2025; FSF License List, undated — both older than 1 Nov 2026) [primary: doc]. Under the
   CC BY-NC-ND 4.0 Legal Code (2013/2014, older than 1 Nov 2026), NoDerivatives
   (§1(1), §2(a)(1)(B), §3(a)(1)(A)) prohibits sharing any Adapted Material (making
   distribution of a compiled derivative APK copyright infringement), NonCommercial (§1(8),
   §2(a)(1)(A)) forbids commercial use (clashing with GPLv3 §4 commercial freedom and
   imposing a prohibited "further restriction" under GPLv3 §7 and §10), and No
   Downstream Restrictions (§2(a)(5)(B)) collides with GPLv3 §5(c) whole-work
   copyleft—triggering automatic license termination under both CC 4.0 (30-day cure
   window) and GPLv3 Section 8 (CC BY-NC-ND 4.0 Legal Code & Deed; CC version4 &
      plaintext docs, 7 Jan 2014; GPLv3 §4, §5c, §7, §8 — all older than 1 Nov 2026) [primary:
      licence text] [primary: doc].

What I Could Not Verify

  ●​ Complete paragraph bodies of FSF GPL FAQ anchors #GiveSigningKeys and
     #AnonFTPAndSendSources: While those FAQ titles and adjacent excerpts appeared in
     gnu.org/licenses/gpl-faq.html, their full paragraph texts were not found in the archived
     slices; the signing-key and network-server obligations above rely directly on the verbatim
     legal text of GPLv3 Section 6 and Section 6(d).
  ●​ Upstream repository's exact dependency tree and Section 7 notices: Because the
     specific upstream project name and source tree were not supplied, whether upstream
     contains any GPL-2.0-only files (which conflict with Apache-2.0), MPL-2.0 Exhibit B
     headers, or custom Section 7(c)/(e) branding notices was not found (must be scanned
     directly in your repository).
  ●​ FSF or SFC guidance published after 1 November 2026: Licensing commentary from
     FSF or SFC newer than 1 November 2026 was not found (looked across
     gnu.org/licenses/ and sfconservancy.org/blog/ and /usethesource/, where the newest SFC
     items are dated May–July 2026).

Recommended Actions

  1.​ Assign a distinct applicationId, display name, and icon to your patched GPL fork so
      modified builds are clearly marked as distinct from upstream (GPLv3 §7c/§7e), do not
      collide with upstream installs (INSTALL_FAILED_UPDATE_INCOMPATIBLE), and can be
      registered under Android Developer Verification [primary: licence text] [primary: code]
      [secondary: forum].
  2.​ Add a fail-closed license check in CI that rejects any commit or dependency introducing
      CC-BY-NC*, CC-BY-ND*, "Incompatible With Secondary Licenses", or GPL-2.0-only
      combined with Apache-2.0 [primary: licence text] [primary: doc].
  3.​ Prepend prominent modification and date notices (Modified by <Project> on
      YYYY-[span_264](start_span)[span_264](end_span)MM-DD: <change summary>) to
      every patched source file to satisfy GPLv3 Section 5(a) [primary: licence text].
  4.​ Ship verbatim COPYING (GPLv3), COPYING.LESSER (if LGPL is bundled),
      LICENSE-APACHE-2.0 plus consolidated upstream NOTICE attributions (if Apache-2.0 is
      bundled), MIT copyright notices, intact MPL-2.0 Exhibit A headers, and a BUILD.md
      self-signing guide in the source root and in the app's interactive "About / Open Source
      Licenses" UI screen [primary: licence text] [primary: doc] [inference: yours].
  5.​ Generate and upload a complete, self-contained Corresponding Source tarball
      (.tar.gz) of the exact post-patch source tree, resolved submodules, and Gradle/CMake/CI
      build scripts onto the exact same GitHub Release as every published .apk, and mirror
      both artifacts to an independent secondary host [primary: licence text] [primary: doc]
      [inference: yours].

Section d: CI Release Step Checklist and Three Highest-Risk Mistakes
Automating compliance and signing verification inside the CI release job eliminates human drift
across repeated nightly or tagged builds [inference: yours]. Among all failure modes examined
in Sections a–c, three mistakes carry severe legal or operational consequences: (1) shipping
binary APKs with only diffs/upstream pointers or written offers instead of complete source
tarballs under GPLv3 Section 6(d); (2) allowing CC BY-NC-ND 4.0 or incompatible third-party
files into the tree; and (3) hard-pinning leaf signing certificates while retaining upstream's
applicationId [inference: yours, from primary: licence text, primary: doc, and primary: code].

Findings

  ●​ CI Checklist Step 1 — Forbidden License Quarantine: Scan all repository files,
     populated git submodules, and Gradle/NDK dependency manifests; fail the build before
     compilation if any file matches CC BY-NC-ND 4.0 (or any -NC / -ND Creative Commons
     license), MPL-2.0 Exhibit B ("Incompatible With Secondary Licenses"), or GPL-2.0-only
     alongside Apache-2.0 (GPLv3 §5c, §7, §8; CC BY-NC-ND 4.0 §2a, §3a; FSF License List;
     MPL 2.0 FAQ — all older than 1 Nov 2026) [primary: licence text] [primary: doc].
  ●​ CI Checklist Step 2 — Fork Identity and Android 14–16 Security Lint: Verify that
     applicationId matches your fork namespace (never upstream's), targetSdk is 34–36,
     android:sharedUserId is absent, every component explicitly sets android:exported,
     custom cross-key permissions use signature|knownSigner, and runtime registerReceiver()
     calls pass RECEIVER_EXPORTED or
     RECEIVER_NOT_EXPOR[span_284](start_span)[span_284](end_span)[span_287](start
     _span)[span_287](end_span)TED (Defining Permissions & Broadcasts guides, updated
     2–4 Dec 2026; <manifest> & behavior-changes-14 docs, undated/older than 1 Nov 2026)
     [primary: doc] [secondary: forum].
  ●​ CI Checklist Step 3 — GPLv3 Sections 4, 5, and 7 Notice Audit: Assert that every
     patched file contains a prominent modification notice and date (§5a), COPYING (full
     GPLv3), COPYING.LESSER (if LGPL), Apache-2.0 LICENSE + NOTICE texts (§4d),
     intact MPL-2.0 Exhibit A headers, and BUILD.md (with self-signing commands) exist in
     the tree, and the app's UI "About / Licenses" asset embeds these notices plus the source
     download URL (GPLv3 §0, §4, §5, §7; Apache-2.0 §4; LGPL-3.0 §4; Mozilla combining
     guide — all older than 1 Nov 2026) [primary: licence text] [primary: doc].
  ●​ CI Checklist Step 4 — Complete Corresponding Source Archive Assembly: From the
     exact patched workspace (with all git submodules checked out, Gradle/CMake scripts,
     and sanitized CI build scripts included, and private signing keystores stored outside the
     workspace), create <app>-<version>-complete-corresponding-source.tar.gz and compute
     its SHA-256 (GPLv3 §1, §6d, 29 June 2007; SFC CCS guidance, 17 May 2026 — both
     older than 1 Nov 2026) [primary: licence text] [primary: doc] [inference: yours].
  ●​ CI Checklist Step 5 — Clean-Container Rebuild Verification: Extract
     <app>-<version>-complete-corresponding-source.tar.gz in an isolated build environment
     (at minimum on tagged releases) and run the documented build command in BUILD.md
     to confirm zero missing scripts, submodules, or hidden dependencies (SFC Use The
     Source & May 2026 CCS guidance, older than 1 Nov 2026) [primary: doc] [inference:
     yours].
  ●​ CI Checklist Step 6 — v2 + v3/v3.1 Signing and Lineage Verification: Sign the release
     APK with apk[span_267](start_span)[span_267](end_span)signer sign (passing --lineage
     and --next-signer if your fork's own key has rotated; omitting .apk.idsig v4 reliance) and
     verify with apksigner verify --verbose (apksigning/v3-1, updated 1 Dec 2026; apksigner,
     updated 5 Mar 2026, older than 1 Nov 2026) [primary: doc].
  ●​ CI Checklist Step 7 — Atomic Dual-Asset Publication and Signed Shell Index
     Update: Keep the GitHub Release in draft state until both <app>-<version>.apk and
     <app>-<version>-complete-corresponding-source.tar.gz (plus .sha256 checksums) finish
     uploading, publish atomically with clear source directions next to the APK link, push a
     mirror backup, and sign the updated Shell JSON update manifest (GPLv3 §6d, 29 June
     2007, older than 1 Nov 2026) [primary: licence text] [inference: yours].
  ●​ Highest-Risk Mistake 1 — Publishing binary APKs with only a patch series +
     upstream tag link (or a written offer) instead of a full Corresponding Source
     archive: Directly contravenes GPLv3 Section 6(d) and FSF's diff prohibition
     (#DistributingSourceIsInconvenient), and leaves you unable to fulfill your non-delegable
     Section 6(d) availability duty if upstream disappears again—triggering automatic license
     termination under GPLv3 Section 8 until ceased or cured (GPLv3 §6b, §6d, §8, 29 June
     2007; FSF GPL FAQ, undated — older than 1 Nov 2026) [primary: licence text] [primary:
     doc].
  ●​ Highest-Risk Mistake 2 — Mixing CC BY-NC-ND 4.0 code (or incompatible
     M[span_187](start_span)[span_187](end_span)[span_189](start_span)[span_189](e
     nd_span)PL-2.0 Exhibit B / GPL-2.0-only + Apache-2.0 modules) into the repository
     or APK: Produces an unredistributable binary where licensing the whole work under
     GPLv3 (§5c) infringes the CC BY-NC-ND 4.0 licensor's NoDerivatives and
     NonCommercial restrictions, while enforcing CC BY-NC-ND 4.0 violates GPLv3 Sections
     7 and 10 and automatically terminates rights under Section 8 (GPLv3 §5c, §7, §8; CC
     BY-NC-ND 4.0 §2a, §3a — older than 1 Nov 2026) [primary: licence text].
  ●​ Highest-Risk Mistake 3 — Hard-pinning leaf signing certificates
     (getApkContentsSigners()[0]) in the Shell APK and reusing upstream's
     applicationId on your patched GPL fork: Leaf-only pinning breaks valid apksigner
     rota[span_325](start_span)[span_325](end_span)[span_328](start_span)[span_328](end_
     span)[span_331](start_span)[span_331](end_span)te v3.1 engine updates (SigningInfo,
     undated/older than 1 Nov 2026; apksigning/v3-1, updated 1 Dec 2026) [primary: doc],
     while keeping upstream's applicationId causes
     INSTALL_FAILED_UPDATE_INCOMPATIBLE clashes with upstream builds
     (InstallPackageHelper.java, older than 1 Nov 2026) [primary: code], risks origin/trademark
     issues under GPLv3 Section 7(c)/(e) [primary: licence text], and prevents developer
     registration under Google's 2026–2027 Android Developer Verification
     (developer-verification, undated/2026; community Q&A gist, 2026) [primary: doc]
     [secondary: forum].

What I Could Not Verify

  ●​ CI runner platform and keystore secret-management backend: Whether the project
     executes builds on GitHub Actions hosted runners, self-hosted hardware, or Nix/Docker
     containers was not found (not specified in the project description), so CI gates are
     defined in runner-agnostic steps.

Recommended Actions

  1.​ Enforce draft: true release creation in CI so a release becomes publicly downloadable
      only after both .apk and -complete-corresponding-source.tar.gz uploads return HTTP
      success [inference: yours, from primary: licence text].
  2.​ Add a pre-build CI step scanning for forbidden license strings (by-nc, by-nd, Incompatible
          With Secondary Licenses) and verifying that modified files in git diff contain dated
          modification headers [inference: yours, from primary: licence text and primary: doc].
      3.​ Run an automated tarball-extraction compile test on every tagged release to verify
          Complete Corresponding Source integrity before publishing binaries [primary: doc]
          [inference: yours].
---

3. Complete Source Table
Every source cited in this report is listed below with its URL or AOSP path, publication or
last-updated date relative to the 1 November 2026 benchmark, and classification label.
Cited Reference IDs      URL or AOSP /             Date & Vintage Status Source Label
                         Document Path             (vs. 1 Nov 2026)
                         https://developer.androi 2026-12-04 UTC          [primary: doc]
                         d.com/guide/topics/per (Newer than 1 Nov
                         missions/defining         2026)
                         https://developer.androi 2026-12-04 UTC          [primary: doc]
                         d.com/training/package (Newer than 1 Nov
                         -visibility/declaring     2026)
                         https://developer.androi 2026-12-04 UTC          [primary: doc]
                         d.com/training/package (Newer than 1 Nov
                         -visibility/automatic     2026)
                         https://developer.androi 2026-12-04 UTC          [primary: doc]
                         d.com/about/versions/1 (Newer than 1 Nov
                         5/behavior-changes-all 2026)
                         https://developer.androi 2026-12-04 UTC          [primary: doc]
                         d.com/privacy-and-sec (Newer than 1 Nov
                         urity/security-best-pract 2026)
                         ices
                         https://developer.androi 2026-12-02 UTC          [primary: doc]
                         d.com/develop/backgro (Newer than 1 Nov
                         und-work/background-t 2026)
                         asks/broadcasts
                         https://developer.androi 2026-12-02 UTC          [primary: doc]
                         d.com/agents/skills/sec (Newer than 1 Nov
                         urity/android-permissio 2026)
                         ns-security/skill
                         https://source.android.c 2026-12-01 UTC          [primary: doc]
                         om/docs/security/featur (Newer than 1 Nov
                         es/apksigning/v3          2026)
                         https://source.android.c 2026-12-01 UTC          [primary: doc]
                         om/docs/security/featur (Newer than 1 Nov
                         es/apksigning/v3-1        2026)
                         https://source.android.c 2026-12-01 UTC          [primary: doc]
                         om/docs/security/featur (Newer than 1 Nov
                         es/apksigning/v3-2        2026)
Cited Reference IDs   URL or AOSP /             Date & Vintage Status Source Label
                      Document Path             (vs. 1 Nov 2026)
                      https://source.android.c 2026-09-30 UTC (Older [primary: doc]
                      om/docs/security/featur than 1 Nov 2026)
                      es/apksigning/v4
                      https://sfconservancy.or 2026-07-03 (Older than [primary: doc]
                      g/blog/2026/jul/03/githu 1 Nov 2026)
                      b-gen-ai-california-2275
                      7-ok-for-foss-license/
                      https://sfconservancy.or Late June 2026 event [primary: doc]
                      g/GiveUpGitHub/           ref (Older than 1 Nov
                                                2026)
                      https://sfconservancy.or 2026-05-17 (Older than [primary: doc]
                      g/blog/2026/may/17/i[s 1 Nov 2026)
                      pan_375](start_span)[s
                      pan_375](end_span)nc
                      omplete-corresponding-
                      source-code-copyleft-a
                      gpl/
                      https://developer.andro[ 2026-03-05 UTC (Older [primary: doc]
                      span_95](start_span)[s than 1 Nov 2026)
                      pan_95](end_span)id.c
                      om/tools/apksigner
                      https://developer.androi 2026-03-03 UTC (Older [primary: doc]
                      d.com/about/versions/o than 1 Nov 2026)
                      reo/background
                      https://sfconservancy.or 2024-02-02 to           [primary: doc]
                      g/usethesource/ &         2026-01-28 (Older than
                      .../candidate/google-ne 1 Nov 2026)
                      st-hello-round-2-of-n/
                      https://developers.goog 2025-08-15 UTC (Older [primary: doc]
                      le.com/android/play-pro than 1 Nov 2026)
                      tect/client-protections
                      https:[span_191](start_ 2025-05-13 UTC (Older [primary: doc]
                      span)[span_191](end_s than 1 Nov 2026)
                      pan)//creativecommons
                      .org/faq/
                      https://www.mozilla.org/ 2024-01-30 (Older than [primary: doc]
                      en-US/MPL/2.0/FAQ/ 1 Nov 2026)
                      https://copyleft.org/g[sp 2018 (Copyright        [primary: doc]
                      an_67](start_span)[spa 2003–2018) (Older
                      n_67](end_span)uide/ than 1 Nov 2026)
                      h[span_278](start_span 2014-01-07 (Older than [primary: doc]
                      )[span_278](end_span) 1 Nov 2026)
                      [span_281](start_span)[
                      span_281](end_span)tt
                      ps://creativecommons.o
Cited Reference IDs   URL or AOSP /             Date & Vintage Status Source Label
                      Document Path             (vs. 1 Nov 2026)
                      rg/2014/01/07/plaintext-
                      versions-of-creative-co
                      mmons-4-0-licenses/
                      https://www.gnu.org/lice 2007-06-29 (Older than [primary: licence text]
                      nses/gpl-3.0.html         1 Nov 2026)
                      https://www.gnu.org/lice 2007-06-29 (Older than [primary: licence text]
                      nses/gpl-3.0.txt          1 Nov 2026)
                      https://www.gnu.org/lice 2007-06-29 (HTML rev [primary: licence text]
                      nses/lgp[span_193](sta 2025-11-11) (Older
                      rt_span)[span_193](en than 1 Nov 2026)
                      d_span)l-3.0.html
                      https://www.apache.org January 2004 (Older [primary: licence text]
                      /licenses/LICENSE-2.0 than 1 Nov 2026)
                      https://www.gnu.org/lice February 1999 (Older [primary: licence text]
                      nses/old-licenses/lgpl-2 than 1 Nov 2026)
                      .1.html
                      https://creativecommon Date not in page text [primary: licence text]
                      s.org/licenses/by-nc-nd/ (CC 4.0 published
                      4.0/legalcode.en          2013/2014, older)
                      https://creativecommon Date not in page text [primary:[span_342](sta
                      s.org/licenses/by-nc-nd/ (Older than 1 Nov      rt_span)[span_342](en
                      4.0/deed.en &             2026)                 d_span) doc]
                      .../licensing-considerati
                      ons/version4/
                      https://opensource.org/l Date not in page text [primary: licence text]
                      icense/mit                (Canonical MIT text,
                                                older)
                      https://www.mozilla.org/ Date not in page text [primary: doc]
                      en-US/MPL/2.0/combini (Older than 1 Nov
                      ng-mpl-and-gpl/ &         2026)
                      .../differences/
                      https://www.gnu.org/lice Date not in page text [primary: doc]
                      nses/licenses.html,       (Older than 1 Nov
                      quick-guide-gplv3.html, 2026)
                      gpl-howto.html
                      https://www.gnu.org/lice Date not in page text [primary: doc]
                      nses/license-list.html (Older than 1 Nov
                                                2026)
                      https://www.gnu.org/lice Date not in page text [primary: doc]
                      nses/license-list.html (Older than 1 Nov
                      (MPL Sec 3.3 &            2026)
                      Creative Commons
                      entries)
                      https://www.gnu.org/lice Date not in page text [primary: doc]
                      nses/gpl-faq.html         (Older than 1 Nov
Cited Reference IDs   URL or AOSP /             Date & Vintage Status Source Label
                      Document Path             (vs. 1 Nov 2026)
                                                2026)
                      https://www.gnu.org/lice Date not in page text [primary: doc]
                      nses/gpl-faq.html (Diffs, (Older than 1 Nov
                      signing keys, and         2026)
                      written offer entries)
                      h[span_311](start_span Date not in page text [pr[span_312](start_spa
                      )[span_311](end_span)t (Older than 1 Nov        n)[span_312](end_span
                      tps://developer.android. 2026)                  )imary: doc]
                      com/about/versions/14/
                      behavior-changes-14
                      https://developer.androi Date not in page text [primary: doc]
                      d.com/about/versions/1 (Older than 1 Nov
                      4/behavior-changes-all 2026)
                      https://developer.androi Date not in page text [primary: doc]
                      d.com/about/versions/1 (Older than 1 Nov
                      4/features                2026)
                      https://developer.androi Date not in page text [primary: doc]
                      d.com/about/versions/1 (Older than 1 Nov
                      5/summary &               2026)
                      .../reference/compat-fra
                      mework-changes
                      https://developer.androi Date not in page text [primary: doc]
                      d.com/about/versions/1 (Treated as older than
                      6/behavior-changes-16, 1 Nov 2026)
                      behavior-changes-all,
                      summary
                      https://developer.androi Date not in page text [primary: doc]
                      d.com/about/versions/1 (Older than 1 Nov
                      2/features                2026)
                      https://source.android.c Date not in page text [primary: doc]
                      om/docs/security/featur (Older than 1 Nov
                      es/apksigning & .../v2 2026)
                      https://developer.androi Date not in page text [primary: doc]
                      d.com/guide/topics/man (Treated as older than
                      ifest/{receiver,manifest, 1 Nov 2026)
                      grant-uri-permission,pr
                      ovider,service}-element
                      https://developer.androi Date not in page text [primary: doc]
                      d.com/privacy-and-sec (Treated as older than
                      urity/{risks/android-exp 1 Nov 2026)
                      orted,risks/insecure-bro
                      adcast-receiver,security
                      -tips}
                      https://developer.androi Date not in page text [primary: doc]
                      d.com/{.../broadcast-ex (Treated as older than
Cited Reference IDs   URL or AOSP /               Date & Vintage Status Source Label
                      Document Path               (vs. 1 Nov 2026)
                      ceptions,guide/compon 1 Nov 2026)
                      ents/intents-filters,.../bo
                      und-services}
                      https://developer.androi Date not in page text [primary: doc]
                      d.com/reference/androi (Treated as older than
                      d/{app/LauncherActivity 1 Nov 2026)
                      ,Manifest.permission,co
                      ntent/pm/SigningInfo,co
                      ntent/pm/ProviderInfo,c
                      ontent/pm/PackageInst
                      aller.SessionParams}
                      https://developer.androi Date not in page text [primary: doc]
                      d.com/reference/androi (Treated as older than
                      d/{Manifest.permission, 1 Nov 2026)
                      content/pm/SigningInfo}
                      https://developer.androi Date not in page text [primary: doc]
                      d.com/developer-verific (Covers Aug–Sep
                      ation                       2026 & 2027)
                      https://developers.goog Date not in page text [primary:[span_21](start
                      le.com/android/play-pro (Older than 1 Nov         _span)[span_21](end_s
                      tect/{cloud-based-prote 2026)                     pan) doc]
                      ctions,phacateg[span_7
                      2](start_span)[span_72]
                      (end_span)ories,warnin
                      g-strings}
                      AOSP                        Commit date not       [primary: code]
                      platform/frameworks/ba found (Copyright
                      se (android16-release): 2021, older)
                      services/core/java/com/
                      android/server/pm/Pack
                      ageSes[span_22](start
                      _span)[span_22](end_s
                      pan)sionVerifier.java
                      AOSP                        Commit date not       [primary: code]
                      platform/frameworks/ba found (Copyright
                      se (e2810a1129b60): 2021, older)
                      core/java/android/conte
                      nt/pm/SigningDetails.ja
                      va
                      AOSP                        Commit date not       [primary: code]
                      platform/frameworks/ba found (Copyright
                      se (master):                2014, older)
                      core/java/android/conte
                      nt/pm/PackageInstaller.
                      java
Cited Reference IDs   URL or AOSP /             Date & Vintage Status   Source Label
                      Document Path             (vs. 1 Nov 2026)
                      AOSP                      Commit date not         [primary: code]
                      platform/frameworks/ba found (Older than 1
                      se (master / 2c8ee7eb / Nov 2026)
                      b9340486):
                      core/java/android/conte
                      nt/pm/PackageInstaller.
                      java
                      AOSP                      Commit date not         [primary: code]
                      platform/frameworks/ba found (Older than 1
                      se (master /              Nov 2026)
                      3b84abda):
                      core/java/android/conte
                      nt/pm/PackageInstaller.
                      java
                      AOSP                      Commit date not         [primary: code]
                      platform/frameworks/ba found (Copyright
                      se (master):              2014, older)
                      services/core/java/com/
                      android/server/pm/Pack
                      ageInstallerSession.jav
                      a
                      AOSP                      Commit date not         [primary: code]
                      platform/frameworks/ba found (Copyright
                      se:                       2016–2021, older)
                      services/core/java/com/
                      android/server/pm/{Pac
                      kageManagerServiceUt
                      ils,ReconcilePackageUt
                      ils,InstallPackageHelpe
                      r}.java
                      AOSP                      Commit date not         [primary: code]
                      platform/frameworks/ba found (Older than 1
                      se (master /              Nov 2026)
                      3a04799f68de):
                      services/core/java/com/
                      android/server/pm/{Inst
                      allPackageHelper,Pack
                      ageManagerServiceUtil
                      s}.java
                      AOSP                      Commit date not         [primary: code]
                      platform/prebuilts/fullsd found (Copyright
                      k/sources                 2021, older)
                      (88c7ff1cd72d):
                      android-34/com/android
                      /server/pm/VerifyingSes
Cited Reference IDs   URL or AOSP /             Date & Vintage Status   Source Label
                      Document Path             (vs. 1 Nov 2026)
                      sion.java
                      AOSP                      Commit date not         [primary: code]
                      platform/prebuilts/fullsd found (Older than 1
                      k/sources (main):         Nov 2026)
                      android-31/android/serv
                      ice/dataloader/DataLoa
                      derService.java
                      AOSP                      Commit date not         [primary: code]
                      platform/frameworks/ba found (Older than 1
                      se (master):              Nov 2026)
                      services/core/java/com/
                      android/server/{am/Acti
                      vityManagerService,am
                      /BroadcastSkipPolicy,o
                      m/OverlayManagerServ
                      ice}.java
                      AOSP                      Commit date not         [primary: code]
                      platform/frameworks/ba found (Older than 1
                      se (master):              Nov 2026)
                      services/art-profile &
                      am/ActivityManagerSer
                      vice.java
                      AOSP platform/cts         Commit date not         [primary: code]
                      (4981550e, 4b7e9de7): found (Older than 1
                      [span_146](start_span)[ Nov 2026)
                      span_146](end_span)P
                      ackageInstaller
                      permission & API CTS
                      diffs
                      https://www.forasoft.co Date not in page text     [secondary: article]
                      m/blog/article/distribute (Covers milestones
                      -android-app-without-g up to 1 Dec 2026)
                      oogle-play
                      https://www.androident Date not in page text      [secondary: forum]
                      erprise.community/.../cl (2026–2027 rollout
                      arification-on-android-d forum)
                      eveloper-verification-ex
                      emption...-3221
                      https://gist.github.com/a Date not in page text   [secondary: forum]
                      gnostic-apollo/b8d8daa (2026 developer
                      24cbdd216687a6bef53 verification Q&A)
                      d417a6?permalink_co
                      mment_id=5859627
4. List of Assumptions
  1.​ Unprivileged User-Space Execution ([inference: yours]): The thin Shell app runs as a
      standard user-installed Android application without root privileges, Enterprise Mobility
      Management (EMM) / Device Owner enrollment, or OEM system-image
      signature|privileged permissions (INSTALL_PACKAGES), relying on user-granted
      REQUEST_INSTALL_PACKAGES for PackageInstaller sessions.
  2.​ Process and Code Separation Between Shell and Engine Apps ([inference: yours]):
      The Shell app and the separate Engine apps (emulator, game-recompile runner,
      Windows-compatibility app, and CI-published GPL-3.0-or-later fork) ship as distinct APKs
      running in separate OS processes and communicating over standard Android IPC (Intent,
      ContentProvider, or IBinder), with zero GPLv3 source or library code statically or
      dynamically linked into the Shell APK.
  3.​ Network-Only Software Distribution Without Physical Device Transfers ([inference:
      yours]): Neither the project nor its contributors sell, lease, or transfer physical Android
      handhelds or consumer hardware (User Products) preloaded with the patched GPLv3
      APK; binaries are distributed solely as gratis downloads over GitHub Releases (and
      fetched by the Shell).
  4.​ Independent Key Custody for Unmodified Third-Party Engines ([inference: yours]):
      At least some of the separate engine apps are built and signed by external upstream
      maintainers whose private keystores the Shell project does not possess, whereas the
      patched GPL-3.0-or-later fork and the Shell itself are signed with keystores controlled by
      the hobby project.
  5.​ Valid Inbound GPL-3.0-or-later Licensing ([inference: yours]): The upstream Android
      app being patched is validly licensed by its copyright holders under GPL-3.0-or-later
      ("version 3 of the License, or (at your option) any later version") without conflicting
      GPL-2.0-only locks on modules linked against Apache-2.0 libraries, and does not
      currently depend on any CC BY-NC-ND 4.0 code to build its baseline functionality.

Works cited

1. Define a custom app permission | Privacy - Android Developers,
https://developer.android.com/guide/topics/permissions/defining 2. Android permission security:
Audit and remediation guide,
https://developer.android.com/agents/skills/security/android-permissions-security/skill 3.
SigningInfo | API reference - Android Developers,
https://developer.android.com/reference/android/content/pm/SigningInfo 4. APK signature
scheme v3.1 | Security - Android Open Source Project,
https://source.android.com/docs/security/features/apksigning/v3-1 5. APK signature scheme v3 |
Security - Android Open Source Project,
https://source.android.com/docs/security/features/apksigning/v3 6. The GNU General Public
License v3.0 - Free Software Foundation, https://www.gnu.org/licenses/gpl-3.0.html 7. version 3
of the GNU General Public License (GPL), https://www.gnu.org/licenses/gpl-3.0.txt 8. Frequently
Asked Questions about the GNU Licenses, https://www.gnu.org/licenses/gpl-faq.html 9. | App
architecture - Android Developers,
https://developer.android.com/guide/topics/manifest/manifest-element 10. Broadcasts overview |
Background work - Android Developers,
https://developer.android.com/develop/background-work/background-tasks/broadcasts 11.
Behavior changes: all apps - Android Developers,
https://developer.android.com/about/versions/16/behavior-changes-all 12.
core/java/android/content/pm/SigningDetails.java - Google Git,
https://android.googlesource.com/platform/frameworks/base/+/e2810a1129b60/core/java/androi
d/content/pm/SigningDetails.java 13.
services/core/java/com/android/server/pm/PackageSessionVerifier,
https://android.googlesource.com/platform/frameworks/base/+/android16-release/services/core/j
ava/com/android/server/pm/PackageSessionVerifier.java 14.
services/core/java/com/android/server/pm/InstallPackageHelper.java,
https://android.googlesource.com/platform/frameworks/base/+/3a04799f68de/services/core/java
/com/android/server/pm/InstallPackageHelper.java 15.
core/java/android/content/pm/PackageInstaller.java - Google Git,
https://android.googlesource.com/platform/frameworks/base/+/master/core/java/android/content/
pm/PackageInstaller.java 16. android/service/dataloader/DataLoaderService.java - Google Git,
https://android.googlesource.com/platform/prebuilts/fullsdk/sources/android-31/+/refs/heads/mai
n/android/service/dataloader/DataLoaderService.java 17.
Attribution-NonCommercial-NoDerivatives 4.0 International,
https://creativecommons.org/licenses/by-nc-nd/4.0/legalcode.en 18. Considerations for licensors
and licensees - Creative Commons,
https://creativecommons.org/share-your-work/licensing-considerations/version4/ 19. Declare
package visibility needs | App architecture,
https://developer.android.com/training/package-visibility/declaring 20. Android 16 features and
changes list - Android Developers, https://developer.android.com/about/versions/16/summary
21. Behavior changes: Apps targeting Android 16 or higher,
https://developer.android.com/about/versions/16/behavior-changes-16 22. android:exported |
Security - Android Developers,
https://developer.android.com/privacy-and-security/risks/android-exported 23. Behavior
changes: Apps targeting Android 14 or higher,
https://developer.android.com/about/versions/14/behavior-changes-14 24.
services/core/java/com/android/server/am/ActivityManagerService.java,
https://android.googlesource.com/platform/frameworks/base/+/refs/heads/master/services/core/j
ava/com/android/server/am/ActivityManagerService.java 25. Diff - platform/frameworks/base -
Git at Google,
https://android.googlesource.com/platform/frameworks/base/+/2c8ee7eb6b62ca778fea85794f3
6653fb823fe62%5E1..2c8ee7eb6b62ca778fea85794f36653fb823fe62/ 26. Implicit broadcast
exceptions | Background work - Android Developers,
https://developer.android.com/develop/background-work/background-tasks/broadcasts/broadca
st-exceptions 27. Background Execution Limits - Android Developers,
https://developer.android.com/about/versions/oreo/background 28. Android 15 features and
changes list - Android Developers, https://developer.android.com/about/versions/15/summary
29. services/art-profile - platform/frameworks/base - Git at Google,
https://android.googlesource.com/platform/frameworks/base/+/master/services/art-profile 30.
Know which packages are visible automatically | App architecture,
https://developer.android.com/training/package-visibility/automatic 31. Compatibility framework
changes (Android 15),
https://developer.android.com/about/versions/15/reference/compat-framework-changes 32.
ProviderInfo | API reference - Android Developers,
https://developer.android.com/reference/android/content/pm/ProviderInfo 33. Improve your app's
security - Android Developers,
https://developer.android.com/privacy-and-security/security-best-practices 34. LauncherActivity |
API reference - Android Developers,
https://developer.android.com/reference/android/app/LauncherActivity 35. Intents and intent
filters | App architecture - Android Developers,
https://developer.android.com/guide/components/intents-filters 36. Bound services overview |
Background work - Android Developers,
https://developer.android.com/develop/background-work/services/bound-services 37. Insecure
broadcast receivers | Security - Android Developers,
https://developer.android.com/privacy-and-security/risks/insecure-broadcast-receiver 38.
services/core/java/com/android/server/am - platform/frameworks/base,
https://android.googlesource.com/platform/frameworks/base/+/master/services/core/java/com/a
ndroid/server/am 39. services/core/java/com/android/server/om/OverlayManagerService,
https://android.googlesource.com/platform/frameworks/base/+/master/services/core/java/com/a
ndroid/server/om/OverlayManagerService.java 40. apksigner | Android Studio,
https://developer.android.com/tools/apksigner 41.
services/core/java/com/android/server/pm/ReconcilePackageUtils.java,
https://android.googlesource.com/platform/frameworks/base/+/12f5992e4df6/services/core/java/
com/android/server/pm/ReconcilePackageUtils.java 42.
services/core/java/com/android/server/pm/PackageInstallerSession,
https://android.googlesource.com/platform/frameworks/base/+/master/services/core/java/com/a
ndroid/server/pm/PackageInstallerSession.java 43. services/core/java/com/android/server/pm ...
- Google Git,
https://android.googlesource.com/platform/frameworks/base/+/master/services/core/java/com/a
ndroid/server/pm/PackageManagerServiceUtils.java 44. APK signature scheme v2 | Security -
Android Open Source Project, https://source.android.com/docs/security/features/apksigning/v2
45. App signing | Security - Android Open Source Project,
https://source.android.com/docs/security/features/apksigning 46. APK signature scheme v3.2 |
Security - Android Open Source Project,
https://source.android.com/docs/security/features/apksigning/v3-2 47. Features and APIs
Overview - Android Developers, https://developer.android.com/about/versions/14/features 48.
Manifest.permission | API reference - Android Developers,
https://developer.android.com/reference/android/Manifest.permission 49. Diff - platform/cts - Git
at Google - Android GoogleSource,
https://android.googlesource.com/platform/cts/+/4b7e9de7f8693b3585e03f24cb91549fd29c7a3
e%5E2..4b7e9de7f8693b3585e03f24cb91549fd29c7a3e/ 50. Features and APIs Overview |
Android Developers, https://developer.android.com/about/versions/12/features 51. Diff -
platform/cts - Google Git,
https://android.googlesource.com/platform/cts/+/4981550eff5d628f2c0ef928f3442546f26f6736%
5E2..4981550eff5d628f2c0ef928f3442546f26f6736/ 52. Android App Distribution Without
Google Play: 2026 Guide - Fora Soft,
https://www.forasoft.com/blog/article/distribute-android-app-without-google-play 53.
android-34/com/android/server/pm/VerifyingSession.java - Google Git,
https://android.googlesource.com/platform/prebuilts/fullsdk/sources/+/88c7ff1cd72d6305ec59f97
aadc2198cc2dc3592/android-34/com/android/server/pm/VerifyingSession.java 54. On-device
protections | Play Protect - Google for Developers,
https://developers.google.com/android/play-protect/client-protections 55. Cloud-based
protections | Play Protect - Google for Developers,
https://developers.google.com/android/play-protect/cloud-based-protections 56. Malware | Play
Protect - Google for Developers,
https://developers.google.com/android/play-protect/phacategories 57. Google Play Protect
Warning Strings for Malware and MUwS,
https://developers.google.com/android/play-protect/warning-strings 58. Android developer
verification, https://developer.android.com/developer-verification 59. Clarification on Android
Developer Verification Exemption for ADB,
https://www.androidenterprise.community/android-enterprise-general-discussions-3/clarification-
on-android-developer-verification-exemption-for-adb-provisioned-device-owner-devices-and-self
-updates-via-packageinstaller-3221 60. android-developer-verification-discourse.md -
Github-Gist,
https://gist.github.com/agnostic-apollo/b8d8daa24cbdd216687a6bef53d417a6?permalink_com
ment_id=5859627 61. APK signature scheme v4 | Security - Android Open Source Project,
https://source.android.com/docs/security/features/apksigning/v4 62. Google Nest Hello round 2
of N - Software Freedom Conservancy,
https://sfconservancy.org/usethesource/candidate/google-nest-hello-round-2-of-n/ 63. Use The
Source - Software Freedom Conservancy, https://sfconservancy.org/usethesource/ 64. Various
Licenses and Comments about Them - GNU Project,
https://www.gnu.org/licenses/license-list.html 65. MPL 2.0 FAQ - Mozilla,
https://www.mozilla.org/en-US/MPL/2.0/FAQ/ 66. Dealing with Incomplete Copyleft Source That
Doesn't Correspond,
https://sfconservancy.org/blog/2026/may/17/incomplete-corresponding-source-code-copyleft-ag
pl/ 67. Copyleft and the GNU General Public License: A Comprehensive,
https://copyleft.org/guide/ 68. A Quick Guide to GPLv3 - GNU Project - Free Software
Foundation, https://www.gnu.org/licenses/quick-guide-gplv3.html 69. GitHub & other
LLM-gen-AI Companies Urge You to Misdirect,
https://sfconservancy.org/blog/2026/jul/03/github-gen-ai-california-22757-ok-for-foss-license/ 70.
Give Up GitHub - Software Freedom Conservancy, https://sfconservancy.org/GiveUpGitHub/ 71.
Licenses - GNU Project - Free Software Foundation, https://www.gnu.org/licenses/licenses.html
72. How to Use GNU Licenses for Your Own Software,
https://www.gnu.org/licenses/gpl-howto.html 73. GNU Lesser General Public License v3.0 - Free
Software Foundation, https://www.gnu.org/licenses/lgpl-3.0.html 74. GNU Lesser General Public
License, version 2.1, https://www.gnu.org/licenses/old-licenses/lgpl-2.1.html 75. Apache
License, Version 2.0, https://www.apache.org/licenses/LICENSE-2.0 76. The MIT License -
Open Source Initiative, https://opensource.org/license/mit 77. Mozilla Public License 2.0:
Changes from MPL 1.1, https://www.mozilla.org/en-US/MPL/2.0/differences/ 78. MPL-in-GPL
Developer Guidelines - Mozilla, https://www.mozilla.org/en-US/MPL/2.0/combining-mpl-and-gpl/
79. Frequently Asked Questions - Creative Commons, https://creativecommons.org/faq/ 80.
Deed - Attribution-NonCommercial-NoDerivatives 4.0 International,
https://creativecommons.org/licenses/by-nc-nd/4.0/deed.en 81. Plaintext versions of Creative
Commons 4.0 licenses,
https://creativecommons.org/2014/01/07/plaintext-versions-of-creative-commons-4-0-licenses/

```
