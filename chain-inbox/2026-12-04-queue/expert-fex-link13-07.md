# expert/fex, link 13: FEX's code caches (disk cache and AOT cache), lookup costs, profiling and accuracy-for-speed options

> **Slice:** `expert-fex-link13-07` · **Prefix:** `WA` · **Sections:** 19 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 0 data lines (as staged: 20 of 29)

FEX has two persistent caches that are easily confused, and these sections separate them at the pin `efe2bb7`: the **disk cache** (`DiskCache`, `FEX_DISKCACHE`, off by default; per block, keyed on every code-generation option; it came in FEX-2609) and the **AOT code cache** (`EnableCodeCachingWIP`, work in progress; built offline from code maps, checked only against the FEX commit, never against the configuration). The finding that matters most for the Fold 7 refines D13.53 and L13.15: the code-map capture GameNative 1.4.1 forces on by default (`FEX_ENABLECODECACHINGWIP=1`) also makes FEX start every process with the maximal 128 MiB code buffer instead of 16 MiB (`ContextImpl::InitCore()`, present in FEX-2611.1), so "more recording" has a known memory side, not only an unmeasured cost. The disk cache's format version moves at nearly every FEX step (19 at FEX-2609, 30 at FEX-2610, 42 at FEX-2611, 43 at FEX-2611.1, 52 at the pin), and a bump deletes the old cache at first start.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 1. The model in one screen | [expert/fex/07](../../expert/fex/07-code-cache-and-performance.md), section 1 | WAD1, WAD2 | — |
| 2. Map | [expert/fex/07](../../expert/fex/07-code-cache-and-performance.md), section 2 | nothing new: a file map | — |
| 3. The compile path and where the caches sit | [expert/fex/07](../../expert/fex/07-code-cache-and-performance.md), section 3 | WAD3 | — |
| 4.1 Buckets: what invalidates everything at once | [expert/fex/07](../../expert/fex/07-code-cache-and-performance.md), section 4.1 | WAD4, WAD5, WAD6 | — |
| 4.2 Keys: what identifies one block | [expert/fex/07](../../expert/fex/07-code-cache-and-performance.md), section 4.2 | WAD7 | — |
| 4.3 Hits: relocation and patching | [expert/fex/07](../../expert/fex/07-code-cache-and-performance.md), section 4.3 | WAD8 | — |
| 4.4 Stores: what is not cached | [expert/fex/07](../../expert/fex/07-code-cache-and-performance.md), section 4.4 | WAD9 | — |
| 4.5 Memory, mapping and Wine | [expert/fex/07](../../expert/fex/07-code-cache-and-performance.md), section 4.5 | WAD10 | — |
| 5. The AOT code cache and code maps | [expert/fex/07](../../expert/fex/07-code-cache-and-performance.md), section 5 | WAD11, WAD12, WAD13, WAD14 | D13.53, D17.28, D17.32, O17.5 |
| 6. Lookup, linking and indirect branches | [expert/fex/07](../../expert/fex/07-code-cache-and-performance.md), section 6 | nothing new: staged in slice `expert-fex-link13-04` (VXD17, VXD18, VXD19, VXD20) | — |
| 7. Other costs the code makes visible | [expert/fex/07](../../expert/fex/07-code-cache-and-performance.md), section 7 | WAD15 | — |
| 8. Profiling facilities | [expert/fex/07](../../expert/fex/07-code-cache-and-performance.md), section 8 | WAD16, WAD17 | — |
| 9. Options that trade accuracy for speed | [expert/fex/07](../../expert/fex/07-code-cache-and-performance.md), section 9 | WAD18 | C7.3, D17.21 |
| 10. Judging a code-generation change | [expert/fex/07](../../expert/fex/07-code-cache-and-performance.md), section 10 | WAD19, WAD20 | — |
| 11. What is specific to the phone's CPU family | [expert/fex/07](../../expert/fex/07-code-cache-and-performance.md), section 11 | WAD21, WAD22 | D13.12 |
| Invariants | [expert/fex/07](../../expert/fex/07-code-cache-and-performance.md), "Invariants" | WAD23 | — |
| Pitfalls | [expert/fex/07](../../expert/fex/07-code-cache-and-performance.md), "Pitfalls" | WAD24, WAD25, WAD26 | — |
| How to change it | [expert/fex/07](../../expert/fex/07-code-cache-and-performance.md), "How to change it" | WAD27 | D17.32, O17.5 |
| How to check | [expert/fex/07](../../expert/fex/07-code-cache-and-performance.md), "How to check" | WAD28, WAD29 | — |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

None.
