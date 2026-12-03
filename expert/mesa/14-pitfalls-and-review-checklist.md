# Turnip and ir3 bugs, counted: a taxonomy and two checklists

> **Project:** Mesa · **Pin:** `d6cc2dc2e495` (3 Dec 2026) · **AI rules:** [short form](../00-ai-rules.md#mesa)
> **Read this when:** you are about to hand over a Turnip, ir3 or freedreno-common patch; you are reviewing one; a bug report names a symptom and you want to know which class of past bug it most resembles
> **Read first:** [05](05-turnip-architecture.md) (Turnip's structure), [09](09-ir3-compiler.md) (ir3's passes); the other files' Pitfalls sections are linked from section 8, not repeated
> **Covers:** every commit since 1 Jan 2025 that touches `src/freedreno/vulkan/`, `src/freedreno/ir3/`, `src/freedreno/common/`, `src/freedreno/registers/` or `src/freedreno/fdl/` and carries a `Fixes:` line (286 commits); `bin/pick/core.py`; `docs/submittingpatches.rst`

## 1. The model in one screen

- **A `Fixes:` trailer is a confession and a nomination at once.** It names the commit that introduced the bug, and `bin/pick/core.py` uses it to backport the fix to every stable branch that has the broken commit. So the 286 `Fixes:` commits since January 2025 are a map of where Turnip and ir3 break, and their trailers decide what reaches users.
- **Most bugs are not deep.** The largest class (48 commits) is a wrong number or flag for one GPU generation or part. The next are CPU-side memory and lifetime (21), the kernel back ends (20), API conformance (17) and fragment density maps (16) `[inferred]` (the classification is by hand, section 3).
- **New features attract fixes.** The A702 bring-up was named by 7 later fixes, MSRTSS and the GRAS bin-offset registers by 6 each. Whoever lands a feature should expect to own a tail of fixes for it (section 3).
- **ir3's bugs differ from Turnip's.** Register allocation and spilling, signedness folding, sync flags and SSA dominance make up most of ir3's 86; they show as wrong results, not hangs, and often only in one game.
- **Not every fix is counted.** Commits with no trailer, such as the A8xx fixes `cc656a6ce1e` and `2ce86eedc5d`, are outside this count and outside stable nomination ([12, section 4](12-bleeding-edge-2026.md#4-adreno-8xx-at-the-pin)).
- **Before handing over** walk section 8; **when reviewing** walk section 9. Both are short because each line points at a class that has actually happened.

## 2. Map

| Where | What | Use |
|---|---|---|
| `git log --since=2025-01-01 -i -E --grep='^\s*fixes:\s*[a-f0-9]{6,40}'` | The fixes a nominator can parse | The base set: 275 commits in the five paths above |
| The same with `--grep='^\s*fixes:'` | Adds 11 with a `Fixes:` line nobody can parse (a test name, an issue number, an empty line) | Section 7 |
| `resolve_nomination()` in `bin/pick/core.py` | Which trailer wins | Section 7 |
| `docs/submittingpatches.rst`, "The `Fixes:` tag" and "The stable tag" | The documented rules | Section 8 |
| `src/freedreno/ci/freedreno-*-{fails,flakes,skips}.txt` | Expectations a fix must update | Section 8, "Tests" |
| The other files' Pitfalls sections | Mechanism-level traps | Linked in section 8 |

## 3. The taxonomy, counted

Each commit was put in one class by reading its subject and message; where a commit fits two, it is in the one its message stresses. The classes and counts are therefore `[inferred]`; the commit set and every hash are `[log]`. "2025–26" is all 286; "2026" is those that landed in 2026.

| Class | 2025–26 | 2026 | Turnip | ir3 | common/fdl |
|---|---|---|---|---|---|
| G. Generation or per-part property wrong | 48 | 43 | 10 | 16 | 22 |
| M. CPU memory, lifetime, threads | 21 | 15 | 18 | 3 | 0 |
| K. Kernel back end (KGSL, msm, virtio) | 20 | 14 | 20 | 0 | 0 |
| A. API conformance and what is reported | 17 | 12 | 16 | 0 | 1 |
| F. FDM, multiview, per-view state | 16 | 9 | 16 | 0 | 0 |
| IR. ir3 register allocation and spilling | 13 | 7 | 0 | 13 | 0 |
| H. Build and toolchain | 13 | 10 | 7 | 0 | 6 |
| S. Stale or uninitialised state | 12 | 6 | 12 | 0 | 0 |
| B. Formats, blits, clears | 12 | 5 | 10 | 0 | 2 |
| O. GPU ordering and synchronisation | 10 | 10 | 10 | 0 | 0 |
| IT. ir3 types and signedness | 10 | 6 | 0 | 10 | 0 |
| IS. ir3 sync flags and legalisation | 10 | 3 | 0 | 10 | 0 |
| ID. ir3 SSA dominance and insertion point | 10 | 5 | 0 | 10 | 0 |
| L. LRZ | 9 | 5 | 7 | 0 | 2 |
| IC. Const and constlen accounting | 9 | 4 | 1 | 8 | 0 |
| IE. ir3 encoding and ISA limits | 8 | 6 | 0 | 8 | 0 |
| T. GMEM and render-pass attachments | 7 | 3 | 7 | 0 | 0 |
| IN. NIR pass order and progress | 7 | 1 | 0 | 7 | 0 |
| D. Missed dirty bit or re-emit | 7 | 6 | 7 | 0 | 0 |
| U. Tracing and performance tooling | 6 | 1 | 5 | 1 | 0 |
| Q. Shader compile in Turnip | 6 | 4 | 6 | 0 | 0 |
| P. Secondaries, suspend/resume, pipeline libraries | 5 | 4 | 5 | 0 | 0 |
| C. Command-stream sizing | 5 | 3 | 5 | 0 | 0 |
| N. Hardware field limit or alignment | 3 | 1 | 3 | 0 | 0 |
| X. Cache key | 2 | 2 | 2 | 0 | 0 |

The columns are by the files a commit touches: "Turnip" if it touches `src/freedreno/vulkan/`, else "ir3" if it touches `src/freedreno/ir3/`, else "common/fdl". They add up to 286: Turnip 167, ir3 86, common/fdl/registers 33.

**The fixed commits named most often** by these 286:

| Introduced by | Named by | What it was |
|---|---|---|
| `639d7946c71` | 7 | "freedreno: Add initial A702 support" (Jun 2025) |
| `f6c7f16322d` | 6 | MSRTSS (Oct 2025) |
| `b34b089ca13` | 6 | "tu: Use GRAS bin offset registers" (Aug 2025) |
| `fa22b0901af` | 5 | ir3 shared-register RA and spilling (Feb 2024) |
| `5879eaac185` | 4 | "ir3: Increase compute const size on a7xx" (Sep 2024) |
| `97da0a77341`, `764b3d9161c`, `520e3f3a473`, `4b87df29b3a`, `3fb0f54d706`, `0aa9678d4d0` | 3 each | common dynamic state (2023), transient attachments, custom resolve, subsampled images, `alias.tex`, `alias.rt` |

[inferred] A part with an unusual subgroup size (A702), a feature that changes how coordinates map to bins (MSRTSS, bin offsets, subsampled images) or a new instruction form (aliases) keeps producing fixes for a year. A reviewer of such a commit should ask for the tests that cover its interactions, not only its own path.

## 4. Turnip's classes, with lessons

One sentence of lesson per class; then the examples to read. Every example below was read in full.

**G. Generation or per-part property** (10 in Turnip, 48 overall). *Lesson: a value that differs per part must come from `struct fd_dev_info` or a computed helper, never from a literal in Turnip.*
- `69416494db2` "Use computed subgroup size": paths that still assumed 64 (or 128) lanes broke the A702, whose `threadsize_base` is smaller.
- `7ea5e51c8a3`: on A8xx `TEX_LINE_OFFSET` is in bits, so `tu_desc_set_tex_line_offset()` multiplies by 8 on `CHIP >= A8XX`.
- `ea8de0742bc`: reading the border colour back from an A8xx sampler descriptor took the `FASTBORDERCOLOR` field instead of `BCOLOR`.

**M. CPU memory, lifetime and threads** (18). *Lesson: Turnip runs on several threads (submit, u_trace, the application's), and Android phones are weakly ordered ARM CPUs, so every shared counter needs acquire/release and every error path needs its destroy order checked.*
- `82faea4f58c`: the autotuner dropped a history reference with relaxed ordering and the reaper erased it with relaxed ordering, so "on a weakly ordered CPU" stores through the reference could land after the free. The fix is a release decrement and an acquire check.
- `9f85c8897ac`: `tu_u_trace_submission_data_finish()` runs on another thread than the cache it touched.
- `09a0d20517e` (use after free in `tu_descriptor_set_create()`), `2d05a7b5565` (destroy order in a failure path), `d4ad50752ff` (a leak in dynamic rendering).

**K. Kernel back end** (20). *Lesson: a kernel that accepts a flag has not necessarily honoured it; probe by what comes back, and treat every error path as one that must release kernel objects.*
- `7395ae7494d`: cached-coherent memory was assumed on the A610 and A619-holi because the allocation succeeded with an unsupported flag.
- `baa85bd0782`, `a1e9f888421`: KGSL timestamp waits and deferred address frees. Both are KGSL-only behaviour that no CI job tests ([05](05-turnip-architecture.md#pitfalls), P2 to P4).
- `f2c89f01880`, `316d9b02098`: GEM handle leaks on virtio error paths.
- `fe1491b758f`: msm submit flags not set when only internal syncobjs were present.

**A. API conformance and reporting** (16). *Lesson: what Turnip reports (features, format bits, structure types, API version gates) is tested by `dEQP-VK.info.*` and the API tests, and is cheap to get wrong when an extension is added in a hurry.*
- `4c36bbc8518`: the wrong `sType` in returned `VkPhysicalDeviceFragmentShadingRateKHR` structures.
- `67a59892af1`: an extension exposed below the Vulkan version it requires.
- `1f8011224d4`: `TRANSFER_SRC/DST` reported in `bufferFeatures`.

**F. FDM, multiview and per-view state** (16). *Lesson: with fragment density maps the coordinates a pass sees depend on the bin, the view and the layer; every path that draws (3D load, clear, resolve, aprons) must apply the same offset and scale.*
- `964e84d4686`: the FDM load path and the sysmem clear fallback use the 3D pipeline and so are affected by the hardware bin offset, unlike the 2D store; they forgot to subtract it.
- `b2c685af425`: `GRAS_BIN_FOVEAT*` with more than one layer needed the layer-to-view mapping that load and store already had.
- `e5353fd917a`, `1c57f889082`: `*_BIN_FOVEAT` registers left set from an FDM pass into a non-FDM one (also an S-class bug).

**S. Stale or uninitialised state** (12). *Lesson: hardware state persists across passes and command buffers; whatever one pass sets, the next must either set or reset, and a zero-filled object is not an "unset" object.*
- `5de9701e081` (2 Dec 2026): `tu_shader_init()` zero-fills, so the singleton empty fragment shader had `dynamic_offset_loc == 0` instead of `UINT32_MAX`, and every pipeline without a fragment shader loaded zeros into `c0`. "Fixes Assassin's Creed Rogue on A660."
- `ebdcf841005`: uninitialised VSC values emitted without hardware binning hung an Adreno 630. The fix initialises always rather than adding another condition.
- `6064e3a7d82`: `RB_MRT_BUF_INFO` left from a previous pass when a pipeline writes unused attachments.

**O. GPU ordering and synchronisation** (10, all in 2026). *Lesson: a wait-for-idle does not wait for everything: asynchronous writes (ZPASS_DONE accumulation), CP prefetch, and register-write-like packets each need their own ordering.*
- `62c89fff00a`: occlusion-query availability was written before the accumulated result landed, because "WFI/WFM/WAIT_FOR_MEM_WRITES don't wait for that write"; availability now goes through `RB_DONE_TS`.
- `0bcc50d880b`: GPU-patched visibility-stream packets could be prefetched by the CP before the patch; they move to IB2s.
- `c2e78f1b225`: `CP_CCHE_INVALIDATE` "is just a plain register write underneath", so it needs a WFI before it.
- `98e30a598c9`: a BV/BR race with concurrent binning enabled.

**B. Formats, blits and clears** (10). *Lesson: each clear path (2D, 3D, generic, sysmem fallback) handles packing separately, and a format special-cased in one path is usually wrong in another.* `cf2c11b5eea` (E5B9G9R9 MSAA clears), `a933c4fc268` (R64 clears), `860fe2d7935` (A2R10G10B10 clear values).

**L. LRZ** (7). *Lesson: every new render-pass feature (custom resolve, attachment remapping, imported images, secondaries) must say what it does to LRZ, and a condition that disables LRZ must be recomputed, not latched.* `701d26be9d1` (a sticky `force_late_z` caused "a big perf regression in some games"), `adca1f255fd` (custom resolve), `3c0803f5a17` (attachment locations). Mechanism in [07](07-turnip-tiled-rendering.md#invariants).

**T. GMEM and attachments** (7). *Lesson: GMEM layout and store decisions are made per attachment and per subpass; a feature that adds attachments (resolve, transient, remapped) must go through the same allocation.* `02035be13a3`, `67c54c44651`, `3bf3c1eb032` (all custom resolve).

**D. Missed dirty bit or re-emit** (7). *Lesson: a new piece of state needs a dirty bit that nothing else uses and a path that sets it whenever its inputs change.* `6de00252ff7` (`TU_CMD_DIRTY_DRAW_STATE` collided with another bit's value), `727a30f4c7d` (a `disable_fs` change did not recompute depth state), `3cb4776ede4`. Mechanism in [06](06-turnip-command-stream-and-state.md#6-dirty-tracking-and-tu6_draw_common).

**Q, P, C, N, X, U, H.** Smaller classes, each with a sharp lesson:
- **Q. Shader compile in Turnip** (6): pass order and lowering in `tu_shader.cc`; `24d7df7bc96` (terminate lowered to demote before `nir_lower_halt_to_return`), `b35f1669717` (a signed compare let `imageStore(..., -1, ...)` write before the view). *Lesson: a bounds check in emitted code must be unsigned.*
- **P. Secondaries and resume** (5): `201cbc48803` (LRZ write-disable in a secondary not propagated), `f734dff4199` (render-pass state not filled on resume). *Lesson: anything tracked per render pass must be merged from secondaries and rebuilt on resume.*
- **C. Command-stream sizing** (5): `63243bcc3ea` (the vertex-buffer draw-state size did not match what was emitted; harmless for years, then hangs on a newer part the message calls "Dxx"), `0e3654a1675`. *Lesson: a size passed to `CP_SET_DRAW_STATE` or reserved in `tu_cs` must be computed from what is emitted, not from a count of valid bindings.*
- **N. Hardware limits and alignment** (3): `cd38201df6d` (descriptor sets must be 64-byte aligned because the low 6 bits of the bindless base are ignored; a heap that allocated from the top after a reset broke it).
- **X. Cache key** (2): `fd99d813af9` (a drirc option that changes compilation was missing from `tu_device_get_cache_uuid()`), `823a324e335` (padding in the compiler options hashed into the key). *Lesson: anything that changes generated code goes into the cache key, and the hashed struct must have no uninitialised padding.*
- **U. Tracing** (5): u_trace and Perfetto fixes, often races with the submit thread.
- **H. Build** (7 in Turnip, 6 in common/fdl): `489c8799edc` (`PACKED` with `alignas` on older GCC), `be190a5d3db`, `3b3485efa6c` (GCC with AVX2). *Lesson: Turnip is built by Android NDK clang and by distribution GCC versions years apart; C++ attribute order and warnings differ.*

## 5. ir3's classes, with lessons

ir3 bugs mostly produce wrong values in a shader, so they are found by a game or a narrow CTS test, and the message usually carries a small reproducer. Read those reproducers: they are the best documentation of the passes' assumptions.

**G. Per-generation property in ir3** (16). *Lesson: every limit (registers, consts, workgroup size, quirks) must come from `struct ir3_compiler` or `struct fd_dev_info`.* `be71f85a78c` (`max_variable_workgroup_size` derived from device limits), `d161978a18d` (quad votes lowered where the hardware lacks them), `5879eaac185`'s four follow-ups.

**IR. Register allocation and spilling** (13). *Lesson: RA's helper structures cover only the registers RA owns; any code that walks all phis or all values must skip predicate, address and shared registers, and a check that only ran under `IR3_SHADER_DEBUG=spillall` will find new bugs when it runs on every shader.*
- `1cca5f65775`: `calc_min_limit_pressure()` inserted every phi but initialised intervals only for registers RA owns, so a predicate phi crashed the compiler once the bound was computed for all spilling shaders, not just under `spillall`.
- `7e40a350598` (2 Dec 2026): reloaded definitions not compared when merging live-in predicates.
- `c67118a6ebe`: shared RA inserted reloads after, not before, tied-destination parallel copies.

**IT. Types and signedness** (10). *Lesson: a folding pass that rewrites an instruction for one use changes what later uses see; check every use against the original instruction.*
- `175382d00f4`: `all_uses_safe_conv()` passed each use the opcode left by the previous one, so a second use could fold a conversion with the wrong signedness. The message's reproducer is `uint16_t s = a + b; out[0] = uint(s);` and a signed use.
- `0c1ebc63ca2` (signedness of `(sat)` instructions), `e60e5fe5efb`, `11334c438a4` (signed overflow in `ir3_link_add()`).

**IS. Sync flags and legalisation** (10). *Lesson: `(ss)` and `(sy)` are attached to whichever instruction is next; any pass that deletes an instruction after legalisation must move its sync flags.*
- `a4a7807c0c5` (2 Dec 2026): a barrier put `(ss)(sy)` on the block's jump, then `opt_jump()` deleted the jump and the sync with it; "on an Adreno 740 this returns garbage in every invocation".
- `b2a44da9e94` (removed `predt`/`predf`), `046f0aea54f` (local atomics not counted as `(ss)` producers).

**ID. SSA dominance and insertion point** (10). *Lesson: a value created on first use and cached is only valid where that first use dominates; caching across the preamble and the main shader breaks.*
- `d8e1409948a`: driver-param instructions were cached at first use, which did not dominate a later use in another block; the fix stops caching and lets `ir3_cp` and CSE clean up.
- `f88e8b778d9` (builder not updated after `ir3_get_predicate()`), `44b82c7576d` (rematerialise definitions at the preamble start).

**IC. Const and constlen accounting** (9, one in Turnip). *Lesson: constlen is a maximum over every variant, and the binning variant reuses the non-binning one's; an over-estimate can push a shader past the encodable range.*
- `49d29d4f109`: the allocated array size was used instead of the number of immediates, so constlen could exceed 512 and the binning variant "use c512.x and crash when encoding".
- `280c64d7202`, `ea9d694a7b3` (an LB restriction on A7xx constlen), `122f2c422a5` (driver-param sizes in Turnip).

**IE. Encoding and ISA limits** (8). *Lesson: a new instruction form (aliases, `ldg.k`, dot products) has operand restrictions the encoder does not check; `ir3_validate()` is where to add the check.* `1446d7f9e75` ("This is not supported by alias.tex", found in Enshrouded), `2bbd85f5484`, `56a8225742a`, `b53682f41bf`.

**IN. NIR pass order and progress** (7). *Lesson: a NIR pass that can re-create what an earlier lowering removed must not run in the optimisation loop after it.* `8f491f606a1` (`nir_opt_shrink_vectors` can make a 64-bit `iadd`, so it must not run after `nir_lower_int64`), `16738249087` (a crash after the `nir_progress` rewrite), `fca143946e6` (progress not reported). Pass order is in [09](09-ir3-compiler.md#3-the-pipeline-in-the-order-it-runs).

## 6. The common, register and layout classes

33 commits touch neither Turnip nor ir3, only `src/freedreno/common/`, `src/freedreno/registers/` or `src/freedreno/fdl/` (and the gallium driver or tools alongside). 22 are class G, and most of those are a single wrong table value:

- `8c589b897b3` the A722's CCU count; `68f79fed521` `reg_size_vec4` on the A608 and A612 (a wrong value hung the GPU); `36109534948` the register size of A8xx gen 1.
- `0e8f40efb01`, `97b4b1879d3`: magic register values copied or typed wrongly.
- `85dea57e567` (25 Nov 2026): an entry written as `GPUId(305)` is a wildcard that `dev_id_compare()` matches against any patch level, and the first match wins, so a wildcard listed before a more specific neighbour claimed its id. Emitted entries are now ordered with wildcards last.
- `5b2db4b8e3e` (`Fixes: f448ad3adf7`, picked into 26.3.0 and 26.2.7): A8xx buffer descriptors wrapped at 2^30 elements.
- `1d715662de4`, `6a010343d47`: the gen8 LRZ fast-clear layout, and a `static` local that kept one call's value for the next.

*Lesson for the device table*: a new part copied from a neighbour inherits every value; read the table for each field the new part's documentation or kernel driver gives, and run `python3 src/freedreno/common/freedreno_devices.py -p <build>/src/freedreno/registers/adreno/ -q` to see the quirks it ends up with ([10](10-adreno-hardware-generations.md#invariants)).

## 7. What the trailers themselves get wrong

`resolve_nomination()` in `bin/pick/core.py` reads trailers in a fixed order:

```python src=bin/pick/core.py
    if fix_for_commit := IS_FIX.search(commit_message):
        # We set the nomination_type and because_sha here so that we can later
        # check to see if this fixes another staged commit.
        try:
            commit.because_sha = fixed = await full_sha(fix_for_commit.group(1))
        except PickUIException:
            pass
        else:
            commit.nomination_type = NominationType.FIXES
            if await is_commit_in_branch(fixed):
                commit.nominated = True
                return commit

        # If `Fixes:` is declared and doesn't match a commit in this release
        # branch, ignore any other backport tags as they can only incorrectly
        # match by this point.
        return commit
```

What follows from it `[src]`, and what the log shows `[log]`:

1. **Only the first `Fixes:` line counts.** `IS_FIX.search()` returns the first match. If a fix names two commits, the first decides; put the oldest broken commit first.
2. **A `Fixes:` that is not in the branch silences everything else.** `Backport-to:` and `Cc: mesa-stable` are never read, and the same happens if the hash cannot be resolved (`PickUIException` is swallowed, then `return commit`). Likewise a `Backport-to:` that does not match stops the `Cc:` check. A `Fixes:` overrides `Backport-to:`.
3. **A `Fixes:` must start with at least six hex digits.** 11 of the 286 commits have no `Fixes:` line the regex can parse: a test name (`5a3b0ce4612`, `607aba56976`, `335cc960695`, `ba054f1c338`, `fd18304e9f0`), an issue number (`ba9d0ba9a05`), or `Fixes:` followed by a compiler warning on a later line (`1084ddd8939`, `f9a5524b3be`, `b0e480d428f`, `dd47c7c0613`) or a test list (`a1e9f888421`). (`b6a049ea4ba` also has `Fixes: #14604`, but its first `Fixes:` line names a commit, so it is parsed.) None of them is nominated by that line `[inferred]`. `docs/submittingpatches.rst` asks for `Closes:` with the issue's full URL; put test names in the body.
4. **A `Fixes:` on a feature backports the feature.** `64adb6a1bf7` exposes `VK_KHR_shader_maximal_reconvergence` with `Fixes: 825523d2eac`, so it was picked into 26.3.1 as `01fdb126c01`. That may be what the author wanted; if not, leave the trailer off.
5. **No trailer, no backport.** In 2026 `src/freedreno/` had 220 commits with a `Fixes:` line (213 that `IS_FIX` parses), 56 with a `Cc: mesa-stable` that `IS_CC` parses and 2 with `Backport-to:` (`4f0fb5784f6`, `a6b86d43d30`). Fixes for code that has no single broken commit (A8xx bring-up errors, KGSL behaviour) are often left without any, and stay on `main`.
6. **`Cc: mesa-stable` is undocumented, not dead.** `b04ce90cac2` (landed 27 Nov 2026) removed it from `docs/submittingpatches.rst`, which now calls it "deprecated"; `IS_CC` still parses it. Use `Backport-to: 26.3` or `Backport-to: *` instead.

## 8. Before you hand over a patch

Each line names the class (section 3) or the file whose Pitfalls it comes from. Answer each with yes, or with why it does not apply.

**Correctness**
- [ ] Every new value that differs by GPU comes from `struct fd_dev_info`, `FD_QUIRK()`, `IR3_QUIRK()` or a computed helper such as `tu_subgroup_size()`, not a literal (G).
- [ ] New state has its own dirty bit, set wherever its inputs change, including render-pass begin, secondaries and resume (D, P; [06](06-turnip-command-stream-and-state.md#6-dirty-tracking-and-tu6_draw_common)).
- [ ] Whatever this pass sets, the next pass either sets or resets; zero-filled objects that mean "unset" use the sentinel the code expects (S).
- [ ] Every draw path in the change (3D load, clear, resolve, blit, sysmem fallback) applies the same FDM offset, view and layer mapping (F; [07](07-turnip-tiled-rendering.md#invariants)).
- [ ] The change says what it does to LRZ, and LRZ-disabling conditions are recomputed per draw or pass (L).
- [ ] Packet sizes and `tu_cs` reservations are computed from what is emitted (C).
- [ ] Any counter, reference or flag shared between threads uses acquire/release or a lock; error paths release in reverse order (M).
- [ ] Kernel features are probed by their effect, and error paths close handles and file descriptors (K; [05](05-turnip-architecture.md#pitfalls), [15](15-turnip-on-android.md#pitfalls)).
- [ ] An option or key field that changes generated code is in `tu_device_get_cache_uuid()` or the shader key, and the hashed struct has no padding (X).
- [ ] For ir3: any pass that deletes or moves instructions after legalisation keeps `(ss)`/`(sy)`; any cached value dominates all its uses; folding checks every use against the original instruction (IS, ID, IT; [09](09-ir3-compiler.md#pitfalls)).
- [ ] Ported NIR code uses the current API (`nir_progress`, `nir_def_instr()`, `nir_src_use_instr()`, `fp_math_ctrl`, strict `ffma`) ([12, section 9](12-bleeding-edge-2026.md#9-nirs-core-api-what-an-older-patch-has-to-change), [03](03-nir.md#pitfalls)).

**Generations and back ends**
- [ ] Checked on A6xx, A7xx and, if touched, A8xx code paths (`CHIP >= A8XX` templates); the A702 (small subgroup, no line rasterisation) considered.
- [ ] Both kernel back ends considered: msm (and virtio) and KGSL. KGSL and A8xx are not tested by CI ([01](01-tree-build-ci.md#pitfalls)), so say in the merge request what you ran on which device.
- [ ] Builds with GCC and with clang; no new warnings (H).

**Tests**
- [ ] The relevant `dEQP-VK` groups pass on the hardware you have; for ir3, the narrow tests the change could affect, with `IR3_SHADER_DEBUG=spillall` if RA is touched ([11](11-debugging-and-testing.md#12-tests)).
- [ ] Expectation files updated in the same commit: lines removed from `src/freedreno/ci/freedreno-*-fails.txt` for tests that now pass, never added for a regression you introduced.
- [ ] For a compiler change that alters code generation: shader statistics before and after, as a "Totals from N affected shaders" block like `9e285a37f99`'s (the tool that prints the block is not in the tree, [lead]: [13](13-recipes.md)).
- [ ] For a performance change: the game or trace, the device, and the frame-time numbers.

**Commit hygiene**
- [ ] One logical change per commit; prefix `tu:`, `ir3:`, `freedreno:`, `freedreno/fdl:` as the area's log does ([02](02-contributing-and-style.md#pitfalls)).
- [ ] `Fixes: <hash> ("<subject>")`, produced with the `git fixes` alias from `docs/submittingpatches.rst`, naming the oldest commit that introduced the bug, as the first `Fixes:` line (section 7).
- [ ] If there is no single broken commit and the fix should reach a release, `Backport-to: 26.3` (or `*`); not `Cc: mesa-stable`.
- [ ] Issue links as `Closes:`; test names in the body, not in `Fixes:`.
- [ ] No `Fixes:` on a feature unless the feature is meant to be backported.
- [ ] **AI disclosure**: if a tool helped, exactly `Assisted-by: LLM` or `Generated-by: LLM`; no tool or model name; no `Co-authored-by:` for a tool. The rules are in [00](../00-ai-rules.md#mesa); `afe1e0d5026` shows the correct form. Many recent commits do not, so do not copy one ([12, section 11](12-bleeding-edge-2026.md#11-the-ai-policy-as-the-log-shows-it)).

## 9. Reviewing someone else's Turnip or ir3 patch

Read the patch twice: once for what it says it does, once for what it touches. The second pass is this list.

1. **Which class is it?** If it adds a feature, which classes did similar features produce (section 3)? Ask for the interaction tests: MSRTSS with FDM, custom resolve with LRZ, multiview with per-view render areas.
2. **Does the commit message match the diff?** A fix whose message names one path and whose diff touches two needs both explained.
3. **Is the `Fixes:` right?** Run `git show -s <hash>` on it: is that commit really where the bug started, and is it in the branches the fix will be picked to? Is the first `Fixes:` the one that matters (section 7)?
4. **Generations.** Search the diff for literals that look like hardware sizes (64, 128, 512, 0x4000) and for `CHIP` conditions. Is the A8xx path changed with it, or deliberately not?
5. **State.** For each new field set at emit time: who resets it, and is it dirty-tracked? For each `static` local: should it be (`6a010343d47`)?
6. **Threads and lifetime.** For each pointer stored in a long-lived object: who frees it and on which thread?
7. **Kernel calls.** For each new ioctl or flag: what happens on a kernel that does not support it, and on KGSL as well as msm?
8. **ir3 invariants.** For each pass that creates instructions: where is the insertion point, does it dominate the uses, are sync flags and `(sat)`/signedness kept? Does `ir3_validate()` cover the new form?
9. **Tests and numbers.** Which CTS groups were run, on which device? For ir3, is there a statistics block, and did any statistic get worse? For expectation changes: is a removed `Fail` line explained by this patch?
10. **Trailers.** Does the AI trailer, if any, follow the current rule? Is there a stable trailer if the bug is in a release?

## Invariants

- I1. Every one of the 286 counted commits has a `Fixes:` line in its message; 275 have one that `IS_FIX` parses.
- I2. Class totals add up to 286; each commit has one class.
- I3. Every example hash in sections 4 to 7 was read with `git log -1 --format=%B` at the pin.

## Pitfalls

- **P1. Reading the counts as bug rates.** They count commits whose authors wrote a `Fixes:` trailer. KGSL and A8xx fixes are under-counted because they often have no single broken commit to name (`cc656a6ce1e`).
- **P2. Treating the class letters as Mesa's.** They are this file's; Mesa has no bug taxonomy.
- **P3. Assuming a test name in `Fixes:` nominates anything.** It does not (section 7).
- **P4. Taking the checklist as a substitute for running tests.** Two of the hang fixes above (`ebdcf841005`, `63243bcc3ea`) were for code that ran without visible harm on other parts for years.

## How to change it

To redo the count at a later pin: run section 2's two `git log` commands over the five paths, take the commits not in the earlier list, read each message, and assign a class. Keep the class letters, add a row if a new class appears, and update the "2026" column only for commits that landed in 2026. Put the new pin in the header.

## How to check

```bash
cd <mesa>
P="src/freedreno/vulkan src/freedreno/ir3 src/freedreno/common src/freedreno/registers src/freedreno/fdl"
# Parseable Fixes: (275 at the pin)
git log --no-merges --since=2025-01-01 -i -E --grep='^\s*fixes:\s*[a-f0-9]{6,40}' --format=%h -- $P | sort -u | wc -l
# Any Fixes: line (286 at the pin)
git log --no-merges --since=2025-01-01 -i -E --grep='^\s*fixes:' --format=%h -- $P | sort -u | wc -l
# How often one commit is named as the cause:
git log --no-merges --since=2025-01-01 -i --grep='^fixes: 639d7946c71' --format=%h -- $P | wc -l
# Would a fix be nominated for 26.3? (is its Fixes: target in the branch?)
git merge-base --is-ancestor <fixed-hash> 26.3-branchpoint && echo yes
```

## In flux at the pin

- Four fixes landed on 1 and 2 Dec 2026 (`0bcc50d880b`, `5de9701e081`, `7e40a350598`, `a4a7807c0c5`): the visibility-stream, empty-shader and RA/legalise areas are being actively corrected.
- The A8xx device table (November 2026) is where the next G-class fixes will come from ([10](10-adreno-hardware-generations.md#in-flux-at-the-pin)).
- The pick script still parses `Cc: mesa-stable`. The old docs said support for it "will be removed at some point"; `b04ce90cac2` deleted that sentence with the rest of the `Cc:` text, so no date is stated anywhere.

## Terms

| Term | Meaning |
|---|---|
| Fix commit | A commit whose message has a `Fixes:` line naming the commit that introduced the bug |
| Nomination | `bin/pick/core.py` marking a `main` commit for a stable branch |
| Class | This file's grouping of fixes by the kind of mistake |
| Reproducer | The short shader or API sequence an ir3 fix's message gives |

## Not covered

- Fixes without a trailer (counted nowhere here; [12, section 4](12-bleeding-edge-2026.md#4-adreno-8xx-at-the-pin) lists the A8xx and KGSL ones).
- Fixes in gallium freedreno only, and in NIR or the Vulkan runtime (NIR's are in [03](03-nir.md#pitfalls), the runtime's in [04](04-vulkan-runtime.md#pitfalls)).
- Review discussions on GitLab, which would show which bugs reviewers caught before merge.
