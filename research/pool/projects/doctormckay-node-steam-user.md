# DoctorMcKay/node-steam-user

<!-- Written by kit/pool (python -m sourcepool). Edits here are overwritten; change research/pool/registry/ instead. -->

[doc] GitHub · https://github.com/DoctorMcKay/node-steam-user · checked monthly · followed because the research cites it 1 time

## Releases

- [**v5.2.3**](https://github.com/DoctorMcKay/node-steam-user/releases/tag/v5.2.3) · 25 May 2025
  - Fixed issue where errors thrown by webSession event handlers may get swallowed Full Changelog: https://github.com/DoctorMcKay/node-steam-user/compare/v5.2.2...v5.2.3
- [**v5.2.2**](https://github.com/DoctorMcKay/node-steam-user/releases/tag/v5.2.2) · 21 May 2025
  - Fixed downloadFile hanging indefinitely if attempting to download a 0-byte file · Fixed error downloading chunks compressed with zstd Full Changelog: https://github.com/DoctorMcKay/node-steam-user/compare/v5.2.1...v5.2.2
- [**v5.2.1**](https://github.com/DoctorMcKay/node-steam-user/releases/tag/v5.2.1) · 1 May 2025
  - Fixed webLogOn retry timer not being cleared when connection ends (thanks to @Sadzurami in #516) · Fixed WebSocket disconnections not being properly flagged internally (thanks to @Sadzurami in #500) Full Changelog: https://github.com/DoctorMcKay/node-steam-user/compare/v5.2.0...v5.2.1
- [**v5.2.0**](https://github.com/DoctorMcKay/node-steam-user/releases/tag/v5.2.0) · 3 Sep 2024
  - #485 Added handling for new Steam notifications · notificationsReceived event · markNotificationsRead() · markAllNotificationsRead() Full Changelog: https://github.com/DoctorMcKay/node-steam-user/compare/v5.1.0...v5.2.0
- [**v5.1.0**](https://github.com/DoctorMcKay/node-steam-user/releases/tag/v5.1.0) · 3 Sep 2024
  - #471 Fixed incorrect documentation for getUserOwnedApps return type (thanks @simonkovtyk in #484) · #477 Fixed uncaught exceptions when reading and writing messages via TCP (thanks @Sadzurami in #475) · #476 Fixed machineName in logOn() not being reported to Steam during login · #487 Fixed …
- [**v5.0.10**](https://github.com/DoctorMcKay/node-steam-user/releases/tag/v5.0.10) · 5 Jun 2024
  - Fixed app crash when calling getInviteLinkInfo if user\_chat\_group\_state is null Full Changelog: https://github.com/DoctorMcKay/node-steam-user/compare/v5.0.9...v5.0.10
- [**v5.0.9**](https://github.com/DoctorMcKay/node-steam-user/releases/tag/v5.0.9) · 11 Apr 2024
  - Fixed "Already logged on" error being thrown when calling logOn() following a proxy connection failure (issue #481) Full Changelog: https://github.com/DoctorMcKay/node-steam-user/compare/v5.0.8...v5.0.9
- [**v5.0.8**](https://github.com/DoctorMcKay/node-steam-user/releases/tag/v5.0.8) · 6 Feb 2024
  - Fixed SteamUser automatically reconnecting after logOff() is called Full Changelog: https://github.com/DoctorMcKay/node-steam-user/compare/v5.0.7...v5.0.8
- [**v5.0.7**](https://github.com/DoctorMcKay/node-steam-user/releases/tag/v5.0.7) · 10 Jan 2024
  - Added check to throw an error if you attempt to call logOn() while a log on attempt is already ongoing Full Changelog: https://github.com/DoctorMcKay/node-steam-user/compare/v5.0.6...v5.0.7
- [**v5.0.6**](https://github.com/DoctorMcKay/node-steam-user/releases/tag/v5.0.6) · 10 Jan 2024
  - Fixed an issue where SteamUser may attempt to reconnect even after emitting error due to error during auth Full Changelog: https://github.com/DoctorMcKay/node-steam-user/compare/v5.0.5...v5.0.6
