# The DirectX 12 probe's tile test, 5 December 2026, staged for the chain

The grading of 4 Dec found that the probe only created reserved resources (GRD7, GRL5) and asked for a build that maps a tile (GRO3; its fix queue, item 8). The session of 5 Dec added that test to the probe and made Enhanced's driver stop rule use it. It has not run on the phone: the line below says what the code does, and what a run decides. Links 8, 12 and 15 are at or near their byte limits, so it waits here; fold it in with GRD7, GRL5 and GRO3, and replace it by the run's result once there is one. The session compiled the probe with the workflow's flags (`-Wall -Wextra -Werror`) and checked each method index against the D3D12 headers; it did not run it.

IDs use a T prefix (TD data) so they cannot collide with the chain's.

## Data

| ID | Data | Label | Source | Belongs to |
|---|---|---|---|---|
