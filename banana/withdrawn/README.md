# Withdrawn Banana Native F7 patches

Patches that were in an F7 build and are no longer applied. They stay here, unchanged, because the chain and the reports cite them; the build applies only `../patches/*.patch`.

| Patch | In builds | Withdrawn | Why | Replaced by |
|---|---|---|---|---|
| [0005](0005-Banana-Native-F7-the-GPU-clock-floor-follows-the-fra.patch): the GPU clock floor follows the frame on a host-DCVS kernel | 3 and 4 | 4 Dec 2026 | Its floor sat at 100 % (the highest clock the system allows) in every play window of the Fold 7 runs of 3–4 Dec [F7], because the span it judges includes the CPU's recording, as upstream's issue #683 found on other phones. In the village the GPU was busy only about 58 % of each frame [F7] | Upstream PR #710 (merged 30 Nov 2026), picked in [`../picks.tsv`](../picks.tsv): the floor off by default on this kernel, Keep GPU clock up turns it on |
