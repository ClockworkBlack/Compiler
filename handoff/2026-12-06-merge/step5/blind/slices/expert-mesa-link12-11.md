# expert/mesa, link 12: Turnip's tests and bisecting, and what each 2026 Mesa release brought the A830

> A frozen copy of the rows below, taken on 6 Dec 2026 so that folds running at the same time do not move them. The slice's meta block and notes are in `chain-inbox/2026-12-04-queue/expert-mesa-link12-11.md`.

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| WUD3 | Mesa's Android dEQP runner pushes test binaries to `/data/deqp` and runs them from `adb shell`; on an unrooted phone such a binary loads the system driver, not an adrenotools package, so dEQP against a Turnip package needs a rooted or development device. | [inferred] | report | [expert/mesa/11](../../../../../expert/mesa/11-debugging-and-testing.md), section 12 | link 12; with D12.3 (no root): the owner cannot run Vulkan conformance tests on Turnip on this phone |
