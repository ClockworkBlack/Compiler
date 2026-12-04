# jhaizhou-ops/S2Arm

<!-- Written by kit/pool (python -m sourcepool). Edits here are overwritten; change research/pool/registry/ instead. -->

[doc] GitHub · https://github.com/jhaizhou-ops/S2Arm · checked monthly · followed because the research cites it 1 time

## Releases

- [**v0.6.13**](https://github.com/jhaizhou-ops/S2Arm/releases/tag/v0.6.13) · 1 Dec 2026 · 7 files
  - S2Arm v0.6.13 这一版主要改存档和稳定性：放进存档位置的备份或其他文件，不再把当前存档换成旧的；写着色器缓存失败时的闪退已改；开 2 倍内部分辨率时部分游戏内存持续上涨已压住。从旧版更新后，以前玩过的场景第一次进入可能短暂卡顿；更新前存的即时存档，读回后在游戏里保存可能仍会被拒，请正常开始游戏、用游戏里的存档进度，再重新存一次即时存档。部分改动没有在真机上验过，遇到问题请发一份诊断。 \*This release mainly covers saves and stability: backups or other files put in the save folder no …
- [**impactor-v2.7.3-s2a8**](https://github.com/jhaizhou-ops/S2Arm/releases/tag/impactor-v2.7.3-s2a8) “Impactor / plumesign v2.7.3-s2a8（S2Arm 打包用修改版）” · 1 Dec 2026 · pre-release · 13 files
  - S2Arm 启动器随包使用的 Impactor / plumesign 修改版，不是 S2Arm 本身的发布版本。 · 上游：claration/impactor v2.7.3（MIT 许可，作者 Samara M / claration） · 修改：七个补丁（原文附在本页）。 · 0001-anisette-v3-server.patch：默认 anisette 服务器被 Apple 以 SRP -23782 拒绝的账号，才换到备用服务器重试一次，并按数据目录记住（同 s2a1 起）。 · 0002-2fa-coherent-identity-no-loop.patch：发给 Apple …
- [**v0.6.12**](https://github.com/jhaizhou-ops/S2Arm/releases/tag/v0.6.12) · 30 Nov 2026 · 7 files
  - S2Arm v0.6.12 这一版主修闪退和卡顿：0.6.11 起部分游戏开局或游玩中因音频处理闪退已修（音频回到 0.6.10 的处理方式）；部分大游戏在手机上因后台预热过多变卡已修；部分游戏全部现场编译时卡在标题前黑屏已修；游戏库文件夹不在时不再清空游戏库。 \*This release mainly fixes crashes and stutter: crashes since 0.6.11 in some games at start or during play caused by audio processing are fixed (audio goes back to how …
- [**v0.6.11**](https://github.com/jhaizhou-ops/S2Arm/releases/tag/v0.6.11) · 29 Nov 2026 · 7 files
  - S2Arm v0.6.11 这一版主修闪退和画面：iPhone / iPad 上内存地址不够导致的一类中途闪退、即时存档越存越大后的中止、上一局闪退后下一局变得很卡，都已修；部分社区补丁导致的闪退、部分 GL 游戏整屏粉红也已修。新场景首次加载的卡顿和开场闪黑减少；Mac 上 Joy-Con 2 连不上时会提示原因。 \*This release mainly fixes crashes and graphics: on iPhone / iPad, a class of mid-game crashes caused by running out of address space, …
- [**v0.6.10**](https://github.com/jhaizhou-ops/S2Arm/releases/tag/v0.6.10) · 24 Nov 2026 · 7 files
  - S2Arm v0.6.10 这一版主修联机和声音：联机自动模式在 iPhone / iPad 上能发现房间，与 Switch 联机请在联机设置里选「与 Switch 联机」；Mac 插拔耳机、切换输出设备后声音不再一直慢半拍；Switch 2 游戏接上真实麦克风；同一个包里装了 36 位和 39 位地址的两款游戏时都能起。 \*This release mainly fixes local multiplayer and audio: auto mode now finds rooms on iPhone / iPad (to play with a Switch, choose "Play …
- [**impactor-v2.7.3-s2a7**](https://github.com/jhaizhou-ops/S2Arm/releases/tag/impactor-v2.7.3-s2a7) “Impactor / plumesign v2.7.3-s2a7（S2Arm 打包用修改版）” · 23 Nov 2026 · pre-release · 12 files
  - S2Arm 启动器随包使用的 Impactor / plumesign 修改版，不是 S2Arm 本身的发布版本。 · 上游：claration/impactor v2.7.3（MIT 许可，作者 Samara M / claration） · 修改：六个补丁（原文附在本页）。 · 0001-anisette-v3-server.patch：默认 anisette 服务器被 Apple 以 SRP -23782 拒绝的账号，才换到备用服务器重试一次，并按数据目录记住（同 s2a1 起）。 · 0002-2fa-coherent-identity-no-loop.patch：发给 Apple …
- [**v0.6.9**](https://github.com/jhaizhou-ops/S2Arm/releases/tag/v0.6.9) · 23 Nov 2026 · 7 files
  - S2Arm v0.6.9 这一版主修快照恢复：恢复不再删快照，Mac 上接不上时原地重开这一局；修复部分游戏 60 帧档两倍速；新增 iOS「分配玩家」与实体手柄改键；内存不够的设备起局前先提示。 \*This release mainly fixes snapshot restore: restoring never deletes a snapshot, and on Mac a session that cannot take the snapshot in place is relaunched; some games no longer run at double speed in …
- [**v0.6.8**](https://github.com/jhaizhou-ops/S2Arm/releases/tag/v0.6.8) · 22 Nov 2026 · 7 files
  - S2Arm v0.6.8 这是 0.6.7 的修复版：修复部分游戏首次打开时提示「地址空间不够」、无法启动；修复 Windows 认不出已连着的 iPhone；游戏中回到快照更稳；75 Hz 屏不再误降帧率档；新增 iPad 触控板 / 鼠标转视角与键位导入导出。 \*A fix release for 0.6.7: some games no longer refuse to start with an "address space" notice on first launch; Windows recognizes an iPhone that is already connected; …
- [**v0.6.7**](https://github.com/jhaizhou-ops/S2Arm/releases/tag/v0.6.7) · 21 Nov 2026 · 7 files
  - S2Arm v0.6.7 这是 0.6.6 的修复版：iPhone / iPad 上大游戏的即时存档重新能用；修复部分游戏开局黑屏 / 画面残缺；修复推送续传白白重推、Apple TV 推完核对失败；修复部分游戏在 iPad 上开着即时存档 30–40 秒闪退；「地址空间不够」少了误报、说法改成人话；导出时总会带上本版 S2Arm.ipa；新增 iPhone 存储页和 Mac 本地联机。 \*A fix release for 0.6.6: quick saves work again for big games on iPhone / iPad; some games no longer …
- [**v0.6.6**](https://github.com/jhaizhou-ops/S2Arm/releases/tag/v0.6.6) · 21 Nov 2026 · 7 files
  - S2Arm v0.6.6 这是 0.6.5 的修复版：修复 iPhone 上游戏声音反复断开；「导出…」导出通用 S2Arm 到文件夹时一并放上本版 S2Arm.ipa；修复 Mac 切到后台后帧率补丁被误关；修复 iOS 诊断包里中文日志变成乱码；检测更新不再收起正在填的 Apple ID 登录。 \*A fix release for 0.6.5: it fixes game audio repeatedly cutting out on iPhone; "Export…" to a folder for the universal S2Arm now includes this …

## Code the research quotes

The latest commit that touched each file on its branch.

- [`graphics/tools/direct/profiles/8e-raw/platform-vkjson.json` on HEAD](https://github.com/jhaizhou-ops/S2Arm/blob/HEAD/graphics/tools/direct/profiles/8e-raw/platform-vkjson.json): 21 Nov 2026 “出库×现编双翻等价门禁（#1836 PR-1）” · quoted in research/adreno-830/notes/translation-layers.md, research/adreno-830/notes/verification/translation-layers.verify.md
