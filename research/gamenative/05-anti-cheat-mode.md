# 05. The new anti-cheat mode ("Enable Anti-Cheat")

> *Corrected 3 Dec 2026:* 8 statements below were overturned by later work; each is marked where it stands.

Merged into GameNative on 1 December 2026 (#2548) and part of the 1.4.2 prerelease; not in 1.4.1 and not in our F7 build on `c1dc119` **[doc]**. Read in source at `645da3f`. Labels as in the [README](README.md#how-sure-is-this).

## The answer first

- **What it is:** a per-game switch that lets Steam games whose developers allowed Easy Anti-Cheat or BattlEye under Proton (the Steam Deck route) start with their anti-cheat, using Valve's own Proton anti-cheat runtimes **[doc]**.
- **What it costs:** the game's 64-bit programs run as **x86-64 Wine under FEX**, not as ARM64EC Wine, and the launch turns **esync, fsync and ntsync all off** **[doc]**. On another phone turning ntsync off alone cost 62% (main [README](../../README.md#corrections-log), corrections log) **[other]**. Expect a much slower game than the same game without the switch **[inferred]**. *Corrected 3 Dec 2026 (section 3; chain D17.24, D16.46, D13.50):* ntsync off holds only for builds from before #2555, such as `645da3f`, where the tag pointed on 2 Dec, and GameNative's test APKs of 1–2 Dec (its Android CI, linked on its Discord); no release APK was built from them. The prerelease's only APKs (3 Dec) come from `f674209`: there the switch turns esync and fsync off but keeps Wine's userspace ntsync on **[doc]**, so the 62% measured for ntsync off does not apply **[inferred]**. The game's programs still run as x86-64 Wine under FEX, so expect it slower than without the switch, by an amount nobody has measured **[inferred]**.
- **The risk:** GameNative's own warning says the account could be banned, because the game does not officially support this device, and that GameNative takes no responsibility **[doc]**.
- **On the Fold 7:** it can be switched on (Steam game, bionic container, ARM64EC Wine) once 1.4.2 is installed. It has been tried by its author on one AYN Odin 3, with no game named (the FPS notes, [gtav-gamenative-state.md](../fps/notes/gtav-gamenative-state.md), claim 05) **[doc]**. **Do not use it on a Steam account you care about** until others report results for a game you own **[inferred]**. It does not make GTA Online work (section 4).

## 1. How it works

From `LinuxFexHybrid.java`, `AnticheatGate.kt` and `HybridAcRuntimesDependency.kt` **[doc]**:

1. The container starts normally with its ARM64EC Proton.
2. When Wine creates a process whose program is in the game's folder (or is named in the list), it starts that process as an **x86-64 glibc Wine process under FEX's Linux mode**, as a client of the same wineserver and the same Windows prefix (`WINE_HYBRID_X64_EXES`, `WINE_HYBRID_X64_LOADER`). System programs such as `explorer.exe`, `services.exe` and `steam.exe` stay ARM64EC.
3. The x86-64 side comes from one download, `x64-guest-runtime-20261201`: FEX and FEXServer built for Android's libc, an x86-64 root file system and a Vulkan bridge. The matching x86-64 Wine is the one built from the same commit as the container's Proton. The FPS notes put the download at about 65 MB **[doc]**. *Corrected 3 Dec 2026 (chain D13.51, D13.49; `HybridX64FilesDependency.kt` and `LinuxFexHybrid.java` at `645da3f` and `f674209`):* it is two downloads, each fetched once: `x64-guest-runtime-20261201.tzst` (FEX, an x86-64 root file system, the Vulkan bridge and x86-64 DLLs, checked against a pinned hash) and `x64-guest-wine-<commit>.tzst`, the x86-64 Wine for the container's Proton build. At `f674209`, `proton-11.0-3-arm64ec-1` is paired with a later x86-64 Wine commit, not its own. Their sizes were not read, so which of them the 65 MB covers is unknown **[doc]**.
4. The x86-64 processes have no GPU driver of their own: a small x86-64 `libvulkan.so.1` passes every Vulkan call to the host side, which opens the app's own Vulkan loader and wrapper. So the game draws through the same driver (Turnip Gen8 V30 by default) as any other container **[doc]**.
5. Valve's **Proton EasyAntiCheat Runtime** (Steam app 1826330) and **Proton BattlEye Runtime** (Steam app 1161040) are downloaded from Steam into the app; a launch stops if they cannot be fetched **[doc]**.
6. For the launch, `WINEESYNC=0`, `WINEFSYNC=0` and `PROTON_NO_NTSYNC=1` are set **[doc]**. *Corrected 3 Dec 2026 (section 3; chain D17.24):* that is the code at `645da3f`. At `f674209`, the commit the prerelease's APK was built from, the launch gets `WINEESYNC=0`, `WINEFSYNC=0` and `PROTON_NO_KERNEL_NTSYNC=1` instead: ntsync stays on in its userspace form, which the x86-64 processes join, and only a kernel `/dev/ntsync` goes unused (`LinuxFexHybrid.java`) **[doc]**.

## 2. What it needs

| Need | Why |
|---|---|
| A Steam game | The switch is offered for Steam games only |
| Container Variant **Bionic** and an **ARM64EC** Wine | The switch is hidden otherwise |
| **Proton 11.0-3 or newer** | Its `ntdll` must be able to route processes; with an older Wine the app says "This Wine version cannot run games with anti-cheat. Choose Proton 11.0-3 or newer". *Corrected 3 Dec 2026 (`strings.xml` at `f674209`, line 981; #2561):* the APK says "This Wine version cannot run games with Anti-Cheat. Choose Proton 11.0-3 or newer in the container settings." |
| Signed in to Steam | To download the two runtimes |
| **Launch Steam Client** on | Switching the mode on turns it on, with the real Steam client rather than GameNative's bionic Steam |

Where: the game's menu › **Edit container** › General › **Enable anti-cheat** ("Enables anti-cheat for games that have opted in to Proton (Steam Deck) support"). The first launch asks once per game: **I understand the risk and accept it**, or **Play without anti-cheat** ("Online play will probably not work then"). A known config can offer the mode; if the container cannot use it, the game starts without it and without the question **[doc]**. *Corrected 3 Dec 2026 (GameNative's `strings.xml` at `f674209`, lines 979–989; #2561, commit `764a26b`):* those are the words at `645da3f`. The APK, built from `f674209`, writes Anti-Cheat with capitals: Edit container › General › **Enable Anti-Cheat** ("Enables Anti-Cheat for games that have opted in to Proton (Steam Deck) support"); the first launch asks **This Game Uses Anti-Cheat**, with **I understand the risk and accept it** or **Play without Anti-Cheat** ("Online play will probably not work then") **[doc]**.

## 3. What is about to change

An unmerged branch of 2 December, `hybrid-in-process-sync`, keeps in-process sync on "when the x86-64 Wine can join the server's region" and adds a test that a container's own `PROTON_NO_NTSYNC` stays set **[doc]**. That would remove part of the cost in section 1, step 6. Until it is in a build, assume the slower path **[inferred]**. *Corrected 3 Dec 2026 (chain O16.2):* it was merged on 3 Dec as #2555 (with #2558), the prerelease tag moved to `f674209`, which holds it, and the prerelease's APKs, the standard one and a Quest build, were built from that commit (*corrected again 3 Dec 2026*, chain D16.46: this said "the prerelease's only APK"). So in the APK the x86-64 mode keeps in-process sync on and uses userspace ntsync **[doc]**; what that saves is unmeasured. Only builds from before #2555, such as `645da3f`, where the tag pointed on 2 Dec, have the slower path.

## 4. What it does not do

- **Kernel-level anti-cheat** stays impossible: there is no Windows kernel in this stack (a 16 November guide) **[report]**. Only games whose developers enabled the Proton versions of EAC or BattlEye can use the mode **[doc]**.
- **GTA Online:** Rockstar's BattlEye does not allow Proton; GTA Online stopped working on the Steam Deck when BattlEye arrived ([report 01](../01-windows-pc-games-on-galaxy-z-fold-7.md), sources) **[report]**. Story mode keeps using `-nobattleye`.
- **A second use for GTA V Enhanced.** Running the game's own program as x86-64 Wine is the FEX wiki's "fully emulating Wine" workaround for Enhanced's ARM64EC problem. The FPS research lists it as route D, to try only if VKD3D 3.1 in a normal container crashes inside Direct3D 12 before the first frame ([gap-gtav-enhanced.md](../fps/notes/gap-gtav-enhanced.md)). The owner's probe has since shown Direct3D 12 working in a normal container **[F7]**, so route D stays a fallback.

## 5. If you try it

1. Pick a game that runs with anti-cheat on the Steam Deck, on an account you can afford to lose access to **[inferred]**.
2. Make a new container for it with **proton-11.0-3-arm64ec-1** (General › Wine Version), switch on **Enable anti-cheat**, keep everything else at its defaults. *Corrected 3 Dec 2026 (section 2):* in the APK the switch reads **Enable Anti-Cheat**.
3. Start from a cool phone, Performance HUD on with Limiting factor, and expect the CPU to be the limit **[inferred]**.
4. Keep the GameNative log (Settings › Debug) and the HUD readings; a Claude session can compare them with the same game without the switch.
