# Verification of device-cooling-charging.md (PRELIMINARY, check still running)

Checker working file, 2 December 2026. This is an interim save; a full rewrite follows when the check is complete.

| id | interim verdict | what the source actually says | URL | date |
| --- | --- | --- | --- | --- |
| 01 | pending searches | Samsung Community thread opened: user asks whether a "magsafe cooler" will work and is safe on a "zfold 7"; one reply: "It looks like most of them require that they be plugged into USB to operate." No measurement. | https://us.community.samsung.com/t5/Fold-Flip-Phones/Zfold-7-Heat-Fan/m-p/3591364 (redirects to community.samsung.com/us/conversations/galaxy-z-series/Zfold-7-Heat-Fan/us_3591364) | 2026-06-12 |
| 02 | partly-confirmed | "Using the Wildlife Extreme stress test, the 9 Pro only scored 45% for stability with no accessories, but if you use the AeroActive cooler, that score jumps up to a staggering 98.5%." Sample: Pro Edition, 24 GB. Mode not stated. Confound: GSMArena says X Mode+ "only gets unlocked ... when you attach the AeroActive Cooler" and that in X Mode / X Mode+ "GPU performance is moderated in order to be maintained for as long as possible" (lower burst). Android Central: bare phone, X Mode, "nearly flawless 99.2%" in a 3DMark stress test at 52 C. | https://www.trustedreviews.com/reviews/asus-rog-phone-9-pro-edition ; https://www.gsmarena.com/asus_rog_phone_9_pro-review-2765p4.php ; https://www.androidcentral.com/phones/asus-rog-phone-9-pro-review | 2024-11-19 |
| 03 | pending (HotHardware blocks readers; archive copy 20261117174404 exists) | search snippet only so far: "The scores we've seen on Wild Life are a bit inconsistent" | https://hothardware.com/reviews/asus-rog-phone-9-pro-review?page=2 | 2024-11-25 |
| 05 | confirmed | Table: Galaxy S24 FE best 4043 / lowest 1963 / 48.6%; with cooler 3929 / 2807 / 71.4%; spec "Fan Power Consumption 0.81W", "Supports up to 90mm wide mobile devices"; three runs, one per condition | https://pokde.net/review/cooler-master-cryo-phone-cooler-review | 2024-10-11 |
| 12 | pending | Cryo "up to 90mm wide"; KryoZon S9 "Magnetic + clip, phones up to 92mm"; Notebookcheck 4.2 x 158.4 x 143.2 mm, 8.9 mm folded | see claim | |
| 15 | confirmed | Tom's Guide text as quoted | tomsguide URL | 2026-08-04 |
| 26 | partly (TechWiser confirmed; Android Authority not yet opened) | TechWiser: "While you can manually add any other app to Game Booster, it will simply show a toast message saying, 'This app isn't a game. Some features will not work.' ... bypass charging won't work, and the battery percentage will increase." | https://techwiser.com/samsungs-bypass-charging-feature-what-is-it-and-how-to-enable-it/ | 2024-12-24 |
| 28 | confirmed | SammyGuru and GSMArena text as quoted | sammyguru / gsmarena | 2026-09-24 ; 2025-03-15 |
| 31 | confirmed (numbers) | Techibee text as quoted | techibee | 2025-05-21 |
| 44 | confirmed with addition | README lines 16, 45, 142; thermal.py 91-98 abs(current_now); bench.py 56; bench.py 148 and 465 also log a per-sample `charging` flag | repository | 2026-12-02 |
| 45 | pending | | | |
| 46 | pending | | | |
