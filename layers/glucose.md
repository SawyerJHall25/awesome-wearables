# Glucose

The open continuous-glucose and insulin stack.

619 projects in 32 groups. Generated from [`data/projects/glucose.jsonl`](../data/projects/glucose.jsonl); to add one, see [CONTRIBUTING](../CONTRIBUTING.md). [Back to the index](../README.md).

[Watch faces and complications](#watch-faces-and-complications) · [Desktop and terminal displays](#desktop-and-terminal-displays) · [Pump drivers and protocols](#pump-drivers-and-protocols) · [Home automation and voice](#home-automation-and-voice) · [Hardware glucose displays](#hardware-glucose-displays) · [Nightscout uploaders and bridges](#nightscout-uploaders-and-bridges) · [Automated insulin delivery](#automated-insulin-delivery) · [Medtronic](#medtronic) · [Nightscout hosting](#nightscout-hosting) · [Libre protocol work](#libre-protocol-work) · [Simulators](#simulators) · [DIY transmitters and readers](#diy-transmitters-and-readers) · [Dexcom protocol work](#dexcom-protocol-work) · [Documentation](#documentation) · [Other CGM drivers](#other-cgm-drivers) · [Tidepool](#tidepool) · [Dexcom Share clients](#dexcom-share-clients) · [LibreLinkUp and LibreView clients](#librelinkup-and-libreview-clients) · [Blood glucose meters](#blood-glucose-meters) · [CGM apps (direct sensor)](#cgm-apps-direct-sensor) · [Glucose analysis](#glucose-analysis) · [Follower and monitor apps](#follower-and-monitor-apps) · [Nightscout API clients](#nightscout-api-clients) · [Autotune and settings tools](#autotune-and-settings-tools) · [Nightscout server](#nightscout-server) · [Reports and analysis on Nightscout](#reports-and-analysis-on-nightscout) · [Dexcom official API](#dexcom-official-api) · [Formats and standards](#formats-and-standards) · [Glucose prediction](#glucose-prediction) · [Diabetes](#diabetes) · [Data donation](#data-donation) · [Insulin pens](#insulin-pens)

## Watch faces and complications

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Glance](https://github.com/Rytiggy/Glance) | Fitbit watch face showing CGM glucose from Nightscout, Dexcom or xDrip in mg/dL or mmol/L. | Fitbit | GPL-3.0 | 103 | 2025-06 |
| [urchin-cgm](https://github.com/mddub/urchin-cgm) (quiet) | Configurable Pebble watch face graphing CGM data from Nightscout. | Pebble | MIT | 58 | 2022-03 |
| [xDrip--Tasker-Tizen-Watchface-Integration](https://github.com/FreDiabetics/xDrip--Tasker-Tizen-Watchface-Integration) (quiet) | Tasker and WatchMaker project feeding xDrip+ glucose to watch faces. | Samsung Gear | unknown | 56 | 2021-05 |
| [cgm-pebble](https://github.com/nightscout/cgm-pebble) (quiet) | Original Nightscout watch face for Pebble. | Pebble | BSD-2-Clause | 31 | 2016-04 |
| [GARMIN-xDrip-Spike-Nightscout-Watchface](https://github.com/swissalpine/GARMIN-xDrip-Spike-Nightscout-Watchface) | Garmin watch face for xDrip, Spike or Nightscout glucose. | Garmin | unknown | 31 | 2025-09 |
| [xdrip-watchface-collection](https://github.com/twinko/xdrip-watchface-collection) (quiet) | Collection of watch faces adapted for the xDrip build that drives Amazfit watches. | Amazfit | unknown | 29 | 2023-11 |
| [FLwatch](https://github.com/poml88/FLwatch) | iOS and watchOS app showing glucose from the FreeStyle Libre cloud with insulin-on-board graphs. | Apple Watch | MIT | 27 | 2026-11 |
| [nsapple](https://github.com/Perceptus/nsapple) (quiet) | Apple Watch app for Nightscout and Loop users. | Apple Watch | unknown | 26 | 2020-07 |
| [XdripWidgetForAmazfit-Klaus](https://github.com/Klaus3d3/XdripWidgetForAmazfit-Klaus) (quiet) | Amazfit springboard widget showing glucose from xDrip+. | Amazfit | unknown | 23 | 2018-07 |
| [xDrip-Watchface](https://github.com/Klaus3d3/xDrip-Watchface) (quiet) | Watch face and background service for Amazfit Pace and Stratos working with xDrip+. | Amazfit Pace, Amazfit Stratos | Apache-2.0 | 21 | 2020-02 |
| [Amazfit-watchface-Xdrip-guide](https://github.com/twinko/Amazfit-watchface-Xdrip-guide) (quiet) | Guide to adapting Amazfit watch faces for xDrip support. | Amazfit | unknown | 19 | 2024-01 |
| [nsfitbit](https://github.com/sulkaharo/nsfitbit) (quiet) | Nightscout watch face for Fitbit. | Fitbit | AGPL-3.0 | 18 | 2024-11 |
| [Watchdrip-Xiaomi](https://github.com/miguelavh/Watchdrip-Xiaomi) | Syncs xDrip+ glucose to Xiaomi Mi Band 8 Pro and 9. | Mi Band 8 Pro, Mi Band 9 | unknown | 16 | 2025-09 |
| [pancreabble](https://github.com/mddub/pancreabble) (quiet) | Sends OpenAPS loop status to a Pebble watch over Bluetooth. | Pebble | unknown | 13 | 2018-04 |
| [Dextrack](https://github.com/osa1/Dextrack) | Garmin watch face with blood glucose. | Garmin | GPL-3.0 | 12 | 2026-12 |
| [nightwear](https://github.com/rahim/nightwear) (quiet) | Standalone Nightscout watch face and complication for Wear OS 2. | Wear OS | GPL-3.0 | 12 | 2023-01 |
| [xDrip-pebble](https://github.com/jstevensog/xDrip-pebble) | Pebble watch face for xDrip. | Pebble | unknown | 12 | 2026-01 |
| [Enhance_d_Club_Glucose_Karoo](https://github.com/haspden/Enhance_d_Club_Glucose_Karoo) | Hammerhead Karoo bike computer app that shows CGM glucose from Nightscout. | Hammerhead Karoo | MIT | 11 | 2025-12 |
| [nightscout-apple-watch](https://github.com/nightscout/nightscout-apple-watch) (quiet) | Early Apple Watch viewer for Nightscout. | Apple Watch | MIT | 11 | 2015-11 |
| [watchSugar](https://github.com/adamawolf/watchSugar) (quiet) | Apple Watch extension showing Dexcom Share glucose on the watch face. | Apple Watch | MIT | 11 | 2016-02 |
| [garminWatch](https://github.com/Artificial-Pancreas/garminWatch) (quiet) | Garmin watch faces and data fields for iAPS. | Garmin | Apache-2.0 | 10 | 2023-06 |
| [Nightscout-supercgm](https://github.com/sgitaize/Nightscout-supercgm) | Nightscout Pebble watch face in 14-segment digit style. | Pebble | MIT | 10 | 2026-10 |
| [dexcomedy](https://github.com/aud/dexcomedy) (quiet) | Fitbit clock face for Dexcom readings. | Fitbit | unknown | 9 | 2023-01 |
| [scoutwatch](https://github.com/dhermanns/scoutwatch) (quiet) | Apple Watch app that shows Nightscout glucose. | Apple Watch | unknown | 8 | 2016-05 |
| [Kerfstok](https://github.com/j-kaltes/Kerfstok) | Garmin watch app from the Juggluco author that shows glucose sent by Juggluco. | Garmin | unknown | 7 | 2026-07 |
| [fitbit-librelinkup](https://github.com/c99koder/fitbit-librelinkup) (quiet) | Shows the latest LibreLinkUp glucose on a Fitbit OS 5 device. | Fitbit | Apache-2.0 | 6 | 2023-06 |
| [cgm-pebble-splitscreen](https://github.com/nightscout/cgm-pebble-splitscreen) (quiet) | Pebble app showing two Nightscout sites at once. | Pebble | unknown | 4 | 2016-01 |
| [dotscout-garmin](https://github.com/AlFontal/dotscout-garmin) | Garmin Connect IQ watch face with Nightscout, xDrip+ or AndroidAPS glucose next to dot-matrix time. | Garmin | MIT | 3 | 2026-11 |
| [GarminService](https://github.com/janvv/GarminService) | Garmin integration plugin for Loop. | Garmin | BSD-2-Clause | 3 | 2025-04 |
| [GlucoseGlance](https://github.com/dgsmith/GlucoseGlance) (quiet) | Dexcom glucose on Apple Watch complications and app. | Apple Watch | MIT | 3 | 2021-10 |
| [ollee-glycemia](https://github.com/dlvoy/ollee-glycemia) | Android bridge from xDrip, GlucoDataHandler or Nightscout to the Ollee Watch. | Ollee Watch | MIT | 3 | 2026-11 |
| [FreeAPSXGarmin](https://github.com/ivalkou/FreeAPSXGarmin) (quiet) | Garmin watch app for FreeAPS X. | Garmin | unknown | 2 | 2023-04 |
| [GlucoRitm](https://github.com/ionfren/GlucoRitm) | Android and Wear OS Libre glucose monitoring project. | Wear OS | unknown | 2 | 2026-12 |
| [NightscoutJr](https://github.com/Bal00/NightscoutJr) (quiet) | Pebble Nightscout watch face for young users. | Pebble | unknown | 2 | 2017-03 |
| [pebble-dexcom-share-cgm](https://github.com/pauleeeeee/pebble-dexcom-share-cgm) (quiet) | Updated Dexcom Share watch face for Pebble. | Pebble | Apache-2.0 | 2 | 2021-12 |
| [Tizen-wearable-nightscout-BG](https://github.com/RJGns/Tizen-wearable-nightscout-BG) (quiet) | Tizen watch widget querying the Nightscout API. | Samsung Gear | unknown | 2 | 2023-09 |
| [NinjaSugar](https://github.com/mrklos/NinjaSugar) | Zepp OS watch app that fetches Libre glucose and shows it on the watch. | Zepp OS | GPL-3.0 | 1 | 2025-05 |
| [CrimsonBearPebbleWatchFace](https://github.com/dabear/CrimsonBearPebbleWatchFace) | CGM watch faces for current Pebble Time 2 and Round 2 hardware fed by Nightscout. | Pebble Time 2 | MIT | 0 | 2026-11 |
| [fitbit-guhrli-core](https://github.com/oswalde-p/fitbit-guhrli-core) (quiet) | Library letting Fitbit OS apps fetch and draw CGM data. | Fitbit | GPL-3.0 | 0 | 2021-08 |
| [Garmin7-Connector](https://github.com/miketosh/Garmin7-Connector) | Experimental research into a direct Bluetooth link from Garmin Connect IQ watches to Dexcom G7 sensors. | Garmin, Dexcom G7 | unknown | 0 | 2026-11 |
| [GarminSmartwatchKit](https://github.com/dabear/GarminSmartwatchKit) | Experimental LoopKit plugin treating a Garmin Connect IQ watch as a smartwatch display, derived from Trio. | Garmin | MIT | 0 | 2026-12 |
| [LupedPebbleWatchFace](https://github.com/dabear/LupedPebbleWatchFace) | Loop-styled Pebble CGM face fed directly by Loop or Trio over Bluetooth. | Pebble | unknown | 0 | 2026-12 |
| [SugarField](https://github.com/psjostrom/SugarField) | Garmin data fields for runners with type 1 diabetes, fed by the xDrip web service. | Garmin | MIT | 0 | 2026-08 |
| [zepp-libre-monitor](https://github.com/adamodev2/zepp-libre-monitor) | Amazfit Active 2 app for Libre 2 glucose monitoring. | Amazfit Active 2 | unknown | 0 | 2026-11 |
| [ZightScout](https://github.com/marcioamaro/ZightScout) | Nightscout glucose monitor for Amazfit and Zepp OS watches. | Amazfit, Zepp OS | unknown | 0 | 2026-12 |
| [Blood Glucose Widget (xdrip)](https://github.com/espruino/BangleApps/tree/master/apps/widbgjs) | Bangle.js widget that shows glucose sent from xDrip+ by a phone helper app. | Bangle.js 2 | MIT |  |  |

## Desktop and terminal displays

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [FloatingGlucose](https://github.com/dabear/FloatingGlucose) (archived) | .NET app that shows the current glucose in a floating window on Windows. | glucose | GPL-3.0 | 74 | 2022-06 |
| [LibreLinkUpDesktop](https://github.com/Crazy-Marvin/LibreLinkUpDesktop) | Desktop app that fetches glucose from LibreLinkUp. | FreeStyle Libre | Apache-2.0 | 67 | 2026-12 |
| [nightscout-widget-electron](https://github.com/kashamalasha/nightscout-widget-electron) | Electron desktop widget showing the current Nightscout glucose. | glucose | GPL-3.0 | 58 | 2026-08 |
| [nightscout-osx-menubar](https://github.com/mddub/nightscout-osx-menubar) (quiet) | Early macOS menu bar view of Nightscout data. | glucose | MIT | 55 | 2019-01 |
| [NightscoutMenuBar](https://github.com/mpangburn/NightscoutMenuBar) (quiet) | Lightweight macOS menu bar app for Nightscout glucose. | glucose | MIT | 55 | 2022-07 |
| [GlucoseTray](https://github.com/Delubear/GlucoseTray) | Windows tray icon showing the current glucose from Nightscout or Dexcom. | Dexcom | MIT | 47 | 2026-11 |
| [glucostatusfx](https://github.com/HanSolo/glucostatusfx) | JavaFX glucose status monitor for Nightscout. | glucose | Apache-2.0 | 36 | 2026-04 |
| [nightscout-menu-bar](https://github.com/gabe565/nightscout-menu-bar) | Shows live Nightscout glucose in the system menu bar on macOS, Windows and Linux. | glucose | MIT | 33 | 2026-12 |
| [nightscout-ps1](https://github.com/TooTallNate/nightscout-ps1) (quiet) | Renders the latest Nightscout glucose in the shell prompt. | glucose | MIT | 21 | 2023-10 |
| [Trayscout](https://github.com/ThielHater/Trayscout) | Nightscout client that shows the glucose level in the Windows system tray. | glucose | MIT | 21 | 2025-01 |
| [luka-mini](https://github.com/kylebshr/luka-mini) | Dexcom CGM readings in the macOS menu bar. | glucose | MIT | 20 | 2026-09 |
| [MMM-Nightscout](https://github.com/bureus/MMM-Nightscout) (quiet) | MagicMirror module that shows the current Nightscout glucose. | glucose | unknown | 16 | 2024-01 |
| [nightscout-chrome](https://github.com/legoandmars/nightscout-chrome) (quiet) | Chrome extension that shows Nightscout glucose in the toolbar. | glucose | MIT | 14 | 2022-09 |
| [glucose-ticker](https://github.com/nielsmaerten/glucose-ticker) | Shows Nightscout glucose in the Windows taskbar. | glucose | MIT | 13 | 2026-12 |
| [gnome-nightscout](https://github.com/jeroenwtf/gnome-nightscout) | GNOME Shell extension that shows data from a Nightscout site. | glucose | GPL-2.0 | 13 | 2026-10 |
| [tmux-xdrip](https://github.com/Cian911/tmux-xdrip) (quiet) | tmux status-bar plugin showing glucose from xDrip. | glucose | unknown | 13 | 2024-10 |
| [nightscout-discord-rich-presence](https://github.com/legoandmars/nightscout-discord-rich-presence) (quiet) | Shows Nightscout glucose as Discord rich presence. | glucose | MIT | 11 | 2023-10 |
| [nightscout-watcher](https://github.com/SergeyRock/nightscout-watcher) (quiet) | Desktop client drawing the Nightscout glucose chart on Windows, Linux and macOS. | glucose | unknown | 11 | 2023-08 |
| [dextop](https://github.com/3v0k4/dextop) | Desktop app showing real-time Dexcom readings. | glucose | unknown | 10 | 2025-12 |
| [glucobar](https://github.com/jackfaz/glucobar) | Shows Libre, Dexcom or Nightscout glucose on the Windows taskbar or tray, a desktop panel, or the Mac menu bar. | FreeStyle Libre, Dexcom | MIT | 9 | 2026-11 |
| [streamdeck-nightscout](https://github.com/gabe565/streamdeck-nightscout) | Elgato Stream Deck plugin that shows Nightscout glucose on a key. | glucose | MIT | 9 | 2026-12 |
| [libre-monitor](https://github.com/bsalgueiro/libre-monitor) | Desktop widget for your own FreeStyle Libre data via LibreLinkUp on Windows and macOS. | glucose | MIT | 8 | 2026-12 |
| [waybar-dexcom](https://github.com/Narmis-E/waybar-dexcom) | Waybar module that shows Dexcom readings on a Wayland desktop. | glucose | GPL-3.0 | 6 | 2025-05 |
| [cgmbar](https://github.com/jwoglom/cgmbar) | macOS status bar widget for Nightscout CGM data. | glucose | unknown | 5 | 2026-05 |
| [glucmon](https://github.com/dsegovia90/glucmon) | Cross-platform system tray glucose monitor for Nightscout. | glucose | Apache-2.0 | 5 | 2026-03 |
| [macscout](https://github.com/thiagomsoares/macscout) | macOS app that shows Nightscout glucose in the notch area. | glucose | MIT | 5 | 2026-07 |
| [nightscout-widget-kde](https://github.com/cominixo/nightscout-widget-kde) (quiet) | Simple KDE Plasma widget reading Nightscout. | glucose | GPL-3.0 | 5 | 2023-05 |
| [DexViewer](https://github.com/Narmis-E/DexViewer) (quiet) | GTK 4 viewer for Dexcom CGM data via pydexcom. | glucose | GPL-3.0 | 4 | 2023-11 |
| [freestyle-libre-xbar](https://github.com/timoschlueter/freestyle-libre-xbar) (quiet) | xbar plugin that shows FreeStyle Libre 3 glucose in the macOS menu bar. | glucose | MIT | 4 | 2021-12 |
| [GlucoTV](https://github.com/Matze1985/GlucoTV) (quiet) | Kodi add-on that overlays Nightscout glucose on the TV. | glucose | unknown | 4 | 2019-05 |
| [gnome-cgm-panel](https://github.com/bramgn/gnome-cgm-panel) | GNOME Shell panel indicator for glucose with support for several CGM sources. | glucose | GPL-3.0 | 4 | 2026-11 |
| [DeckScout](https://github.com/scampeer/DeckScout) | Stream Deck plugin for monitoring Nightscout glucose. | glucose | unknown | 3 | 2026-05 |
| [dexcom-vs-code-extension](https://github.com/borkod/dexcom-vs-code-extension) | VS Code extension that shows the latest Dexcom Share reading in the status bar. | glucose | MIT | 3 | 2025-10 |
| [Glucose-Monitor](https://github.com/andre-weiss/Glucose-Monitor) | KDE Plasma 6 widget showing current glucose from FreeStyle Libre via LibreLinkUp. | glucose | unknown | 3 | 2026-04 |
| [nightscout-tray](https://github.com/christian-maigaard/nightscout-tray) (quiet) | Cross-platform Electron tray app showing real-time Nightscout glucose. | glucose | GPL-3.0 | 3 | 2022-11 |
| [streamdeck-librelink-plugin](https://github.com/Leczok12/streamdeck-librelink-plugin) | Stream Deck plugin that shows LibreLinkUp glucose in real time. | glucose | MIT | 3 | 2025-10 |
| [Libre-Link-Up-Tray](https://github.com/liubquanti/Libre-Link-Up-Tray) (archived) | Native Windows tray app with LibreLinkUp glucose history and current level. | glucose | GPL-3.0 | 2 | 2026-03 |
| [LibreBarMacOS](https://github.com/mounirelchoueiri/LibreBarMacOS) | macOS menu bar app for LibreLinkUp or Nightscout glucose. | glucose | MIT | 2 | 2026-09 |
| [librelinkup-rust-desktop](https://github.com/russellmilliner/librelinkup-rust-desktop) | Native Rust and KDE Plasma 6 glucose monitor for LibreLinkUp. | glucose | Apache-2.0 | 2 | 2026-12 |
| [sugarrush](https://github.com/ronaldlokers/sugarrush) | Terminal UI for Nightscout CGM data written in Rust with Ratatui. | glucose | MIT | 0 | 2026-10 |

## Pump drivers and protocols

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [rileylink](https://github.com/ps2/rileylink) (quiet) | Open hardware and firmware for RileyLink, the sub-GHz-to-BLE bridge that lets phones talk to older pumps. | RileyLink | MIT | 155 | 2019-12 |
| [openomni](https://github.com/openaps/openomni) | Documentation and library for decoding Omnipod Eros radio communications. | Omnipod Eros | MIT | 153 | 2026-05 |
| [OmniCore](https://github.com/winemug/OmniCore) | Phone app to control Omnipod pods. | Omnipod Eros | MIT | 104 | 2026-11 |
| [controlX2](https://github.com/jwoglom/controlX2) | Android and Wear OS app for Tandem Mobi and t:slim X2 pumps built on pumpX2. | Tandem t:slim X2, Tandem Mobi | unknown | 81 | 2026-11 |
| [pumpX2](https://github.com/jwoglom/pumpX2) | Java library implementing the reverse-engineered Bluetooth protocol of Tandem Mobi and t:slim X2 pumps. | Tandem t:slim X2, Tandem Mobi | MIT | 75 | 2026-12 |
| [rileylink_ios](https://github.com/ps2/rileylink_ios) (quiet) | iOS frameworks for RileyLink-compatible BLE devices. | RileyLink | MIT | 74 | 2023-03 |
| [omnipy](https://github.com/winemug/omnipy) (quiet) | Python control of Omnipod Eros pods. | Omnipod Eros | MIT | 64 | 2022-10 |
| [pingrf](https://github.com/mariusae/pingrf) (quiet) | Radio stack for the Animas OneTouch Ping pump. | Animas OneTouch Ping | BSD-3-Clause | 40 | 2022-02 |
| [open_source_insulin_pump](https://github.com/UCBioengineering/open_source_insulin_pump) (quiet) | Software and hardware files for building an open source insulin pump (research). | glucose | unknown | 28 | 2023-04 |
| [SightRemote](https://github.com/TebbeUbben/SightRemote) (archived) | Android app that remotely controlled the Accu-Chek Insight pump; folded into AndroidAPS. | Accu-Chek Insight | GPL-3.0 | 28 | 2021-11 |
| [subg_rfspy](https://github.com/ps2/subg_rfspy) (quiet) | General-purpose CC111x firmware for sub-GHz radio, used in RileyLink. | RileyLink | MIT | 26 | 2020-11 |
| [DashAAPS](https://github.com/andyrozman/DashAAPS) (quiet) | Small app for testing Omnipod DASH scenarios for AndroidAPS. | Omnipod DASH | unknown | 24 | 2020-01 |
| [IINTS](https://github.com/python35/IINTS) | Low-cost open insulin pump project in Python aimed at affordability. | glucose | MIT | 23 | 2026-10 |
| [ypsopump-research](https://github.com/SandraK82/ypsopump-research) | Reverse-engineering documentation and AndroidAPS driver for the Ypsomed YpsoPump. | YpsoPump | MIT | 20 | 2026-02 |
| [DashKit](https://github.com/tidepool-org/DashKit) (quiet) | Tidepool's Loop pump manager for Omnipod DASH. | Omnipod DASH | BSD-2-Clause | 15 | 2023-02 |
| [OmnipodKit](https://github.com/loopandlearn/OmnipodKit) | One open interface for all Omnipod types in open AID systems. | Omnipod Eros, Omnipod DASH | unknown | 15 | 2026-12 |
| [tconnectpatcher](https://github.com/jwoglom/tconnectpatcher) (archived) | Patcher for the Tandem t:connect Android app. | Tandem t:slim X2 | unknown | 14 | 2022-12 |
| [ccprog](https://github.com/ps2/ccprog) (quiet) | Bit-banged GPIO programmer for Chipcon CC1110 chips. | RileyLink | unknown | 13 | 2016-09 |
| [MedtrumKit](https://github.com/jbr7rr/MedtrumKit) | Loop pump manager for Medtrum patch pumps over Bluetooth. | Medtrum TouchCare Nano | MIT | 13 | 2026-12 |
| [orangelink-feature-patch](https://github.com/jlucasvt/orangelink-feature-patch) (quiet) | Patch files and script adding OrangeLink features to a Loop or FreeAPS workspace. | OrangeLink | unknown | 13 | 2021-08 |
| [OmniBLE](https://github.com/LoopKit/OmniBLE) | Loop pump manager for Omnipod DASH pods over Bluetooth. | Omnipod DASH | MIT | 11 | 2026-05 |
| [RileyLink-Water-Resistant-Wireless-Charging-Case](https://github.com/ian-dee/RileyLink-Water-Resistant-Wireless-Charging-Case) (quiet) | Water-resistant wireless-charging case for the RileyLink. | RileyLink | unknown | 11 | 2020-10 |
| [DanaKit](https://github.com/bastiaanv/DanaKit) | Pump manager for Dana-i and DanaRS pumps in open AID apps on iOS. | Dana-i, DanaRS | MIT | 10 | 2026-12 |
| [omnipod_rf](https://github.com/ps2/omnipod_rf) (quiet) | Experimental Python decoding of Omnipod radio packets from SDR captures. | Omnipod Eros | unknown | 10 | 2016-06 |
| [OmniLoopMessageParser](https://github.com/marionbarker/OmniLoopMessageParser) | Parses Omnipod messages from Loop, FreeAPS X, iAPS and Trio log files. | Omnipod Eros, Omnipod DASH | unknown | 6 | 2026-07 |
| [tslim-usb-experiment](https://github.com/creffett/tslim-usb-experiment) (quiet) | Experiment reading data from a t:slim X2 over USB. | Tandem t:slim X2 | MIT | 6 | 2019-03 |
| [aaps-apex-driver](https://github.com/russoturisto2026-create/aaps-apex-driver) | AndroidAPS driver for the Apex TruCare III insulin pump. | Apex TruCare III | AGPL-3.0 | 5 | 2026-12 |
| [danars-js](https://github.com/bastiaanv/danars-js) (quiet) | JavaScript implementation of the DanaRS pump protocol. | DanaRS | unknown | 5 | 2024-01 |
| [jomnipod](https://github.com/tias79/jomnipod) (quiet) | Java library for parsing IBF files from the Omnipod PDM. | Omnipod | MIT | 5 | 2020-02 |
| [TandemKit](https://github.com/jwoglom/TandemKit) | LoopKit pump driver for the Tandem Mobi on iOS. | Tandem Mobi | MIT | 4 | 2026-12 |
| [faBolus](https://github.com/faBolus-app/faBolus) | iOS host app with watch and Garmin remotes for Tandem remote bolus, built on TandemKit. | Tandem Mobi | MIT | 3 | 2026-12 |
| [Telesto](https://github.com/pettypavlow/Telesto) (quiet) | Android app to remotely control an Accu-Chek Insight pump. | Accu-Chek Insight | AGPL-3.0 | 3 | 2018-10 |
| [dash](https://github.com/winemug/dash) (quiet) | Omnipod DASH development, testing and integration. | Omnipod DASH | unknown | 2 | 2019-04 |
| [decoding-omnipod](https://github.com/bewest/decoding-omnipod) (quiet) | Early notes on decoding Omnipod data. | Omnipod Eros | unknown | 2 | 2016-04 |
| [DanaRsProtocol](https://github.com/Albert78/DanaRsProtocol) | Clean protocol implementation for BLE communication with DanaRS and Dana-i pumps. | DanaRS, Dana-i | unknown | 1 | 2026-09 |
| [OmniKit](https://github.com/LoopKit/OmniKit) | Loop pump manager for Omnipod Eros pods via RileyLink. | Omnipod Eros | unknown | 1 | 2026-05 |
| [nrf52_rileylink](https://github.com/ps2/nrf52_rileylink) (quiet) | Setup notes for an nRF52-based RileyLink. | RileyLink | unknown | 0 | 2021-01 |

## Home automation and voice

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [librelink](https://github.com/gillesvs/librelink) | Home Assistant integration that reads FreeStyle Libre glucose from LibreLinkUp. | FreeStyle Libre 2, FreeStyle Libre 3 | MIT | 75 | 2025-10 |
| [LibreView-HomeAssistant](https://github.com/PTST/LibreView-HomeAssistant) | Home Assistant integration for LibreView/LibreLinkUp sensor data. | FreeStyle Libre 2, FreeStyle Libre 3 | MIT | 45 | 2026-07 |
| [Home-Assistant-Carelink](https://github.com/yo-han/Home-Assistant-Carelink) | Unofficial Home Assistant component for Medtronic CareLink pump and CGM data. | Medtronic MiniMed 780G | MIT | 43 | 2026-12 |
| [gluco-check](https://github.com/nielsmaerten/gluco-check) (archived) | Google Assistant action that reads glucose from Nightscout. | glucose | MIT | 27 | 2023-10 |
| [nightscout-assistant](https://github.com/nielsmaerten/nightscout-assistant) (archived) | Nightscout for Google Home and Google Assistant. | glucose | MIT | 26 | 2022-03 |
| [librelink](https://github.com/dodog/librelink) | Home Assistant LibreLinkUp integration, separately maintained. | FreeStyle Libre 2, FreeStyle Libre 3, FreeStyle Libre | MIT | 24 | 2026-11 |
| [diabot](https://github.com/discord-diabetes/diabot) | Diabetes-oriented chatbot for Discord servers. | glucose | unknown | 23 | 2026-12 |
| [homeassistant-sugartv-card](https://github.com/wiltodelta/homeassistant-sugartv-card) | Home Assistant dashboard card showing glucose, trend and last reading from Dexcom, Nightscout or Libre sources. | glucose | MIT | 22 | 2026-12 |
| [home-assistant-camaps-fx-adapter](https://github.com/Faltenreich/home-assistant-camaps-fx-adapter) | Android app that reads CamAPS FX notifications and sends glucose to Home Assistant. | CamAPS FX | Apache-2.0 | 8 | 2026-03 |
| [MMM-SugarValue](https://github.com/balharrie/MMM-SugarValue) | Unofficial MagicMirror module for Dexcom G6. | Dexcom G6 | MIT | 6 | 2026-12 |
| [hueglucose](https://github.com/dabear/hueglucose) (quiet) | Changes Philips Hue light colour by glucose level. | glucose | unknown | 5 | 2018-11 |
| [ioBroker.libre](https://github.com/TA2k/ioBroker.libre) | ioBroker adapter for FreeStyle Libre via LibreLinkUp. | FreeStyle Libre 2, FreeStyle Libre 3 | MIT | 5 | 2025-10 |
| [Yandex-Alice-Libre](https://github.com/l1vesgood/Yandex-Alice-Libre) | Yandex Alice voice skill for FreeStyle Libre data (Russian-language). | FreeStyle Libre 2 | MIT | 5 | 2025-08 |
| [librelinkup](https://github.com/jrsmile/librelinkup) (quiet) | Home Assistant custom integration for LibreLinkUp. | FreeStyle Libre 2, FreeStyle Libre 3 | MIT | 4 | 2023-12 |
| [DexcomTasker](https://github.com/mx11de/DexcomTasker) (quiet) | Tasker script that reads the Dexcom G6 app and sends glucose to a watch via WatchMaker. | Dexcom G6 | unknown | 3 | 2020-02 |
| [GlucoProxBLE](https://github.com/juehv/GlucoProxBLE) (quiet) | Re-broadcasts xDrip glucose as BLE advertisements for nearby devices. | glucose | MIT | 3 | 2020-02 |
| [ha-nightscout-v3](https://github.com/savek-cc/ha-nightscout-v3) | Home Assistant integration for Nightscout using the v3 API. | glucose | MIT | 3 | 2026-04 |
| [ha-sugarsense](https://github.com/sugarsense/ha-sugarsense) | Home Assistant sensors fed by the Sugar Sense app for Libre, Dexcom or Nightscout users. | glucose | MIT | 3 | 2026-12 |
| [medtrum-easyview](https://github.com/sapk/medtrum-easyview) | Unofficial Medtrum EasyView integration for Home Assistant. | Medtrum TouchCare Nano | MIT | 3 | 2026-02 |
| [dexcom-osc-bridge](https://github.com/james-coder/dexcom-osc-bridge) | Broadcasts Dexcom CGM readings to the VRChat chatbox over OSC. | Dexcom G7 | unknown | 2 | 2026-02 |
| [glookup-ha-integration](https://github.com/mmxca/glookup-ha-integration) | Read-only Home Assistant integration for Glooko (Omnipod 5 pump data). | Omnipod 5 | MIT | 2 | 2026-10 |
| [ha-librelinkup](https://github.com/rumpelbaer/ha-librelinkup) | Home Assistant integration for FreeStyle LibreLinkUp data. | FreeStyle Libre 2, FreeStyle Libre 3 | MIT | 2 | 2026-10 |
| [ha-nightscout-extended](https://github.com/aperetti/ha-nightscout-extended) | Home Assistant Nightscout integration adding insulin and carbs on board and forecasts. | glucose | MIT | 2 | 2026-11 |
| [home-assistant-dexcom](https://github.com/juhakankaanpaa/home-assistant-dexcom) (quiet) | Custom Home Assistant integration for Dexcom sensor data. | Dexcom G6, Dexcom G7 | MIT | 2 | 2020-06 |
| [HueBG](https://github.com/ericmargadonna/HueBG) (quiet) | Ties Philips Hue lights to Dexcom or other CGM readings. | glucose | unknown | 2 | 2022-02 |
| [librelink-extended-card](https://github.com/dodog/librelink-extended-card) | Home Assistant card for LibreLink with trend arrow, deltas and sensor expiry. | glucose | GPL-3.0 | 2 | 2026-08 |
| [nocturne-homeassistant](https://github.com/ryceg/nocturne-homeassistant) | Home Assistant integration for the Nocturne diabetes platform. | glucose | unknown | 2 | 2026-12 |
| [NightScout_telegram_bot](https://github.com/NobleTyler/NightScout_telegram_bot) (quiet) | Telegram bot that queries a personal Nightscout site. | glucose | unknown | 1 | 2022-11 |
| [alexa-blood-glucose](https://github.com/Nightscou2018/alexa-blood-glucose) (quiet) | Alexa skill and Lambda function reading glucose and trend from Nightscout. | glucose | Apache-2.0 | 0 | 2018-08 |
| [glucose-checker](https://github.com/TheSminx/glucose-checker) | Unofficial Alexa skill reading FreeStyle Libre glucose. | FreeStyle Libre 2 | unknown | 0 | 2026-04 |
| [ha-xdrip-local](https://github.com/mwinterstorm/ha-xdrip-local) | Home Assistant component reading xDrip+ directly from an Android phone on the local network. | glucose | unknown | 0 | 2026-11 |
| [loop-homeassistant](https://github.com/Camji55/loop-homeassistant) | Home Assistant integration for Loop showing live glucose, insulin on board and pump status via webhook. | glucose | MIT | 0 | 2026-07 |
| [lovelace-t1d-diabetes-card](https://github.com/Atlas-Night-Out/lovelace-t1d-diabetes-card) | Home Assistant Lovelace card for T1D data. | glucose | unknown | 0 | 2026-07 |
| [xDrip-SMS-bridge](https://github.com/amangasas/xDrip-SMS-bridge) | Sends xDrip glucose values to a phone number by SMS. | glucose | MIT | 0 | 2026-08 |
| [Home Assistant Dexcom integration](https://www.home-assistant.io/integrations/dexcom) | Home Assistant core integration that reads glucose from Dexcom Share. | Dexcom G6, Dexcom G7 | Apache-2.0 |  |  |
| [Home Assistant Nightscout integration](https://www.home-assistant.io/integrations/nightscout) | Home Assistant core integration that reads glucose and status from a Nightscout site. | glucose | Apache-2.0 |  |  |

## Hardware glucose displays

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [M5_NightscoutMon](https://github.com/mlukasek/M5_NightscoutMon) (quiet) | M5Stack desk monitor that shows Nightscout glucose with alarms. | glucose | GPL-3.0 | 213 | 2023-05 |
| [nightscout-clock](https://github.com/ktomy/nightscout-clock) | Firmware for LED desk clocks that shows a Nightscout glucose for caregivers, with many faces and a browser installer. | glucose | LGPL-2.1 | 204 | 2026-12 |
| [frixos](https://github.com/ArtLogicIKE/frixos) | Firmware for ESP32 projection clocks that can show CGM glucose alongside weather. | glucose | unknown | 81 | 2026-12 |
| [SugarPiDisplay](https://github.com/bassettb/SugarPiDisplay) (quiet) | Raspberry Pi e-paper display for CGM data from Dexcom or Nightscout. | glucose | MIT | 32 | 2023-08 |
| [DasKeyboard-Q-NightScout](https://github.com/shanselman/DasKeyboard-Q-NightScout) (quiet) | Colours Das Keyboard Q keys by the current Nightscout glucose. | glucose | GPL-2.0 | 30 | 2019-02 |
| [M5StickC_NightscoutMon](https://github.com/mlukasek/M5StickC_NightscoutMon) (quiet) | M5StickC version of the Nightscout desk monitor. | glucose | GPL-3.0 | 24 | 2024-05 |
| [NightscoutPyPortal](https://github.com/shanselman/NightscoutPyPortal) (quiet) | Nightscout glucose display for an Adafruit PyPortal. | glucose | unknown | 23 | 2019-06 |
| [sugarsense-display](https://github.com/sugarsense/sugarsense-display) | Firmware for a 25-dollar touchscreen that mirrors readings from the Sugar Sense app as a bedside glucose display. | glucose | MIT | 15 | 2026-11 |
| [Nightscout-TFT](https://github.com/Arakon/Nightscout-TFT) | Nightscout glucose display built from a Wemos D1 Mini and a small TFT screen. | glucose | unknown | 12 | 2025-05 |
| [glucose-viewer-pico](https://github.com/joelhi/glucose-viewer-pico) (quiet) | Raspberry Pi Pico display for FreeStyle Libre 2 readings in real time. | glucose | MIT | 10 | 2024-05 |
| [NixieGlucoseDisplay](https://github.com/ibll/NixieGlucoseDisplay) | Arduino-driven Nixie tube display for Dexcom data. | glucose | unknown | 8 | 2026-07 |
| [SugarClock](https://github.com/cdemeke/SugarClock) | Open firmware for the Ulanzi TC001 pixel clock that shows Dexcom Share glucose. | glucose | MIT | 8 | 2026-12 |
| [M5_StickC_xdrip_iOS](https://github.com/JohanDegraeve/M5_StickC_xdrip_iOS) | Firmware for an M5StickC that shows glucose received from xDrip4iOS over Bluetooth. | glucose | GPL-3.0 | 7 | 2026-01 |
| [SugarSentry](https://github.com/sam0jones0/SugarSentry) | Portable ESP32 e-ink glucose display using the Dexcom API. | glucose | MIT | 7 | 2025-04 |
| [Dexcom-ESP32-LED-Matrix](https://github.com/TooSpeedy/Dexcom-ESP32-LED-Matrix) (quiet) | Shows Dexcom readings on an ESP32 LED matrix. | glucose | unknown | 5 | 2023-07 |
| [ESP32-Nightscout-TFT](https://github.com/Arakon/ESP32-Nightscout-TFT) | Low-cost ESP32-C3 desktop display for Nightscout glucose. | glucose | MIT | 5 | 2025-10 |
| [xDripMonitor](https://github.com/DavideGavagnin/xDripMonitor) (quiet) | ESP8266 and OLED monitor for xDrip glucose. | glucose | unknown | 5 | 2024-01 |
| [LaMetric_Nightscout_monitor](https://github.com/mlukasek/LaMetric_Nightscout_monitor) | Nightscout glucose app for the LaMetric TIME clock. | glucose | GPL-3.0 | 4 | 2026-09 |
| [Nightscout-Pixoo](https://github.com/Prince25/Nightscout-Pixoo) | Shows Nightscout glucose on a Divoom Pixoo display. | glucose | unknown | 4 | 2026-05 |
| [sentinel-bg-monitor](https://github.com/McGeeLabs/sentinel-bg-monitor) | Personal glucose display and alert system on the Nightscout API. | glucose | MIT | 4 | 2026-01 |
| [M5StickC-Plus-xDrip4iOS](https://github.com/sergiotome/M5StickC-Plus-xDrip4iOS) (quiet) | M5StickC Plus firmware that shows xDrip4iOS readings. | glucose | GPL-3.0 | 3 | 2023-02 |
| [xiaozhi-spotpear-diabetes](https://github.com/rilucca/xiaozhi-spotpear-diabetes) | Diabetes monitor and alarm on a Xiaozhi ESP32 voice device. | glucose | unknown | 3 | 2026-04 |
| [cyd-librelinkup-glucose](https://github.com/mulscully/cyd-librelinkup-glucose) | LibreLinkUp glucose on the ESP32 'Cheap Yellow Display'. | glucose | MIT | 2 | 2026-10 |
| [GlucoView](https://github.com/sKribble45/GlucoView) | Wall-mounted e-paper glucose display. | glucose | unknown | 2 | 2026-07 |
| [nightscout_cyd](https://github.com/flyashi/nightscout_cyd) | Nightscout glucose on the ESP32 'Cheap Yellow Display'. | glucose | MIT | 2 | 2025-09 |
| [trmnl-nightscout](https://github.com/gabe565/trmnl-nightscout) | Renders Nightscout data to a TRMNL e-ink device. | glucose | MIT | 2 | 2026-12 |
| [SucroClock](https://github.com/sean-langley/SucroClock) | ESP32 glucose clock with direct cloud-provider connections and local web controls. | glucose | unknown | 1 | 2026-11 |
| [awtrix-bridge](https://github.com/DiaKEM/awtrix-bridge) | Sends glucose data to AWTRIX 3 pixel clocks over MQTT. | glucose | MIT | 0 | 2026-07 |
| [circuitpython-led-nightscout](https://github.com/nahog/circuitpython-led-nightscout) (quiet) | CircuitPython project that shows Nightscout glucose on LEDs. | glucose | MIT | 0 | 2023-11 |
| [M5Stack_xDripMon](https://github.com/psonnera/M5Stack_xDripMon) | M5Stack monitor that receives glucose from xDrip and xDrip4iOS over Bluetooth. | glucose | GPL-3.0 | 0 | 2026-08 |

## Nightscout uploaders and bridges

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [nightscout-librelink-up](https://github.com/timoschlueter/nightscout-librelink-up) | Script that polls LibreLinkUp, Abbott's follower cloud, and uploads FreeStyle Libre readings to Nightscout. | FreeStyle Libre 2, FreeStyle Libre 3, FreeStyle Libre | MIT | 300 | 2026-03 |
| [600SeriesAndroidUploader](https://github.com/pazaan/600SeriesAndroidUploader) (archived) | Android app that reads a Medtronic 600-series pump and its CGM through a Contour Next Link USB stick and uploads to Nightscout. | Medtronic MiniMed 600-series, Medtronic 600 series | MIT | 190 | 2022-05 |
| [tconnectsync](https://github.com/jwoglom/tconnectsync) | Syncs Tandem t:slim X2 and Mobi pump history, CGM readings and boluses from Tandem Source into Nightscout. | Tandem t:slim X2, Tandem Mobi | MIT | 186 | 2026-11 |
| [share2nightscout-bridge](https://github.com/nightscout/share2nightscout-bridge) | Older bridge that copies Dexcom Share readings into Nightscout; the Nightscout docs now point to nightscout-connect instead. | Dexcom G6, Dexcom G7 | unknown | 95 | 2026-03 |
| [minimed-connect-to-nightscout](https://github.com/nightscout/minimed-connect-to-nightscout) | Copies Medtronic CareLink Connect pump and Guardian sensor data into Nightscout. | Medtronic MiniMed 600-series, Medtronic MiniMed 780G | MIT | 55 | 2026-03 |
| [MedtronicUploader](https://github.com/arbox0/MedtronicUploader) (quiet) | Early Android uploader that read Medtronic pumps and Enlite sensors and sent the data to Nightscout. | Medtronic MiniMed | GPL-2.0 | 35 | 2019-05 |
| [nightscout-to-libreview](https://github.com/creepymonster/nightscout-to-libreview) (quiet) | Transfers Nightscout data to LibreView so clinicians who use LibreView can see it. | glucose | unknown | 33 | 2023-02 |
| [NightscoutLoader](https://github.com/gh-davidr/NightscoutLoader) (quiet) | Java app that synchronises meter and pump data with Nightscout and edits notes in bulk. | glucose | unknown | 33 | 2022-01 |
| [Esel](https://github.com/BernhardRo/Esel) | Android app that reads the Eversense app's data and passes it to xDrip+ or AndroidAPS. | Eversense | unknown | 32 | 2026-11 |
| [carelink-bridge](https://github.com/domien-f/carelink-bridge) | Sends Medtronic CareLink pump and CGM data to Nightscout by acting as the CareLink mobile app. | Medtronic MiniMed 780G | MIT | 24 | 2026-10 |
| [diasend-nightscout-bridge](https://github.com/burnedikt/diasend-nightscout-bridge) (archived) | Copies glucose, insulin and carb data from Diasend/Glooko into Nightscout, used by CamAPS FX users. | glucose | MIT | 19 | 2023-05 |
| [TidepoolToNightScoutSync](https://github.com/skalahonza/TidepoolToNightScoutSync) | Syncs boluses and carbs from Tidepool to Nightscout. | glucose | unknown | 15 | 2024-12 |
| [ottai-nightscout-uploader](https://github.com/pmakhotkin/ottai-nightscout-uploader) | Uploads glucose from Ottai or Syai follower accounts to Nightscout (Russian-language). | Ottai, Syai Ultra X1 | unknown | 12 | 2026-04 |
| [go-nsexporter-libreview](https://github.com/blutz1982/go-nsexporter-libreview) | Go tool that exports Nightscout data to LibreView. | glucose | unknown | 11 | 2025-01 |
| [Companion_FX](https://github.com/SandraK82/Companion_FX) | Companion app for the CamAPS FX closed loop that uploads its data to Nightscout. | CamAPS FX | MIT | 9 | 2026-01 |
| [dm2nsc](https://github.com/jwoglom/dm2nsc) | Script that uploads Diabetes:M app data to Nightscout. | glucose | unknown | 8 | 2025-02 |
| [nightscout-sisensingcgm-uploader](https://github.com/ImLovinIt/nightscout-sisensingcgm-uploader) | Python uploader that periodically copies Sibionics (Sisensing) CGM readings to Nightscout. | Sibionics GS1 | MIT | 8 | 2026-08 |
| [Libre2Link-Nightscout](https://github.com/steve8x8/Libre2Link-Nightscout) (quiet) | Extracts Libre 2 scan data from the LibreLink app database and uploads it to Nightscout. | FreeStyle Libre 2 | GPL-3.0 | 5 | 2022-08 |
| [glooko2nightscout-bridge](https://github.com/jpollock/glooko2nightscout-bridge) (quiet) | Bridge that syncs Glooko data into Nightscout, modelled on the Dexcom Share bridge. | glucose | MIT | 4 | 2018-06 |
| [google-fit-into-nightscout-importer](https://github.com/diabetesdt1/google-fit-into-nightscout-importer) (quiet) | Imports Google Fit activity exports (TCX from Takeout) into Nightscout. | activity, glucose | unknown | 4 | 2018-07 |
| [600SeriesWindowsUploader](https://github.com/increddibelly/600SeriesWindowsUploader) | Windows uploader that sends Medtronic 640G/670G pump and Guardian 3 data to Nightscout from a PC. | Medtronic MiniMed 600-series, Medtronic Guardian 3 | unknown | 3 | 2026-04 |
| [carelink-cumulus-bridge](https://github.com/CarlosJPV/carelink-cumulus-bridge) | Gets glucose from the Abbott-made Medtronic Instinct sensor and MiniMed Go app into xDrip+ and Nightscout via the newer CareLink Cumulus API. | Medtronic Instinct, Medtronic | MIT | 3 | 2026-08 |
| [dexcom-follower-to-nightscout-bridge](https://github.com/DiaKEM/dexcom-follower-to-nightscout-bridge) (quiet) | Real-time bridge from Dexcom's sharing service to Nightscout. | Dexcom G6, Dexcom G7 | MIT | 3 | 2023-02 |
| [gmns-bridge](https://github.com/yaronkhazai/gmns-bridge) (quiet) | Bridge that moves GlucoMen Day CGM data from GlucoLog Web to Nightscout via AWS. | GlucoMen Day | unknown | 3 | 2023-07 |
| [hedwig](https://github.com/blueship581/hedwig) | Gateway that relays glucose data from CGM vendors to Nightscout (Chinese-language). | glucose | unknown | 3 | 2026-11 |
| [nightscout-easyview](https://github.com/nl-ruud/nightscout-easyview) (archived) | Python uploader that copies Medtrum EasyView data into Nightscout. | Medtrum TouchCare Nano | GPL-3.0 | 3 | 2025-11 |
| [glooko-nightscout-eu](https://github.com/itconor/glooko-nightscout-eu) | Syncs carbs and insulin from European Glooko accounts into Nightscout. | glucose | MIT | 2 | 2026-06 |
| [sisensing-nightscout-uploader](https://github.com/Lewis5920/sisensing-nightscout-uploader) | Uploads Sisensing family-share glucose data to Nightscout, with Docker deployment (Chinese-language). | Sibionics GS1, Sibionics GS3 | unknown | 1 | 2026-10 |
| [sugarmate2nightscout](https://github.com/Josef-A/sugarmate2nightscout) (quiet) | Feeds Nightscout with glucose readings fetched from Sugarmate. | glucose | AGPL-3.0 | 1 | 2020-04 |
| [nightscout-alphatrak-uploader](https://github.com/ImLovinIt/nightscout-alphatrak-uploader) | Uploads AlphaTrak pet glucose data to Nightscout. | AlphaTrak | MIT | 0 | 2026-08 |

## Automated insulin delivery

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Loop](https://github.com/LoopKit/Loop) | Loop: iOS automated insulin delivery app built on LoopKit. | Omnipod DASH, Omnipod Eros, Medtronic MiniMed 5xx/7xx | unknown | 1.8k | 2026-12 |
| [AndroidAPS](https://github.com/nightscout/AndroidAPS) | AndroidAPS: Android closed-loop app running the OpenAPS algorithm with drivers for many pumps and CGM inputs. | Omnipod DASH, DanaRS, Medtrum TouchCare Nano, Accu-Chek Insight | AGPL-3.0 | 1.3k | 2026-12 |
| [oref0](https://github.com/openaps/oref0) | oref0/oref1: the OpenAPS reference dosing algorithm and tools, reused by AndroidAPS, Trio and iAPS. | glucose | MIT | 489 | 2026-12 |
| [openaps](https://github.com/openaps/openaps) | Original OpenAPS toolkit for building a DIY closed loop on a small computer; deprecated in favour of oref0 setup. | glucose | MIT | 478 | 2026-11 |
| [Trio](https://github.com/nightscout/Trio) | Trio: iOS automated insulin delivery app using the OpenAPS algorithm with adaptations. | Omnipod DASH, Dana-i | MIT | 440 | 2026-12 |
| [LoopKit](https://github.com/LoopKit/LoopKit) | Set of iOS frameworks for building closed-loop insulin delivery apps. | glucose | MIT | 425 | 2026-12 |
| [LoopWorkspace](https://github.com/LoopKit/LoopWorkspace) | Workspace that assembles Loop and its plugins for building from source or GitHub Actions. | glucose | unknown | 321 | 2026-12 |
| [iAPS](https://github.com/Artificial-Pancreas/iAPS) | iAPS: iOS closed-loop app based on the OpenAPS algorithm. | glucose | MIT | 256 | 2026-12 |
| [freeaps](https://github.com/ivalkou/freeaps) | FreeAPS X: iOS closed-loop app based on OpenAPS, ancestor of iAPS and Trio. | glucose | MIT | 173 | 2026-02 |
| [HAPP](https://github.com/timomer/HAPP) (quiet) | Hackabetes Artificial Pancreas Project, an early Android closed loop. | glucose | GPL-3.0 | 87 | 2018-01 |
| [autoISF](https://github.com/ga-zelle/autoISF) | autoISF extensions to AndroidAPS that adapt insulin sensitivity to glucose behaviour. | glucose | unknown | 66 | 2026-08 |
| [Loop](https://github.com/tidepool-org/Loop) | Tidepool's copy of Loop, the base of its regulator-cleared Tidepool Loop. | glucose | unknown | 44 | 2026-12 |
| [infinity_aps](https://github.com/infinity-aps/infinity_aps) (quiet) | oref0-compatible closed loop built on Elixir and Nerves. | glucose | unknown | 26 | 2018-05 |
| [trio-oref](https://github.com/nightscout/trio-oref) | Trio's version of the oref dosing algorithm. | glucose | MIT | 14 | 2025-11 |
| [PyLoopKit](https://github.com/tidepool-org/PyLoopKit) | Python port of LoopKit's algorithm tools. | glucose | BSD-2-Clause | 11 | 2024-12 |
| [Compact-APS](https://github.com/andrew-warrington/Compact-APS) (quiet) | Compact hardware configuration for an OpenAPS rig. | glucose | unknown | 10 | 2016-03 |
| [Roundtrip](https://github.com/TC2013/Roundtrip) (quiet) | OpenAPS implementation on Android. | glucose | unknown | 10 | 2015-11 |
| [ZeroAPS](https://github.com/idoodler/ZeroAPS) (quiet) | Compact OpenAPS loop on a Raspberry Pi Zero. | glucose | unknown | 8 | 2017-12 |
| [lnl-scripts](https://github.com/loopandlearn/lnl-scripts) | Loop and Learn build and helper scripts for Loop and related apps. | glucose | unknown | 7 | 2026-12 |
| [customization](https://github.com/loopandlearn/customization) | Patches applied to LoopWorkspace for user customisations. | glucose | unknown | 6 | 2026-12 |
| [insuBox](https://github.com/jbr7rr/insuBox) | DIY loop system packed into a small box. | glucose | GPL-3.0 | 6 | 2026-12 |
| [AAPS-SMS](https://github.com/painbrain81/AAPS-SMS) | Android app for remote-controlling AndroidAPS via SMS commands. | glucose | unknown | 5 | 2025-12 |
| [GlookoServiceKit](https://github.com/nightscout/GlookoServiceKit) | LoopKit service plugin that uploads Trio or Loop data to Glooko, reverse-engineered from Glooko's apps. | glucose | MIT | 2 | 2026-12 |
| [loop-battery-bypass](https://github.com/p5nbTgip0r/loop-battery-bypass) (quiet) | Magisk module disabling battery optimisation for xDrip+ and AndroidAPS. | glucose | unknown | 2 | 2019-09 |
| [LoopAlgorithm](https://github.com/LoopKit/LoopAlgorithm) | Swift package implementing the Loop dosing algorithm on its own. | glucose | unknown | 2 | 2026-12 |
| [openaps-contrib](https://github.com/openaps/openaps-contrib) | Plugins and third-party extensions for openaps. | glucose | MIT | 2 | 2026-11 |
| [trio-algorithm-validator](https://github.com/nightscout/trio-algorithm-validator) | Test suite that backtests changes to Trio's dosing algorithm. | glucose | MIT | 2 | 2026-08 |
| [aaps-push-relay](https://github.com/nightscout/aaps-push-relay) | Push relay server for AndroidAPS. | glucose | AGPL-3.0 | 0 | 2026-10 |
| [LeanAID](https://github.com/Beneficial-AI-Foundation/LeanAID) | Lean 4 translation of the oref0 dosing algorithm for formal verification. | glucose | MIT | 0 | 2026-12 |

## Medtronic

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [xDripCareLinkFollower](https://github.com/benceszasz/xDripCareLinkFollower) (quiet) | Medtronic CareLink follower data source for xDrip+. | Medtronic MiniMed 780G, Medtronic | GPL-3.0 | 91 | 2024-03 |
| [carelink-python-client](https://github.com/ondrej1024/carelink-python-client) | Experimental Python client for Medtronic CareLink cloud data. | Medtronic MiniMed 780G | AGPL-3.0 | 76 | 2026-11 |
| [decoding-carelink](https://github.com/bewest/decoding-carelink) (quiet) | Python driver and notes for the Medtronic CareLink USB stick protocol used by MiniMed pumps. | Medtronic MiniMed 5xx/7xx | unknown | 71 | 2016-07 |
| [decoding-contour-next-link](https://github.com/pazaan/decoding-contour-next-link) (quiet) | Shared work decoding the Contour Next Link meter's comms and the pump protocol riding on it. | Medtronic MiniMed 600-series, Contour Next Link | BSD-3-Clause | 56 | 2022-12 |
| [medtronic](https://github.com/ecc1/medtronic) (quiet) | Go package for talking to Medtronic pumps through SPI-attached radio modules. | Medtronic MiniMed 5xx/7xx | MIT | 43 | 2023-02 |
| [gnarl](https://github.com/ecc1/gnarl) (quiet) | Firmware for an nRF-based alternative to RileyLink for Medtronic pumps ('GNARL is Not A RileyLink'). | Medtronic MiniMed 5xx/7xx | MIT | 34 | 2022-12 |
| [CareLink](https://github.com/paul1956/CareLink) | Windows app that shows Medtronic CareLink data. | Medtronic MiniMed 780G | MIT | 31 | 2026-12 |
| [ddguard](https://github.com/ondrej1024/ddguard) (archived) | Real-time glucose and pump data from a MiniMed 670G on a smartphone. | Medtronic MiniMed 670G | GPL-3.0 | 31 | 2023-01 |
| [decocare](https://github.com/openaps/decocare) (quiet) | Python serial driver for the Medtronic Comlink2 protocol, used by early OpenAPS. | Medtronic MiniMed 5xx/7xx | unknown | 30 | 2020-02 |
| [OpenGuardian](https://github.com/palmarci/OpenGuardian) (archived) | Reverse engineering of the Bluetooth communication of Medtronic Guardian devices. | Medtronic Guardian 4, Medtronic MiniMed 780G | unknown | 29 | 2026-02 |
| [CareLinkJavaClient](https://github.com/benceszasz/CareLinkJavaClient) (quiet) | Experimental Java library for Medtronic CareLink cloud data. | Medtronic MiniMed 780G, Medtronic | AGPL-3.0 | 25 | 2023-08 |
| [pummpcomm](https://github.com/infinity-aps/pummpcomm) (quiet) | Elixir package for communicating with Medtronic insulin pumps. | Medtronic MiniMed 5xx/7xx | MIT | 23 | 2018-03 |
| [minimed_rf](https://github.com/ps2/minimed_rf) (quiet) | Decoding of the radio protocol of Medtronic pumps, Enlite CGM and MySentry. | Medtronic MiniMed 5xx/7xx, Medtronic Enlite | unknown | 22 | 2017-02 |
| [rtlmm](https://github.com/ps2/rtlmm) (quiet) | Sniffs Medtronic MiniMed radio packets with an RTL-SDR dongle. | Medtronic MiniMed 5xx/7xx | unknown | 22 | 2018-01 |
| [MinimedTeardown](https://github.com/jaylagorio/MinimedTeardown) (quiet) | Teardown of a Medtronic MiniMed 722 insulin pump. | Medtronic MiniMed 722 | unknown | 17 | 2018-06 |
| [Medtronic-6xx](https://github.com/LilDucky/Medtronic-6xx) (quiet) | Notes on the 802.15.4 radio of Medtronic 6xx pumps. | Medtronic MiniMed 600-series | unknown | 14 | 2018-09 |
| [cal-factor](https://github.com/ryanwiemer/cal-factor) (quiet) | Web app to help calibrate Medtronic MiniMed pumps and CGM sensors. | Medtronic Guardian | MIT | 12 | 2023-03 |
| [CGM.NET](https://github.com/cfaagaard/CGM.NET) (quiet) | .NET datalogger for the Medtronic 600-series pump via Contour Next Link. | Medtronic MiniMed 600-series | MIT | 9 | 2018-11 |
| [carelink-android](https://github.com/masve/carelink-android) (quiet) | Talks to the CareLink USB stick from Android via USB host. | Medtronic MiniMed | unknown | 8 | 2014-11 |
| [mmblelink](https://github.com/bewest/mmblelink) (quiet) | Pure-Python RileyLink BLE driver for Medtronic pumps. | Medtronic MiniMed 5xx/7xx, RileyLink | GPL-3.0 | 8 | 2016-01 |
| [reverse-engineering-contour-next-link-24](https://github.com/szpaku80/reverse-engineering-contour-next-link-24) (quiet) | Reverse-engineering of the Contour Next Link 2.4 meter used with Medtronic 600-series pumps. | Contour Next Link 2.4 | unknown | 8 | 2020-11 |
| [MinimedKit](https://github.com/LoopKit/MinimedKit) | Loop pump-manager plugin for older Medtronic MiniMed pumps via RileyLink. | Medtronic MiniMed 5xx/7xx | unknown | 4 | 2026-12 |
| [600SeriesDriver](https://github.com/oldsterIL/600SeriesDriver) (quiet) | Driver for Medtronic 600-series pumps. | Medtronic MiniMed 600-series | unknown | 3 | 2021-04 |
| [gr-mwt1](https://github.com/cyrozap/gr-mwt1) (archived) | GNU Radio blocks for the Medtronic MWT1 wireless protocol. | Medtronic MiniMed | unknown | 3 | 2016-04 |
| [CareLink](https://github.com/AdhocAdam/CareLink) (quiet) | Unofficial PowerShell module for the Medtronic CareLink API. | Medtronic MiniMed | MIT | 2 | 2023-12 |
| [iPump-mini](https://github.com/sgitaize/iPump-mini) | iPhone and Android app that reads a MiniMed 780G pump read-only over Bluetooth, with no vendor cloud. | Medtronic MiniMed 780G | GPL-3.0 | 2 | 2026-11 |
| [operating-contour-next-link](https://github.com/Bal00/operating-contour-next-link) (quiet) | Electronic interface to drive the Contour Next Link's buttons and screen. | Contour Next Link | unknown | 2 | 2017-01 |

## Nightscout hosting

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [nightscout-docker](https://github.com/nightscout/nightscout-docker) (archived) | Docker resources for running Nightscout. | glucose | unknown | 41 | 2023-12 |
| [rpi-nightscout](https://github.com/dhermanns/rpi-nightscout) (quiet) | Nightscout server packaged for Raspberry Pi 1 and 2. | glucose | unknown | 36 | 2022-03 |
| [nightscout-for-cloudflare](https://github.com/sid-luo/nightscout-for-cloudflare) | Unofficial way to run Nightscout on Cloudflare's free tier without a paid server or MongoDB. | glucose | unknown | 28 | 2026-12 |
| [howto-nightscout-linux](https://github.com/schmitzn/howto-nightscout-linux) (quiet) | Installation guide for Nightscout on Linux. | glucose | unknown | 22 | 2018-05 |
| [addon-nightscout](https://github.com/marciogranzotto/addon-nightscout) (quiet) | Home Assistant add-on that runs a Nightscout server. | glucose | GPL-3.0 | 19 | 2024-01 |
| [Nightscout-on-Windows-Server](https://github.com/jaylagorio/Nightscout-on-Windows-Server) (quiet) | Walk-through for installing Nightscout and its dependencies on Windows Server. | glucose | unknown | 19 | 2023-11 |
| [Nightscout_Docker-Compose](https://github.com/LostOnTheLine/Nightscout_Docker-Compose) (quiet) | Docker Compose setup for Nightscout. | glucose | CC0-1.0 | 19 | 2023-07 |
| [deploy-ns-local-raspi](https://github.com/SandraK82/deploy-ns-local-raspi) (quiet) | Deploys a complete Nightscout site with MongoDB on a local Raspberry Pi. | glucose | unknown | 12 | 2016-12 |
| [nightscout-debian](https://github.com/IndrekHaav/nightscout-debian) (archived) | Instructions for installing Nightscout on Debian. | glucose | MIT | 9 | 2026-03 |
| [NightScoutSynology](https://github.com/vanelsberg/NightScoutSynology) (quiet) | Docker Compose deployment of Nightscout for Synology NAS. | glucose | GPL-3.0 | 9 | 2022-11 |
| [ioBroker.nightscout](https://github.com/ioBroker/ioBroker.nightscout) | ioBroker adapter that starts a Nightscout server instance. | glucose | unknown | 8 | 2026-10 |
| [Nightscout_for_RPI4](https://github.com/walczakkamil/Nightscout_for_RPI4) (quiet) | Runs Nightscout on a Raspberry Pi 4 with secure HTTPS access from the internet. | glucose | MIT | 8 | 2023-10 |
| [nsromania-setup](https://github.com/ktomy/nsromania-setup) | Admin pages and self-service for a community-run multi-user Nightscout server (NSRomania). | glucose | unknown | 7 | 2026-12 |
| [docker-nightscout](https://github.com/gabe565/docker-nightscout) | Maintained Docker container image for the Nightscout server. | glucose | unknown | 6 | 2026-12 |
| [terraform-aws-nightscout](https://github.com/rajdeut/terraform-aws-nightscout) | Terraform module that deploys Nightscout on AWS free-tier infrastructure. | glucose | MIT | 6 | 2025-09 |
| [nightscout-roles-gateway](https://github.com/t1pal/nightscout-roles-gateway) | Identity-provider gateway that puts scheduled, role-based access control in front of Nightscout sites. | glucose | unknown | 3 | 2026-01 |
| [NSDockVPS](https://github.com/psonnera/NSDockVPS) | Scripted install of Nightscout in Docker on a small VPS. | glucose | GPL-3.0 | 3 | 2026-11 |
| [terraform-oci-nightscout](https://github.com/rajdeut/terraform-oci-nightscout) | Terraform deployment of Nightscout on Oracle Cloud infrastructure. | glucose | MIT | 3 | 2026-04 |
| [nightscout-cdk](https://github.com/awsdataarchitect/nightscout-cdk) (quiet) | AWS CDK project that deploys Nightscout. | glucose | unknown | 2 | 2024-07 |
| [nightscout-ferretdb](https://github.com/3timeslazy/nightscout-ferretdb) (quiet) | Runs Nightscout against FerretDB instead of MongoDB. | glucose | unknown | 2 | 2024-05 |
| [serverless-nightscout-on-aws](https://github.com/pmalmirae/serverless-nightscout-on-aws) | Serverless, cost-optimised Nightscout on AWS Lambda. | glucose | MIT | 2 | 2026-06 |
| [google-cloud-nightscout.github.io](https://github.com/google-cloud-nightscout/google-cloud-nightscout.github.io) | Guide site for hosting Nightscout on Google Cloud. | glucose | unknown | 1 | 2026-12 |
| [HAOS-Addon-Nightscout](https://github.com/TheCassos/HAOS-Addon-Nightscout) | Home Assistant OS add-on wrapping the official Nightscout Docker image. | glucose | Apache-2.0 | 0 | 2026-05 |
| [nightscout-autodeploy](https://github.com/helhindi/nightscout-autodeploy) | Zero-touch Nightscout deployment with Ansible, Docker Compose and Traefik on Ubuntu. | glucose | unknown | 0 | 2026-09 |
| [nightscout-deploy](https://github.com/nightscout/nightscout-deploy) | Deployment kit for running multi-tenant Nightscout on one host with Compose, PostgreSQL and Vault. | glucose | AGPL-3.0 | 0 | 2026-12 |
| [T1Pal](https://t1pal.com) | Managed, paid Nightscout hosting service from people behind the Nightscout project. | glucose | proprietary, paid |  |  |

## Libre protocol work

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [openfreestyle](https://github.com/captainbeeheart/openfreestyle) (quiet) | Reverse-engineering notes and open software framework for the 14-day FreeStyle Libre sensor. | FreeStyle Libre 1 | GPL-3.0 | 173 | 2020-11 |
| [FreeStyle-Libre-3-patch](https://github.com/maheini/FreeStyle-Libre-3-patch) (archived) | Community effort to patch the Libre 3 app so xDrip+ and AndroidAPS could receive its readings. | FreeStyle Libre 3 | MIT | 132 | 2023-09 |
| [Libre2-patched-App](https://github.com/szpaku80/Libre2-patched-App) (quiet) | Instructions for patching Abbott's Libre 2 app so other apps can receive its readings. | FreeStyle Libre 2 | unknown | 64 | 2021-04 |
| [miaomiao-client-swift](https://github.com/dabear/miaomiao-client-swift) (quiet) | Loop CGM source for MiaoMiao and Bubble transmitters on Libre 1 sensors. | FreeStyle Libre 1 | unknown | 14 | 2020-11 |
| [freestyle-keys](https://github.com/glucometers-tech/freestyle-keys) (quiet) | Encryption keys and notes for FreeStyle Libre 2 sensors. | FreeStyle Libre 2 | unknown | 13 | 2023-08 |
| [FreeStyle_Libre_Reverse_Engineering](https://github.com/Daniel-Alvarez-Sil/FreeStyle_Libre_Reverse_Engineering) | Reverse-engineering project extracting information from a FreeStyle Libre sensor. | FreeStyle Libre 1 | unknown | 13 | 2025-03 |
| [Patched-LibreLink-Non-NFC](https://github.com/dideldum/Patched-LibreLink-Non-NFC) (quiet) | Guide to continuous Libre 2 readings on phones without NFC via a patched LibreLink (German). | FreeStyle Libre 2 | unknown | 13 | 2020-02 |
| [libre2-development](https://github.com/hannesvoss/libre2-development) (quiet) | Exchange of technical details on the FreeStyle Libre 2 protocol (German-language). | FreeStyle Libre 2 | unknown | 12 | 2019-01 |
| [LibreOOPWeb](https://github.com/dabear/LibreOOPWeb) (quiet) | Web service for uploading raw Libre readings and returning calibrated values, used by early DIY Libre apps. | FreeStyle Libre 1 | unknown | 12 | 2022-12 |
| [LibreOOPAlgorithm](https://github.com/dabear/LibreOOPAlgorithm) (quiet) | Android APK that turns raw Libre sensor readings into glucose values for xDrip+ without calibration. | FreeStyle Libre 1 | unknown | 8 | 2020-03 |
| [LibreKit](https://github.com/julian-groen/LibreKit) (quiet) | LoopKit CGM manager for direct FreeStyle Libre connectivity. | FreeStyle Libre 2 | unknown | 6 | 2021-10 |
| [VirtualBubble](https://github.com/dabear/VirtualBubble) (quiet) | Mac command-line app that behaves like a Bubble Libre transmitter for testing. | glucose | unknown | 5 | 2020-03 |
| [libre3-auth-ios-sample-app](https://github.com/poml88/libre3-auth-ios-sample-app) | Stock-iPhone Swift client for the Libre 3 BLE handshake and NFC takeover, using a paired Android crypto shim. | FreeStyle Libre 3 | MIT | 4 | 2026-05 |
| [LibreOOPAlgorithm](https://github.com/leoleezoom/LibreOOPAlgorithm) (quiet) | Framework for testing and implementing calibration algorithms for Libre raw data. | FreeStyle Libre 1 | unknown | 4 | 2017-12 |
| [Libre3Bridge](https://github.com/EasyLars/Libre3Bridge) | iOS proof of concept that performs the Libre 3 BLE security handshake to read sensors without Abbott's app. | FreeStyle Libre 3 | GPL-3.0 | 3 | 2026-06 |
| [LibreLoop](https://github.com/LoopKit/LibreLoop) | Loop CGM manager for FreeStyle Libre 3 and 3 Plus sensors. | FreeStyle Libre 3, FreeStyle Libre 3 Plus | MIT | 3 | 2026-12 |
| [SwiftLibreOOPWeb](https://github.com/UPetersen/SwiftLibreOOPWeb) (quiet) | Research iOS/macOS library that sends raw Libre readings to the OOP web service and fetches calibrated values. | FreeStyle Libre 1 | unknown | 3 | 2020-09 |
| [CRCPlayground](https://github.com/UPetersen/CRCPlayground) (quiet) | Swift playground for the CRCs in FreeStyle Libre sensor memory. | FreeStyle Libre 1 | unknown | 2 | 2018-04 |
| [librelink-xdrip](https://github.com/antonulasevich/librelink-xdrip) (quiet) | Patched LibreLink app that integrates with xDrip+. | FreeStyle Libre 2 | unknown | 2 | 2021-05 |
| [LibreTransmitter](https://github.com/LoopKit/LibreTransmitter) | Loop CGM plugin for Libre sensors via MiaoMiao and Bubble transmitters, or directly for Libre 2 EU. | FreeStyle Libre 1, FreeStyle Libre 2 | MIT | 1 | 2026-12 |
| [LibreUtilsDotNet](https://github.com/dabear/LibreUtilsDotNet) (quiet) | C# research program to validate and modify Libre sensor contents. | FreeStyle Libre 1 | unknown | 1 | 2018-10 |
| [libre3sim](https://github.com/LoopKit/libre3sim) | Unofficial Libre 3 sensor emulator for testing apps in the iOS Simulator. | FreeStyle Libre 3 | MIT | 0 | 2026-11 |
| [Messina](https://github.com/awowogei/Messina) | Android app for monitoring and sharing Libre 3 data; DiaBLE uses it as a one-shot server for direct Libre 3 to watch links. | FreeStyle Libre 3 | GPL-3.0 | 0 | 2026-08 |
| [RoundWhiteDiscKit](https://github.com/jwoglom/RoundWhiteDiscKit) | Clean-room Swift package for Libre 3 pairing, Bluetooth transport and data decoding. | FreeStyle Libre 3 | MIT | 0 | 2026-10 |

## Simulators

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [simglucose](https://github.com/jxx123/simglucose) | Python type 1 diabetes simulator based on the UVA/Padova model, built for reinforcement learning. | glucose | MIT | 360 | 2026-07 |
| [GlucoSym](https://github.com/Perceptus/GlucoSym) (quiet) | Open simulator for testing insulin delivery automation systems. | glucose | unknown | 48 | 2024-08 |
| [loopinsight1](https://github.com/hpeuscher/loopinsight1) | Modular in-browser closed-loop diabetes simulation (LT1). | glucose | MIT | 40 | 2025-02 |
| [G2P2C](https://github.com/RL4H/G2P2C) | Reinforcement-learning artificial pancreas controllers for glucose control. | glucose | MIT | 35 | 2025-05 |
| [cgmsim](https://github.com/lsandini/cgmsim) (quiet) | Real-time T1D simulator coupled to Nightscout for teaching and testing loops. | glucose | unknown | 32 | 2022-04 |
| [GluCoEnv](https://github.com/RL4H/GluCoEnv) | Simulation environment for developing reinforcement-learning artificial pancreas controllers. | glucose | MIT | 24 | 2026-11 |
| [replay-bg](https://github.com/gcappon/replay-bg) (quiet) | MATLAB digital-twin toolbox that replays retrospective data to test T1D treatment strategies. | glucose | GPL-3.0 | 22 | 2023-11 |
| [py_replay_bg](https://github.com/gcappon/py_replay_bg) | Python port of ReplayBG. | glucose | GPL-3.0 | 21 | 2026-06 |
| [APS_TestBed](https://github.com/UVA-DSA/APS_TestBed) (quiet) | Closed-loop testbed for artificial pancreas systems with UVA/Padova and GlucoSym simulators and fault injection. | glucose | GPL-3.0 | 14 | 2023-08 |
| [artificial-pancreas-simulator](https://github.com/McGillDiabetesLab/artificial-pancreas-simulator) (quiet) | Simulation environment for artificial pancreas treatments of type 1 diabetes. | glucose | MIT | 14 | 2020-06 |
| [RL4BG](https://github.com/MLD3/RL4BG) (quiet) | Code for deep reinforcement learning closed-loop glucose control (MLHC 2020). | glucose | unknown | 12 | 2021-02 |
| [CarbMetSim](https://github.com/mukulgoyalmke/CarbMetSim) (quiet) | Discrete-event simulator of blood glucose from carbohydrate metabolism. | glucose | GPL-3.0 | 9 | 2021-02 |
| [data-science-simulator](https://github.com/tidepool-org/data-science-simulator) | Tidepool's simulator for estimating risk in the Tidepool Loop system. | glucose | BSD-2-Clause | 9 | 2026-11 |
| [differentiable_t1d](https://github.com/KeAWang/differentiable_t1d) (quiet) | Differentiable T1D simulators in JAX and PyTorch. | glucose | unknown | 7 | 2023-08 |
| [cgmsim-lib](https://github.com/lsandini/cgmsim-lib) | TypeScript library simulating CGM data, insulin and activity; engine of the CGMSIM cloud simulator. | glucose | unknown | 4 | 2026-11 |
| [SimulaBeta](https://github.com/jwdietrich21/SimulaBeta) | Simulation program for insulin-glucose homeostasis. | glucose | unknown | 4 | 2026-04 |
| [data-science-models](https://github.com/tidepool-org/data-science-models) | Metabolism models used across Tidepool data-science projects. | glucose | BSD-2-Clause | 3 | 2026-10 |
| [ESP-Sim](https://github.com/nightscout/ESP-Sim) | ESP32 firmware simulating insulin pumps and CGMs for testing open AID apps. | glucose | GPL-3.0 | 3 | 2026-12 |
| [IINTS-SDK](https://github.com/python35/IINTS-SDK) | SDK for simulating and validating insulin algorithms safely. | glucose | unknown | 3 | 2026-12 |
| [ESP32-DiabetesDevice-Simulator](https://github.com/loudestnoise/ESP32-DiabetesDevice-Simulator) | Diabetes device simulators on one ESP32-S3 for test benches. | glucose | GPL-3.0 | 2 | 2026-12 |
| [T1DMSIM](https://github.com/0xdeadf1sh/T1DMSIM) | Seed-driven simulator for synthetic T1D glucose data. | glucose | MIT | 2 | 2026-12 |
| [pod](https://github.com/LoopKit/pod) | Omnipod simulator for developing pump drivers. | glucose | GPL-3.0 | 1 | 2026-11 |
| [unified-pump-simulator](https://github.com/bastiaanv/unified-pump-simulator) | macOS simulator for Dana, Medtrum, Tandem Mobi and MiniMed Flex pumps for testing pump managers. | glucose | unknown | 0 | 2026-09 |
| [CGMSIM](https://cgmsim.com) | Cloud T1D simulator that writes simulated CGM data into a Nightscout site for training and loop testing. | glucose | unknown |  |  |

## DIY transmitters and readers

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [OpenLibreNFC](https://github.com/cominixo/OpenLibreNFC) (quiet) | Android app to read and modify the memory of FreeStyle Libre sensors over NFC. | FreeStyle Libre 1, FreeStyle Libre 2 | MIT | 87 | 2022-10 |
| [Dexcom-ESP32-Reader](https://github.com/TheEpicBigBoss/Dexcom-ESP32-Reader) | ESP32 firmware reading Dexcom G5/G6 transmitters directly: glucose, raw values, calibration, battery and backfill. | Dexcom G5, Dexcom G6 | Apache-2.0 | 50 | 2025-05 |
| [LBridge](https://github.com/keencave/LBridge) (quiet) | DIY reader that scans a FreeStyle Libre and sends readings to xDrip+ using the xBridge2 protocol. | FreeStyle Libre 1 | MIT | 39 | 2019-06 |
| [python-usb-wixel-xdrip](https://github.com/jamorham/python-usb-wixel-xdrip) (quiet) | Python service that reads a USB-connected xDrip wixel so a computer can act as a Dexcom G4 receiver. | Dexcom G4 | unknown | 25 | 2017-02 |
| [NodeMCU-Wixel](https://github.com/MrPsi/NodeMCU-Wixel) (quiet) | Wi-Fi connected Wixel replacement on NodeMCU for xDrip's Dexcom G4 bridge. | Dexcom G4 | GPL-3.0 | 19 | 2017-01 |
| [LibreAllHouse](https://github.com/tzachi-dar/LibreAllHouse) | Raspberry Pi relays that extend MiaoMiao reader coverage around a house. | MiaoMiao | unknown | 16 | 2026-03 |
| [Xdrip-Lipo-Board](https://github.com/mzst123/Xdrip-Lipo-Board) (quiet) | xDrip bridge on a single PCB with LiPo battery charging. | Dexcom G4 | unknown | 16 | 2016-08 |
| [xDripAPS](https://github.com/colinlennon/xDripAPS) (quiet) | REST service that lets OpenAPS rigs use xDrip CGM data. | glucose | unknown | 14 | 2019-06 |
| [moonstone](https://github.com/paperflake/moonstone) (quiet) | Small wireless CGM built from a FreeStyle Libre sensor and a Moonstone NFC-BLE board. | FreeStyle Libre 1 | unknown | 12 | 2017-08 |
| [limitter_ios](https://github.com/trixing/limitter_ios) (quiet) | iOS app for the LimiTTer Libre NFC-to-Bluetooth bridge. | FreeStyle Libre 1 | unknown | 10 | 2016-11 |
| [miao2py](https://github.com/thecubic/miao2py) (quiet) | Python 3 driver for the MiaoMiao NFC-to-BLE reader that clips onto Libre sensors. | FreeStyle Libre 1, MiaoMiao | Apache-2.0 | 8 | 2018-12 |
| [esphome-dexcom](https://github.com/Fabian-Schmidt/esphome-dexcom) (quiet) | ESPHome component that reads Dexcom G5/G6 transmitters into Home Assistant. | Dexcom G5, Dexcom G6 | GPL-3.0 | 7 | 2024-11 |
| [Transmiter-RFDuino](https://github.com/MarekMacner/Transmiter-RFDuino) (quiet) | RFduino-based NFC-to-BLE transmitter for FreeStyle Libre sensors. | FreeStyle Libre 1 | unknown | 7 | 2016-12 |
| [Dexcom-G6-Mag-Recharge](https://github.com/kicker22004/Dexcom-G6-Mag-Recharge) (quiet) | Board and steps for making a Dexcom G6 transmitter rechargeable. | Dexcom G6 | unknown | 5 | 2020-10 |
| [LibreMonitorRFduino](https://github.com/UPetersen/LibreMonitorRFduino) (quiet) | Firmware for the LibreMonitor DIY NFC-to-BLE reader on an RFduino. | FreeStyle Libre 1 | unknown | 5 | 2017-05 |
| [xDrip_PCB](https://github.com/idlehandsdev/xDrip_PCB) (quiet) | Custom circuit board for the DIY xDrip Dexcom G4 bridge. | Dexcom G4 | unknown | 5 | 2015-06 |
| [freestyle-sensor-reader](https://github.com/arifC/freestyle-sensor-reader) (quiet) | Android app that reads a FreeStyle Libre sensor over NFC. | FreeStyle Libre 1 | unknown | 4 | 2019-05 |
| [xDrip-ESP32](https://github.com/Gorgy70/xDrip-ESP32) (quiet) | ESP32 project replicating the wixel-xDrip, xBridge2 and Parakeet bridges (Russian-language). | Dexcom G4 | unknown | 4 | 2019-04 |
| [flipnCGM](https://github.com/darendarrow/flipnCGM) | Flipper Zero app that reads FreeStyle Libre serial-number data over NFC. | FreeStyle Libre 1, Flipper Zero | MIT | 3 | 2026-05 |
| [nanodrip](https://github.com/khimaros/nanodrip) | ESP32-S3 firmware that pairs directly with Dexcom G7, ONE+ and Stelo sensors over BLE and publishes readings to MQTT and a web page. | Dexcom G7, Dexcom ONE+, Dexcom Stelo | GPL-3.0 | 3 | 2026-12 |
| [libre-sensor](https://github.com/galekseev/libre-sensor) (quiet) | Library for reading FreeStyle Libre sensor NFC tags. | FreeStyle Libre 1 | MIT | 2 | 2023-11 |
| [esp32-tomato](https://github.com/pettypavlow/esp32-tomato) (quiet) | ESP32 library for talking to the MiaoMiao Libre reader over Bluetooth. | MiaoMiao | MIT | 0 | 2018-07 |
| [librelibre](https://github.com/aka-glint/librelibre) | Read-only Flipper Zero NFC reader for European FreeStyle Libre 2 sensors. | FreeStyle Libre 2, Flipper Zero | MIT | 0 | 2026-11 |

## Dexcom protocol work

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [CGMBLEKit](https://github.com/LoopKit/CGMBLEKit) | Swift framework that talks directly to Dexcom G5/G6 transmitters over Bluetooth; Loop's G5/G6 driver. | Dexcom G5, Dexcom G6 | MIT | 141 | 2026-12 |
| [dexcom-g7-apk-patcher](https://github.com/DiaKEM/dexcom-g7-apk-patcher) (archived) | Patcher for the Dexcom G7 Android app that adds broadcasts to AndroidAPS and removes compatibility checks. | Dexcom G7 | unknown | 111 | 2024-09 |
| [decoding-dexcom](https://github.com/bewest/decoding-dexcom) (quiet) | Early notes and code decoding data from Dexcom receivers. | Dexcom G4 | unknown | 52 | 2015-10 |
| [dexpy](https://github.com/winemug/dexpy) (quiet) | Real-time processing of Dexcom CGM data from the official receiver. | Dexcom G4, Dexcom G5, G6 | unknown | 30 | 2023-05 |
| [xdrip-js](https://github.com/xdrip-js/xdrip-js) | JavaScript library for talking to Dexcom G5/G6 transmitters over Bluetooth, used by OpenAPS rigs. | Dexcom G5, Dexcom G6 | unknown | 29 | 2026-12 |
| [dexctrack](https://github.com/DexcTrack/dexctrack) (quiet) | Interactive grapher for data on Dexcom G4, G5 and G6 receivers. | Dexcom G4, Dexcom G5, Dexcom G6 | GPL-3.0 | 28 | 2024-11 |
| [Dxtr](https://github.com/dirkfabisch/Dxtr) (quiet) | Early iOS app reading Dexcom sensor data. | Dexcom G4 | unknown | 27 | 2015-06 |
| [dexcom_reader](https://github.com/openaps/dexcom_reader) (quiet) | Python driver that reads Dexcom G4 receivers over USB. | Dexcom G4 | MIT | 21 | 2021-04 |
| [dexcom-g6-android-patched](https://github.com/dexcom-user/dexcom-g6-android-patched) (quiet) | Patched Dexcom G6 Android app without the phone compatibility check. | Dexcom G6 | unknown | 15 | 2020-08 |
| [openxshareble](https://github.com/openaps/openxshareble) (quiet) | openaps driver for the Dexcom G4 Share receiver over BLE. | Dexcom G4 | MIT | 11 | 2017-09 |
| [dexcom](https://github.com/ecc1/dexcom) (quiet) | Go package for communicating with Dexcom CGM receivers and transmitters. | Dexcom G4, Dexcom G5 | MIT | 10 | 2020-02 |
| [G7SensorKit](https://github.com/LoopKit/G7SensorKit) | Loop CGM manager for Dexcom G7 that listens alongside the official G7 app. | Dexcom G7 | MIT | 9 | 2026-12 |
| [Lookout](https://github.com/xdrip-js/Lookout) | Rig service that connects to a Dexcom G5 transmitter over BLE to start and stop sessions and read glucose. | Dexcom G5 | unknown | 9 | 2026-12 |
| [blood-shepherd](https://github.com/alexandre-normand/blood-shepherd) (quiet) | Exploratory sync API for Dexcom G4 receiver data. | Dexcom G4 | MIT | 7 | 2023-12 |
| [bloodSheltie](https://github.com/alexandre-normand/bloodSheltie) (quiet) | Objective-C framework syncing data from Dexcom G4 receivers. | Dexcom G4 | MIT | 5 | 2016-05 |
| [iOS-ddata](https://github.com/hackingtype1/iOS-ddata) (archived) | Early iOS code linking over BLE to Dexcom G4/G5 and xDrip bridges. | Dexcom G4, Dexcom G5 | unknown | 5 | 2016-03 |
| [G4ShareSpy](https://github.com/mddub/G4ShareSpy) (quiet) | iOS framework that reads Dexcom G4 Share receiver data over BLE. | Dexcom G4 | MIT | 4 | 2019-02 |
| [dexcom-uart](https://github.com/bewest/dexcom-uart) (quiet) | JavaScript module for the Dexcom receiver serial and USB protocol. | Dexcom G4 | GPL-3.0 | 3 | 2014-12 |
| [cgm](https://github.com/jakebenz/cgm) (quiet) | Write-up of reverse-engineering the Dexcom G5 transmitter. | Dexcom G5 | unknown | 2 | 2019-01 |
| [dexy](https://github.com/karlkoorna/dexy) (archived) | Patches the Dexcom ONE app to bypass phone compatibility checks. | Dexcom ONE | MIT | 2 | 2022-02 |
| [g7scan](https://github.com/pimeys/g7scan) | Rebuilds a Dexcom G7 pairing code from the printed applicator label. | Dexcom G7 | GPL-3.0 | 0 | 2026-11 |
| [g7sim](https://github.com/LoopKit/g7sim) | Unofficial Dexcom G7 sensor emulator on Linux or macOS for developing apps without a sensor. | Dexcom G7 | MIT | 0 | 2026-12 |

## Documentation

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [awesome-diabetes-software](https://github.com/gcappon/awesome-diabetes-software) | Curated list of open diabetes research software: simulators, CGM analysis and prediction. | glucose | unknown | 30 | 2026-04 |
| [looptips](https://github.com/LoopKit/looptips) | LoopTips: practical tips for people already running Loop. | glucose | unknown | 11 | 2026-11 |
| [fda-presubmission](https://github.com/nightscout/fda-presubmission) (quiet) | Nightscout's community-maintained FDA pre-submission documents. | glucose | BSD-3-Clause | 6 | 2015-01 |
| [freeapsdocs](https://github.com/ivalkou/freeapsdocs) (quiet) | Documentation for FreeAPS X. | glucose | unknown | 6 | 2019-12 |
| [adapt](https://github.com/use-adapt/adapt) (quiet) | Planning tool for choosing among diabetes-related open source projects. | glucose | unknown | 4 | 2019-02 |
| [documentation](https://github.com/nightscout/documentation) (quiet) | Hub of links to documentation across the DIY diabetes projects. | glucose | MIT | 3 | 2024-08 |
| [xdrip.github.io](https://github.com/xdrip/xdrip.github.io) (quiet) | Developer documentation site for xDrip. | glucose | GPL-3.0 | 3 | 2021-07 |
| [osaid-compatibility-matrix](https://github.com/nightscout/osaid-compatibility-matrix) | Community knowledge base of pumps, sensors and countries that work with Loop, Trio and AndroidAPS. | glucose | MIT | 0 | 2026-10 |
| [AndroidAPS docs](https://androidaps.readthedocs.io/en/latest) | Documentation for AndroidAPS, including per-CGM and per-pump setup pages. | glucose | docs-only |  |  |
| [Automated Insulin Delivery (book)](https://www.artificialpancreasbook.com) | Free online book on how DIY automated insulin delivery systems work and how to use them. | glucose | docs-only |  |  |
| [iAPS docs](https://iaps.readthedocs.io/en/main) | Documentation for the iAPS closed-loop app. | glucose | docs-only |  |  |
| [Juggluco help](https://www.juggluco.nl/Jugglucohelp/introhelp.html) | Juggluco's help pages, including per-sensor instructions and limits. | glucose | docs-only |  |  |
| [Loop and Learn](https://www.loopandlearn.org) | Volunteer site with guides, build scripts and news for Loop, Trio and LoopFollow users. | glucose | docs-only |  |  |
| [LoopDocs](https://loopdocs.org) | Build, setup and troubleshooting documentation for the Loop iOS closed-loop app. | glucose | docs-only |  |  |
| [LoopFollow docs](https://loopfollowdocs.org) | Documentation for building and using LoopFollow. | glucose | docs-only |  |  |
| [Nightscout docs](https://nightscout.github.io) | Nightscout documentation: setup, hosting options and the list of supported uploaders per device. | glucose | docs-only |  |  |
| [OpenAPS docs](https://openaps.readthedocs.io/en/latest) | Documentation for building and running an OpenAPS rig and the oref algorithms. | glucose | docs-only |  |  |
| [OpenAPS.org](https://openaps.org) | Home of the OpenAPS project with background, outcomes and links to its docs. | glucose | docs-only |  |  |
| [TrioDocs](https://triodocs.org) | Documentation for the Trio iOS closed-loop app. | glucose | docs-only |  |  |
| [xDrip guides](https://navid200.github.io/xDrip) | Community installation, setup and troubleshooting guides for xDrip+. | glucose | docs-only |  |  |
| [xDrip+ docs](https://xdrip.readthedocs.io/en/latest) | Documentation for xDrip+, including sensor connection guides. | glucose | docs-only |  |  |
| [xDrip4iOS docs](https://xdrip4ios.readthedocs.io/en/latest) | User guide for xDrip4iOS, including supported sensors and follower modes. | glucose | docs-only |  |  |

## Other CGM drivers

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [AidexSendXdrip](https://github.com/andyrozman/AidexSendXdrip) (quiet) | Defines the broadcast intents of the Aidex app so xDrip and other apps can receive its readings. | Aidex | unknown | 10 | 2022-03 |
| [EversenseKit](https://github.com/bastiaanv/EversenseKit) | Loop CGM manager for the implanted Eversense sensor. | Eversense | unknown | 5 | 2026-11 |
| [dextrace](https://github.com/brkss/dextrace) | Unofficial reverse-engineering of the Sibionics GS1 cloud API for personal data access. | Sibionics GS1 | unknown | 3 | 2025-06 |
| [eversense-android-app-patched](https://github.com/pablodelolmo/eversense-android-app-patched) (quiet) | Patched Eversense app that hands data to ESEL, xDrip+ and AndroidAPS. | Eversense | unknown | 3 | 2019-10 |
| [OpenCareSens-air](https://github.com/ErikDeBruijn/OpenCareSens-air) | Clean-room C and Java reimplementation of the CareSens Air calibration library, matching the vendor binary's output. | CareSens Air | GPL-2.0 | 3 | 2026-03 |
| [sibionics_cgm_ha](https://github.com/chalimov/sibionics_cgm_ha) | Home Assistant integration that connects to a Sibionics GS1 sensor over BLE, running the vendor calibration via ARM64 emulation. | Sibionics GS1 | unknown | 2 | 2026-04 |
| [SibionicsKit](https://github.com/ETolboom/SibionicsKit) | Trio/Loop CGM driver for Sibionics GS3 sensors (V3 protocol). | Sibionics GS3 | MIT | 2 | 2026-12 |
| [AccuChekKit](https://github.com/bastiaanv/AccuChekKit) | Loop CGM driver for Accu-Chek SmartGuide sensors (tested on European units). | Accu-Chek SmartGuide | unknown | 1 | 2026-09 |
| [aidex-x-cgm](https://github.com/brkss/aidex-x-cgm) | Go service with a reverse-engineered AiDEX X / LinX cloud API and a bridge to Nightscout. | Aidex X, LinX | unknown | 1 | 2026-04 |
| [CGMBand](https://github.com/fengcunhan/CGMBand) | Shows Sinocare iCan CGM glucose on a phone dashboard, Mi Band 9 Pro and Mac menu bar with high/low alerts (Chinese-language). | Sinocare iCan, Mi Band 9 Pro | unknown | 1 | 2026-10 |
| [dialPlate](https://github.com/Zld1994/dialPlate) | Local Android bridge that shows Ottai, xDrip+ or Nightscout glucose on Huawei Watch GT 5 Pro faces via the calendar. | Ottai, Huawei Watch GT 5 Pro | MIT | 1 | 2026-12 |
| [hacs-yuwell-sensor](https://github.com/ytwytw/hacs-yuwell-sensor) | Home Assistant integration that connects locally over Bluetooth to Yuwell Anytime CT5 CGM sensors. | Yuwell Anytime CT5 | unknown | 1 | 2026-04 |
| [LinxCGMKit-Trio](https://github.com/Hristos0527/LinxCGMKit-Trio) | LoopKit CGM plugin that reads LinX sensors for Trio by passively scanning their Bluetooth advertisements. | LinX | unknown | 1 | 2026-12 |
| [OttaiCN-Mod](https://github.com/qocaier/OttaiCN-Mod) | Modified Chinese Ottai app that removes regional restrictions, mainly for sensor activation (Russian-language). | Ottai | MPL-2.0 | 1 | 2026-11 |
| [SyaiKit](https://github.com/ETolboom/SyaiKit) | Trio/Loop CGM driver for the Syai Ultra (X1) sensor. | Syai Ultra X1 | MIT | 1 | 2026-12 |
| [aidex-x-linx-ble-reader](https://github.com/Arrow36/aidex-x-linx-ble-reader) | Windows research tool that reads AiDEX X and LinX glucose from their Bluetooth advertisements. | Aidex X, LinX | MIT | 0 | 2026-08 |
| [CareSensKit](https://github.com/bastiaanv/CareSensKit) | Work-in-progress Loop driver for the CareSens Air CGM. | CareSens Air | unknown | 0 | 2026-09 |
| [ican-to-apple-health](https://github.com/Nice0w0/ican-to-apple-health) | iOS Shortcut that imports the iCan app's spreadsheet export of iCan i3/i6 or Sibionics readings into Apple Health. | Sinocare iCan, Sibionics GS1 | MIT | 0 | 2026-11 |
| [medtrum-cgm-pump](https://github.com/outsiderz/medtrum-cgm-pump) | Home Assistant integration for Medtrum EasyView CGM sensors and pumps. | Medtrum TouchCare Nano | MIT | 0 | 2026-09 |
| [OttaiKit](https://github.com/aa-trsv/OttaiKit) | iAPS plugin project for Ottai CGM sensors. | Ottai | unknown | 0 | 2026-12 |

## Tidepool

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [blip](https://github.com/tidepool-org/blip) | Tidepool for Web: views diabetes device data in one place. | glucose | BSD-2-Clause | 112 | 2026-12 |
| [development](https://github.com/tidepool-org/development) | Local development environment for the Tidepool stack. | glucose | BSD-2-Clause | 42 | 2026-12 |
| [tideline](https://github.com/tidepool-org/tideline) | Timeline visualisation library for diabetes data used in Blip. | glucose | BSD-2-Clause | 41 | 2026-12 |
| [webmtp](https://github.com/tidepool-org/webmtp) | Accesses devices over MTP from the browser, used for device uploads. | glucose | BSD-2-Clause | 23 | 2025-12 |
| [cp2102](https://github.com/tidepool-org/cp2102) | User-space Node.js driver for the Silicon Labs CP2102 USB bridge found in meters. | glucose | BSD-2-Clause | 20 | 2026-05 |
| [viz](https://github.com/tidepool-org/viz) | Tidepool data visualisation components for diabetes device data. | glucose | BSD-2-Clause | 18 | 2026-12 |
| [data-analytics](https://github.com/tidepool-org/data-analytics) | Analysis code for the Tidepool Big Data Donation Project. | glucose | BSD-2-Clause | 10 | 2026-10 |
| [windows-driver](https://github.com/tidepool-org/windows-driver) | All-in-one Windows USB driver for diabetes devices used by the Tidepool uploader. | glucose | unknown | 10 | 2026-12 |
| [tide-whisperer](https://github.com/tidepool-org/tide-whisperer) | Data access API for Tidepool's diabetes data. | glucose | BSD-2-Clause | 8 | 2026-12 |
| [jellyfish](https://github.com/tidepool-org/jellyfish) | Tidepool service that receives diabetes data uploads. | glucose | unknown | 6 | 2026-10 |
| [command-line-data-tools](https://github.com/tidepool-org/command-line-data-tools) (quiet) | Command-line tools for working with Tidepool data. | glucose | BSD-2-Clause | 5 | 2018-08 |
| [dfaker](https://github.com/tidepool-org/dfaker) (quiet) | Generator of fake diabetes device data for testing. | glucose | BSD-2-Clause | 5 | 2015-12 |
| [TideSync](https://github.com/auxlife/TideSync) (quiet) | Script that syncs xDrip data to Tidepool. | glucose | GPL-3.0 | 5 | 2018-08 |
| [ble-glucose](https://github.com/tidepool-org/ble-glucose) | Retrieves readings from blood glucose meters over Bluetooth LE. | glucose | BSD-2-Clause | 4 | 2026-11 |
| [export](https://github.com/tidepool-org/export) | Service that exports Tidepool data to Excel. | glucose | BSD-2-Clause | 4 | 2026-12 |
| [data-science-tidepool-api-python](https://github.com/tidepool-org/data-science-tidepool-api-python) (quiet) | Python bindings for fetching Tidepool data. | glucose | BSD-2-Clause | 3 | 2023-07 |
| [tidepool-cli-tools](https://github.com/tomwhite/tidepool-cli-tools) (quiet) | Loads historical FreeStyle Libre data into Tidepool. | glucose | unknown | 2 | 2020-03 |
| [TidepoolService](https://github.com/tidepool-org/TidepoolService) | Loop service plugin that uploads Loop data to Tidepool. | glucose | BSD-2-Clause | 2 | 2025-09 |
| [TidepoolKit](https://github.com/tidepool-org/TidepoolKit) | iOS SDK for reading and writing Tidepool data. | glucose | BSD-2-Clause | 1 | 2026-11 |
| [Tidepool Developer Portal](https://developer.tidepool.org) | Tidepool developer portal with API documentation. | glucose | docs-only |  |  |

## Dexcom Share clients

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [pydexcom](https://github.com/gagebenne/pydexcom) | Python client for Dexcom Share, the follower cloud, returning current and recent glucose readings. | Dexcom G6, Dexcom G7, Dexcom | MIT | 264 | 2026-08 |
| [dexcom-share](https://github.com/TooTallNate/dexcom-share) (quiet) | Node.js async-iterator API for reading Dexcom Share glucose. | Dexcom G6, Dexcom G7 | unknown | 13 | 2023-03 |
| [Dexcom_Follow](https://github.com/Hynesman/Dexcom_Follow) (quiet) | ESP32 library for Dexcom Follow, derived from pydexcom. | Dexcom G6, Dexcom G7 | MIT | 12 | 2023-08 |
| [NightscoutShareServer](https://github.com/dabear/NightscoutShareServer) (quiet) | Server that imitates Dexcom Share but serves glucose from Nightscout, so Share-only apps can read it. | Dexcom G6, Dexcom G7 | unknown | 12 | 2020-02 |
| [dexcom](https://github.com/coderkearns/dexcom) | JavaScript library for reading glucose from the Dexcom Share API. | Dexcom G6, Dexcom G7 | MIT | 11 | 2026-04 |
| [dexcom-share-client-swift](https://github.com/mddub/dexcom-share-client-swift) (quiet) | Swift client for Dexcom Share used by Loop's Share CGM source. | Dexcom G6, Dexcom G7 | MIT | 10 | 2021-05 |
| [dexcom_tools](https://github.com/jerm/dexcom_tools) (quiet) | Tools for reading the Dexcom Share API and acting on it. | Dexcom G6, Dexcom G7 | MIT | 10 | 2017-11 |
| [dexcom](https://github.com/Calebh101/dexcom) | Dart library for reading Dexcom Share data. | Dexcom G6, Dexcom G7 | MIT | 9 | 2026-08 |
| [dexcom-share-api](https://github.com/aud/dexcom-share-api) (quiet) | Lightweight JavaScript wrapper for the unofficial Dexcom Share API. | Dexcom G6, Dexcom G7 | MIT | 9 | 2024-03 |
| [dexcomClient](https://github.com/ryan-berger/dexcomClient) (quiet) | Go client for the Dexcom Share API. | Dexcom G6, Dexcom G7 | MIT | 8 | 2021-10 |
| [DexcomAPI](https://github.com/Ldalvik/DexcomAPI) | Dexcom Follow API client for ESP32 and ESP8266. | Dexcom G6, Dexcom G7 | GPL-2.0 | 7 | 2025-08 |
| [dexcom-go](https://github.com/t1labs/dexcom-go) (quiet) | Go SDK for Dexcom Share. | Dexcom G6, Dexcom G7 | Apache-2.0 | 5 | 2019-01 |
| [sharekit](https://github.com/ItsLimeNade/sharekit) | Library that gives one interface to LibreLinkUp and Dexcom Share. | Dexcom G6, Dexcom G7, FreeStyle Libre, Dexcom | MIT | 5 | 2026-08 |
| [cgm.js](https://github.com/brettfarrow/cgm.js) | JavaScript Dexcom Share client based on pydexcom. | Dexcom G6, Dexcom G7, Dexcom | MIT | 4 | 2026-09 |
| [dexcom-api-client](https://github.com/DiaKEM/dexcom-api-client) | TypeScript client for Dexcom's sharing service. | Dexcom G6, Dexcom G7 | MIT | 4 | 2024-12 |
| [dexrs](https://github.com/makors/dexrs) | Rust library for the Dexcom Share API. | Dexcom G6, Dexcom G7 | MIT | 3 | 2026-09 |
| [ShareClientDotNet](https://github.com/dabear/ShareClientDotNet) (quiet) | C# classes for retrieving glucose from Dexcom Share. | Dexcom G6, Dexcom G7 | unknown | 3 | 2018-10 |
| [rsdexcom](https://github.com/sedyn/rsdexcom) (quiet) | Rust library for ESP32 that reads the Dexcom Share service. | Dexcom G6, Dexcom G7 | MIT | 2 | 2024-01 |

## LibreLinkUp and LibreView clients

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [libre-link-up-api-client](https://github.com/DiaKEM/libre-link-up-api-client) | TypeScript client that reads CGM data from LibreLinkUp, Abbott's follower cloud. | FreeStyle Libre 2, FreeStyle Libre 3 | MIT | 215 | 2026-02 |
| [libreview-unofficial](https://github.com/FokkeZB/libreview-unofficial) (archived) | Unofficial documentation of the LibreView and LibreLinkUp cloud API. | FreeStyle Libre 2, FreeStyle Libre 3 | unknown | 72 | 2024-05 |
| [libre-link-unofficial-api](https://github.com/DRFR0ST/libre-link-unofficial-api) | Unofficial TypeScript API for LibreLinkUp. | FreeStyle Libre 2, FreeStyle Libre 3, FreeStyle Libre | MIT | 54 | 2025-12 |
| [freestyle-libre-parser-viewer](https://github.com/nahog/freestyle-libre-parser-viewer) (quiet) | Parser and viewer for the CSV exported by FreeStyle Libre readers. | FreeStyle Libre 2, FreeStyle Libre 3 | unknown | 41 | 2018-06 |
| [pylibrelinkup](https://github.com/robberwick/pylibrelinkup) | Python client for the LibreLinkUp API. | FreeStyle Libre 2, FreeStyle Libre 3 | MIT | 40 | 2026-10 |
| [HealthConnect-LibreLinkUp](https://github.com/c99koder/HealthConnect-LibreLinkUp) | Syncs LibreLinkUp readings to Android Health Connect and Wear OS. | FreeStyle Libre 2, FreeStyle Libre 3 | Apache-2.0 | 19 | 2026-08 |
| [freestyle_libre](https://github.com/bertBruynooghe/freestyle_libre) (quiet) | Ruby gem reading FreeStyle Libre readers over USB and from the official cloud. | FreeStyle Libre 2, FreeStyle Libre 3 | MIT | 11 | 2017-05 |
| [libre-linkup-py](https://github.com/smpurkis/libre-linkup-py) | Unofficial Python LibreLinkUp client. | FreeStyle Libre 2, FreeStyle Libre 3 | Apache-2.0 | 5 | 2025-10 |
| [LibreLinkUpClient](https://github.com/Moobywotsit/LibreLinkUpClient) (quiet) | Java client for the LibreLinkUp API. | FreeStyle Libre 2, FreeStyle Libre 3 | Apache-2.0 | 5 | 2023-08 |
| [gollu](https://github.com/danishm/gollu) | Go client for the LibreLinkUp API. | FreeStyle Libre 2, FreeStyle Libre 3 | MIT | 3 | 2025-10 |
| [cgmsharp](https://github.com/pingfu/cgmsharp) | .NET client for the LibreLinkUp API. | FreeStyle Libre 2, FreeStyle Libre 3 | unknown | 2 | 2026-04 |
| [glucoplot-libre](https://github.com/voberto/glucoplot-libre) | Linux PDF report generator for FreeStyle Libre data. | FreeStyle Libre 2, FreeStyle Libre 3 | MIT | 2 | 2025-04 |
| [Libre-client](https://github.com/ItsLimeNade/Libre-client) (quiet) | Simple client for getting Libre CGM data from the cloud. | FreeStyle Libre 2, FreeStyle Libre 3 | unknown | 2 | 2024-02 |
| [librelink-up-tg](https://github.com/Pavelavl/librelink-up-tg) | LibreLinkUp notifier for Telegram. | FreeStyle Libre 2, FreeStyle Libre 3 | unknown | 2 | 2025-02 |
| [libreview](https://github.com/Svagtlys/libreview) (quiet) | Python wrapper for LibreLinkUp with helper functions. | FreeStyle Libre 2, FreeStyle Libre 3 | GPL-3.0 | 2 | 2024-01 |
| [LibreViewApi](https://github.com/bofrese/LibreViewApi) (quiet) | Python API for LibreView and LibreLinkUp. | FreeStyle Libre 2, FreeStyle Libre 3 | MIT | 2 | 2022-01 |
| [glu](https://github.com/serhiitroinin/glu) | Command-line tool for Libre 3 glucose, time in range and targets via LibreLinkUp. | FreeStyle Libre 2, FreeStyle Libre 3 | MIT | 0 | 2026-09 |
| [Abbott Libre Data Sharing API (FDA K223537)](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K223537) | FDA 510(k) record for Abbott's Libre Data Sharing API, the cloud interface that sends Libre 2/3 data to authorised partner software. | FreeStyle Libre 2, FreeStyle Libre 3 | proprietary, application |  |  |

## Blood glucose meters

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [glucometerutils](https://github.com/glucometers-tech/glucometerutils) (quiet) | Python utilities for downloading readings from many blood glucose meters over USB and serial. | FreeStyle Libre reader, OneTouch, Contour, Accu-Chek | unknown | 242 | 2023-08 |
| [glucometer-protocols](https://github.com/glucometers-tech/glucometer-protocols) (quiet) | Shared descriptions of reverse-engineered glucometer protocols. | glucose | unknown | 103 | 2023-08 |
| [gluco](https://github.com/nebulabio/gluco) (quiet) | Open source glucometer hardware design. | glucose | unknown | 52 | 2016-05 |
| [OpenGlucose](https://github.com/xclaesse/OpenGlucose) (quiet) | Desktop app that reads supported glucometers and shows statistics. | glucose | GPL-2.0 | 44 | 2016-02 |
| [accuchek](https://github.com/emogenet/accuchek) (quiet) | C++ code reading an Accu-Chek Guide meter over bare-metal USB. | Accu-Chek Guide | Unlicense | 43 | 2024-12 |
| [GlucometerBluetoothToHealthKit](https://github.com/LiamsGitHub/GlucometerBluetoothToHealthKit) (quiet) | Downloads glucometer readings over Bluetooth and writes them to HealthKit. | glucose | unknown | 29 | 2018-11 |
| [contour-glucose](https://github.com/CodeMonkeySteve/contour-glucose) (quiet) | Linux support for the Bayer Contour USB meter. | Contour USB | GPL-2.0 | 19 | 2014-05 |
| [contourtool](https://github.com/bnjones/contourtool) (quiet) | Reads data from Contour Next USB meters. | Contour Next USB | GPL-3.0 | 16 | 2016-07 |
| [freestyle-hid](https://github.com/glucometers-tech/freestyle-hid) (quiet) | Python library for the HID protocol of Abbott FreeStyle devices, including the Libre reader. | FreeStyle Libre reader | Apache-2.0 | 9 | 2023-08 |
| [AppiaGlucometers](https://github.com/sivulich/AppiaGlucometers) (quiet) | Android drivers for Bioland G-500 and OneTouch Select Plus Flex meters. | Bioland G-500, OneTouch Select Plus Flex | unknown | 8 | 2022-05 |
| [Universal-Glucometer](https://github.com/MeehanMakerGuy/Universal-Glucometer) (quiet) | Open glucometer aimed at using test strips from any brand. | glucose | GPL-3.0 | 6 | 2016-09 |
| [bgmeter](https://github.com/spuriousdata/bgmeter) (quiet) | Linux tool for reading, plotting and annotating glucometer data. | glucose | unknown | 5 | 2014-01 |
| [python-accuchek](https://github.com/lamby/python-accuchek) (quiet) | Python interface to Accu-Chek meters. | Accu-Chek | unknown | 4 | 2015-10 |
| [AccuChekByteMapper](https://github.com/ZeCaype/AccuChekByteMapper) (quiet) | Maps the BLE byte arrays from Accu-Chek meters to readings. | Accu-Chek | unknown | 3 | 2020-03 |
| [BloodSpider](https://github.com/barnhill/BloodSpider) (archived) | C# importer for reverse-engineered glucometer protocols. | glucose | unknown | 3 | 2018-05 |

## CGM apps (direct sensor)

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [xDrip](https://github.com/NightscoutFoundation/xDrip) | xDrip+: Android CGM app that reads Dexcom, Libre and other sensors directly or from vendor apps, alarms, and uploads to Nightscout. | Dexcom G6, Dexcom G7, Dexcom ONE+, Dexcom Stelo, FreeStyle Libre 2, Dexcom and 1 more | GPL-3.0 | 1.8k | 2026-12 |
| [Juggluco](https://github.com/j-kaltes/Juggluco) | Android and Wear OS app reading Libre 2/3, Dexcom G7/ONE+, Sibionics, CareSens Air, Accu-Chek SmartGuide and Aidex sensors over Bluetooth. | FreeStyle Libre 2, FreeStyle Libre 3, Dexcom G7, Dexcom ONE+, Sibionics GS1, Sibionics GS3 and 5 more | GPL-3.0 | 490 | 2026-11 |
| [xdripswift](https://github.com/JohanDegraeve/xdripswift) | xDrip4iOS: iPhone and Apple Watch app that connects to Dexcom and Libre sensors or follows Nightscout and LibreLinkUp, with alarms. | Dexcom G6, Dexcom G7, Dexcom Stelo, FreeStyle Libre 2 | GPL-3.0 | 469 | 2026-12 |
| [GlucoseDirect](https://github.com/creepymonster/GlucoseDirect) | Swift iPhone app for FreeStyle Libre: direct Libre 2 EU Bluetooth, Libre 1 via Bubble transmitter, Libre 3 via LibreLinkUp. | FreeStyle Libre 1, FreeStyle Libre 2, FreeStyle Libre 3 | MIT | 423 | 2026-09 |
| [xDrip-plus](https://github.com/jamorham/xDrip-plus) | Lead developer's research repository of xDrip+, where new sensor support is developed before the community release. | Dexcom G7, FreeStyle Libre 2 | GPL-3.0 | 374 | 2026-12 |
| [Spike](https://github.com/SpikeApp/Spike) (quiet) | iOS CGM app that read Dexcom transmitters and Libre transmitter bridges directly and uploaded to Nightscout. | Dexcom G5, Dexcom G6, FreeStyle Libre 1, G6 | GPL-3.0 | 322 | 2024-11 |
| [xDrip](https://github.com/StephenBlackWasAlreadyTaken/xDrip) (quiet) | Original xDrip Android app that read Dexcom G4 signals through a DIY wixel bridge; ancestor of xDrip+. | Dexcom G4 | GPL-3.0 | 209 | 2017-11 |
| [iosxdripreader](https://github.com/JohanDegraeve/iosxdripreader) (archived) | Predecessor of xDrip4iOS that read xDrip and xBridge transmitters on iOS. | glucose | GPL-3.0 | 88 | 2019-10 |
| [Liapp](https://github.com/CMKlug/Liapp) (archived) | Unofficial Android app for reading FreeStyle Libre sensors over NFC. | FreeStyle Libre 1 | Apache-2.0 | 57 | 2016-03 |
| [OpenLibre](https://github.com/DorianScholz/OpenLibre) (archived) | Android app that read FreeStyle Libre 1 sensors over NFC and uploaded to Tidepool. | FreeStyle Libre 1 | GPL-3.0 | 49 | 2020-04 |
| [sweet-health](https://github.com/holtwick/sweet-health) (quiet) | Simple CGM monitor for Dexcom, Libre and Nightscout. | glucose | MIT | 4 | 2024-08 |
| [DiaBLE](https://github.com/gui-dos/DiaBLE) (archived) | iPhone and Apple Watch research app talking to Libre and Dexcom G7 sensors over NFC and BLE; many open apps reuse its protocol code. | FreeStyle Libre 2, FreeStyle Libre 3, Dexcom G7 | MIT | 2 | 2026-07 |
| [DexcomKit](https://github.com/kylebshr/DexcomKit) | Swift package that connects directly to a Dexcom G7 sensor and streams readings alongside the official Dexcom app. | Dexcom G7 | MIT | 1 | 2026-07 |
| [ahead-ble](https://github.com/NootedNoot/ahead-ble) | Android app that reads a Dexcom G7 directly over Bluetooth and writes readings to Health Connect. | Dexcom G7 | GPL-3.0 | 0 | 2026-11 |
| [Pebbels](https://github.com/IT-Haase/Pebbels) | Pet CGM monitor for iOS and Android that reads Dexcom G7 and ONE+ sensors over Bluetooth; Aidex support in progress. | Dexcom G7, Dexcom ONE+ | GPL-3.0 | 0 | 2026-07 |

## Glucose analysis

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [agata](https://github.com/gcappon/agata) (quiet) | MATLAB toolbox for automated glucose data analysis. | glucose | GPL-3.0 | 12 | 2023-10 |
| [babelbetes](https://github.com/nudgebg/babelbetes) | Harmonises CGM and insulin-pump time series from public diabetes study datasets. | glucose | unknown | 10 | 2026-11 |
| [glooko-reader](https://github.com/spamsch/glooko-reader) | Unofficial Python client for Glooko returning Omnipod 5 pump and CGM data. | Omnipod 5, Dexcom | MIT | 9 | 2026-03 |
| [CGM_Performance_Assessment](https://github.com/IfDTUlm/CGM_Performance_Assessment) | Statistical tools for assessing CGM system accuracy in clinical studies. | glucose | MIT | 8 | 2026-02 |
| [openaps-glucosetools](https://github.com/loudnate/openaps-glucosetools) (quiet) | Tools for cleaning and reformatting glucose sensor data in openaps. | glucose | MIT | 6 | 2016-03 |
| [Bayesian-Denoising-CGM](https://github.com/NunzioCamer/Bayesian-Denoising-CGM) (quiet) | Bayesian denoising for coloured, non-stationary noise in CGM time series. | glucose | unknown | 5 | 2023-06 |
| [py_agata](https://github.com/gcappon/py_agata) | Python port of the AGATA glucose analysis toolbox. | glucose | GPL-3.0 | 5 | 2024-12 |
| [iglu_python](https://github.com/staskh/iglu_python) | Python version of the iglu CGM metrics package. | glucose | GPL-2.0 | 4 | 2025-11 |
| [insulin-need](https://github.com/isabelladegen/insulin-need) (quiet) | Finds patterns in insulin need in the OpenAPS Data Commons (NeurIPS TS4H 2022 workshop code). | glucose | GPL-3.0 | 4 | 2023-02 |
| [marjorie](https://github.com/jku-vds-lab/marjorie) (quiet) | Web-based visual exploration of patterns in type 1 diabetes data. | glucose | MIT | 4 | 2024-01 |
| [cgm-data-processor](https://github.com/Warren8824/cgm-data-processor) | Python library processing diabetes device exports in SQLite, CSV and XML formats. | glucose | MIT | 2 | 2025-12 |
| [diametrics-webapp](https://github.com/cafoala/diametrics-webapp) | Dash web app computing glycaemic control metrics from CGM data. | glucose | MIT | 2 | 2026-11 |
| [glyculator](https://github.com/kpagacz/glyculator) (quiet) | Web tool computing glycaemic variability indices from CGM data. | glucose | unknown | 2 | 2020-08 |
| [CGDA](https://github.com/EvdVossen/CGDA) (quiet) | Package for processing continuous glucose data. | glucose | unknown | 1 | 2022-01 |
| [CGMTSA](https://github.com/RyanJ-Shao/CGMTSA) | Time-series analysis package for CGM data. | glucose | MIT | 1 | 2025-07 |

## Follower and monitor apps

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [nightguard](https://github.com/nightscout/nightguard) | iOS and watchOS app that follows a Nightscout site with alarms, widgets and watch complications. | Apple Watch | AGPL-3.0 | 289 | 2026-12 |
| [LoopFollow](https://github.com/loopandlearn/LoopFollow) | iOS app for caregivers that follows Loop, Trio or Nightscout data with alarms. | glucose | AGPL-3.0 | 158 | 2026-12 |
| [NightWatch](https://github.com/StephenBlackWasAlreadyTaken/NightWatch) (quiet) | Early native Android Nightscout client with alerts and Android Wear support. | glucose | GPL-3.0 | 91 | 2018-07 |
| [GlucoDataAuto](https://github.com/pachi81/GlucoDataAuto) | Android Auto extension for GlucoDataHandler that shows glucose on the car screen. | glucose | MIT | 58 | 2026-11 |
| [LoopCaregiver](https://github.com/LoopKit/LoopCaregiver) | Caregiver app from the Loop project for following and remotely commanding a Loop user through Nightscout. | glucose | unknown | 40 | 2026-11 |
| [ios-monitor](https://github.com/nightscout/ios-monitor) (quiet) | Early native iOS app for viewing Nightscout data. | glucose | unknown | 24 | 2018-03 |
| [Nightscouter](https://github.com/someoneAnyone/Nightscouter) (quiet) | Native iOS app for displaying Nightscout site data. | glucose | MIT | 19 | 2021-02 |
| [trndi](https://github.com/slicke/trndi) | Desktop app for Windows, macOS, Linux and Raspberry Pi that shows CGM data from Nightscout, Dexcom, Libre, Tandem Source, CareLink or xDrip. | glucose | GPL-3.0 | 14 | 2026-12 |
| [strimma](https://github.com/psjostrom/strimma) | Android companion that reads glucose from other CGM apps' notifications or broadcasts, alerts, and pushes to Nightscout and Tidepool. | glucose | GPL-3.0 | 8 | 2026-12 |
| [lasso](https://github.com/nightscout/lasso) (quiet) | Early Nightscout remote monitor for Android using MQTT. | glucose | GPL-3.0 | 4 | 2015-07 |
| [spike](https://github.com/balajsebastian/spike) | Always-on glucose display and loud alarm app for iOS and Android fed by Dexcom, LibreLinkUp or Nightscout. | glucose | GPL-3.0 | 4 | 2026-12 |
| [glance](https://github.com/taejeong1126/glance) | Wear OS glucose monitoring app reading Dexcom Share, Nightscout and other sources. | Wear OS | GPL-3.0 | 2 | 2026-06 |
| [lfhub](https://github.com/loopandlearn/lfhub) | Per-family server that drives LoopFollow badges, live activities and alarms over Apple push (alpha). | glucose | AGPL-3.0 | 2 | 2026-12 |
| [LoopFollowAndroid](https://github.com/loopandlearn/LoopFollowAndroid) | Android version of LoopFollow for following a Loop or Nightscout user. | glucose | AGPL-3.0 | 0 | 2026-12 |

## Nightscout API clients

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [python-nightscout](https://github.com/ps2/python-nightscout) (quiet) | Python client for the Nightscout API. | glucose | unknown | 26 | 2023-10 |
| [NightscoutKit](https://github.com/mpangburn/NightscoutKit) (quiet) | Swift wrapper around the Nightscout API. | glucose | MIT | 8 | 2024-01 |
| [cinnamon](https://github.com/ItsLimeNade/cinnamon) | Type-safe Nightscout client library for Rust. | glucose | MIT | 5 | 2026-10 |
| [dcalc](https://github.com/nightscout/dcalc) (quiet) | JavaScript library that computes insulin on board, carbs on board and profile values from Nightscout data. | glucose | MIT | 5 | 2016-01 |
| [nightscout](https://github.com/ecc1/nightscout) (quiet) | Go package for sending data to and reading data from Nightscout. | glucose | MIT | 4 | 2023-02 |
| [NightscoutAPIClient](https://github.com/ivalkou/NightscoutAPIClient) (quiet) | Nightscout API client that lets Loop use a Nightscout site as a remote CGM source. | glucose | unknown | 4 | 2022-03 |
| [GlucoPy](https://github.com/Matze1985/GlucoPy) (quiet) | Python module for reading glucose from Nightscout. | glucose | MIT | 2 | 2019-07 |
| [goscout](https://github.com/jwoglom/goscout) (quiet) | CGM data manager in Go that speaks a Nightscout-compatible API. | glucose | unknown | 2 | 2021-05 |
| [nightscout-api-client](https://github.com/ella7/nightscout-api-client) (quiet) | PHP client for Nightscout generated from its Swagger description. | glucose | Apache-2.0 | 2 | 2016-12 |
| [nightscout-go](https://github.com/adamlounds/nightscout-go) | Experimental Nightscout-compatible server written in Go. | glucose | AGPL-3.0 | 1 | 2025-11 |
| [NightscoutKit](https://github.com/LoopKit/NightscoutKit) | iOS framework that uploads to and fetches from Nightscout sites; used by Loop. | glucose | unknown | 1 | 2026-12 |
| [ns-rest-client-v3](https://github.com/tanja3981/ns-rest-client-v3) (quiet) | Java library for the Nightscout REST API v3. | glucose | Apache-2.0 | 1 | 2019-08 |
| [nightscout-client-dotnet](https://github.com/aMoNsTeR-dev/nightscout-client-dotnet) (quiet) | .NET REST client library for Nightscout. | glucose | unknown | 0 | 2024-06 |
| [nightscout-rs](https://github.com/E-Allie/nightscout-rs) | Alpha Rust client with typed models for the Nightscout v3 API. | glucose | AGPL-3.0 | 0 | 2026-05 |

## Autotune and settings tools

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [APS-what-if](https://github.com/ga-zelle/APS-what-if) | Replays any past time slot to show how insulin delivery would have differed under other APS settings. | glucose | unknown | 38 | 2026-11 |
| [nighttune](https://github.com/houthacker/nighttune) | Web interface for running Nightscout autotune. | glucose | GPL-3.0 | 19 | 2026-08 |
| [AutorunAutotune](https://github.com/joeyede/AutorunAutotune) (quiet) | Runs OpenAPS autotune automatically and uploads results to Nightscout. | glucose | MIT | 11 | 2021-06 |
| [autotune-docker](https://github.com/p5nbTgip0r/autotune-docker) (quiet) | Docker image for running oref0 autotune. | glucose | unknown | 10 | 2019-06 |
| [tune](https://github.com/mariusae/tune) (quiet) | Parameter-tuning models for Loop settings. | glucose | unknown | 9 | 2023-07 |
| [nightscout-autotune](https://github.com/houthacker/nightscout-autotune) | Runs OpenAPS autotune against a Nightscout site to suggest basal, ISF and carb-ratio changes. | glucose | unknown | 5 | 2025-10 |
| [autotune-cloud](https://github.com/nielsmaerten/autotune-cloud) (archived) | Ran oref0 autotune daily as a cloud service. | glucose | unknown | 3 | 2022-12 |
| [AutoTuneSharp](https://github.com/Suchiman/AutoTuneSharp) (quiet) | C# port of the oref0 autotune algorithm. | glucose | unknown | 1 | 2022-12 |
| [GetProfileJVM](https://github.com/p5nbTgip0r/GetProfileJVM) (quiet) | Kotlin converter from a Nightscout profile to the OpenAPS profile format. | glucose | unknown | 0 | 2021-05 |

## Nightscout server

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [cgm-remote-monitor](https://github.com/nightscout/cgm-remote-monitor) | Self-hosted Nightscout server that stores CGM, pump and treatment data and serves the REST API most open diabetes tools read and write. | glucose | AGPL-3.0 | 2.9k | 2026-12 |
| [nocturne](https://github.com/nightscout/nocturne) | Rewrite of the Nightscout API in .NET with built-in connectors for Dexcom, Glooko, LibreLinkUp and CareLink, plus statistics and reports. | glucose | unknown | 183 | 2026-12 |
| [lumose](https://github.com/lumose-health/lumose) | Open source diabetes data platform with AI-assisted analysis that takes in Nightscout and other CGM sources. | glucose | GPL-3.0 | 145 | 2026-12 |
| [nightscout-connect](https://github.com/nightscout/nightscout-connect) | Nightscout module that pulls readings from vendor diabetes clouds such as Dexcom Share into a Nightscout site; replaces the older bridge plugin. | glucose | AGPL-3.0 | 60 | 2026-09 |
| [nightscout-aggregator](https://github.com/nightscout/nightscout-aggregator) (quiet) | Proxy that merges the websocket streams of several Nightscout servers into one feed for a client. | glucose | unknown | 9 | 2020-11 |
| [CGMIcon](https://github.com/scimone/CGMIcon) (quiet) | Windows tray icon showing blood sugar and trend from Nightscout. | glucose | MIT | 4 | 2023-07 |
| [dataxfer](https://github.com/NightscoutFoundation/dataxfer) (quiet) | Proof-of-concept web tool for moving data out of Nightscout databases into other platforms. | glucose | GPL-3.0 | 4 | 2022-02 |
| [nightscout-implementation-on-aws-ec2-docker](https://github.com/awsdataarchitect/nightscout-implementation-on-aws-ec2-docker) (quiet) | Guide to deploying Nightscout on AWS. | glucose | MIT | 4 | 2023-06 |
| [Nightscout](https://b77.ai/apps/nightscout) | Your Nightscout glucose data, conversational. | glucose | unknown |  |  |

## Reports and analysis on Nightscout

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [ns-exporter](https://github.com/justmara/ns-exporter) (quiet) | Exports Nightscout data to InfluxDB for Grafana dashboards. | glucose | unknown | 14 | 2023-10 |
| [scout](https://github.com/jwoglom/scout) | CGM data analysis tool for Nightscout data. | glucose | GPL-3.0 | 10 | 2026-12 |
| [xdrip-report](https://github.com/gfornax/xdrip-report) | Offline PDF report generator that reads the xDrip+ database directly. | glucose | GPL-3.0 | 7 | 2025-06 |
| [nightscout-lucid](https://github.com/ssuppe/nightscout-lucid) | Glucose analytics dashboard in the style of Dexcom Clarity that reads a personal Nightscout site. | glucose | AGPL-3.0 | 5 | 2026-08 |
| [loop-cr-review](https://github.com/peisenh/loop-cr-review) | Carb-ratio review report from CGM and pump exports (Glooko, LibreView, Dexcom Clarity, Nightscout). | glucose | AGPL-3.0 | 4 | 2026-12 |
| [glycoview](https://github.com/glycoview/glycoview) | Nightscout add-on with views aimed at clinicians. | glucose | unknown | 2 | 2026-04 |
| [t1gym](https://github.com/liamzebedee/t1gym) (quiet) | Annotate Nightscout charts and track progress over time. | glucose | unknown | 2 | 2020-12 |
| [nightscout_exporter](https://github.com/dabear/nightscout_exporter) (quiet) | Prometheus exporter for Nightscout metrics. | glucose | unknown | 1 | 2016-11 |
| [Nightscout Reporter](https://nightscout-reporter.zreptil.de) | Web app that builds printable PDF reports (AGP, daily graphs, statistics) from a Nightscout site. | glucose | unknown |  |  |

## Dexcom official API

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [dexcom-js](https://github.com/cerealcoder/dexcom-js) (quiet) | JavaScript client for the official Dexcom API. | Dexcom G6, Dexcom G7 | unknown | 11 | 2022-12 |
| [dexcom_flutter](https://github.com/gcappon/dexcom_flutter) (quiet) | Flutter package for the official Dexcom web APIs. | Dexcom G6, Dexcom G7 | BSD-3-Clause | 5 | 2022-02 |
| [sugarpull](https://github.com/tjhorner/sugarpull) (quiet) | Command-line tool for downloading Dexcom Clarity data. | Dexcom G6, Dexcom G7 | MIT | 5 | 2024-05 |
| [dexcom-openapi-schema](https://github.com/pfun-health/dexcom-openapi-schema) | OpenAPI schema for the official Dexcom Developer API. | Dexcom G6, Dexcom G7 | Apache-2.0 | 4 | 2025-05 |
| [Dexcom.API](https://github.com/madenwala/Dexcom.API) (quiet) | .NET client for the official Dexcom API. | Dexcom G6, Dexcom G7 | unknown | 3 | 2019-05 |
| [dexcom-php-sdk](https://github.com/craymend/dexcom-php-sdk) | PHP wrapper for the official Dexcom API. | Dexcom G6, Dexcom G7 | MIT | 2 | 2026-04 |
| [dexcom-api-sample-node](https://github.com/srayanki-dexcom/dexcom-api-sample-node) | Sample Node.js app showing Dexcom API v3 OAuth and data access. | Dexcom G6, Dexcom G7 | unknown | 1 | 2026-02 |
| [Dexcom Developer API](https://developer.dexcom.com/docs/dexcomv3/endpoint-overview) | Dexcom's official OAuth API (v3) for EGVs, events, calibrations and devices from G6, G7 and ONE; sandbox free, production needs approval. | Dexcom G6, Dexcom G7, Dexcom ONE, Dexcom ONE+ | proprietary, registration |  |  |

## Formats and standards

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [TidepoolApi](https://github.com/tidepool-org/TidepoolApi) | Tidepool APIs described in OpenAPI 3 for validation and client generation. | glucose | BSD-2-Clause | 12 | 2026-11 |
| [cgm](https://github.com/jmandel/cgm) (quiet) | CGM data in FHIR: representation, visualisation and sharing prototypes. | glucose | unknown | 7 | 2024-11 |
| [cgm_format](https://github.com/GlucoseDAO/cgm_format) | Converts popular CGM export formats and datasets into one unified format for ML. | glucose | MIT | 4 | 2026-12 |
| [data-model](https://github.com/tidepool-org/data-model) (quiet) | Documentation of Tidepool's diabetes device data models (CGM, pump, meter events). | glucose | BSD-2-Clause | 3 | 2018-05 |
| [cgm](https://github.com/HL7/cgm) | HL7 FHIR implementation guide for exchanging continuous glucose monitoring data. | glucose | unknown | 2 | 2025-09 |
| [gdef](https://github.com/glucometers-tech/gdef) (archived) | Draft Glucose Data Exchange Format. | glucose | unknown | 1 | 2017-09 |

## Glucose prediction

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [T1DMAI](https://github.com/0xdeadf1sh/T1DMAI) | Model zoo of glucose forecasters trained and tested on one person's own data. | glucose | MIT | 89 | 2026-12 |
| [Deep-Residual-Time-Series-Forecasting](https://github.com/MLD3/Deep-Residual-Time-Series-Forecasting) (quiet) | OhioT1DM 2020 challenge entry with pre-trained weights for glucose forecasting. | glucose | unknown | 10 | 2021-02 |
| [Glucose-ML-Project](https://github.com/Augmented-Health-Lab/Glucose-ML-Project) | Evolving collection of public continuous-glucose datasets for machine learning. | glucose | MIT | 8 | 2026-10 |
| [glucose-forecasting](https://github.com/GlucoseDAO/glucose-forecasting) | Multimodal glucose-forecasting pipeline with standard baselines and cross-cohort evaluation. | glucose | unknown | 4 | 2026-09 |
| [phy-predict](https://github.com/checoisback/phy-predict) (quiet) | Glucose prediction with a physiological glucose-insulin model and a particle filter. | glucose | unknown | 1 | 2023-03 |
| [awesome_diabetes_cgm_csii_datasets](https://github.com/janvv/awesome_diabetes_cgm_csii_datasets) | Review of public T1D datasets with CGM and insulin-pump data. | glucose | MIT | 0 | 2026-04 |

## Diabetes

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [T1DMDROID](https://github.com/0xdeadf1sh/T1DMDROID) | Personal Android app for Type 1 diabetes tracking. | glucose | MIT | 18 | 2026-12 |
| [t1-arc](https://github.com/gregorgregor25/t1-arc) | Local-first Android app combining type 1 diabetes data with Health Connect health data. | Android | MIT | 17 | 2026-12 |
| [ggc](https://github.com/andyrozman/ggc) (quiet) | GNU Gluco Control, a long-running Java diabetes management app. | glucose | GPL-2.0 | 4 | 2024-04 |

## Data donation

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [OpenAPS Data Commons](https://www.openhumans.org/activity/openaps-data-commons) | Data commons on Open Humans where DIY closed-loop users donate Nightscout data for research projects. | glucose | application |  |  |
| [Tidepool Big Data Donation Project](https://www.tidepool.org/bigdata) | Tidepool's opt-in donation of de-identified device data (now also wearable sleep, activity and heart rate) licensed to researchers. | glucose | proprietary, application |  |  |

## Insulin pens

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [nov-open-reader](https://github.com/lcacheux/nov-open-reader) | Android app reading the dose history of NovoPen 6 and Echo Plus insulin pens over NFC. | NovoPen 6, NovoPen Echo Plus | Apache-2.0 | 25 | 2026-02 |
| [DiaTonomy](https://github.com/AidanC54/DiaTonomy) | NovoPen 6 NFC reader that syncs insulin doses to a self-hosted Nightscout. | NovoPen 6 | MIT | 2 | 2026-07 |
