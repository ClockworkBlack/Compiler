# Link 8: GTA V on the phone: the launcher, then activation

**Question.** GTA V Legacy shows "Activation Required" and closes. Is that our stack's fault, and how do we get past it?

**Rests on:** C1.1, C4.4. **Leads to:** [link 9](09-next-data.md).

**Read in full:** [kit/gamenative/README.md](../kit/gamenative/README.md), "Activation Required"; [kit/wine/README.md](../kit/wine/README.md), "Device results" (runs 7001–7013 in order); [kit/wine/ENHANCED.md](../kit/wine/ENHANCED.md); the [upstream reports](../kit/gamenative/upstream-report-gta5-activation.md) (not filed).

## Data

| ID | Fact | Label | Source |
|---|---|---|---|
| D8.1 | GameNative starts the game with its own stand-in for Rockstar's launcher. Rockstar answers the ownership check with 200 and still refuses the title's access token, the same on every start | [F7] | gamenative README |
| D8.2 | A container variable, `STEAMHOST_LAUNCH_PARAMS`, makes Steam start Rockstar's real launcher instead of the stand-in | [F7] | gamenative README |
| D8.3 | Rockstar's service program crashed at start (exit 0xC0000005) on default settings and ran under FEX's Denuvo preset | [F7] | gamenative README, device runs |
| D8.4 | The launcher's window aborts with DXVK (`D3D10CreateDevice1`) and opens with Wine's own Direct3D | [F7] | gamenative README, device runs |
| D8.5 | The service then answered every message with `Last error: 433`. Wine returns 433 when asked for the native image name of a process started with a lowercase drive letter, and the launcher is started as `c:\...` | [F7] | wine README, patch 0001 |
| D8.6 | With patch 0001 the 433 is gone and patch 0003 cut the signature check from 0.3–0.5 s to 152 ms, yet the service still dropped every message | [F7] | wine README, first run |
| D8.7 | Wine gave services a fresh environment with only three FEX variables, so the service ran on FEX defaults: about 4,000 write faults per message, about 450 ms each against the launcher's roughly 500 ms limit | [F7] | wine README, patch 0006 |
| D8.8 | The service answers only under FEX's exact (TSO) memory ordering, and the handshake needs it in the launcher too | [F7] | wine README, patches 0008, 0009 |
| D8.9 | On Wine 7013 the launcher comes up, signs in, and after `GetEntitlementBlock` asks for a Rockstar Activation Code | [F7] | gamenative README, "Answered on 1 December" |
| D8.10 | `steam-cdkey`, signed in to the owning account, got `Fail` from Steam for 271590 (Legacy) and 3240220 (Enhanced) | [F7] | [steam-cdkey](../kit/tools/steam-cdkey/README.md) |
| D8.11 | Others with the same message report that it goes once the game has been started through Steam on a Windows PC | [lead] | gamenative README |
| D8.12 | Enhanced has no CD key entry on Steam; it runs only on DirectX 12 at feature level 12_0; the fix that gets it in-game on ARM is in vkd3d-proton 3.1 (GameNative defaults to 2.14.1); it is a download of about 105 GB | [doc] | ENHANCED.md |
| D8.13 | The DirectX 12 probe on the phone, Wine 7014, 2 Dec: feature level 12_0 is real, tiled resources work, the swap chain presents at 60 per second; no ray tracing or mesh shaders | [F7] | [probe output](../kit/wine/results/2026-12-02-d3d12-probe-1.txt) |
| D8.14 | On a Steam Deck at a 40 fps target Legacy drew about 3 W of CPU power and Enhanced, at lower settings, 8–9 W | [other] | FPS 04, section 8 |

## Logic

| ID | From | Therefore |
|---|---|---|
| L8.1 | D8.1 | Starting again changes nothing. The stand-in may be missing something the real launcher sends, so run the real launcher (D8.2) |
| L8.2 | D8.3, D8.4, D8.5, D8.6, D8.7, D8.8 | The real launcher failed for four separate reasons, each found in the phone's logs and each fixed in turn: the drive-letter bug (0001), the slow signature hash (0003), FEX settings not reaching the service and the memory ordering (0006, 0008, 0009), and the window's Direct3D (0010) |
| L8.3 | D8.9 | The real launcher and the stand-in end at the same place, so the stack is not at fault: what is missing is the activation on Rockstar's side |
| L8.4 | L8.3, D8.10 | That activation is a CD key, and Steam has issued none for this copy: the block is the account, not code |
| L8.5 | D8.12 | Enhanced needs no key, so it should activate through the Steam link alone. Check DirectX 12 with a probe before spending 105 GB |
| L8.6 | D8.13 | DirectX 12 is not a blocker on this phone; the download is the next step |
| L8.7 | D8.14 | Enhanced asks more of the CPU than Legacy, so no frame rate is promised |

## Conclusions

| ID | Conclusion | Status |
|---|---|---|
| C8.1 | F7 Wine 7013 makes Rockstar's own launcher work; patches 0001, 0003, 0006, 0008 and 0009 are proven on the phone | Holds. 0010 is unproven until the launcher runs on 7014 |
| C8.2 | Patch 0001 fixes a real Wine bug and can go upstream | Not sent; the owner's call (O9.7) |
| C8.3 | GTA V Legacy is blocked by the account. Ask Steam Support for the Legacy CD key; untested alternative: start the game once through Steam on a Windows PC (D8.11) | Open, with the owner |
| C8.4 | GTA V Enhanced is the route to try next: download it and set its container as in ENHANCED.md step 4 | Open: O9.4 |

## Changed by later links

Nothing yet.
