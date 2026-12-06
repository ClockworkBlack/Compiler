# expert/dxvk, link 14: DXVK's Direct3D 11 mapping, flushes, stubs, DXGI and options, and the Direct3D 9 front end's identity on an Adreno

> A frozen copy of the rows below, taken on 6 Dec 2026 so that folds running at the same time do not move them. The slice's meta block and notes are in `chain-inbox/2026-12-04-queue/expert-dxvk-link14-07.md`.

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| VKL1 | D14.41 and L14.14 should read: 2.5 brought the 48 MiB per-submission throttle with three times that in flight; 3.2 raised the in-flight limit to four times. GameNative's 2.4.1-gplasync predates both, so a GTA V arm on 2.5–3.1.1 stalls the game at 144 MiB of uploads in flight, on 3.2 at 192 MiB. The reasoning of L14.14 (the throttle is a 2.5 change to watch) stands. | VKD3, D14.41, L14.14, D14.22 | link 14; corrects D14.41's figure |
| VKL3 | DXVK versions before 3.2 lack two caps a long GTA V session may need on the phone: the 32-submission limit on the immediate context (f8637768) and the in-flight staging raise (VKD3); a 2.4.1-gplasync session therefore has no bound on queued submissions when the game never presents, as in a loading screen. | VKD3, VFD16, D14.22 | link 14; adds to L14.14 (the 2.4.1 baseline has its own risks, unmeasured) |
