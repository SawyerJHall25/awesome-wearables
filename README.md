# Awesome Open Wearables

An index of everything open in the wearables ecosystem: the hardware, firmware, device clients,
platforms, standards, algorithms, models, datasets and AI connectors you can build on without a
vendor's permission.

It covers watches, bands, rings, straps, patches, earables, scales, cuffs, glucose sensors and EEG
headbands, and the software around them.

Three pages do most of the work:

- **[devices.md](devices.md)** answers "what can I get off the device I own?" For each device it
  lists every open route, the signals that route gives, whether it reaches raw sensor samples, and
  what stands in the way.
- **The layer pages** (contents below) list every project, grouped and sorted, with licence, stars
  and last activity read from GitHub.
- **[GAPS.md](GAPS.md)** lists what a builder looks for and cannot find in the open, with the
  evidence for each gap.

## How it is organised

The layers follow a signal from the body to a result:

1. A **device** measures it (hardware), running some **firmware**.
2. A **client** gets the data off the device, or out of the vendor's cloud.
3. A **platform** stores it, ideally in a **standard** format.
4. An **algorithm** or a **model** turns it into a measure such as sleep or heart rate variability.
5. **Datasets** and **benchmarks** say whether that measure can be trusted.
6. A **connector** hands the result to an AI assistant.

Glucose has its own layer because its open stack is complete end to end, which makes it a useful
model for the rest.

<!-- BEGIN GENERATED -->

_Generated on 2026-12-10: 7279 projects in 16 of 16 layers, and 743 devices. Edit the files in `data/`, not this block, then run `python3 scripts/build.py build`._

## Contents

| Layer | What's in it | Projects |
| --- | --- | ---: |
| [Hardware](layers/hardware.md) | Open device designs, sensor boards, reference designs and sensor drivers you can build on. | 514 |
| [Firmware](layers/firmware.md) | Open firmware and operating systems that run on the wearable itself. | 189 |
| [Watch apps](layers/watch-apps.md) | Open apps that run on a watch or on its phone companion. | 414 |
| [Device clients](layers/device-clients.md) | Code that talks to a device directly, over Bluetooth, USB or the files it stores. | 393 |
| [Cloud and export clients](layers/cloud-clients.md) | Code that reads a vendor's cloud, an export file or the phone's health store. | 716 |
| [Platforms](layers/platforms.md) | Servers, personal record stores, study platforms and dashboards that gather data from many devices. | 309 |
| [Standards](layers/standards.md) | Schemas, file formats, device profiles and validation protocols. | 242 |
| [Algorithms](layers/algorithms.md) | Signal processing and analysis code, grouped by the signal it works on. | 749 |
| [Models](layers/models.md) | Pretrained and foundation models for wearable signals. | 189 |
| [Datasets](layers/datasets.md) | Wearable recordings you can download, some after registering or getting credentialed. | 1024 |
| [Benchmarks](layers/benchmarks.md) | Leaderboards, challenges and shared tasks for comparing methods on wearable data. | 79 |
| [AI connectors](layers/connectors.md) | MCP servers and other bridges between health data and AI assistants. | 704 |
| [Glucose](layers/glucose.md) | The open continuous-glucose and insulin stack. | 752 |
| [Adjacent sensing](layers/adjacent.md) | EEG, AI pendants and glasses, hearing, CPAP and camera-based sensing. | 494 |
| [Learning](layers/learning.md) | Protocol write-ups, courses, books, talks and communities. | 439 |
| [Other indexes](layers/indexes.md) | Other lists and catalogues of open wearables work. | 72 |

**Devices:** [devices.md](devices.md) maps 743 devices from 158 vendors to their open routes; 76 with a route that gives raw signal.

## Hardware

| Name | What it does | Licence | Stars |
| --- | --- | --- | ---: |
| [OV-Watch](https://github.com/No-Chicken/OV-Watch) | STM32F411 smartwatch with heart-rate and motion sensing, published with EasyEDA PCB files, Gerbers and 3D case. | GPL-3.0 | 2.6k |
| [Sensor Watch](https://github.com/joeycastillo/Sensor-Watch) | Replacement board for the Casio F-91W built on a SAM L22, with add-on sensor boards and open firmware. | CC-BY-SA-4.0 | 2.1k |
| [BioAmp EXG Pill](https://github.com/upsidedownlabs/BioAmp-EXG-Pill) (quiet) | 2.5 x 1 cm analogue front end that records ECG, EMG, EOG or EEG into any microcontroller ADC. | unknown | 461 |
| [SparkFun MAX3010x Sensor Library](https://github.com/sparkfun/SparkFun_MAX3010x_Sensor_Library) (quiet) | The widely copied Arduino library for Maxim MAX30101/30102/30105 PPG sensors: FIFO reads, LED setup, simple beat detector and Maxim's SpO2 routine. | MIT | 290 |
| [OpenBCI Cyton and Daisy](https://github.com/OpenBCI/V3_Hardware_Design_Files) (quiet) | Design files for OpenBCI's eight-channel Cyton board and the Daisy add-on for 16 channels of EEG, EMG or ECG. | CC-BY-SA-4.0 | 232 |
| [Watchy hardware](https://github.com/sqfmi/watchy-hardware) | KiCad design of Watchy, an ESP32 e-paper watch with a step-counting accelerometer. | MIT | 232 |
| [ZSWatch Watch DevKit hardware](https://github.com/ZSWatch/Watch-DevKit-HW) | Larger development board carrying the same nRF5340 and sensors as the ZSWatch, for firmware work without the watch case. | GPL-3.0 | 189 |
| [Open Movement (Axivity AX3/AX6)](https://github.com/openmovementproject/openmovement) | Hardware, firmware and software of the Newcastle Open Movement sensors behind the Axivity AX3 and AX6 accelerometers. | unknown | 178 |
| [HealthyPi Move](https://github.com/Protocentral/healthypi-move-hw) | Open watch-format vital-signs monitor with wrist and finger PPG, ECG, skin temperature and IMU on an nRF5340. | MIT | 166 |
| [HeartyPatch](https://github.com/patchinc/heartypatch) | ESP32 single-lead ECG patch with MAX30003 for heart rate and HRV over BLE or Wi-Fi. | unknown | 151 |
| [EmotiBit](https://github.com/EmotiBit/EmotiBit_Docs) | Feather-format wearable research sensor for PPG, EDA, temperature and 9-axis motion, with open firmware and tools. | MIT | 102 |
| [HealthyPi 5](https://github.com/Protocentral/protocentral_healthypi_5) | Raspberry Pi HAT-sized vital-signs board streaming ECG, respiration, PPG, SpO2 and temperature over USB, BLE or Wi-Fi. | CERN-OHL-P-2.0 | 81 |
| [SenseRing](https://github.com/Sense-Ring/Sense-Ring-1.0) | Finger-worn nRF52832 research ring with MAX30102 PPG and BMA530 accelerometer, with firmware, app and power measurements. | GPL-3.0 | 21 |
| [LilyGO T-Watch](https://github.com/Xinyuan-LilyGO/TTGO_TWatch_Library) | Library, examples and schematics for LilyGO's ESP32 T-Watch family with BMA423 step counter and haptics. | MIT | 1.1k |
| [Glia stethoscope](https://github.com/GliaX/Stethoscope) | 3D-printed acoustic stethoscope costing a few dollars to make, with OpenSCAD sources, print files and a build manual. | TAPR-OHL-1.0 | 1k |

[See all 514 in Hardware](layers/hardware.md)

## Firmware

| Name | What it does | Licence | Stars |
| --- | --- | --- | ---: |
| [ZSWatch](https://github.com/ZSWatch/ZSWatch) | Open hardware and Zephyr firmware for an nRF5340 smartwatch with IMU, pressure, magnetometer and an optional heart-rate/SpO2 extension board. | GPL-3.0 | 3.5k |
| [InfiniTime](https://github.com/InfiniTimeOrg/InfiniTime) | Default open firmware for the PineTime (C++, FreeRTOS, LVGL, NimBLE); shares heart rate and steps over standard BLE and raw motion over its own service. | GPL-3.0 | 3.5k |
| [Espruino](https://github.com/espruino/Espruino) | JavaScript interpreter firmware behind Bangle.js; exposes heart rate, raw PPG, accelerometer, magnetometer, pressure and GPS to on-watch JavaScript. | MPL-2.0 | 3k |
| [Watchy](https://github.com/sqfmi/Watchy) | Arduino library and reference firmware for Watchy, the open ESP32 e-paper watch with a BMA423 accelerometer. | MIT | 2.9k |
| [PebbleOS](https://github.com/coredevices/PebbleOS) | Open-source Pebble operating system maintained by Core Devices; runs on the new Pebble 2 Duo, Time 2 and Round 2 and builds for the QEMU emulator. | Apache-2.0 | 1.6k |
| [Open-SmartWatch OS](https://github.com/Open-Smartwatch/open-smartwatch-os) | ESP32 firmware for the open Open-SmartWatch hardware, with drivers for BMA400/BMI270 motion, pressure, humidity, magnetometer and GPS. | GPL-3.0 | 1.1k |
| [AsteroidOS](https://github.com/AsteroidOS/asteroid) | Open Linux operating system (OpenEmbedded, Qt/QML) that replaces Wear OS on about 30 older watches; heart rate works on most of them. | GPL-2.0 | 1.1k |
| [wasp-os](https://github.com/wasp-os/wasp-os) | MicroPython-based watch firmware and development environment; apps are Python files that can read the heart-rate sensor and accelerometer. | GPL-3.0 | 949 |
| [ATC_RF03_Ring](https://github.com/atc1441/ATC_RF03_Ring) | Findings and custom firmware for the Colmi R02 and similar smart rings on the BlueX RF03 chip. | GPL-3.0 | 508 |
| [google/pebble (source release)](https://github.com/google/pebble) | Google's 2025 release of the original Pebble firmware source with proprietary parts removed; reference only, does not build as-is. | Apache-2.0 | 5k |
| [MCUboot](https://github.com/mcu-tools/mcuboot) | Secure bootloader for 32-bit microcontrollers used by Zephyr, Mynewt and InfiniTime watches. | Apache-2.0 | 2.2k |
| [pebble-firmware (Rebble)](https://github.com/pebble-dev/pebble-firmware) | Rebble's working fork of the released Pebble firmware source. | Apache-2.0 | 1.3k |
| [WatchX](https://github.com/FASTSHIFT/WatchX) (quiet) | Open-source DIY smartwatch built on the LVGL embedded GUI library, with hardware files. | GPL-3.0 | 915 |
| [ESP-Brookesia](https://github.com/espressif/esp-brookesia) | Espressif's human-machine-interface framework on LVGL, with a watch-style app launcher used by ESP32-S3 smartwatch builds. | Apache-2.0 | 872 |
| [Android DFU Library](https://github.com/nordicsemi/Android-DFU-Library) | Nordic's Android library and app for over-the-air firmware updates of nRF5x devices, used by watch companions. | BSD-3-Clause | 862 |

[See all 189 in Firmware](layers/firmware.md)

## Watch apps

| Name | What it does | Licence | Stars |
| --- | --- | --- | ---: |
| [Pebble mobile app and libpebble3](https://github.com/coredevices/mobileapp) | Open Kotlin Multiplatform Pebble app for Android and iOS; its libpebble3 module is a standalone library for the Pebble protocol and health sync. | GPL-3.0 | 972 |
| [RunnerUp](https://github.com/jonasoreland/runnerup) | Open Android run tracker with BLE and ANT+ heart-rate support and a Wear OS module. | GPL-3.0 | 971 |
| [connectiq-apps](https://github.com/garmin/connectiq-apps) | Garmin's official collection of open sample Connect IQ apps, data fields, barrels and watch faces. | Apache-2.0 | 599 |
| [BangleApps (app loader)](https://github.com/espruino/BangleApps) | Source of the Bangle.js app loader and all ~840 community apps, clocks and widgets; each app is a folder with metadata.json. | MIT | 582 |
| [Sensor Streamer for Wear OS](https://github.com/VimalMollyn/SensorStreamerWearOS) (quiet) | Streams IMU and audio from a Wear OS watch to a local UDP server for research. | unknown | 20 |
| [OpenSeizureDetector Android app](https://github.com/OpenSeizureDetector/Android_Pebble_SD) | Phone app that receives accelerometer and heart-rate streams from Garmin, PineTime, Bangle.js, Pebble and other watches and runs seizure detection. | GPL-3.0 | 17 |
| [Garmin_SD](https://github.com/OpenSeizureDetector/Garmin_SD) | Connect IQ app that samples the watch accelerometer and heart rate and sends them to the OpenSeizureDetector phone app. | GPL-3.0 | 16 |
| [Horologist](https://github.com/google/horologist) | Google libraries that fill common gaps when building Wear OS apps. | Apache-2.0 | 707 |
| [Cobble](https://github.com/pebble-dev/mobile-app) (archived) | Rebble's earlier open companion app for Pebble on Android and iOS. | Apache-2.0 | 662 |
| [Crystal watch face](https://github.com/warmsound/crystal-face) | Popular open Garmin watch face showing heart rate, steps and other health fields. | GPL-3.0 | 471 |
| [AmazMod](https://github.com/AmazMod/AmazMod) (archived) | Phone and watch app replacing notifications and adding features on Android-based Amazfit Pace, Stratos and Verge. | unknown | 400 |
| [GarminHomeAssistant](https://github.com/house-of-abbey/GarminHomeAssistant) | Connect IQ app that turns a Garmin watch into a Home Assistant remote. | MIT | 391 |
| [rebble-store](https://github.com/pebble-dev/rebble-store) (quiet) | Front end of the Rebble replacement Pebble app store. | MIT | 294 |
| [Mi Band 5 watchface editor](https://github.com/Johnson070/MiBand-5-watchface-editor) (archived) | Desktop editor for building Mi Band 5 and 6 watch faces. | GPL-2.0 | 288 |
| [InfiniLink](https://github.com/InfiniTimeOrg/InfiniLink) | Official iOS companion for InfiniTime: firmware updates, time sync, notifications, and reading heart rate and steps from a PineTime. | GPL-3.0 | 254 |

[See all 414 in Watch apps](layers/watch-apps.md)

## Device clients

| Name | What it does | Licence | Stars |
| --- | --- | --- | ---: |
| [openScale](https://github.com/oliexdev/openScale) | Open Android weight and body-composition tracker that reads dozens of Bluetooth scale models directly. | GPL-3.0 | 2.7k |
| [noop](https://github.com/ryanbr/noop) | Offline WHOOP companion app that pairs the strap over Bluetooth and keeps all data on the phone; the most active continuation of NOOP. | unknown | 2.5k |
| [edge](https://github.com/OpenStrap/edge) | Flutter app that drains a WHOOP strap over Bluetooth into local storage and computes workouts, sleep, recovery and strain without a subscription. | AGPL-3.0 | 1k |
| [free-sleep](https://github.com/throwaway31265/free-sleep) | Open app for jailbroken Eight Sleep Pod 3, 4 and 5 that controls the pod on your network and can compute heart rate, HRV and breathing from its sensors. | unknown | 1k |
| [open_oura](https://github.com/Th0rgal/open_oura) | Rust toolkit for Oura Gen 3/4/5 rings: reverse-engineered Bluetooth protocol, event decoders and data export without the Oura app. | MIT | 810 |
| [polar-ble-sdk](https://github.com/polarofficial/polar-ble-sdk) | Polar's official Android and iOS SDK for streaming heart rate, RR intervals, raw ECG, PPG, accelerometer and gyroscope from Polar sensors and watches. | unknown | 780 |
| [colmi_r02_client](https://github.com/tahnok/colmi_r02_client) | Offline Python client and protocol notes for Colmi R02-family rings: heart rate, SpO2, steps and raw accelerometer readings. | MIT | 674 |
| [openambit](https://github.com/openambitproject/openambit) (quiet) | Open replacement for Moveslink that downloads logs from Suunto Ambit watches over USB on Linux. | unknown | 286 |
| [openant](https://github.com/Tigge/openant) | Python ANT, ANT+ and ANT-FS library for USB ANT sticks. | MIT | 229 |
| [openwhoop](https://github.com/scandolo/openwhoop) | TypeScript WHOOP 4.0 client with the Bluetooth protocol, health algorithms and a CLI. | unknown | 2 |
| [Gadgetbridge-tools](https://codeberg.org/Freeyourgadget/Gadgetbridge-tools) | Gadgetbridge team scripts: Wireshark dissectors for Huami, Withings, Colmi and Polar H10 traffic, a Frida hook, Garmin firmware fetch, Health Connect dumper. | unknown |  |
| [GalaxyBudsClient](https://github.com/timschneeb/GalaxyBudsClient) | Desktop and Android manager for Samsung Galaxy Buds; its repo documents the RFCOMM protocol Gadgetbridge builds on. | GPL-3.0 | 5.4k |
| [goose](https://github.com/b-nnett/goose) (archived) | Swift proof of concept that read a WHOOP strap over Bluetooth; archived but widely forked as the base of later clients. | unknown | 2.7k |
| [pizero_bikecomputer](https://github.com/hishizuka/pizero_bikecomputer) | Open Raspberry Pi bike computer that records ANT+ and BLE sensors and GPS. | GPL-3.0 | 1.3k |
| [qdomyos-zwift](https://github.com/cagnulein/qdomyos-zwift) | Bridge app that reads many treadmills and bikes and rebroadcasts them as standard Bluetooth fitness devices. | GPL-3.0 | 942 |

[See all 393 in Device clients](layers/device-clients.md)

## Cloud and export clients

| Name | What it does | Licence | Stars |
| --- | --- | --- | ---: |
| [garmin-grafana](https://github.com/arpanghosh8453/garmin-grafana) | Docker service that pulls Garmin health data into InfluxDB with Grafana dashboards, including intraday heart rate and HRV. | BSD-3-Clause | 3.6k |
| [GarminDB](https://github.com/tcgoetz/GarminDB) | Downloads Garmin Connect data or copies FIT files off a watch over USB and parses them into SQLite databases. | GPL-2.0 | 3.4k |
| [python-garminconnect](https://github.com/cyberjunky/python-garminconnect) | Python wrapper for the unofficial Garmin Connect web API covering activities, daily health, sleep, HRV, body composition and more. | MIT | 3.3k |
| [stravalib](https://github.com/stravalib/stravalib) | Python client for the Strava v3 API. | Apache-2.0 | 1k |
| [python-fitparse](https://github.com/dtcooper/python-fitparse) | Python library for parsing FIT files. | MIT | 827 |
| [react-native-healthkit](https://github.com/kingstinct/react-native-healthkit) | HealthKit bindings for React Native with TypeScript types. | MIT | 722 |
| [withings-sync](https://github.com/jaroslawhartman/withings-sync) | Syncs Withings weight and body composition to Garmin Connect and TrainerRoad. | MIT | 705 |
| [huami-token](https://github.com/argrento/huami-token) | Script that logs in to Huami/Zepp servers to fetch a watch or band's Bluetooth auth key so open clients can pair. | MIT | 461 |
| [HCGateway](https://github.com/ShuchirJ/HCGateway) | Bridges Android Health Connect to a self-hosted REST API and database. | GPL-3.0 | 420 |
| [connect-personal-api-python](https://github.com/garmin/connect-personal-api-python) | Garmin's own Python client and CLI for the Garmin Connect Personal API. | Apache-2.0 | 136 |
| [Xiaomi Cloud Tokens Extractor](https://github.com/PiotrMachowski/Xiaomi-cloud-tokens-extractor) | Pulls device tokens and BLE encryption keys for all devices on a Xiaomi cloud account, which newer Xiaomi wearables need for Gadgetbridge. | MIT | 5k |
| [tapiriik](https://github.com/cpfair/tapiriik) (quiet) | Self-hostable service that keeps workouts in sync across Garmin Connect, Strava, TrainingPeaks, Polar and other fitness sites. | Apache-2.0 | 1.7k |
| [react-native-health](https://github.com/agencyenterprise/react-native-health) | React Native module that reads and writes Apple HealthKit data. | MIT | 1.2k |
| [fitbit-grafana](https://github.com/arpanghosh8453/fitbit-grafana) | Fetches Fitbit API data, including intraday heart rate, into InfluxDB for Grafana. | BSD-4-Clause | 932 |
| [garth](https://github.com/matin/garth) | Python Garmin SSO auth and Connect client that many tools relied on; now deprecated. | MIT | 821 |

[See all 716 in Cloud and export clients](layers/cloud-clients.md)

## Platforms

| Name | What it does | Licence | Stars |
| --- | --- | --- | ---: |
| [wger](https://github.com/wger-project/wger) | Self-hosted workout, nutrition and weight logger with an API; no direct wearable sync, but a common target for imports. | AGPL-3.0 | 7.4k |
| [Open Wearables](https://github.com/the-momentum/open-wearables) | Self-hosted service that pulls wearable clouds and phone health stores into one schema behind a REST API and an MCP server. | MIT | 2.9k |
| [Endurain](https://github.com/endurain-project/endurain) | Self-hosted fitness tracker that imports activities and health data from Garmin Connect, Strava and FIT/GPX/TCX files. | AGPL-3.0 | 2.5k |
| [GoldenCheetah](https://github.com/GoldenCheetah/GoldenCheetah) | Desktop training-analysis software that reads FIT and other files from most bike computers, watches and power meters. | GPL-3.0 | 2.3k |
| [HPI (Human Programming Interface)](https://github.com/karlicoss/HPI) | Python layer that turns personal exports, including some wearable and fitness sources, into one queryable interface. | MIT | 1.7k |
| [FitTrackee](https://github.com/SamR1/FitTrackee) | Self-hosted outdoor activity tracker importing GPX and FIT files. | AGPL-3.0 | 1.2k |
| [Metriport](https://github.com/metriport/metriport) | Open health data platform; its API package holds connectors for Fitbit, Garmin, Oura, WHOOP, Withings, Dexcom and Apple Health. | unknown | 804 |
| [Flutter health plugin](https://github.com/carp-dk/flutter-plugins) | CARP-maintained Flutter plugins, including the widely used health plugin for HealthKit and Health Connect. | unknown | 609 |
| [Shimmer (Open mHealth)](https://github.com/openmhealth/shimmer) (quiet) | Reads the Fitbit, Withings, Google Fit, iHealth, Misfit and RunKeeper APIs and normalises them to Open mHealth schemas. | Apache-2.0 | 462 |
| [Spezi](https://github.com/StanfordSpezi/Spezi) | Stanford modular Swift framework for building digital health and study apps. | MIT | 262 |
| [Beiwe backend](https://github.com/onnela-lab/beiwe-backend) | Server for the Beiwe digital phenotyping platform: study setup, encrypted upload and data access. | BSD-3-Clause | 77 |
| [RADAR-base pRMT Android](https://github.com/RADAR-base/radar-prmt-android) | Passive remote-monitoring Android app that streams phone sensors and Bluetooth wearables into a RADAR-base study server. | Apache-2.0 | 27 |
| [activitywatch](https://github.com/ActivityWatch/activitywatch) | Automated open-source time tracker for computers and phones; a quantified-self reference with watcher and importer plugins, not a wearable tool. | MPL-2.0 | 20k |
| [Workout.cool](https://github.com/Snouzy/workout-cool) | Open workout planning and logging web app. | MIT | 8.7k |
| [SparkyFitness](https://github.com/CodeWithCJ/SparkyFitness) | Self-hosted family tracker for food, exercise, water and health metrics with health-app sync. | unknown | 7k |

[See all 309 in Platforms](layers/platforms.md)

## Standards

| Name | What it does | Licence | Stars |
| --- | --- | --- | ---: |
| [wfdb-python](https://github.com/MIT-LCP/wfdb-python) | Python package for reading, writing and processing WFDB signals and annotations. | MIT | 864 |
| [Lab Streaming Layer](https://github.com/sccn/labstreaminglayer) | Network protocol and tools for streaming time-synchronised sensor data between devices, with many wearable apps. | unknown | 804 |
| [BIDS specification](https://github.com/bids-standard/bids-specification) | Brain Imaging Data Structure: folder and metadata conventions that now include motion and physiological recordings. | CC-BY-4.0 | 383 |
| [pyEDFlib](https://github.com/holgern/pyedflib) | Python library for reading and writing EDF, EDF+ and BDF files. | BSD-3-Clause | 248 |
| [FIT SDK for Python](https://github.com/garmin/fit-python-sdk) | Garmin's official Python decoder and encoder for FIT files. | proprietary | 174 |
| [XDF format](https://github.com/sccn/xdf) (quiet) | Extensible Data Format for multi-stream recordings with clock offsets, written by Lab Streaming Layer recorders. | BSD-2-Clause | 106 |
| [Open mHealth schemas](https://github.com/openmhealth/schemas) | JSON schemas for common health data points (heart rate, steps, sleep, blood pressure) that became the basis of IEEE 1752.1. | Apache-2.0 | 82 |
| [hapi-fhir](https://github.com/hapifhir/hapi-fhir) | Java API and server for HL7 FHIR. | Apache-2.0 | 2.5k |
| [pingouin](https://github.com/raphaelvallat/pingouin) | General Python statistics package whose functions include Bland-Altman plots, handy for device agreement work. | GPL-3.0 | 1.9k |
| [nRF Toolbox (Android)](https://github.com/nordicsemi/Android-nRF-Toolbox) | Nordic app that talks to standard Bluetooth health and fitness services: heart rate, glucose, CGM, blood pressure and more. | BSD-3-Clause | 1.2k |
| [gpxpy](https://github.com/tkrajina/gpxpy) | Python GPX parser and generator. | Apache-2.0 | 1.1k |
| [OMOP Common Data Model](https://github.com/OHDSI/CommonDataModel) | OHDSI's common model for observational health data; wearable data has no dedicated convention and goes in measurement tables. | unknown | 1.1k |
| [android-fhir](https://github.com/ohs-foundation/android-fhir) | Android FHIR SDK for offline-first health apps. | Apache-2.0 | 613 |
| [FIT SDK for JavaScript](https://github.com/garmin/fit-javascript-sdk) | Garmin's official JavaScript decoder and encoder for FIT files. | proprietary | 81 |
| [kotlin-fhir](https://github.com/ohs-foundation/kotlin-fhir) | Kotlin Multiplatform implementation of the HL7 FHIR data model. | Apache-2.0 | 72 |

[See all 242 in Standards](layers/standards.md)

## Algorithms

| Name | What it does | Licence | Stars |
| --- | --- | --- | ---: |
| [NeuroKit](https://github.com/neuropsychology/NeuroKit) | Python toolbox that cleans ECG, PPG, EDA, respiration and EMG, finds peaks, corrects artefacts and computes HRV and other indices. | MIT | 2.5k |
| [heartrate_analysis_python](https://github.com/paulvangentcom/heartrate_analysis_python) | HeartPy: Python heart rate analysis for noisy PPG and ECG, with peak detection, rejection of bad segments and HRV output. | MIT | 1.2k |
| [yasa](https://github.com/raphaelvallat/yasa) | Python package for sleep staging and analysis; its automatic stager also accepts ECG/heart features alongside EEG. | BSD-3-Clause | 605 |
| [hrv-analysis](https://github.com/Aura-healthcare/hrv-analysis) | Python package that cleans RR-interval series and computes time, frequency, geometric and nonlinear HRV indices. | GPL-3.0 | 467 |
| [sleep_classifiers](https://github.com/ojwalch/sleep_classifiers) | Classifies sleep/wake and stages from Apple Watch acceleration and heart rate, with the study pipeline and features. | unknown | 229 |
| [pyActigraphy](https://github.com/ghammad/pyActigraphy) | Python package for actigraphy: reading many device formats, rest-activity rhythm metrics, sleep scoring (Cole-Kripke, Sadeh, others) and masking. | GPL-3.0 | 170 |
| [GGIR](https://github.com/wadpac/GGIR) | R package that turns raw wrist or hip accelerometer files into calibrated activity, sleep, non-wear and circadian summaries per day and person. | Apache-2.0 | 152 |
| [sleepecg](https://github.com/cbrnr/sleepecg) | Python package for fast heartbeat detection and sleep staging from ECG, with pretrained classifiers. | BSD-3-Clause | 144 |
| [scikit-digital-health](https://github.com/pfizer-opensource/scikit-digital-health) | Python package for inertial wearable data: reading, wear detection, activity, gait, sit-to-stand and sleep endpoints in pipelines. | MIT | 114 |
| [GODA_pyPPG](https://github.com/godamartonaron/GODA_pyPPG) | pyPPG: Python toolbox for PPG preprocessing, beat detection, fiducial points and a large set of pulse-wave biomarkers. | unknown | 79 |
| [mobgap](https://github.com/mobilise-d/mobgap) | Mobilise-D Python toolbox for real-world gait from a lower-back IMU: gait sequences, steps, cadence, stride length and walking speed. | Apache-2.0 | 65 |
| [asleep](https://github.com/OxWearables/asleep) | Python sleep classifier for raw wrist accelerometry: non-wear, sleep window and sleep stage estimates with pretrained weights. | unknown | 63 |
| [stepcount](https://github.com/OxWearables/stepcount) | Step counter for raw wrist accelerometer data using a self-supervised network plus peak detection, with daily step summaries. | proprietary | 57 |
| [actipy](https://github.com/OxWearables/actipy) | Python toolkit to read and preprocess raw accelerometer files: calibration, non-wear detection, resampling and filtering. | unknown | 34 |
| [circadian](https://github.com/Arcascope/circadian) | Python tools to simulate and analyse human circadian rhythms from light and activity, including the Hannay model. | MIT | 18 |

[See all 749 in Algorithms](layers/algorithms.md)

## Models

| Name | What it does | Licence | Stars |
| --- | --- | --- | ---: |
| [OpenTSLM](https://github.com/OpenTSLM/OpenTSLM) | Time-series language models (soft-prompt and Flamingo variants on Llama 3.2 and Gemma 3) that reason in text over ECG, accelerometer HAR and sleep signals. | MIT | 1.3k |
| [MOMENT](https://github.com/moment-timeseries-foundation-model/moment) | Open family of time-series foundation models (small, base, large) for forecasting, classification, anomaly detection and imputation. | MIT | 890 |
| [SleepFM (clinical)](https://github.com/zou-group/sleepfm-clinical) | Multimodal polysomnography foundation model with base, disease-prediction and sleep-staging checkpoints in the repository. | CC-BY-NC-4.0 | 745 |
| [ECG-FM](https://github.com/bowang-lab/ecg-fm) | wav2vec-style ECG foundation model (about 91M parameters) pretrained on MIMIC-IV-ECG and PhysioNet 2021; pretrained and fine-tuned checkpoints. | MIT | 331 |
| [PaPaGei](https://github.com/Nokia-Bell-Labs/papagei-foundation-model) (archived) | Pretrained PPG encoders (PaPaGei-P and -S) that turn short optical pulse segments into embeddings for downstream health tasks. | BSD-3-Clause | 180 |
| [ssl-wearables (HARNet)](https://github.com/OxWearables/ssl-wearables) (quiet) | Self-supervised ResNet for wrist accelerometry pretrained on 700,000 UK Biobank person-days; loads by torch.hub at 30 Hz. | proprietary | 174 |
| [Pulse-PPG](https://github.com/maxxu05/pulseppg) | PPG foundation model pretrained on raw wrist PPG collected in the field rather than the clinic, with weights and evaluation code. | MIT | 85 |
| [NormWear](https://github.com/Mobile-Sensing-and-UbiComp-Laboratory/NormWear) | Foundation model for multichannel wearable signals (PPG, ECG, EDA, accelerometer and more) with zero-shot and embedding APIs. | Apache-2.0 | 72 |
| [UniMTS](https://github.com/xiyuanzh/UniMTS) (quiet) | Motion time-series model pretrained by aligning simulated IMU from motion-capture with text, for zero-shot activity recognition at any body position. | Apache-2.0 | 45 |
| [Pretrained Actigraphy Transformer (PAT)](https://github.com/njacobsonlab/Pretrained-Actigraphy-Transformer) | Transformer pretrained on week-long minute-level NHANES actigraphy; small, medium and large Keras weights for mental-health and other tasks. | CC-BY-4.0 | 26 |
| [TimesFM](https://github.com/google-research/timesfm) | Google's decoder-only forecasting foundation model; Apache-2.0 weights up to 2.5, version 3.0 weights under different terms. | mixed | 36k |
| [Chronos](https://github.com/amazon-science/chronos-forecasting) | Amazon's pretrained forecasting models (Chronos, Chronos-Bolt, Chronos-2) with Apache-2.0 weights. | Apache-2.0 | 6.5k |
| [Moirai (uni2ts)](https://github.com/SalesforceAIResearch/uni2ts) | Salesforce's universal forecasting models; one of three foundation models tested on consumer-wearable HRV forecasting. | mixed | 1.6k |
| [braindecode pretrained models](https://github.com/braindecode/braindecode) | Deep-learning library for EEG, ECG and EMG that hosts ready-to-load pretrained biosignal models (BIOT, SleepFM, CBraMod, TinyMyo and more). | BSD-3-Clause | 1.4k |
| [Universal Brain Model](https://github.com/facebookresearch/universal-brain) | One foundation model across EEG, MEG, iEEG, fMRI and fNIRS from Meta, in four sizes. | mixed | 983 |

[See all 189 in Models](layers/models.md)

## Datasets

| Name | What it does | Licence | Stars |
| --- | --- | --- | ---: |
| [Aurora-BP](https://zenodo.org/records/19099166) | Wearable tonometry, PPG and ECG with reference cuff readings in lab and ambulatory settings, for cuffless BP research. | unknown |  |
| [Capture-24](https://ora.ox.ac.uk/objects/uuid:99d7c092-d865-4a19-b096-cc16440cd001) | About 24 hours of Axivity AX3 wrist accelerometry from each of 151 adults, labelled from wearable cameras and sleep diaries. | CC-BY-4.0 |  |
| [DREAMT](https://physionet.org/content/dreamt/2.2.0) | Empatica E4 wrist signals recorded overnight alongside clinical polysomnography in 100 sleep-clinic patients, for wearable sleep staging. | proprietary, registration |  |
| [GalaxyPPG](https://zenodo.org/records/14635823) | Galaxy Watch 5 and Empatica E4 wrist PPG with chest ECG from 24 people in semi-naturalistic settings. | CC-BY-4.0 |  |
| [LifeSnaps](https://zenodo.org/record/7229547) | Over four months of Fitbit Sense data, validated surveys and ecological momentary assessments from people across several European countries. | CC-BY-4.0 |  |
| [mcPHASES](https://physionet.org/content/mcphases/1.0.1) | Fitbit Sense data, Dexcom G6 glucose and daily urine hormone tests from 42 menstruating young adults over two 3-month spans. | proprietary, credentialed |  |
| [MESA Sleep](https://sleepdata.org/datasets/mesa) | Home polysomnography plus 7-day wrist actigraphy from a multi-ethnic US cohort, the usual base for actigraphy sleep models. | proprietary, application |  |
| [NHANES 2011-2012 raw 80 Hz wrist accelerometry (PAX80_G)](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2011/DataFiles/PAX80_G.htm) | Raw 80 Hz triaxial ActiGraph GT3X+ wrist data for 24 hours a day over 7 days from a US national sample, with minute summaries. | unknown |  |
| [NHANES 2013-2014 raw 80 Hz wrist accelerometry (PAX80_H)](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2013/DataFiles/PAX80_H.htm) | Raw 80 Hz ActiGraph GT3X+ wrist data over 7 days from the 2013-2014 US survey sample, linked to clinical and lab measures. | unknown |  |
| [OpenMyHeartCounts (OpenMHC)](https://dataverse.harvard.edu/citation?persistentId=doi:10.7910/DVN/XNBITM) | Minute-level Apple HealthKit phone and watch data from 11,894 My Heart Counts participants, as daily 19-channel matrices with health labels. | proprietary, registration |  |
| [PMData](https://datasets.simula.no/pmdata) | Five months of Fitbit Versa 2 data with sports logs and wellness reports from 16 people. | CC-BY-4.0 |  |
| [PPG-DaLiA](https://archive.ics.uci.edu/dataset/495/ppg+dalia) | Empatica E4 wrist PPG and motion with chest ECG from 15 people during daily-life activities, the standard set for motion-robust heart rate. | CC-BY-4.0 |  |
| [Sleep-Accel (Walch 2019)](https://physionet.org/content/sleep-accel/1.0.0) | Apple Watch motion and heart rate from 31 people, scored against a night of lab polysomnography. | ODC-By-1.0 |  |
| [WESAD](https://archive.ics.uci.edu/dataset/465/wesad+wearable+stress+and+affect+detection) | Empatica E4 wrist and RespiBAN chest signals from 15 people through baseline, stress (TSST) and amusement, the standard wearable stress benchmark. | CC-BY-4.0 |  |
| [WildPPG](https://siplab.org/projects/WildPPG) | Long outdoor recordings of 3-colour PPG, motion, temperature and altitude at head, sternum, wrist and ankle, with ECG reference, 16 people. | CC-BY-NC-SA-4.0 |  |

[See all 1024 in Datasets](layers/datasets.md)

## Benchmarks

| Name | What it does | Licence | Stars |
| --- | --- | --- | ---: |
| [GLOBEM](https://github.com/UW-EXP/GLOBEM) (quiet) | Platform and multi-year phone plus Fitbit data testing whether depression-detection models generalise across years and cohorts; reimplements published methods. | Apache-2.0, credentialed | 352 |
| [OpenMHC](https://github.com/AshleyLab/OpenMHC) | Benchmark and leaderboard for wearable foundation models on My Heart Counts HealthKit data: outcome prediction, imputation and forecasting tracks. | mixed, application | 119 |
| [wear](https://github.com/mariusbock/wear) | WEAR: outdoor sports dataset for wearable and egocentric activity recognition with baselines. | unknown | 30 |
| [PulseImpute](https://github.com/rehg-lab/pulseimpute) (quiet) | Benchmark for filling gaps in ECG and PPG using missingness patterns taken from real mobile-health recordings; data scripts and checkpoints. | MIT | 29 |
| [WearableQA](https://github.com/facebookresearch/WearableQA) | 4,084 ten-option questions over up to 500 days of real wearable data, blood biomarkers and demographics for 200 users, testing data and health reasoning. | CC-BY-NC-4.0 | 27 |
| [moabb](https://github.com/NeuroTechX/moabb) | Benchmark and dataset collection for brain-computer interface algorithms. | BSD-3-Clause | 1.1k |
| [ecg_ptbxl_benchmarking](https://github.com/helme/ecg_ptbxl_benchmarking) | Benchmarks of deep learning ECG analysis on the PTB-XL dataset. | GPL-3.0 | 326 |
| [Health Agent Environment (HAEnv)](https://github.com/thetahealth/Health-Agent-Environment) | Synthetic longitudinal patients (labs, meds, home and wearable streams) with code-derived gold answers and a published results board for health agents. | MIT | 326 |
| [AdaTime](https://github.com/emadeldeen24/AdaTime) (quiet) | Benchmark suite for domain adaptation on time series including human activity data. | MIT | 242 |
| [SLEEPYLAND](https://github.com/biomedical-signal-processing/sleepyland) | Sleep-staging evaluation framework with pretrained models and one protocol across many PSG datasets, in- and out-of-domain, shipped in Docker. | MIT | 54 |
| [ECG-Bench](https://github.com/willxxy/ECG-Bench) (archived) | Benchmark framework for generative ECG-language models. | MIT | 50 |
| [MoveBench](https://github.com/Keep-Tech/MoveBench) | Chinese benchmark of LLMs as sports and health coaches: training-plan generation, sports-data analysis and knowledge questions, with a leaderboard. | unknown | 49 |
| [eval_ssl_ssc](https://github.com/emadeldeen24/eval_ssl_ssc) (quiet) | Code comparing self-supervised methods for sleep staging from single-channel EEG when only few labelled nights exist. | MIT | 46 |
| [egoEMOTION](https://github.com/eth-siplab/egoEMOTION) | Code for egoEMOTION: egocentric vision and physiological signals for emotion recognition. | unknown | 33 |
| [biodg](https://github.com/aristotelisballas/biodg) | BioDG: framework to evaluate domain generalisation on biosignals. | Apache-2.0 | 27 |

[See all 79 in Benchmarks](layers/benchmarks.md)

## AI connectors

| Name | What it does | Licence | Stars |
| --- | --- | --- | ---: |
| [open-health](https://github.com/OpenHealthForAll/open-health) | Health assistant app that parses records and wearable exports and answers questions with an LLM. | AGPL-3.0 | 4k |
| [garmin_mcp](https://github.com/Taxuspt/garmin_mcp) | The most widely used Garmin MCP server, with tools for activities, health metrics, sleep and workouts. | MIT | 1.6k |
| [apple-health-mcp](https://github.com/neiltron/apple-health-mcp) | Local MCP server that loads an Apple Health export and answers questions about sleep, workouts and heart data. | MIT | 580 |
| [strava-mcp](https://github.com/r-huijts/strava-mcp) | The most widely used Strava MCP server. | MIT | 511 |
| [intervals-mcp-server](https://github.com/mvilanova/intervals-mcp-server) | The most widely used intervals.icu MCP server, for Claude and ChatGPT. | GPL-3.0 | 402 |
| [apple-health-mcp-server](https://github.com/the-momentum/apple-health-mcp-server) | MCP server that queries an Apple Health XML export with DuckDB; from the team behind Open Wearables. | MIT | 292 |
| [whoop-mcp](https://github.com/shashankswe2020-ux/whoop-mcp) | Read-only WHOOP MCP server for recovery, sleep, HRV, strain and workouts in Claude, Codex and Copilot. | MIT | 188 |
| [MCP-oura](https://github.com/YuzeHao2023/MCP-oura) | MCP server for the Oura API. | MIT | 116 |
| [COROS-MCP](https://github.com/coroslab/COROS-MCP) | COROS's official MCP server and agent skills, hosted by COROS for its users' training and health data. | unknown | 94 |
| [garmin-personal-mcp](https://github.com/Mason-Levyy/garmin-personal-mcp) | MCP server on Garmin's official Personal API for sleep, HRV, Body Battery and activities. | MIT | 91 |
| [WellAlly-health](https://github.com/huifer/WellAlly-health) | AI health assistant that reads health records and data in plain language. | MIT | 974 |
| [hevy-mcp](https://github.com/chrisdoc/hevy-mcp) | MCP server that manages Hevy workouts, routines, folders and exercise templates. | MIT | 560 |
| [visionclaude](https://github.com/mrdulasolutions/visionclaude) | Local MCP server that streams the camera and microphone of Meta Ray-Ban glasses or an iPhone into a Claude session. | MIT | 289 |
| [trainingpeaks-mcp](https://github.com/JamsusMaximus/trainingpeaks-mcp) | TrainingPeaks MCP server that needs no API approval and works with any account. | MIT | 212 |
| [garmin-connect-mcp](https://github.com/Nicolasvegam/garmin-connect-mcp) | MCP server with 61 Garmin Connect tools for health, fitness and activity data. | unknown | 193 |

[See all 704 in AI connectors](layers/connectors.md)

## Glucose

| Name | What it does | Licence | Stars |
| --- | --- | --- | ---: |
| [cgm-remote-monitor](https://github.com/nightscout/cgm-remote-monitor) | Self-hosted Nightscout server that stores CGM, pump and treatment data and serves the REST API most open diabetes tools read and write. | AGPL-3.0 | 2.9k |
| [xDrip](https://github.com/NightscoutFoundation/xDrip) | xDrip+: Android CGM app that reads Dexcom, Libre and other sensors directly or from vendor apps, alarms, and uploads to Nightscout. | GPL-3.0 | 1.8k |
| [Loop](https://github.com/LoopKit/Loop) | Loop: iOS automated insulin delivery app built on LoopKit. | unknown | 1.8k |
| [AndroidAPS](https://github.com/nightscout/AndroidAPS) | AndroidAPS: Android closed-loop app running the OpenAPS algorithm with drivers for many pumps and CGM inputs. | AGPL-3.0 | 1.3k |
| [Juggluco](https://github.com/j-kaltes/Juggluco) | Android and Wear OS app reading Libre 2/3, Dexcom G7/ONE+, Sibionics, CareSens Air, Accu-Chek SmartGuide and Aidex sensors over Bluetooth. | GPL-3.0 | 490 |
| [oref0](https://github.com/openaps/oref0) | oref0/oref1: the OpenAPS reference dosing algorithm and tools, reused by AndroidAPS, Trio and iAPS. | MIT | 489 |
| [xdripswift](https://github.com/JohanDegraeve/xdripswift) | xDrip4iOS: iPhone and Apple Watch app that connects to Dexcom and Libre sensors or follows Nightscout and LibreLinkUp, with alarms. | GPL-3.0 | 469 |
| [Trio](https://github.com/nightscout/Trio) | Trio: iOS automated insulin delivery app using the OpenAPS algorithm with adaptations. | MIT | 440 |
| [GlucoseDirect](https://github.com/creepymonster/GlucoseDirect) | Swift iPhone app for FreeStyle Libre: direct Libre 2 EU Bluetooth, Libre 1 via Bubble transmitter, Libre 3 via LibreLinkUp. | MIT | 423 |
| [simglucose](https://github.com/jxx123/simglucose) | Python type 1 diabetes simulator based on the UVA/Padova model, built for reinforcement learning. | MIT | 360 |
| [Spike](https://github.com/SpikeApp/Spike) (quiet) | iOS CGM app that read Dexcom transmitters and Libre transmitter bridges directly and uploaded to Nightscout. | GPL-3.0 | 322 |
| [pydexcom](https://github.com/gagebenne/pydexcom) | Python client for Dexcom Share, the follower cloud, returning current and recent glucose readings. | MIT | 264 |
| [openaps](https://github.com/openaps/openaps) | Original OpenAPS toolkit for building a DIY closed loop on a small computer; deprecated in favour of oref0 setup. | MIT | 478 |
| [LoopKit](https://github.com/LoopKit/LoopKit) | Set of iOS frameworks for building closed-loop insulin delivery apps. | MIT | 425 |
| [GlucoFlow](https://github.com/OliverDOU776/Few-step-probabilistic-glucose-forecasting-from-continuous-glucose-monitoring-and-meal-images) | Research code for probabilistic glucose forecasting from CGM readings and meal images. | unknown | 398 |

[See all 752 in Glucose](layers/glucose.md)

## Adjacent sensing

| Name | What it does | Licence | Stars |
| --- | --- | --- | ---: |
| [LibrePods](https://github.com/librepods-org/librepods) | Implements Apple's AirPods protocol on Android and Linux, including hearing-aid and transparency settings from an audiogram. | GPL-3.0 | 31k |
| [Omi](https://github.com/BasedHardware/omi) | Open-source AI wearable platform: pendant hardware, firmware, phone app and backend that capture and transcribe conversations. | MIT | 14k |
| [MNE-Python](https://github.com/mne-tools/mne-python) | The standard Python toolkit for EEG and MEG analysis that most headband tools build on. | BSD-3-Clause | 3.6k |
| [MentraOS](https://github.com/Mentra-Community/MentraOS) | Open smart-glasses operating system and app platform running on several brands of glasses. | Apache-2.0 | 2.5k |
| [BrainFlow](https://github.com/brainflow-dev/brainflow) | One API in many languages for reading raw EEG, EMG, ECG, PPG and motion from Muse, OpenBCI, Neurosity, BrainBit, Unicorn, EmotiBit and more. | MIT | 1.8k |
| [rPPG-Toolbox](https://github.com/ubicomplab/rPPG-Toolbox) | Deep-learning and classic toolbox for training and testing camera-based pulse and breathing models on public datasets. | unknown | 1.3k |
| [OpenBCI GUI](https://github.com/OpenBCI/OpenBCI_GUI) | Desktop app that records and streams Cyton and Ganglion EEG, EMG and ECG, with LSL, OSC and UDP outputs. | MIT | 992 |
| [muse-lsl](https://github.com/alexandrebarachant/muse-lsl) | Python tool that streams raw EEG, PPG and motion from Muse headbands into Lab Streaming Layer over Bluetooth. | BSD-3-Clause | 791 |
| [Tympan Library](https://github.com/Tympan/Tympan_Library) | Arduino/Teensy audio library for the Tympan open hearing aid: filters, compression, feedback cancellation and app control. | MIT | 155 |
| [OpenGlass](https://github.com/BasedHardware/OpenGlass) | Turns ordinary glasses into AI smart glasses with a clip-on camera board and app. | MIT | 4.3k |
| [ADeus](https://github.com/adamcohenhillel/ADeus) (quiet) | Open-source AI wearable that records what you hear and say, transcribes it and stores it in your own backend. | unknown | 3.4k |
| [arl-eegmodels](https://github.com/vlawhern/arl-eegmodels) (quiet) | Collection of convolutional networks for EEG from the Army Research Lab. | unknown | 1.6k |
| [awesome-bci](https://github.com/NeuroTechX/awesome-bci) | Community list of BCI hardware, software, datasets and courses. | unknown | 1.6k |
| [Open Source Smart Glasses](https://github.com/Mentra-Community/OpenSourceSmartGlasses) (quiet) | Open hardware design for all-day-wearable smart glasses. | MIT | 1.3k |
| [fieldtrip](https://github.com/fieldtrip/fieldtrip) | MATLAB toolbox for EEG, MEG and iEEG analysis. | GPL-3.0 | 994 |

[See all 494 in Adjacent sensing](layers/adjacent.md)

## Learning

| Name | What it does | Licence | Stars |
| --- | --- | --- | ---: |
| [Bleak](https://github.com/hbldh/bleak) | Cross-platform async Python BLE client; the usual base for scripts that probe and read wearables. | MIT | 2.6k |
| [nRF Connect for Android (docs and tracker)](https://github.com/nordicsemi/Android-nRF-Connect) | Documentation for Nordic's nRF Connect app, the common tool for scanning a wearable's services and poking characteristics. | unknown | 1.7k |
| [BLE CTF](https://github.com/hackgnar/ble_ctf) | Capture-the-flag on an ESP32 that teaches BLE GATT reading, writing and notification skills. | unknown | 796 |
| [awesome-sensor-logger](https://github.com/tszheichoi/awesome-sensor-logger) | Docs, tools and sample code for the Sensor Logger app, whose Apple Watch and Wear OS companions log heart rate and wrist motion. | MIT | 398 |
| [Android health samples](https://github.com/android/health-samples) | Google's samples for Health Services on Wear OS and Health Connect, including exercise and passive heart-rate data. | Apache-2.0 | 349 |
| [nRF5x device reverse engineering](https://github.com/curtpw/nRF5x-device-reverse-engineering) (quiet) | Pinouts and notes for nRF51/nRF52 fitness trackers and watches, reused as cheap wearable dev boards. | unknown | 280 |
| [Reverse engineering WHOOP 4.0 for fun and freedom](https://github.com/bWanShiTong/reverse-engineering-whoop-post) (quiet) | Step-by-step account of decoding the WHOOP 4.0 strap's BLE protocol: service discovery, Wireshark captures, CRC search and command packets. | unknown | 256 |
| [WatchWitch](https://github.com/seemoo-lab/watchwitch) | Android app implementing the reverse-engineered Apple Watch protocols so a watch can work with Android, including health data. | GPL-3.0 | 141 |
| [colmi-docs](https://github.com/Puxtril/colmi-docs) | Community documentation of Colmi smart devices and their Bluetooth protocols. | unknown | 106 |
| [InfiniTime BLE services doc](https://github.com/InfiniTimeOrg/InfiniTime/blob/main/doc/ble.md) | Lists every BLE service and characteristic InfiniTime exposes (heart rate, motion, music, navigation, file system) for anyone writing a companion. | GPL-3.0 |  |
| [Ghidra](https://github.com/NationalSecurityAgency/ghidra) | Reverse engineering suite used on wearable firmware dumps and native companion-app libraries. | Apache-2.0 | 103k |
| [jadx](https://github.com/skylot/jadx) | Android DEX-to-Java decompiler, the standard way to read a wearable companion app's protocol code. | Apache-2.0 | 52k |
| [bettercap](https://github.com/bettercap/bettercap) | Network recon and MITM tool with a BLE module for enumerating and writing GATT characteristics. | GPL-3.0 | 20k |
| [react-native-ble-plx](https://github.com/dotintent/react-native-ble-plx) | React Native BLE library behind several open wearable companion apps. | Apache-2.0 | 3.4k |
| [Nordic Android BLE Library](https://github.com/nordicsemi/Android-BLE-Library) | Android BLE library that handles queues and bonding, used by many open companion apps. | BSD-3-Clause | 2.4k |

[See all 439 in Learning](layers/learning.md)

## Other indexes

| Name | What it does | Licence | Stars |
| --- | --- | --- | ---: |
| [awesome-quantified-self](https://github.com/woop/awesome-quantified-self) | Long-running list of self-tracking apps, devices, wearables and platforms, mostly commercial products. | unknown | 2.8k |
| [awesome-garmin](https://github.com/bombsimon/awesome-garmin) | Large list of Garmin Connect IQ watch faces, data fields, widgets, device apps and tools, with stars and update dates. | WTFPL | 402 |
| [Awesome-Human-Activity-Recognition](https://github.com/haoranD/Awesome-Human-Activity-Recognition) (quiet) | List of IMU-based human activity recognition papers, code and datasets. | MIT | 345 |
| [Awesome-CGM](https://github.com/IrinaStatsLab/Awesome-CGM) | A maintained list of public continuous glucose monitoring datasets with access notes and processing code. | MIT | 248 |
| [Awesome-Biosignal-Foundation-Model](https://github.com/guxiao0822/Awesome-Biosignal-Foundation-Model) | List of foundation models, datasets and tools for biosignals (ECG, EEG, PPG). | unknown | 152 |
| [awesome-pinetime](https://github.com/sethitow/awesome-pinetime) (quiet) | List of PineTime projects. | MIT | 102 |
| [awesome-ppg](https://github.com/mintisan/awesome-ppg) | Collection of PPG libraries, datasets and tutorials. | unknown | 95 |
| [awesome-wearable-ai](https://github.com/ZipengWu365/awesome-wearable-ai) | Machine-readable atlas of wearable AI papers, models, datasets and digital measures. | MIT | 1 |
| [Wearipedia device data](https://github.com/Stanford-Health/wearipedia-data) | JSON of the Wearipedia device catalogue: what each consumer wearable measures, how data can be exported and its privacy terms. | MIT | 1 |
| [OWEAR](https://www.owear.org) | Open Wearables Initiative hub indexing open algorithms and data sets for sensor-based health measures in clinical research. | docs-only |  |
| [awesome-selfhosted](https://github.com/awesome-selfhosted/awesome-selfhosted) | Giant self-hosted software list; only its Health and Fitness section (seven entries) is relevant here. | unknown | 345k |
| [awesome-healthcare](https://github.com/kakoni/awesome-healthcare) | Large list of open-source healthcare software; mostly clinical systems, with a few device and signal tools. | CC0-1.0 | 4.1k |
| [Awesome-TimeSeries-SpatioTemporal-LM-LLM](https://github.com/qingsongedu/Awesome-TimeSeries-SpatioTemporal-LM-LLM) | Large list of language and foundation models for time series and spatio-temporal data, companion to a survey; includes some health-sensing work. | unknown | 1.2k |
| [awesome-open-hardware](https://github.com/delftopenhardware/awesome-open-hardware) | General open-hardware list; no wearable section found. | CC0-1.0 | 1.1k |
| [ElectrophysiologyData](https://github.com/openlists/ElectrophysiologyData) | List of openly available electrophysiology datasets. | unknown | 554 |

[See all 72 in Other indexes](layers/indexes.md)

<!-- END GENERATED -->

## Reading an entry

- **Licence** is the SPDX id when the project states one. `unknown` means no licence was found,
  which usually means you cannot legally reuse it; check before you build on it.
- **archived** means the repository is read-only. **quiet** means no push in over two years.
- Datasets, vendor documentation and standards that need registration, credentials, an application
  or payment say so in the licence column.
- A listing is not an endorsement. Many health projects here are unvalidated, and nothing in this
  index is medical advice.

## Contributing

Every entry is one line in a data file under [`data/`](data), and the pages are generated from
those files. To add or correct something, edit the data and run the checks; see
[CONTRIBUTING.md](CONTRIBUTING.md).

Corrections are as welcome as additions: a wrong licence, a dead project, a device route that
stopped working.

## How this was compiled

The first version was compiled on 2026-12-10 by automated research agents working through code
hosts, package registries, dataset repositories, standards bodies and existing lists. Every link
in that scan was opened that day by the agent that added it.

A second pass the same day merged about 1,700 entries from the [selftrials](https://selftrials.com)
catalogue of personal health tools and datasets. Those entries were chosen and described from
their catalogue summaries, without opening each page, so they are the least checked part of the
index; their `source` field reads `selftrials-catalogue`. Repositories among them with almost no
use were left out.

A third pass the same day tried to disprove every claim in [GAPS.md](GAPS.md) by searching for
the thing each one said did not exist. It corrected most of them and added about 115 entries; their
`source` field reads `verification-scan`.

All links were then checked by script. 78 outside GitHub refuse scripted requests or returned an
error and stay listed unverified; four of those are vendor connector addresses that answer only to
a connector client. No person has yet reviewed every entry. Descriptions were written for this
index, not copied.

It will contain mistakes: a project filed under the wrong layer, a description that misses the
point, a device capability inferred from documentation and never tested on the device. Device
capabilities for Gadgetbridge come from its device list and source code. [GAPS.md](GAPS.md) ends
with what the scan could not reach.

Thanks to the lists this index learned from, all linked in [Other indexes](layers/indexes.md), and
above all to [Gadgetbridge](https://gadgetbridge.org), whose device documentation makes the device
table possible.

## Licence

The index (data files and generated pages) is released under [CC0 1.0](LICENSE). Each project
listed keeps its own licence.

Maintained alongside [selftrials](https://selftrials.com).
