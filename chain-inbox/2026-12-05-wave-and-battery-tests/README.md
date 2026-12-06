# Staged: the probe's wave check and the battery on the pace line (5 Dec 2026)

Two tests built on 5 Dec, neither run on the phone yet. The lines are desk facts about our own code; the open items say what each run decides. Prefix `BW` (renamed from `WB` at the merge, 5 Dec: the 4 Dec queue uses `WB`).

Checked: the probe's C code builds with MinGW-w64 gcc 13 and `-Werror` (with and without the shader header); its CPU checker was run on a Linux host against simulated GPU results (right at 32, 64 and 128 lanes; it caught a lost upper ballot word, a wrong sum in the branch and a thread that did not run). The shader is compiled only in the workflow (DXC was not run in the session), so the first workflow run is the shader's first compile. Patch 0016 applies after 0015 (`git am --3way`); its formatter was compiled and run on the host, and the Android build is the workflow's.

## Data

| ID | Data | Label | Source | Belongs to |
|---|---|---|---|---|

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | We expect | It decides |
|---|---|---|---|---|---|
