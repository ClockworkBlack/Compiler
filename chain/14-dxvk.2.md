# Link 14, page 2: DXVK: Direct3D 8 to 11 on Vulkan, what GTA V Legacy runs on, continued

Page 2 of [link 14](14-dxvk.md), whose first page holds the question, what the link rests on and the earlier lines. Lines here continue link 14's numbering (`python3 kit/f7.py chain next 14` gives the next free IDs) and are never moved to another page.

## Data

| ID | Fact | Label | Source |
|---|---|---|---|
| D14.45 | DXVK `6554d58d` (3 Dec 2026, on master, in no release on 5 Dec: v3.2 is of 26 Nov), "Do not link preraster-only pipelines on Turnip" (body: "Seems to crash inside the driver"): on Turnip a pipeline with rasterizer discard (vertex stages only) is no longer linked from its libraries; `createInstance` then builds the optimised pipeline in full at its first use, as without pipeline libraries (D14.11). Other drivers still link it. DXVKs before it, GameNative's 2.4.1-gplasync and 3.1.1 among them, most likely link such pipelines on Turnip too. | [doc]; [inferred] (the older versions) | doitsujin/dxvk at `6554d58d`: `src/dxvk/dxvk_graphics.cpp` lines 1406–1419 (the change) and 1222–1236 (`createInstance`); `git tag --contains` (none); read 5 Dec 2026 |

## Logic

| ID | From | Therefore |
|---|---|---|

## Conclusions

| ID | From | Conclusion | Status |
|---|---|---|---|

## Settings: what can be changed without building anything

| ID | Setting | Where | Effect | State | From |
|---|---|---|---|---|---|

## Builds: what could be made, and what would prove it

| ID | Build | Rests on | Proof | Status |
|---|---|---|---|---|

## Open items: the data still missing

| ID | The missing data | How to get it | Needs | We expect | It decides |
|---|---|---|---|---|---|

## Where the detail is

| ID | Topic | Read | What is there |
|---|---|---|---|
