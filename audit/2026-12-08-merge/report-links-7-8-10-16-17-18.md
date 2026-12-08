# Links 7, 8, 10, 16, 17 and 18: our lines ported onto the base lineage (8 Dec)

**Result:** of our 95 new lines, the base already held 63 (mostly in its link 20, measurement, in link 13 and on its own pages of these links); 30 were ported (as 32 lines), 2 conflicts went to the base. Of the 158 older lines we had changed, 54 edits were ported, 46 were already the same, 5 conflicts went to the base and 53 were dropped (30 only turned a Source cell into a link). Mapping: [map-links-7-8-10-16-17-18.tsv](map-links-7-8-10-16-17-18.tsv). (Written by the orchestrator from the agent's report.)

| Link | New IDs | Page |
|---|---|---|
| 7 | D7.200–D7.203, L7.67–L7.74, C7.10, O7.10 | `chain/07-thirty-fps-floor.4.md` |
| 8 | D8.80, L8.26 | `chain/08-gta-v-on-the-phone.2.md` |
| 10 | none: the base held every new line | — |
| 16 | D16.109–D16.112, L16.30, C16.12, B16.12, O16.11 | `chain/16-gamenative-app.2.md` |
| 17 | D17.106, L17.20–L17.22, S17.34, S17.35, O17.16, O17.17 | `chain/17-gamenative-settings.2.md` |
| 18 | D18.403, O18.26 | `chain/18-banana-native.6.md` |

- Our D16.52 and D16.55 (GameNative 1.4.2) map to the base's D16.108; what it lacked went in as D16.109 and D16.110.
- Our C7.10 (report a frame's parts first) is the base's C20.10; our C7.11 (block bootstrap, sample sizes) the base's C20.12; our C7.12 (forecast a scene against every line it must clear) is the new C7.10.
- L7.73 and L7.74 carry two edits the full first page could not take: stop Enhanced only under about 37 fps, not 43 (audit of 4 Dec); L7.16's clock line recomputed to 670–700 MHz.
- Same ID, same fact on both sides by chance: D10.57, D17.50, L18.19, O18.9.
- Other owners' Fold 7s are labelled [F7-other] (D7.200, D8.80).

## How edits to old lines went in
First pages were at their 4 KB reserve (link 7 had 325 bytes, link 18 193), so most edits are a short "Refined by X." mark. Three lines got a "Partly replaced by X. Was: ..." head: D8.48 (by D8.80, L8.26: other owners' Fold 7s have started Enhanced), D10.48 (by D10.55: leave RAM Plus at its default), C16.2 (by C16.12: the F7 build on 1.4.2 is needed, not optional). Our full "Replaced by" marks were softened to "Partly replaced" so nothing resting on those lines breaks. Short text went into L7.7 (the 35.0 ms line becomes the 33.3 ms slot), L10.2 (a build of the same binary can be reflashed), C17.1 and S17.6 (Legacy's container is still in its launcher-diagnosis state), O16.1, O17.6 and O17.10 (steps added).

## Conflicts
1. **Frame rates sitting on whole refreshes** (our D7.40, L7.29): the base wins. Its D20.53 and L20.21, from the 5 Dec model pass over the same 4 Dec logs, found 57–72 frames a window and long frames no nearer refresh multiples than chance.
2. **The F7 source archive** (our L18.16, C18.6, B18.1): the base wins. Its B18.1 records the owner's choice of 8 Dec: the pointer route, changes as patches, the tree's archive only by hand.
3. **B16.4:** the base wins; it already says "rebase at or after #2562", which `5e5103b` meets; C16.12 names the commit.
4. **O17.2:** the base wins; it extended it with D20.68's newer adb reads.
Merged rather than overruled: render scale (our L7.36, now L7.67, weighing the base's D3.67 and D5.420: resolution is no lever in Banana Native) and O18.26 (our O18.10, now checking #846 against build 5's PR #710 pick, D18.46).

## The base's staged lines these cover (in `chain-inbox/pool/`, rewritten by `chain prep`)
PD57, PD58, PD231, PD232 (Banana Native #845, #846) → D18.403, O18.26; PD74 (GameNative #2567) → D17.106; PD81, PD152 (Enhanced telemetry, 5–6 Dec) → D8.80; PD263, PD82, PD153, PD264 → D7.200; PD265 (v1.4.2) → D16.108 plus D16.109–D16.112.

No cited source is missing. The tightest page is `chain/07-thirty-fps-floor.md`, about 146 bytes under its limit before the placeholders are substituted.
