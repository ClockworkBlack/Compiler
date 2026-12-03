# DXVK 14a: every built-in app profile

> Generated from `src/util/config/config.cpp` at DXVK `736e80b` by [tools/parse_app_profiles.py](tools/parse_app_profiles.py) and [tools/profiles_to_markdown.py](tools/profiles_to_markdown.py). 258 profiles. The "Game" column is the name part of the source comment (or the executable pattern when there is no comment); the reasons are in the source. Patterns are POSIX extended regular expressions matched case-insensitively against the full executable path. See [chapter 14](14-app-profiles.md) for what the options mean. **[doc]**


## D3D12 games (vkd3d-proton on DXVK's DXGI) (7)

| # | Game | Executable pattern | Options |
|---|---|---|---|
| 1 | Diablo 4 | `\\Diablo IV\.exe$` | `dxgi.hideNvidiaGpu=False`<br>`dxvk.hideIntegratedGraphics=True` |
| 2 | Ratchet & Clank | `\\RiftApart\.exe$` | `dxgi.hideNvidiaGpu=False` |
| 3 | Persona 3 Reload | `\\P3R\.exe$` | `dxgi.syncInterval=1` |
| 4 | World of Warcraft | `\\Wow(Classic)?\.exe$` | `dxvk.hideIntegratedGraphics=True` |
| 5 | Bright Memory | `\\BrightMemory_EP1-Win64-Shipping\.exe$` | `dxvk.hideIntegratedGraphics=True` |
| 6 | AC Shadows | `\\ACShadows\.exe$` | `dxgi.enableDummyCompositionSwapchain=True` |
| 7 | Anno 117 | `\\Anno117\.exe$` | `dxgi.enableDummyCompositionSwapchain=True` |

## D3D11 (and D3D10) games (90)

| # | Game | Executable pattern | Options |
|---|---|---|---|
| 1 | Batman Arkham Knight | `\\BatmanAK\.exe$` | `dxgi.hideIntelGpu=True` |
| 2 | Assassin's Creed Syndicate | `\\ACS\.exe$` | `dxgi.customVendorId=10de` |
| 3 | Dissidia Final Fantasy NT Free Edition | `\\dffnt\.exe$` | `dxgi.deferSurfaceCreation=True` |
| 4 | Elite Dangerous | `\\EliteDangerous64\.exe$` | `dxgi.customVendorId=10de` |
| 5 | EVE Online | `\\evelauncher\.exe$` | `d3d11.maxFeatureLevel=12_1` |
| 6 | The Evil Within | `\\EvilWithin(Demo)?\.exe$` | `d3d11.cachedDynamicResources=vi` |
| 7 | Far Cry 3 | `\\(farcry3\|fc3_blooddragon)_d3d11\.exe$` | `dxgi.hideNvidiaGpu=False`<br>`dxgi.hideIntelGpu=True` |
| 8 | Far Cry 4 and Primal | `\\(FarCry4\|FCPrimal)\.exe$` | `dxgi.hideNvidiaGpu=False`<br>`dxgi.hideIntelGpu=True` |
| 9 | Far Cry 5 and New Dawn | `\\FarCry(5\|NewDawn)\.exe$` | `d3d11.forceComputeLdsBarriers=True` |
| 10 | Frostpunk | `\\Frostpunk\.exe$` | `dxgi.deferSurfaceCreation=True`<br>`d3d11.cachedDynamicResources=c` |
| 11 | Nioh | `\\nioh\.exe$` | `d3d9.deferSurfaceCreation=True` |
| 12 | Anno 1800 | `\\Anno1800\.exe$` | `d3d11.cachedDynamicResources=c` |
| 13 | Fifa '19+ | `\\FIFA(19\|20\|21\|22)(_demo)?\.exe$` | `dxvk.useRawSsbo=True` |
| 14 | Resident Evil 2/3 | `\\re(2\|3\|3demo)\.exe$` | `d3d11.relaxedBarriers=True` |
| 15 | Devil May Cry 5 | `\\DevilMayCry5\.exe$` | `d3d11.relaxedBarriers=True` |
| 16 | Call of Duty WW2 | `\\s2_sp64_ship\.exe$` | `dxgi.hideNvidiaGpu=False` |
| 17 | Call of Duty Ghosts | `\\iw6sp64_ship\.exe$` | `dxvk.zeroShaderScratchMemory=True` |
| 18 | Need for Speed 2015 | `\\NFS16\.exe$` | `dxgi.hideNvidiaGpu=False` |
| 19 | Mass Effect Andromeda | `\\MassEffectAndromeda\.exe$` | `dxgi.hideNvidiaGpu=False` |
| 20 | Mirror's Edge Catalyst | `\\MirrorsEdgeCatalyst(Trial)?\.exe$` | `dxgi.customVendorId=10de` |
| 21 | Star Wars Battlefront (2015) | `\\starwarsbattlefront(trial)?\.exe$` | `dxgi.customVendorId=10de` |
| 22 | NieR Replicant | `\\NieR Replicant ver\.1\.22474487139\.exe` | `d3d11.cachedDynamicResources=vi` |
| 23 | Hitman 2 | `\\HITMAN2\.exe$` | `dxgi.customVendorId=10de`<br>`d3d11.cachedDynamicResources=c` |
| 24 | Modern Warfare Remastered | `\\h1(_[ms]p64_ship\|-mod)\.exe$` | `dxgi.customVendorId=10de` |
| 25 | H2M-Mod | `\\h2m-mod\.exe$` | `dxgi.customVendorId=10de` |
| 26 | HMW-Mod | `\\hmw-mod\.exe$` | `dxgi.customVendorId=10de` |
| 27 | Infinite Warfare | `\\iw7(_ship\|-mod)\.exe$` | `dxgi.customVendorId=10de` |
| 28 | Modern Warfare 2 Campaign Remastered | `\\MW2CR\.exe$` | `dxgi.customVendorId=10de` |
| 29 | Crysis 3 | `\\Crysis3\.exe$` | `dxgi.hideNvidiaGpu=False`<br>`d3d11.cachedDynamicResources=a` |
| 30 | Crysis 3 Remastered | `\\Crysis3Remastered\.exe$` | `d3d11.cachedDynamicResources=a` |
| 31 | Atelier series | `\\Atelier_(Ayesha\|Escha_and_Logy\|Shallie)(_EN)?\.exe$` | `d3d9.deferSurfaceCreation=True` |
| 32 | Atelier Firis | `\\A18\.exe$` | `d3d9.deferSurfaceCreation=True` |
| 33 | Atelier Rorona/Totori/Meruru | `\\A(11R\|12V\|13V)_x64_Release(_en)?\.exe$` | `d3d9.deferSurfaceCreation=True` |
| 34 | Atelier_(Lulua\|Lydie_and_Suelle\|Ryza(_2\|_3)?\|Sophie_2) (from exe name) | `\\Atelier_(Lulua\|Lydie_and_Suelle\|Ryza(_2\|_3)?\|Sophie_2)\.exe$` | `d3d9.deferSurfaceCreation=True` |
| 35 | Atelier_(Lydie_and_Suelle\|Firis\|Sophie)_DX (from exe name) | `\\Atelier_(Lydie_and_Suelle\|Firis\|Sophie)_DX\.exe$` | `d3d9.deferSurfaceCreation=True` |
| 36 | Fairy Tail | `\\FAIRY_TAIL\.exe$` | `d3d9.deferSurfaceCreation=True` |
| 37 | Nights of Azure | `\\CNN\.exe$` | `d3d9.deferSurfaceCreation=True` |
| 38 | Star Wars Battlefront II | `\\starwarsbattlefrontii\.exe$` | `dxgi.customVendorId=10de` |
| 39 | F1 games | `\\F1_20(1[89]\|[2-9][0-9])\.exe$` | `d3d11.forceComputeLdsBarriers=True` |
| 40 | Darksiders Warmastered | `\\darksiders1\.exe$` | `d3d11.cachedDynamicResources=a` |
| 41 | Monster Hunter World | `\\MonsterHunterWorld\.exe$` | `d3d11.cachedDynamicResources=a` |
| 42 | Kingdome Come | `\\KingdomCome\.exe$` | `d3d11.cachedDynamicResources=a` |
| 43 | Homefront | `\\Homefront2_Release\.exe$` | `d3d11.cachedDynamicResources=a` |
| 44 | Sniper Ghost Warrior Contracts | `\\SGWContracts\.exe$` | `d3d11.cachedDynamicResources=a` |
| 45 | Armored Warfare | `\\armoredwarfare\.exe$` | `d3d11.cachedDynamicResources=c` |
| 46 | Nioh 2 | `\\nioh2\.exe$` | `dxgi.deferSurfaceCreation=True`<br>`dxvk.zeroMappedMemory=True` |
| 47 | Crazy Machines 3 | `\\cm3\.exe$` | `dxgi.customDeviceDesc=DXVK Device` |
| 48 | World of Final Fantasy | `\\WOFF\.exe$` | `d3d11.disableMsaa=True`<br>`dxgi.customDeviceDesc=DXVK Device` |
| 49 | Mary Skelter 2 | `\\MarySkelter2\.exe$` | `d3d11.disableMsaa=True` |
| 50 | Final Fantasy XIV | `\\ffxiv_dx11\.exe$` | `d3d11.cachedDynamicResources=vi` |
| 51 | Final Fantasy XV | `\\ffxv_s\.exe$` | `d3d11.relaxedGraphicsBarriers=True` |
| 52 | God of War | `\\GoW\.exe$` | `d3d11.relaxedBarriers=True`<br>`dxgi.hideNvidiaGpu=False`<br>`dxgi.maxFrameLatency=1` |
| 53 | AoE 2 DE | `\\AoE2DE_s\.exe$` | `d3d11.cachedDynamicResources=a` |
| 54 | Assassin's Creed 3 and 4 | `\\ac(3\|4bf)[sm]p\.exe$` | `d3d11.cachedDynamicResources=a` |
| 55 | Stranger of Paradise | `\\SOPFFO\.exe$` | `d3d9.deferSurfaceCreation=True` |
| 56 | Small Radios Big Televisions | `\\SRBT\.exe$` | `d3d9.deferSurfaceCreation=True` |
| 57 | A Way Out | `\\AWayOut(_friend)?\.exe$` | `dxgi.maxFrameLatency=1` |
| 58 | Garden Warfare 2 | `\\GW2\.Main_Win64_Retail\.exe$` | `dxgi.customVendorId=10de` |
| 59 | DayZ | `\\DayZ_x64\.exe$` | `d3d11.cachedDynamicResources=cr` |
| 60 | Stray | `\\Stray-Win64-Shipping\.exe$` | `d3d11.relaxedGraphicsBarriers=True` |
| 61 | Metal Gear Solid V | `\\MgsGroundZeroes\.exe$` | `dxgi.maxDeviceMemory=4095` |
| 62 | Shantae and the Pirate's Curse | `\\ShantaeCurse\.exe$` | `dxgi.maxFrameRate=-60` |
| 63 | Mighty Switch Force! Collection | `\\MSFC\.exe$` | `dxgi.maxFrameRate=-60` |
| 64 | The Evil Within 2 | `\\TEW2\.exe$` | `dxgi.maxFrameRate=-120` |
| 65 | Sonic Frontiers | `\\SonicFrontiers\.exe$` | `dxgi.maxFrameLatency=1` |
| 66 | SpellForce 3 Reforced & expansions | `\\SF3ClientFinal\.exe$` | `d3d11.cachedDynamicResources=v` |
| 67 | Tom Clancy's Ghost Recon Breakpoint | `\\GRB\.exe$` | `dxgi.hideNvidiaGpu=False` |
| 68 | GTA V performance issues | `\\GTA5\.exe$` | `d3d11.cachedDynamicResources=vi` |
| 69 | Crash Bandicoot N | `\\CrashBandicootNSaneTrilogy\.exe$` | `dxgi.syncInterval=1` |
| 70 | Fallout 76 | `\\Fallout76\.exe$` | `dxgi.syncInterval=1` |
| 71 | Bladestorm Nightmare | `\\BLADESTORM Nightmare\\Launch_(EA\|JP)\.exe$` | `dxgi.maxFrameRate=-60` |
| 72 | Vindictus d3d11 CPU bound perf | `\\Vindictus(_x64)?\.exe$` | `d3d11.cachedDynamicResources=cr`<br>`dxvk.zeroMappedMemory=True` |
| 73 | Riders Republic | `\\RidersRepublic(_BE)?\.exe$` | `dxgi.hideAmdGpu=True` |
| 74 | Kenshi | `\\kenshi_x64\.exe$` | `d3d11.cachedDynamicResources=v` |
| 75 | Granblue Relink | `\\granblue_fantasy_relink\.exe$` | `d3d11.relaxedGraphicsBarriers=True`<br>`d3d11.exposeDriverCommandLists=False`<br>`dxgi.hideNvidiaGpu=False` |
| 76 | Crysis 1/Warhead | `\\Crysis(64)?\.exe$` | `d3d9.maxFrameRate=-1`<br>`dxgi.maxFrameRate=-1` |
| 77 | EDF6 | `\\EDF6\.exe$` | `d3d11.enableContextLock=True` |
| 78 | Kena | `\\Kena-Win64-Shipping\.exe$` | `dxgi.hideIntelGpu=True` |
| 79 | GTA Definitive Edition trilogy | `\\(LibertyCity\|ViceCity\|SanAndreas)\.exe$` | `dxgi.enableUe4Workarounds=True` |
| 80 | Warcraft 3 Reforged | `\\x86_64\\Warcraft III\.exe$` | `dxvk.hideIntegratedGraphics=True` |
| 81 | Earth Defense Force 5 | `\\EDF5\.exe$` | `dxgi.tearFree=False`<br>`dxgi.syncInterval=1` |
| 82 | The Hurricane of the Varstray | `\\Varstray_steam(_demo)?\.exe$` | `dxgi.maxFrameRate=-60` |
| 83 | Watch Dogs 2 | `\\WatchDogs2\.exe$` | `d3d11.forceComputeUavBarriers=True` |
| 84 | Rocketbirds 2 | `\\Rocketbirds 2\\Game\.exe$` | `d3d11.disableDirectImageMapping=True` |
| 85 | LEGO City Undercover | `\\LEGOLCUR_DX11\.exe$` | `d3d11.disableDirectImageMapping=True` |
| 86 | Wargame | `\\Wargame European Escalation\\WarGame\.exe$` | `dxgi.hideNvidiaGpu=True` |
| 87 | Guilty Gear | `\\GuiltyGear\.exe$` | `dxgi.maxFrameRate=-60` |
| 88 | Everybody's Gone to the Rapture | `\\Rapture_Release\.exe$` | `d3d11.cachedDynamicResources=a` |
| 89 | Total War Pharaoh Dynasties | `\\Pharaoh\.exe$` | `d3d11.disableDirectImageMapping=True`<br>`d3d11.forceComputeLdsBarriers=True`<br>`dxvk.enableImplicitResolves=False`<br>`dxvk.zeroMappedMemory=True` |
| 90 | Skyrim Speshul Edition | `\\SkyrimSE\.exe$` | `d3d11.cachedDynamicResources=a` |

## D3D9 games (121)

| # | Game | Executable pattern | Options |
|---|---|---|---|
| 1 | A Hat in Time | `\\HatinTimeGame\.exe$` | `d3d9.lenientClear=True` |
| 2 | Anarchy Online | `\\anarchyonline\.exe$` | `d3d9.memoryTrackTest=True` |
| 3 | Borderlands | `\\Borderlands\.exe$` | `d3d9.lenientClear=True` |
| 4 | Borderlands 2 | `\\Borderlands2\.exe$` | `d3d9.lenientClear=True`<br>`d3d9.supportDFFormats=False`<br>`d3d9.floatEmulation=Strict` |
| 5 | Borderlands | `\\BorderlandsPreSequel\.exe$` | `d3d9.lenientClear=True`<br>`d3d9.supportDFFormats=False` |
| 6 | Gothic 3 | `\\Gothic(3\|3Final\| III Forsaken Gods)\.exe$` | `d3d9.supportDFFormats=False` |
| 7 | Sonic Adventure 2 | `\\Sonic Adventure 2\\(launcher\|sonic2app)\.exe$` | `d3d9.floatEmulation=Strict`<br>`d3d9.maxFrameRate=-60` |
| 8 | Dead Space | `\\Dead Space\.exe$` | `d3d9.supportDFFormats=False`<br>`d3d9.maxFrameRate=-60`<br>`d3d9.presentInterval=1` |
| 9 | Dead Space 2 | `\\deadspace2\.exe$` | `d3d9.maxFrameRate=-60`<br>`d3d9.presentInterval=1` |
| 10 | Halo CE/HaloPC | `\\halo(ce)?\.exe$` | `d3d9.customVendorId=1002`<br>`d3d9.customDeviceId=4172`<br>`d3d9.forceSamplerTypeSpecConstants=True`<br>`d3d9.ignoreDefaultBufferLockRange=True` |
| 11 | Counter Strike | `\\csgo\.exe$` | `d3d9.hideNvidiaGpu=True`<br>`d3d9.forceDrawTimeBufferUpload=True` |
| 12 | Vampire | `\\vampire\.exe$` | `d3d9.deferSurfaceCreation=True`<br>`d3d9.memoryTrackTest=True`<br>`d3d9.maxAvailableMemory=1024` |
| 13 | Senran Kagura Shinovi Versus | `\\SKShinoviVersus\.exe$` | `d3d9.forceAspectRatio=16:9` |
| 14 | Skyrim (NVAPI) | `\\TESV\.exe$` | `d3d9.hideNvidiaGpu=True` |
| 15 | Hyperdimension Neptunia U | `\\Neptunia\.exe$` | `d3d9.forceAspectRatio=16:9` |
| 16 | GTA IV (NVAPI) | `\\(GTAIV\|EFLC)\.exe$` | `d3d9.hideNvidiaGpu=True`<br>`dxgi.maxDeviceMemory=128`<br>`d3d9.supportDFFormats=False`<br>`d3d9.deviceLossOnFocusLoss=True` |
| 17 | Battlefield 2 & Battlefield 2142 | `\\(BF2\|BF2142\|PRBF2)\.exe$` | `d3d9.deviceLossOnFocusLoss=True`<br>`d3d9.countLosableResources=False` |
| 18 | SpellForce 2 Series | `\\SpellForce2.*\.exe$` | `d3d9.forceSamplerTypeSpecConstants=True` |
| 19 | Tomb Raider | `\\(trl\|tra\|tru)\.exe$` | `d3d9.cachedWriteOnlyBuffers=True`<br>`d3d9.maxFrameRate=-60` |
| 20 | Everquest | `\\eqgame\.exe$` | `d3d9.cachedWriteOnlyBuffers=True` |
| 21 | Dark Messiah of Might & Magic | `\\mm\.exe$` | `d3d9.deferSurfaceCreation=True`<br>`d3d9.memoryTrackTest=True` |
| 22 | Mafia 2 | `\\mafia2\.exe$` | `d3d9.customVendorId=10de`<br>`d3d9.customDeviceId=0402` |
| 23 | Warhammer | `\\(WAR(-64)?\|WARTEST(-64)?)\.exe$` | `d3d9.hideNvidiaGpu=True` |
| 24 | Dragon Nest | `\\DragonNest_x64\.exe$` | `d3d9.memoryTrackTest=True` |
| 25 | Dal Segno | `\\DST\.exe$` | `d3d9.deferSurfaceCreation=True` |
| 26 | Kohan II | `\\k2\.exe$` | `d3d9.memoryTrackTest=True` |
| 27 | Time Leap Paradise SUPER LIVE | `\\tlpsl\.exe$` | `d3d9.deferSurfaceCreation=True` |
| 28 | Ninja Gaiden Sigma 1/2 | `\\NINJA GAIDEN SIGMA(2)?\.exe$` | `d3d9.deferSurfaceCreation=True` |
| 29 | Demon Stone | `\\Demonstone\.exe$` | `d3d9.maxFrameRate=-60` |
| 30 | Far Cry 1 | `\\FarCry\.exe$` | `d3d9.hideAmdGpu=True` |
| 31 | Sine Mora EX | `\\SineMoraEX\.exe$` | `d3d9.maxFrameRate=-60` |
| 32 | Red Orchestra 2 | `\\ROGame\.exe$` | `d3d9.floatEmulation=Strict` |
| 33 | Dark Souls II | `\\DarkSoulsII\.exe$` | `d3d9.floatEmulation=Strict` |
| 34 | Dogfight 1942 | `\\Dogfight1942\.exe$` | `d3d9.floatEmulation=Strict` |
| 35 | Bayonetta | `\\Bayonetta\.exe$` | `d3d9.floatEmulation=Strict` |
| 36 | Rayman Origins | `\\Rayman Origins\.exe$` | `d3d9.floatEmulation=Strict` |
| 37 | Guilty Gear Xrd -Relevator | `\\GuiltyGearXrd\.exe$` | `d3d9.floatEmulation=Strict` |
| 38 | Richard Burns Rally | `\\RichardBurnsRally_SSE\.exe$` | `d3d9.floatEmulation=Strict` |
| 39 | BlazBlue Centralfiction | `\\BBCF\.exe$` | `d3d9.floatEmulation=Strict` |
| 40 | Limbo | `\\limbo\.exe$` | `d3d9.maxFrameRate=-60` |
| 41 | Escape from Tarkov launcher | `\\BsgLauncher\.exe$` | `d3d9.shaderModel=1` |
| 42 | Star Wars The Force Unleashed 2 | `\\SWTFU2\.exe$` | `d3d9.forceSamplerTypeSpecConstants=True` |
| 43 | Myst V End of Ages | `\\eoa\.exe$` | `d3d9.cachedWriteOnlyBuffers=True`<br>`d3d9.countLosableResources=False` |
| 44 | Supreme Commander & Forged Alliance Forever | `\\(SupremeCommander\|ForgedAlliance)\.exe$` | `d3d9.floatEmulation=Strict` |
| 45 | Bionic Commando | `\\bionic_commando\.exe$` | `d3d9.maxFrameRate=-60` |
| 46 | Beyond Good And Evil | `\\BGE\.exe$` | `d3d9.maxFrameRate=-60` |
| 47 | King Of Fighters XIII | `\\kof(xiii\|13_win32_Release)\.exe$` | `d3d9.maxFrameRate=-60` |
| 48 | YS Origin | `\\yso_win\.exe$` | `d3d9.maxFrameLatency=1` |
| 49 | Saints Row 2 | `\\SR2_pc\.exe$` | `d3d9.textureMemory=0` |
| 50 | The Witcher (2007) | `\\witcher\.exe$` | `d3d9.maxFrameRate=-300` |
| 51 | Guitar Hero World Tour | `\\(GHWT\|GHWT_Definitive)\.exe$` | `d3d9.textureMemory=16` |
| 52 | The Ship (2004) | `\\ship\.exe$` | `d3d9.memoryTrackTest=True` |
| 53 | SiN Episodes Emergence | `\\SinEpisodes\.exe$` | `d3d9.memoryTrackTest=True` |
| 54 | Hammer World Editor | `\\(hammer(plusplus)?\|mallet\|wc)\.exe$` | `d3d9.cachedWriteOnlyBuffers=True` |
| 55 | Sonic & All-Stars Racing Transformed | `\\ASN_App_PcDx9_Final\.exe$` | `d3d9.cachedWriteOnlyBuffers=True` |
| 56 | Final Fantasy XIV | `\\ffxiv\.exe$` | `d3d9.textureMemory=0` |
| 57 | Alien Rage | `\\(ShippingPC-AFEARGame\|ARageMP)\.exe$` | `d3d9.customVendorId=10de`<br>`d3d9.customDeviceId=05E0`<br>`dxgi.hideNvidiaGpu=False` |
| 58 | Battle Fantasia Revised Edition | `\\bf10\.exe$` | `d3d9.maxFrameRate=-60` |
| 59 | Codename Panzers Phase One/Two | `\\(PANZERS\|PANZERS_Phase_2)\.exe$` | `d3d9.deferSurfaceCreation=True`<br>`d3d9.cachedWriteOnlyBuffers=True` |
| 60 | DC Universe Online | `\\DCGAME\.EXE$` | `d3d9.deviceLossOnFocusLoss=True` |
| 61 | Halo Online | `\\eldorado\.exe$` | `d3d9.floatEmulation=Strict`<br>`d3d9.allowDirectBufferMapping=False` |
| 62 | Injustice | `\\injustice\.exe$` | `d3d9.allowDirectBufferMapping=False` |
| 63 | STEINS;GATE ELITE | `\\SG_ELITE\\Game\.exe$` | `d3d9.maxFrameRate=-60` |
| 64 | The Incredibles | `\\IncPC\.exe$` | `d3d9.maxFrameRate=59` |
| 65 | Conflict Vietnam | `\\Vietnam\.exe$` | `d3d9.maxFrameRate=-60` |
| 66 | Project | `\\Snowblind\.(SP\|MP\|exe)$` | `d3d9.maxFrameRate=-60` |
| 67 | Aviary Attorney | `\\Aviary Attorney\\nw\.exe$` | `d3d9.maxFrameRate=-60` |
| 68 | Drakensang | `\\drakensang\.exe$` | `d3d9.deferSurfaceCreation=True` |
| 69 | Age of Empires 2 | `\\AoK HD\.exe$` | `d3d9.maxFrameLatency=1` |
| 70 | Battlestations Midway | `\\Battlestationsmidway\.exe$` | `d3d9.cachedWriteOnlyBuffers=True` |
| 71 | Sonic CD | `\\soniccd\.exe$` | `d3d9.maxFrameRate=-60` |
| 72 | UK Truck Simulator 1 | `\\UK Truck Simulator\\bin\\win_x86\\game\.exe$` | `d3d9.floatEmulation=Strict` |
| 73 | d3d9 Supreme Ruler game series | `\\SupremeRuler(Ultimate\|GreatWar\|1936\|CW)\.exe$` | `d3d9.countLosableResources=False` |
| 74 | Operation Flashpoint | `\\RedRiver\.exe$` | `d3d9.floatEmulation=Strict` |
| 75 | Dark Void | `\\ShippingPC-SkyGame\.exe$` | `d3d9.maxFrameRate=-60` |
| 76 | 9th Dawn II | `\\ninthdawnii\.exe$` | `d3d9.deferSurfaceCreation=True` |
| 77 | Delta Force | `\\(DFX\|dfx2)\.exe$` | `d3d9.cachedWriteOnlyBuffers=True` |
| 78 | Prototype | `\\prototypef\.exe$` | `d3d9.hideAmdGpu=True`<br>`dxgi.maxDeviceMemory=2047` |
| 79 | STAR WARS | `\\SWTFU\.exe$` | `d3d9.deviceLossOnFocusLoss=True` |
| 80 | Fallout New Vegas | `\\Fallout( -)? New Vegas.*\\(FalloutNV)?(Launcher)?\.exe$` | `d3d9.floatEmulation=Strict`<br>`d3d9.customVendorId=1002` |
| 81 | Dungeons and Dragons | `\\Dragonshard\.exe$` | `d3d9.cachedWriteOnlyBuffers=True` |
| 82 | WRC4 | `\\WRC4\.exe$` | `d3d9.maxFrameRate=-60` |
| 83 | Splinter Cell Conviction | `\\conviction_game\.exe$` | `dxgi.customVendorId=10de`<br>`dxgi.customDeviceId=05e0`<br>`dxgi.customDeviceDesc=GeForce GTX 295` |
| 84 | Resident Evil | `\\RaccoonCity\.exe$` | `d3d9.textureMemory=0` |
| 85 | APB | `\\APB\.exe$` | `d3d9.cachedWriteOnlyBuffers=True` |
| 86 | Battle Mages | `\\Battle Mages\\mages\.exe$` | `d3d9.cachedWriteOnlyBuffers=True` |
| 87 | Prince of Persia (2008) | `\\Prince( of Persia\|OfPersia_Launcher)\.exe$` | `d3d9.maxFrameRate=240` |
| 88 | F.E.A.R 1 & expansions | `\\FEAR(MP\|XP\|XP2)?\.exe$` | `d3d9.maxFrameRate=-360` |
| 89 | Secret World Legends | `\\SecretWorldLegends\.exe$` | `d3d9.memoryTrackTest=True` |
| 90 | Far Cry 2 | `\\(FarCry2\|farcry2game)\.exe$` | `d3d9.cachedWriteOnlyBuffers=True` |
| 91 | Arcana Heart 3 Love Max + Xtend version | `\\(AH3LM\|AALib)\.exe$` | `d3d9.maxFrameRate=-60` |
| 92 | May Payne 3 | `\\MaxPayne3\.exe$` | `d3d9.floatEmulation=Strict` |
| 93 | Star Wars Empire at War & expansion | `\\(StarWarsG\|sweaw\|swfoc)\.exe$` | `d3d9.maxAvailableMemory=2048`<br>`d3d9.memoryTrackTest=True` |
| 94 | CivCity | `\\CivCity Rome\.exe$` | `d3d9.customVendorId=10de` |
| 95 | Silent Hill 2 (2001) | `\\sh2pc\.exe$` | `d3d9.extraFrontbuffer=True` |
| 96 | Lego Indiana Jones | `\\LEGOIndy\.exe$` | `d3d9.cachedWriteOnlyBuffers=True` |
| 97 | Lego Batman | `(\\LEGOBatman\|LegoBatman\\Game)\.exe$` | `d3d9.cachedWriteOnlyBuffers=True` |
| 98 | Thumper | `\\THUMPER_dx9\.exe$` | `d3d9.floatEmulation=Strict` |
| 99 | Red Orchestra | `\\RedOrchestra\.exe$` | `d3d9.deviceLossOnFocusLoss=True`<br>`d3d9.countLosableResources=False` |
| 100 | Pirate Hunter | `\\PH\.exe$` | `d3d9.memoryTrackTest=True`<br>`d3d9.maxAvailableMemory=2048` |
| 101 | Battle Engine Aquila | `\\BEA\.exe$` | `d3d9.customVendorId=10de`<br>`d3d9.customDeviceId=0330`<br>`d3d9.customDeviceDesc=NVIDIA GeForce FX 5900 Ultra` |
| 102 | Astebreed | `\\Astebreed\.exe$` | `d3d9.countLosableResources=False`<br>`d3d9.maxFrameRate=-60` |
| 103 | Dungeon Lords | `\\(DLSteamEdition\|dlords)\.exe$` | `d3d9.textureMemory=0` |
| 104 | Test Drive Unlimited 2 | `\\TestDrive2\.exe$` | `d3d9.deviceLossOnFocusLoss=True` |
| 105 | Perilous Warp | `\\Perilous Warp\\system(64)?\\game\.exe$` | `d3d9.hideNvidiaGpu=True` |
| 106 | AquaNox 2 | `\\AN2\.dat$` | `d3d9.modeCountCompatibility=True` |
| 107 | Psi-Ops | `\\PsiOps\.exe$` | `d3d9.maxFrameRate=-60` |
| 108 | Alone in the Dark (2008) | `\\Alone\.exe$` | `d3d9.memoryTrackTest=True` |
| 109 | Scarface | `\\Scarface\.exe$` | `d3d9.allowDiscard=False` |
| 110 | Heroes of Annihilated Empires | `\\Heroes of Annihilated Empires.*\\engine\.exe$` | `d3d9.maxFrameRate=-60` |
| 111 | RaceRoom Racing Experience | `\\RRRE(64)?\.exe$` | `d3d9.hideNvidiaGpu=True` |
| 112 | Blitzkrieg 2 | `\\Blitzkrieg 2( - Fall of the Reich\| - Liberation)?\\bin\\game\.exe$` | `d3d9.memoryTrackTest=True` |
| 113 | (BioDungeon\|BioLab2\|MineDungeon2) (from exe name) | `\\(BioDungeon\|BioLab2\|MineDungeon2)\.exe$` | `d3d9.countLosableResources=False` |
| 114 | Ridge Racer Unbounded | `\\RRU(_demo)?\.exe$` | `dxvk.zeroMappedMemory=True` |
| 115 | Sims 3 | `\\TS3(W)?\.exe$` | `d3d9.customVendorId=10de`<br>`d3d9.customDeviceId=1080`<br>`d3d9.customDeviceDesc=Geforce GTX 580` |
| 116 | Sid Meier's Pirates! | `\\Pirates!\.exe$` | `d3d9.countLosableResources=False` |
| 117 | Warhammer 40,000 | `\\W40k(_gog)?\.exe$` | `dxvk.zeroMappedMemory=True` |
| 118 | Insurgency | `\\insurgency\.exe$` | `d3d9.forceDrawTimeBufferUpload=True` |
| 119 | SimCity Societies | `\\SCSDestinations\.exe$` | `d3d9.supportCubeDepthFormats=True` |
| 120 | Splinter Cell | `\\(SplinterCell4\|SCDA_online)\.exe$` | `d3d9.hideAmdGpu=True` |
| 121 | Splinter Cell | `\\splintercell3\.exe$` | `d3d9.ignoreDefaultBufferLockRange=True` |

## D3D8 games (39)

| # | Game | Executable pattern | Options |
|---|---|---|---|
| 1 | Duke Nukem Forever (2001) | `\\DukeForever\.exe$` | `d3d9.maxFrameRate=-60` |
| 2 | Anito | `\\Anito\.exe$` | `d3d9.memoryTrackTest=True`<br>`d3d9.maxAvailableMemory=1024` |
| 3 | Railroad Tycoon 3 | `\\RT3\.exe$` | `d3d9.maxFrameRate=-60` |
| 4 | Pure Pinball 2.0 REDUX | `\\Pure Pinball 2\.0 REDUX\.exe$` | `d3d8.forceVsDecl=0:2,4:2,7:4,9:1,8:1` |
| 5 | Need for Speed | `\\nfs4\.exe$` | `d3d9.memoryTrackTest=True`<br>`d3d9.maxAvailableMemory=1024` |
| 6 | Need for Speed | `\\NFSHP2\.exe$` | `d3d9.cachedWriteOnlyBuffers=True` |
| 7 | Project I.G.I | `\\igi2\.exe$` | `d3d9.maxFrameRate=-60` |
| 8 | Treasure Planet | `\\TP_Win32\.exe$` | `d3d8.forceVsDecl=0:2,3:2,6:4,7:1` |
| 9 | Scrapland (Remastered) | `\\Scrap\.exe$` | `d3d9.deferSurfaceCreation=True` |
| 10 | V-Rally 3 | `\\VRally3(Demo)?\.exe$` | `d3d9.maxFrameRate=-60` |
| 11 | Soldiers | `\\Soldiers\.exe$` | `d3d9.memoryTrackTest=True`<br>`d3d9.maxAvailableMemory=512` |
| 12 | Cossacks II | `\\Cossacks II.*\\engine\.exe$` | `d3d9.maxFrameRate=-60` |
| 13 | Alexander | `\\Alexander\\Data\\engine\.exe$` | `d3d9.maxFrameRate=-60` |
| 14 | 3DMark2001 (SE) | `\\3DMark2001(SE)?\.exe$` | `d3d9.allowDirectBufferMapping=False` |
| 15 | Delta Force | `\\dfbhd\.exe$` | `d3d9.cachedWriteOnlyBuffers=True` |
| 16 | X2 | `\\X2\.exe$` | `d3d9.cachedWriteOnlyBuffers=True` |
| 17 | The Lord of the Rings | `\\Fellowship\.exe$` | `d3d9.maxFrameRate=-60`<br>`d3d8.placeP8InScratch=True` |
| 18 | Inquisitor (2009) | `\\Inquisitor\.exe$` | `d3d9.countLosableResources=False` |
| 19 | Art of Murder FBI Confidential | `\\Art of Murder - FBI Confidential\\game\.exe$` | `d3d9.cachedWriteOnlyBuffers=True` |
| 20 | Max Payne 1 | `\\MaxPayne\.exe$` | `d3d9.allowDirectBufferMapping=False` |
| 21 | FIFA Football 2003 | `\\fifa2003(demo)?\.exe$` | `d3d9.cachedWriteOnlyBuffers=True` |
| 22 | Splinter Cell | `\\offline\\system\\SplinterCell2\.exe$` | `d3d9.maxFrameRate=-60`<br>`d3d8.scaleDref=24` |
| 23 | Splinter Cell | `\\Splinter Cell Pandora Tomorrow\\system\\SplinterCell2\.exe$` | `d3d9.maxFrameRate=-60` |
| 24 | Chrome | `\\Chrome(Single\|Net)\.exe$` | `d3d9.maxFrameRate=-60` |
| 25 | Rayman 3 | `\\Rayman3\.exe$` | `d3d9.maxFrameRate=-60`<br>`d3d8.forceLegacyBuffers=True` |
| 26 | Tom Clancy's Splinter Cell | `\\splintercell\.exe$` | `d3d9.hideAmdGpu=True`<br>`d3d9.maxFrameRate=-60`<br>`d3d9.deviceLossOnFocusLoss=True`<br>`d3d8.scaleDref=24`<br>`d3d8.shadowPerspectiveDivide=True` |
| 27 | Trainz v1.3 (2001) | `\\bin\\trainz\.exe$` | `d3d9.deviceLossOnFocusLoss=True` |
| 28 | A.I.M | `\\AIM\.exe$` | `d3d9.deviceLossOnFocusLoss=True` |
| 29 | Star Trek | `\\SFC3\.exe$` | `d3d9.countLosableResources=False` |
| 30 | GTR | `\\GTR (- FIA GT Rac(e)?ing Game\|Demo)\\(GTR(Demo)?\|(3D)?Config)\.exe$` | `d3d9.maxAvailableMemory=1024`<br>`d3d9.memoryTrackTest=True`<br>`d3d9.cachedWriteOnlyBuffers=True` |
| 31 | Comanche 4 | `\\c4(lan)?\.exe$` | `d3d9.customVendorId=10de`<br>`d3d9.customDeviceId=0250`<br>`d3d9.customDeviceDesc=NVIDIA GeForce4 Ti 4600` |
| 32 | AquaNox | `\\Aqua\.exe$` | `d3d9.modeCountCompatibility=True` |
| 33 | Top Spin (2005) | `\\TopSpin\.exe$` | `d3d8.forceLegacyBuffers=True` |
| 34 | Lego Racers 2 | `\\LEGO Racers 2\.exe$` | `d3d9.allowDirectBufferMapping=False` |
| 35 | Smash Up Derby | `\\Smash up Derby\\cars\.exe$` | `d3d9.allowDirectBufferMapping=False` |
| 36 | Age of Pirates | `\\(Age of Pirates\|Sea Dogs).*Caribbean Tales\\ENGINE\.exe$` | `d3d8.textureUAFGuard=True` |
| 37 | Age of Pirates 2 | `\\(Age of Pirates\|Sea Dogs).*City of Abandoned Ships\\START\.exe$` | `d3d8.textureUAFGuard=True` |
| 38 | Mafia | `\\Mafia\\Game\.exe$` | `d3d9.samplerAnisotropy=16` |
| 39 | Manhunt | `\\manhunt\.exe$` | `d3d9.maxFrameRate=-60` |

## Steam Deck only (`SteamDeck=1`) (1)

| # | Game | Executable pattern | Options |
|---|---|---|---|
| 1 | Fallout 4 | `\\Fallout4\.exe$` | `dxgi.syncInterval=1`<br>`dxgi.maxFrameRate=-60` |
