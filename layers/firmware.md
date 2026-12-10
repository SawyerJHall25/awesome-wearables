# Firmware

Open firmware and operating systems that run on the wearable itself.

189 projects in 26 groups. Generated from [`data/projects/firmware.jsonl`](../data/projects/firmware.jsonl); to add one, see [CONTRIBUTING](../CONTRIBUTING.md). [Back to the index](../README.md).

[ESP32 and DIY watches](#esp32-and-diy-watches) · [Bootloaders and DFU](#bootloaders-and-dfu) · [Other watch firmware](#other-watch-firmware) · [PineTime alternative firmware](#pinetime-alternative-firmware) · [PineTime / InfiniTime](#pinetime--infinitime) · [Watchy](#watchy) · [AsteroidOS](#asteroidos) · [Cheap band and clone firmware](#cheap-band-and-clone-firmware) · [LilyGO T-Watch](#lilygo-t-watch) · [Pebble](#pebble) · [Huami / Zepp](#huami--zepp) · [Bangle.js / Espruino](#banglejs--espruino) · [nRF52 and Zephyr watches](#nrf52-and-zephyr-watches) · [Smart rings](#smart-rings) · [Xiaomi Vela and Mi Band](#xiaomi-vela-and-mi-band) · [Linux on watches](#linux-on-watches) · [LVGL watch UI](#lvgl-watch-ui) · [Sensor Watch](#sensor-watch) · [Casio F91 Kepler](#casio-f91-kepler) · [Glasses](#glasses) · [Open-SmartWatch](#open-smartwatch) · [SMA](#sma) · [Smart scales](#smart-scales) · [wasp-os](#wasp-os) · [Wearable connectivity](#wearable-connectivity) · [ZSWatch](#zswatch)

## ESP32 and DIY watches

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [WatchX](https://github.com/FASTSHIFT/WatchX) (quiet) | Open-source DIY smartwatch built on the LVGL embedded GUI library, with hardware files. | WatchX | GPL-3.0 | 915 | 2021-05 |
| [ESP32-C3 mini watch UI](https://github.com/fbiego/esp32-c3-mini) | LVGL smartwatch interface for the cheap ESP32-2424S012 round-display board, paired with Chronos. | ESP32-2424S012 | MIT | 561 | 2026-10 |
| [waveshare-watch-rs](https://github.com/infinition/waveshare-watch-rs) | no_std Rust smartwatch firmware for the Waveshare ESP32-S3 2.06-inch AMOLED watch board. | Waveshare ESP32-S3-Touch-AMOLED-2.06, Waveshare ESP32-S3 watch | unknown | 397 | 2026-08 |
| [ESP32 Smart Watch (Bellafaire)](https://github.com/Bellafaire/ESP32-Smart-Watch) (quiet) | Open ESP32 smartwatch design and Arduino firmware. | ESP32 Smart Watch | MIT | 260 | 2023-10 |
| [wear-pico](https://github.com/umutsevdi/wear-pico) (quiet) | Smartwatch firmware in C for the Raspberry Pi Pico. | Raspberry Pi Pico watch builds, Raspberry Pi Pico | GPL-3.0 | 211 | 2024-11 |
| [Chronos ESP32 library](https://github.com/fbiego/chronos-esp32) | ESP32 library that lets DIY watch firmware talk to the Chronos phone app for notifications, time and health data. | ESP32 watches | MIT | 190 | 2026-10 |
| [WatchX-II](https://github.com/FASTSHIFT/WatchX-II) (quiet) | Open hardware and firmware for a DIY smartwatch. | WatchX-II, WatchX | GPL-3.0 | 188 | 2021-07 |
| [hamboo-rs](https://github.com/hambooooo/hamboo-rs) | Rust smartwatch firmware for an ESP32-S3 watch. | ESP32-S3 watch boards | Apache-2.0 | 106 | 2025-04 |
| [S3NTRY](https://github.com/MarcoRR/S3NTRY) | Smartwatch firmware for the Waveshare ESP32-S3 2.06-inch AMOLED board with phone notifications and media. | Waveshare ESP32-S3-Touch-AMOLED-2.06 | unknown | 75 | 2026-05 |
| [MWatch](https://github.com/MWatch/kernel) (quiet) | Embedded smartwatch kernel written in Rust. | MWatch | unknown | 45 | 2023-09 |
| [OLEDS3Watch](https://github.com/joaquimorg/OLEDS3Watch) | Smartwatch firmware for the Waveshare ESP32-S3 2.06-inch AMOLED board using Espressif's ESP-Brookesia UI framework. | Waveshare ESP32-S3-Touch-AMOLED-2.06 | GPL-3.0 | 41 | 2026-09 |
| [ElenixOS](https://github.com/ElenixOS/ElenixOS) | Open smartwatch operating system with its own app model for microcontroller watches. | ESP32 boards | Apache-2.0 | 36 | 2026-10 |
| [GR5526 Smart Watch reference design](https://github.com/goodix-ble/GR5526-Smart-Watch) (quiet) | Goodix's open reference smartwatch design and firmware for its GR5526 BLE chip, with GPU and LVGL user interface. | GR5526 reference watch | unknown | 28 | 2024-03 |
| [ESP32S3_AmoledOS](https://github.com/charliejgallo/ESP32S3_AmoledOS) | LVGL 9 watch firmware for the Waveshare 1.8-inch AMOLED board with apps loaded from microSD and a desktop simulator. | Waveshare ESP32-S3-Touch-AMOLED-1.8 | MIT | 27 | 2026-12 |
| [ESP32C3_Watch](https://github.com/k-ying/ESP32C3_Watch) (quiet) | ESP32-C3 smartwatch design with heart rate, blood oxygen, temperature and fall detection. | ESP32C3_Watch | unknown | 26 | 2024-07 |
| [zephyr-watch](https://github.com/electricalgorithm/zephyr-watch) | Zephyr smartwatch firmware for the Waveshare ESP32-S3 1.28-inch round touch board. | Waveshare ESP32-S3-Touch-LCD-1.28 | GPL-3.0 | 25 | 2025-10 |
| [helios-sf32](https://github.com/fbiego/helios-sf32) | LVGL smartwatch firmware on RT-Thread for the SiFli SF32LB52 dev kit, the chip family used in many cheap watches. | SiFli SF32LB52 DevKit, SFWatch | unknown | 19 | 2026-11 |
| [Smartwatch-ESP32 (muki01)](https://github.com/muki01/Smartwatch-ESP32) | ESP32-S3 AMOLED smartwatch firmware with an LVGL 9 interface and Gadgetbridge notifications. | ESP32-S3 AMOLED boards, ESP32-S3 watch | MIT | 14 | 2026-09 |
| [ESP32Watch (MicroPython)](https://github.com/turfptax/ESP32Watch) | MicroPython watch firmware for the Waveshare ESP32-S3 2.06-inch AMOLED board. | Waveshare ESP32-S3-Touch-AMOLED-2.06 | unknown | 10 | 2026-02 |
| [MantiCore](https://github.com/Zaki0xFF/MantiCore) | Small open smartwatch operating system. |  | GPL-3.0 | 9 | 2026-12 |
| [Attadipa smartwatch OS](https://github.com/hleserg/Attadipa) | Open ESP32-S3 smartwatch OS with LoRa MeshCore messaging, offline GNSS navigation and an LVGL interface. | ESP32-S3 | GPL-3.0 | 8 | 2026-10 |
| [jnkwatch smartwatch firmware](https://github.com/linquant/jnkwatch) | ESP32-S3 AMOLED smartwatch firmware with a companion Android app and over-the-air updates. | ESP32-S3 AMOLED 1.43-inch | Apache-2.0 | 6 | 2026-10 |
| [WatchUR smartwatch firmware](https://github.com/Kolo-Naukowe-Informatykow-UR/WatchUR) | Smartwatch firmware for the Waveshare ESP32-S3 AMOLED board, reading its QMI8658 IMU over ESP-IDF and LVGL 9. | Waveshare ESP32-S3-Touch-AMOLED-2.06 | MIT | 6 | 2026-05 |
| [avocatOS watch OS](https://github.com/AmunM9/avocatOS) | Apple-Watch-style smartwatch OS for the Waveshare ESP32-S3 AMOLED board, with iPhone notifications over ANCS and music control. | Waveshare ESP32-S3-Touch-AMOLED-2.06 | MIT | 5 | 2026-09 |
| [S3Wear Community smartwatch OS](https://github.com/asmsaifs/S3Wear-Community) | Open-source smartwatch OS for the Waveshare ESP32-S3 2.06-inch AMOLED touch board, built with ESP-IDF and LVGL. | Waveshare ESP32-S3-Touch-AMOLED-2.06 | Apache-2.0 | 5 | 2026-11 |
| [Waveshare AMOLED smartwatch firmware](https://github.com/xISPx/ESP32-S3-Touch-AMOLED-2.06) | Smartwatch firmware for the Waveshare ESP32-S3 2.06-inch AMOLED touch board, built with PlatformIO and LVGL. | Waveshare ESP32-S3-Touch-AMOLED-2.06 | MIT | 4 | 2026-09 |
| [waveshare_amoled_smartwatch](https://github.com/robin3951/waveshare_amoled_smartwatch) | Custom smartwatch firmware for the Waveshare ESP32-S3 AMOLED board: clock, notifications, step counter and battery over BLE. | Waveshare ESP32-S3-Touch-AMOLED-2.06 | unknown | 4 | 2026-10 |
| [ESP32-S3 smartwatch firmware (ESP-IDF)](https://github.com/noahclark556/esp32s3-smartwatch-espidf) | Custom ESP-IDF firmware for ESP32-S3 1.83-inch and 1.69-inch touch development boards, with setup documentation. | ESP32-S3 1.83-inch, ESP32-S3 1.69-inch | unknown | 3 | 2026-04 |
| [waveshare-watch-rs](https://gitlab.com/mixaelmenezes/waveshare-watch-rs-mikael) | no_std Rust firmware for the Waveshare ESP32-S3 Touch AMOLED 2.06 watch board. | Waveshare ESP32-S3-Touch-AMOLED-2.06 | unknown |  |  |

## Bootloaders and DFU

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [MCUboot](https://github.com/mcu-tools/mcuboot) | Secure bootloader for 32-bit microcontrollers used by Zephyr, Mynewt and InfiniTime watches. | PineTime, ZSWatch | Apache-2.0 | 2.2k | 2026-12 |
| [Android DFU Library](https://github.com/nordicsemi/Android-DFU-Library) | Nordic's Android library and app for over-the-air firmware updates of nRF5x devices, used by watch companions. | PineTime, P8 | BSD-3-Clause | 862 | 2026-12 |
| [iOS DFU Library](https://github.com/nordicsemi/IOS-DFU-Library) | Nordic's iOS and macOS library for over-the-air firmware updates of nRF5x devices. | PineTime, P8 | BSD-3-Clause | 602 | 2026-11 |
| [pc-nrfutil](https://github.com/NordicSemiconductor/pc-nrfutil) (archived) | Nordic's legacy Python nrfutil for creating DFU packages, used by many watch firmware build scripts. | PineTime | unknown | 408 | 2023-01 |
| [nRF Connect Device Manager (iOS)](https://github.com/nordicsemi/IOS-nRF-Connect-Device-Manager) | iOS library for updating and managing SMP-capable Zephyr devices over BLE. | ZSWatch, Zephyr devices | Apache-2.0 | 174 | 2026-12 |
| [nRF Connect Device Manager (Android)](https://github.com/nordicsemi/Android-nRF-Connect-Device-Manager) | Android library for updating and managing Zephyr and Mynewt devices over BLE with the SMP/mcumgr protocol. | ZSWatch, Zephyr devices | Apache-2.0 | 149 | 2026-12 |
| [DaFlasherFiles](https://github.com/atc1441/DaFlasherFiles) | Bootloader and firmware files used by the DaFlasher app to unlock Da Fit watches for custom firmware. | Colmi P8, PineTime, Da Fit watches | GPL-3.0 | 142 | 2026-11 |
| [Adafruit nRF52 nrfutil](https://github.com/adafruit/Adafruit_nRF52_nrfutil) | Python tool for building DFU packages and flashing nRF52 devices over serial or BLE. | PineTime | BSD-3-Clause | 122 | 2026-02 |
| [mcumgr CLI](https://github.com/apache/mynewt-mcumgr-cli) | Command-line client for the MCU Manager protocol, used to upload firmware images to Mynewt and Zephyr watches. | PineTime, ZSWatch | Apache-2.0 | 85 | 2026-05 |
| [pinetime-mcuboot-bootloader](https://github.com/InfiniTimeOrg/pinetime-mcuboot-bootloader) | MCUBoot-based bootloader used by InfiniTime on the PineTime, with firmware rollback and over-the-air update support. | PineTime | Apache-2.0 | 81 | 2026-07 |
| [pinetime-updater](https://github.com/lupyuen/pinetime-updater) (quiet) | Script to flash PineTime firmware and bootloaders over SWD with OpenOCD from a Raspberry Pi or PC. | PineTime | Apache-2.0 | 69 | 2022-10 |
| [nrf_dfu_py](https://github.com/recrof/nrf_dfu_py) | Command-line BLE DFU update tool for Nordic chips on Linux, Windows and macOS. | PineTime, Nordic nRF52 devices | unknown | 31 | 2026-02 |
| [nrfdfu (C)](https://github.com/infsoft-locaware/nrfdfu) (quiet) | C implementation of Nordic DFU over serial and BLE. | Nordic nRF52 devices | GPL-3.0 | 27 | 2023-01 |
| [wasp-bootloader](https://github.com/wasp-os/wasp-bootloader) | USB- and BLE-capable bootloader for nRF52 watches used by wasp-os, including the over-the-air path from stock P8 firmware. | PineTime, P8 | MIT | 23 | 2026-12 |
| [wasp-reloader](https://github.com/wasp-os/wasp-reloader) | Tool that replaces an nRF52 watch's bootloader from the running firmware, used when moving watches onto wasp-os. | PineTime, P8 | GPL-3.0 | 22 | 2026-12 |
| [PinetimeFlasher](https://github.com/ZephyrLabs/PinetimeFlasher) (quiet) | Windows GUI that flashes PineTime firmware through xPack OpenOCD. | PineTime | GPL-3.0 | 13 | 2021-04 |
| [pblboot](https://github.com/coredevices/pblboot) | Bootloader for the new PebbleOS watches. | Pebble 2 Duo, Pebble Time 2, Pebble Round 2 | Apache-2.0 | 10 | 2026-12 |
| [pinetime-flasher (arteeh)](https://github.com/arteeh/pinetime-flasher) (quiet) | Desktop flashing app for PineTime developers. | PineTime | Apache-2.0 | 6 | 2024-07 |
| [ota-dfu-python](https://github.com/wasp-os/ota-dfu-python) | Python over-the-air DFU client for Linux that pushes firmware packages to Nordic nRF5x devices over BLE. | PineTime, P8 | Apache-2.0 | 4 | 2026-11 |
| [mcumgr-web](https://github.com/ZSWatch/mcumgr-web) | Browser tool that updates firmware on MCUboot/Zephyr devices over Web Bluetooth using the MCU Manager protocol. | ZSWatch, ZSWatch WatchDK, Zephyr devices | MIT | 1 | 2026-03 |

## Other watch firmware

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [OpenEarable firmware](https://github.com/OpenEarable/open-earable) (quiet) | Arduino firmware for the OpenEarable ear-worn sensing device. | OpenEarable | MIT | 345 | 2024-10 |
| [HealthyPi Move firmware](https://github.com/Protocentral/healthypi-move-fw) | Zephyr-based firmware codebase for the HealthyPi Move watch system. | HealthyPi Move | unknown | 186 | 2026-11 |
| [qlock-os](https://github.com/qewer33/qlock-os) (quiet) | Smartwatch firmware for the LILYGO T-Display-S3 board on ESP32 with Arduino. | LILYGO T-Display-S3 | unknown | 28 | 2023-05 |
| [ESP32-S3-WATCH-rs](https://github.com/QuackHack-McBlindy/ESP32-S3-WATCH-rs) | Bare-metal Rust voice-driven wearable OS for an ESP32-S3 smartwatch. | ESP32-S3 watch | MIT | 27 | 2026-09 |
| [EmotiBit firmware](https://github.com/EmotiBit/EmotiBit_FeatherWing) | Firmware that runs the EmotiBit wearable sensor on Feather M0 WiFi and Feather ESP32 boards. | EmotiBit | MIT | 24 | 2026-10 |
| [SensWear firmware](https://github.com/Sens-Wear/firmware) | Firmware for the SensWear modular wearable platform. | SensWear | MIT | 19 | 2026-12 |
| [movesense-ble-ecg-firmware](https://github.com/JonasPrimbs/movesense-ble-ecg-firmware) | Firmware for Movesense sensors that streams ECG voltage over a Bluetooth LE service. | Movesense | unknown | 14 | 2026-03 |
| [garmin-gcd-toolkit](https://github.com/theodorebeaupre-prog/garmin-gcd-toolkit) | Documented format and Python tools to inspect and extract Garmin .GCD firmware containers. | Garmin | MIT | 11 | 2026-07 |
| [OpenTimeWatch-OS](https://github.com/OpenTimeWatch-Project/OpenTimeWatch-OS) | Open-source watch operating system for ESP32-S3 smartwatches. |  | GPL-3.0 | 11 | 2025-10 |
| [SpawnWear](https://github.com/LostBeard/SpawnWear) | .NET nanoFramework firmware for a Waveshare ESP32-S3 AMOLED watch, with a Blazor companion web app. | Waveshare ESP32-S3 Touch AMOLED 2.06 | unknown | 10 | 2026-10 |
| [hacktivite](https://github.com/0xbf00/hacktivite) (quiet) | Resources for building and installing custom firmware on the Withings Activite watch. | Withings Activite | MIT | 6 | 2018-09 |
| [Timely](https://github.com/calebe94/Timely) (quiet) | UI launcher for the KairOS smartwatch operating system, built with LVGL. |  | GPL-3.0 | 6 | 2022-07 |
| [OpenWatchFace](https://github.com/Neol00/OpenWatchFace) | From-scratch minimalist smartwatch firmware for Arduino and ESP32 boards. | ESP32 | GPL-3.0 | 5 | 2026-09 |
| [EdgeESP](https://github.com/cervellopl/EdgeESP) | ESP32-S3 bike computer firmware that records FIT files, navigates from GPX and reads BLE sensors. | gps | MIT | 4 | 2026-08 |
| [whoop-alternative](https://github.com/uqjwy/whoop-alternative) | Zephyr firmware and Flutter app for a screenless nRF52840 arm band with MAX86141 PPG, BMA400 and MAX30205. | heart-rate, ppg-raw, accelerometer, skin-temperature | unknown | 4 | 2025-09 |
| [low-power STM32 smartwatch firmware](https://github.com/duli07556-sudo/low-power-smartwatch) | STM32F411 smartwatch firmware with FreeRTOS, sensor acquisition and a YMODEM bootloader; reports measured power draw. | STM32F411 | unknown | 3 | 2026-10 |
| [wearable-team-sports-monitoring](https://github.com/beatrixfigueiredo/wearable-team-sports-monitoring) | nRF54L15 firmware and GUI for an ECG and motion chest belt (ADS131M04, LSM6DSO) from a KTH thesis. | heart-rate, ecg, accelerometer, gyroscope | MIT | 0 | 2026-08 |
| [klok](https://gitlab.com/caspermeijn/klok) | Smartwatch operating system focused on showing the time. |  | unknown |  |  |

## PineTime alternative firmware

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [pinetime-rust-mynewt](https://github.com/lupyuen/pinetime-rust-mynewt) (quiet) | PineTime firmware written in Rust on Apache Mynewt, with watch-face framework and many companion articles. | PineTime | Apache-2.0 | 225 | 2021-04 |
| [pinetime-zephyr](https://github.com/najnesnaj/pinetime-zephyr) (quiet) | Zephyr RTOS samples and drivers for the PineTime, including display, touch and sensor bring-up. | PineTime | Apache-2.0 | 122 | 2023-07 |
| [pinetime-hypnos](https://github.com/albsod/pinetime-hypnos) (quiet) | Zephyr RTOS firmware for the nRF52832 PineTime, with its own bootloader integration and power management. | PineTime | Apache-2.0 | 80 | 2022-12 |
| [PineTime-apps (RIOT)](https://github.com/bosmoment/PineTime-apps) (archived) | PineTime firmware on the RIOT operating system with NimBLE and LVGL. | PineTime | LGPL-2.1 | 78 | 2020-03 |
| [pinetime-rtic](https://github.com/dbrgn/pinetime-rtic) (quiet) | Bare-metal Rust firmware for the PineTime built on the RTIC concurrency framework. | PineTime | Apache-2.0 | 76 | 2021-08 |
| [go-smartwatch (TinyGo)](https://github.com/aykevl/go-smartwatch) (archived) | TinyGo watch firmware with a board file for the PineTime dev kit. | PineTime | BSD-3-Clause | 75 | 2019-11 |
| [watchful](https://github.com/lulf/watchful) | PineTime firmware in async Rust on the Embassy framework. | PineTime | Apache-2.0 | 72 | 2025-03 |
| [timecake](https://github.com/xriss/timecake) (quiet) | Simple PineTime firmware written in C. | PineTime | MIT | 27 | 2020-01 |
| [ck-telecom pinetime](https://github.com/ck-telecom/pinetime) | Zephyr-based PineTime smartwatch firmware. | PineTime | Apache-2.0 | 24 | 2026-12 |
| [Malila](https://github.com/arteeh/malila) (quiet) | Concept smartwatch interface for the PineTime designed to pair with Linux phones. | PineTime | Unlicense | 22 | 2023-01 |
| [mbed-pinetime](https://github.com/sethitow/mbed-pinetime) (quiet) | Early PineTime firmware built on Arm Mbed OS. | PineTime | unknown | 18 | 2021-03 |
| [pinetime-hermes-firmware](https://github.com/Dejvino/pinetime-hermes-firmware) (quiet) | Early Zephyr-based PineTime firmware. | PineTime | Apache-2.0 | 18 | 2020-02 |
| [pinetime-os (FreeRTOS)](https://github.com/kaythe/pinetime-os) (quiet) | Small FreeRTOS-based operating system for the PineTime. | PineTime | MIT | 12 | 2019-12 |
| [Pyrus](https://github.com/Kuruyia/Pyrus) (quiet) | Hobby firmware for the PineTime. | PineTime | BSD-3-Clause | 9 | 2021-01 |
| [xochron](https://github.com/wose/xochron) (quiet) | PineTime firmware written in Rust with embedded-hal and RTFM. | PineTime | unknown | 5 | 2020-03 |
| [ur](https://github.com/jonhoo/ur) | Minimal retro-style PineTime firmware written in Rust. | PineTime | Apache-2.0 | 4 | 2026-12 |
| [pinetime-tock](https://github.com/JayKickliter/pinetime-tock) (quiet) | Out-of-tree port of the Tock embedded operating system to the PineTime. | PineTime | Apache-2.0 | 3 | 2020-04 |
| [goPineTime](https://github.com/M45-Software/goPineTime) | PineTime firmware written in Go. | PineTime | MIT | 0 | 2026-12 |

## PineTime / InfiniTime

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [InfiniTime](https://github.com/InfiniTimeOrg/InfiniTime) | Default open firmware for the PineTime (C++, FreeRTOS, LVGL, NimBLE); shares heart rate and steps over standard BLE and raw motion over its own service. | PineTime, P8 (via ports) | GPL-3.0 | 3.5k | 2026-11 |
| [InfiniSim](https://github.com/InfiniTimeOrg/InfiniSim) | Desktop simulator that runs the InfiniTime user interface with SDL, so apps and watch faces can be built and tested without a PineTime. | PineTime | GPL-3.0 | 209 | 2026-11 |
| [PinetimeLite](https://github.com/joaquimorg/PinetimeLite) (archived) | Lighter fork of InfiniTime for the PineTime with its own user interface and app set. | PineTime | GPL-3.0 | 95 | 2022-08 |
| [InfiniEmu](https://github.com/pipe01/InfiniEmu) | Full-system emulator of the PineTime's Cortex-M4 and peripherals that boots real InfiniTime firmware images for testing. | PineTime | GPL-3.0 | 39 | 2026-05 |
| [pinetime](https://github.com/arteeh/pinetime) (quiet) | UI designs and assets for the PineTime. | PineTime | CC0-1.0 | 24 | 2022-11 |
| [remote-pinetime-bot](https://github.com/lupyuen/remote-pinetime-bot) (quiet) | Telegram bot that flashes and tests PineTime firmware remotely. | PineTime | Apache-2.0 | 23 | 2020-11 |
| [PineTimeSD (OpenSeizureDetector)](https://github.com/OpenSeizureDetector/PineTimeSD) | InfiniTime fork that streams accelerometer and heart-rate data over BLE to the OpenSeizureDetector phone app for seizure detection. | PineTime | GPL-3.0 | 12 | 2026-12 |
| [InfiniTimeNext](https://github.com/stephen-polgar/InfiniTimeNext) (quiet) | InfiniTime fork with a reworked app framework and extra apps for the PineTime. | PineTime | GPL-3.0 | 8 | 2024-05 |
| [InfiniSleep-tracking](https://github.com/thiswillbeyourgithub/InfiniSleep-tracking) | InfiniTime fork carrying the InfiniSleep sleep-tracking work plus syncing of the sleep data to Gadgetbridge. | PineTime | GPL-3.0 | 1 | 2026-11 |
| [pots-infinitime](https://github.com/spoonie-me/pots-infinitime) (archived) | InfiniTime fork with a watch face that flags orthostatic heart-rate rises and shows an HRV proxy, aimed at people with POTS. | PineTime | GPL-3.0 | 1 | 2026-08 |
| [InfinAssistant firmware](https://github.com/ryan-werts/infinassistant-firmware) | InfiniTime-based PineTime firmware that pairs with a bridge app to put the watch into Home Assistant. | PineTime | GPL-3.0 | 0 | 2026-11 |
| [apte](https://gitlab.com/aaribaud/apte) | Software environment for the PineTime based on the Nordic nRF SDK. | PineTime | unknown |  |  |
| [InfiniSim fork](https://git.sr.ht/~gdanix/InfiniSim) | Fork of the InfiniSim desktop simulator for running a customised InfiniTime on a PC. | PineTime | unknown |  |  |
| [pion](https://gitlab.com/FloorIsJava/pion) | Work-in-progress operating system for the PineTime watch. | PineTime | unknown |  |  |

## Watchy

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Watchy](https://github.com/sqfmi/Watchy) | Arduino library and reference firmware for Watchy, the open ESP32 e-paper watch with a BMA423 accelerometer. | Watchy | MIT | 2.9k | 2025-08 |
| [InkWatchy](https://github.com/Szybet/InkWatchy) | Feature-rich alternative firmware for Watchy and its Yatchy derivative. | Watchy, Yatchy | GPL-3.0 | 232 | 2026-12 |
| [Watchy GSR](https://github.com/GuruSR/Watchy_GSR) | Large-feature Watchy firmware with OTA settings, alarms, timers and compile-time add-ons. | Watchy | MIT | 139 | 2026-07 |
| [Chronos Watchy](https://github.com/fbiego/chronos-watchy) | Alternative Bluetooth LE firmware for Watchy that pairs with the Chronos phone app. | Watchy | MIT | 42 | 2026-09 |
| [TinyWatchy](https://github.com/Michal-Szczepaniak/TinyWatchy) | Small, power-saving alternative firmware for Watchy. | Watchy | GPL-3.0 | 22 | 2025-12 |
| [watchy-rs (arlyon)](https://github.com/arlyon/watchy-rs) | no_std Rust firmware for Watchy. | Watchy | MIT | 22 | 2025-05 |
| [Smart-Watchy](https://github.com/SvenKoos/Smart-Watchy) | Watchy firmware paired with its own companion mobile app. | Watchy | unknown | 12 | 2026-12 |
| [watchy-rs (steinuil)](https://github.com/steinuil/watchy-rs) | Rust firmware for Watchy. | Watchy | ISC | 5 | 2026-10 |
| [elggem watchy-gsr](https://github.com/elggem/watchy-gsr) (quiet) | Prototype and firmware for measuring galvanic skin response (EDA) with a Watchy. | Watchy | MIT | 1 | 2021-09 |
| [watchy-neu](https://github.com/mpbod/watchy-neu) | ESP-IDF firmware for Watchy 2.0 with watch faces and apps that load at runtime. | Watchy | MIT | 0 | 2026-09 |
| [watchy-rs (RaederDev)](https://github.com/RaederDev/watchy-rs) (quiet) | Another Rust firmware for Watchy. | Watchy | Apache-2.0 | 0 | 2024-07 |

## AsteroidOS

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [AsteroidOS](https://github.com/AsteroidOS/asteroid) | Open Linux operating system (OpenEmbedded, Qt/QML) that replaces Wear OS on about 30 older watches; heart rate works on most of them. | TicWatch Pro 2018/2020, Google Pixel Watch 2, OPPO Watch, TicWatch C2/C2+, Huawei Watch, TicWatch E2/S2 and 24 more | GPL-2.0 | 1.1k | 2026-11 |
| [meta-asteroid](https://github.com/AsteroidOS/meta-asteroid) | OpenEmbedded layer holding the core AsteroidOS distribution recipes. | TicWatch Pro 2018/2020, Google Pixel Watch 2, OPPO Watch, TicWatch C2/C2+, Huawei Watch, TicWatch E2/S2 and 22 more | GPL-2.0 | 92 | 2026-12 |
| [qml-asteroid](https://github.com/AsteroidOS/qml-asteroid) | QML component library and styles used to build AsteroidOS apps. | TicWatch Pro 2018/2020, Google Pixel Watch 2, OPPO Watch, TicWatch C2/C2+, Huawei Watch, TicWatch E2/S2 and 22 more | LGPL-2.1 | 62 | 2026-12 |
| [meta-smartwatch](https://github.com/AsteroidOS/meta-smartwatch) | OpenEmbedded layer with the board support (kernels, libhybris glue) for every watch AsteroidOS runs on. | TicWatch Pro 2018/2020, Google Pixel Watch 2, OPPO Watch, TicWatch C2/C2+, Huawei Watch, TicWatch E2/S2 and 22 more | unknown | 42 | 2026-12 |
| [asteroid-hosttools](https://github.com/beroset/asteroid-hosttools) | Linux host tools for flashing and working with AsteroidOS watches. | AsteroidOS watches | GPL-3.0 | 19 | 2026-08 |
| [asteroid-btsyncd](https://github.com/AsteroidOS/asteroid-btsyncd) | Watch-side BLE synchronisation daemon that companions talk to. | TicWatch Pro 2018/2020, Google Pixel Watch 2, OPPO Watch, TicWatch C2/C2+, Huawei Watch, TicWatch E2/S2 and 22 more | GPL-3.0 | 13 | 2026-09 |
| [Ragnarok](https://github.com/AsteroidOS/ragnaroek) | Work-in-progress tool to flash Samsung devices over USB or Wi-Fi, like Heimdall or Odin. | Samsung watches | GPL-3.0 | 12 | 2026-12 |
| [asteroid-sensorlogd](https://github.com/AsteroidOS/asteroid-sensorlogd) | Background daemon on AsteroidOS that logs heart rate and step counts to local storage for later use by apps. | TicWatch Pro 2018/2020, Google Pixel Watch 2, OPPO Watch, TicWatch C2/C2+, Huawei Watch, TicWatch E2/S2 and 22 more | GPL-3.0 | 2 | 2026-11 |
| [asteroid-webinstall](https://github.com/AsteroidOS/asteroid-webinstall) | Browser-based installer that flashes AsteroidOS onto a supported watch. | TicWatch Pro 2018/2020, Google Pixel Watch 2, OPPO Watch, TicWatch C2/C2+, Huawei Watch, TicWatch E2/S2 and 22 more | MIT | 2 | 2026-12 |
| [qtsensors (AsteroidOS)](https://github.com/AsteroidOS/qtsensors) (quiet) | AsteroidOS fork of QtSensors adding a heart-rate sensor type so QML apps can read the PPG-derived rate. | TicWatch Pro 2018/2020, Google Pixel Watch 2, OPPO Watch, TicWatch C2/C2+, Huawei Watch, TicWatch E2/S2 and 22 more | unknown | 1 | 2023-07 |

## Cheap band and clone firmware

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [ATC Mi Band 8 firmware](https://github.com/atc1441/ATCmiBand8fw) | Minimal demo custom firmware for the Xiaomi Mi Band 8. | Xiaomi Mi Band 8 | GPL-3.0 | 274 | 2025-09 |
| [ATCwatch](https://github.com/atc1441/ATCwatch) | Arduino firmware for the P8, PineTime and other nRF52 Da Fit watches, flashed over the air with DaFlasher. | Colmi P8, PineTime, Da Fit watches, P8 | unknown | 196 | 2026-11 |
| [Mi Band 10 SDK and custom firmware](https://github.com/atc1441/MiBand10-BES2700iMP-BEST1503-Hacking) | Buildable firmware SDK and display/touch bring-up for the Mi Band 9 and 10's BES2700 chip, with a DOOM port. | Xiaomi Mi Band 10, Xiaomi Mi Band 9, Xiaomi Smart Band 10 | unknown | 155 | 2026-06 |
| [DT78 ESP32 firmware](https://github.com/fbiego/dt78-esp32-firmware) (quiet) | Replacement firmware for a DT78 watch rebuilt around an ESP32. | DT78 | MIT | 66 | 2024-07 |
| [fitless](https://github.com/rbaron/fitless) (archived) | Toy custom firmwares for the cheap nRF51 ID115 fitness tracker. | ID115 | unknown | 60 | 2018-05 |
| [fit3-toolkit](https://github.com/yksen/fit3-toolkit) | Native apps, app hub and tools to build and flash custom firmware for the Samsung Galaxy Fit3 from its stock package. | Samsung Galaxy Fit3, Galaxy Fit3 | Apache-2.0 | 41 | 2026-12 |
| [p8b-infinitime](https://github.com/StarGate01/p8b-infinitime) (quiet) | Build scripts and patches to run InfiniTime and its bootloader on the P8b, a cheap PineTime-like Da Fit watch. | P8, P8b, P8 smartwatch | MIT | 25 | 2023-12 |
| [chrzwatch-firmware](https://github.com/StarGate01/chrzwatch-firmware) (quiet) | Custom firmware for the I6HRC, a cheap nRF52 fitness band with a heart-rate sensor. | I6HRC band | GPL-3.0 | 20 | 2022-06 |
| [P8Apps (Espruino on P8)](https://github.com/jeffmer/P8Apps) (archived) | Espruino firmware build plus Bangle-style apps and drivers for the P8 and similar cheap nRF52 watches. | Colmi P8, PineTime | MIT | 16 | 2021-11 |
| [D6Emulator](https://github.com/atc1441/D6Emulator) (quiet) | Arduino custom firmware for the D6 fitness tracker. | D6 fitness tracker | GPL-3.0 | 13 | 2020-11 |

## LilyGO T-Watch

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [My-TTGO-Watch (hedge)](https://github.com/sharandac/My-TTGO-Watch) | Full smartwatch firmware and GUI for ESP32 watches including T-Watch 2020/2021, M5Paper and M5Core2, with Gadgetbridge support. | LilyGO T-Watch 2020 V1/V2/V3, LilyGO T-Watch 2021, M5Paper, M5Core2, LilyGO T-Watch | GPL-2.0 | 605 | 2025-01 |
| [qpaperOS](https://github.com/qewer33/qpaperOS) (quiet) | Smartwatch firmware for the LilyGO T-Wrist E-Paper ESP32 board. | LilyGO T-Wrist E-Paper | unknown | 502 | 2023-08 |
| [T-Wristband](https://github.com/Xinyuan-LilyGO/T-Wristband) (quiet) | Example firmware for the LilyGO T-Wristband, a programmable ESP32 or nRF52 bracelet with an IMU. | LilyGO T-Wristband | unknown | 321 | 2023-03 |
| [lunokWatch](https://github.com/lunokjod/watch) | Alternative firmware for the LilyGO T-Watch 2020 series. | LilyGO T-Watch 2020 V1/V2/V3, LilyGO T-Watch 2021, LilyGO T-Watch 2020 | GPL-3.0 | 50 | 2026-12 |
| [cyberWatch](https://github.com/spaceAngel/cyberWatch) (quiet) | Simple operating system for the LilyGO T-Watch V3. | LilyGO T-Watch 2020 V3, LilyGO T-Watch V3 | GPL-3.0 | 40 | 2024-09 |
| [13-37 (T-Watch Ultra)](https://github.com/r3dfish/13-37) | Custom firmware for the ESP32-S3 LilyGO T-Watch Ultra with LoRa, GNSS and NFC. | LilyGO T-Watch Ultra | MIT | 26 | 2026-06 |
| [twatch-idf-rs](https://github.com/pyaillet/twatch-idf-rs) (quiet) | Rust firmware for the T-Watch using ESP-IDF with std. | LilyGO T-Watch 2020 V1/V2/V3, LilyGO T-Watch 2021 | Apache-2.0 | 20 | 2022-10 |
| [DotOS T-Watch Ultra firmware](https://github.com/Holrigue/DotOS-T-Watch-Ultra-Firmware) | Custom firmware for the LILYGO T-Watch Ultra with health tracking, navigation and notifications. | LILYGO T-Watch Ultra | MIT | 9 | 2026-12 |
| [kronograf watch firmware](https://github.com/storagebits/kronograf) | Firmware for the LilyGO T-Watch 2020 with chronograph faces and iPhone notifications over BLE. | LilyGO T-Watch 2020 | MIT | 9 | 2026-10 |
| [twatch (Zephyr)](https://github.com/ck-telecom/twatch) (quiet) | Zephyr-based firmware for the LilyGO T-Watch. | LilyGO T-Watch 2020 V1/V2/V3, LilyGO T-Watch 2021 | Apache-2.0 | 9 | 2022-04 |

## Pebble

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [google/pebble (source release)](https://github.com/google/pebble) | Google's 2025 release of the original Pebble firmware source with proprietary parts removed; reference only, does not build as-is. | Pebble, Pebble Time, Pebble Time Steel, Pebble Time Round, Pebble 2 | Apache-2.0 | 5k | 2025-02 |
| [PebbleOS](https://github.com/coredevices/PebbleOS) | Open-source Pebble operating system maintained by Core Devices; runs on the new Pebble 2 Duo, Time 2 and Round 2 and builds for the QEMU emulator. | Pebble, Pebble Time, Pebble Time Steel, Pebble Time Round, Pebble 2, Pebble 2 Duo and 2 more | Apache-2.0 | 1.6k | 2026-12 |
| [pebble-firmware (Rebble)](https://github.com/pebble-dev/pebble-firmware) | Rebble's working fork of the released Pebble firmware source. | Pebble, Pebble Time, Pebble Time Steel, Pebble Time Round, Pebble 2 | Apache-2.0 | 1.3k | 2026-12 |
| [RebbleOS](https://github.com/pebble-dev/RebbleOS) (quiet) | Clean-room open operating system for Pebble hardware, written before the official source release. | Pebble, Pebble Time, Pebble Time Steel, Pebble Time Round, Pebble 2 | unknown | 589 | 2024-06 |
| [Pebble firmware utils](https://github.com/MarSoft/pebble-firmware-utils) (quiet) | Scripts for unpacking, patching and repacking Pebble firmware. | Pebble | GPL-2.0 | 144 | 2018-12 |
| [PebbleArchive](https://github.com/aveao/PebbleArchive) | Archive of Pebble firmware, SDK and app files saved after the company shut down. | Pebble | unknown | 122 | 2025-11 |
| [StoneFruit](https://github.com/radiocolin/StoneFruit) | Runs PebbleOS natively on Apple Watch, with an iPhone companion for apps, timeline and weather. | Apple Watch | Apache-2.0 | 21 | 2026-12 |
| [pebble-wear](https://github.com/sidevesh/pebble-wear) | Runs PebbleOS as an app on Wear OS watches, with an Android companion and an optional launcher mode. | Wear OS watches | unknown | 5 | 2026-11 |
| [legacy-firmware-patcher](https://github.com/pebble-dev/legacy-firmware-patcher) | Tool that patches firmware from the original Pebble Technology watches so they keep working with current services. | Pebble, Pebble Time, Pebble Time Steel, Pebble Time Round, Pebble 2 | unknown | 4 | 2025-11 |
| [qemu (Pebble)](https://github.com/coredevices/qemu) | QEMU fork that emulates Pebble hardware so firmware and apps run without a watch. | Pebble, Pebble Time, Pebble Time Steel, Pebble Time Round, Pebble 2, Pebble 2 Duo and 2 more | GPL-2.0 | 3 | 2026-12 |

## Huami / Zepp

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Amazfit Bip tools](https://github.com/amazfitbip/tools) (quiet) | Tools for unpacking and editing Amazfit Bip firmware and resource files. | Amazfit Bip | GPL-2.0 | 129 | 2019-01 |
| [mi-band-firmware-analyse](https://github.com/flycodepl/mi-band-firmware-analyse) (quiet) | Notes and scripts from analysing Mi Band firmware images. | Mi Band | unknown | 29 | 2017-12 |
| [MiFirm](https://github.com/FreeTheTech101/MiFirm) (archived) | Extracts device firmware files from the Mi Fit Android app so they can be flashed with Gadgetbridge. | Mi Band, Amazfit, Xiaomi Mi Band | GPL-3.0 | 11 | 2018-11 |
| [bitsnpicas-hmzk](https://github.com/cbix/bitsnpicas-hmzk) (quiet) | Bitmap font editor fork that reads and writes the HMZK font format of the Mi Band 2, for custom firmware fonts. | Mi Band 2 | unknown | 2 | 2018-09 |
| [Mi Band 2 firmware editor](https://gitlab.com/berryelectronics/mi-band-2-firmware-editor) | Program for changing icons and fonts inside the original Mi Band 2 firmware. | Mi Band 2 | unknown |  |  |
| [MixedOS](https://gitlab.com/redev-5c/MixedOS) | Attempt at an open operating system for the Mi Band 2, 3 and 4. | Mi Band 2, Mi Band 3, Mi Band 4 | unknown |  |  |
| [PACEfied AmazFit](https://gitlab.com/Neuer_User/PACEfied_AmazFit) | Community custom ROM for the Android-based Amazfit Pace watch. | Amazfit Pace | unknown |  |  |
| [StratOS](https://gitlab.com/Cracklydisc/StratOS) | Community custom ROM for the Amazfit Stratos watch. | Amazfit Stratos | unknown |  |  |

## Bangle.js / Espruino

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Espruino](https://github.com/espruino/Espruino) | JavaScript interpreter firmware behind Bangle.js; exposes heart rate, raw PPG, accelerometer, magnetometer, pressure and GPS to on-watch JavaScript. | Bangle.js 2, Bangle.js 1, Puck.js, Pixl.js, nRF52 watches (community builds) | MPL-2.0 | 3k | 2026-12 |
| [EspruinoWebIDE](https://github.com/espruino/EspruinoWebIDE) | Browser IDE for writing and uploading JavaScript to Bangle.js and other Espruino devices over Web Bluetooth or serial. | Bangle.js 2, Bangle.js 1 | Apache-2.0 | 387 | 2026-12 |
| [EspruinoTools](https://github.com/espruino/EspruinoTools) | Command-line and library tooling (minify, upload, Bluetooth transport) used by the Espruino IDE and CLI. | Bangle.js 2, Bangle.js 1 | Apache-2.0 | 157 | 2026-12 |
| [EspruinoAppLoaderCore](https://github.com/espruino/EspruinoAppLoaderCore) | Shared code for Espruino app loaders, reusable to build a self-hosted Bangle.js app store. | Bangle.js 2, Bangle.js 1 | MIT | 11 | 2026-11 |
| [banglejs-emu](https://github.com/dzhu/banglejs-emu) (quiet) | Emulator for the Bangle.js 2 for running firmware and apps on a PC. | Bangle.js 2 | Apache-2.0 | 9 | 2023-04 |
| [BangleJS2BareMetal](https://github.com/espruino/BangleJS2BareMetal) | Minimal bare-metal C example for Bangle.js 2, a starting point for writing your own firmware instead of Espruino. | Bangle.js 2 | MIT | 5 | 2025-03 |

## nRF52 and Zephyr watches

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Zephyr board: Hexiwear](https://github.com/zephyrproject-rtos/zephyr/tree/main/boards/mikroe/hexiwear) | Upstream Zephyr support for Hexiwear, an older open wearable dev platform with heart-rate and motion sensors. | Hexiwear | Apache-2.0 |  |  |
| [Zephyr board: LilyGO T-Watch S3](https://github.com/zephyrproject-rtos/zephyr/tree/main/boards/lilygo/twatch_s3) | Upstream Zephyr board support for the ESP32-S3 LilyGO T-Watch S3. | LilyGO T-Watch S3 | Apache-2.0 |  |  |
| [Zephyr board: PineTime](https://github.com/zephyrproject-rtos/zephyr/tree/main/boards/pine64/pinetime_devkit0) | Upstream Zephyr board support for the PineTime dev kit. | PineTime | Apache-2.0 |  |  |
| [Zephyr boards: Core Devices](https://github.com/zephyrproject-rtos/zephyr/tree/main/boards/coredevices) | Upstream Zephyr board support for Core Devices hardware (pt2, pr2, p2d), the new Pebble generation. | Pebble Time 2, Pebble Round 2, Pebble 2 Duo | Apache-2.0 |  |  |

## Smart rings

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [ATC_RF03_Ring](https://github.com/atc1441/ATC_RF03_Ring) | Findings and custom firmware for the Colmi R02 and similar smart rings on the BlueX RF03 chip. | Colmi R02, Colmi R03, Colmi R06, RF03-based rings | GPL-3.0 | 508 | 2025-03 |
| [ATC_SR08_Ring](https://github.com/atc1441/ATC_SR08_Ring) | Custom firmware for the SR08 LED smart BLE ring. | SR08 ring | unknown | 140 | 2025-12 |
| [Pebble Index 01 CFW](https://github.com/elvisoliveira/pebble-index-cfw) | Minimal experimental alternative firmware for the Pebble Index 01 ring's DA14535 Bluetooth chip. | Pebble Index 01 ring | MIT | 24 | 2026-11 |
| [Ringularity](https://github.com/inphage/ringularity) (quiet) | nRF52 firmware framework for smart rings with a MAX30101 driver and Bluetooth heart-rate and pulse-oximeter services. | heart-rate, spo2 | MIT | 1 | 2021-03 |

## Xiaomi Vela and Mi Band

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [openvela](https://github.com/open-vela/docs) | Xiaomi's open-source release of Vela, its IoT operating system built on Apache NuttX and used across Xiaomi's band and watch ecosystem. | Xiaomi Vela devices | unknown | 479 | 2026-12 |
| [openvela NuttX kernel](https://github.com/open-vela/nuttx) | Xiaomi's maintained Apache NuttX kernel tree used by openvela. | Xiaomi Vela devices | Apache-2.0 | 206 | 2026-10 |
| [Chaos-Module](https://github.com/WenHuaYiYang/Chaos-Module) | Rust kernel module and Lua installer targeting a Xiaomi Smart Band 10 Pro firmware. | Xiaomi Smart Band 10 Pro | AGPL-3.0 | 34 | 2026-12 |

## Linux on watches

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Gear S3 Frontier root](https://github.com/strategosbot-dev/gear-s3-frontier-root) | Guide and toolkit to root the Tizen 4 Gear S3 Frontier and install self-signed homebrew apps. | Samsung Gear S3 Frontier | MIT | 4 | 2026-10 |
| [linux-samsung-smartwatch](https://github.com/casept/linux-samsung-smartwatch) | Mainline-based Linux kernel for Samsung Gear watches (SM-R732, SM-R380/R381) and related boards. | Samsung Gear S2, Samsung Gear 2, Samsung Gear 2 Neo | unknown | 3 | 2026-10 |

## LVGL watch UI

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [ESP-Brookesia](https://github.com/espressif/esp-brookesia) | Espressif's human-machine-interface framework on LVGL, with a watch-style app launcher used by ESP32-S3 smartwatch builds. | ESP32-S3 watch boards | Apache-2.0 | 872 | 2026-12 |
| [ESP32 LVGL watchfaces](https://github.com/fbiego/esp32-lvgl-watchface) | Renders binary watch faces from cheap commercial watches on ESP32 with LVGL, converted by a Kotlin script. | ESP32 watch boards | MIT | 77 | 2025-11 |

## Sensor Watch

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Second Movement](https://github.com/joeycastillo/second-movement) | Community firmware for Sensor Watch, with faces that log activity from the accelerometer board and temperature over time. | Sensor Watch (Casio F-91W board), Sensor Watch Pro | MIT | 139 | 2026-12 |
| [Sensor Watch builder](https://github.com/wryun/sensor-watch-builder) | Web service for configuring and building custom Sensor Watch firmware without a toolchain. | Sensor Watch (Casio F-91W board) | MIT | 21 | 2025-06 |

## Casio F91 Kepler

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [kepler_fw](https://gitlab.com/_Pegor/kepler_fw) | Firmware for the F91 Kepler, an open board that turns a Casio F-91W case into a smartwatch. | F91 Kepler | unknown |  |  |

## Glasses

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [ECHOos](https://github.com/GitGudScrubss/ECHOos) | Firmware and on-device AI for smart glasses assisting people with memory loss. | audio | unknown | 3 | 2026-10 |

## Open-SmartWatch

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Open-SmartWatch OS](https://github.com/Open-Smartwatch/open-smartwatch-os) | ESP32 firmware for the open Open-SmartWatch hardware, with drivers for BMA400/BMI270 motion, pressure, humidity, magnetometer and GPS. | Open-SmartWatch Light, Open-SmartWatch GPS | GPL-3.0 | 1.1k | 2026-09 |

## SMA

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [SMA-Q2 open firmware](https://github.com/Emeryth/sma-q2-oss) (quiet) | Open firmware for the SMA-Q2 / SMA Time watch, which Gadgetbridge supports. | SMA-Q2 | MIT | 71 | 2021-03 |

## Smart scales

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Phicomm S7 scale replacement firmware](https://github.com/Praepes/phicomm-s7-ha) | Replacement ESP8266 firmware for the Phicomm S7 8-electrode body-fat scale, with a CS1258 impedance driver and MQTT output. | Phicomm S7 | MIT | 42 | 2026-09 |

## wasp-os

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [wasp-os](https://github.com/wasp-os/wasp-os) | MicroPython-based watch firmware and development environment; apps are Python files that can read the heart-rate sensor and accelerometer. | PineTime, Colmi P8, Senbono K9 (formerly) | GPL-3.0 | 949 | 2026-12 |

## Wearable connectivity

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Golden Gate](https://github.com/Google-Health-API/golden-gate) (archived) | Fitbit's framework that runs an IP protocol stack over BLE between wearables and phones. | Fitbit wearables | unknown | 313 | 2024-04 |

## ZSWatch

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [ZSWatch](https://github.com/ZSWatch/ZSWatch) | Open hardware and Zephyr firmware for an nRF5340 smartwatch with IMU, pressure, magnetometer and an optional heart-rate/SpO2 extension board. | ZSWatch, ZSWatch WatchDK | GPL-3.0 | 3.5k | 2026-11 |
