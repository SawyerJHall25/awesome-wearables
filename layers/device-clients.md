# Device clients

Code that talks to a device directly, over Bluetooth, USB or the files it stores.

395 projects in 67 groups. Generated from [`data/projects/device-clients.jsonl`](../data/projects/device-clients.jsonl); to add one, see [CONTRIBUTING](../CONTRIBUTING.md). [Back to the index](../README.md).

[BLE](#ble) · [Polar](#polar) · [WHOOP](#whoop) · [Xiaomi](#xiaomi) · [Garmin](#garmin) · [ANT](#ant) · [Rings](#rings) · [Scales](#scales) · [Gadgetbridge forks](#gadgetbridge-forks) · [Fitness equipment](#fitness-equipment) · [Movesense](#movesense) · [Omron](#omron) · [Oura](#oura) · [Suunto](#suunto) · [Eight Sleep](#eight-sleep) · [Google](#google) · [Other devices](#other-devices) · [Samsung](#samsung) · [Zepp](#zepp) · [Concept2](#concept2) · [Wellue](#wellue) · [EEG](#eeg) · [Apple Watch](#apple-watch) · [Contec](#contec) · [Empatica](#empatica) · [RingConn](#ringconn) · [Withings](#withings) · [EMG](#emg) · [Huawei](#huawei) · [Reverse engineering](#reverse-engineering) · [SDK](#sdk) · [Wahoo](#wahoo) · [Wellue / Viatom](#wellue--viatom) · [Android](#android) · [Bangle.js](#banglejs) · [Beurer](#beurer) · [Bike computers](#bike-computers) · [Biopotential](#biopotential) · [Biosignal boards](#biosignal-boards) · [Biosignals](#biosignals) · [Biostrap](#biostrap) · [Casio](#casio) · [Clone watches](#clone-watches) · [COROS](#coros) · [DIY sensors](#diy-sensors) · [FitPro](#fitpro) · [Fossil](#fossil) · [Gadgetbridge consumers](#gadgetbridge-consumers) · [IMU](#imu) · [Kardia](#kardia) · [Masimo](#masimo) · [Medisana](#medisana) · [Meta glasses](#meta-glasses) · [Microlife](#microlife) · [Moyoung / Da Fit](#moyoung--da-fit) · [Multi-vendor](#multi-vendor) · [Peloton](#peloton) · [PineTime](#pinetime) · [Pulse oximeter](#pulse-oximeter) · [Qardio](#qardio) · [Research sensors](#research-sensors) · [ROS](#ros) · [Samsung Galaxy Buds](#samsung-galaxy-buds) · [Shimmer](#shimmer) · [Sleep as Android](#sleep-as-android) · [Sport trackers](#sport-trackers) · [Ultrahuman](#ultrahuman)

## BLE

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [qdomyos-zwift](https://github.com/cagnulein/qdomyos-zwift) | Bridge app that reads many treadmills and bikes and rebroadcasts them as standard Bluetooth fitness devices. | FTMS treadmills, Peloton Bike, Echelon bikes | GPL-3.0 | 942 | 2026-12 |
| [gymnasticon](https://github.com/ptx2/gymnasticon) (quiet) | Makes proprietary exercise bikes appear as standard Bluetooth and ANT+ power and cadence sensors. | Peloton Bike, Flywheel bike | MIT | 329 | 2022-09 |
| [HeartRateMonitor](https://github.com/XiaochangXu/HeartRateMonitor) | Android and Windows heart-rate monitor app for standard Bluetooth sensors. | Standard BLE HR straps, BLE heart-rate bands | MIT | 230 | 2026-12 |
| [blood-pressure-monitor-fl](https://github.com/derdilla/blood-pressure-monitor-fl) | Blood-pressure diary app that can read standard Bluetooth blood-pressure cuffs and export data. | Omron cuffs, Standard BLE BP cuffs | GPL-3.0 | 160 | 2026-12 |
| [BLEHeartRateLogger](https://github.com/fg1/BLEHeartRateLogger) (quiet) | Python logger for any standard Bluetooth heart-rate monitor, including RR intervals. | Standard BLE HR straps, Polar H10 | unknown | 144 | 2024-04 |
| [HeartRate](https://github.com/jlennox/HeartRate) | Windows app that reads any Bluetooth heart-rate monitor and logs it. | Standard BLE HR straps | MIT | 131 | 2026-09 |
| [pacemaker](https://github.com/sellmair/pacemaker) | App monitoring a group's heart rates over Bluetooth. | BLE heart-rate bands | unknown | 130 | 2026-10 |
| [HeartBeatCat](https://github.com/HoshinoSuzumi/HeartBeatCat) | Collector and desktop widget for Bluetooth heart-rate broadcasts. | BLE heart-rate bands | unknown | 128 | 2026-10 |
| [iron-heart](https://github.com/nullstalgia/iron-heart) | Rust bridge from any Bluetooth heart-rate monitor to OSC, OBS and log files. | Standard BLE HR straps, BLE heart-rate bands | MIT | 91 | 2026-12 |
| [hassio-ftms](https://github.com/dudanov/hassio-ftms) | Home Assistant component for Bluetooth fitness machines (FTMS). | FTMS treadmills, FTMS bikes | Apache-2.0 | 78 | 2025-03 |
| [BLExplorer](https://github.com/ligi/BLExplorer) (quiet) | Android Bluetooth LE explorer, useful for checking the heart rate service a band exposes. | heart-rate | GPL-3.0 | 63 | 2020-12 |
| [ttblue](https://github.com/dlenski/ttblue) (quiet) | Bluetooth LE app for TomTom GPS watches, supporting several sport modes. | TomTom | GPL-3.0 | 62 | 2023-11 |
| [sensor-pilot](https://github.com/kasparsd/sensor-pilot) (quiet) | Progressive web app that connects to standard Bluetooth fitness sensors via Web Bluetooth. | Standard BLE HR straps, Bluetooth power meters | unknown | 58 | 2023-01 |
| [Oximeters-BLE-Hack-ESP32](https://github.com/SensorsIot/Oximeters-BLE-Hack-ESP32) (quiet) | ESP32 code that reads cheap Bluetooth pulse oximeters. | Cheap BLE oximeters | unknown | 40 | 2020-06 |
| [python-pyftms](https://github.com/dudanov/python-pyftms) | Async Python client for the Bluetooth Fitness Machine Service (treadmills, bikes, rowers). | FTMS treadmills, FTMS bikes, FTMS rowers | Apache-2.0 | 39 | 2026-06 |
| [ESPHome-Heart-Rate-Display](https://github.com/koenvervloesem/ESPHome-Heart-Rate-Display) (quiet) | ESPHome configuration that reads a standard Bluetooth heart-rate sensor on an ESP32. | Standard BLE HR straps | MIT | 38 | 2023-10 |
| [hrm](https://github.com/arii/hrm) | Real-time dashboard streaming live heart rate from Bluetooth monitors. | Standard BLE HR straps | unknown | 35 | 2026-12 |
| [ble-heart-rate-demo](https://github.com/yossi-eynav/ble-heart-rate-demo) (quiet) | Web Bluetooth demo that reads heart rate from BLE monitors in the browser. | heart-rate | unknown | 31 | 2018-03 |
| [HeartRateLE](https://github.com/kirk-quinbar/HeartRateLE) (quiet) | C#/WPF sample calling WinRT APIs to read Bluetooth LE heart-rate devices. | heart-rate | MIT | 27 | 2023-05 |
| [connected-bike](https://github.com/ericsakmar/connected-bike) (quiet) | Bluetooth LE connected-bike app that charts ride data and sends it to Google Fit. |  | unknown | 21 | 2024-01 |
| [M5Core2-Heart-Rate-Display](https://github.com/koenvervloesem/M5Core2-Heart-Rate-Display) (quiet) | Shows heart rate from a Bluetooth LE heart-rate sensor on an M5Stack Core2 display. | M5Stack Core2 | MIT | 15 | 2022-06 |
| [HealthKit-Demo](https://github.com/appcoda/HealthKit-Demo) (quiet) | Demo app combining HealthKit with data from Core Bluetooth devices. |  | unknown | 14 | 2018-04 |
| [HeartMonitor Swift sample](https://github.com/gazolla/HeartMonitor) (quiet) | Swift Core Bluetooth sample that reads heart rate from a BLE monitor. | heart-rate | unknown | 13 | 2017-03 |
| [SensWear Python SDK](https://github.com/Sens-Wear/python-sdk) | Python SDK for connecting to SensWear wearable hardware over Bluetooth Low Energy. | SensWear | MIT | 11 | 2026-09 |
| [bluetoothle-heartrate](https://github.com/chbrown/BluetoothLE-HeartRate) (quiet) | Listens for heart rate data from a Bluetooth Low Energy heart rate sensor. | heart-rate | MIT | 10 | 2018-02 |
| [HeartRater](https://github.com/sun-angel2/HeartRater) | Windows app that shows live heart rate from a standard BLE watch in an overlay and a web page. | iQOO Watch GT | MIT | 9 | 2026-12 |
| [fitness-tracker](https://github.com/luigi311/fitness-tracker) | Mobile Linux app that streams real-time data from Bluetooth LE sensors, records sessions and charts workout history. |  | GPL-3.0 | 8 | 2026-12 |
| [HRAM](https://github.com/AnatoliiChub/HRAM) | Kotlin Multiplatform app that tracks heart-rate activity from Bluetooth LE heart-rate monitors on Android and iOS. | heart-rate | MIT | 8 | 2026-11 |
| [SpO2-BLE-for-iOS](https://github.com/zh2x/SpO2-BLE-for-iOS) (quiet) | iOS sample app that reads SpO2 from a Berry Medical oximeter over Bluetooth Low Energy. | Berry Medical oximeter | unknown | 8 | 2018-11 |
| [Adafruit_CircuitPython_BLE_BerryMed_Pulse_Oximeter](https://github.com/adafruit/Adafruit_CircuitPython_BLE_BerryMed_Pulse_Oximeter) | CircuitPython library for BerryMed Bluetooth pulse oximeters, including the pleth waveform. | Berry oximeters | MIT | 7 | 2026-04 |
| [geniemax](https://github.com/satayutata/geniemax) | iOS app that reads a heart-rate strap and computes recovery, sleep and strain on the device. | heart-rate, sleep | unknown | 7 | 2026-06 |
| [pulse-overlay](https://github.com/religa/pulse-overlay) | Chrome extension that shows live heart rate from a BLE monitor on any web page. | heart-rate | MIT | 7 | 2026-01 |
| [Web-BLE-Heart-Rate-Zone-Monitor](https://github.com/Aries0d0f/Web-BLE-Heart-Rate-Zone-Monitor) | Browser app that connects a Bluetooth LE heart-rate monitor and shows heart-rate zones. | heart-rate | unknown | 7 | 2026-12 |
| [ble-osc-heartrate](https://github.com/TangNPC/ble-osc-heartrate) (quiet) | Python project reading heart rate from BLE sensors and sending it to VRChat over OSC. | heart-rate | MIT | 6 | 2024-11 |
| [capacitor-heart-rate-monitor-app](https://github.com/capawesome-team/capacitor-heart-rate-monitor-app) | Capacitor app that reads a Bluetooth LE heart-rate monitor on Android and iOS. | heart-rate | unknown | 6 | 2026-10 |
| [Health_Tracker](https://github.com/Youssef-Remah/Health_Tracker) (quiet) | Flutter app connecting to smartwatches and fitness trackers over BLE to show real-time health data. |  | unknown | 6 | 2024-07 |
| [heartrate-graph](https://github.com/henkelmax/heartrate-graph) (quiet) | Browser app that charts live heart rate from Bluetooth heart-rate straps and monitors. | heart-rate | unknown | 6 | 2021-11 |
| [hr-bridge](https://github.com/HuskerMinion/hr-bridge) | ESP32 BLE bridge that relays Pixel Watch heart rate to gym equipment that will not pair with it directly. | Google Pixel Watch, Horizon 7.0 AT treadmill | MIT | 6 | 2026-09 |
| [PedalHUD](https://github.com/davidmokos/PedalHUD) | macOS virtual-camera overlay that shows live cycling power and heart rate from Bluetooth sensors. | heart-rate | MIT | 6 | 2026-04 |
| [WearTray](https://github.com/dragonknightk/WearTray) | Windows taskbar display of live heart rate read over Bluetooth LE from a wearable band. | Xiaomi Amazfit | MIT | 6 | 2026-11 |
| [flutter_veepoo_sdk_plus](https://github.com/geekswamp/flutter_veepoo_sdk_plus) | Flutter plugin that wraps the Veepoo smartwatch SDK so Flutter apps can read data from Veepoo watches. | Veepoo smartwatch | Apache-2.0 | 5 | 2025-02 |
| [heartrate-sensor](https://github.com/SamJUK/heartrate-sensor) | Android receiver for BLE heart-rate broadcasts, used with Garmin watches. | Garmin | MIT | 5 | 2026-07 |
| [react-native-cycling-sensors](https://github.com/RespectableThieves/react-native-cycling-sensors) (quiet) | React Native package reading BLE cycling sensors, including heart-rate and power meters. | heart-rate | MIT | 5 | 2023-04 |
| [BeatsBar](https://github.com/mahdi-salmanzade/BeatsBar) | macOS menu-bar app that shows Powerbeats Pro 2 battery and on-demand heart rate, with protocol reverse-engineering notes. | Powerbeats Pro 2 | MIT | 3 | 2026-05 |
| [coospohrm](https://github.com/oditynet/coospohrm) | Reads a Coospo H9Z chest heart-rate strap. | Coospo H9Z | GPL-3.0 | 3 | 2026-07 |
| [tupuedes](https://github.com/verasativa/tupuedes) | Android app for heart-rate training from a BLE strap and on-device rep counting, with no cloud. | heart-rate | GPL-3.0 | 3 | 2026-08 |
| [web-ble-activity-monitor](https://github.com/JonasPrimbs/web-ble-activity-monitor) | Browser app that shows ECG and movement readings from Bluetooth LE sensors. | ecg, accelerometer | GPL-3.0 | 3 | 2026-02 |
| [Adafruit_CircuitPython_BLE_Heart_Rate](https://github.com/adafruit/Adafruit_CircuitPython_BLE_Heart_Rate) | CircuitPython library that reads the standard Bluetooth Heart Rate Service on microcontrollers. | Standard BLE HR straps | MIT | 2 | 2026-04 |
| [heartdock](https://github.com/HHS3188/heartdock) | Desktop heart-rate overlay for Windows that reads Mi Band broadcasts over Bluetooth. | Xiaomi Mi Band | AGPL-3.0 | 2 | 2026-05 |
| [blehr](https://crates.io/crates/blehr) | Rust library that reads heart rate from Bluetooth Low Energy heart-rate straps. | heart-rate | unknown |  |  |
| [gl-bluetooth](https://git.sr.ht/~hdasch/gl-bluetooth) | Emacs package that connects to Bluetooth devices, including a BLE heart rate monitor shown in the mode line. | BLE heart rate straps | unknown |  |  |
| [Heart Rate Monitor](https://f-droid.org/packages/com.github.heartratemonitor_compose) | Android app showing live heart rate from Bluetooth LE heart-rate monitors, with history and alerts. | heart-rate | MIT |  |  |
| [Hrm](https://f-droid.org/packages/st.wow.git.hrm) | Android Bluetooth LE heart-rate monitor app with a workout stopwatch that reconnects to the last-used strap. | heart-rate | MIT |  |  |
| [hrm (BLE heart rate GUI)](https://gitlab.com/beevabeeva/hrm) | Small desktop GUI for a Bluetooth LE heart rate monitor. | BLE heart rate straps | unknown |  |  |
| [hrm_logger](https://gitlab.com/draekko-rand/hrm_logger) | Android logger for Bluetooth heart rate monitors that also records RR intervals when the strap sends them. | BLE heart rate straps | unknown |  |  |
| [iron-heart](https://crates.io/crates/iron-heart) | Bridge that reads a Bluetooth heart-rate monitor and forwards it to VRChat, OBS and data logs. | heart-rate | Apache-2.0 OR MIT |  |  |
| [Pulsar](https://f-droid.org/packages/ds.pulsar) | Android pulse-meter app that shows live heart rate from a Bluetooth heart-rate strap, with a picture-in-picture view. | heart-rate | GPL-3.0 |  |  |
| [Pulsar](https://gitlab.com/44100Hz/Pulsar) | Simple Android app that shows heart rate from a Bluetooth LE heart rate monitor. | BLE heart rate straps | unknown |  |  |
| [ruNNNpe bridge](https://f-droid.org/packages/com.zappbrannigan34.runnnpebridge) | Connects an NPE RUNN treadmill and a Bluetooth heart-rate sensor, and writes detected workouts to Health Connect. | NPE RUNN | Apache-2.0 |  |  |
| [VitalWatch liquid-metal paper software](https://zenodo.org/doi/10.5281/zenodo.24420696) | Android and Qt software receiving ECG and other readings from a liquid-metal paper wearable sensor. | ecg | GPL-3.0 |  |  |
| [ZephyrLogger](https://f-droid.org/packages/org.mcxa.zephyrlogger) | Logs heart rate from a Zephyr HxM chest strap straight to a text file for later analysis. | Zephyr HxM | Apache-2.0 |  |  |

## Polar

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [polar-ble-sdk](https://github.com/polarofficial/polar-ble-sdk) | Polar's official Android and iOS SDK for streaming heart rate, RR intervals, raw ECG, PPG, accelerometer and gyroscope from Polar sensors and watches. | Polar H10, Polar H9, Polar Verity Sense, Polar OH1, Polar 360, Polar Loop and 3 more | unknown | 780 | 2026-12 |
| [cmaion/polar](https://github.com/cmaion/polar) | Ruby command-line tools that pull files from Polar watches over USB and decode training, daily activity, RR, sleep and Nightly Recharge data. | Polar M200, Polar M430, Polar V800, Polar Loop 2, Polar Ignite, Polar Vantage M and 3 more | unknown | 107 | 2026-11 |
| [bleakheart](https://github.com/fsmeraldi/bleakheart) | Async Python Bluetooth heart-monitor library that also pulls raw ECG and accelerometer from Polar sensors. | Polar H10, Polar Verity Sense, Polar OH1 | MPL-2.0 | 79 | 2025-10 |
| [v800_downloader](https://github.com/profanum429/v800_downloader) (quiet) | Downloads data files from a Polar V800 GPS watch over USB without Polar FlowSync. | Polar V800 | GPL-3.0 | 55 | 2022-09 |
| [PolarRecorder](https://github.com/boelensman1/PolarRecorder) | Android app that records raw streams from Polar straps, optical sensors and watches to JSON Lines files or an MQTT broker. | Polar H10, Polar Verity Sense, Polar OH1 | MIT | 49 | 2026-10 |
| [ecg-recorder-ios](https://github.com/poml88/ecg-recorder-ios) | Project page for an iOS ECG recorder app for the Polar H10. | Polar H10 | unknown | 44 | 2026-11 |
| [polar-python](https://github.com/zHElEARN/polar-python) | Python library that connects to Polar devices over Bluetooth Low Energy using Bleak. | Polar | MIT | 42 | 2026-04 |
| [PolarBand2lsl](https://github.com/markspan/PolarBand2lsl) (quiet) | Sends Polar H10 data to Lab Streaming Layer. | Polar H10 | GPL-3.0 | 39 | 2023-11 |
| [polar-h10-ecg-viewer](https://github.com/RGreinacher/polar-h10-ecg-viewer) | Real-time ECG viewer and recorder for the Polar H10. | Polar H10 | MIT | 27 | 2026-07 |
| [polarpy](https://github.com/wideopensource/polarpy) (quiet) | Python tools that read and fuse live PPG from a Polar OH1 and ECG from an H10. | Polar OH1, Polar H10 | unknown | 22 | 2023-03 |
| [open-polar-h10-ecg-logger](https://github.com/lrq3000/open-polar-h10-ecg-logger) (quiet) | Open Android logger for the Polar H10's ECG and accelerometer. | Polar H10 | GPL-3.0 | 20 | 2020-12 |
| [Fall-Detection-App](https://github.com/hwixley/Fall-Detection-App) (quiet) | iOS app that streams accelerometer and ECG from a Polar H10 into a fall-detection model. | Polar H10 | unknown | 18 | 2024-06 |
| [KE.Net-ECG](https://github.com/KennethEvans/KE.Net-ECG) (quiet) | Android app that records ECG from a Polar H10. | Polar H10 | MIT | 18 | 2023-05 |
| [polar-rcx5-datalink](https://github.com/purpledot/polar-rcx5-datalink) (quiet) | Command-line exporter for Polar RCX5 training sessions over the DataLink USB stick. | Polar RCX5 | Unlicense | 18 | 2019-08 |
| [heart-alert-android](https://github.com/nikashitsa/heart-alert-android) | Android app that sounds an alert when heart rate goes above or below set limits. | Polar | MIT | 16 | 2026-11 |
| [arctic](https://github.com/Roughsketch/arctic) (quiet) | Rust library for Polar Bluetooth heart-rate monitors including ECG and accelerometer streams. | Polar H10 | MIT | 15 | 2023-04 |
| [PolarStrapBLE](https://github.com/Lawreros/PolarStrapBLE) (quiet) | C# program that connects to a Polar H10 over Bluetooth. | Polar H10 | unknown | 14 | 2019-06 |
| [OpenHolter](https://github.com/JoonasFI/OpenHolter) | Open ECG recorder for the Polar H10 with beat analysis, posture and PDF reports. | Polar H10 | AGPL-3.0 | 13 | 2026-12 |
| [polarmon](https://github.com/alkatrazstudio/polarmon) | Flutter app showing heart rate and ECG from a Polar H10. | Polar H10 | MPL-2.0 | 13 | 2026-02 |
| [Polar-Flowlink-linux](https://github.com/samop/Polar-Flowlink-linux) (quiet) | Linux interface for the Polar FT60 and FT80 heart-rate monitors' FlowLink. | Polar FT60, Polar FT80 | GPL-3.0 | 12 | 2012-06 |
| [Polar-Recorder-and-LSL-Restream](https://github.com/TomH1004/Polar-Recorder-and-LSL-Restream) | Records Polar sensors and restreams them to Lab Streaming Layer. | Polar H10, Polar Verity Sense | unknown | 8 | 2025-05 |
| [pure-blue-heart](https://github.com/benwrk/pure-blue-heart) | Plain HTML5 Web Bluetooth ECG and HRV monitor for the Polar H10. | Polar H10 | Apache-2.0 | 7 | 2026-03 |
| [PolarH10](https://github.com/MesmerPrism/PolarH10) | Windows tool for the Polar H10 without the Polar SDK, showing live HR, ECG and accelerometer. | Polar H10 | MIT | 6 | 2026-03 |
| [polar-arctic](https://github.com/BeaconBrigade/polar-arctic) (quiet) | Cross-platform app that logs heart rate, RR intervals, ECG and accelerometer from Polar sensors. | Polar H10 | Apache-2.0 | 4 | 2023-07 |
| [polar_hrm](https://github.com/purpl3F0x/polar_hrm) (quiet) | Python implementation of the Polar heart-rate sensor SDK protocol. | Polar H10, Polar OH1 | MIT | 3 | 2022-06 |
| [ros_polar_h10](https://github.com/wonsu0513/ros_polar_h10) (quiet) | ROS package reading Polar H10 ECG. | Polar H10 | unknown | 3 | 2020-01 |
| [polar-ble-tools](https://github.com/zyf0717/polar-ble-tools) | Python Bluetooth tools for Polar Loop Gen 2 and Verity Sense, including offline PMD recording. | Polar Loop, Polar Verity Sense | Apache-2.0 | 2 | 2026-09 |
| [Polar-Python-SDK](https://github.com/PhelaPoscam/Polar-Python-SDK) | Python SDK for real-time Polar signal monitoring and plotting. | Polar H10, Polar Verity Sense | MIT | 2 | 2026-11 |
| [polar_h10](https://github.com/ROSETEA-lab/polar_h10) | ROS 2 device driver for the Polar H10. | Polar H10 | unknown | 2 | 2026-03 |
| [polar-h10-web](https://github.com/fstanis/polar-h10-web) | Browser Web Bluetooth reader for Polar H10 ECG. | Polar H10 | unknown | 1 | 2026-07 |
| [CoreVitals](https://github.com/swiftraccoon/CoreVitals) | iOS app for the Polar H10 and greenTEG CORE sensor that keeps raw beat-to-beat series in Apple Health. | Polar H10, greenTEG CORE | MIT | 0 | 2026-07 |
| [OpenECG](https://github.com/TennousuAthena/OpenECG) | iOS ECG lab for the Polar H10: records ECG and RR intervals, exports EDF and PDF, and saves beat-to-beat series to Apple Health. | Polar H10 | MIT | 0 | 2026-11 |
| [arctic](https://crates.io/crates/arctic) | Rust library for connecting to Bluetooth Polar heart-rate monitors. | Polar | MIT |  |  |
| [lib-polar-h10](https://crates.io/crates/lib-polar-h10) | Library that reads heart rate from a Polar H10 chest strap. | Polar H10 | MIT |  |  |
| [polar-arctic](https://crates.io/crates/polar-arctic) | App that displays and stores heart-rate data from a Polar H10 strap. | Polar H10 | Apache-2.0 |  |  |

## WHOOP

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [goose](https://github.com/b-nnett/goose) (archived) | Swift proof of concept that read a WHOOP strap over Bluetooth; archived but widely forked as the base of later clients. | WHOOP 4.0, WHOOP 5.0 | unknown | 2.7k | 2026-06 |
| [noop](https://github.com/ryanbr/noop) | Offline WHOOP companion app that pairs the strap over Bluetooth and keeps all data on the phone; the most active continuation of NOOP. | WHOOP 4.0, WHOOP 5.0, WHOOP MG | unknown | 2.5k | 2026-10 |
| [edge](https://github.com/OpenStrap/edge) | Flutter app that drains a WHOOP strap over Bluetooth into local storage and computes workouts, sleep, recovery and strain without a subscription. | WHOOP 4.0, WHOOP 5.0, WHOOP MG | AGPL-3.0 | 1k | 2026-12 |
| [noop](https://github.com/muftiarfan/noop) | Original NOOP source: offline WHOOP strap companion over Bluetooth with no account or cloud. | WHOOP 4.0, WHOOP 5.0, WHOOP MG, WHOOP | unknown | 329 | 2026-06 |
| [wearable (WHOOP protocol findings)](https://github.com/johnmiddleton12/wearable) | Reverse-engineering notes and code for a WHOOP strap: accelerometer and gyroscope decoded, optical data located but not mapped to LEDs. | WHOOP | unknown | 329 | 2026-05 |
| [atria](https://github.com/adidshaft/atria) | Local-first iOS companion for WHOOP straps with live heart rate and on-device sleep and recovery estimates. | WHOOP 4.0, WHOOP 5.0, WHOOP | MIT | 160 | 2026-10 |
| [goose](https://github.com/tigercraft4/goose) (archived) | Self-hosted WHOOP platform with a Rust core and iOS/Android apps that capture strap data over Bluetooth with no external services. | WHOOP 5.0, WHOOP MG | unknown | 112 | 2026-07 |
| [noop](https://github.com/ParthJadhav/noop) | Mirror of the recovered NOOP source and releases, a local WHOOP client. | WHOOP | unknown | 110 | 2026-07 |
| [protocol](https://github.com/OpenStrap/protocol) | Dependency-free Dart decoder that turns raw WHOOP 4.0/5/MG, Oura and generic heart-rate strap packets into named records. | WHOOP 4.0, WHOOP 5.0, WHOOP MG, Oura Gen 3, Oura Ring 4, Oura ring and 2 more | AGPL-3.0 | 26 | 2026-12 |
| [noop](https://github.com/app-noop/noop) | Offline WHOOP companion that pairs over Bluetooth and keeps data on the phone. | WHOOP | MIT | 18 | 2026-08 |
| [whoop-reader](https://github.com/christianmeurer/whoop-reader) | Python Bluetooth reader for the WHOOP 4.0 band that pulls heart rate and stored history to the computer. | WHOOP 4.0 | MIT | 18 | 2026-04 |
| [openvitals-public](https://github.com/tohmsc/openvitals-public) | Python toolkit pairing a reverse-engineered WHOOP 4.0 Bluetooth reader with official-API sync into a local SQLite store. | WHOOP 4.0 | unknown | 17 | 2026-11 |
| [whoop-vault](https://github.com/Sophonbot0/whoop-vault) | Local-only Python extraction from a WHOOP 5.0 over Bluetooth with no phone or cloud, including live heart rate and skin temperature. | WHOOP 5.0 | MIT | 11 | 2026-05 |
| [Whoop4.0BatteryReset](https://github.com/nekkid-yoga/Whoop4.0BatteryReset) (quiet) | Small app that resets the battery of a WHOOP 4.0 strap when it stops working. | WHOOP 4.0 | unknown | 8 | 2021-11 |
| [sand-app](https://github.com/rohit0709/sand-app) | iPhone app that reads a WHOOP strap over Bluetooth and computes sleep and HRV on the phone. | WHOOP | AGPL-3.0 | 6 | 2026-11 |
| [wearable5.0](https://github.com/LeonardSEO/wearable5.0) | Protocol library for the WHOOP 5.0 / MG band: message schema plus tested Python and Swift decoders. | WHOOP 5.0, WHOOP MG | MIT | 6 | 2026-12 |
| [OpenHoop](https://github.com/DarioDML/OpenHoop) | Phone app that reads a WHOOP 5.0 / MG band directly and works out sleep, HRV, readiness and load on the device. | WHOOP 5.0, WHOOP MG | unknown | 5 | 2026-12 |
| [whoop-rs](https://github.com/tanarchytan/whoop-rs) | From-scratch Rust WHOOP Bluetooth client for 4.0 and 5.0/MG with a sans-IO codec, generic BLE core and CLI. | WHOOP 4.0, WHOOP 5.0, WHOOP MG | unknown | 5 | 2026-10 |
| [noop-android](https://github.com/thenobody0817/noop-android) | Android port of the NOOP offline WHOOP companion. | WHOOP | unknown | 4 | 2026-10 |
| [openWhoop](https://github.com/Vibeset-Technology-Incorporated/openWhoop) | Open tools for reading health data from existing WHOOP bands, including reverse-engineered access. | WHOOP | unknown | 4 | 2026-06 |
| [whoop4-ble](https://github.com/andyguzmaneth/whoop4-ble) | Direct Python Bluetooth access to a WHOOP 4.0 strap to pull heart rate, R-R intervals and accelerometer data and fix its clock. | WHOOP 4.0 | MIT | 4 | 2026-05 |
| [whoop-rs](https://github.com/eugenehp/whoop-rs) | Rust library, CLI and terminal UI for WHOOP 4.0 and 5.0/MG straps over Bluetooth, also usable through Web Bluetooth. | WHOOP 4.0, WHOOP 5.0, WHOOP MG | Apache-2.0 | 3 | 2026-10 |
| [gowhoop](https://github.com/cs-balazs/gowhoop) | Go reverse-engineering project for the WHOOP 4.0 Bluetooth protocol. | WHOOP 4.0 | unknown | 2 | 2026-03 |
| [offbeat](https://github.com/kayne-lee/offbeat) | Uses a WHOOP 5.0 / MG strap from a Mac over Bluetooth with no account, subscription or cloud. | WHOOP 5.0, WHOOP MG | MIT | 2 | 2026-12 |
| [openwhoop](https://github.com/scandolo/openwhoop) | TypeScript WHOOP 4.0 client with the Bluetooth protocol, health algorithms and a CLI. | WHOOP 4.0 | unknown | 2 | 2026-11 |
| [whoop-ble](https://github.com/mihirsavadi/whoop-ble) | Python experiments talking to a WHOOP 5.0 band over its Bluetooth interface. | WHOOP 5.0 | unknown | 1 | 2026-11 |
| [whoop-ble-swift](https://github.com/Asherlc/whoop-ble-swift) | Swift package for the reverse-engineered WHOOP strap Bluetooth protocol. | WHOOP 4.0, WHOOP 5.0 | MIT | 1 | 2026-12 |
| [whoop-ble-swift](https://github.com/Fabi-SPL/whoop-ble-swift) | Swift package for the WHOOP 4.0 Bluetooth protocol: framing, checksums, commands and sensor decoders. | WHOOP 4.0 | Apache-2.0 | 1 | 2026-12 |
| [schwoop](https://github.com/Marcozaa/schwoop) | Python client and live web dashboard for a WHOOP 4.0 over Bluetooth, built on a reverse-engineered protocol. | WHOOP 4.0 | unknown | 0 | 2026-11 |
| [whoop-local](https://github.com/shlok1806/whoop-local) | Local-first Python client that reads a WHOOP 5.0 band directly over Bluetooth LE without a phone or cloud. | WHOOP 5.0 | unknown | 0 | 2026-07 |
| [whoop-mg-client](https://github.com/ribhupanwar/whoop-mg-client) | Clean-room Swift Bluetooth client for WHOOP 5.0/MG that reads raw biometrics from your own strap. | WHOOP 5.0, WHOOP MG | unknown | 0 | 2026-12 |
| [whoop5-protocol](https://github.com/Rudra5417/whoop5-protocol) | Swift implementation of the WHOOP 5.0 / MG Bluetooth frame envelope and checksums. | WHOOP 5.0, WHOOP MG | MIT | 0 | 2026-10 |
| [whoopi-dashboard](https://github.com/theminhnguyen/whoopi-dashboard) | Browser dashboard that reads a WHOOP 4.0 over Web Bluetooth: heart rate, R-R intervals and battery. | WHOOP 4.0 | unknown | 0 | 2026-06 |
| [poop](https://crates.io/crates/poop) | Rust client that talks to WHOOP 4.0 and 5.0/MG straps over Bluetooth Low Energy in the browser. | WHOOP 4.0, WHOOP 5.0, WHOOP MG | Apache-2.0 |  |  |

## Xiaomi

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [miband-sdk-android](https://github.com/pangliang/miband-sdk-android) (quiet) | Early Android SDK for the Xiaomi Mi Band 1. | Xiaomi Mi Band 1 | MIT | 590 | 2016-09 |
| [MiBand2](https://github.com/creotiv/MiBand2) (quiet) | Python library for the Xiaomi Mi Band 2, including realtime heart rate and raw accelerometer. | Xiaomi Mi Band 2 | CC0-1.0 | 549 | 2022-02 |
| [xiaomi_mi_scale](https://github.com/lolouk44/xiaomi_mi_scale) (quiet) | Reads Xiaomi Mi Scale and Mi Body Composition Scale over Bluetooth and publishes to MQTT for Home Assistant. | Xiaomi Mi Scale, Xiaomi Mi Body Composition Scale 2 | MIT | 376 | 2024-05 |
| [miband-js](https://github.com/vshymanskyy/miband-js) (quiet) | Mi Band 2 library for Node.js and Web Bluetooth. | Xiaomi Mi Band 2 | GPL-3.0 | 350 | 2022-03 |
| [miband-android](https://github.com/dkhmelenko/miband-android) (quiet) | Unofficial Android SDK for the Xiaomi Mi Band. | Xiaomi Mi Band 1, Xiaomi Mi Band 2 | Apache-2.0 | 268 | 2021-08 |
| [miband-heart-rate](https://github.com/Tnze/miband-heart-rate) | Reads the Mi Band's broadcast workout heart rate for an OBS overlay. | Xiaomi Smart Band 7, Xiaomi Smart Band 8, Xiaomi Mi Band 6 | MIT | 146 | 2025-08 |
| [example-android-mi-band-2](https://github.com/aashari/example-android-mi-band-2) (quiet) | Android example talking to a Xiaomi Mi Band 2 over Bluetooth. | Xiaomi Mi Band 2 | MIT | 110 | 2019-01 |
| [vrc-osc-miband-hrm](https://github.com/vard88508/vrc-osc-miband-hrm) (quiet) | Mi Band and Amazfit heart-rate bridge to VRChat OSC. | Xiaomi Mi Band | MIT | 107 | 2024-06 |
| [miband-5-heart-rate-monitor](https://github.com/LeMageDuRage/miband-5-heart-rate-monitor) (quiet) | Web Bluetooth heart-rate monitor page for Mi Band 4 and 5. | Xiaomi Mi Band 4, Xiaomi Mi Band 5 | unknown | 96 | 2021-02 |
| [HeartRateHook](https://github.com/xihan123/HeartRateHook) | Hook that monitors and updates heart-rate data from Xiaomi bands. | Xiaomi Mi Band | GPL-3.0 | 71 | 2026-12 |
| [miband-heartrate](https://github.com/Eryux/miband-heartrate) (archived) | Windows app that enables and monitors heart rate from Mi Band 2, 3 or 4. | Xiaomi Mi Band 2, Xiaomi Mi Band 3, Xiaomi Mi Band 4 | MIT | 69 | 2022-06 |
| [miscale-dashboard](https://github.com/BrOrlandi/miscale-dashboard) | Self-hosted live dashboard for the Xiaomi Mi Body Composition Scale 2 over Bluetooth. | Xiaomi Mi Body Composition Scale 2 | MIT | 64 | 2026-10 |
| [web-bluetooth-mi-scale](https://github.com/limhenry/web-bluetooth-mi-scale) (quiet) | Web app that reads a Xiaomi Mi Scale through the Web Bluetooth scanning API. | Xiaomi Mi Scale | unknown | 49 | 2023-01 |
| [pymb1a](https://github.com/freezed-or-frozen/pymb1a) (quiet) | Python class that talks to a Xiaomi Mi Band 1A over Bluetooth LE. | Mi Band 1A | GPL-3.0 | 27 | 2019-05 |
| [miband-HR-python](https://github.com/danielsousaoliveira/miband-HR-python) (quiet) | Python heart-rate monitor for Mi Band 6 and 7 over Bluetooth. | Xiaomi Mi Band 6, Xiaomi Smart Band 7 | MIT | 17 | 2023-09 |
| [miband-heart-rate-web](https://github.com/JiChao99/miband-heart-rate-web) | Web page that reads heart rate from a Xiaomi Mi Band over Bluetooth. | Xiaomi Mi Band | unknown | 12 | 2025-11 |
| [affective-music](https://github.com/nelioyann/affective-music) | Android web app that turns Mi Band heart-rate readings into music tracks, paired over Web Bluetooth. | Xiaomi Mi Band | MIT | 9 | 2026-02 |
| [ble-heart-broadcast-monitor](https://github.com/PrintNow/ble-heart-broadcast-monitor) | Web Bluetooth app that receives and charts heart-rate broadcasts from a Mi Band. | Xiaomi Mi Band | unknown | 8 | 2026-02 |
| [Kodo](https://github.com/kidneyweakx/Kodo) | Local-first React Native companion for the Xiaomi Smart Band 9 Active, ported from Gadgetbridge. | Xiaomi Smart Band 9 Active | AGPL-3.0 | 6 | 2026-09 |
| [miband-HR-c](https://github.com/danielsousaoliveira/miband-HR-c) (quiet) | C program that reads heart rate from a Mi Band 6 or 7. | Mi Band 6, Mi Band 7 | MIT | 5 | 2023-04 |
| [redmi-watch-live](https://github.com/vvlasov-dev/redmi-watch-live) | Python port of Gadgetbridge's Xiaomi SPP protocol for Windows with a live dashboard and sleep tracking. | Redmi Watch | AGPL-3.0 | 5 | 2026-07 |
| [miband-hack](https://github.com/ptrinh/miband-hack) | Browser tool that sideloads apps and watch faces to Xiaomi Smart Band 8, 9 and 10 over Web Bluetooth or Web Serial. | Xiaomi Smart Band 8, Xiaomi Smart Band 9, Xiaomi Smart Band 10 | AGPL-3.0 | 4 | 2026-10 |
| [miscale](https://github.com/bauerj/miscale) (quiet) | Python library that receives and parses Xiaomi Body Composition Scale broadcasts. | Xiaomi Mi Body Composition Scale 2 | unknown | 3 | 2019-06 |
| [ha-miband](https://github.com/Marlboro62/ha-miband) | Home Assistant integration (HACS default) reading a Xiaomi Mi Band 7 directly over Bluetooth for steps and heart rate. | Xiaomi Smart Band 7 | AGPL-3.0 | 1 | 2026-12 |
| [Home Assistant Xiaomi BLE](https://www.home-assistant.io/integrations/xiaomi_ble) | Home Assistant's built-in Xiaomi Bluetooth integration, which reads passive broadcasts including Mi scales. | Xiaomi Mi Scale, Xiaomi Mi Body Composition Scale 2 | Apache-2.0 |  |  |

## Garmin

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [antfs-cli](https://github.com/Tigge/antfs-cli) (quiet) | Extracts FIT files from older ANT-FS Garmin watches such as the Forerunner 310XT, 405 and 910XT. | Garmin Forerunner 310XT, Garmin Forerunner 405, Garmin Forerunner 910XT | MIT | 303 | 2022-03 |
| [garmin-ble](https://github.com/gwerneckp/garmin-ble) | Clean-room Python version of Garmin's Bluetooth protocol (GFDI) that streams live watch data, including accelerometer and heart rate, with no phone or cloud. | Garmin watches, Garmin | AGPL-3.0 | 73 | 2026-10 |
| [openExpress](https://github.com/TomaszBojanowski/openExpress) | Unofficial Linux app for Garmin watches covering Connect sync and software updates. | Garmin watches, Garmin | GPL-3.0 | 43 | 2026-12 |
| [antpm](https://github.com/ralovich/antpm) | ANT+minus: downloads data from ANT-FS Garmin watches over an ANT USB stick on Linux. | Garmin Forerunner 310XT, Garmin Forerunner 405 | unknown | 36 | 2026-09 |
| [GarminLive](https://github.com/basva923/GarminLive) (quiet) | Android app that shows live activity data from Garmin devices. | Garmin | unknown | 20 | 2020-12 |
| [GFrun](https://github.com/xonel/GFrun) (quiet) | Tool that pulls and converts data from ANT-FS Garmin Forerunners. | Garmin Forerunner 310XT, Garmin Forerunner 610 | unknown | 17 | 2024-08 |
| [armstrong](https://github.com/StevenMaude/armstrong) | Writes refreshed GPS orbit data to Garmin watches to shorten the wait for a fix. | Garmin Forerunner | GPL-2.0 | 16 | 2026-04 |
| [PiFitSync](https://github.com/alex-hhh/PiFitSync) | Copies FIT files from a Garmin watch to a Raspberry Pi. | Garmin watches, Garmin | GPL-3.0 | 16 | 2026-10 |
| [esp32-ble-hrm-garmin](https://github.com/rikard-engstrom/esp32-ble-hrm-garmin) (quiet) | ESP32 BLE heart-rate sensor example that a Garmin watch can connect to. | Garmin | Unlicense | 15 | 2021-01 |
| [epo-bin](https://github.com/StevenMaude/epo-bin) | Automated collection of EPO.BIN satellite-orbit files for Garmin GPS watches. | Garmin | unknown | 14 | 2026-12 |
| [opengarmin](https://github.com/naddi96/opengarmin) | Open implementation of Garmin watch communication, listed by Gadgetbridge. | Garmin | AGPL-3.0 | 7 | 2026-11 |
| [react-native-connect-iq-mobile-sdk](https://github.com/cjsmith/react-native-connect-iq-mobile-sdk) | React Native wrapper around the Android and iOS Connect IQ Mobile SDKs for phone-to-watch messaging. | Garmin | MIT | 7 | 2025-05 |
| [wristbeam](https://github.com/kongdayan/wristbeam) | macOS health companion with menu bar and daily charts, currently for Garmin watches. | Garmin | MIT | 7 | 2026-12 |
| [better-sync](https://github.com/Schachte/better-sync) | Open-source tool syncing Spotify playlists to Garmin watches. | Garmin | unknown | 6 | 2025-03 |
| [garmin-mtp-cli](https://github.com/Likenttt/garmin-mtp-cli) | Command-line import and export of files on a Garmin watch over USB MTP. | Garmin watches | MIT | 5 | 2026-07 |
| [garmin-manager](https://github.com/fstanis/garmin-manager) | Browser tool that manages music, podcasts, audiobooks and maps on Garmin watches. | Garmin | GPL-3.0 | 4 | 2026-11 |
| [garmin-parser](https://github.com/Zuzon/garmin-parser) (quiet) | Node parser for the Garmin USB binary protocol. | Garmin GPS devices | MIT | 2 | 2018-12 |
| [garmin-proto-lab](https://github.com/seofernando25/garmin-proto-lab) | Python reference implementation and notes for Garmin's GFDI protocol. | Garmin | unknown | 2 | 2026-09 |
| [garmin-hr-web](https://github.com/fstanis/garmin-hr-web) | Reads heart rate from a Garmin device in the browser, listed by Gadgetbridge. | Garmin | MIT | 1 | 2026-08 |
| [gfdi](https://github.com/braycarlson/gfdi) | Pulls FIT files off a Garmin watch over Bluetooth LE. | Garmin | MIT | 0 | 2026-11 |
| [zig-garmin](https://github.com/zig-utils/zig-garmin) | Dependency-free Zig implementation of Garmin's Bluetooth protocol, health telemetry and FIT sync. | Garmin | MIT | 0 | 2026-10 |
| [OpenWatch](https://f-droid.org/packages/tech.mmarca.openwatch) | Pairs a Garmin watch and a Xiaomi scale with the phone and writes what they record to Health Connect. | Garmin watch, Xiaomi scale | AGPL-3.0 |  |  |
| [vapaamin](https://codefloe.com/sznowicki-sailfish/vapaamin) | Sailfish OS companion app for Garmin watches. | Garmin | GPL-3.0 |  |  |

## ANT

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [pizero_bikecomputer](https://github.com/hishizuka/pizero_bikecomputer) | Open Raspberry Pi bike computer that records ANT+ and BLE sensors and GPS. | ANT+ heart-rate straps, ANT+ power meters | GPL-3.0 | 1.3k | 2026-12 |
| [openant](https://github.com/Tigge/openant) | Python ANT, ANT+ and ANT-FS library for USB ANT sticks. | ANT+ heart-rate straps, ANT+ power meters, Garmin Forerunner 310XT, Garmin watches | MIT | 229 | 2026-11 |
| [antplus-arduino](https://github.com/cujomalainey/antplus-arduino) | ANT+ profiles on top of ant-arduino for microcontrollers. | ANT+ heart-rate straps, ANT+ power meters | GPL-2.0 | 167 | 2025-08 |
| [python-ant](https://github.com/mvillalba/python-ant) (quiet) | Original Python ANT, ANT+ and ANT-FS implementation; unmaintained, forks continue it. | ANT+ heart-rate straps | MIT | 165 | 2023-05 |
| [ant-plus](https://github.com/Loghorn/ant-plus) | Node module for ANT+ heart rate, speed, cadence and power sensors over a USB stick. | ANT+ heart-rate straps, ANT+ power meters | MIT | 149 | 2026-02 |
| [ant-arduino](https://github.com/cujomalainey/ant-arduino) | ANT driver for Arduino, Mbed and ESP-IDF. | ANT+ heart-rate straps | GPL-2.0 | 116 | 2025-08 |
| [antfs-wire-go](https://github.com/mbmohit01/antfs-wire-go) | Go library for the ANT-FS protocol that transfers data from ANT+ sensors and watches. | Garmin | unknown | 54 | 2026-12 |
| [ant-rs](https://github.com/cujomalainey/ant-rs) | Rust ANT, ANT-FS and ANT+ library. | ANT+ heart-rate straps | Apache-2.0 | 22 | 2025-11 |
| [j-antplus](https://github.com/glever/j-antplus) (quiet) | Java library for selected ANT+ devices. | ANT+ heart-rate straps | MIT | 18 | 2021-02 |
| [ant-plus](https://github.com/incyclist/ant-plus) | ANT+ library from the Incyclist trainer app. | ANT+ heart-rate straps, ANT+ smart trainers | MIT | 13 | 2026-12 |
| [cyclone-beta](https://github.com/zakusworo/cyclone-beta) | Android bike computer app with offline maps, climbs, ANT+ and Bluetooth sensor support, and FIT export. | activity, gps | unknown | 13 | 2026-12 |
| [AntPlus](https://github.com/StephenHidem/AntPlus) | C# class library for ANT+ sensor profiles such as heart rate and power. | Garmin | MIT | 11 | 2026-12 |
| [ant-plus-next](https://github.com/Benjamin-Stefan/ant-plus-next) | Node.js library for ANT+ USB sticks and sensors, also usable from the browser over WebUSB. | ANT+ heart-rate straps, ANT+ power meters | MIT | 9 | 2026-12 |
| [go-ant](https://github.com/purpl3F0x/go-ant) | Go ANT, ANT+ and ANT-FS protocol stack with an ANT USB driver. | ANT+ heart-rate straps | GPL-3.0 | 8 | 2025-12 |
| [ANTWeightScaleDisplay](https://github.com/danips/ANTWeightScaleDisplay) | Android app that receives ANT+ body-composition readings from weight scales and exports them to Garmin Connect. | ANT+ weight scales | GPL-3.0 | 4 | 2026-11 |
| [antplus-recorder](https://github.com/bartTC/antplus-recorder) | Python tool that records and shows every ANT+ sensor in range. | ANT+ heart-rate straps, ANT+ power meters | MIT | 1 | 2026-10 |
| [ant-plus](https://crates.io/crates/ant-plus) | Rust crate for ANT+ device profiles. | ANT+ heart-rate straps | Apache-2.0 |  |  |
| [ant-wireless](https://rubygems.org/gems/ant-wireless) | Ruby bindings for the ANT wireless protocol. | ANT+ heart-rate straps | BSD-3-Clause |  |  |
| [SmallEarthTech.AntPlus](https://www.nuget.org/packages/SmallEarthTech.AntPlus) | .NET ANT+ device profile library. | ANT+ heart-rate straps, ANT+ power meters | unknown |  |  |

## Rings

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [colmi_r02_client](https://github.com/tahnok/colmi_r02_client) | Offline Python client and protocol notes for Colmi R02-family rings: heart rate, SpO2, steps and raw accelerometer readings. | Colmi R02, Colmi R06, Colmi R10 | MIT | 674 | 2026-07 |
| [PulseLoopiOS](https://github.com/saksham2001/PulseLoopiOS) | iPhone app that reads heart rate, steps and sleep from cheap Colmi-type rings and bands over Bluetooth without a vendor account. | Colmi R02, Colmi rings | CC-BY-4.0 | 349 | 2026-12 |
| [Halo-iOS](https://github.com/cyrilzakka/Halo-iOS) | iOS companion app for Colmi rings. | Colmi R02, Colmi R09 | Apache-2.0 | 103 | 2025-03 |
| [OpenZilo](https://github.com/ziloai/OpenZilo) | Python SDK and CLI for the OpenZilo open smart ring: voice, IMU gestures and BLE. | OpenZilo ring | MPL-2.0 | 42 | 2026-12 |
| [smartringmidi](https://github.com/mrfloydst/smartringmidi) | Uses a Colmi R02 smart ring as a MIDI controller. | Colmi R02 | unknown | 40 | 2025-02 |
| [colmi_r06_fbp](https://github.com/CitizenOneX/colmi_r06_fbp) (quiet) | Flutter code reading and writing Colmi R02-R06 rings, including raw sensor streams. | Colmi R02, Colmi R06 | BSD-3-Clause | 32 | 2024-09 |
| [RingCLI](https://github.com/smittytone/RingCLI) | Go command-line access to data stored on a Colmi R02. | Colmi R02 | MIT | 31 | 2025-11 |
| [ha-colmi-ble](https://github.com/DavidWAbrahams/ha-colmi-ble) | Home Assistant integration for Colmi rings over Bluetooth. | Colmi R02, Colmi R09 | MIT | 20 | 2026-12 |
| [colmi-ring-webapp](https://github.com/KpG782/colmi-ring-webapp) | Real-time Web Bluetooth dashboard for Colmi R02 and R09 rings. | Colmi R02, Colmi R09 | MIT | 12 | 2025-12 |
| [OpenH59](https://github.com/LudovicoPiccolo/OpenH59) | Self-hosted reverse-engineered client for the H59 fitness band (QWatch Pro) over Bluetooth. | H59 band | unknown | 8 | 2026-06 |
| [OpenZilo-Gesture](https://github.com/ziloai/OpenZilo-Gesture) | Host-side gesture training and recognition for the OpenZilo ring. | OpenZilo ring | MPL-2.0 | 8 | 2026-11 |
| [RW_Android_SDK](https://github.com/RWFitSDK/RW_Android_SDK) | Vendor Android SDK and demo for RWFit smart rings over Bluetooth. | RWFit rings | MIT | 7 | 2026-12 |
| [smart-ring](https://github.com/stansz/smart-ring) | Open data pipeline research for the Colmi R09. | Colmi R09 | MIT | 7 | 2026-09 |
| [pulseloop-android](https://github.com/linuxct/pulseloop-android) | Subscription-free Android health app for cheap smart rings. | Colmi R02, Cheap BLE rings, Colmi rings | AGPL-3.0 | 6 | 2026-07 |
| [ColmiSmartRing](https://github.com/Lupin3000/ColmiSmartRing) | Python scripts that read a Colmi smart ring. | Colmi R02 | unknown | 5 | 2025-02 |
| [Colmi_Rxx_flutter_companion](https://github.com/SneakyZippy/Colmi_Rxx_flutter_companion) | Unofficial Flutter companion for the Colmi R12 and other Rxx rings. | Colmi R12, Colmi R10 | MIT | 4 | 2026-02 |
| [openring](https://github.com/robinojw/openring) | TypeScript client for the Colmi R02 family with a pure protocol parser. | Colmi R02 | MIT | 4 | 2026-06 |
| [smartring](https://github.com/jphein/smartring) | Cloud-free Home Assistant integration for cheap Lefun-protocol rings. | Lefun rings | AGPL-3.0 | 0 | 2026-10 |

## Scales

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [openScale](https://github.com/oliexdev/openScale) | Open Android weight and body-composition tracker that reads dozens of Bluetooth scale models directly. | Xiaomi Mi Scale, Renpho scales, Eufy scales, Medisana scales, Beurer scales, Sanitas scales and 1 more | GPL-3.0 | 2.7k | 2026-12 |
| [ble-scale-sync](https://github.com/KristianP26/ble-scale-sync) | Reads many Bluetooth smart scales from a Raspberry Pi or server and forwards readings to Garmin Connect, Home Assistant and InfluxDB. | Renpho scales, Xiaomi Mi Scale, Eufy scales, Renpho, Xiaomi scales | GPL-3.0 | 242 | 2026-12 |
| [etekcity_fitness_scale_ble](https://github.com/ronnnnnnnnnnnnn/etekcity_fitness_scale_ble) | Home Assistant integration (HACS default) for Etekcity Bluetooth scales. | Etekcity scales | MIT | 63 | 2026-10 |
| [BS440](https://github.com/keptenkurk/BS440) (quiet) | Python that talks to the Medisana BS440 Bluetooth bathroom scale. | Medisana BS440, Medisana BS444 | MIT | 52 | 2023-07 |
| [renpho_fitness_scale_ble](https://github.com/ronnnnnnnnnnnnn/renpho_fitness_scale_ble) | Home Assistant integration (HACS default) for the Renpho ES-CS20 scale over Bluetooth. | Renpho ES-CS20M | MIT | 37 | 2026-10 |
| [bt-scale](https://github.com/danielfaust/bt-scale) (quiet) | Script for Sanitas SBF70, Silvercrest SBF75 and Beurer BF700 Bluetooth scales. | Sanitas SBF70, Beurer BF700 | unknown | 32 | 2021-05 |
| [homeassistant-okokscale](https://github.com/rrooggiieerr/homeassistant-okokscale) | Home Assistant integration (HACS default) for OKOK-protocol Bluetooth scales. | OKOK scales | Apache-2.0 | 28 | 2026-11 |
| [BeurerScaleManager](https://github.com/Urban82/BeurerScaleManager) (quiet) | Linux manager for Beurer USB scales. | Beurer BG64 | GPL-3.0 | 16 | 2015-04 |
| [LibreS3Lite](https://github.com/steanlab/LibreS3Lite) | Cloud-free firmware and body-composition engine for Picooc S3 Lite Wi-Fi scales. | Picooc S3 Lite | MIT | 4 | 2026-12 |
| [ha-onebyone-scale](https://github.com/sibest19/ha-onebyone-scale) | Local Home Assistant integration (HACS default) for the 1byone Bluetooth body-composition scale. | 1byone scale | MIT | 1 | 2026-08 |
| [hass-icscale](https://github.com/eigger/hass-icscale) | Home Assistant integration (HACS default) for ICScale Bluetooth scales. | ICScale scales | MIT | 1 | 2026-11 |
| [ha-anko-body-scale](https://github.com/belikh/ha-anko-body-scale) | Home Assistant integration (HACS default) for the ANKO Bluetooth body scale. | ANKO body scale | MIT | 0 | 2026-11 |
| [ha-broadcast-body-scale](https://github.com/jonny190/ha-broadcast-body-scale) | Home Assistant integration (HACS default) for passive-broadcast Bluetooth body scales. | iComon scales | MIT | 0 | 2026-11 |
| [medisana-scale-ha-integration](https://github.com/drakarah/medisana-scale-ha-integration) | Home Assistant integration (HACS default) for Medisana scales such as the BS444. | Medisana BS444 | MIT | 0 | 2026-09 |
| [universal_bf700_ble_scale](https://github.com/william-sy/universal_bf700_ble_scale) | Home Assistant integration (HACS default) for Beurer BF700-family Bluetooth scales. | Beurer BF700, Sanitas SBF70 | GPL-3.0 | 0 | 2026-12 |
| [Home Assistant EufyLife](https://www.home-assistant.io/integrations/eufylife_ble) | Home Assistant's built-in Bluetooth integration for Eufy smart scales. | Eufy T9120, Eufy T9140, Eufy T9146, Eufy T9148 | Apache-2.0 |  |  |
| [Home Assistant OKOK Scale](https://www.home-assistant.io/integrations/okok_scale) | Home Assistant's built-in Bluetooth integration for OKOK-protocol scales. | OKOK scales | Apache-2.0 |  |  |
| [ScaleLauncher](https://f-droid.org/packages/de.pritcloud.scalelauncher) | Talks to a Xiaomi S400 body composition scale over Bluetooth, processes readings locally and writes them to Health Connect. | Xiaomi Body Composition Scale S400 | GPL-3.0 |  |  |

## Gadgetbridge forks

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [band-health-sync](https://github.com/xiaoyou5602/band-health-sync) | Gadgetbridge fork that syncs Huawei band steps, heart rate and sleep to a self-hosted server. | Huawei Band | AGPL-3.0 | 40 | 2026-11 |
| [Pulse (Gadgetbridge UI fork)](https://github.com/zoop-dev/pulse) | Gadgetbridge fork that redesigns the interface to look like mainstream fitness apps. |  | AGPL-3.0 | 29 | 2026-10 |
| [kepler-gadgetbridge](https://github.com/Zebsi235/kepler-gadgetbridge) | Gadgetbridge fork that adds support for the F91 Kepler smartwatch. | F91 Kepler | AGPL-3.0 | 3 | 2026-12 |
| [WatchSwitcher](https://github.com/Aqua110228/WatchSwitcher) | Lightweight Huawei and Honor companion app built from Gadgetbridge. | Huawei, Honor | AGPL-3.0 | 3 | 2026-10 |
| [GadgetbridgeScanWatch](https://github.com/dpastoetter/GadgetbridgeScanWatch) | Library module and patch for using the Withings ScanWatch with Gadgetbridge. | Withings ScanWatch | unknown | 2 | 2026-09 |
| [Gadgetbridge with Sleep as Android for Huawei](https://github.com/SyriusM/Gadgetbridge-huawei-saa) | Experimental Gadgetbridge build that streams raw accelerometer and heart rate from Huawei bands to Sleep as Android. | Huawei Band | AGPL-3.0 | 1 | 2026-11 |
| [gadgetbridge-ha](https://github.com/tom-doerr/gadgetbridge-ha) | Gadgetbridge fork that uploads data straight to Home Assistant. |  | AGPL-3.0 | 1 | 2026-12 |
| [gadgetbridge-webhook](https://github.com/Galaxy1108/gadgetbridge-webhook) | Gadgetbridge fork with a module that posts steps, heart rate and sleep to your own webhook. | heart-rate, sleep, steps | AGPL-3.0 | 1 | 2026-12 |
| [Gadgetbridge LS7076 / Ultra3 / T800 fork](https://github.com/npnpnpnpnp/Gadgetbridge) | Gadgetbridge fork adding LS7076, Ultra3 and T800-style clone watches. | LS7076, Ultra3, T800 | AGPL-3.0 | 0 | 2026-09 |
| [Gadgetbridge accelerometer experiment](https://codeberg.org/Sucharek233/Gadgetbridge_Accelerometer) | Experimental fork that tries to read raw accelerometer data through Gadgetbridge. | accelerometer | AGPL-3.0 |  |  |
| [Gadgetbridge InfiniSleep fork](https://codeberg.org/thiswillbeyourgithub/Gadgetbridge-infinisleep-tracking) | Gadgetbridge fork that pulls sleep tracking from an InfiniTime branch on the PineTime. | PineTime | AGPL-3.0 |  |  |
| [Gadgetbridge Mi Band 10 RMSSD experiment](https://codeberg.org/krisskross/Gadgetbridge) | Experimental fork trying to rebuild RMSSD (HRV) from the RR intervals a Xiaomi Smart Band 10 seems to send. | Xiaomi Smart Band 10 | AGPL-3.0 |  |  |
| [GadgetbridgeHrmLive](https://codeberg.org/SUDALV/GadgetbridgeHrmLive) | Gadgetbridge fork that sends live heart rate to a web server. | heart-rate | AGPL-3.0 |  |  |
| [Pulse](https://f-droid.org/packages/cc.zachy.pulse) | Garmin-only fork of Gadgetbridge that pairs with a Garmin watch over Bluetooth and keeps all data on the phone. | Garmin watch | AGPL-3.0 |  |  |

## Fitness equipment

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [pirowflo](https://github.com/inonoob/pirowflo) | Raspberry Pi interface for Waterrower S4 and Smartrow rowing monitors over Bluetooth and ANT+. | activity | GPL-3.0 | 174 | 2026-12 |
| [ESPHome-Treadmill-FTMS](https://github.com/samsonovss/ESPHome-Treadmill-FTMS) | ESP32 and ESPHome treadmill controller that speaks Bluetooth FTMS and passes Zwift route grade. |  | unknown | 47 | 2026-12 |
| [FTMS.NET](https://github.com/nilsauf/FTMS.NET) | C# client for the Bluetooth LE Fitness Machine Service used by indoor bikes and treadmills. |  | GPL-3.0 | 11 | 2026-11 |
| [RideControl](https://github.com/RideControlOrg/RideControl) | Controls a Bluetooth bike trainer and tracks rides on the phone. | activity | GPL-3.0 | 8 | 2026-11 |
| [Cable-4-Vitruvian](https://github.com/NielsNotsmurf/Cable-4-Vitruvian) | Unofficial Android app that controls a Vitruvian home-gym machine over Bluetooth. | Vitruvian | MIT | 7 | 2026-12 |
| [stridefree](https://github.com/alisenn/stridefree) | Flutter treadmill controller for Bluetooth FTMS treadmills, with data kept on the phone. |  | MIT | 7 | 2026-12 |
| [trot](https://github.com/marcuspuchalla/trot) | Rust CLI and daemon for treadmills speaking FTMS over Bluetooth. | activity | GPL-3.0 | 6 | 2026-11 |
| [globeride](https://github.com/masonwyatt23/globeride) | Browser-based virtual cycling simulator that rides GPX routes and drives an FTMS smart trainer. |  | MIT | 4 | 2026-11 |
| [milltender](https://github.com/sstjohn/milltender) | Tends a FitShow treadmill: sessions, HR/HRV, Strava and Garmin uploads via Bluetooth. | heart-rate, hrv, activity | AGPL-3.0 | 4 | 2026-10 |
| [Veloberg](https://github.com/frr0/Veloberg) | Indoor cycling app that controls smart trainers and reads heart rate over Bluetooth. | heart-rate | unknown | 3 | 2026-12 |
| [Ewoc](https://f-droid.org/packages/io.github.ewoc2026.ewoc) | Android indoor-cycling app for FTMS smart trainers that also reads a Bluetooth heart-rate sensor and keeps local workout files. | heart-rate | GPL-3.0 |  |  |
| [Underfoot](https://f-droid.org/packages/org.underfoot) | Connects over Bluetooth to a UREVO walking pad and writes walking sessions and steps to Health Connect. | UREVO walking pad | GPL-3.0 |  |  |

## Movesense

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Real-Time-ECG-Monitoring-Android](https://github.com/atick-faisal/Real-Time-ECG-Monitoring-Android) | Android app that streams ECG from a Movesense sensor and flags anomalies in real time. | Movesense | GPL-3.0 | 20 | 2026-12 |
| [MovesenseDotNet](https://github.com/AndyCW/MovesenseDotNet) (quiet) | Movesense .NET SDK for Xamarin Android and iOS. | Movesense MD | MIT | 17 | 2022-12 |
| [react-native-mds](https://github.com/tugberka/react-native-mds) (quiet) | React Native Movesense (MDS) library. | Movesense MD | MIT | 14 | 2022-11 |
| [mdsflutter](https://github.com/tugberka/mdsflutter) (quiet) | Flutter plugin for the Movesense Device Service. | Movesense MD | MIT | 9 | 2023-10 |
| [Kaasa.Mds](https://github.com/kaasa-solution/Kaasa.Mds) | .NET MAUI wrapper around the Movesense mobile library. | Movesense MD | MIT | 8 | 2025-10 |
| [movesense-ecg-imu-toolkit](https://github.com/JonathanPosthuma/movesense-ecg-imu-toolkit) | Python toolkit for recording Movesense ECG and IMU. | Movesense MD | unknown | 2 | 2026-06 |
| [MovesenseApi-iOS](https://github.com/mikkojeronen/MovesenseApi-iOS) (quiet) | Event-based Swift API for Movesense sensors over Bluetooth. | Movesense MD | GPL-3.0 | 2 | 2023-10 |
| [movesense-driver](https://www.npmjs.com/package/movesense-driver) | Node package for talking to Movesense sensors over Bluetooth. | Movesense MD | MIT |  |  |
| [movesense-mobile-lib](https://bitbucket.org/movesense/movesense-mobile-lib) | Movesense mobile library (MDS) for Android and iOS that subscribes to sensor resources such as raw ECG and IMU. | Movesense MD, Movesense Flash | unknown |  |  |

## Omron

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [omblepy](https://github.com/userx14/omblepy) | Command-line tool that reads stored records from Omron Bluetooth blood-pressure monitors. | Omron cuffs, Omron HEM-7361T, Omron HEM-7155T, Omron | unknown | 112 | 2026-11 |
| [libomron](https://github.com/openyou/libomron) (archived) | C library for downloading data from Omron medical devices over USB. | Omron HEM-790IT | unknown | 100 | 2012-10 |
| [obpm](https://github.com/LazyT/obpm) (archived) | Desktop blood-pressure manager that imports readings from Omron and other monitors. | Omron cuffs | GPL-3.0 | 90 | 2021-02 |
| [hass-omron](https://github.com/eigger/hass-omron) | Home Assistant integration (HACS default) reading Omron blood-pressure monitors over Bluetooth. | Omron cuffs | MIT | 70 | 2026-12 |
| [Omron MIT Elite Plus reader](https://github.com/0x2b3bfa0/python-omron-mit-elite-plus) (quiet) | Python script that extracts measurements from an Omron MIT Elite Plus USB blood pressure meter. | Omron MIT Elite Plus | unknown | 6 | 2023-08 |
| [mCerebrum-Omron](https://github.com/MD2Korg/mCerebrum-Omron) (quiet) | Android app that collects Omron blood pressure and weight readings for the mCerebrum framework. | Omron | BSD-2-Clause | 5 | 2018-07 |
| [OpenPressure](https://github.com/scolastico/open-pressure) | Free Android blood pressure tracker that imports readings from compatible Bluetooth monitors and makes shareable reports. | Omron | MIT | 3 | 2026-10 |
| [ubpm](https://codeberg.org/LazyT/ubpm) | Desktop blood-pressure manager that reads Omron, Beurer and Veroval monitors and standard Bluetooth cuffs, with charts and CSV, JSON, XML and SQL export. | Omron, Beurer, Hartmann Veroval | unknown |  |  |

## Oura

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [open_oura](https://github.com/Th0rgal/open_oura) | Rust toolkit for Oura Gen 3/4/5 rings: reverse-engineered Bluetooth protocol, event decoders and data export without the Oura app. | Oura Gen 3, Oura Ring 4, Oura Gen 4, Oura Gen 5 | MIT | 810 | 2026-12 |
| [Cracked-Oura](https://github.com/EIrno/Cracked-Oura) | Local-first tool that pulls data straight off an Oura ring and shows it in a dashboard without the cloud. | Oura Gen 3, Oura Ring 4, Oura | unknown | 478 | 2026-03 |
| [open_ring](https://github.com/LogosIsLife/open_ring) | Pure-Python Bluetooth driver for the Oura ring. | Oura Gen 3, Oura Ring 4 | GPL-3.0 | 14 | 2026-05 |
| [OpenRing](https://github.com/busssard/OpenRing) | Fully local Android app that talks to an Oura ring over Bluetooth. | Oura Gen 3, Oura Ring 4 | MIT | 12 | 2026-12 |
| [Youra-Health](https://github.com/ytolba/Youra-Health) | Local-first iPhone dashboard that reads an Oura ring over Bluetooth and merges Apple Health, with open sleep calculations. | Oura Gen 3, Oura Ring 4 | MIT | 9 | 2026-10 |
| [mellow](https://github.com/ManiForoughi2/mellow) | iPhone app that reads your own Oura Ring 4 over Bluetooth. | Oura Ring 4 | GPL-3.0 | 5 | 2026-08 |
| [kore-health](https://github.com/jlm0/kore-health) | Cloud-free React Native companion for Oura rings built on the reverse-engineered Bluetooth protocol. | Oura Gen 3, Oura Ring 4 | unknown | 1 | 2026-09 |

## Suunto

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [openambit](https://github.com/openambitproject/openambit) (quiet) | Open replacement for Moveslink that downloads logs from Suunto Ambit watches over USB on Linux. | Suunto Ambit, Suunto Ambit2, Suunto Ambit3 | unknown | 286 | 2023-09 |
| [alt-scount](https://github.com/kekepins/alt-scount) (quiet) | Saves Suunto Ambit moves without Moveslink or Movescount. | Suunto Ambit | unknown | 16 | 2015-05 |
| [AmbitSync](https://github.com/starryalley/AmbitSync) (quiet) | Android app reading Suunto Ambit watches and converting moves to GPX. | Suunto Ambit | GPL-3.0 | 15 | 2022-01 |
| [sommet](https://github.com/skinnie/sommet) | Desktop and Android app that keeps Suunto Ambit, Traverse and Kailash watches working after Movescount, downloading activities with no account. | Suunto Ambit3, Suunto Traverse, Suunto Kailash, Suunto Ambit | GPL-3.0 | 10 | 2026-12 |
| [gps_track_pod](https://github.com/iwanders/gps_track_pod) | Python client for Suunto's GPS Track Pod. | Suunto GPS Track Pod | MIT | 8 | 2025-06 |
| [x6hr-python](https://github.com/nabeka/x6hr-python) (quiet) | Downloads logs from the Suunto X6HR watch. | Suunto X6HR | GPL-3.0 | 5 | 2010-03 |
| [opensportsync](https://github.com/guiguoz/opensportsync) | Android app that syncs GPS logs from Suunto Ambit watches over USB OTG. | Suunto Ambit | unknown | 2 | 2026-08 |

## Eight Sleep

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [free-sleep](https://github.com/throwaway31265/free-sleep) | Open app for jailbroken Eight Sleep Pod 3, 4 and 5 that controls the pod on your network and can compute heart rate, HRV and breathing from its sensors. | Eight Sleep Pod 3, Eight Sleep Pod 4, Eight Sleep Pod 5 | unknown | 1k | 2026-10 |
| [opensleep](https://github.com/LiamSnow/opensleep) | Open replacement for the Eight Sleep Pod 3 software that talks to the bed's microcontrollers directly for real-time piezo, presence and temperature data. | Eight Sleep Pod 3 | GPL-3.0 | 167 | 2026-03 |
| [lunaris](https://github.com/Schluggi/lunaris) | Custom Home Assistant-first firmware for Eight Sleep Pods 3, 4 and 5. | Eight Sleep Pod 3, Eight Sleep Pod 4, Eight Sleep Pod 5 | GPL-3.0 | 38 | 2026-12 |
| [nightstand](https://github.com/LTimothy/nightstand) | Local control for Eight Sleep Pods without the Eight Sleep app or subscription. | Eight Sleep Pod 4, Eight Sleep Pod 5, Eight Sleep Pod | unknown | 14 | 2026-12 |
| [hass-free-sleep](https://github.com/Mrtenz/hass-free-sleep) | Home Assistant integration (HACS default) for Eight Sleep Pods running free-sleep. | Eight Sleep Pod 3, Eight Sleep Pod 4 | MIT | 10 | 2026-10 |
| [free-sleep-ha](https://github.com/DaSonOfPoseidon/free-sleep-ha) | Local Home Assistant integration for Eight Sleep Pods running free-sleep. | Eight Sleep Pod 3, Eight Sleep Pod 4 | MIT | 1 | 2026-09 |

## Google

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [fitbit-heart-rate-service](https://github.com/mogenson/fitbit-heart-rate-service) (quiet) | Fitbit OS watch app plus Android app that rebroadcast the watch's heart rate as a standard Bluetooth HR monitor. | Fitbit Versa 3, Fitbit Sense | MIT | 26 | 2024-04 |
| [galileo](https://github.com/benallard/galileo) (quiet) | Python tool that syncs older Fitbit trackers over Bluetooth through the Fitbit dongle without the official client. | Fitbit One, Fitbit Flex, Fitbit Charge, Fitbit Zip | LGPL-3.0 | 15 | 2023-04 |
| [node-fitbit-livedata](https://github.com/horihiro/node-fitbit-livedata) (quiet) | Unofficial Node.js client reading live data from a Fitbit tracker. | Fitbit | MIT | 13 | 2017-12 |
| [fitbit-air](https://github.com/AyushSagar16/fitbit-air) | Reads live heart rate from a Fitbit Air over Bluetooth and history through the Google Health API. | Fitbit Air | unknown | 9 | 2026-08 |
| [pebble](https://github.com/medpar/pebble) | Offline iPhone companion for the Fitbit Air built on its reverse-engineered Bluetooth, DTLS and CoAP stack. | Fitbit Air | MIT | 6 | 2026-10 |
| [airbuzz](https://github.com/davort/airbuzz) | Android app that makes a Fitbit Air vibrate for calls and chosen notifications. | Fitbit Air | GPL-3.0 | 4 | 2026-12 |

## Other devices

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [GoFIT iOS SDK](https://github.com/Map8-Platform-Developer/GoFIT_SDK_iOS) (quiet) | iOS SDK for connecting to GOLiFE bracelets over Bluetooth. | GOLiFE | Apache-2.0 | 12 | 2019-07 |
| [sbm69](https://github.com/ignisf/sbm69) (quiet) | Python library that retrieves readings from the SilverCrest SBM69 Bluetooth blood pressure monitor. | SilverCrest SBM69 | unknown | 9 | 2023-02 |
| [mudra-skills](https://github.com/wearable-devices/mudra-skills) | Mudra Studio plugin with AI-assisted tools for building apps on the Mudra wearable input band. | Mudra | unknown | 7 | 2026-11 |
| [FaceBit iOS companion](https://github.com/ka-moamoa/facebit-ios) (quiet) | iOS companion app for FaceBit, a smart face-mask platform. |  | GPL-3.0 | 6 | 2023-01 |
| [DIY smart blood pressure monitor](https://github.com/FireMarshmellow/diy-smart-blood-pressure-monitor) | ESP32-CAM reads a blood pressure monitor's seven-segment display and sends results over Wi-Fi. | blood-pressure | unknown | 5 | 2026-10 |
| [Etekcity BP monitor for Home Assistant](https://github.com/EdLeckert/ha_etekcity_blood_pressure_monitor) | Home Assistant integration that brings readings from an Etekcity smart blood pressure monitor over Bluetooth LE. | Etekcity | GPL-3.0 | 3 | 2026-11 |

## Samsung

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [galaxyoptool-watch](https://github.com/blast752/galaxyoptool-watch) (quiet) | Tool for tweaking Galaxy Watch settings. | Galaxy Watch | unknown | 31 | 2022-07 |
| [SamsungOpenRing](https://github.com/TheVellichor/SamsungOpenRing) | Open SDK that detects Samsung Galaxy Ring gestures over Bluetooth. | Galaxy Ring | MIT | 17 | 2026-06 |
| [Fit3Free](https://github.com/Astroisback/Fit3Free) | Streams live heart rate from a Samsung Galaxy Fit3 over Bluetooth to a phone or PC. | Galaxy Fit3 | unknown | 7 | 2026-08 |
| [DRG_BTPPG Gear Fit PPG logger](https://github.com/taoyilee/DRG_BTPPG) (quiet) | Logs PPG readings from a Samsung Gear Fit 2 Pro wristband over Bluetooth LE. | Samsung Gear Fit 2 Pro | MIT | 5 | 2018-10 |
| [galaxy-bridge](https://github.com/codemastervy/galaxy-bridge) | Uses a Galaxy Watch (Wear OS) with an iPhone, including Apple Health sync. | Galaxy Watch4, Galaxy Watch5, Galaxy Watch6, Galaxy Watch7 | MIT | 4 | 2026-11 |
| [WearOS-Sensor-Streamer-Galaxy-Watch-8](https://github.com/willbyers1/WearOS-Sensor-Streamer-Galaxy-Watch-8) | Wear OS app that streams a Galaxy Watch 8's sensors off the watch. | Galaxy Watch8 | unknown | 2 | 2026-07 |

## Zepp

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [unstrap](https://github.com/sayed0am/unstrap) | Local-first Android app for the Amazfit Helio Strap over Bluetooth, replacing the Zepp app for sleep, HR and HRV. | Amazfit Helio Strap | Apache-2.0 | 56 | 2026-12 |
| [AmazfitCommunication](https://github.com/KieronQuinn/AmazfitCommunication) (quiet) | Two-way communication library for the Amazfit Pace and Stratos. | Amazfit Pace, Amazfit Stratos | Apache-2.0 | 45 | 2018-04 |
| [amazfit-neo-python](https://github.com/Minish144/amazfit-neo-python) (quiet) | Reads heart rate and battery from Amazfit bands over Bluetooth in Python. | Amazfit Band 5, Amazfit Neo | unknown | 16 | 2021-08 |
| [HelioBar](https://github.com/TirthCodes/HelioBar) | macOS menu-bar app showing live heart rate from an Amazfit Helio Strap over Bluetooth. | Amazfit Helio Strap | unknown | 12 | 2026-06 |
| [zebra-helio-strap](https://github.com/arjanchaudharyy/zebra-helio-strap) | Mac app for the Amazfit Helio Strap showing recovery, sleep and live heart rate over Bluetooth. | Amazfit Helio Strap | MIT | 6 | 2026-11 |
| [pyamazfit](https://gitlab.com/prashere/pyamazfit) | Python script that connects to Amazfit watches and reads their data. | Amazfit | unknown |  |  |

## Concept2

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [ErgometerJS](https://github.com/tijmenvangulik/ErgometerJS) | JavaScript driver for the Concept2 PM5 over Bluetooth, USB and Web Bluetooth. | Concept2 PM5 | unknown | 127 | 2026-11 |
| [Py3Row](https://github.com/droogmic/Py3Row) (quiet) | Python 3 API for Concept2 rowers over USB. | Concept2 PM3, Concept2 PM4 | BSD-2-Clause | 57 | 2022-03 |
| [pm5-base](https://github.com/ergarcade/pm5-base) | Web app that connects to a Concept2 PM5 over Bluetooth and reports its data. | Concept2 PM5 | MIT | 43 | 2026-07 |
| [Concept2-SDK](https://github.com/BoutFitness/Concept2-SDK) (quiet) | Swift Bluetooth SDK for Concept2 monitors. | Concept2 PM5 | MIT | 42 | 2021-08 |
| [pm5-force-logger](https://github.com/jonstraveladventures/pm5-force-logger) | Records every stroke and its force curve from a Concept2 PM5 over Bluetooth. | Concept2 PM5 | MIT | 18 | 2026-11 |

## Wellue

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [viatom-ble](https://github.com/ecostech/viatom-ble) | Python script reading live SpO2, heart rate and motion from Viatom/Wellue ring oximeters over Bluetooth. | Wellue O2Ring, Wellue Checkme O2 | MIT | 63 | 2026-08 |
| [LepuDemo](https://github.com/viatom-develop/LepuDemo) | Lepu/Viatom's Android demo and SDK for its Bluetooth devices, including O2Ring oximeters and Checkme ECG monitors. | Wellue O2Ring, Wellue Checkme, Lepu ER1 | unknown | 38 | 2026-10 |
| [FS20F](https://github.com/roger-/FS20F) (quiet) | Logger for the Wellue FS20F pulse oximeter. | Wellue FS20F | GPL-3.0 | 28 | 2020-10 |
| [viatom_pc60fw](https://github.com/sza2/viatom_pc60fw) (quiet) | Python script reading a Viatom/Wellue PC-60FW fingertip oximeter over Bluetooth. | Wellue PC-60FW | GPL-3.0 | 22 | 2022-02 |
| [LepuBle](https://github.com/viatom-develop/LepuBle) (quiet) | Lepu's Bluetooth demo for its devices. | Wellue O2Ring, Lepu ER1 | unknown | 13 | 2024-05 |

## EEG

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [PiEEG-server](https://github.com/pieeg-club/PiEEG-server) | One-line install server for real-time biosignal acquisition and streaming on PiEEG boards. | PiEEG | MIT | 62 | 2026-11 |
| [WizardHat](https://github.com/merlin-neurotech/WizardHat) (quiet) | Real-time processing and plotting of LSL-streamed EEG data for student BCI work. | Muse, OpenBCI | unknown | 44 | 2019-03 |
| [mw75-streamer](https://github.com/arctop/mw75-streamer) | Python package that streams EEG data from MW75 Neuro headphones. | MW75 Neuro | MIT | 9 | 2026-12 |
| [muse-rs](https://github.com/eugenehp/muse-rs) | Rust client for Muse EEG headsets over Bluetooth LE, with a terminal UI. | Muse | Apache-2.0 | 8 | 2026-12 |

## Apple Watch

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Apple Watch Companion](https://github.com/LordixDemon/apple_watch_connector) | Pairs and runs an Apple Watch from Android, Linux or Windows with no iPhone; README lists decoded workout, sleep, vitals and ECG caches. | Apple Watch | unknown | 761 | 2026-12 |
| [WatchWitch](https://github.com/seemoo-lab/watchwitch) | Android app implementing the reverse-engineered Apple Watch protocols so a watch can work with Android, including health data. | Apple Watch | GPL-3.0 | 141 | 2025-01 |
| [watchwitch-tools](https://github.com/seemoo-lab/watchwitch-tools) | Research tooling for the proprietary Apple Watch protocol stack, from the lab behind WatchWitch. | Apple Watch | GPL-3.0 | 17 | 2026-03 |

## Contec

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [CMS50Dplus](https://github.com/atbrask/CMS50Dplus) (quiet) | Downloads recorded data from a Contec CMS50D+ pulse oximeter. | Contec CMS50D+ | BSD-2-Clause | 60 | 2020-11 |
| [CMS50FW](https://github.com/albertcbraun/CMS50FW) (quiet) | Java library for connecting to Contec CMS50FW oximeters over Bluetooth. | Contec CMS50FW | unknown | 26 | 2015-10 |
| [cms50ew](https://github.com/tobac/cms50ew) (quiet) | Python client for the Contec CMS50EW pulse oximeter, including live pleth waveform. | Contec CMS50EW | GPL-3.0 | 14 | 2017-04 |

## Empatica

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Empatica-E4-LSL](https://github.com/HectorCarral/Empatica-E4-LSL) (quiet) | Python script that pulls Empatica E4 streams from the E4 streaming server into Lab Streaming Layer. | Empatica E4 | unknown | 14 | 2019-10 |
| [e4-python-server](https://github.com/ismaelwarnants/e4-python-server) | Data acquisition tool that reads an Empatica E4 directly over Bluetooth without Empatica's server. | Empatica E4 | unknown | 11 | 2025-11 |
| [empatica-e4-client](https://github.com/htil/empatica-e4-client) (quiet) | Node.js module that talks to the Empatica E4 streaming server. | Empatica E4 | unknown | 11 | 2018-06 |

## RingConn

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [OpenCircuit](https://github.com/perezjuanj/OpenCircuit) | Reads RingConn Gen 2/3 and Air rings (and other wearables) over Bluetooth into local files and Apple Health, with the ring's authentication reverse engineered. | RingConn Gen 2, RingConn Gen 3, RingConn Air | unknown | 112 | 2026-12 |
| [ringlink](https://github.com/zazaulola/ringlink) | Offline Android client for the RingConn Gen 3 ring that syncs its data over Bluetooth into Health Connect. | RingConn Gen 3 | MIT | 4 | 2026-11 |
| [RingConn-Gen-2-Android](https://github.com/Arkabas/RingConn-Gen-2-Android) | Android Bluetooth app for the RingConn Gen 2 ring. | RingConn Gen 2 | MIT | 1 | 2026-11 |

## Withings

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [withings-local](https://github.com/pierosavi/withings-local) | Home Assistant integration reading a Withings Body Smart scale locally over Bluetooth. | Withings Body Smart | MIT | 34 | 2026-12 |
| [withouthings](https://github.com/DavidVentura/withouthings) | App that speaks the Withings ScanWatch 2 Bluetooth protocol locally for heart rate, temperature, breathing rate and steps. | Withings ScanWatch 2 | MIT | 13 | 2026-11 |
| [openwithings](https://github.com/totruok/openwithings) | Reads Withings Body+ scales over Bluetooth from Linux with no app, Wi-Fi or cloud. | Withings Body+ | MIT | 6 | 2026-10 |

## EMG

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [pyomyo](https://github.com/PerlinWarp/pyomyo) | Python library for the Myo armband EMG controller. | Myo armband | MIT | 195 | 2026-07 |
| [NeuroGloves](https://github.com/PerlinWarp/NeuroGloves) (quiet) | Using the Myo armband for SteamVR games. | Myo armband | unknown | 68 | 2021-11 |

## Huawei

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [joyofit](https://github.com/dzulfikar08/joyofit) | Android companion for Huawei watches that keeps the watch's data on the phone. | Huawei Watch GT, Huawei Band | AGPL-3.0 | 31 | 2026-12 |
| [weinav-forge](https://github.com/oynqr/weinav-forge) | Builds GNSS assistance data for Huawei watches so Gadgetbridge can speed up their GPS fix. | Huawei | AGPL-3.0 | 1 | 2026-12 |

## Reverse engineering

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [nobita](https://github.com/duhow/nobita) | Records Bluetooth traffic on Android without a computer, for reverse-engineering wearable protocols. |  | unknown | 5 | 2026-09 |
| [Gadgetbridge-tools](https://codeberg.org/Freeyourgadget/Gadgetbridge-tools) | Gadgetbridge team scripts: Wireshark dissectors for Huami, Withings, Colmi and Polar H10 traffic, a Frida hook, Garmin firmware fetch, Health Connect dumper. | Huami, Withings, Colmi, Polar H10, Garmin, Zepp OS | unknown |  |  |

## SDK

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [GoFIT_SDK_Android](https://github.com/Map8-Platform-Developer/GoFIT_SDK_Android) (quiet) | GoFIT Android SDK for GOLiFE smart bands. | GOLiFE band | Apache-2.0 | 34 | 2019-07 |
| [synheart-core-flutter](https://github.com/synheart-ai/synheart-core-flutter) | Flutter SDK for the Human State Interface: biosignals and on-device state computation. | heart-rate, hrv | unknown | 3 | 2026-12 |

## Wahoo

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [kickr_bluetooth](https://github.com/StephenDone/kickr_bluetooth) (quiet) | Python Bluetooth projects for the Wahoo KICKR Bike. | Wahoo KICKR | unknown | 14 | 2024-02 |
| [wahoo-wftnp](https://github.com/kilianyp/wahoo-wftnp) | Home Assistant integration for Wahoo's WFTNP local network protocol on KICKR trainers. | Wahoo KICKR | MIT | 11 | 2026-12 |

## Wellue / Viatom

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [wellue-o2ring-web-ui](https://github.com/khromov/wellue-o2ring-web-ui) | Browser app for Wellue and Viatom sleep oximeters over Bluetooth or USB: downloads recordings and shows live SpO2, pulse and pleth waveform. | Wellue O2Ring S, Wellue O2Ring, Checkme O2, SleepU, KidsO2, BabyO2 and 1 more | unknown | 4 | 2026-10 |
| [viatom-o2ring-ble](https://github.com/home-health-hub/viatom-o2ring-ble) | Python Bluetooth client for Viatom and Wellue ring oximeters: live SpO2, pulse and PPG waveform samples, plus stored recordings. | Wellue O2Ring, Viatom O2 Max, KidsO2, CMRing | GPL-3.0 | 0 | 2026-08 |

## Android

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [HealthStream](https://github.com/PavelStalone/HealthStream) | Health monitor app tracking metrics over Bluetooth LE and Health Connect. | Android | unknown | 3 | 2026-10 |

## Bangle.js

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [banglejs-sensor-streaming](https://gitlab.com/JackHack96/banglejs-sensor-streaming) | Streams sensor readings off a Bangle.js watch. | Bangle.js | unknown |  |  |

## Beurer

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [BM65DataDownloader](https://github.com/atbrask/BM65DataDownloader) (quiet) | Downloads data from a Beurer BM65 blood-pressure monitor. | Beurer BM65 | unknown | 18 | 2014-01 |

## Bike computers

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [xoss_sync](https://github.com/ekspla/xoss_sync) | Python code bringing FIT files from an XOSS cycling computer over Bluetooth. | XOSS G+ | MIT | 19 | 2026-12 |

## Biopotential

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Chords-Web](https://github.com/upsidedownlabs/Chords-Web) | Web app that turns an Arduino into a biopotential signal viewer for ECG, EMG and EEG. | BioAmp | unknown | 40 | 2026-12 |

## Biosignal boards

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [protocentral_openview](https://github.com/Protocentral/protocentral_openview) | Flutter companion app for ProtoCentral biosignal boards over USB, BLE and Wi-Fi. | ProtoCentral HealthyPi | MIT | 34 | 2026-11 |

## Biosignals

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [python-samples](https://github.com/pluxbiosignals/python-samples) | Python examples for PLUX biosignalsplux sensors. | PLUX biosignalsplux | Apache-2.0 | 29 | 2026-12 |

## Biostrap

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [ios_biostrap_btsdk](https://github.com/bojennett/ios_biostrap_btsdk) | Swift source of a Biostrap Bluetooth device SDK with streaming and PPG packet types. | Biostrap | unknown | 0 | 2025-03 |

## Casio

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Bluewatcher](https://github.com/masterjc/bluewatcher) (quiet) | Android app for Casio Bluetooth watches whose protocol work Gadgetbridge's Casio support is based on. | Casio G-Shock | LGPL-3.0 | 12 | 2017-02 |

## Clone watches

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [DT78 reverse engineering](https://gitlab.com/paaguti/dt78) | Reverse-engineering notes and code for the DT78 smartwatch. | DT78 | unknown |  |  |

## COROS

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [crs-partner-ble-sdk](https://central.sonatype.com/artifact/com.coros.partner/crs-partner-ble-sdk) | COROS partner Bluetooth SDK artifact published on Maven Central. | Coros watches | proprietary, application |  |  |

## DIY sensors

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [ESP8266 heart-rate display app](https://github.com/salim97/Heart-Rate-Monitor) (quiet) | Cross-platform Qt app that shows heart rate and oximetry streamed from an ESP8266 with a MAX30100 sensor. | MAX30100 | GPL-3.0 | 8 | 2019-06 |

## FitPro

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [MFitX](https://github.com/vanous/MFitX) (quiet) | Android controller app for FitPro-protocol bands, written while reverse engineering them. | FitPro | unknown | 2 | 2020-08 |

## Fossil

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [fossil_smartwatches_alelec_android](https://gitlab.com/alelec/fossil_smartwatches_alelec_android) | Modified Fossil Smartwatches Android app, used among other things to pull the watch's secret key. | Fossil Hybrid HR | MIT |  |  |

## Gadgetbridge consumers

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [xiaomiheart](https://github.com/maocomet/xiaomiheart) | Small Android proof of concept that listens to Gadgetbridge's Bluetooth Intent API and logs Mi Band 6 heart rate. | Xiaomi Mi Band 6 | unknown | 0 | 2026-09 |

## IMU

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [QSense-Examples](https://github.com/2M-Engineering/QSense-Examples) | Docs, APIs and examples for the QSense wireless IMU motion sensor. | QSense IMU | MIT | 5 | 2026-11 |

## Kardia

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [kardiadecode](https://github.com/joshuamcateer/kardiadecode) | Decodes the ECG from an unmodified KardiaMobile by demodulating its ultrasonic audio signal. | Kardia Mobile, AliveCor KardiaMobile, KardiaMobile | MIT | 9 | 2025-01 |

## Masimo

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [masimo-datacapture](https://github.com/nmenon/masimo-datacapture) (quiet) | Captures readings from a Masimo pulse oximeter's serial output into MySQL. | Masimo Radical-7 | BSD-2-Clause | 13 | 2019-07 |

## Medisana

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [medisanabp_ble](https://github.com/bkbilly/medisanabp_ble) | Home Assistant integration for Medisana Bluetooth blood-pressure monitors. | Medisana BU 575 | MIT | 32 | 2026-10 |

## Meta glasses

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [flutter_meta_wearables_dat](https://github.com/rodcone/flutter_meta_wearables_dat) | Flutter plugin bridging to Meta's Wearables Device Access Toolkit for Ray-Ban Meta glasses. | Ray-Ban Meta | MIT | 15 | 2026-12 |

## Microlife

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [blood-pressure-monitor](https://github.com/joergmlpts/blood-pressure-monitor) | Python app that downloads readings from Microlife blood-pressure monitors. | Microlife cuffs | MIT | 52 | 2026-10 |

## Moyoung / Da Fit

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [DaFup](https://github.com/VicGuy/DaFup) (quiet) | Uploads watch faces and backgrounds to Moyoung (Da Fit) watches. | Da Fit watches | GPL-3.0 | 8 | 2024-03 |

## Multi-vendor

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [lumora-ble](https://github.com/lumoradevlab/lumora-ble) | Android SDK for direct Bluetooth reads from Dexcom G6, FreeStyle Libre 1/2 and Oura rings. | Oura Gen 3, Dexcom G6, FreeStyle Libre 2 | Apache-2.0 | 2 | 2026-09 |

## Peloton

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [pelomon](https://github.com/ihaque/pelomon) (quiet) | Bluetooth LE relay that decodes Peloton bike serial data and rebroadcasts standard cycling sensors. | Peloton Bike | GPL-3.0 | 110 | 2024-03 |

## PineTime

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [itd](https://git.elara.ws/elara6331/itd) | Linux daemon and CLI that talk to a PineTime running InfiniTime over BlueZ: notifications, settings and firmware upgrades. | PineTime | GPL-3.0 |  |  |

## Pulse oximeter

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [SpO2-BLE-for-Android](https://github.com/zh2x/SpO2-BLE-for-Android) | Android demo for Bluetooth LE pulse oximeters. | heart-rate, spo2 | unknown | 41 | 2025-04 |

## Qardio

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [LibreArm](https://github.com/ptylr/LibreArm) | iOS app for Bluetooth blood-pressure monitors such as the QardioArm without the vendor app. | QardioArm | MIT | 54 | 2026-10 |

## Research sensors

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [shimmer-web-sdk](https://github.com/ShimmerResearch/shimmer-web-sdk) | Web Bluetooth and Serial SDK for Shimmer3 and Verisense research sensors: stream, configure, calibrate. | Shimmer3, Verisense | unknown | 3 | 2026-12 |

## ROS

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [ros2-foxy-wearable-biosensors](https://github.com/SMARTlab-IU/ros2-foxy-wearable-biosensors) (quiet) | ROS2 package for wearable biosensors. | ecg, eda | unknown | 22 | 2022-06 |

## Samsung Galaxy Buds

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [GalaxyBudsClient](https://github.com/timschneeb/GalaxyBudsClient) | Desktop and Android manager for Samsung Galaxy Buds; its repo documents the RFCOMM protocol Gadgetbridge builds on. | Samsung Galaxy Buds | GPL-3.0 | 5.4k | 2026-12 |

## Shimmer

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [pyshimmer](https://gitlab.com/innovation-lab-emc/pyshimmer) | Python API for streaming and reading data from Shimmer research wearable sensors. | Shimmer3 | unknown |  |  |

## Sleep as Android

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [SleepAsFitbit](https://github.com/urbandroid-team/SleepAsFitbit) (quiet) | Fitbit OS app that sends Fitbit watch sensor data to Sleep as Android. | Fitbit Versa 3, Fitbit Sense | unknown | 17 | 2023-01 |

## Sport trackers

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [AAT Activity Tracker](https://github.com/bailuk/AAT) | GPS activity tracker for Android and Linux that reads Bluetooth heart rate sensors. | BLE heart rate straps | GPL-3.0 | 177 | 2026-03 |

## Ultrahuman

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [loophole](https://github.com/SahilUX/loophole) | Account-free Ultrahuman Ring AIR app, Python tools and protocol notes covering stored history, live heart rate and raw PPG frames. | Ultrahuman Ring Air | GPL-3.0 | 0 | 2026-12 |
