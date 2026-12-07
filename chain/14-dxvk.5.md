# Link 14, page 5: DXVK: Direct3D 8 to 11 on Vulkan, what GTA V Legacy runs on, continued

Page 5 of [link 14](14-dxvk.md), whose first page holds the question, what the link rests on and the earlier lines. Lines here continue link 14's numbering (`python3 kit/f7.py chain next 14` gives the next free IDs) and are never moved to another page.

## Data

| ID | Fact | Label | Source |
|---|---|---|---|

## Logic

| ID | From | Therefore |
|---|---|---|
| L14.46 | D14.311, D14.312, D14.3, L14.2 | A first DXVK 2.7+ or 3.x run on either Adreno driver can fail at the gate where 2.4.1-gplasync passed, on maintenance5 (required from 2.7), depthClipEnable, maintenance6 or load_store_op_none (from 3.0); the info log's "Skipping:" line (2.7+) names it. Other phones' lists show all four for Qualcomm's driver (D14.3), so a refusal is unlikely but must be read, not assumed. Refines L14.2: depthClipEnable is a fourth row 2.4.1 did not require. |
| L14.47 | D14.63, D14.13, D14.15, L14.10, S14.4, D14.43 | S14.4's memory caps change only the adapter description; a game that sizes its streaming from `QueryVideoMemoryInfo()` still sees the live budget on Turnip (4,805 MB in the probe) or the whole heap on Qualcomm's driver. S14.4 can help GTA V only if GTA V reads the description, which is unread; L14.10's "telling the game less" is not guaranteed. Refines L14.10: the cap reaches GTA V only if it sizes from the adapter description. |
| L14.48 | D14.326, D14.327, D14.329, D14.336, D14.337, D17.17, O14.3 | Any `DXVK_CONFIG` typed in GameNative must be under 260 characters, `;`-joined, with no blank inside a value and `True`/`False` for switches; a failure in any of these is silent, so every DXVK_CONFIG run must read "Found config env:" and "Effective configuration:" in the DXGI log. Refines O14.3: the silent ways a typed value can fail, and where to read that it arrived. |
| L14.49 | D14.336, D14.337, D14.338, D14.180, B14.1, S14.1 | The first info log from the phone must be read from both files (adapter and configuration in `<exe>_dxgi.log`, device and feature level in `<exe>_d3d11.log`), with memory sizes taken from the MiB lines, as DXVK at the pin prints heap and budget sizes of 1 GiB or more without zero padding (2.4.1 prints heap sizes in MiB), and Qualcomm's driver version read as 0.800.39. B14.1's parser needs all three rules. Refines B14.1: which file holds which lines, and how to read the sizes and Qualcomm's version. |
| L14.50 | D14.49, L14.26, D14.13, C14.4, O14.6 | A 3.2 arm differs from 2.4.1-gplasync in what GTA V reads as non-local (shared) budget: the full device-local budget on 3.2 against 0 before. If GTA V sizes anything from that segment, memory behaviour can change between arms for this reason alone; read the HUD's memory item in both. Refines O14.6: a 3.2 arm also changes the non-local budget GTA V reads. |
| L14.51 | D11.267, D14.97, D14.92, D14.32, O14.1 | The first info-level DXVK log on the phone answers the gate in one line per Vulkan device: "Found device: … (… <version>)" names the driver the Wrapper exposed, and either nothing or a single "Skipping:" reason follows. A driver missing two required rows shows only the first, so a failed gate on one driver needs a fixed rerun before a second gap is known; B14.2's report check lists every missing row, which DXVK's log does not. Refines B14.2: DXVK's log names one missing row a run, the report check all of them. |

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
