# Watched pages

<!-- Written by kit/pool (python -m sourcepool). Edits here are overwritten; change research/pool/registry/ instead. -->

Pages the research relies on, read on their tier's schedule. A change lists the added and removed lines in the digest. Edit the list in [../registry/pages.yaml](../registry/pages.yaml).

Labels: **[doc]** a project's own release, merge, tag or file · **[vendor]** a company's own channel · **[report]** an issue, an unmerged pull request or a user page, not checked · **[lead]** press, not opened.

- **gn-gtav-legacy-fold7** [report] · checked daily · not read yet
  - GameNative's compatibility reports for GTA V Legacy on the Galaxy Z Fold 7
  - *Why:* Someone reported GTA V Legacy on the owner's exact phone. Telemetry medians are not gameplay rates (FPS 04).
  - https://gamenative.app/will-it-run/game/grand-theft-auto-v-legacy/samsung-galaxy-z-fold7/

- **gn-fold7** [report] · checked daily · not read yet
  - GameNative's compatibility reports for every game on the Galaxy Z Fold 7
  - https://gamenative.app/will-it-run/samsung-galaxy-z-fold7/

- **gn-gtav-enhanced** [report] · checked daily · not read yet
  - GameNative's compatibility reports for GTA V Enhanced, all devices
  - *Why:* Nobody had shown Enhanced reaching gameplay in GameNative (FPS 04): a working report changes STATE open item 3.
  - https://gamenative.app/will-it-run/game/grand-theft-auto-v-enhanced/

- **gn-gtav-legacy** [report] · checked weekly · not read yet
  - GameNative's compatibility reports for GTA V Legacy, all devices
  - https://gamenative.app/will-it-run/game/grand-theft-auto-v-legacy/

- **fex-wiki-gtav-enhanced** [doc] · checked weekly · not read yet
  - The FEX wiki's page on GTA V Enhanced (rated Unplayable, last edited 18 May 2026)
  - *Why:* The blocker it describes was fixed in vkd3d-proton 3.1 (FPS 04). A new rating or note goes into kit/wine/ENHANCED.md.
  - https://wiki.fex-emu.com/index.php/Grand_Theft_Auto_V_Enhanced

- **pcgw-gtav** [report] · checked monthly · not read yet
  - PCGamingWiki, GTA V Legacy (community wiki)
  - https://www.pcgamingwiki.com/wiki/Grand_Theft_Auto_V

- **pcgw-gtav-enhanced** [report] · checked monthly · not read yet
  - PCGamingWiki, GTA V Enhanced (community wiki)
  - https://www.pcgamingwiki.com/wiki/Grand_Theft_Auto_V_Enhanced

- **ocarinarecomp-wiki** [report] · checked weekly · not read yet
  - Community index of the Switch 2 Ocarina recompile projects (Hookshot, Triforce, NX2navi, Ocarina Retuned)
  - *Why:* A new project or an Android build listed here is a new route for Ocarina (reports 05, 06).
  - https://ocarinarecomp.wiki/

- **ocarinarecomp-download** [report] · checked weekly · not read yet
  - Community download list of the Ocarina recompiles
  - https://ocarinarecomp.wiki/download/

- **nxnative-platforms** [report] · checked weekly · not read yet
  - Which platforms each Switch 2 recompile and runner supports
  - https://nxnative.org/platforms/

- **recompendium-recomps** [report] · checked monthly · not read yet
  - Community index of recompiled ports (report 05's day-one list)
  - https://recompendium.com/en/recomps/

- **nfl-street-reborn** [doc] · checked weekly · not read yet
  - NFL Street Reborn's own site
  - *Why:* STATE: nothing run on the phone yet; `f7 nfl prepare` follows this project's instructions.
  - https://www.nflstreetreborn.com/

- **nfl-street-reborn-blog** [doc] · checked weekly · not read yet
  - NFL Street Reborn's updates and install guides (Windows, macOS, Steam Deck so far)
  - *Why:* A new post can be a new build or a new platform guide. The old how-to-play-online page answers 404 since late 2026 (report 02 cites it).
  - https://www.nflstreetreborn.com/blog

- **samsung-security-bulletin** [vendor] · checked weekly · not read yet
  - Samsung's monthly security bulletins
  - https://security.samsungmobile.com/securityUpdate.smsb

- **samsung-perf-sdk** [vendor] · checked monthly · not read yet
  - Samsung's Performance SDK (the SDK GameNative's Samsung driver calls)
  - https://developer.samsung.com/galaxy-performance/overview.html

- **samsung-perf-sdk-faq** [vendor] · checked monthly · not read yet
  - Samsung's Performance SDK FAQ
  - https://developer.samsung.com/galaxy-performance/faq.html

- **android-memory-limiter** [doc] · checked monthly · not read yet
  - Android 17's memory limiter (only after a firmware update, FPS 06)
  - https://source.android.com/docs/core/perf/memory-limiter

- **android-thermal-mitigation** [doc] · checked monthly · not read yet
  - Android's thermal status levels and headroom (report 12)
  - https://source.android.com/docs/core/power/thermal-mitigation

- **android-build-numbers** [doc] · checked weekly · not read yet
  - Android build IDs and their bases (which Android 17 base a Samsung firmware is on, FPS 06)
  - https://source.android.com/docs/setup/reference/build-numbers

- **android-adpf-thermal** [doc] · checked monthly · not read yet
  - Android's thermal API for games (ADPF)
  - https://developer.android.com/games/optimize/adpf/thermal

- **mesa-relnotes** [doc] · checked weekly · not read yet
  - Mesa's release notes, newest first (Turnip is part of Mesa)
  - *Why:* Mesa's GitLab refuses automated reading, so new Mesa releases are seen here: a new line is a new release. Read its notes for Turnip and the Adreno 830 (A8xx) before any driver A/B (FPS 03).
  - https://docs.mesa3d.org/relnotes.html

- **mesa-freedreno-doc** [doc] · checked monthly · not read yet
  - Mesa's Freedreno and Turnip driver page
  - https://docs.mesa3d.org/drivers/freedreno.html

- **lossless-scaling-lsfg3** [vendor] · checked monthly · not read yet
  - Lossless Scaling's frame generation (its stated 30 fps minimum, FPS 05)
  - https://losslessscaling.com/lsfg-3/

## Check by hand

The research relies on these too, but their sites ask crawlers not to read them (robots.txt) or refuse them, so the pool never does. Open them now and then (registry/pages.yaml `by_hand`).

- **rockstar-activation-key** [vendor] · Rockstar Support, finding the activation key of a Steam copy
  - *Why:* GTA V Legacy is stuck at Activation Required (STATE): Rockstar's own steps for the key.
  - https://support.rockstargames.com/articles/69BKqBggeGWdkn2MJji34V/how-to-find-the-activation-key-of-a-rockstar-games-title-on-steam-to-verify-ownership

- **rockstar-redeem-codes** [vendor] · Rockstar Support, redeeming activation codes in the Rockstar Games Launcher
  - https://support.rockstargames.com/articles/3WgLWoaEHwgWV70L3UJLhS/redeeming-rockstar-activation-codes-in-the-rockstar-games-launcher

- **rockstar-gtav-requirements** [vendor] · Rockstar Support, GTA V PC system requirements (Legacy and Enhanced)
  - https://support.rockstargames.com/articles/lMQXeP2Z1mN3g9oZiBZFR/grand-theft-auto-v-pc-system-requirements
