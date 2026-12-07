# research/fps, link 17: GTA V's in-game settings, scaling, and Banana Native's memory settings

> A frozen copy of the rows below, taken on 6 Dec 2026 so that folds running at the same time do not move them. The slice's meta block and notes are in `chain-inbox/2026-12-04-queue/research-fps-link17.md`.

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| YED4 | **Normal** is the lowest level of GTA V's eight quality drop-downs (Shader, Shadow, Texture, Water, Particles, Reflection, Post FX, Grass), and **Tessellation** also has Off, so "Normal preset" and "everything lowest" differ only in the sliders and toggles; DirectX 11 ran faster than 10 and 10.1 on PC (NVIDIA, 2015). | [doc]; [other] (PC) | repo | [fps/04](../../../../../research/fps/04-gta-v-in-gamenative.md), section 6; [fps/01](../../../../../research/fps/01-action-plan.md), section 3.3; `research/fps/notes/verification/gtav-settings.verify.md`, gtav-settings-16 | link 17; refines S17.33 ("Normal or lower") |
| YED6 | DroidPlay Core's render scale on a bare Galaxy S25 Edge beyond D7.4: at 100 % three development hosts ran 24.9, 21.0 and 25.6 fps from a cold start (the third with the GPU capped at 832–734 MHz from the first minutes); at 75 % 24.9, 29.2 and 28.1. A warm phone (12 Nov 2026, one run per level) ran 100 / 85 / 75 / 65 % at 20.4 / 19.9 / 20.6 / 20.7 fps with GPU clock medians of 734 / 525 / 607 / 566 MHz. Banana Native's default scene (about 960x540) is already near DroidPlay Core's 65 % step. | [8E] (Galaxy S25 Edge); [inferred] (the size comparison) | report | [fps/05](../../../../../research/fps/05-frame-pacing-frame-generation-upscaling.md), section 6 | link 18; with D7.4: a lower render scale helped only on a cool phone; warm, the clock cap set the rate whatever the scale |
