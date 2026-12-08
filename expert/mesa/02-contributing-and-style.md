# Contributing to Mesa: style, commit messages, review and merging, for Turnip, ir3, NIR and the Vulkan runtime

> **Project:** Mesa · **Pin:** `d6cc2dc2e495` (3 Dec 2026) · **AI rules:** [short form](../00-ai-rules.md#mesa)
> **Read this when:** you are writing or reviewing a change for `src/freedreno/`, `src/compiler/nir/` or `src/vulkan/`; you are preparing a commit the owner may submit; you need the right subject prefix, trailer, or evidence for a performance or game-specific change; you want to know who reviews an area.
> **Read first:** [00-ai-rules](../00-ai-rules.md#mesa) (what an AI may do in Mesa), [01](01-tree-build-ci.md) (CI and stable branches).
> **Covers:** `docs/submittingpatches.rst`, `docs/codingstyle.rst`, `docs/bugs.rst`, `AGENTS.md`, `CODEOWNERS`, `.editorconfig` and the per-directory copies, `src/.clang-format` and the per-directory copies, `.clang-format-include`, `.gitlab/` templates, `.mr-label-maker.yml`, `src/freedreno/vulkan/meson.build`, and `git log` since 1 Jan 2026 for `src/freedreno/vulkan`, `src/freedreno/ir3`, `src/compiler/nir`, `src/vulkan/runtime` (2,301 commits).

## 1. The model in one screen

1. **A change is a GitLab merge request (MR)** on gitlab.freedesktop.org. No patches by e-mail (`docs/submittingpatches.rst`, "Submitting Commits").
2. **Every commit builds and works on its own**, has a `prefix: Summary` subject, a body that says why, and the trailers in section 5. No fixup commits in the pushed series.
3. **Review happens on the MR.** For NIR (80%) and the Vulkan runtime (73%) most commits carry `Reviewed-by:` or `Acked-by:`; for Turnip and ir3 about one in eight does, so driver-internal review is presumably recorded in GitLab, not in the log `[inferred]` (section 7).
4. **The author merges** by assigning the MR to `@marge-bot` once it is reviewed, which needs `Developer` access. Marge rebases, appends `Part-of:`, runs the merge pipeline and pushes. The merge buttons are not used.
5. **Stable fixes** carry `Fixes: <sha> ("subject")` or `Backport-to: YY.N` ([01](01-tree-build-ci.md#9-releases-and-stable-branches)).
6. **For an AI-assisted commit**: `Assisted-by: LLM` or `Generated-by: LLM`, no model name, no `Co-authored-by`; the commit message, code comments and MR text must end up in the human's own words; the AI never opens the MR or comments ([00](../00-ai-rules.md#mesa), and section 10 here).

Formatting: 3-space indent, no tabs, braces on the statement line, return type on its own line before the function name. Turnip allows 120 columns; ir3 80; the rest of Mesa about 78. clang-format files exist for `src/freedreno/`, `src/freedreno/vulkan/` and `src/compiler/nir/`, but **none of the three is in `.clang-format-include`**, and at the pin no CI job runs clang-format at all (the job was deleted before January 2025, `6d76c4f4762`): match the neighbouring code.

## 2. Map

| File | What it settles | Start at |
|---|---|---|
| `docs/submittingpatches.rst` | Commit format, trailers, testing, MR practice, review, merging, stable nomination, the AI section | "Commit formatting", "Merging merge requests" |
| `docs/codingstyle.rst` | Mesa-wide formatting and naming | "Basic formatting guidelines" |
| `AGENTS.md` (`CLAUDE.md` is a link to it) | The AI trailers and the no-AI directories | [00](../00-ai-rules.md#mesa) |
| `CODEOWNERS` | Who wants to be asked, per path; "only the last one applies" | section 8 |
| `.editorconfig`, `src/freedreno/.editorconfig`, `src/freedreno/vulkan/.editorconfig`, `src/freedreno/ir3/.editorconfig` | Indent, tab width, line length per directory | section 3 |
| `src/.clang-format`, `src/freedreno/.clang-format`, `src/freedreno/vulkan/.clang-format`, `src/compiler/nir/.clang-format` | clang-format settings | section 3 |
| `.clang-format-include` | The directories whose formatting CI enforces | section 3 |
| `.gitlab/merge_request_templates/Default.md` | The MR description template: pre-filled with the first commit's message | section 9 |
| `.gitlab/issue_templates/Bug Report.md`, `docs/bugs.rst` | Bug reports | section 11 |
| `.mr-label-maker.yml` | Labels a bot adds from paths and title prefixes (`turnip`, `freedreno`, `ir3`, `NIR`) | |
| `.git-blame-ignore-revs` | Mass-reformat commits for `git blame` to skip | `git config blame.ignoreRevsFile .git-blame-ignore-revs` |

## 3. Formatting, as configured

**Mesa-wide** (`docs/codingstyle.rst`): 3-space indentation, no tabs; lines of 78 characters or fewer; opening braces on the same line as `if`/`for`/`while`; spaces around operators; the return type and qualifiers on one line and the function name on the next, so that `grep ^function_name dir/*` finds definitions, with the function's opening brace on its own line; `/* */` comments, Doxygen-style function comments; constants, macros and enum names `ALL_UPPERCASE`; `bool`/`true`/`false`; global variables "almost never used because Mesa should be thread-safe". When the guide is silent: "try following the format of existing, neighboring code".

**Per directory:**

| Directory | `.editorconfig` | `.clang-format` (inherits `src/.clang-format`) |
|---|---|---|
| root (`.editorconfig`) | C, C++, GLSL, CL: spaces, indent 3, `max_line_length = 78`; Python 4; Meson files 2; YAML 2; `.rst` 3 | `.clang-format` at the root is empty |
| `src/` | | `IndentWidth: 3`, `ColumnLimit: 0`, `AlwaysBreakAfterReturnType: TopLevelDefinitions`, braces after functions only, `PointerAlignment: Right`, a long `ForEachMacros` list. Ends with **`DisableFormat: true`**: a directory must re-enable formatting itself |
| `src/freedreno/` | `*.{c,h}`: indent 3, `tab_width = 3`, 78 columns | `DisableFormat: false`, `ColumnLimit: 80`, `AlignConsecutiveBitFields`, `BreakStringLiterals: false` |
| `src/freedreno/vulkan/` | C and C++: indent 3, `tab_width = 8`, **120 columns** | `ColumnLimit: 120` (`4897b6d6064`), `BinPackParameters: false`, `AlwaysBreakAfterReturnType: TopLevel`, `SpaceAfterCStyleCast: true`, `Cpp11BracedListStyle: false`, `IncludeBlocks: Regroup` with `"tu_common.h"` first, then quoted headers that match no other rule, then `<...>`, then Mesa-wide headers (util, `vk_*`, nir, …), then freedreno ones (common, fdl, ir3, tu_…) (`ef0de292920`) |
| `src/freedreno/ir3/` | C and C++: indent 3, `tab_width = 3`, 80 columns | none of its own (uses `src/freedreno/.clang-format`) |
| `src/compiler/nir/` | none of its own | `DisableFormat: false`, `ColumnLimit: 0`, `Cpp11BracedListStyle: false`, `SpaceBeforeParens: ControlStatementsExceptControlMacros` |
| `src/vulkan/` | none | none for the runtime and WSI: formatting disabled (inherits `DisableFormat: true`). Only the two layers `src/vulkan/device-select-layer/` (`ColumnLimit: 100`) and `src/vulkan/vram-report-limit-layer/` (`ColumnLimit: 80`) re-enable it |

**Enforcement.** `.clang-format-include` lists the trees "opted into `ninja clang-format` and enforcement in the CI": parts of `src/gallium/` (some drivers and Teflon), `src/amd/vulkan/`, `src/amd/compiler/`, `src/egl/`, parts of `src/etnaviv/`, `src/imagination/`, `src/kosmickrisp/`, `src/gfxstream/`. Freedreno, NIR and the Vulkan runtime are absent. The file's "enforcement in the CI" is stale: no job in the pinned `.gitlab-ci.yml` or `.gitlab-ci/` runs clang-format (only the `rustfmt` job uses `.formatting-check`), and `6d76c4f4762` (Jan 2025) removed the `clang-format` job from `.required-for-hardware-jobs` because it "got deleted" `[log]`. Editing a `.clang-format*` file only triggers the build jobs (`all_paths` in `.build-rules`). What follows is practical: run `clang-format` on the lines you changed in Turnip, do not reformat untouched code, and never mix a reformat with a functional change ("Commits should not mix code changes with code formatting changes", `docs/submittingpatches.rst`).

**Licence header on a new file.** All but six of the 143 Turnip and ir3 C and C++ files carry an `SPDX-License-Identifier:` line below the copyright lines, in a `/* */` block (three of the six are in `src/freedreno/vulkan/ion/` and `src/freedreno/vulkan/bvh/`), and all of those say MIT except one. New files in 2026 use the short form (`src/freedreno/vulkan/tu_subsampled_image.cc`, `src/freedreno/ir3/ir3_lower_copies_validate.c`); a file derived from another driver keeps that driver's copyright lines (`tu_tile_config.cc` keeps the anv notice). The one GPL header is the kernel uAPI copy `msm_kgsl.h`, "GPL-2.0 WITH Linux-syscall-note". The submitter is responsible for the code being submittable under MIT (`docs/submittingpatches.rst`).

## 4. How Turnip's C++ is written

Every Turnip source is `.cc`. The visible reason is generation templates: 401 `template <chip CHIP>` declarations in `src/freedreno/vulkan/` at the pin (5 of them spelled `template<chip CHIP>`), plus one `template <chip CHIP, typename ResetIova>`, instantiated per generation through `TU_GENX()` (`tu_common.h`) / `FD_GENX()` (`src/freedreno/common/freedreno_common.h`) and dispatched through generated per-generation entry-point tables ([01](01-tree-build-ci.md#6-code-generated-at-build-time)). Branches inside a template test `CHIP` directly, mostly as a plain `if` (in `tu_cmd_buffer.cc`, 97 lines compare `CHIP` with `A6XX`, `A7XX` or `A8XX`; 66 of them are a plain `if` on that comparison, 29 of those `if (CHIP >= A7XX)`, and most of the rest are `?:` expressions or asserts); `if constexpr` appears only five times in the driver. The commit that converted the driver predates the local history (June 2024), so its own justification was not read.

What the code uses and avoids, counted at the pin:

| Used | Avoided or rare |
|---|---|
| Templates on `chip`, `constexpr`, `static_assert` (22), `auto` (49), `nullptr` (25, beside 407 `NULL`) | Exceptions and RTTI: compiled with `-fno-exceptions -fno-rtti` (`tu_cpp_args` in `src/freedreno/vulkan/meson.build`) |
| C-style `struct tu_*` objects with `vk_object_base`, allocated through the Vulkan runtime (`vk_zalloc()`, `vk_object_alloc()`, cast with `static_cast<struct tu_... *>`) | `namespace` (none), `new`/`delete` outside the autotuner |
| `goto` for error unwinding (102 uses) | Standard containers outside `tu_autotune.cc`/`tu_autotune.h`, which alone use `std::unordered_map`, `std::vector`, `std::unique_ptr`, `std::shared_ptr` and `virtual`. `class` and inheritance also appear in the packet builders of `tu_cs.h` (`struct tu_crb : public tu_pkt` since `1b93a4b7787`, landed Dec 2025; `class tu_pkt7` since `bd919c0332e`) and in `tu_perfetto.cc` |
| `std::atomic` with explicit `std::memory_order_relaxed` (25 uses), `std::memory_order_acquire` (5) and `std::memory_order_release` (2), `std::scoped_lock` | |

The `-Wno-*` list in `tu_cpp_args` (`-Wno-c99-designator`, `-Wno-missing-braces`, `-Wno-narrowing`, `-Wno-pointer-arith`, `-Wno-writable-strings`, …) exists so that C idioms such as designated initialisers out of order and pointer arithmetic on `void *` compile as C++. Keep writing C-like C++: the reviewers' code does.

Two C++ traps from the log:
- Standard containers of a forward-declared type fail with GCC 11 ("'std::pair<_T1, _T2>::second' has incomplete type"), fixed by holding a `std::unique_ptr` instead (`ddccd844257`, `tu_autotune.h`); that newer compilers accept it is `[inferred]` from the code having been merged. CI builds with GCC and clang, so test both when you add STL use.
- GCC's `-Wmisleading-indentation` is turned off for Turnip when built with GCC (`8cd6e3ac08b`), as NIR did earlier (`e0eea5ea4ed`), because on very large files GCC stops column tracking and prints a note no pragma can silence. Clang's warning stays on.

**Naming in Turnip** (from the code): every external symbol starts with `tu_`; functions written for a specific hardware generation's state use `tu6_` (581 uses) or `tu7_` (124); Vulkan entry points keep the API's spelling after the prefix (`tu_CmdDraw`, `tu_CreateDevice`); headers are guarded with `#ifndef TU_<NAME>_H` (31 of 33 headers), and most (18 of 32 `tu_*.h`) include `tu_common.h` first. ir3 uses `ir3_`; NIR uses `nir_` and, for passes, `nir_lower_*` and `nir_opt_*`.

## 5. Commit messages, as the log shows them

### 5.1 Subject prefixes (2026, counted from `git log --format=%s`)

| Area (commits in 2026) | Most used prefixes |
|---|---|
| `src/freedreno/vulkan` (607) | `tu` 395, tu/kgsl 27, tu/autotune 19, `vulkan` 14, freedreno/registers 14, `freedreno` 10, `ir3` 9, `turnip` 7, tu/drm/virtio 7, `tu/perfetto` 5, `tu/a6xx` 5, `tu/u_trace` 4 |
| `src/freedreno/ir3` (323) | `ir3` 180, `freedreno/ir3` 21, `ir3/sched` 10, `ir3/ra` 10, `nir` 8, `ir3/isa` 5, `ir3/parser` 4, `ir3/legalize` 4, `ir3/shared_ra` 3, `ir3/cp` 3 |
| `src/compiler/nir` (1,185) | `nir` 387, `nir/opt_algebraic` 123, `nir/algebraic` 34, `nir/opt_varyings` 21, `nir/divergence` 21, `nir/tests` 20, `nir/range_analysis` 19, `nir/search` 16 |
| `src/vulkan/runtime` (289) | `vulkan` 103, `vulkan/runtime` 40, `vulkan/android` 23, `vk/meta` 13, `vulkan/video` 12, `vulkan/bvh` 10 |
| CI files | `tu/ci`, `freedreno/ci`, `ci/freedreno`, `turnip/ci` (all in use: `7e9f4cb0db6`, `74e81791e73`, `bb7494e71c6`, `fb34d0117bc`) |

The rule (`docs/submittingpatches.rst`): "prefixed with a module name"; "If you are unsure what is the correct prefix, please check the git history for the files you are changing". A change across drivers lists them (`vulkan,anv,tu,lvp,radv: …`, `ebcfbe601da`). After the prefix, Turnip summaries usually start with a capital letter (490 of 583 prefixed subjects in 2026), while ir3, NIR and the runtime more often start in lower case (165 of 304, 834 of 1,165, 147 of 278); few end with a full stop (164 of 2,255 prefixed subjects across the four areas). Follow the file's own area.

### 5.2 Body

Lines of 75 characters or fewer ("4 + 75 < 80"). Say why, not only what. The guide asks for revisions made during review to be noted as `v2: …`, `v3: …`. The log's habits for these areas:
- **Name the tests a fix fixes**, as a sentence or a fenced list: "Fixes dEQP-VK.subgroups.shader_quad_control.terminated_invocation." (`24d7df7bc96`); "Fixes flaky:" with a fenced pattern (`a21787b3a3d`). 40 Turnip commits in 2026 name a dEQP-VK test.
- **Explain the hardware behaviour** that makes the change necessary, and where it came from: "The GMEM blit event store doesn't seem to average samples for the 4444 and 1555 formats. Use the CP_BLIT fallback path for these formats, as the blob driver does." (`51b547df505`). "The blob" (Qualcomm's proprietary driver or its disassembler) is mentioned in 5 Turnip and 12 ir3 commits in 2026 (`git log -i --grep=blob`, leaving out one Turnip hit about virtgpu blobs).
- **A revert** says why and keeps git's "This reverts commit …" line, plus a `Fixes:` for the reverted commit so the revert is backported too (`6d453f2636f`).

### 5.3 Trailers

Counted in the 2,301 commits of the four areas in 2026 (`git log --since=2026-01-01`, the four paths of the header); a count is of trailer lines, with the number of commits in brackets where it differs:

| Trailer | Count | Meaning and rule |
|---|---|---|
| `Part-of: <MR URL>` | 2,301 | Added by Marge on merge. **Never add it yourself**; its absence is how Marge knows to push (`docs/submittingpatches.rst`, "Common issues when merging") |
| `Reviewed-by: Name <mail>` | 1,516 (in 1,170 commits) | The named person reviewed this commit. Given on the MR in backticks, then amended into the commit by the author before merging |
| `Signed-off-by:` | 1,076 (in 1,070 commits) | "not required, but not discouraged either". Most Turnip commits have it (421 of 607) |
| `Fixes: <sha> ("subject")` | 312 (in 303 commits) | This commit fixes a bug introduced by `<sha>`. Also the preferred stable nomination ([01](01-tree-build-ci.md#9-releases-and-stable-branches)). **Not** for issues: use `Closes:`. `git config --global alias.fixes "show -s --pretty='format:Fixes: %h (\"%s\")'"` prints the line |
| `Acked-by:` | 153 (in 128 commits) | The person agrees with the change without a full review; that it is typical for a cross-driver change touching their driver is `[inferred]` (the guide only says "reviewed (usually the case) or acked") |
| `Assisted-by: LLM` / `Generated-by: LLM` | 82 / 49 exactly so; another 59 / 3 name a tool or model | AI disclosure ([00](../00-ai-rules.md#mesa)). Before the rule of 20 Oct 2026 (`cd876c445d8`), some trailers named a tool or model; that is no longer allowed, so do not copy them |
| `Cc: mesa-stable` | 106 (98 in exactly that case; `IS_CC` ignores case) | Deprecated stable nomination (to every active branch). `docs/submittingpatches.rst` stopped documenting it on 25 Nov 2026 (`b04ce90cac2`); `bin/pick/core.py` still reads it. Use `Backport-to: *` instead |
| `Closes: <issue URL>` | 70 (in 67 commits) | Closes a GitLab issue; the full URL is preferred over `#N` |
| `Backport-to: YY.N` or `*` | 21 | Nominate for that branch and newer, or every active one |
| `Co-authored-by:` | 10 | **Human** co-authors only |
| `Tested-by:` | 8 | Someone else ran it (on hardware the author lacks, typically) |
| `Suggested-by:`, `Reported-by:` | 6, 1 | |

Trailer order is not fixed in the log. Marge's `Part-of:` is always last.

### 5.4 Compiler statistics in commit messages

ir3 changes that alter code generation quote statistics in the format "Totals from N (x% of M) affected shaders:" followed by one line per statistic (`Instrs`, `CodeSize`, `NOPs`, `MOVs`, `Full`, `(ss)`, `(sy)`, `(ss)-stall`, `(sy)-stall`, `MaxWaves`, `Preamble Instrs`, `Cat0` … `Cat7`), each as `before -> after (+x%); split: -a%, +b%`. 27 ir3 commits in 2026 carry such a block. Exemplars: `9e285a37f99` (scheduler change: register pressure down, `STPs` and `LDPs` −99.60%, `MaxWaves` +0.93%, with `Instrs` slightly up), `1e4254967a8` (a copy-propagation change on 245 shaders). The statistics themselves come from the driver (`src/util/shader_stats.xml`, `Adreno` block, reported by `vk_add_adreno_stats()` in `tu_pipeline.cc`); the "Totals from" layout and the short names are those of an external fossil-db report tool, not in this tree `[inferred]` (the names differ from the XML's `display` attributes). No CI job produces them for Turnip ([01](01-tree-build-ci.md#75-traces-fossils-and-performance)), so the author runs their own captures and says so.

A good statistics block shows the trade-off honestly: `9e285a37f99` reports the regressions (`Instrs` +0.06%, `(sy)-stall` +1.13%) next to the wins, and its body explains the mechanism behind the wins (address-register writes scheduled earlier to cut register pressure in preambles).

## 6. The merge-request workflow

From `docs/submittingpatches.rst`:

1. **Fork and branch.** Send MRs from a personal fork, not from the main repository.
2. **Title with a prefix**, like the commits. Users with `Developer` role add labels; otherwise a bot labels from `.mr-label-maker.yml`.
3. **Tick "Allow commits from members who can merge to the target branch"** so maintainers can rebase.
4. **Describe it.** The template (`.gitlab/merge_request_templates/Default.md`) asks "What does this MR do and why?" and pre-fills the first commit's message.
5. **CI** (from `.gitlab-ci.yml`, not the guide). In an MR pipeline the jobs exist but are manual (`.build-rules`: `when: manual` for `is-merge-request`); start the ones the change affects (or use `hw_jobs`, [01](01-tree-build-ci.md#72-which-changes-trigger-turnip-jobs)). Marge's merge pipeline runs the affected jobs automatically.
6. **Review.** Reviewers give `Reviewed-by:` or `Acked-by:` in backticks on the MR, never a bare "LGTM". "With the above fixes, Reviewed-by: …" means: fix, then merge. Resolve each discussion after handling it. The submitter judges when there is enough review from people who know the code.
7. **Revise by rewriting history**: amend and force-push a clean series, with the review trailers amended into the commits. "There should not be 'fixup' commits in the history."
8. **Rebase** when needed; Marge rebases at merge time in any case.
9. **Merge** by assigning to `@marge-bot`. Never push to `main`; never use the GitLab merge or auto-merge buttons. Without `Developer` access, ask on the MR for someone else to assign it. Do not merge someone else's MR without asking.
10. **Bisectability.** "Commits should never introduce build breaks and should be bisectable". Check with `git rebase -i --exec "meson test -C build/" origin/main` or `--exec="ninja -C build/"`.

**Testing expected before submission:** `meson test` must pass ("All tests must pass before commits will be accepted, this may mean you have to update the tests themselves"), plus piglit or dEQP where applicable. For Turnip that means dEQP-VK on hardware and the expectation-file update ([01](01-tree-build-ci.md#74-suites-and-expectation-files)).

## 7. What Turnip and ir3 reviewers evidently expect `[inferred]`

Inferred from the 2026 log; each point names the commits it rests on.

- **Review is on the MR, and trailers are sparse in drivers.** Of 607 Turnip commits in 2026, 66 carry `Reviewed-by:` or `Acked-by:`; of 323 ir3 commits, 50. NIR (953 of 1,185) and the Vulkan runtime (210 of 289) carry them on most commits. A change to shared code (NIR, `src/vulkan/`, `src/util/`) is expected to collect reviews from other drivers' developers; a change inside Turnip is reviewed by Turnip's developers on the MR. Whether that takes the form of GitLab approvals or of discussion alone cannot be read from the tree `[lead]` (verify by reading a few merged Turnip MRs on GitLab).
- **Conformance tests are the evidence for correctness.** The test is named in the message (`24d7df7bc96`, `a21787b3a3d`, `6d453f2636f`), and the expectation lines are removed in the same commit ([01](01-tree-build-ci.md#74-suites-and-expectation-files)).
- **Performance claims come with numbers, the hardware, the workload and the regressions.** `f7ca1f55151` (an A750 tuning bit): 2.4% better frame time on one game, 3.5% and 4.7% slower on two others, hence enabled for one game only. `5529f15f31b` (concurrent binning made opt-in): explains the hardware reason (fewer vertex-fetch resources in the binning pipe) and why the cost cannot be predicted statically. `07f3b0b45d3`: "each preloaded element costs ~30-40ns of CP time per draw", "after 16 elements no performance benefit was observed". The stable rules say the same: "Commits for performance regressions are considered only if they provide information about the hardware, program in question and observed improvement. Use numbers" (`docs/submittingpatches.rst`).
- **Game workarounds go in drirc, scoped to the game, with the cause.** They are entries in `src/freedreno/vulkan/00-turnip-defaults.conf` matched by application or engine name, and the message says what the game does wrong: RDR2's FSR2 back end skipping host-visible memory types on a unified-memory GPU (`c6b3e52a9e5`); a game using device-generated commands that breaks shadows, worked around by reporting AMD's vendor ID because the game already has AMD workarounds (`190d227a722`); two games losing geometry at the 128 MiB SSBO limit (`a58e5881f5c`). Where a workaround might help or hurt depending on content, the commit restricts it to the measured game (`f7ca1f55151`).
- **Fixes say which commit they fix**: 112 `Fixes:` lines in the messages of 607 Turnip commits. A fix for something old with no single culprit uses `Cc: mesa-stable` or `Backport-to:` (`51b547df505`, `a21787b3a3d`).
- **Hardware facts are sourced**: to the register database (`1e4254967a8`, "This matches the behavior documented in the cat2.xml"), or to what Qualcomm's driver does (`51b547df505`).

## 8. Who reviews these areas

`CODEOWNERS` ("only read by humans", premium-only in GitLab; for overlapping paths "only the last one applies; there is no accumulation"):

| Path | Handle(s) in `CODEOWNERS` |
|---|---|
| `meson.build` (no leading `/`, so every `meson.build`, Turnip's included), `/meson.options`, `/docs/meson.rst` | `@dbaker`, `@eric` (for `/docs/meson.rst` the later `/docs/` line wins, by the file's own last-match rule) |
| `/docs/` | `@eric`, `@xexaxo` |
| `/src/compiler/nir/` | `@gfxstrand` |
| `/src/vulkan/`, `/include/vulkan/` | `@gfxstrand` |
| `/src/vulkan/runtime/vk_android.*`, `/include/vulkan/vk_android_native_buffer.h`, `/bin/update-android-headers.sh` | `@zzyiwei` |
| `/src/util/u_gralloc/` | `@roman.stratiienko`, `@zzyiwei` |
| `/src/vulkan/wsi/wsi_common_display.*` | `@keithp` |
| `/.gitlab-ci.yml`, `/.gitlab-ci/`, and every `gitlab-ci*.yml` (which includes `src/freedreno/ci/gitlab-ci.yml`) | `@eric` |
| `/src/gallium/drivers/freedreno/` (the GL driver) | `@robclark` |
| **`src/freedreno/` (Turnip, ir3, registers, tools)** | **no entry** |

So for Turnip and ir3 the log is the guide. In 2026 the most frequent authors of `src/freedreno/vulkan` were Danylo Piliaiev (145 commits), Valentine Burley (78), Connor Abbott (71), Rob Clark (67), Emma Anholt (46) and Karmjit Mahil (39); of `src/freedreno/ir3`, Job Noorman (104), Emma Anholt (53), Connor Abbott (37), Rob Clark (27) and Dmitry Baryshkov (26). The `Reviewed-by:` trailers that do appear on those directories name the same people most often (Rob Clark, Connor Abbott, Emma Anholt, Danylo Piliaiev). `git log --since=<date> --format=%an -- <path> | sort | uniq -c | sort -rn` refreshes this.

## 9. The MR description and comments

The description template pre-fills the first commit message. For an AI-assisted change that is a trap: the commit message must already be the human's text, and the MR text must be too (`docs/submittingpatches.rst`: "'AI' shouldn't be used to generate code comments, commit messages, and Gitlab comments"). Disclosure goes in the trailer of each commit the AI took part in.

## 10. Practical consequences for a commit prepared by an AI in this tree

The rules are in [00](../00-ai-rules.md#mesa). What they mean for a patch handed to the owner:

1. **Check the path first.** `src/freedreno/`, `src/compiler/`, `src/vulkan/` and `src/util/` are open to labelled AI work. Nine directories are not (`AGENTS.md`); `src/poly/` was added on 4 Nov 2026 (`482dee68a4b`). A NIR helper used by `src/poly/` or `src/panfrost/` is still fine to change in `src/compiler/nir/`, but do not touch those drivers' call sites.
2. **Pick one trailer.** `Generated-by: LLM` when the session wrote almost all of the code; `Assisted-by: LLM` when it helped decide or wrote parts. Exactly that text: no model, no tool name, no `Co-authored-by`. Real examples at the pin: `a58e5881f5c` (`Generated-by: LLM`, a drirc entry), `a21787b3a3d` and `07f3b0b45d3` (`Assisted-by: LLM` beside `Signed-off-by:`).
3. **Leave out `Part-of:`**; Marge adds it.
4. **Write the message as a draft for the owner to rewrite.** Give the owner the facts a message needs (the cause, the tests fixed, the culprit commit for `Fixes:`, numbers with hardware and workload), and say plainly that the final wording must be theirs. The agent file stopped enforcing this on drafts (`8e21f0441fc`), but what is submitted must be human.
5. **Do not open the MR, comment, or run CI pipelines on the owner's behalf** on gitlab.freedesktop.org. A fork pipeline is started by the owner.
6. **Hand over the evidence CI cannot produce.** CI has no A8xx and no KGSL job ([01](01-tree-build-ci.md#73-the-turnip-jobs-at-the-pin)). A change meant for the Adreno 830 needs the owner's own dEQP or game run on the phone, with the device, driver build and result in the message, labelled as the owner's measurement.
7. **Update expectation files** in the same commit when a CI test changes result on A618, A660, A702 or A750.
8. **The owner must be able to explain every line** ("The submitter needs to understand what code they are changing", `docs/submittingpatches.rst`). Keep AI-written patches small and single-purpose so that is realistic.

## 11. Reporting a bug

`docs/bugs.rst` and `.gitlab/issue_templates/Bug Report.md`: file at gitlab.freedesktop.org (`/mesa/mesa/-/work_items`); check a newer Mesa, ideally `main`, first; search for duplicates; give a specific title naming the hardware, driver and application; system information (the template asks for `inxi -GSC -xx`, which a phone cannot run: give the device, GPU, Android version, the Turnip build's Mesa version and commit, and the kernel driver, KGSL `[inferred]`); a description of what happens, how often, and how to reproduce; whether it is a regression and since when; logs as attachments or snippets, not pasted (`dmesg`, a backtrace, GPU hang details); for DXVK or Wine/Proton issues their versions. For crashes, `docs/bugs.rst` also says to "recompile Mesa in debug mode to get more detailed information" ([01](01-tree-build-ci.md#4-the-top-level-build-defaults-and-what-a-build-type-turns-on)). Filing is the owner's act: a Claude session prepares the facts ([00](../00-ai-rules.md#mesa)). [11](11-debugging-and-testing.md) has the logs and captures worth attaching.

## Invariants

- **I1.** One commit, one component where possible, never formatting mixed with behaviour (`docs/submittingpatches.rst`, "Basic guidelines"). Symptom when broken: review asks to split; `git blame` becomes useless.
- **I2.** `Part-of:` is Marge's. An MR that needs no rebase and whose commits all already carry it fails with "Manual Step encountered with run-manual-jobs set to False" (`docs/submittingpatches.rst`).
- **I3.** `Fixes:` names a commit, `Closes:` an issue. Mixing them up nominates the wrong thing for stable or nothing at all (`IS_FIX` in `bin/pick/core.py` matches only hex).
- **I4.** AI trailers carry exactly `LLM` (`AGENTS.md`).
- **I5.** Turnip compiles as C++ without exceptions or RTTI (`tu_cpp_args`); code that throws, or uses `typeid`, is rejected by the compiler under those flags `[inferred]`.

## Pitfalls

- **P1.** Running `clang-format` over a whole Turnip file: not enforced, and it rewrites lines nobody changed. Format only your lines (`git clang-format`).
- **P2.** Copying an older trailer that names a tool or a model: allowed before 20 Oct 2026, not now (`cd876c445d8`).
- **P3.** Writing `Fixes: #1234` for an issue. Use `Closes: https://gitlab.freedesktop.org/mesa/mesa/-/work_items/1234`.
- **P4.** Writing `Cc: mesa-stable` because many 2026 Turnip fixes do: it still works, but since `b04ce90cac2` the guide no longer offers it as a way to nominate and names it only as "the deprecated ``Cc: mesa-stable``". Prefer `Backport-to: *` or a `Fixes:`.
- **P5.** Adding STL containers of forward-declared types: builds with a new GCC or clang, breaks GCC 11 (`ddccd844257`).
- **P6.** A performance change justified by one game's frame rate on one device: the exemplars report the losers too (`f7ca1f55151`, `5529f15f31b`). Measure more than one workload, report regressions, scope by drirc if needed.
- **P7.** A game workaround in driver code keyed on a heuristic. The log's pattern is a drirc option, default off, enabled per application in `00-turnip-defaults.conf` (`c6b3e52a9e5`, `a58e5881f5c`).
- **P8.** An ir3 change with statistics from one small capture. The exemplars quote totals over 10⁵ to 10⁶ shaders (`9e285a37f99`: 176,258; `1e4254967a8`: 1,513,223). Say what the corpus is when it is small.
- **P9.** Leaving fixup commits in the pushed series, or a series where an intermediate commit does not build: both are refused by the guidelines, and CI only builds the top.

## How to change it

**A Turnip bug fix, ready for the owner to submit:**
1. Code change in `src/freedreno/vulkan/`, formatted like the surrounding code (120 columns).
2. Expectation lines removed or added in `src/freedreno/ci/`.
3. Message: `tu: <Summary>`; body with cause, hardware detail, tests fixed; `Fixes: <sha> ("<subject>")` or `Backport-to: *`; `Assisted-by: LLM` or `Generated-by: LLM`; optionally `Signed-off-by:` by the owner.
Exemplars: `24d7df7bc96` (fix, test, `Fixes:`, expectation update), `51b547df505` (hardware behaviour, `Cc: mesa-stable`).

**An ir3 code-generation change:** `ir3: …` or `ir3/<pass>: …`; body with the reasoning and an example; statistics block; exemplar `9e285a37f99`.

**A per-game workaround:** a drirc option (if new: `tu_drirc_gen.py`), an application entry in `00-turnip-defaults.conf`, a message naming the game's misbehaviour; exemplar `a58e5881f5c` or `190d227a722`.

**A NIR or Vulkan-runtime change used by Turnip:** prefix `nir/<pass>:` or `vulkan/runtime:`; expect reviews from other drivers; run `meson test` (NIR has unit tests in `src/compiler/nir/tests/`) and at least one driver's CTS.

## How to check

```sh
# prefixes used for the files you touch
git log --since=2026-01-01 --format=%s -- <path> | sed -n 's/^\([^ ]*\): .*/\1/p' | sort | uniq -c | sort -rn | head
# trailers in use
git log --since=2026-01-01 --format=%B -- <path> | grep -oE '^[A-Z][A-Za-z-]+:' | sort | uniq -c | sort -rn
# the Fixes line for a commit
git show -s --pretty='format:Fixes: %h ("%s")' <sha>
# format only what you changed (Turnip)
git clang-format origin/main -- src/freedreno/vulkan/
# bisectability of the series
git rebase -i --exec "ninja -C build/" origin/main
```

A commit is ready when its subject prefix matches the log, its body says why and names its tests, its trailers are the right ones in the right form, it builds alone, and `meson test` passes.

## In flux at the pin

- **`Cc: mesa-stable`** stopped being documented on 25 Nov 2026 (`b04ce90cac2`, whose message says it "will continue to be supported for likely a long time"; one sentence of the guide still calls it deprecated) and is still parsed by `bin/pick/core.py`.
- **The AI rules** keep moving: after `AGENTS.md` was added on 15 Sep 2026 it changed in seven more commits up to 7 Nov, and `docs/submittingpatches.rst` gained its AI paragraphs on 15 Mar 2026 (`90d3ddfc802` autonomous tools, `f015600c89a` disclosure) and 25 Aug (`2a54dde0477`), and made the `LLM` trailers required on 20 Oct (`cd876c445d8`) ([00](../00-ai-rules.md#mesa)); re-read `AGENTS.md` and `docs/submittingpatches.rst` before preparing a commit.
- **Turnip's `.clang-format`** changed in Oct 2025 (column limit) and Apr 2026 (include order, `ef0de292920`).
- **`CODEOWNERS`** has no `src/freedreno/` entry; if one is added, it supersedes section 8.

## Terms

| Term | Meaning |
|---|---|
| MR | GitLab merge request |
| Marge | `@marge-bot`, which rebases, adds `Part-of:` and merges assigned MRs |
| Trailer | A `Key: value` line at the end of a commit message |
| Nomination | A trailer that makes a commit a stable-branch candidate |
| The blob | Qualcomm's proprietary Adreno driver, as commit messages call it |
| drirc | Per-application driver options; Turnip's defaults are in `00-turnip-defaults.conf` |
| Fossil / fossil-db | Captured pipelines (Fossilize) replayed to compare compiler statistics |

## Not covered

- The GitLab permission model beyond "`Developer` access is needed to assign Marge"; how one gets that role.
- Whether a CI job for `.clang-format-include` will be restored: none exists at the pin (section 3).
- Why Turnip was converted to C++: the conversion predates the local history (June 2024).
- The fossil-db report tool and the exact source of the statistic names in commit messages (external to the tree).
- Review norms visible only on GitLab (approvals, discussions), which cannot be read here.
- `docs/codingstyle.rst` beyond formatting and naming (its GL-specific parts).

<!-- anchors-ignore: dbaker eric xexaxo gfxstrand zzyiwei stratiienko keithp robclark | GitLab handles in CODEOWNERS -->
