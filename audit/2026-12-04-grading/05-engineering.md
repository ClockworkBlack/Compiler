# Review E: engineering (code, tests, CI/CD, security and privacy, maintainability)

Reviewer's frame: a staff/principal engineer who has built device-measurement harnesses, Android release pipelines and public CI. Graded against the brief's anchors (beyond top 1% = 95+). I graded the code and the pipelines, not the research content. The chain tooling (chain.py, chainindex.py, prep.py) is graded as code only.

The repository was read-only for the reviewer. The scripts that reproduced the bugs below were kept out of the repository; each bug is described well enough to write its test.

## What I ran

| Command | Result |
|---|---|
| `cd kit/tests && F7_LOG_DIR=… python3 -m unittest` (3.13) | 204 tests, OK, 13.6 s (STATE.md still says 183) |
| same under `/usr/bin/python3.11` | 204 tests, OK |
| `coverage run --source kit/f7kit` (line) | 80 % overall; adb.py 33 %, cli.py 57 %, prep.py 56 %, importer.py 68 %; heatlog 97 %, heat 97 %, maps 99 %, winediag 95 % |
| same with `--branch` | 78 %; bench.py's overrun branch (lines 274-277) and idle re-find (292-308) never run |
| pool: `pip install -r kit/pool/requirements.txt` in a venv, `coverage run -m unittest` | 28 tests, OK, 1.3 s; 83 % (sourcepool/cli.py 0 %) |
| `python3 kit/f7.py chain check` | 0.29 s, "The chain holds" |
| `ruff --select F` | clean (no unused imports, no undefined names) |
| `ruff --select C901,PLR0912,PLR0915` | 48 functions over complexity 10; worst: heatlog.analyze 82, forge.crawl_repo 50, cli.cmd_chain 46, chain.Chain.check 36 |
| `mypy --ignore-missing-imports f7kit` | 48 errors in 13 files (Optional misuse, untyped containers) |
| `gh run list` on the public repo (last 100 runs since 3 Dec 20:08 UTC) | Kit tests: 36 failed, 20 passed; failures are on session branches (Python 3.9: PEP 701 f-strings, `Path.write_text(newline=)`; Windows: path separators). The default branch's runs passed |

## Scores (0-100)

| Area | Overall | Accuracy | Mechanism depth | Breadth | Grounding on the phone | Quantitative rigor | Judgment / actionability | Currency |
|---|---|---|---|---|---|---|---|---|
| 1. Code quality and architecture | **66** | 60 | 75 | 72 | 52 | 58 | 70 | 60 |
| 2. Testing | **63** | 68 | 60 | 66 | 48 | 55 | 66 | 58 |
| 3. CI/CD and build reproducibility | **60** | 72 | 66 | 70 | 45 | 48 | 62 | 50 |
| 4. Security, supply chain, privacy | **50** | 55 | 55 | 50 | – | 40 | 58 | 45 |
| 5. Maintainability | **57** | 62 | 60 | 60 | – | 48 | 58 | 52 |
| **Engineering overall** | **59** | | | | | | | |

How to read the sub-scores here: *accuracy* is whether the code does what its docs say; *mechanism depth* is how far the code models the platform (adb, SurfaceFlinger, thermal HAL, APK format); *grounding* is whether the code has run against the Fold 7 itself; *quantitative rigor* is statistics and measured quality (coverage, flake rate); *currency* is modern practice and tooling.

The kit is better than most hobby tooling and has several things a principal would praise (observability, quoting discipline, atomic writes, stdlib-only, a fake-web pipeline test, base-versus-patched host tests). It falls to "competent practitioner" because the core measurement path has verified correctness bugs, the A/B decision is wrong for one metric, nothing measures CI health, and the supply chain and privacy posture have real holes for a public repository that ships APKs and a credential-handling tool.

---

## 1. Code quality and architecture (66)

### Strengths

1. **Observability is first-class.** Every command opens a session folder with `session.json`, `actions.jsonl` (every adb call with args, duration, exit code, output size), `console.log`, `errors.log` and `raw/`; failed calls always keep raw output (`kit/f7kit/log.py:47-197`, `kit/f7kit/adb.py:41-71`). Top-level error handling maps failure classes to documented exit codes and points at the traceback (`kit/f7kit/cli.py:1213-1265`, `kit/README.md` exit-code table). [verified at source]
2. **Shell-injection discipline on the phone side.** `adb.shell` takes one string, and every interpolated value goes through `shlex.quote` (`kit/f7kit/adb.py:119-125`); I checked all 40-odd call sites (bench, cli, doctor, importer, nfl, winediag): user- and manifest-derived values are quoted, and `manifest.shell_line` builds `am start` lines with `join()` (`kit/f7kit/manifest.py:166-205`). No `shell=True` anywhere on the PC side. [verified at source]
3. **Stdlib only, Python 3.9+, cross-platform by intent.** Imports are standard library only (verified by listing every import in f7kit); Windows is handled deliberately (`stream.reconfigure(errors="replace")`, `posix()` paths in chainindex, `rel.replace(os.sep, "/")` for phone paths in `importer.py:351-354` and `nfl.py:139`), and CI runs a 3-OS × 2-Python matrix (`.github/workflows/kit-tests.yml:14-29`). [verified at source]
4. **Careful I/O.** Atomic library writes (`library.py:39-47`), zip-slip and tar link/escape checks before extraction (`importer.py:73-106`), BOM-aware decoding of shared logs (UTF-16/32), resumable `adb push --sync` with size verification and optional SHA-256 on the phone (`importer.py:294-370`). [verified at source]
5. **Domain constants carry their provenance.** Thresholds are named and commented with where they come from (`heatlog.py:27-69`, `thermal.py:17-19` cites AOSP's TemperatureWatcher mapping, `bench.py:52-55` explains why `gpu_busy_percentage` is a 1-s window shared by all readers). The C probe `kit/tools/maplimit/maplimit.c:1-20` cites the exact kernel comparisons (`split_vma` vs `do_mmap`) it relies on. This is principal-level documentation of intent. [verified at source]
6. **The pool is well designed** (`kit/pool/README.md`): adapters on a pinned crawler, "compare against committed JSON, not the database" so a lost cache never re-announces news, no registry-supplied regexes (no ReDoS by edit), escaping of source text into Markdown, robots.txt honoured, bot checks recognised. [verified at source]

### Errors (bugs I reproduced or read)

1. **`f7 report` turns a VOID floor verdict into STRICT.** `Bench.run` passes the capture-time `overruns` (frames lost between polls) to `summarise_dir` only through `extra` (`bench.py:445`); nothing persists it in `run.json` or `frames.csv`. `f7 report <run>` calls `summarise_dir(run_dir)` with no extra (`cli.py:289-290`), re-derives the floor with `overruns=0` and **overwrites** `summary.json`. Reproduced: a 22-minute run with 3 overruns reads `void` at capture and `strict` after `f7 report`, and `summary.json` no longer holds `overruns`. The README promises "`f7 report <run folder>` judges an older run the same way". Severity: **high** for a tool whose purpose is a defensible floor verdict. [verified at source, reproduced]
2. **Duplicate frames and time running backwards after a pause.** When the measured layer shows no new frames for 10 polls, `_frames_loop` re-finds the layer and sets `last_ts = None` (`bench.py:293-306`). The next poll then treats the whole 127-frame SurfaceFlinger history as new and appends it again; `idle_polls` resets because `new` is non-empty, so a long menu or pause re-adds ~126 frames every ~11 polls. Reproduced with a fake phone (30 fps, 25-poll pause): 210 frames drawn, 387 intervals recorded, 178 duplicates, `t_s` goes backwards. The real pause gap is still recorded, so the floor fails as it should, but `frame_stats`, `per_minute`, and therefore every `f7 ab`/`f7 compare` metric (which drop gaps over 1 s and keep the duplicates) are skewed. Severity: **medium-high**. [verified at source, reproduced]
3. **The A/B decision says the worse arm wins on frame-time stdev.** `stats.compare` declares "B wins" whenever `diff > 0` (`stats.py:291-292`), and both `cmd_ab` and `cmd_compare` apply it to `frametime_stdev_ms` (`cli.py:308`, `cli.py:382`), where lower is better. Reproduced: A stdev 2 ms, B stdev 6 ms → "B wins". Only `median_fps` is tested (`test_measure.py:41-43`). Severity: **medium** (the owner decides A/Bs by hand for now, chain D7.36, but the printed decision is wrong). [verified at source, reproduced]
4. **Overruns are not timestamped, so minute 1 can void the run it is supposed to be excluded from.** `self.overruns += 1` (`bench.py:275`) counts any window overrun, including a 120 fps menu or loading screen in minute 1, and `floor_test` voids on any overrun (`stats.py:156-157`). At 120 Hz the 127-frame history is ~1.06 s, shorter than a 1 s poll plus a wireless adb round trip. Severity: **medium**. [verified at source; expertise, high, on the 128-frame `--latency` history]
5. **A partial last minute counts as a judged minute and can demote a run.** `judged_min = len(buckets)` (`stats.py:132`) counts a minute with a few seconds of frames; its `late_pct` is computed on a handful of frames. Reproduced: 21 perfect minutes plus a 1.5-s stub with one 40 ms frame → PRACTICAL ("a minute had 2.2 % late frames") instead of STRICT; and 19 minutes plus a stub satisfies the "20 judged minutes" rule. Because `t0` is the oldest frame of the first poll's history, most real runs end on a stub. Severity: **low-medium**. [verified at source, reproduced]
6. **Two definitions of "cool enough to start" in one tool.** `f7 heat check/wait` applies the research's start rule (status 0, headroom ≤ 0.70, battery ≤ 35 °C, caps at top, not charging, memory; `heat.py:1-12`), but `bench/ab/repeat --cool-to` wait only for skin-or-battery ≤ 34 °C (`cli.py:315-336`, defaults at `cli.py:1030`, `1052`). The A/B and repeatability harness therefore does not enforce the project's own "start cool" rule. Severity: **medium**. [verified at source]
7. **`f7 launch` treats a delivered intent as a refused launch.** `_launch` raises on `not started` (`cli.py:229`), but `am start` prints "Warning: Activity not started, intent has been delivered to currently running top-most instance" when the app is already open. Severity: **low**. [verified at source; expertise, high, on `am` output]
8. **The bench measures the official package after launching the F7 one.** `--gn-package app.gamenative.f7` changes the launch target, but `manifest.bench_package` hard-codes `app.gamenative` (`manifest.py:208-211`), so layer, uid and logcat relevance follow the wrong app unless `--package` is also given. Severity: **low**. [verified at source]
9. **The old verdict reports "thermal fail" and still passes** (`stats.py:229-231` appends the reason without `ok = False`). Low; superseded by the floor test. [verified at source]

### Gaps (what a top engineer would have done)

- **Frame source (high, `kit/f7kit/bench.py`).** Polling `dumpsys SurfaceFlinger --latency` once a second is the 2015 method: it loses frames above ~120 fps on a 120 Hz panel, needs layer-name guessing, and cannot say *why* a frame was late. On Android 12+ the Perfetto data source `android.surfaceflinger.frametimeline` gives expected and actual timelines with jank classification per frame, over adb, without root, with no polling gap. Make it the primary source and keep `--latency` as the fallback, recording which one was used. [expertise, medium-high]
- **Persist the capture's own facts (high).** Write `overruns` with timestamps, layer changes, warnings, the kit's git commit and a rules version into `run.json`/`capture.json`, so `summarise_dir` is a pure function of the folder. Today the kit is `__version__ = "0.1.0"` forever (`__init__.py:6`; heatlog.py has 11 commits, the floor rule changed on 4 Dec) and no run records which rules judged it. [verified at source]
- **Typed contracts (medium).** Readings, summaries, verdicts and findings are untyped dicts passed through six modules; 48 mypy errors. TypedDict/dataclasses for `Reading`, `Sample`, `Summary`, `FloorVerdict` and a schema version in `summary.json`. [verified at source]
- **Separate policy from prose (medium).** `heatlog.analyze` (447 lines, cyclomatic 82) decides the verdict and writes English sentences with menu paths in the same branches; `heat.judge` (120 lines), `winediag.analyze` (136), `routes.select` (94) follow the same pattern. Rules should return structured findings (`code`, `severity`, numbers); a renderer turns them into the owner's words. That makes the rules testable without asserting on prose (several tests assert phrases such as "run A", `test_auto_settings_log.py:28-30`). [verified at source]
- **One CLI, two products (medium).** `cli.py` (1,265 lines; `build_parser` 267 lines) hosts the device kit and the knowledge-base tooling (`chain`, `index`, `queue`, `prep`, `audit`). Split `chain` into its own entry point/package; the device kit's dependency surface and the research graph's evolve at different speeds. [verified at source]
- **Duplicated parsing.** `_sections` is identical in `bench.py:106` and `heat.py:45`; the BOM decoder is pasted twice in `cli.py:823` and `cli.py:883`; there are three PII detectors (`log.redact`, `winediag.redact`, `prep.PRIVATE`) with different coverage. [verified at source]
- **A/B statistics (medium).** `compare` uses medians of 2-3 runs per arm, an IQR of 2-3 values and a fixed 5 % threshold. No per-metric direction, no confidence interval, no minimum detectable effect from `repeat`'s measured spread. With 3 runs per arm a bootstrap or exact permutation interval on the per-run medians, plus the direction table, is cheap. [verified at source]

---

## 2. Testing (63)

### Strengths

1. **Edge-case-heavy tests where the domain is hardest.** `test_heat.py` (1,027 lines, 64 tests) covers torn log lines, unreadable sensors (0, -1, nan), overridden thermal status, two launches in one log, UTF-16 logs, charger states, ceilings matched by cluster top clock, cut-off adb readings. `test_winediag.py` checks that tokens, Steam IDs, nicknames and other apps' logcat lines never leave the folder (`test_winediag.py:90-100`, `215-238`). [verified at source]
2. **Fakes instead of a phone.** `helpers.FakeAdb` and synthetic PE/ELF/GameCube/N64/APK builders (`kit/tests/helpers.py`) let every classifier and importer path run with no game material; `test_bench_run.py` drives the real threaded bench for ~4 s against a simulated phone. [verified at source]
3. **The pool's pipeline test is exemplary**: a local fake web plays GitHub, Forgejo, GitLab, Samsung's FOTA server, Steam, feeds and pages through four scenarios (baseline, every change at once, no change, lost work folder) (`kit/pool/README.md` "Tests"; 28 tests, 83 %). [verified at source, ran]
4. **The C probe is tested for its real claim**: CI sets `vm.max_map_count` to two values and requires the probe to find each exactly (`kit-tests.yml:79-94`); the SHA-256 ARMv8 path is built and checked on arm64 and x86 with gcc and clang (`f7-proton-wine.yml:39-71`). [verified at source]
5. **Banana Native's upstream tests run on base and on the patched tree**, so a failure is attributed to a pick only if the base passed (`banana-native-f7.yml:254-309`). That is a genuinely senior idea. [verified at source]

### Errors

1. **The suite is green while the bench has the bugs above.** Branch coverage shows the frame loop's overrun and idle paths never execute (`bench.py` lines 261-264, 292-308 uncovered) and `compare` is tested only on a higher-is-better metric. A green suite here overstates the harness's correctness. [verified, coverage run]
2. **"183 tests pass" in STATE.md is stale (204 today), and it is the only health signal the project quotes.** CI on session branches failed 36 of the last 56 Kit-tests runs. [verified, gh run list]

### Gaps

- **Golden tests on the real phone logs (high).** Five Fold 7 logs sit in `research/12-fold7-heat-fix/logs/` and `f7 heat log` reads them (I ran it: HOT, HOT, WARM, HOT, WARM). No test pins those verdicts and key numbers, so a heatlog change (11 commits in 5 days) can silently flip the verdict on real data. Add snapshot tests over the committed logs (after the privacy scrub). [verified]
- **Fault injection for the capture loop (high).** A scripted fake SurfaceFlinger with pause, resume, layer switch, overrun at 120 fps, adb timeouts, logcat death. Each bug in section 1 would have been caught. [verified by the reproductions]
- **Property-based and fuzz tests for parsers (medium).** `parse_latency`, `parse_thermalservice`, `heatlog.parse`, `maps.parse`, `winediag.parse_event` take untrusted, version-varying text; Hypothesis with "never raises, monotone timestamps, idempotent re-parse" invariants is the standard. [expertise, high]
- **Real `adb` wrapper untested (medium).** `adb.py` is at 27 % branch coverage: timeouts, FileNotFoundError, `unauthorized` hints and the raw-on-failure path never run. A fake `adb` executable on PATH would cover it. [verified]
- **Content checks and code tests are one suite (medium).** `test_chain.py:49-117` and `test_chainindex.py` validate the live research tree (budgets, links, labels, index freshness), so a research edit turns "Kit tests" red. Run content lint as its own job with its own name so red means one thing. [verified]
- **No type checking, lint or coverage gate in CI; no test for `banana/scripts/*.py`** (including `sign_apk_v2.py`, which signs the owner's release builds and is never exercised anywhere) or for `expert/tools/check_anchors.py`. [verified]
- **Network in CI tests.** `steam-cdkey --check` talks to Steam and runs on every push under `research/**` (the job has no path filter of its own); the source-pool smoke job crawls live sites on every PR. Both are flake sources unrelated to the change. [verified at source]

---

## 3. CI/CD and build reproducibility (60)

### Strengths

1. **Upstream inputs pinned by commit and verified.** `banana/pins.env` pins `BASE_COMMIT` and the job fails if the tag moved (`banana-native-f7.yml:54`); the official APK used as the stage is checked against a pinned SHA-256 (`:64-65`); picks are SHAs (`banana/picks.tsv`); GameNative and proton-wine default to full SHAs; the Wine package records base, patched tree, prefix-pack commit, repo commit and run URL in `build-info.txt` (`f7-proton-wine.yml:346-354`). [verified at source]
2. **Output checks that matter**: package name, label, target SDK, native code, signer, presence of each game host library and of every new env switch string in the binary, unchanged stage libraries, pack-fit check (`banana-native-f7.yml:114-144`); install-beside-the-official-app check on an emulator (`f7-install-check.yml`); proof the Wine patches are in the binaries (`f7-proton-wine.yml:292-318`). [verified at source]
3. **Least privilege mostly right**: `contents: read` at the top of most workflows; the Wine workflow grants `contents: write` only to the release job (`f7-proton-wine.yml:32-33`, `377-378`); user inputs are passed through `env:` and validated in `apk-inspect.yml:110-113` and `f7-install-check.yml:47-51`. [verified at source]
4. **Resilience**: retries with back-off on fetches and Maven 429s, `pipefail` with a comment explaining the green-but-broken build it fixed (`gamenative-f7.yml:100-112`), apt mirror fallback, ccache, `if: always()` log artifacts. [verified at source]

### Errors

1. **CI is red most of the time and nobody measures it.** 36/56 Kit-tests runs failed in ~26 hours, all on session branches, mostly for Python 3.9 incompatibilities (PEP 701 f-strings; `Path.write_text(newline=)`) and Windows path separators. Agents write 3.12+ code and learn from CI after pushing. [verified, gh run list/view]
2. **The hand-over ref races.** `banana-native-f7.yml` runs on push to `banana/**` on any branch (`:15-17`), has no concurrency group, and force-pushes `refs/builds/banana-f7` (`:153`). Whichever branch pushed last owns the APK the signing session fetches; the commit message records `github.sha` but not the branch. [verified at source]
3. **Bot commits land on working branches.** `chain-prep.yml` triggers on pushes to `research/**`, `chain/**` and more on any branch and pushes a commit back to that branch (`:9-14`, `:55-60`), so an agent's next push is often non-fast-forward; and commits made with `GITHUB_TOKEN` do not trigger `kit-tests`, so the generated files are only checked by the job's own three test modules. [verified at source; expertise, high, on GITHUB_TOKEN not triggering workflows]

### Gaps

- **Actions pinned by tag, not SHA (medium-high)**: 56 `uses:` lines; every external one is a tag (`@v4`, `@v5`, `@v2`, `@stable`), including third-party `reactivecircus/android-emulator-runner@v2`, `gradle/actions/setup-gradle@v4` and `dtolnay/rust-toolchain@stable`. No Dependabot config. [verified, `grep uses:`]
- **Unverified downloads (medium)**: NDK r27d, llvm-mingw (twice), termuxfs and the prefix pack are fetched with `wget` and no checksum (`f7-proton-wine.yml:94, 193, 208, 225, 325`); the Colab notebook pipes `micromamba/latest` into `tar` (`kit/colab/banana-pack.ipynb`). Release assets are mutable; caches keyed by name (`android-ndk-r27d`) persist whatever was first downloaded. [verified at source]
- **Floating toolchains (medium)**: `ubuntu-latest`, `rust-toolchain@stable`, Temurin "17"/"21" (any patch), runner CMake; `ntsync-android` by mutable tag `v0.2.0`. No build was ever done twice to compare outputs. [verified at source]
- **No provenance (medium)**: public prereleases (`.wcp`, probe) and hand-over APKs carry SHA256SUMS but no `actions/attest-build-provenance` attestation linking artifact to workflow run and commit; with GPL-3.0 APKs that also lack a published corresponding-source archive (STATE open item 11). [verified at source; expertise, high]
- **Run results carry no code version** (section 1, "persist the capture's own facts"). [verified]
- **Python 3.9 floor (medium)**: Python 3.9 reached end of life in October 2025 and ChromeOS Linux (Debian 12) ships 3.11; the floor buys nothing for the owner and causes the most common CI failure. Move to 3.11, or add `ruff --target-version py39` / `vermin` as a pre-push check that agents run locally. [expertise, high; verified CI failure causes]

---

## 4. Security, supply chain and privacy (50)

### Strengths

1. **Signing key kept off GitHub** by design: CI signs only with a debug key and hands the APK over on a ref outside branches (`banana-native-f7.yml:146-153`, `gamenative-f7.yml:134-144`); the CD-key tool stores no token and nulls the password after use (`kit/tools/steam-cdkey/cdkey.js:161-163`). [verified at source]
2. **Redaction exists and is tested**: device serials learned from adb, e-mail, IPv4 (with a version-string heuristic), MAC, SSID, account names, home path (`log.py:225-255`); winediag adds tokens, JWTs, bearer headers, Steam IDs and sign-in links and keeps only GameNative's logcat lines (`winediag.py:36-60`, tests at `test_winediag.py:90-100`, `215-238`). Committed phone logs show manual scrubbing (`signer [removed]`, `<game file>.nup`). [verified at source]
3. **Repository privacy rules are explicit** (CLAUDE.md, STATE "Privacy"), a history rewrite was done when a leak was found, and `prep.PRIVATE` checks staged lines for zones, clock times, e-mail, home paths and serials (`prep.py:28-35`). [verified at source]

### Errors

1. **The kit writes the local UTC offset into every log record and the redacted bundle keeps it.** `_now()` returns `datetime.now().astimezone().isoformat()` (`log.py:43-44`), used for `session.json` and every `actions.jsonl` line; `redact()` never touches it. Reproduced with `a test time zone (`TZ` set to one west of UTC)`: the bundle's `session.json` still reads `"started" with its offset`. CLAUDE.md lists time zones as personal details. Severity: **medium**. [verified, reproduced]
2. **`f7 bundle` uses the weaker redactor.** `cmd_bundle` → `log.bundle` → `log.redact` (`cli.py:639`, `log.py:258-285`), not `winediag.redact`, while a bench session holds the *full* logcat of all apps (`bench.py:337`, buffers main, system, crash, events; capped at 200 MB). Tokens, tickets, Steam IDs and other apps' messages pass through; the README only says "review a bundle before posting it". Severity: **medium**. [verified at source]
3. **Raw dumps that identify the owner are kept and bundled unredacted.** `doctor` saves every probe raw, including `pm list packages` (the whole installed-app list; `doctor.py:91-97`), and `library shortcuts` saves the whole `dumpsys shortcut` (`cli.py:587-588`), which on Android 11+ holds conversation shortcuts named after people in messaging apps. Severity: **medium**. [verified at source; expertise, high, on conversation shortcuts]
4. **A credential-handling tool with no lockfile, on purpose.** `kit/tools/steam-cdkey` takes the owner's Steam password or a QR sign-in, depends on `steam-user ^5.3.0`, `steam-session ^1.9.4` and `qrcode-terminal ^0.12.0` (`package.json`), and `.gitignore:9` ignores `package-lock.json`. Every `npm install` resolves whatever versions (and transitive packages, with install scripts) exist that day. Severity: **high** for the account the project's GTA V plan depends on. Fix: commit the lockfile, `npm ci --ignore-scripts`, pin exact versions. [verified at source]
5. **A write-scoped token sits on disk while third-party build code runs.** `banana-native-f7.yml` and `gamenative-f7.yml` grant `contents: write` workflow-wide (`:20-21`, `:30-31`), check out with the default `persist-credentials: true`, then run upstream Gradle/CMake builds and upstream `scripts/fetch_online_deps.py` (`banana-native-f7.yml:86-89`) with the token in `compiler/.git/config` and the keystore secret decoded into `~/.android/`. Pinned commits limit but do not remove the risk (Gradle plugins and Maven dependencies resolve at build time). Split into a read-only build job and a write-only hand-over job, and set `persist-credentials: false`. Severity: **medium-high**. [verified at source; expertise, high, on checkout behaviour]
6. **Expression interpolation into shell.** `${{ inputs.upstream_ref }}` (`gamenative-f7.yml:53`, `:143`), `${{ inputs.since_hours }}` (`kit-watch.yml:42`) and `${{ github.event.workflow_run.head_branch }}` (`chain-prep.yml:55`) are pasted into bash. The first two need write access to dispatch; the third comes from a `workflow_run` of "Source pool", which also runs on fork pull requests, and git allows `$`, `;`, `|` and quotes in branch names. It is mitigated today only because the preceding checkout of that ref fails for a fork branch. Pass all three through `env:`. Severity: **medium** (pattern), low (exploitability now). [verified at source; expertise, high]
7. **The owner's release key is handled in AI cloud sessions with a home-made signer.** Hand-over APKs are "signed by the session that holds the key" with `banana/scripts/sign_apk_v2.py` (`kit/gamenative/README.md:28`, `research/STALE-FIXED.md:397`). I checked the signer against the v2 block format and it looks right, but it is v2-only (no v3, so no key-rotation lineage is possible later), never verifies its output, has no test, and the key's custody (where it lives, who can read it, the storepass) is written down nowhere. `apksigner sign --alignment-preserved` does the same job with a maintained tool. Severity: **medium-high**. [verified at source; expertise, medium, on the apksigner flag]

### Gaps

- **No automated secret/PII scan (high).** No gitleaks/trufflehog, no repo-wide run of `prep.PRIVATE` over tracked files, no check of commit metadata. 40 of 259 commits carry a non-UTC offset in their dates today (`git log --format=%ad`; acknowledged in STATE "Privacy"), and `chain-inbox/2026-12-04-fold7-runs/timeline.tsv` has a "local time" column by design while `prep.PRIVATE`'s clock pattern needs a date before the time (so "at 01:28" in `data.md:17` passes). A pre-commit hook that sets `TZ=UTC` for git and a CI job that runs one shared detector over every tracked file and every new commit header are the minimum. The audit asked for this (01, §5); this sharpens it with the kit's own leaks. [verified]
- **One redaction module (medium).** Merge `log.redact`, `winediag.redact` and `prep.PRIVATE` into one module with one test corpus; bundle with the strongest; filter bench logcat to the game's uid (`logcat --uid`) plus system lines. [verified; expertise, medium, on `--uid`]
- **Forward risk (medium).** The hand-over prompt plans an LLM "stager" and "judge" with repository write access, fed by text the source pool crawls from the web (`handoff/2026-12-04-judge/PROMPT.md:9-19`; a "Chain judge" workflow already runs on GitHub, 6 of 7 runs failed). That is a prompt-injection path from any crawled page into commits. Keep the model's output in an artifact or a PR, never a direct push. [verified at source and gh run list]

---

## 5. Maintainability (57)

### Strengths

1. **Docstrings are unusually good**: every module opens with what it does, what it reads, and where the rules come from (`bench.py:1-15`, `heat.py:1-12`, `chainindex.py:1-17`, `stats.py:91-104` documents the 4 Dec rule change in the function it changed). [verified at source]
2. **Clean at the pyflakes level** (no unused imports or names across f7kit, the pool, banana/scripts and the tests), consistent style, broad excepts only at three justified boundaries, each with a `noqa` and a reason. [verified, ruff]
3. **User documentation is complete**: commands, exit codes, a symptom → action table, file layout of a run (`kit/README.md:80-163`). [verified at source]

### Errors

1. **Version never moves**: `0.1.0` since the start, while the floor rule, the heat rules and the CLI changed daily (section 1). [verified]
2. **Stale health claims**: STATE's "183 tests pass (23 check the chain)" (actual 204); the `.wcp` description still lists three patches while twelve are applied (`f7-proton-wine.yml:333`). [verified at source]

### Gaps

- **Function and module size**: 15 functions over 80 lines; `heatlog.analyze` 447 lines, `cli.build_parser` 267, `registry.load` 218, `forge.crawl_repo` 203, `heatlog.parse` 155, `doctor.run` 154. Each is the center of a fast-changing area. [verified, AST scan]
- **No developer documentation**: no module map, no data-format specs for run folders (`run.json`, `frames.csv`, `samples.jsonl`, `summary.json`), no schema versions, no CHANGELOG for the kit. [verified]
- **History hygiene**: 259 commits in five days, ~610 k inserted lines, all authored as "Claude" or the bot; 172 of 259 subjects exceed 72 characters; single commits of 249 files / 34 k lines; merges resolved as "STATE.md kept; its facts go to the chain inbox". `git bisect` and review are impractical at this granularity; nobody human can review at this rate, so the tests and CI gates are the only reviewer, which makes their gaps above more serious. [verified, git log]
- **Coupled generated files**: 50 `CHAIN-INDEX.md`/`CHAIN-QUEUE.json` files and `research/pool/data/*.json` are committed and rewritten by bots on working branches. Defensible as agent memory, but it multiplies merge conflicts; generate on demand or publish to a separate ref. [verified]

---

## Priority list (what I would do first)

1. Fix the bench data path: persist overruns (timestamped), layer switches and the kit commit in the run folder; stop re-adding history after an idle re-find; ignore a trailing partial minute; give `compare` a direction per metric. Add fault-injection tests for each. (Section 1, errors 1-5.)
2. Route `--cool-to` in bench/ab/repeat through `heat.wait` so every harness enforces the same start rule.
3. Commit a lockfile for `steam-cdkey` and install with `npm ci --ignore-scripts`.
4. Split build and hand-over jobs (read-only build, `persist-credentials: false`), add concurrency groups, pin actions by SHA, add Dependabot, verify every download by hash, add build-provenance attestations.
5. One shared redactor (UTC offsets, tokens, package lists, shortcut dumps), one CI privacy scan over tracked files and commit headers, a pre-commit `TZ=UTC`.
6. Golden tests on the committed Fold 7 logs; split content lint from unit tests; add mypy and ruff (with a target version) to CI; raise the Python floor to 3.11.
7. Write down the release key's custody and move signing to `apksigner` (v2+v3), with a verify step.
8. Consider Perfetto FrameTimeline as the frame source before the first 30-minute floor run on the phone.

## What the project's own audit and exam missed or rated too generously

- The audit of 3 Dec checked chain lines against sources, the kit and the workflows, and the exam tests the chain's knowledge; **neither tested the kit's measurement logic**. None of the five bench/stats bugs above appears in `audit/2026-12-03/` (I searched for `f7kit`, `stats.py`, `bench.py`, `workflow`). The audit's kit findings are about readiness and defaults (00-mechanical: no reader for GameNative's export, no Enhanced manifest, the 10-minute default), not correctness. *(5 Dec: `chain verify` now runs the kit's code on made-up inputs: V11 the floor verdict; V12 and V13 confirm two of the five bugs (the compare direction, the report's lost overruns), still unfixed (fix queue item 2); V14 the time zone below.)*
- The audit's privacy finding (01-routes-ports-build.md, §5: "no test or workflow looks for game files or personal details") is right but incomplete: **the kit itself writes the time zone into every log record and its "redacted" bundle keeps it**, the bundle uses the weaker of two redactors, and raw package lists and shortcut dumps go into bundles.
- **Workflow security was not audited at all**: tag-pinned actions, persisted write tokens during third-party builds, expression injection, the racing hand-over ref, the lockfile-less credential tool.
- **Health signals are rated too generously.** STATE presents "183 tests pass" as kit health; the real numbers are 204 tests, 80 % line / 78 % branch coverage with the riskiest paths uncovered, 48 mypy errors, and 36 of 56 recent CI runs red on the branches where work happens.
- The exam (52 questions) has no engineering discipline, so nothing in the project's quality loop would catch a wrong A/B winner or a VOID run reported as STRICT. *(5 Dec: the fresh set adds two engineering questions ([questions-2.md](../../chain/exam/questions-2.md), section 14).)*

## Reproduction scripts

- overruns: `f7 report` drops overruns (void → strict).
- idle re-find: duplicate frames and backward time after an idle re-find.
- Inline checks run during the review: `stats.compare` on stdev (B with 3× the stdev "wins"); `floor_test` with a 1.5-s final stub (STRICT → PRACTICAL); `a test time zone (`TZ` set to one west of UTC)` session then `log.bundle` (offset survives).
