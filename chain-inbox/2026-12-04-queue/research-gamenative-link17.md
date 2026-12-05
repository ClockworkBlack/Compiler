# research/gamenative, link 17: GameNative's audio drivers

> **Slice:** `research-gamenative-link17` · **Prefix:** `YN` · **Sections:** 1 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 1 data lines
>
> **Folded into the chain on 5 Dec 2026:** YND1 is chain D22.28, YNO1 is O22.6.

The chain holds the audio default (PulseAudio, GNAudio from 1.4.2, D17.2); this section adds what GNAudio is and its limits. Its CPU saving is unmeasured anywhere, so it is an A/B candidate for a CPU-bound game, not a setting.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 4. Sound | [gamenative/04](../../research/gamenative/04-features-and-settings.md), section 4 | YND1, YNO1 | D17.2, D16.3, D16.6 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| YND1 | GameNative's **Audio Driver** (Edit container › General) offers ALSA, PulseAudio (the default) and, from 1.4.2, **GNAudio** (#2476): an in-process ALSA plugin with "pulseaudio equivalent features and lower cpu usage", its own **Low latency** switch (off by default), Bionic containers only, no microphone. How much CPU or heat it saves is not measured anywhere. | [doc]; [inferred] (the heat) | report | [gamenative/04](../../research/gamenative/04-features-and-settings.md), section 4 | link 17; adds to D17.2; not in 1.4.1, which the GTA V tests keep (C16.1) |

## Logic

None.

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| YNO1 | Whether GNAudio lowers CPU use or heat against PulseAudio in a CPU-bound game | One cool-start A/B at a 30 cap on GameNative 1.4.2 or later, `f7 bench` verdict and battery temperature | A game that reaches play; a GameNative build with #2476 | Whether the audio driver is a heat lever |

## Corrections found

None.
