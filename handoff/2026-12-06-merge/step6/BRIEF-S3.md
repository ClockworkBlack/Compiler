# Brief addendum: step 7's second look (batches S3-01 to S3-26)

Read [BRIEF.md](BRIEF.md), then [BRIEF-S.md](BRIEF-S.md); this page changes only what it names.

- **Why.** In 26 of step 7's batches the checker passed a row that had been changed on purpose: small digit changes in dates, section numbers, line numbers and counts. So the other rows those checkers passed get a second, closer look. Each S3 batch holds the rows one such checker marked ok, less the planted rows: **your batch has no planted rows**, and every row is the chain's own text as it stood when the batch was built (`tools/build_batches_s3.py`).
- **Read every figure at its source**: each number, date, version, section number, line number, commit and ID in the row, one by one, against the cited report section, log, manifest, kit code or tree. The first checker missed exactly these.
- **Your batch** is `batch-S3-<nn>.tsv`; your output folder is `out-S3-<nn>/` (rows.tsv as BRIEF.md says; scratch in its `tmp/`). Do not open `out-S2-*` or any file BRIEF-S.md lists: the first verdicts must not steer yours.
- **Sources this container lacks** (GameNative, Banana Native, AOSP, the Samsung kernel): read public pages and code read-only where the network allows (`curl`, or a shallow clone into your `tmp/`; no `gh api` on other repositories); else mark the row `unsure` and say what you tried.
