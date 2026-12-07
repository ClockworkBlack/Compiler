# research/adreno-830, link 19: Dolphin's practical notes, the kit fixes and Android's game category

> **Slice:** `research-adreno-830-link19-01` · **Prefix:** `UP` · **Sections:** 8 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 1 of 1 data lines (as staged: 7 of 7) (marked `src` or `repo`)

Most of these sections are kit corrections, advice and open questions the chain already carries (links 19, 7 and 18). New: Dolphin's colour work-around entered its master as development build 2609-57 on 4 Oct 2026, counted here in the pinned Dolphin tree, so a development build at or past that number has it; one Odin 3 Portal reading of Dolphin's speed (Sonic Colors about 29 fps at 100 %, a 30 fps game); and four details of Android 16's Game Mode code that the chain lacks: how downscale works, Google's power claim for it, the GAME power mode a game-category app gets in front, and the fallback by which an app without `appCategory` can still get the category. Each Android line was read in the platform note's fact-check, which quotes the source lines with the branch and commit.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 10.3 Dolphin and NFL Street | [adreno-830/README](../../research/adreno-830/README.md), section 10.3 | nothing new: corrections to the kit's Dolphin files, each held (GPU Driver path and scope S19.3, EFB access left on C19.2, per-game path and custom textures S19.8, the colour fix D19.2, Reborn 3.0 on Android O19.4) | S19.3, C19.2, S19.8, D19.2, O19.4 |
| What the Fold 7 can use | [adreno-830/notes/emulator-ecosystem](../../research/adreno-830/notes/emulator-ecosystem.md), "What the Fold 7 can use" | UPD1, UPD2; the rest is advice resting on held lines (Dolphin 2609b S19.1, Vulkan and the GPU Driver item S19.3, `nodxr` S15.9, `flushall` C12.7, the 60 limiter D17.26, Ship of Harkinian's black screen D19.44, the linker crash L10.5) | S19.1, S19.3, S15.9, C12.7, D17.26, D19.44, L10.5 |
| Contradictions with the repository | [adreno-830/notes/emulator-ecosystem](../../research/adreno-830/notes/emulator-ecosystem.md), "Contradictions with the repository" | nothing new: the kit's menu paths, EFB note and Reborn 3.0 line are held (S19.3, C19.2, S19.8, O19.4); the GameHub repository's move is in D12.48; ATN's "stock driver" claim was answered by the note's fact-check (GameNative's default on an 83x is Wrapper with V30, D17.1) | S19.3, C19.2, S19.8, O19.4, D12.48, D17.1 |
| Open questions | [adreno-830/notes/emulator-ecosystem](../../research/adreno-830/notes/emulator-ecosystem.md), "Open questions" | nothing new: questions held as O19.1 to O19.4 and O12.6; the rest (Dolphin PR #14819, Monster Hunter Tri on the Odin 3 Portal, Dolphin's next release) are outside the owner's game | O19.1, O19.2, O19.3, O19.4, O12.6 |
| Cited Findings | [adreno-830/notes/platform-vendor-features](../../research/adreno-830/notes/platform-vendor-features.md), "Q5b. The Game Mode API and adb shell cmd game", under Cited Findings | UPD3, UPD4, UPD5, UPD6, UPD7; the help text, category check, fps override and 60 Hz default are D7.27, D7.28 and D18.29; the manifests D18.29, D19.56 and QYD9; the Galaxy A54 and FrameGuard reports D10.36 | D7.27, D7.28, D18.29, D19.56, D10.36 |
| Inferences | [adreno-830/notes/platform-vendor-features](../../research/adreno-830/notes/platform-vendor-features.md), "Q5b. The Game Mode API and adb shell cmd game", under Inferences | UPL1; the fps override and downscale readings are D7.28's and L7.26's | D7.28, L7.26 |
| What the Fold 7 can use | [adreno-830/notes/platform-vendor-features](../../research/adreno-830/notes/platform-vendor-features.md), "What the Fold 7 can use" | nothing new: advice and adb reads held as D19.23, O11.5, S19.10, D18.28, S5.3 and O11.4; Dolphin's missing pre-rotation is L19.7 | D19.23, O11.5, S19.10, D18.28, S5.3, O11.4, L19.7 |
| Dead ends | [adreno-830/notes/platform-vendor-features](../../research/adreno-830/notes/platform-vendor-features.md), "Dead ends" | nothing new: method only (blocked hosts, mirrors used); no AFME interface is D11.44's | D11.44 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| UPD7 | In Android 16 `android:isGame` only sets the deprecated `FLAG_IS_GAME`; the category comes from `appCategory`, and when that is undefined from `FallbackCategoryProvider.getFallbackCategory`, then the installer's category override (PackageInfoUtils lines 413–414 and 513–514); AOSP's fallback list names only `com.android.printspooler`. | [doc] | repo | [adreno-830/notes/platform-vendor-features](../../research/adreno-830/notes/platform-vendor-features.md), "Q5b. The Game Mode API and adb shell cmd game", under Cited Findings | link 19; adds to D19.56 and D18.29: Dolphin can still be a game if a store or Samsung's own list gives it the category; read in the platform fact-check (pv-46 to pv-48 and its further finding 4) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

None.
