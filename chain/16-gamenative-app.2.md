# Link 16, page 2: GameNative, the app: builds, defaults, uploads and the F7 patches, continued

Page 2 of [link 16](16-gamenative-app.md), whose first page holds the question, what the link rests on and the earlier lines. Lines here continue link 16's numbering (`python3 kit/f7.py chain next 16` gives the next free IDs) and are never moved to another page.

## Data

| ID | Fact | Label | Source |
|---|---|---|---|
| D16.51 | GameNative's bundled Adreno wrapper archive (the legacy flavour's `graphics_driver/wrapper.tzst`): in v1.4.1 and before #2520 its libadrenotools.so and libhook_impl.so need no libandroid.so; from #2520 (`7a79381e`, 27 Nov; the same file in `c1dc119`, the F7 base, and `f674209`, the 1.4.2 prerelease) both list it as needed. #2562 (`27468b6`, 4 Dec, on master, in no tag on 5 Dec) rebuilds all five archives without it and moves the download list from 20261127 to 20261204: 'A game process cannot load it on Samsung and Xiaomi devices, so the wrapper failed to create a Vulkan instance with a custom driver.' The downloaded wrapper-20261127.tzst itself was out of reach (its server refused this session). | [doc] | utkarshdalal/GameNative at `7a79381e~1`, `7a79381e` and `27468b6`: the archive unpacked as data, `readelf -d` on both libraries; 27468b6's commit message and `graphics_driver_download.json`; read 5 Dec 2026 |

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
