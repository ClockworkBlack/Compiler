// wavecheck.hlsl: the DirectX 12 probe's wave-operation check (f7d3d12probe.c, "wave check").
//
// Every thread writes what it saw to its own 20-word record (layout: f7d3d12probe.c, enum W_*);
// the probe recomputes each value on the CPU and counts the threads that disagree. Four wave operations, each run twice: once with
// the whole wave active, and once in a branch that only two lanes in three take (lane % 3 != 0),
// as real shaders run them, so a driver that gets the active-lane mask wrong shows up too:
//
//   WaveActiveSum      the sum of v over the active lanes
//   WavePrefixSum      the sum of v over the active lanes below this one
//   WaveActiveBallot   one bit per active lane, as four 32-bit words (lanes 0-127)
//   WaveReadLaneAt     v of one lane, the same lane for every thread: the last lane of the
//                      wave, or in the branch the highest active lane (found from the ballot)
//
// Built by the workflow .github/workflows/f7-proton-wine.yml with DXC three times: shader model
// 6.0 with no wave size (the driver picks it, as for a game), and 6.6 with [WaveSize(64)] and
// [WaveSize(128)] (-D WAVE_SIZE=64 or 128), which ask vkd3d-proton for that subgroup size.
// The root signature is inside the shader, so the probe needs no serializer.
//
// Copyright 2026 The Compiler project authors. LGPL 2.1 or later, as Wine.

#define RS "UAV(u0)"
#define WORDS 20
#define NONE 0xffffffffu

RWByteAddressBuffer records : register(u0);

uint highest_lane(uint4 ballot)
{
    if (ballot.w) return 96 + firstbithigh(ballot.w);
    if (ballot.z) return 64 + firstbithigh(ballot.z);
    if (ballot.y) return 32 + firstbithigh(ballot.y);
    return firstbithigh(ballot.x);
}

[RootSignature(RS)]
#ifdef WAVE_SIZE
[WaveSize(WAVE_SIZE)]
#endif
[numthreads(256, 1, 1)]
void main(uint3 dtid : SV_DispatchThreadID, uint gi : SV_GroupIndex)
{
    uint lane = WaveGetLaneIndex();
    uint v = dtid.x * 3 + 1;
    uint base = dtid.x * WORDS * 4;
    uint4 ballot = WaveActiveBallot(true);
    uint last = WaveGetLaneCount() - 1;

    records.Store4(base, uint4(lane, WaveGetLaneCount(), gi, v));
    records.Store2(base + 16, uint2(WaveActiveSum(v), WavePrefixSum(v)));
    records.Store4(base + 24, ballot);
    records.Store(base + 40, WaveReadLaneAt(v, last));

    uint4 split = uint4(NONE, NONE, NONE, NONE);
    uint3 split_values = uint3(NONE, NONE, NONE);
    if (lane % 3 != 0)
    {
        split = WaveActiveBallot(true);
        split_values = uint3(WaveActiveSum(v), WavePrefixSum(v), WaveReadLaneAt(v, highest_lane(split)));
    }
    records.Store2(base + 44, split_values.xy);
    records.Store4(base + 52, split);
    records.Store(base + 68, split_values.z);
    records.Store(base + 72, lane % 3 != 0 ? 1u : 0u);
    records.Store(base + 76, 0x57415645u); // "WAVE": the thread ran
}
