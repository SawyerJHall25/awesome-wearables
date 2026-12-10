# Learning

Protocol write-ups, courses, books, talks and communities.

439 projects in 56 groups. Generated from [`data/projects/learning.jsonl`](../data/projects/learning.jsonl); to add one, see [CONTRIBUTING](../CONTRIBUTING.md). [Back to the index](../README.md).

[Protocol write-ups](#protocol-write-ups) · [Teardowns](#teardowns) · [BLE reverse-engineering tools](#ble-reverse-engineering-tools) · [SDK docs](#sdk-docs) · [Legal and terms](#legal-and-terms) · [Communities](#communities) · [Talks](#talks) · [Teardowns and reverse engineering](#teardowns-and-reverse-engineering) · [BLE guides](#ble-guides) · [Docs and wikis](#docs-and-wikis) · [Security papers](#security-papers) · [AFE design notes](#afe-design-notes) · [Courses](#courses) · [Events](#events) · [Sensor selection](#sensor-selection) · [Bluetooth specifications](#bluetooth-specifications) · [Podcasts and newsletters](#podcasts-and-newsletters) · [Surveys with companion lists](#surveys-with-companion-lists) · [Validation reviews](#validation-reviews) · [Huami / Zepp](#huami--zepp) · [Auth keys](#auth-keys) · [Books](#books) · [Device-to-sensor tables](#device-to-sensor-tables) · [FCC filings](#fcc-filings) · [Gadgetbridge](#gadgetbridge) · [Google](#google) · [Withings](#withings) · [Apple](#apple) · [Garmin](#garmin) · [Huawei](#huawei) · [Rings](#rings) · [Xiaomi](#xiaomi) · [Apple HealthKit](#apple-healthkit) · [AsteroidOS](#asteroidos) · [Berry](#berry) · [Bluetooth health services](#bluetooth-health-services) · [Comparisons](#comparisons) · [ECG](#ecg) · [Empatica](#empatica) · [Fitbit](#fitbit) · [Fossil](#fossil) · [Gadgetbridge database](#gadgetbridge-database) · [Linux on watches](#linux-on-watches) · [Movesense](#movesense) · [Ollee](#ollee) · [Oura](#oura) · [Peloton](#peloton) · [PineTime / InfiniTime](#pinetime--infinitime) · [Polar](#polar) · [Raw sensor loggers](#raw-sensor-loggers) · [Samsung](#samsung) · [Sleep Number](#sleep-number) · [Suunto](#suunto) · [Ultrahuman](#ultrahuman) · [Wear OS](#wear-os) · [WHOOP](#whoop)

## Protocol write-ups

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [nRF5x device reverse engineering](https://github.com/curtpw/nRF5x-device-reverse-engineering) (quiet) | Pinouts and notes for nRF51/nRF52 fitness trackers and watches, reused as cheap wearable dev boards. | X9 Pro, B20, CK12, N68, ID107, ID107 Plus and 4 more | unknown | 280 | 2019-07 |
| [Reverse engineering WHOOP 4.0 for fun and freedom](https://github.com/bWanShiTong/reverse-engineering-whoop-post) (quiet) | Step-by-step account of decoding the WHOOP 4.0 strap's BLE protocol: service discovery, Wireshark captures, CRC search and command packets. | WHOOP 4.0 | unknown | 256 | 2024-06 |
| [WatchWitch](https://github.com/seemoo-lab/watchwitch) | Android app implementing the reverse-engineered Apple Watch protocols so a watch can work with Android, including health data. | Apple Watch | GPL-3.0 | 141 | 2025-01 |
| [dt78](https://github.com/fbiego/dt78) (quiet) | Reverse engineering of the DT78 smartwatch's BLE commands, widely reused for cheap watches. | DT78 | unknown | 101 | 2024-07 |
| [ws30](https://github.com/mncoppola/ws30) (quiet) | Files and tools from reverse engineering and hacking the Withings WS-30 scale. | Withings WS-30 | MIT | 73 | 2015-10 |
| [helvetic](https://github.com/micolous/helvetic) (quiet) | Reverse engineering of the Fitbit Aria Wi-Fi scale's upload protocol, with a replacement server. | Fitbit Aria | AGPL-3.0 | 71 | 2018-12 |
| [ringverse protocol (Oura notes)](https://github.com/ringverse/protocol) | Smart-ring protocol notes, currently an Oura folder documenting its Bluetooth messages. | Oura Gen 3, Colmi R02, Oura Ring, Oura, Colmi rings | unknown | 59 | 2026-06 |
| [fitness-firmware (SEEMOO)](https://github.com/seemoo-lab/fitness-firmware) (quiet) | Firmware patching framework from the Fitbit research that lets you modify tracker firmware, e.g. to stream raw sensor data. | Fitbit One, Fitbit Flex, Fitbit Charge HR | GPL-3.0 | 48 | 2023-03 |
| [fitbit-fatbat](https://github.com/mrquincle/fitbit-fatbat) (quiet) | Old notes and code for talking to early Fitbit trackers on Linux. | Fitbit | unknown | 40 | 2014-08 |
| [ZSBand](https://github.com/walidbadar/ZSband) | Reverse engineering of a Xiaomi Mi Band's hardware toward running Zephyr on it. | Xiaomi Smart Band, Mi Band | Apache-2.0 | 33 | 2026-11 |
| [GarminBLE](https://github.com/mjsir911/GarminBLE) (quiet) | A Wireshark Lua dissector and CRC helper for Garmin's Bluetooth protocol. | Garmin watches, Garmin | unknown | 29 | 2021-03 |
| [BLESkagen](https://github.com/phalix/BLESkagen) (quiet) | Documentation of the BLE protocol of Skagen hybrid smartwatches. | Skagen hybrid | unknown | 17 | 2019-05 |
| [Huawhoop](https://github.com/Kuberwastaken/Huawhoop) | Reverse engineering the Huawei Band 10 to pull richer stats than the vendor app shows. | Huawei Band 10 | unknown | 17 | 2026-05 |
| [o2ring-s-protocol](https://github.com/nglessner/o2ring-s-protocol) | Reverse-engineered BLE protocol reference for the Wellue O2Ring-S oximeter ring, with a working Python implementation. | Wellue O2Ring-S | MIT | 16 | 2026-06 |
| [wellue-o2ring-protocol](https://github.com/farolone/wellue-o2ring-protocol) | Documentation of the Wellue O2Ring pulse-oximeter BLE protocol for reading overnight SpO2 recordings. | Wellue O2Ring | MIT | 13 | 2026-01 |
| [Amazfit-RE](https://github.com/wiecosystem/Amazfit-RE) (quiet) | Reverse-engineering notes for early Amazfit devices. | Amazfit | unknown | 12 | 2019-09 |
| [j2208-band-tools](https://github.com/brendangooden/j2208-band-tools) | Protocol documentation and raw BLE client for J2208-family bands (Hume Band V2, 2301B, X3B), including stored history. | Hume Band V2, 2301B, X3B | MIT | 6 | 2026-12 |
| [r02-python](https://github.com/ryan-huang1/r02-python) | Early reverse-engineering effort for the Colmi R02 ring with Python scripts. | Colmi R02 | unknown | 6 | 2024-12 |
| [casio-gshock-bt-proto](https://github.com/dakk/casio-gshock-bt-proto) | Notes on the reverse-engineered Bluetooth protocol of Casio G-Shock watches. | Casio G-Shock | MIT | 5 | 2026-10 |
| [fitbit-air-ble-protocol](https://github.com/jotx19/fitbit-air-ble-protocol) | Decodes the Fitbit Air's stack (IP over BLE, CoAP, DTLS 1.2 PSK) using only an iPhone and Docker. | Fitbit Air | unknown | 5 | 2026-10 |
| [OpenStrap research](https://github.com/OpenStrap/research) | WHOOP 4.0 BLE protocol reference with a single-file client, aimed at reviving straps after the subscription ends. | WHOOP 4.0 | MIT | 5 | 2026-08 |
| [whoop-re](https://github.com/jacc/whoop-re) (quiet) | Notes on WHOOP's private production web API, for reading your own data from its cloud. | WHOOP 4.0, WHOOP | unknown | 5 | 2023-10 |
| [GarminHRM600](https://github.com/mskerwiderski/GarminHRM600) | Reverse-engineered access to the Garmin HRM 600 strap: live heart rate, running dynamics and its stored HR buffer. | Garmin HRM 600 | unknown | 3 | 2026-08 |
| [colmi-ring experiments](https://github.com/lachlanmcalpine/colmi-ring) | Colmi R02 experiments: byte-patched firmware, a measured accelerometer rate ceiling and a ring-based typing decoder. | Colmi R02 | MIT | 2 | 2026-07 |
| [fiband](https://github.com/fiqgant/fiband) | Reverse-engineered BLE protocol and self-hosted dashboard for the LIGE H59 band (HR, SpO2, BP, sleep, steps). | LIGE H59 | unknown | 2 | 2026-08 |
| [p11_smartwatch](https://github.com/tahnok/p11_smartwatch) | Notes, logs and a client from reverse engineering the P11 smartwatch's BLE protocol. | P11 smartwatch | unknown | 2 | 2025-04 |
| [airpods-ble-protocol](https://github.com/entworacy/airpods-ble-protocol) (quiet) | C decoder for the BLE advertisement that AirPods broadcast with battery and case status. | AirPods | unknown | 1 | 2024-05 |
| [blackshark-ring1-protocol](https://github.com/wozibile5555-max/blackshark-ring1-protocol) | Unofficial notes (Chinese) on the Black Shark Ring 1 BLE protocol. | Black Shark Ring 1 | unknown | 1 | 2026-10 |
| [openwatch (BLE recon)](https://github.com/oddballza/openwatch) | BLE reconnaissance on an undocumented smartwatch and the Gadgetbridge drivers it produced, incl. bio-impedance. |  | unknown | 1 | 2026-10 |
| [r11m BLE smart ring sniff](https://github.com/kevontheweb/r11m_ble_smart_ring_sniff) | Captures and notes toward decoding the protocol of the cheap R11M smart ring. | R11M ring | unknown | 1 | 2025-08 |
| [Air5 / GloryFit / Moyoung protocol](https://github.com/WalterSolorzano/air5-smartwatch-reverse-engineering) | Reverse-engineered BLE protocol for Air5, GloryFit and Moyoung watches. | Air5, GloryFit, Moyoung | MIT | 0 | 2026-08 |
| [airpods (L2CAP protocol notes)](https://github.com/sln-jack/airpods) | Reverse engineering of the AirPods L2CAP protocol for pairing, noise control and reading sensors on Linux. | AirPods | unknown | 0 | 2026-12 |
| [amazfit-gts2-mini-re](https://github.com/ZahinTapadar/amazfit-gts2-mini-re) | Notes and scripts on the Amazfit GTS 2 Mini: BLE auth, GATT recon, firmware and watchface formats. | Amazfit GTS 2 Mini | unknown | 0 | 2026-11 |
| [fb150-toolkit](https://github.com/Zorroficator/fb150-toolkit) | Documentation and tools for the Fitbit FB150 sync dongle: USB HID protocol and bootloader. | Fitbit FB150 dongle | MIT | 0 | 2026-12 |
| [haylou-ls05](https://github.com/eralpozcan/haylou-ls05) | Protocol docs and an open client for the Haylou Solar LS05-1 watch, used without the vendor app. | Haylou Solar LS05 | MIT | 0 | 2026-10 |
| [hryfine Ultra 3 protocol](https://github.com/InsertX2k/hryfine_ultra3_com_protocol) | BLE GATT protocol notes for a cheap 'Ultra 3' watch using the Hryfine app. | Ultra 3 (Hryfine) | unknown | 0 | 2026-06 |
| [Miband-Reverse-Engineering](https://github.com/SKernchen/Miband-Reverse-Engineering) | Scripts behind a published method for reverse engineering proprietary BLE in Xiaomi fitness trackers. | Mi Band | unknown | 0 | 2026-07 |
| [mibro-air-protocol](https://github.com/Karimelm05/mibro-air-protocol) | Reverse-engineered Mibro Air watch protocol for steps, heart rate and sleep, with a Python lab and tests. | Mibro Air | MIT | 0 | 2026-10 |
| [openring-gen2](https://github.com/saassteve/openring-gen2) | Open BLE protocol spec for the RingConn Gen 2 ring, with a macOS CLI, Python decoders and a local companion app. | RingConn Gen 2 | MIT | 0 | 2026-11 |
| [oura-ring4-ble](https://github.com/Defying/oura-ring4-ble) | Notes on the Oura Ring 4 BLE protocol with a local console tool for talking to the ring. | Oura Ring 4 | unknown | 0 | 2026-06 |
| [polar-loop-protocol-android](https://github.com/Adri-Fa/polar-loop-protocol-android) | Reverse-engineered BLE, PMD and PFTP protocol library for the screenless Polar Loop Gen 2 band. | Polar Loop Gen 2 | MIT | 0 | 2026-11 |
| [whoopsie-protocol](https://github.com/zordhalo/whoopsie-protocol) | Reverse-engineered WHOOP 4.0 BLE protocol documentation with a reference implementation. | WHOOP 4.0 | unknown | 0 | 2026-11 |
| [zepp-reverse-engineering](https://github.com/bryantalberto13/zepp-reverse-engineering) | BLE protocol, GATT layout and crypto handshake notes for Zepp and the Amazfit Balance. | Amazfit Balance | MIT | 0 | 2026-10 |
| [A modern tale of blinkenlights (Quarkslab)](https://blog.quarkslab.com/modern-tale-blinkenlights.html) | Extracting a 12-euro smartwatch's firmware via an optical side channel using cheap hardware. |  | unknown |  |  |
| [A Watch, a Virtual Machine, and Broken Abstractions](https://atredis.squarespace.com/blog/2020/11/4/garmin-forerunner-235-dion-blazakis) | Deep dive into the Garmin Forerunner 235 firmware and its Monkey C virtual machine. | Garmin Forerunner 235 | docs-only |  |  |
| [Colmi R02 hacker ring review](https://tedium.co/2024/11/08/colmi-r02-hacker-ring-review) | Long review of the Colmi R02 as a hackable ring: its chip, sensors and the community clients. | Colmi R02 | unknown |  |  |
| [Fitbit Air protocol notes (Pebble companion)](https://github.com/medpar/pebble/blob/main/docs/PROTOCOL.md) | Write-up of the Fitbit Air's Bluetooth, DTLS and CoAP protocol from an offline iPhone companion project. | Fitbit Air | MIT |  |  |
| [Gadgetbridge: Bangle.js protocol](https://gadgetbridge.org/internals/specifics/banglejs-protocol) | The JSON-over-Nordic-UART protocol between Gadgetbridge and Bangle.js watches. | Bangle.js | AGPL-3.0 |  |  |
| [Gadgetbridge: FitPro protocol](https://gadgetbridge.org/internals/specifics/fitpro-protocol) | Packet layout of the FitPro band protocol, byte by byte. | FitPro, FitPro bands | AGPL-3.0 |  |  |
| [Gadgetbridge: Garmin BLOB serialization](https://gadgetbridge.org/internals/specifics/garmin-protocol/garmin_blob) | Binary layout Garmin watches use for Connect IQ settings and proxied HTTP data. | Garmin | AGPL-3.0 |  |  |
| [Gadgetbridge: Garmin protobuf messages](https://gadgetbridge.org/internals/specifics/garmin-protocol/protobuf) | Previously undocumented GDISmart protobuf messages used by Garmin watches, field by field. | Garmin | AGPL-3.0 |  |  |
| [Gadgetbridge: Garmin protocol](https://gadgetbridge.org/internals/specifics/garmin-protocol) | Gadgetbridge's description of Garmin's two BLE protocol families, the Multi-Link layer and the GFDI service. | Garmin | AGPL-3.0 |  |  |
| [Gadgetbridge: HPlus protocol](https://gadgetbridge.org/internals/specifics/hplus-protocol) | How HPlus-family bands (e.g. Makibes F68) are configured and read over BLE. | HPlus, Makibes F68, Zeblaze ZeBand | AGPL-3.0 |  |  |
| [Gadgetbridge: Moyoung protocol](https://gadgetbridge.org/internals/specifics/moyoung-protocol) | The V1/V2 protocol behind many Da Fit and COLMI Fit watches, based on Gadgetbridge code and a Wireshark dissector. | Da Fit watches, COLMI Fit watches | AGPL-3.0 |  |  |
| [Gadgetbridge: Pebble datalog](https://gadgetbridge.org/internals/specifics/pebble-datalog) | Deduced format of Pebble's datalogging messages, including health data sent to the phone. | Pebble | AGPL-3.0 |  |  |
| [Gadgetbridge: Ultrahuman protocol](https://gadgetbridge.org/internals/specifics/ultrahuman-protocol) | The Ultrahuman Air ring's BLE attribute protocol as seen between ring and Android app, with device naming and services. | Ultrahuman Air, Ultrahuman Ring Air | AGPL-3.0 |  |  |
| [Gadgetbridge: ZeTime protocol](https://gadgetbridge.org/internals/specifics/zetime-protocol) | Message formats for the MyKronoz ZeTime hybrid watch. | MyKronoz ZeTime | AGPL-3.0 |  |  |
| [Hackaday: a hackable smart ring](https://hackaday.com/2024/06/16/new-part-day-a-hackable-smart-ring) | News piece on Aaron Christophel's Colmi R02 teardown that started the open ring scene. | Colmi R02 | unknown |  |  |
| [Hackaday: custom firmware for cheap fitness trackers](https://hackaday.com/2019/02/20/custom-firmware-for-cheap-fitness-trackers) | Coverage of reflashing cheap nRF52 trackers with custom firmware. | nRF52 fitness trackers | unknown |  |  |
| [Hackaday: making a locked-down wearable work without a subscription](https://hackaday.com/2026/07/15/making-a-locked-down-wearable-work-without-a-subscription) | News coverage of running a WHOOP 4.0 strap without its subscription via the reverse-engineered protocol. | WHOOP 4.0 | unknown |  |  |
| [Hackaday: smartwatch snitches on itself](https://hackaday.com/2024/07/04/smartwatch-snitches-on-itself-and-enables-reverse-engineering) | Coverage of a firmware dump and Ghidra analysis of no-name smartwatches, aided by their own debug output. |  | unknown |  |  |
| [Halo: open source health tracking with wearables](https://huggingface.co/blog/cyrilzakka/halo-introduction) | Blog on building an iOS app for the Colmi ring with AccessorySetupKit and its service UUIDs. | Colmi R02 | unknown |  |  |
| [Haylou Smart Watch 2 reverse-engineering post](https://xortroll.github.io/posts/ls02) | Blog post on decoding the Haylou Smart Watch 2 (LS02) protocol. | Haylou LS02 | unknown |  |  |
| [Hoard of the rings: Colmi BLE trackers](https://blog.smittytone.net/2025/04/09/hoard-of-the-rings-colmi) | Blog on writing a Go/TinyGo command-line client for Colmi rings, with BlueZ pairing quirks. | Colmi R02 | unknown |  |  |
| [Honor band protocol notes (gist)](https://gist.github.com/psolyca/68fdfee0960737c1234f8d7f7a6c143a) | Notes on the Honor/Huawei link protocol v3 handshake and encrypted traffic, written during Gadgetbridge support work. | Honor Band, Huawei Band | unknown |  |  |
| [How I hacked my smart bracelet (Securelist)](https://securelist.com/how-i-hacked-my-smart-bracelet/69369) | Kaspersky researcher's walk-through of connecting to and controlling a fitness band over BLE without authentication. |  | unknown |  |  |
| [LibrePods AAP definitions](https://github.com/librepods-org/librepods/blob/main/docs/AAP%20Definitions.md) | LibrePods' write-up of Apple Accessory Protocol packets AirPods use for battery, noise control and head tracking. | AirPods | GPL-3.0 |  |  |
| [openrd BLE running dynamics](https://codeberg.org/samdumont/openrd-ble-running-dynamics) | Protocol notes and the story of decoding the Garmin HRM 600 path, building on Gadgetbridge's Garmin transport docs. | Garmin HRM 600 | unknown |  |  |
| [The 12 euro privacy rebellion (smart ring RE)](https://personal-site-2gk.pages.dev/blog/ring-reverse-engineering) | Blog walk-through of decoding a cheap smart ring's 16-byte BLE packets and building a private app. | generic smart ring | unknown |  |  |

## Teardowns

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [M6 fitness band reverse engineering (rbaron)](https://github.com/rbaron/m6-reveng) (archived) | Hardware notes, pin map and SWS debugging tools for a $7 M6 fitness band, enough to dump and reflash it. | M6 smart band, M6 band | MIT | 68 | 2021-06 |
| [Amazon Halo teardown (hackaday.io)](https://hackaday.io/project/176599-amazon-halo-teardown) | Community teardown of the screenless Amazon Halo band naming its PPG front end, IMU, temperature sensors and microphones. | Amazon Halo Band | unknown |  |  |
| [CGM teardown: Dexcom G7 and FreeStyle Libre 3 (Becky Stern)](https://beckystern.com/2025/03/19/cgm-teardown-dexcom-g7-and-freestyle-libre-3) | Teardown with CT scans comparing the electronics inside a Dexcom G7 and a FreeStyle Libre 3 glucose sensor. | Dexcom G7, FreeStyle Libre 3 | unknown |  |  |
| [Dexcom Stelo CGM teardown (Andy Kong)](https://andykong.org/blog/cgmteardown1) | Personal blog teardown of the over-the-counter Dexcom Stelo glucose sensor explaining the needle chemistry and board. | Dexcom Stelo | unknown |  |  |
| [EEVblog #665: Polar Wearlink heart rate transmitter teardown](https://www.eevblog.com/2014/09/24/eevblog-665-polar-wearlink-heart-rate-transmitter-teardown) | Video teardown of a Polar chest-strap heart rate transmitter, plus an attempt to decode the signal it sends using an oscilloscope. | Polar Wearlink | proprietary |  |  |
| [Hackaday: fitness tracker tag](https://hackaday.com/tag/fitness-tracker) | Running archive of Hackaday write-ups on opening, reverse-engineering and reflashing fitness trackers, each linking the original teardown. |  | proprietary |  |  |
| [Hacking a $25 nRF51 activity tracker (hackaday.io)](https://hackaday.io/project/108585-hacking-a-25-nrf51-arm-cortex-activity-tracker) | Reverse-engineering log turning a generic M3 fitness band into a development board, with its sensor chips identified. | M3 activity tracker | unknown |  |  |
| [iFixit: ActiGraph GT3X+ teardown](https://www.ifixit.com/Teardown/ActiGraph+GT3X-plus+Teardown/166217) | Community teardown of the research-grade ActiGraph GT3X+ accelerometer used in many activity studies. | ActiGraph GT3X+ | CC-BY-NC-SA-3.0 |  |  |
| [iFixit: Apple Watch (1st gen) teardown](https://www.ifixit.com/Teardown/Apple+Watch+Teardown/40655) | Step-by-step photo teardown of the first Apple Watch with chips labelled, including the parts inside the heart-rate sensor package. | Apple Watch (1st gen) | CC-BY-NC-SA-3.0 |  |  |
| [iFixit: Apple Watch Series 2 teardown](https://www.ifixit.com/Teardown/Apple+Watch+Series+2+Teardown/67385) | Photo teardown of the Apple Watch Series 2 identifying the barometer, IMU, NFC and capacitive sensing chips. | Apple Watch Series 2 | CC-BY-NC-SA-3.0 |  |  |
| [iFixit: Apple Watch Series 3 teardown](https://www.ifixit.com/Teardown/Apple+Watch+Series+3+Teardown/97521) | Photo teardown of the Apple Watch Series 3 with chip markings for the IMU, barometer, secure MCU and NFC parts. | Apple Watch Series 3 | CC-BY-NC-SA-3.0 |  |  |
| [iFixit: Apple Watch Series 4 teardown](https://www.ifixit.com/Teardown/Apple+Watch+Series+4+Teardown/113044) | Photo teardown of the first Apple Watch with ECG electrodes, showing the redesigned optical sensor and electrode layout on the back. | Apple Watch Series 4 | CC-BY-NC-SA-3.0 |  |  |
| [iFixit: Basis B1 fitness tracker teardown](https://www.ifixit.com/Teardown/Basis+B1+Fitness+Tracker+Teardown/23881) | Detailed teardown of the Basis B1 band, an early multi-sensor tracker, naming its two temperature sensors and accelerometer. | Basis B1 | CC-BY-NC-SA-3.0 |  |  |
| [iFixit: Fitbit Charge 5 teardown](https://www.ifixit.com/Teardown/Fitbit+Charge+5+Teardown/182321) | Community teardown of the Fitbit Charge 5 that identifies its combined optical, ECG and bioimpedance front end. | Fitbit Charge 5 | CC-BY-NC-SA-3.0 |  |  |
| [iFixit: Fitbit Flex teardown](https://www.ifixit.com/Teardown/Fitbit+Flex+Teardown/16050) | Photo teardown of the early Fitbit Flex wristband showing its accelerometer-only design and BLE SoC. | Fitbit Flex | CC-BY-NC-SA-3.0 |  |  |
| [iFixit: Fitbit One teardown](https://www.ifixit.com/Teardown/Fitbit+One+Teardown/19889) | Photo teardown of the Fitbit One clip tracker showing its microcontroller and accelerometer. | Fitbit One | CC-BY-NC-SA-3.0 |  |  |
| [iFixit: Fitbit Sense teardown](https://www.ifixit.com/Teardown/Fitbit+Sense+Teardown/137130) | Photo teardown of the Fitbit Sense naming its ECG/EDA front end, sensor-hub IMU, GPS and application processor. | Fitbit Sense | CC-BY-NC-SA-3.0 |  |  |
| [iFixit: Fitbit Surge teardown](https://www.ifixit.com/Teardown/FitBit+Surge+Teardown/42344) | Photo teardown of the Fitbit Surge GPS watch with its MCU, GPS receiver, Bluetooth controller and flash identified. | Fitbit Surge | CC-BY-NC-SA-3.0 |  |  |
| [iFixit: FreeStyle Libre 2 sensor teardown](https://www.ifixit.com/Teardown/FreeStyle+Libre+2+Sensor+Teardown/137719) | Community teardown of an Abbott FreeStyle Libre 2 glucose sensor showing its two-chip NFC plus Bluetooth design. | FreeStyle Libre 2 | CC-BY-NC-SA-3.0 |  |  |
| [iFixit: Garmin Forerunner 245 Music teardown](https://www.ifixit.com/Teardown/Garmin+Forerunner+245+Music+Teardown/150396) | Community teardown of a Garmin Forerunner listing each main chip with a datasheet link. | Garmin Forerunner 245 Music | CC-BY-NC-SA-3.0 |  |  |
| [iFixit: Garmin Forerunner 735XT teardown](https://www.ifixit.com/Teardown/Garmin+Forerunner+735XT+Teardown/117852) | Community teardown of a Garmin multisport watch noting its several Cortex-M4 microcontrollers and GNSS receiver. | Garmin Forerunner 735XT | CC-BY-NC-SA-3.0 |  |  |
| [iFixit: Garmin Vivosmart teardown](https://www.ifixit.com/Teardown/Garmin+Vivosmart+Teardown/54315) | Photo teardown of the first Garmin Vivosmart band, naming its BLE/ANT SoC, touch controller and charge IC. | Garmin Vivosmart | CC-BY-NC-SA-3.0 |  |  |
| [iFixit: Google Pixel Watch 4 chip ID](https://www.ifixit.com/Teardown/Google+Pixel+Watch+4+Chip+ID/197389) | Labelled board photos naming the chips in the Pixel Watch 4, including its low-power co-processor and IMU. | Google Pixel Watch 4 | CC-BY-NC-SA-3.0 |  |  |
| [iFixit: Huawei Watch 3 chip ID](https://www.ifixit.com/Teardown/Huawei+Watch+3+Chip+ID/144001) | Labelled board photos naming the chips in the Huawei Watch 3, including its Ambiq Apollo4 SoC and GNSS. | Huawei Watch 3 | CC-BY-NC-SA-3.0 |  |  |
| [iFixit: Motorola Moto 360 teardown](https://www.ifixit.com/Teardown/Motorola+Moto+360+Teardown/28891) | Photo teardown of the first-gen Moto 360 identifying its pulse-oximeter front end, IMU and processor. | Motorola Moto 360 (1st gen) | CC-BY-NC-SA-3.0 |  |  |
| [iFixit: OnePlus Watch teardown](https://www.ifixit.com/Teardown/OnePlus+Watch+Teardown/143532) | Photo teardown of the OnePlus Watch showing its back-cover sensor flex with heart rate, SpO2 and barometer. | OnePlus Watch | CC-BY-NC-SA-3.0 |  |  |
| [iFixit: Oura Ring 2 teardown](https://www.ifixit.com/Teardown/Oura+Ring+2+Teardown/135207) | Community teardown of the Oura Ring 2 showing the ring's flex board, IR LEDs, photodiode and wireless charging layout. | Oura Ring 2 | CC-BY-NC-SA-3.0 |  |  |
| [iFixit: Pebble Time teardown](https://www.ifixit.com/Teardown/Pebble+Time+Teardown/42382) | Photo teardown of the Pebble Time smartwatch naming its MCU, IMU, magnetometer and Bluetooth controller. | Pebble Time | CC-BY-NC-SA-3.0 |  |  |
| [iFixit: Samsung Galaxy Ring chip ID](https://www.ifixit.com/Teardown/Samsung+Galaxy+Ring+Chip+ID/176114) | Labelled photos of the Galaxy Ring's flex board naming its BLE SoC, PMIC, NFC tag and optical parts. | Samsung Galaxy Ring | CC-BY-NC-SA-3.0 |  |  |
| [iFixit: Samsung Galaxy Watch teardown](https://www.ifixit.com/Teardown/Samsung+Galaxy+Watch+Teardown/117519) | Photo teardown of the original Samsung Galaxy Watch identifying its heart-rate AFE, barometer, GPS sensor hub and radios. | Samsung Galaxy Watch (2018) | CC-BY-NC-SA-3.0 |  |  |
| [iFixit: Samsung Galaxy Watch Ultra chip ID](https://www.ifixit.com/Teardown/Samsung+Galaxy+Watch+Ultra+Chip+ID/175327) | Labelled board photos naming every identifiable chip in the Galaxy Watch Ultra, including its biosensing front end. | Samsung Galaxy Watch Ultra | CC-BY-NC-SA-3.0 |  |  |
| [iFixit: Samsung Galaxy Watch3 teardown](https://www.ifixit.com/Teardown/Samsung+Galaxy+Watch3+Teardown/135891) | Photo teardown of the Galaxy Watch3 naming its optical biosensing AFE, IMU, pressure sensor and SiP. | Samsung Galaxy Watch3 | CC-BY-NC-SA-3.0 |  |  |
| [iFixit: Samsung Galaxy Watch4 and Watch4 Classic teardown](https://www.ifixit.com/Teardown/Samsung+Galaxy+Watch4+and+Watch4+Classic+Teardown/144595) | Photo teardown of the Galaxy Watch4 pair showing the BioActive sensor board and its single front-end chip. | Samsung Galaxy Watch4, Samsung Galaxy Watch4 Classic | CC-BY-NC-SA-3.0 |  |  |
| [iFixit: Samsung Gear Fit teardown](https://www.ifixit.com/Teardown/Samsung+Gear+Fit+Teardown/24029) | Photo teardown of the original Samsung Gear Fit band with its MCU, IMU and radio identified. | Samsung Gear Fit | CC-BY-NC-SA-3.0 |  |  |
| [iFixit: Withings Body Cardio teardown](https://www.ifixit.com/Teardown/Withings+Body+Cardio+Teardown/74987) | Photo teardown of a Withings smart scale naming its body-composition front end, MCU and radio. | Withings Body Cardio | CC-BY-NC-SA-3.0 |  |  |
| [iFixit: Withings GO teardown](https://www.ifixit.com/Teardown/Withings+GO+Teardown/66776) | Photo teardown of the Withings GO e-ink activity tracker showing its coin-cell, accelerometer-only design. | Withings GO | CC-BY-NC-SA-3.0 |  |  |
| [iFixit: Xiaomi Mi Band 3 teardown](https://www.ifixit.com/Teardown/Mi+Band+3+Teardown/139902) | Short community teardown of the Mi Band 3 identifying its main Bluetooth SoC. | Xiaomi Mi Band 3 | CC-BY-NC-SA-3.0 |  |  |
| [iFixit: Xiaomi Mi Watch teardown](https://www.ifixit.com/Teardown/Xiaomi+Mi+Watch+Teardown/130132) | Photo teardown of Xiaomi's first Wear OS watch with the main board chips and the separate heart-rate sensor board. | Xiaomi Mi Watch (XMWT01) | CC-BY-NC-SA-3.0 |  |  |
| [Oura Ring teardown, Gen 3 and Gen 2 (Becky Stern)](https://beckystern.com/2022/04/17/oura-ring-teardown-gen-3-and-gen-2) | Photo teardown comparing the Oura Ring Gen 3 and Gen 2 boards, LEDs, photodiodes and batteries. | Oura Ring Gen 3, Oura Ring Gen 2 | unknown |  |  |
| [SMA Q3 hackable nRF52840 watch (hackaday.io)](https://hackaday.io/project/175577-hackable-nrf52840-smart-watch) | Community reverse-engineering log of the SMA Q3 watch, the hardware later sold as Bangle.js 2, with its sensor chips and pins. | SMA Q3, Bangle.js 2 | unknown |  |  |
| [SMA-Q2 color open source smartwatch (hackaday.io)](https://hackaday.io/project/85463-color-open-source-smartwatch) | Reverse-engineering and open firmware project for the SMA-Q2 (SMA TIME) watch with its chip list and pin mapping. | SMA-Q2 | unknown |  |  |
| [Teardown Tuesday: Fitbit Charge (All About Circuits)](https://www.allaboutcircuits.com/news/teardown-tuesday-fitbit-charge-fitness-tracker) | Engineering-press teardown of the original Fitbit Charge naming its MCU, Bluetooth IC, accelerometer and barometer. | Fitbit Charge | proprietary |  |  |
| [TechInsights: Apple Watch Series 3 teardown](https://techinsights.com/blog/apple-watch-series-3-teardown) | Openly readable engineering teardown of the Apple Watch Series 3 LTE with die markings for its modem, memory and capacitive controllers. | Apple Watch Series 3 | proprietary |  |  |
| [TechInsights: Fire-Boltt King teardown summary](https://www.techinsights.com/blog/deep-dive-teardown-fire-boltt-king-bsw159-smartwatch) | Teardown summary finding that a budget smartwatch senses heart rate with a single ambient light sensor rather than a PPG module. | Fire-Boltt King BSW159, Apple Watch SE (2022) | proprietary |  |  |
| [TechInsights: Fitbit Luxe teardown](https://www.techinsights.com/blog/teardown/fitbit-luxe-teardown) | Openly readable teardown blog on the Fitbit Luxe noting its switch to an Ambiq low-power MCU. | Fitbit Luxe | proprietary |  |  |
| [TechInsights: Garmin Forerunner 965 teardown summary](https://www.techinsights.com/blog/deep-dive-teardown-garmin-forerunner-965-a04578-smartwatch) | Openly readable summary of TechInsights' Forerunner 965 teardown naming the main MCU, sensor-hub MCU and radios. | Garmin Forerunner 965 | proprietary |  |  |
| [TechInsights: Oura Ring Gen 4 teardown summary](https://www.techinsights.com/ja/node/59803) | Openly readable summary of TechInsights' Oura Ring 4 teardown with cost notes and the key ICs; the full report is paid. | Oura Ring 4, Oura Ring Gen 3 | proprietary |  |  |
| [TechInsights: smart ring sensor technology](https://www.techinsights.com/blog/smart-ring-sensor-technology-2026) | Openly readable overview of four current-generation smart ring teardowns comparing PPG, ECG and motion sensor approaches. | Oura Ring 5, RingConn Gen 3, Circular Ring 2, Ultrahuman Ring Pro | proprietary |  |  |
| [TechInsights: Xiaomi Mi Band 4 teardown summary](https://www.techinsights.com/products/ddt-2005-811) | Openly readable summary of a paid teardown of the Mi Band 4 naming its SoC vendor and flash supplier. | Xiaomi Mi Band 4 | proprietary |  |  |
| [Ultrahuman Ring Air teardown (DigiKey Maker.io)](https://www.digikey.com/en/maker/blogs/2024/ultrahuman-ring-air-teardown) | Photo teardown of the Ultrahuman Ring Air with a numbered component list of its flex board. | Ultrahuman Ring Air | unknown |  |  |
| [WHOOP 4.0 vs 5.0 sensor architecture (the5krunner)](https://the5krunner.com/2025/06/16/whoop-4-0-vs-whoop-5-0-sensor-architecture-changes-detailed-technical-content) | Blog compilation comparing WHOOP 4.0, 5.0 and MG sensor boards from teardown reports and FCC filings. | WHOOP 4.0, WHOOP 5.0, WHOOP MG | proprietary |  |  |

## BLE reverse-engineering tools

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Ghidra](https://github.com/NationalSecurityAgency/ghidra) | Reverse engineering suite used on wearable firmware dumps and native companion-app libraries. |  | Apache-2.0 | 103k | 2026-12 |
| [jadx](https://github.com/skylot/jadx) | Android DEX-to-Java decompiler, the standard way to read a wearable companion app's protocol code. |  | Apache-2.0 | 52k | 2026-12 |
| [bettercap](https://github.com/bettercap/bettercap) | Network recon and MITM tool with a BLE module for enumerating and writing GATT characteristics. |  | GPL-3.0 | 20k | 2026-12 |
| [react-native-ble-plx](https://github.com/dotintent/react-native-ble-plx) | React Native BLE library behind several open wearable companion apps. |  | Apache-2.0 | 3.4k | 2026-03 |
| [Bleak](https://github.com/hbldh/bleak) | Cross-platform async Python BLE client; the usual base for scripts that probe and read wearables. |  | MIT | 2.6k | 2026-11 |
| [Nordic Android BLE Library](https://github.com/nordicsemi/Android-BLE-Library) | Android BLE library that handles queues and bonding, used by many open companion apps. |  | BSD-3-Clause | 2.4k | 2026-12 |
| [Ubertooth](https://github.com/greatscottgadgets/ubertooth) | Open hardware, firmware and software for a 2.4 GHz Bluetooth sniffing radio. |  | GPL-2.0 | 2.2k | 2026-11 |
| [btlejack](https://github.com/virtualabs/btlejack) (quiet) | BLE sniffing, jamming and connection-hijacking toolkit running on micro:bit or nRF51 boards. |  | MIT | 2.1k | 2024-08 |
| [nRF Connect for Android (docs and tracker)](https://github.com/nordicsemi/Android-nRF-Connect) | Documentation for Nordic's nRF Connect app, the common tool for scanning a wearable's services and poking characteristics. |  | unknown | 1.7k | 2025-08 |
| [bluepy](https://github.com/IanHarvey/bluepy) (quiet) | Python BLE interface for Linux used in many older wearable scripts. |  | unknown | 1.6k | 2024-06 |
| [Sniffle](https://github.com/nccgroup/Sniffle) | Bluetooth 4/5 LE sniffer firmware and host tools for cheap TI boards, for capturing traffic between a band and its phone. |  | GPL-3.0 | 1.2k | 2025-09 |
| [Kable](https://github.com/JuulLabs/kable) | Kotlin Multiplatform coroutine BLE library for Android, iOS and the browser. |  | Apache-2.0 | 1.2k | 2026-12 |
| [btleplug](https://github.com/deviceplug/btleplug) | Cross-platform Rust host BLE library used by several open wearable clients. |  | unknown | 1.2k | 2026-10 |
| [BlueZ](https://github.com/bluez/bluez) | The Linux Bluetooth stack, with bluetoothctl and btmon for exploring and logging wearable connections. |  | GPL-2.0 | 1.2k | 2026-12 |
| [SimpleBLE](https://github.com/simpleble/simpleble) | Cross-platform C++ BLE library with Python bindings. |  | unknown | 1.2k | 2026-12 |
| [flutter_blue_plus](https://github.com/chipweinberger/flutter_blue_plus) | Flutter BLE plugin for Android, iOS, macOS and Linux used by open wearable apps. |  | unknown | 1k | 2026-11 |
| [crackle](https://github.com/mikeryan/crackle) (quiet) | Cracks legacy BLE pairing and decrypts captured traffic. |  | BSD-2-Clause | 984 | 2021-08 |
| [GATTacker](https://github.com/securing/gattacker) (quiet) | Node.js BLE man-in-the-middle tool for cloning a device and watching what its app sends. |  | MIT | 858 | 2022-01 |
| [noble (community)](https://github.com/abandonware/noble) | Community fork of noble, the Node.js BLE central module. |  | MIT | 601 | 2025-02 |
| [Bumble](https://github.com/google/bumble) | Full Bluetooth stack in Python from Google, handy for emulating a wearable or a phone in tests. |  | Apache-2.0 | 598 | 2026-12 |
| [BLESSED for Android](https://github.com/weliem/blessed-android) | Android BLE library with examples for standard heart-rate, blood-pressure and glucose devices. |  | MIT | 597 | 2026-05 |
| [Mirage](https://github.com/RCayre/mirage) | Modular framework for wireless security analysis with BLE sniffing, MITM and GATT tooling. |  | MIT | 326 | 2025-04 |
| [BreakMi toolkit](https://github.com/Skiti/BreakMi) (quiet) | Toolkit that reimplements Xiaomi's tracker security protocols and automates the BreakMi attacks. | Mi Band 2, Mi Band 3, Mi Band 4, Mi Band 5, Mi Band 6 | MIT | 28 | 2023-04 |
| [iphone-protocol-sniffer](https://github.com/profitpioneer/iphone-protocol-sniffer) | Captures decrypted HCI and Wi-Fi traffic between an iPhone and a device without a hardware sniffer. |  | MIT | 5 | 2026-05 |
| [xiaomi-band-ios-export](https://github.com/artyomxx/xiaomi-band-ios-export) | Exports Smart Band 10 data and its auth key from the Mi Fitness iOS app sandbox. | Xiaomi Smart Band 10 | unknown | 4 | 2026-06 |
| [BTLeTool](https://github.com/NullString1/BTLeTool) | Android app for parsing btsnoop logs on the phone while reverse engineering a device. |  | MIT | 3 | 2025-05 |
| [amaztoken](https://github.com/LiveByTheCode/amaztoken) | Android app that retrieves Huami/Zepp auth keys for Gadgetbridge. | Amazfit, Zepp OS, Zepp | MIT | 2 | 2026-03 |
| [PebbleDissector](https://github.com/pieterjm/PebbleDissector) (quiet) | A Wireshark dissector for the Pebble smartwatch's serial protocol. | Pebble | GPL-2.0 | 2 | 2015-03 |
| [xiaomi-ble-key-fetcher](https://github.com/paololeoniacn/xiaomi-ble-key-fetcher) | Fetches BLE auth keys and miio tokens from Xiaomi or Zepp Life accounts for Mi Band and Amazfit devices. | Mi Band, Amazfit | unknown | 1 | 2026-08 |
| [huafetcher](https://github.com/sonodavide/huafetcher) | Desktop and Android GUI around huami-token for fetching auth keys and aGPS data. | Amazfit, Mi Band | unknown | 0 | 2026-06 |
| [miband-notify](https://github.com/dendoh/miband-notify) | Python BLE notifications for the Xiaomi Smart Band 8, with rooted-Android auth-key extraction and ESP32 porting notes. | Xiaomi Smart Band 8 | AGPL-3.0 | 0 | 2026-10 |
| [miband11-probe](https://github.com/Berkayr/miband11-probe) | Pairs a Xiaomi Smart Band 11 on Linux without Mi Fitness and recovers its auth key, with notes on the bind flow. | Xiaomi Smart Band 11 | unknown | 0 | 2026-12 |
| [Frida](https://frida.re/docs/home) | Dynamic instrumentation toolkit used to hook companion apps and pull auth keys or decrypted packets. |  | unknown |  |  |
| [Huawei band Wireshark dissector (gist)](https://gist.github.com/psolyca/b91f4126bdbf5ef5e8c19f0007b59fbe) | A Wireshark dissector for the Huawei/Honor band Bluetooth protocol. | Huawei Band, Honor Band | unknown |  |  |

## SDK docs

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Wear OS samples](https://github.com/android/wear-os-samples) | Google's official Wear OS sample apps and watch faces. | Wear OS watches | Apache-2.0 | 1.4k | 2026-12 |
| [Android health samples](https://github.com/android/health-samples) | Google's samples for Health Services on Wear OS and Health Connect, including exercise and passive heart-rate data. | Wear OS watches | Apache-2.0 | 349 | 2026-12 |
| [watchOS heart rate streaming sample](https://github.com/coolioxlr/watchOS-2-heartrate) (quiet) | Widely copied example of starting a workout session and streaming heart rate on watchOS. | Apple Watch | unknown | 341 | 2019-10 |
| [Tizen C# samples](https://github.com/Samsung/Tizen-CSharp-Samples) | Samsung's Tizen .NET samples, including wearable sensor and heart-rate examples. | Samsung Gear S2, Samsung Gear S3, Samsung Galaxy Watch (Tizen) | Apache-2.0 | 243 | 2026-08 |
| [Connect IQ samples explained](https://github.com/Likenttt/garmin-connectiq-samples-brief-explanations) | Notes and explanations of Garmin's Connect IQ sample programs, in Chinese and English. | Garmin Connect IQ watches, Garmin | MIT | 145 | 2026-08 |
| [Fitbit HR meter sample](https://github.com/Google-Health-API/sdk-hr-meter) (archived) | Fitbit's official sample app reading the heart-rate sensor. | Fitbit Versa, Fitbit Versa 2, Fitbit Versa 3, Fitbit Sense, Fitbit Ionic | MIT | 81 | 2023-03 |
| [Wear Engine demo](https://github.com/HMS-Core/hms-wear-engine-demo) | Huawei's sample code for the Wear Engine kit. | Huawei Watch (HarmonyOS), Huawei Watch GT (Lite Wearable) | unknown | 41 | 2026-11 |
| [Versa 4 / Sense 2 SDK guide](https://github.com/yeohongred/fitbit-versa4-sense2-sdk) | Unofficial guide to SDK development for the Fitbit Versa 4 and Sense 2. | Fitbit Versa 4, Fitbit Sense 2 | MIT | 21 | 2025-06 |
| [HarmonyOS wearable dev guide](https://github.com/megaacheyounes/harmonyos-dev-guide) | Getting-started guide for HarmonyOS development on wearables and lite wearables. | Huawei Watch (HarmonyOS), Huawei Watch GT (Lite Wearable) | unknown | 11 | 2025-10 |
| [Pebble health watchface example](https://github.com/pebble-examples/health-watchface) (quiet) | Reference source of Pebble's Stride health watch face, showing the HealthService API. | Pebble, Pebble Time, Pebble Time Steel, Pebble 2 | MIT | 10 | 2016-10 |
| [HarmonyOS wearable developer guides](https://github.com/Explore-In-HMOS/hmos-user-guides) | Developer guides for Huawei wearables covering Health Service Kit and sport-watch development. | Huawei wearables | unknown | 9 | 2026-08 |
| [Pebble health steps remote](https://github.com/pebble-examples/health-steps-remote) (quiet) | Official Pebble example watch face that uploads step data to a server. | Pebble, Pebble Time, Pebble Time Steel, Pebble 2 | MIT | 8 | 2016-10 |
| [polar](https://github.com/api-evangelist/polar) | Independent profile of Polar's public API surface, from an APIs.json catalogue. | Polar | unknown | 3 | 2026-10 |
| [CMBatchedSensorManager](https://developer.apple.com/documentation/coremotion/cmbatchedsensormanager) | Apple API that delivers high-rate accelerometer and device-motion batches to a watchOS app during a workout session. | Apple Watch, Apple Watch Series 8+, Apple Watch Ultra | proprietary |  |  |
| [CMSensorRecorder](https://developer.apple.com/documentation/coremotion/cmsensorrecorder) | Core Motion's sensor recorder: Apple Watch logs raw accelerometer samples in the background for later retrieval by your app. | Apple Watch | proprietary |  |  |
| [Connect IQ SDK overview](https://developer.garmin.com/connect-iq/overview) | Garmin's documentation for Connect IQ, the Monkey C app platform for watch faces, data fields, widgets and apps on Garmin watches. | Garmin Connect IQ watches | proprietary, registration |  |  |
| [Connect IQ Toybox.Sensor API](https://developer.garmin.com/connect-iq/api-docs/Toybox/Sensor.html) | Connect IQ Sensor API reference: on-watch apps can register for high-rate accelerometer, gyroscope and heart-rate beat-interval data. | Garmin Connect IQ watches, Garmin watches | proprietary |  |  |
| [Connect IQ Toybox.SensorHistory API](https://developer.garmin.com/connect-iq/api-docs/Toybox/SensorHistory.html) | API reference for reading the watch's stored history of heart rate, stress, body battery, SpO2, temperature and elevation. | Garmin Connect IQ watches | proprietary |  |  |
| [Connect IQ Toybox.SensorLogging API](https://developer.garmin.com/connect-iq/api-docs/Toybox/SensorLogging.html) | API reference for writing raw accelerometer and gyroscope samples into the activity's FIT file from a Connect IQ app. | Garmin Connect IQ watches | proprietary |  |  |
| [Fitbit developer docs](https://dev.fitbit.com) | Fitbit SDK documentation for JavaScript apps and clock faces on Fitbit OS, including accelerometer, gyroscope and heart-rate APIs. | Fitbit Versa, Fitbit Versa 2, Fitbit Versa 3, Fitbit Sense, Fitbit Ionic | proprietary |  |  |
| [Garmin Health SDK](https://developer.garmin.com/health-sdk/overview) | Garmin's partner mobile SDKs that stream or log heart rate, beat intervals, SpO2, respiration and raw accelerometer and gyroscope from Garmin wearables. | Garmin wearables (partner programme), Garmin watches, Garmin vivosmart 5, Garmin Venu | proprietary, paid |  |  |
| [Health Services on Wear OS](https://developer.android.com/health-and-fitness/guides/health-services) | Android documentation for Health Services, the Wear OS API for heart rate, steps, exercise and passive health data. | Wear OS watches | docs-only |  |  |
| [HKHeartbeatSeriesSample](https://developer.apple.com/documentation/healthkit/hkheartbeatseriessample) | HealthKit's heartbeat series type: beat-to-beat timestamps the watch records during HRV readings and sleep. | Apple Watch | proprietary |  |  |
| [HKWorkoutSession](https://developer.apple.com/documentation/healthkit/hkworkoutsession) | HealthKit API that keeps a watchOS app running during a workout and streams live heart rate and energy. | Apple Watch | proprietary |  |  |
| [Huawei Wear Engine](https://developer.huawei.com/consumer/en/hms/huawei-wearengine) | Huawei WearEngine: phone-to-watch messaging and sensor access for Huawei wearables, including some raw sensor data for approved apps. | Huawei Watch (HarmonyOS), Huawei Watch GT (Lite Wearable), Huawei Watch GT 5, Huawei Watch 4 | proprietary, application |  |  |
| [Pebble accelerometer guide](https://developer.rebble.io/guides/events-and-services/accelerometer) | Guide to raw accelerometer sampling (batched samples at up to 100 Hz) and tap events on Pebble. | Pebble, Pebble Time, Pebble Time Steel, Pebble Time Round, Pebble 2, Pebble 2 Duo and 2 more | Apache-2.0 |  |  |
| [Pebble Datalogging guide](https://developer.rebble.io/guides/communication/datalogging) | Guide to the Datalogging API, which buffers sensor records on the watch and ships them to the phone in the background. | Pebble, Pebble Time, Pebble Time Steel, Pebble Time Round, Pebble 2, Pebble 2 Duo and 2 more | Apache-2.0 |  |  |
| [Pebble developer docs (Rebble)](https://developer.rebble.io) | Rebble-hosted archive of the Pebble SDK guides and C/JS API reference. | Pebble, Pebble Time, Pebble Time Steel, Pebble Time Round, Pebble 2 | Apache-2.0 |  |  |
| [Pebble developer site (Core Devices)](https://developer.repebble.com) | Current Pebble developer documentation and SDK guides hosted by Core Devices. | Pebble, Pebble Time, Pebble Time Steel, Pebble Time Round, Pebble 2, Pebble 2 Duo and 2 more | docs-only |  |  |
| [Pebble Health guide](https://developer.rebble.io/guides/events-and-services/health) | Guide to using Pebble Health data (steps, sleep, heart rate, minute-level history) in watchapps. | Pebble, Pebble Time, Pebble Time Steel, Pebble Time Round, Pebble 2, Pebble 2 Duo and 2 more | Apache-2.0 |  |  |
| [Pebble HealthService API](https://developer.rebble.io/docs/c/Foundation/Event_Service/HealthService) | C API reference for reading steps, sleep, active minutes and heart rate from Pebble's health system inside an app. | Pebble, Pebble Time, Pebble Time Steel, Pebble Time Round, Pebble 2, Pebble 2 Duo and 2 more | Apache-2.0 |  |  |
| [Samsung Health Sensor SDK](https://developer.samsung.com/health/sensor/overview.html) | Samsung's on-watch SDK for raw PPG, ECG and accelerometer plus HR with beat intervals, SpO2, skin temperature, BIA and EDA on Galaxy Watch4 and later. | Samsung Galaxy Watch4 and later, Galaxy Watch4, Galaxy Watch5, Galaxy Watch6, Galaxy Watch7, Galaxy Watch8 | proprietary, application |  |  |
| [SuuntoPlus](https://apizone.suunto.com/suuntoplus) | Suunto's developer page for SuuntoPlus sports apps, small JavaScript apps that run during workouts on recent Suunto watches. | Suunto Race, Suunto Vertical, Suunto 9 Peak Pro, Suunto Ocean | proprietary, registration |  |  |
| [Zepp OS documentation](https://docs.zepp.com) | Zepp OS developer documentation for on-watch mini-programs, including sensor APIs for heart rate, accelerometer and gyroscope on Amazfit watches. | Amazfit Zepp OS watches, Xiaomi Smart Band 7, Amazfit GTR 4, Amazfit Balance, Amazfit T-Rex 3 | Apache-2.0 |  |  |

## Legal and terms

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Abbott DMCA notice: DiaBox (2021)](https://github.com/github/dmca/blob/master/2021/08/2021-08-17-abbott.md) | Abbott's takedown of DiaBox releases that bundled code from its LibreLink program. | FreeStyle Libre | unknown |  |  |
| [Abbott DMCA notice: FreeStyle-Libre-3-patch (Aug 2023)](https://github.com/github/dmca/blob/master/2023/08/2023-08-02-freestyle-libre.md) | Abbott's second takedown of the re-uploaded Libre 3 app patch, showing repeat enforcement. | FreeStyle Libre 3 | unknown |  |  |
| [Abbott DMCA notice: FreeStyle-Libre-3-patch (Jan 2023)](https://github.com/github/dmca/blob/master/2023/01/2023-01-03-abbott.md) | Abbott's takedown of a patch that modified the Libre 3 app, the first notice aimed at Libre 3 workarounds. | FreeStyle Libre 3 | unknown |  |  |
| [Abbott DMCA notice: Libre2-patched-App (2019)](https://github.com/github/dmca/blob/master/2019/11/2019-11-08-abbott.md) | Abbott's takedown of a patched LibreLink app, arguing circumvention and derivative works; the precedent for Libre 2 patching projects. | FreeStyle Libre 2 | unknown |  |  |
| [Abbott DMCA notice: LibreOOPAlgorithm (2019)](https://github.com/github/dmca/blob/master/2019/11/2019-11-12-abbott.md) | Abbott's takedown of scripts that downloaded LibreLink to run its sensor algorithm outside the app. | FreeStyle Libre | unknown |  |  |
| [App Review Guidelines 5.1.3 Health and Health Research](https://developer.apple.com/app-store/review/guidelines) | Apple's rules for HealthKit apps: no health data for ads or data mining, no false writes into HealthKit, no health data in iCloud. | Apple Watch, iPhone | proprietary |  |  |
| [DMA interoperability decisions for iOS connected devices](https://digital-markets-act.ec.europa.eu/commission-provides-guidance-under-digital-markets-act-facilitate-development-innovative-products-2025-03-19_en) | European Commission decisions requiring Apple to open nine iOS features, such as notifications and pairing, to third-party smartwatches. | Apple iPhone | docs-only |  |  |
| [DMCA notice against Gadgetbridge (Mi Band Tools, 2017)](https://github.com/github/dmca/blob/master/2017/2017-06-02-MiBandTools.md) | A paid Mi Band app's developer asked GitHub to take down all of Gadgetbridge over screenshots and logs in its issue tracker. | Mi Band | unknown |  |  |
| [EU Data Act](https://digital-strategy.ec.europa.eu/en/policies/data-act) | EU law giving users of connected products a right to access the data their devices generate and share it with third parties. |  | docs-only |  |  |
| [Gadgetbridge counter-notice (2017)](https://github.com/github/dmca/blob/master/2017/2017-06-20-MiBandTools-Counternotice.md) | Gadgetbridge's lawyer disputes the Mi Band Tools takedown, arguing original source code and EU safe harbour for issue-tracker content. | Mi Band | unknown |  |  |
| [Gadgetbridge: GitHub DMCA takedown announcement](https://gadgetbridge.org/blog/gadgetbridge-github-dmca-takedown) | The project's notice that GitHub had disabled its repository after a DMCA claim. |  | AGPL-3.0 |  |  |
| [Gadgetbridge: our DMCA takedown, a post-mortem](https://gadgetbridge.org/blog/our-dmca-takedown-a-post-mortem) | Gadgetbridge developers' account of the takedown of their repository and what they learned. | Mi Band | AGPL-3.0 |  |  |
| [Garmin Connect Developer Program Agreement](https://developerportal.garmin.com/sites/default/files/Garmin%20Connect%20Developer%20Program%20Agreement.pdf) | Garmin's template licence for the Health and Activity APIs: internal business use only, no reverse engineering, no scraping, no reselling API access. | Garmin | proprietary |  |  |
| [GDPR Article 20: right to data portability](https://gdpr-info.eu/art-20-gdpr) | The GDPR article giving people the right to receive their personal data, including wearable data, in a machine-readable format. |  | docs-only |  |  |
| [Google Health API Developer and User Data Policy](https://developers.google.com/health/policies/health-api-developer-user-data-policy) | Google's data policy for the Fitbit/Pixel Health API: use limited to the approved case, no sale even anonymised, no medical-device use. | Fitbit, Pixel Watch | proprietary |  |  |
| [Google Health API Developer Terms and Conditions](https://developers.google.com/health/policies/health-api-developer-terms-and-conditions) | The terms that bind Google Health API developers, pointing to Google API terms, the user data policy and HIPAA limits. | Fitbit, Pixel Watch | proprietary |  |  |
| [Google Play Health Connect policy FAQs](https://support.google.com/googleplay/android-developer/answer/12991134?hl=en) | Google Play's rules for apps reading Health Connect: approved use cases, minimum data types, declaration form and disclosure. |  | proprietary |  |  |
| [Medical device data exemption renewal petition (2027 cycle)](https://www.copyright.gov/1201/2027/petitions/renewal/Renewal-Pet-Medical-Device-Data-Coalition-of-Medical-Device-Patients-and-Researchers.pdf) | The patients' and researchers' coalition petition to renew the Section 1201 medical-device data exemption. |  | docs-only |  |  |
| [Oura API and MCP Agreement](https://cloud.ouraring.com/legal/api-agreement) | Oura's developer terms: no training or feeding AI models with API data, LLM access only via Oura's MCP server, no caching MCP data, no reverse engineering. | Oura Ring | proprietary |  |  |
| [Polar API Limited License Agreement](https://www.polar.com/en/legal/polar-api-agreement) | Polar's AccessLink and Team Pro API licence: no reverse engineering, no competing service, data shared only with member permission. | Polar | proprietary |  |  |
| [Section 1201 exemptions final rule (2024), medical device data](https://www.govinfo.gov/content/pkg/FR-2024-10-28/html/2024-24563.htm) | US Copyright Office rule renewing the exemption that lets patients circumvent locks to read data from their own medical devices and monitors. |  | docs-only |  |  |
| [Strava API Agreement (2026)](https://www.strava.com/legal/api) | Strava's API licence: data shown only to the user it came from, free for now with fees possible; the AI rules sit in the API Policy. |  | proprietary |  |  |
| [Strava API Policy (2026)](https://www.strava.com/legal/api_policy) | Strava's API policy: bans any AI use of Strava data, including RAG and putting it in a model's context; only Strava's own MCP may serve agents. | heart-rate, activity, gps | proprietary |  |  |
| [UK Biobank DMCA notice against OxWearables files (2025)](https://github.com/github/dmca/blob/master/2025/12/2025-12-08-uk-biobank-3.md) | UK Biobank's takedown of phenotype files posted in a wearables group repository: credentialed data cannot be republished. |  | unknown |  |  |
| [Warum die Card10 kein Medizinprodukt ist (36C3)](https://media.ccc.de/v/36c3-10950-warum_die_card10_kein_medizinprodukt_ist) | German talk on medical-device regulation and why an ECG-capable hacker badge is not a medical device. | card10 | unknown |  |  |
| [WHOOP API Terms of Use](https://developer.whoop.com/api-terms-of-use) | WHOOP's developer terms: bans AI/LLM training on WHOOP data, medical-device use, scraping, permanent copies, reverse engineering and competing products. | WHOOP | proprietary |  |  |
| [Withings Developer Software Agreement (2023 PDF)](https://media.withings.com/web/legal/legal-pdf/api-terms-of-use/wo-fr-api-terms-of-use-20230424.pdf) | Withings' API licence for its digital health APIs, as an English text in a FR-region PDF. | Withings | proprietary |  |  |

## Communities

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [AndroidAPS Discord](https://discord.gg/4fQUWHZ4Mw) | Support and development chat for AndroidAPS closed-loop users. | glucose | unknown |  |  |
| [CGM in the Cloud (Facebook group)](https://www.facebook.com/groups/cgminthecloud) | The large Facebook group where Nightscout and #WeAreNotWaiting support grew up. | glucose | unknown |  |  |
| [Espruino and Bangle.js discussions](https://github.com/orgs/espruino/discussions) | The Espruino forum (now GitHub Discussions) where Bangle.js app and sensor work is discussed. | Bangle.js | unknown |  |  |
| [Gadgetbridge Matrix room](https://matrix.to) | Chat for AsteroidOS, the Linux OS for former Wear OS watches, including sensor and heart-rate work. | PineTime | unknown |  |  |
| [Gadgetbridge on Codeberg (issues and wiki)](https://codeberg.org/Freeyourgadget/Gadgetbridge) | Gadgetbridge's home: issue threads there are where most per-device protocol discoveries are posted and argued. | Xiaomi and Amazfit, Garmin, Huawei and Honor, Pebble, PineTime, Bangle.js and 5 more | AGPL-3.0 |  |  |
| [Garmin Connect IQ developer forum](https://forums.garmin.com/developer/connect-iq) | Garmin's official forum for Connect IQ watch-app developers, including sensor and data-field questions. | Garmin | proprietary |  |  |
| [Loop Zulip chat](https://loop.zulipchat.com) | Developer chat for Loop, Trio and the LoopKit pump and CGM drivers. | glucose | unknown |  |  |
| [Looped group (Facebook)](https://www.facebook.com/groups/TheLoopedGroup) | Facebook group for people building and running DIY closed-loop insulin systems. | glucose | unknown |  |  |
| [NeuroTechX](https://neurotechx.org) | International neurotechnology community with chapters, hackathons and open EEG/BCI resources. | eeg | unknown |  |  |
| [Nightscout Discord](https://discord.gg/7hYrkqVavU) | Main chat for Nightscout users and developers. | glucose | unknown |  |  |
| [Open Humans](https://www.openhumans.org) | Nonprofit platform and community where people pool personal data, including wearable exports, for research projects. |  | unknown |  |  |
| [Open Wearables Discord](https://discord.gg/qrcfFnNE6H) | Community chat for the self-hosted Open Wearables platform from Momentum. |  | unknown |  |  |
| [OpenStrap Discord](https://discord.gg/dUXds5MWkd) | Chat for OpenStrap, the subscription-free WHOOP strap client and protocol project. | WHOOP 4.0, WHOOP 5.0 | unknown |  |  |
| [Pine64 PineTime forum](https://forum.pine64.org/forumdisplay.php?fid=134) | Pine64's PineTime forum for firmware, hardware and sensor questions. | PineTime | unknown |  |  |
| [Quantified Self forum](https://forum.quantifiedself.com) | Long-running forum for self-trackers, with threads on device data access, exports and analysis tools. |  | unknown |  |  |
| [r/Nightscout](https://www.reddit.com/r/Nightscout) | Subreddit for Nightscout setup and the uploaders around it. | glucose | unknown |  |  |
| [r/QuantifiedSelf](https://www.reddit.com/r/QuantifiedSelf) | Subreddit for self-tracking, often the first place new open tools and data-export tricks are posted. |  | unknown |  |  |
| [Rebble](https://rebble.io) | Community project that keeps Pebble services (app store, weather, dictation, timeline) running and hosts developer docs. | Pebble, Pebble Time, Pebble Time Steel, Pebble Time Round, Pebble 2, Pebble 2 Duo and 2 more | docs-only |  |  |
| [Rebble forum](https://forum.rebble.io) | Forum of the Rebble community keeping Pebble watches and their services alive. | Pebble | unknown |  |  |
| [ZSWatch Discord](https://discord.gg/8XfNBmDfbY) | Chat for the open ZSWatch hardware and Zephyr firmware project. | ZSWatch | unknown |  |  |

## Talks

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [All Your Fitness Data Belongs to You: Huawei Health (Easterhegg 2019)](https://media.ccc.de/v/eh19-186-all-your-fitness-data-belongs-to-you-reverse-engineering-the-huawei-health-android-app) | Talk reverse engineering the Huawei Health app and the Huawei Link Protocol v2 handshake and encryption. | Huawei Band, Huawei Watch | unknown |  |  |
| [Bluetooth-Smart-Kommunikation von Gadgets analysieren (GPN24)](https://media.ccc.de/v/gpn24-592-bluetooth-smart-kommunikation-von-gadgets-analysieren) | German talk on freeing an app-bound gadget: rooted Android, Wireshark and jadx to map its BLE protocol. |  | unknown |  |  |
| [Create your own Fitness Tracker Firmware (REcon 2018)](https://recon.cx/2018/montreal/schedule/events/118.html) | REcon talk on Fitbit Flex firmware: its crypto, BLE stack, protocol parsing and patches exposing raw accelerometer data. | Fitbit Flex | unknown |  |  |
| [Doping your Fitbit (34C3)](https://media.ccc.de/v/34c3-8908-doping_your_fitbit) | 34C3 talk showing wireless firmware flashing on Fitbit trackers and unlocking them to work without the Fitbit cloud. | Fitbit trackers, Fitbit Flex, Fitbit One | docs-only |  |  |
| [Four Newbies vs. an Insulin Pump (DEF CON 34 Creator Stage)](https://defcon.org/html/defcon-34/dc-34-creator-talks.html) | DEF CON 34 creator-stage listing that includes a talk on first-time hackers taking on an insulin pump. | glucose | unknown |  |  |
| [Getting Physical with Web Bluetooth (EMF 2016)](https://media.ccc.de/v/emf2016-214-getting-physical-with-web-bluetooth-in-the-browser) | Introduction to Web Bluetooth, including reading standard heart-rate monitors from a browser. | heart-rate | unknown |  |  |
| [Hack-a-ble (SHA2017)](https://media.ccc.de/v/SHA2017-230-hack-a-ble) | Talk on attacking BLE IoT devices, from scanning to GATT manipulation. |  | unknown |  |  |
| [Hackaday: 34C3 Fitbit sniffing and firmware hacking](https://hackaday.com/2017/12/29/34c3-fitbit-sniffing-and-firmware-hacking) | Written summary of the 34C3 Fitbit talk, with test points and Bluetooth sniffing details. | Fitbit | unknown |  |  |
| [Hacking your Fitbit (Easterhegg 2018)](https://media.ccc.de/v/TNYPFB) | Extended Easterhegg version of the Fitbit talk: firmware, app and ecosystem reverse engineering. | Fitbit | unknown |  |  |
| [Hardware hacking mit Bluetooth Low Energy (38C3)](https://media.ccc.de/v/38c3-hardware-hacking-mit-bluetooth-low-energy) | German 38C3 talk on remote-controlling and building odd devices over BLE without programming. |  | unknown |  |  |
| [Leaking and Modifying Fitbit Data (MRMCD 2017)](https://media.ccc.de/v/3T9E8Y) | Talk covering Fitbit hardware reverse engineering, its proprietary Bluetooth protocol and crafting fake data for its server. | Fitbit | unknown |  |  |
| [Open Activity Trackers for Research (FrOSCon 2020)](https://media.ccc.de/v/froscon2020-2591-open_activity_trackers_for_research) | Talk on what research needs from activity trackers and the case for an open-source alternative device. |  | unknown |  |  |
| [Privatsphäre bei Fitnesstrackern und Gesundheitsapps (Privacy Week 2017)](https://media.ccc.de/v/pw17-89-privatsphare_bei_fitnesstrackern_und_gesundheitsapps) | German talk on how fitness tracker and health app data should be protected. |  | unknown |  |  |
| [PWN to Own My Heart (DEF CON Biohacking Village)](https://av.tib.eu/media/39812) | Recording of a Biohacking Village talk by a pacemaker wearer on getting at her own implant's security and data. |  | unknown |  |  |
| [Quantified Self show-and-tell archive](https://quantifiedself.com/show-and-tell) | Archive of QS talks where people show what they tracked, how, and what they learned, many with device data. |  | unknown |  |  |
| [Quantified Self: a path to self-enlightenment or a security nightmare? (Black Hat EU 2014)](https://www.blackhat.com/docs/eu-14/materials/eu-14-Wueest-Quantified-Self-A-Path-To-Self-Enlightenment-Or-Just-A-Security-Nightmare.pdf) | Slides from a Black Hat talk that tracked wearables at the venue with a cheap BLE scanner and reviewed tracker app security. |  | unknown |  |  |
| [Smart Watches are dumber than you think (Trans Tech Tent 2023)](https://media.ccc.de/v/trans-tech-tent-55016-smart-watches-are) | Talk on how the Apple Watch ECG feature gathers data and its diagnostic accuracy limits. | Apple Watch | unknown |  |  |
| [The card10 badge: two years of evolution (rC3 2021)](https://media.ccc.de/v/rc3-2021-r3s-486-the-card10-badge-two-years-of-evolution) | Update on the card10 wrist badge, an open wearable with ECG and PPG sensors from the CCC camp. | card10 | unknown |  |  |
| [Watch Your Kids: Inside a Children's Smartwatch (39C3)](https://media.ccc.de/v/39c3-watch-your-kids-inside-a-children-s-smartwatch) | 39C3 talk hacking a popular children's smartwatch and its backend. |  | unknown |  |  |

## Teardowns and reverse engineering

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [colmi-docs](https://github.com/Puxtril/colmi-docs) | Community documentation of Colmi smart devices and their Bluetooth protocols. | Colmi R02, Colmi rings and watches, Colmi R09, Colmi R10, Colmi R12 | unknown | 106 | 2026-02 |
| [Fitbit open-source Android app (SEEMOO)](https://github.com/seemoo-lab/fitness-app) (quiet) | Research Android app that talks to Fitbit trackers directly, authenticates, and dumps and decrypts activity data. | Fitbit Charge, Fitbit trackers (2017 era) | unknown | 81 | 2019-04 |
| [Garmin CIQ app research](https://github.com/anvilsecure/garmin-ciq-app-research) | Security research artefacts on the Connect IQ virtual machine and app format from a Forerunner 245 Music. | Garmin Forerunner 245 Music | unknown | 66 | 2025-05 |
| [P8 smartwatch hacking](https://github.com/Jac-eko/p8-smartwatch-hacking) (quiet) | Notes and tools from opening up and reflashing the Colmi P8 smartwatch. | Colmi P8 | unknown | 60 | 2020-09 |
| [ciqdb](https://github.com/pzl/ciqdb) (quiet) | Parser and debugger for compiled Connect IQ PRG files. | Garmin Connect IQ watches | unknown | 39 | 2024-04 |
| [pebble-dev datasheets](https://github.com/pebble-dev/datasheets) (quiet) | Mirror of the datasheets for the chips inside Pebble watches. | Pebble, Pebble Time, Pebble Time Steel, Pebble Time Round, Pebble 2 | unknown | 25 | 2024-07 |
| [GhidraGarminApp](https://github.com/anvilsecure/GhidraGarminApp) | Ghidra processor and loader for disassembling Garmin Connect IQ watch apps. | Garmin Connect IQ watches | BSD-2-Clause | 14 | 2026-02 |
| [Magic3 DaFit](https://github.com/atc1441/Magic3_DaFit) (quiet) | Information and demo code for the Da Fit Magic 3 smartwatch. | Da Fit Magic 3 | unknown | 10 | 2021-09 |
| [zepp-dump-api](https://github.com/tytydraco/zepp-dump-api) (quiet) | Tools to dump Zepp OS's internal device APIs. | Amazfit Zepp OS watches, Xiaomi Smart Band 7 | BSD-2-Clause | 10 | 2022-12 |
| [Vector Watch hacking](https://github.com/deuill/vector-watch-hacking) (quiet) | Reverse-engineering notes for the discontinued Vector Watch. | Vector Watch | unknown | 7 | 2017-04 |
| [Garmin stress validation study](https://github.com/hadarro1/Garmin-Stress-Validation-Study) | Code and data from a study validating Garmin's stress score against reference measures. | Garmin Connect IQ watches | unknown | 3 | 2024-12 |
| [Wear OS research notes](https://github.com/teccheck/wearos-research) | Growing research document on Wear OS internals. | Wear OS watches | unknown | 3 | 2026-09 |
| [Xiaomi Watch S1 Active modding](https://github.com/Just-Nova23/Xiaomi-Watch-S1-Active-Modding) | Research, docs and tools for modifying the Xiaomi Watch S1 Active. | Xiaomi Watch S1 Active | MIT | 3 | 2026-08 |
| [COROS watch face findings](https://github.com/Meetoul/coros-watchface) | Notes on customising watch faces on COROS devices. | COROS watches | unknown | 2 | 2026-07 |
| [Cheap smartwatch hacking (Hackaday)](https://hackaday.com/2020/05/02/cheap-smartwatch-hacking-to-run-your-own-code) | Article on reflashing cheap nRF52 Da Fit watches with your own code over the air. | Colmi P8, Da Fit watches | docs-only |  |  |

## BLE guides

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [BLE CTF](https://github.com/hackgnar/ble_ctf) | Capture-the-flag on an ESP32 that teaches BLE GATT reading, writing and notification skills. |  | unknown | 796 | 2026-08 |
| [demos](https://github.com/WebBluetoothCG/demos) (quiet) | Web Bluetooth demo pages, including a heart-rate sensor reader. | Standard BLE HR straps | Apache-2.0 | 675 | 2024-04 |
| [Android BLE overview](https://developer.android.com/develop/connectivity/bluetooth/ble/ble-overview) | Android's developer guide to finding, connecting to and reading BLE devices. |  | CC-BY-4.0 |  |  |
| [Android Bluetooth verifying and debugging (HCI snoop logs)](https://source.android.com/docs/core/connect/bluetooth/verifying_debugging) | Android's guide to collecting BTSnoop HCI logs and extracting them from bug reports, the first step in most wearable RE. |  | Apache-2.0 |  |  |
| [Apple Bluetooth logging profile](https://developer.apple.com/bug-reporting/profiles-and-logs?name=bluetooth) | Apple's profile that enables Bluetooth logging on iOS so traffic with a wearable can be captured in PacketLogger. |  | proprietary |  |  |
| [Gadgetbridge: Huami/Xiaomi server pairing](https://gadgetbridge.org/basics/pairing/huami-xiaomi-server) | Which Amazfit/Xiaomi gadgets need a cloud-issued auth key and the ways to obtain it. | Amazfit, Zepp OS, Xiaomi, Mi Band, Xiaomi Smart Band | AGPL-3.0 |  |  |
| [Gadgetbridge: inspect Bluetooth packets](https://gadgetbridge.org/internals/development/bluetooth) | How Gadgetbridge developers capture and decode a gadget's BLE traffic: HCI snoop logs, Wireshark, nRF Connect and Frida. |  | AGPL-3.0 |  |  |
| [Gadgetbridge: new gadget tutorial](https://gadgetbridge.org/internals/development/new-gadget) | Step-by-step guide to adding support for a new device to Gadgetbridge. |  | AGPL-3.0 |  |  |
| [Gadgetbridge: project overview](https://gadgetbridge.org/internals/development/project-overview) | Map of Gadgetbridge's main classes (BLE queue, device service, coordinators) for contributors. |  | AGPL-3.0 |  |  |
| [Intro to Bluetooth Low Energy (Bluetooth SIG)](https://www.bluetooth.com/bluetooth-resources/intro-to-bluetooth-low-energy) | The SIG's free primer on BLE concepts: advertising, connections, GATT services and characteristics. |  | docs-only |  |  |
| [Novel Bits BLE guide](https://novelbits.io/bluetooth-low-energy-ble-complete-guide) | Developer-oriented walkthrough of BLE from radio to GATT, from a BLE training site. |  | unknown |  |  |
| [Punch Through Android BLE guide](https://punchthrough.com/android-ble-guide) | Long practical guide to Android BLE pitfalls: scanning, connections, queues, bonding and notifications. |  | unknown |  |  |
| [Web Bluetooth samples (Chrome)](https://googlechrome.github.io/samples/web-bluetooth) | Runnable browser samples for reading characteristics, notifications and device info over Web Bluetooth. |  | Apache-2.0 |  |  |
| [Wireshark Bluetooth wiki](https://wiki.wireshark.org/Bluetooth) | Wireshark's page on capturing and dissecting Bluetooth, including btsnoop files from phones. |  | unknown |  |  |

## Docs and wikis

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Pebble development wiki](https://github.com/pebble-dev/wiki) (quiet) | Community wiki of Pebble hardware and protocol knowledge gathered after Pebble closed. | Pebble, Pebble Time, Pebble Time Steel, Pebble Time Round, Pebble 2 | unknown | 331 | 2017-05 |
| [fitbit](https://github.com/yukikitayama/fitbit) (quiet) | Notes on using the Fitbit web API. | Fitbit | unknown | 19 | 2022-02 |
| [banglejs-docs (community)](https://github.com/radical-data/banglejs-docs) | Community-written documentation for Bangle.js. | Bangle.js 2, Bangle.js 1 | unknown | 2 | 2025-06 |
| [AsteroidOS documentation wiki](https://wiki.asteroidos.org/index.php/Documentation) | AsteroidOS wiki: building images, porting to a new watch, app development and the BLE sync protocol. | TicWatch Pro 2018/2020, Google Pixel Watch 2, OPPO Watch, TicWatch C2/C2+, Huawei Watch, TicWatch E2/S2 and 22 more | docs-only |  |  |
| [Bangle.js 2 software reference](https://www.espruino.com/ReferenceBANGLEJS2) | Full JavaScript API reference for Bangle.js 2, including HRM, HRM-raw, accel and health events. | Bangle.js 2 | docs-only |  |  |
| [Bangle.js data streaming tutorial](https://www.espruino.com/Bangle.js+Data+Streaming) | Tutorial for streaming accelerometer and heart-rate readings from a Bangle.js to a web page over Web Bluetooth. | Bangle.js 2, Bangle.js 1 | docs-only |  |  |
| [Bangle.js development guide](https://www.espruino.com/Bangle.js+Development) | How to write, test and publish Bangle.js apps, including the emulator and the app loader workflow. | Bangle.js 2, Bangle.js 1 | docs-only |  |  |
| [Open-SmartWatch documentation](https://open-smartwatch.github.io) | Build, flashing and hardware documentation for Open-SmartWatch. | Open-SmartWatch | docs-only |  |  |
| [PebbleOS documentation](https://pebbleos.readthedocs.io/latest) | Build, flash and architecture documentation for the open PebbleOS firmware. | Pebble, Pebble Time, Pebble Time Steel, Pebble Time Round, Pebble 2, Pebble 2 Duo and 2 more | Apache-2.0 |  |  |
| [PineTime documentation (Pine64)](https://pine64.org/documentation/PineTime) | Pine64's PineTime documentation: hardware specs, pinout, sensors, flashing, and pages for each firmware and companion app. | PineTime | docs-only |  |  |
| [Sensor Watch documentation](https://www.sensorwatch.net) | Sensor Watch site with build, flashing and Movement firmware docs. | Sensor Watch (Casio F-91W board), Sensor Watch Pro | docs-only |  |  |
| [wasp-os documentation](https://wasp-os.readthedocs.io) | wasp-os manual: supported watches, install steps, app-writing guide and the hardware abstraction for sensors. | PineTime, P8 | GPL-3.0 |  |  |
| [Watchy documentation](https://watchy.sqfmi.com) | Getting-started, hardware and programming documentation for Watchy. | Watchy | MIT |  |  |
| [ZSWatch documentation](https://zswatch.dev) | ZSWatch project site with build guides, hardware docs and the companion-app setup. | ZSWatch, ZSWatch WatchDK | docs-only |  |  |

## Security papers

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Anatomy of a Vulnerable Fitness Tracking System (IMWUT 2018)](https://homepages.inf.ed.ac.uk/ppatras/pub/imwut18.pdf) | Paper dissecting the Fitbit cloud, app and firmware, documenting the undocumented protocol and credential replay attacks. | Fitbit | unknown |  |  |
| [BLESA: spoofing attacks against BLE reconnections (WOOT 2020)](https://www.cs.purdue.edu/homes/dxu/pubs/WOOT20.pdf) | Shows how BLE reconnection between phone and fitness tracker can be spoofed, with tested devices. |  | unknown |  |  |
| [Breaking Fitness Records without Moving (RAID 2017)](https://arxiv.org/abs/1706.09165) | Hardware reverse engineering of Fitbit trackers to get around end-to-end encryption and inject data the cloud accepts. | Fitbit trackers, Fitbit | docs-only |  |  |
| [BreakMi artifact (TCHES 2022)](https://artifacts.iacr.org/tches/2022/a11/readme.html) | Artifact for the BreakMi paper, which reversed Xiaomi tracker pairing and auth and released a toolkit for Mi Band 2 to 6. | Mi Band 2, Mi Band 3, Mi Band 4, Mi Band 5, Mi Band 6, Amazfit Cor 2 | MIT |  |  |
| [Cybersecurity analysis of wearable devices: smartwatches passive attack](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10301545) | Open-access study of passive Bluetooth attacks on smartwatch pairing across several models. | smartwatches | CC-BY-4.0 |  |  |
| [Every Byte Matters: traffic analysis of Bluetooth wearables](https://arxiv.org/abs/2105.11172) | Shows packet sizes and timings of encrypted wearable Bluetooth traffic reveal device models and user actions. | Wear OS watches, fitness trackers | unknown |  |  |
| [Every Step You Fake (Citizen Lab / Open Effect)](https://citizenlab.ca/2016/04/every-step-you-fake-final-report) | Comparative study of eight fitness trackers' Bluetooth identifiers, app traffic and data integrity. | Fitbit, Garmin, Jawbone, Withings, Xiaomi, Apple Watch and 2 more | unknown |  |  |
| [Fit and Vulnerable: attacks on a health monitoring device](https://arxiv.org/abs/1304.5672) | Early Fitbit study that reverse engineered its wireless (ANT) sync protocol and showed data injection and theft. | Fitbit Ultra | unknown |  |  |
| [Forensic analysis of the Oura Ring Gen 3 application](https://link.springer.com/article/10.1007/s10207-024-00936-7) | Where Oura Gen 3 data sits on iOS, Android and in the cloud, and how to extract it. | Oura Ring Gen 3 | unknown |  |  |
| [How can data from fitness trackers be obtained and analyzed with a forensic approach? (EuroS&PW 2020)](https://conferences.computer.org/eurosp/pdfs/EuroSPW2020-7k9FlVRX4z43j4uE2SeXU0/859700a499/859700a499.pdf) | Forensic methods for pulling data off fitness trackers and their apps, with the protocols involved. |  | unknown |  |  |
| [Intercepting Bluetooth traffic from wearable health devices (IEEE SPW 2024)](https://par.nsf.gov/servlets/purl/10571621) | Methods for capturing and analysing BLE traffic from wearable health devices, with findings on what leaks. |  | unknown |  |  |
| [Pebble smartwatch security analysis (MIT 6.857)](https://courses.csail.mit.edu/6.857/2014/files/09-boning-lee-valdez-pebble-smartwatch.pdf) | Student security analysis of the Pebble's Bluetooth pairing and app channel. | Pebble | unknown |  |  |
| [WatchWitch: interoperability for the Apple Watch](https://arxiv.org/abs/2507.07210) | Paper reverse engineering the Apple Watch's wireless protocols, enabling it to pair with Android and finding security issues. | Apple Watch | unknown |  |  |
| [With Low Energy comes Low Security (WOOT 2013)](https://www.usenix.org/conference/woot13/workshop-program/presentation/ryan) | Mike Ryan's paper on sniffing and cracking BLE pairing, the basis of the crackle tool. |  | unknown |  |  |

## AFE design notes

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [ams OSRAM AS7050 evaluation kit user guide (UG001016)](https://look.ams-osram.com/m/50597bcd3a65e997/original/AS7050_UG001016_1-00.pdf) | 65-page user guide for ams OSRAM's combined PPG+ECG analog front end evaluation kit, covering sensor board, electrodes and configuration. | heart-rate, ppg-raw, ecg, spo2 | docs-only |  |  |
| [ROHM BH1790GLC-EVK-001 manual](https://fscdn.rohm.com/en/products/databook/applinote/ic/sensor/optical_sensor_for_heart_rate_monitor/bh1790glc-evk-001-manual-e.pdf) | Evaluation-kit manual for ROHM's green PPG sensor with Arduino Uno setup and a heart-rate demo sketch. | heart-rate, ppg-raw | docs-only |  |  |
| [ROHM: how the BH1790GLC optical heart rate sensor works (blog)](https://www.rohm.com/blog/-/blog/id/6762774) | Vendor explainer on green-light reflective PPG and why a charge-integrator front end beats a transimpedance amp at low LED current. | heart-rate, ppg-raw | docs-only |  |  |
| [ST AN6173: using biosensors for ECG monitoring](https://www.st.com/resource/en/application_note/an6173-using-biosensors-for-ecg-monitoring-guidelines-for-setting-up-the-adapter-boards-and-mems-studio-stmicroelectronics.pdf) | ST application note on ECG with its accelerometer-plus-biopotential sensors, including electrode boards and motion-aware analysis. | heart-rate, ecg, accelerometer | docs-only |  |  |
| [TI: Body composition measurement for wearables (SBAA562)](https://www.ti.com/lit/pdf/sbaa562) | TI brief on bioimpedance body-composition measurement from wrist electrodes, with the AFE configuration and electrode scheme. | weight | docs-only |  |  |
| [TI: Cuffless blood pressure monitoring on wearables (SBAA563)](https://www.ti.com/lit/pdf/sbaa563) | TI brief on estimating blood pressure from pulse wave velocity using simultaneous ECG and PPG on a wearable. | ppg-raw, ecg, blood-pressure | docs-only |  |  |
| [TI: Designing SpO2 and optical heart rate systems with the AFE4403 (SLAA655)](https://www.ti.com/lit/pdf/slaa655) | TI application report on getting a clean PPG: transmissive vs reflective optics, LED current, ambient cancellation and perfusion index. | heart-rate, ppg-raw, spo2 | docs-only |  |  |
| [TI: ECG signal acquisition on wearables (SBAA567)](https://www.ti.com/lit/pdf/sbaa567) | TI brief on single-lead wrist ECG: electrode placement, right-leg drive, lead-off detection and AFE settings. | ecg | docs-only |  |  |
| [TI: Electrodermal activity (EDA) for wearable devices (SBAA556)](https://www.ti.com/lit/pdf/sbaa556) | TI brief on measuring skin conductance (EDA/GSR) on a wrist device with an integrated bioimpedance front end. | eda, stress | docs-only |  |  |
| [TI: Measuring SpO2 on wearables (SBAA566)](https://www.ti.com/lit/pdf/sbaa566) | TI brief on reflective red/IR pulse oximetry at the wrist: ratio-of-ratios, LED and photodiode choices and AFE configuration. | ppg-raw, spo2 | docs-only |  |  |
| [TI: Optical heart rate monitoring (OHRM) on wearables (SBAA564)](https://www.ti.com/lit/pdf/sbaa564) | Three-page TI brief on the PPG signal chain for wrist heart rate: LED pulsing, photodiode current, AFE settings and a reference schematic. | heart-rate, ppg-raw | docs-only |  |  |
| [TI: Remote patient monitoring (SBAA569)](https://www.ti.com/lit/pdf/sbaa569) | TI brief on multi-day ECG patches: 3-lead ECG, thoracic-impedance respiration and pacemaker detection on one chip. | ecg, respiration | docs-only |  |  |
| [TI: Wearable EEG (SBAA561)](https://www.ti.com/lit/pdf/sbaa561) | TI brief on acquiring EEG in a wearable or hearable with a multi-channel biopotential front end. | eeg | docs-only |  |  |

## Courses

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Biomedical Wearable Technology lab material (Padova)](https://github.com/gcappon/bwthw) | Lab material from a bioengineering master's course on wearable technology for health and wellbeing. |  | GPL-3.0 | 19 | 2026-06 |
| [ARC Tutorial](https://github.com/avenix/ARC-Tutorial) (quiet) | Tutorial on the activity recognition chain for wearable motion sensors, from raw data to classifier. | accelerometer, activity | MIT | 9 | 2019-04 |
| [Actigraphy tutorials sample](https://github.com/Condor-Instruments/actigraphy-tutorials-sample) | Sample tutorials on analysing wrist actigraphy data for sleep and activity. | accelerometer, sleep, activity | unknown | 2 | 2026-04 |
| [HAR Tutorial (BDSD 2020)](https://github.com/RawanAlharbi/HAR-Tutorial) (quiet) | Workshop notebooks on analysing behaviour and lifestyle from wearable sensors. | accelerometer, activity | unknown | 1 | 2020-01 |
| [PPG streaming tutorial notebooks](https://github.com/HEAP-EXPOSOME/streaming-demo) (quiet) | Notebooks showing how to process PPG data as a live stream. | ppg-raw | unknown | 0 | 2024-02 |
| [Cambridge Mobile Health course](https://www.cl.cam.ac.uk/teaching/2526/MH) | Cambridge course on using wearable and phone sensors for health: PPG, audio, motion, radio sensing and generative models. |  | unknown |  |  |
| [Cambridge Mobile Health practical: PPG in Python](https://www.cl.cam.ac.uk/teaching/2324/MH/MH-practical1.pdf) | Hands-on practical sheet for processing wrist PPG in a Python notebook. | heart-rate, ppg-raw | unknown |  |  |
| [Cambridge Mobile Health, lecture 3: photoplethysmography](https://www.cl.cam.ac.uk/teaching/2324/MH/MH-lecture3.pdf) | University lecture slides on PPG for mobile health: transmissive vs reflective sensing, wavelengths, cardiac cycle and signal analysis. | heart-rate, ppg-raw, spo2 | unknown |  |  |
| [Cornell ECE 5030: pulse oximetry lecture notes](https://people.ece.cornell.edu/land/courses/ece5030/Pulse_oximeter/notes6.pdf) | Course notes on pulse-oximeter instrumentation: absorption physics, LED drive, sample-and-hold demodulation and automatic gain control. | ppg-raw, spo2 | unknown |  |  |
| [MIT Design of Medical Devices: ECG measurement system lab](https://web.mit.edu/6.525/www/f2019/ECG_lab_2019.pdf) | MIT lab handout for building a single-lead ECG front end with an instrumentation amplifier, filters and electrical safety notes. | ecg | unknown |  |  |
| [MIT OCW HST.582J Biomedical Signal and Image Processing](https://ocw.mit.edu/courses/hst-582j-biomedical-signal-and-image-processing-spring-2007) | Free MIT course with lecture notes and an ECG lab on the signal processing behind physiological sensing. | ecg | CC-BY-NC-SA-4.0 |  |  |
| [TU Graz Biomedical Sensor Systems lab: pulse oximetry](https://www.tugraz.at/fileadmin/user_upload/Institute/HCE/Pulse_Oximetry.pdf) | 18-page lab tutorial where students measure SpO2 with a pulse oximeter and process the raw red/IR signals themselves. | heart-rate, ppg-raw, spo2 | unknown |  |  |
| [WPI CS528 lecture on wearables and physiological sensing](https://web.cs.wpi.edu/~emmanuel/courses/cs528/F20/slides/lecture09b.pdf) | Mobile and ubiquitous computing lecture slides covering wearable physiological sensing. |  | unknown |  |  |

## Events

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [ACM MobiSys](https://sigmobile.org/mobisys/2026) | Mobile systems conference whose papers and workshops regularly cover wearable systems. |  | unknown |  |  |
| [BCI Society](https://bcisociety.org) | Society running the international BCI meeting, relevant to consumer EEG builders. | eeg | unknown |  |  |
| [Conference on Health, Inference, and Learning (CHIL)](https://chil.ahli.cc) | Annual ML-for-health conference run by AHLI, with wearable and time-series papers. |  | unknown |  |  |
| [Hackaday Supercon](https://hackaday.io/superconference) | Hackaday's annual hardware conference, with talks on wearables, badges and reverse engineering. |  | unknown |  |  |
| [IEEE EMBC](https://embc.embs.org/2026) | IEEE's largest biomedical engineering conference, with wearable sensor and biosignal tracks. |  | unknown |  |  |
| [IEEE-EMBS Body Sensor Networks (BSN)](https://bsn.embs.org/2026) | Annual IEEE conference on wearable and body-worn sensing, mobile health and computational medicine. |  | unknown |  |  |
| [Learning from Time Series for Health (TS4H)](https://timeseries4health.github.io) | Recurring ICLR/NeurIPS workshop on health time series, including wearable signals, with a demo track. |  | unknown |  |  |
| [ML4H symposium proceedings (2025)](https://proceedings.mlr.press/v297) | Open proceedings of the Machine Learning for Health symposium, held next to NeurIPS each year. |  | unknown |  |  |
| [Open Hardware Summit](https://2026.oshwa.org) | OSHWA's annual summit on open hardware, including open health and wearable devices. |  | unknown |  |  |
| [Quantified Self meetups](https://quantifiedself.com/meetups) | Directory of local Quantified Self meetup groups where self-trackers show their methods and tools. |  | unknown |  |  |
| [Stanford Wearable Electronics Initiative (eWEAR) events](https://events.stanford.edu/department/stanford_wearable_electronics_initiative) | Stanford eWEAR's symposia and talks on wearable sensors and health. |  | unknown |  |  |
| [UbiComp / ISWC](https://ubicomp.org/ubicomp-iswc-2026) | The joint ubiquitous computing and wearable computers conference, home of IMWUT papers and many wearable workshops. |  | unknown |  |  |
| [WellComp workshop](https://wellcomp2026.github.io) | UbiComp/ISWC workshop on computing for physical, mental and social well-being with ubiquitous sensing. |  | unknown |  |  |

## Sensor selection

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Arduino heart rate pulse sensor comparison (ErniW)](https://github.com/ErniW/Arduino-heart-rate-pulse-sensors) (quiet) | Hands-on comparison of four hobby pulse-sensor modules with Arduino sketches and frank notes on which ones are usable. | heart-rate, hrv, ppg-raw | unknown | 0 | 2022-11 |
| [Bosch Sensortec: BMA4xy accelerometer series design guide](https://community.bosch-sensortec.com/knowledge-base-pg631enp/post/bma4xy-accelerometer-series-design-guide-Ama52mihCt8tQ08) | Knowledge-base guide to designing in a BMA456: feature overview, pin compatibility, self-test, offset calibration after housing assembly. | accelerometer, steps, activity | docs-only |  |  |
| [Bosch Sensortec: wearables feature set application note (BST-MAS-AN032)](https://www.bosch-sensortec.com/media/boschsensortec/downloads/application_notes_1/bst-mas-an032-00.pdf) | 66-page Bosch note on the BMA456 on-chip wearable features: step counter, activity recognition, wrist-wear wake-up and their tuning parameters. | accelerometer, steps, activity | docs-only |  |  |
| [DigiKey: use a biosensing module to develop health and fitness wearables](https://www.digikey.com/en/articles/use-a-biosensing-module-to-develop-health-and-fitness-wearables) | Distributor article walking through a drop-in optical module (AFE, photodiodes and MCU in one package) for wrist HR and SpO2. | heart-rate, ppg-raw, accelerometer, spo2 | proprietary |  |  |
| [PPG sensor metrics ranked by evidence (the5krunner)](https://the5krunner.com/ppg-sensor-metrics) | Table of about 40 things a wrist optical sensor might infer, each with an evidence level, which products ship it, and a key study. | heart-rate, hrv, spo2, respiration, glucose, blood-pressure and 1 more | proprietary |  |  |
| [TI biosensing AFE family overview](https://www.ti.com/data-converters/integrated-special-function/medical-afes/biosensing-afes/overview.html) | TI's selection page for its PPG, ECG, EEG and bioimpedance front ends with links to datasheets, briefs and EVMs. | ppg-raw, ecg, eda, eeg | docs-only |  |  |
| [TI/Valencell: Optical heart-rate sensors for biometric wearables (SSZT726)](https://www.ti.com/lit/pdf/sszt726) | Technical article explaining the four parts of an optical heart-rate sensor (emitters, photodiode+AFE, accelerometer, algorithm) and what PPG can measure. | heart-rate, ppg-raw, accelerometer | docs-only |  |  |
| [TI: ECG and cuffless blood pressure with integrated AFE (SBAT015)](https://www.ti.com/lit/pdf/sbat015) | Two-page TI overview of wearable ECG challenges (dry electrodes, contact impedance, quick acquisition) and which TI AFE handles ECG plus PPG timing. | ppg-raw, ecg, blood-pressure | docs-only |  |  |
| [TI: PPG with integrated AFE for optical biosensing (SBAT014)](https://www.ti.com/lit/pdf/sbat014) | Two-page TI overview of the wrist PPG problem (small sensor, low perfusion, ambient light, motion) and which TI AFE fits which job. | heart-rate, ppg-raw, spo2 | docs-only |  |  |
| [Wearable photoplethysmography devices (Charlton & Marozas, chapter preprint)](https://peterhcharlton.github.io/publication/wearable_ppg_chapter/Wear_PPG_Chapter_20210323.pdf) | Open preprint of a book chapter on designing wearable PPG: measurement site, wavelength, sampling rate, extra sensors, and commercial devices. | heart-rate, ppg-raw, accelerometer, gyroscope, spo2 | unknown |  |  |

## Bluetooth specifications

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Web Bluetooth GATT blocklist and registries](https://github.com/WebBluetoothCG/registries) (quiet) | Registries of GATT UUIDs the browser blocks, which decide what a web app may read from a wearable. |  | Apache-2.0 | 37 | 2023-08 |
| [Bluetooth Assigned Numbers](https://www.bluetooth.com/specifications/assigned-numbers) | The SIG's registry of service, characteristic and company identifiers needed to read any capture. | Standard BLE health sensors | docs-only |  |  |
| [Bluetooth Heart Rate Profile](https://www.bluetooth.com/specifications/specs/heart-rate-profile-1-0) | The profile defining how a collector connects to a heart-rate sensor. | Standard BLE HR straps | docs-only |  |  |
| [Bluetooth Physical Activity Monitor Service](https://www.bluetooth.com/wp-content/uploads/Files/Specification/HTML/PAMS_v1.0/out/en/index-en.html) | Standard GATT service for steps, activity, sleep and energy from activity monitors; rarely implemented by vendors. | sleep, steps, activity, energy | docs-only |  |  |
| [Web Bluetooth specification](https://webbluetoothcg.github.io/web-bluetooth) | W3C community draft of the browser API for talking to BLE devices such as heart-rate straps from JavaScript. |  | unknown |  |  |

## Podcasts and newsletters

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Core Devices blog (Pebble)](https://repebble.com/blog) | Blog of the company reviving Pebble on the open-sourced PebbleOS, with engineering updates. | Pebble | unknown |  |  |
| [Coredump Sessions (podcast)](https://podcasts.apple.com/us/podcast/coredump-sessions/id1804647817) | Memfault's podcast for connected-device engineers; episodes include health wearables and a Pebble retrospective. |  | unknown |  |  |
| [Embedded.fm](https://embedded.fm) | Long-running embedded engineering podcast with episodes on sensors, BLE and device firmware. |  | unknown |  |  |
| [Hackaday wearables tag](https://hackaday.com/tag/wearables) | Hackaday's stream of wearable hacks, teardowns and open builds. |  | unknown |  |  |
| [Interrupt (Memfault blog)](https://interrupt.memfault.com) | Embedded firmware blog with deep posts on BLE, low power and debugging relevant to wearable firmware. |  | unknown |  |  |

## Surveys with companion lists

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [awesome-always-on-personal-intelligence](https://github.com/Always-On-Intelligence/awesome-always-on-personal-intelligence) | Reading list for a survey on always-on personal AI assistants (sensing, memory, action), covering wearable sensing, products and benchmarks. |  | MIT | 240 | 2026-12 |
| [awesome-tsfms-from-pre-training-to-post-training](https://github.com/ZLiu21/awesome-tsfms-from-pre-training-to-post-training) | Paper list accompanying a survey on time-series foundation models from pretraining to post-training, with some physiological-signal entries. |  | unknown | 57 | 2026-02 |
| [Time-Series-Reasoning-Survey](https://github.com/blacksnail789521/Time-Series-Reasoning-Survey) | Companion list to a TMLR survey of reasoning and agentic systems that use LLMs over time series, including health-sensing agents. |  | MIT | 57 | 2026-06 |
| [Foundation Models in Sensor-based HAR (survey index)](https://github.com/zhaxidele/Foundation-Models-Defining-A-New-Era-In-Human-Activity-Recognition) | Living index of foundation models for sensor-based activity recognition, organised by the lifecycle taxonomy of an ACM IMWUT survey. | ppg-raw, ecg, accelerometer, gyroscope, activity | unknown | 37 | 2026-10 |
| [MedTSLLM-Review](https://github.com/hy727/MedTSLLM-Review) | Actively updated companion to a review of LLMs for medical time series (ECG, EEG, wearables, ICU), listing 60+ studies with code links. | heart-rate, ecg, activity, eeg | MIT | 5 | 2026-09 |

## Validation reviews

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Investigating sources of inaccuracy in wearable optical heart rate sensors (Duke, Bent et al.)](https://github.com/Big-Ideas-Lab/STEP) (archived) | Analysis code for the Duke study comparing six wrist PPG devices against an ECG patch across skin tones and activities. | Apple Watch 4, Fitbit Charge 2, Garmin Vivosmart 3, Xiaomi Mi Band 3, Empatica E4, Biovotion Everion | unknown | 7 | 2020-01 |
| [Accuracy of wrist-worn heart rate and energy expenditure (Stanford, Shcherbina et al.)](https://pmc.ncbi.nlm.nih.gov/articles/PMC5491979) | Open-access Stanford study of seven wrist devices against ECG telemetry and indirect calorimetry in 60 diverse volunteers. | Apple Watch, Basis Peak, Fitbit Surge, Microsoft Band, Mio Alpha 2, PulseOn and 1 more | CC-BY-4.0 |  |  |
| [Reliability and validity of commercial wearables for steps, energy and heart rate: systematic review](https://pmc.ncbi.nlm.nih.gov/articles/PMC7509623) | Systematic review of 158 validation studies across nine wearable brands for step count, heart rate and energy expenditure. | Fitbit, Apple Watch, Garmin, Polar, Samsung, Withings and 3 more | CC-BY-4.0 |  |  |
| [The 2023 wearable photoplethysmography roadmap](https://pmc.ncbi.nlm.nih.gov/articles/PMC10686289) | Multi-author open roadmap on wearable PPG covering sensor design, signal processing, clinical uses and open research problems. | heart-rate, hrv, ppg-raw, spo2, blood-pressure | CC-BY-4.0 |  |  |
| [Wearable photoplethysmography for cardiovascular monitoring (review)](https://pmc.ncbi.nlm.nih.gov/articles/PMC7612541) | Open survey of wearable PPG fundamentals, sensor hardware, signal analysis and cardiovascular applications. | heart-rate, hrv, ppg-raw, blood-pressure | CC-BY-4.0 |  |  |

## Huami / Zepp

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Amazfit Bip OS](https://gadgetbridge.org/internals/specifics/amazfit-bip-os) | Notes on BipOS, a patched Amazfit Bip firmware that adds an app launcher and custom apps via resource files. | Amazfit Bip | AGPL-3.0 |  |  |
| [Huami GPS assistance](https://gadgetbridge.org/internals/topics/huami-gps) | Ways to get AGPS data onto Huami and Zepp OS watches without the vendor app (huami-token, huafetcher, AGPS Helper). | Amazfit, Zepp OS | AGPL-3.0 |  |  |
| [Zepp OS extras](https://gadgetbridge.org/internals/topics/zeppos) | Developer notes for Zepp OS watches: experimental settings, the voice assistant service API and decoding workout summaries. | Zepp OS | AGPL-3.0 |  |  |
| [Zepp OS gadgets](https://gadgetbridge.org/basics/topics/zeppos) | What works and what is missing for Zepp OS watches and bands in Gadgetbridge, including map uploads. | Zepp OS | AGPL-3.0 |  |  |

## Auth keys

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Fossil key retrieval](https://gadgetbridge.org/basics/pairing/fossil-server) | Ways to get the shared secret of Fossil and Skagen hybrid watches: authenticator app, script, patched app, root, mitmproxy. | Fossil Hybrid HR, Skagen | AGPL-3.0 |  |  |
| [Huawei and Honor pairing](https://gadgetbridge.org/basics/pairing/huawei-honor-pairing) | How to pair Huawei and Honor devices without a factory reset by supplying the account ID they are bound to. | Huawei, Honor | AGPL-3.0 |  |  |
| [Nothing CMF key retrieval](https://gadgetbridge.org/basics/pairing/nothing-cmf-server) | How to obtain the authentication key Nothing and CMF watches need, with or without root. | CMF Watch Pro | AGPL-3.0 |  |  |

## Books

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Wearable sensors book code](https://github.com/wearablebiosensing/wearablesensorsbook) (quiet) | MATLAB code accompanying a tutorial on signal processing and machine learning for wearable sensors. |  | unknown | 1 | 2020-03 |
| [An introduction to processing wearable sensor data (book)](https://peterhcharlton.github.io/bsp-book) | Free online book on analysing wearable PPG, ECG and motion data with Python, WFDB and NeuroKit. | heart-rate, ppg-raw, ecg, accelerometer | unknown |  |  |
| [The 2023 wearable photoplethysmography roadmap](https://openaccess.city.ac.uk/id/eprint/31083) | Open-access, book-length review of wearable PPG sensing, signal processing, uses and open problems by about forty authors. | heart-rate, ppg-raw, spo2, blood-pressure | CC-BY-4.0 |  |  |

## Device-to-sensor tables

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Bangle.js 1 technical information (Espruino)](https://www.espruino.com/Bangle.js+Technical) | Per-chip hardware table for Bangle.js 1 with I2C addresses, pins and power control for every sensor. | Bangle.js 1, Bangle.js 2 | docs-only |  |  |
| [Bangle.js 2 technical information (Espruino)](https://www.espruino.com/Bangle.js2+Technical) | Pin and I2C table for every chip in Bangle.js 2, a hackable watch built on SMA Q3 hardware. | Bangle.js 2 | docs-only |  |  |
| [Garmin Elevate sensor generations (the5krunner)](https://the5krunner.com/garmin-features/hardware/elevate-sensor) | Enthusiast page mapping Garmin's Elevate optical sensor generations to the watch models that carry each one, with LED layouts. | Garmin Forerunner, Garmin Fenix, Garmin Venu, Garmin Epix | proprietary |  |  |

## FCC filings

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [FCC filing: WHOOP 4.0 strap (2AJ2X-WS40)](https://fccid.io/2AJ2X-WS40) | FCC application for the WHOOP 4.0 strap with public internal photos of the strap and battery pack, test reports and SAR data. | WHOOP 4.0 | docs-only |  |  |
| [FCC filing: WHOOP 5.0 sensor (2AJ2X-WS50)](https://fccid.io/2AJ2X-WS50) | FCC application for the WHOOP 5.0 sensor with public internal photos, BLE/NFC test reports and SAR reports. | WHOOP 5.0 | docs-only |  |  |
| [FCCID.io](https://fccid.io) | Free mirror of FCC equipment authorisations, searchable by FCC ID, company or frequency, with each filing's exhibits (internal photos, test reports) as PDFs. |  | docs-only |  |  |

## Gadgetbridge

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Gadgetbridge website and documentation](https://codeberg.org/Freeyourgadget/website) | Source of gadgetbridge.org: user guides, pairing and key-retrieval guides, protocol notes for many vendors, and the device support data file. |  | AGPL-3.0 |  |  |
| [Health Connect integration](https://gadgetbridge.org/basics/integrations/health-connect) | Which Gadgetbridge data types are written to Android Health Connect and how syncing works. | heart-rate, hrv, spo2, skin-temperature, respiration, sleep and 5 more | AGPL-3.0 |  |  |
| [OpenTracks API in Gadgetbridge](https://gadgetbridge.org/internals/topics/opentracks-api) | How Gadgetbridge starts and stops OpenTracks recordings from the watch and shows live stats, with adb test commands. | activity, gps | AGPL-3.0 |  |  |

## Google

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [FitBitDeviceScanner](https://github.com/samdmarshall/FitBitDeviceScanner) (quiet) | Early notes and code recreating the Fitbit Bluetooth protocol. | Fitbit Flex, Fitbit One | unknown | 2 | 2014-09 |
| [Google Fit APIs](https://developers.google.com/fit) | Google Fit APIs documentation, the older Android and REST fitness store that Health Connect replaces. | Wear OS watches | docs-only |  |  |
| [Google Health API: about and Fitbit shutdown timeline](https://developers.google.com/health/about) | Google's overview of the Google Health API with the Fitbit Web API timeline: support ended 30 September 2026, turned off 2 November 2026, HTTP 410. | Fitbit, Pixel Watch | docs-only |  |  |

## Withings

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [withings-ble-protocol-study](https://github.com/rworne/withings-ble-protocol-study) | Independent documentation of Withings devices' Bluetooth protocols and firmware structures. | Withings ScanWatch, Withings Body+, Withings BPM Connect | MIT | 19 | 2026-12 |
| [scanwatch_ble](https://github.com/SureshotM6/scanwatch_ble) | Tools for ScanWatch Bluetooth interoperability and firmware parsing. | Withings ScanWatch | MIT | 6 | 2025-08 |
| [Withings available health data](https://developer.withings.com/developer-guide/v3/data-api/all-available-health-data) | Withings' table of every health data type the API exposes and which device produces it. | Withings ScanWatch, Withings Body+, Withings BPM Connect, Withings Sleep Analyzer | docs-only |  |  |

## Apple

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [health-auto-export](https://github.com/Lybron/health-auto-export) | Documentation for the Health Auto Export app's REST API that pushes Apple Health data to your own server. | Apple Watch, iPhone | unknown | 277 | 2026-01 |
| [Apple Health Research (ResearchKit, CareKit, SensorKit)](https://healthresearch.apple.com) | Apple's health-research site covering ResearchKit, CareKit and SensorKit for study builders. | Apple Watch, iPhone | docs-only |  |  |

## Garmin

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Garmin Connect Personal API FAQ](https://developer.garmin.com/gc-developer-program/personal/personal-faq) | Garmin's FAQ for the Personal API: a self-made key for your own data, key expiry of 30 days to a year, 24-hour tokens, not for multi-user apps. | Garmin | docs-only, registration |  |  |
| [Garmin devices in Gadgetbridge](https://gadgetbridge.org/basics/topics/garmin) | What Gadgetbridge does with Garmin watches: FIT file sync, data kept on the phone, fake OAuth for weather and AGPS, and import of a Garmin Connect export. | Garmin | AGPL-3.0 |  |  |

## Huawei

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Huawei and Honor gadgets](https://gadgetbridge.org/basics/topics/huawei-honor) | Feature list and gaps for Huawei and Honor watches and bands in Gadgetbridge. | Huawei, Honor | AGPL-3.0 |  |  |
| [Huawei and Honor specifics](https://gadgetbridge.org/internals/topics/huawei-honor-specifics) | How Gadgetbridge reads Huawei and Honor sleep (TruSleep), activity and workout data, with known quirks. | Huawei, Honor | AGPL-3.0 |  |  |

## Rings

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [ColmiSmartRing](https://github.com/YannisDC/ColmiSmartRing) | Exploration of Bluetooth protocols of Colmi smart rings. | Colmi R02 | unknown | 32 | 2026-02 |
| [Smart-Ring-Protocol](https://github.com/saksham2001/Smart-Ring-Protocol) | Write-up and code hacking a cheap AliExpress smart ring's Bluetooth protocol. | Cheap BLE rings | unknown | 28 | 2026-05 |

## Xiaomi

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Xiaomi_scale_scan](https://github.com/chaeplin/Xiaomi_scale_scan) (quiet) | Reads Xiaomi scale advertisement data and documents its format. | Xiaomi Mi Scale | unknown | 38 | 2016-06 |
| [Xiaomi protobuf watches](https://gadgetbridge.org/basics/topics/xiaomi-protobuf) | Feature list and activity-sync notes for newer Xiaomi bands and watches that use the protobuf protocol. | Xiaomi Smart Band 8+, Redmi Watch | AGPL-3.0 |  |  |

## Apple HealthKit

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [HKHeartbeatSeriesBuilder](https://developer.apple.com/documentation/healthkit/hkheartbeatseriesbuilder) | HealthKit's builder for saving a beat-to-beat series: the one raw-ish wearable signal a third-party app can write into Apple Health. | hrv | docs-only |  |  |

## AsteroidOS

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [AsteroidOS supported watches](https://asteroidos.org/watches) | Install guides for each watch AsteroidOS runs on, split into supported and experimental, with a hardware-feature status table. | TicWatch Pro 2018/2020, Google Pixel Watch 2, OPPO Watch, TicWatch C2/C2+, Huawei Watch, TicWatch E2/S2 and 22 more | docs-only |  |  |

## Berry

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [BCI_Protocol](https://github.com/zh2x/BCI_Protocol) (quiet) | Protocol document for Bluetooth and USB oximeters made by Shanghai Berry Medical. | Berry oximeters | unknown | 38 | 2017-04 |

## Bluetooth health services

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Generic Health Sensor guide](https://www.bluetooth.com/wp-content/uploads/2024/03/GenericHealthSensorGuide.pdf) | Bluetooth SIG explainer on how Generic Health Sensor and IEEE 11073-10206 fit together. | heart-rate, ppg-raw, ecg, spo2 | docs-only |  |  |

## Comparisons

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Amazfit-Helio-Strap-vs-Whoop](https://github.com/danilofiumi/Amazfit-Helio-Strap-vs-Whoop) | Methodology and code comparing Amazfit Helio Strap data with WHOOP. | Amazfit Helio Strap, WHOOP | unknown | 3 | 2025-09 |

## ECG

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [IntroECG](https://github.com/PierreElias/IntroECG) | Resource library for getting started with deep learning on electrocardiograms. | ecg | unknown | 193 | 2026-04 |

## Empatica

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Empatica E4 sunset notice](https://www.empatica.com/research/e4-sunset) | Empatica's notice retiring the E4 wristband and its developer tools, pointing research users to EmbracePlus. | Empatica E4 | docs-only |  |  |

## Fitbit

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Fitbit third-party apps and clock faces notice](https://support.google.com/fitbit/answer/14237121) | Google's help page saying Fitbit smartwatches can no longer install or update third-party apps and clock faces from 28 November 2026. | Fitbit Sense 2, Fitbit Sense, Fitbit Versa 4, Fitbit Versa 3, Fitbit Versa 2, Fitbit Versa Lite and 2 more | docs-only |  |  |

## Fossil

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [fossil-hr-tools](https://github.com/arjan-s/fossil-hr-tools) (archived) | Tools and notes from reverse engineering the Fossil Hybrid HR. | Fossil Hybrid HR | AGPL-3.0 | 2 | 2023-10 |

## Gadgetbridge database

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Gadgetbridge data management](https://gadgetbridge.org/internals/development/data-management) | Where Gadgetbridge keeps its SQLite database, how to export and merge it, with SQL and Python examples for reading samples. | heart-rate, spo2, sleep, steps, activity, stress | AGPL-3.0 |  |  |

## Linux on watches

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [postmarketOS watch ports](https://wiki.nura.eco/wiki/Category:Watch) | Wiki list of watches with postmarketOS ports running mainline-style Linux and the AsteroidOS interface. | Google Pixel Watch 2, Google Pixel Watch 3, Fossil Gen 6, LG G Watch, LG G Watch R, TicWatch Pro and 3 more | docs-only |  |  |

## Movesense

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Movesense developer docs](https://www.movesense.com/docs) | Movesense developer documentation for the sensor's API and data resources. | Movesense MD, Movesense Flash | docs-only |  |  |

## Ollee

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Ollee protocol](https://gadgetbridge.org/internals/specifics/ollee-protocol) | Frame format and commands of the Ollee Watch One over the Nordic UART service, with CRC details. | Ollee Watch One | AGPL-3.0 |  |  |

## Oura

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Oura API access (support article)](https://support.ouraring.com/hc/en-us/articles/4415266939155-The-Oura-API) | Oura's own support note on who can use the API, including the membership requirement for Gen 3 and Oura Ring 4 users. | Oura Gen 3, Oura Ring 4 | docs-only |  |  |

## Peloton

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [peloton-api-spec](https://github.com/pelo-tech/peloton-api-spec) (quiet) | Unofficial OpenAPI description of the Peloton API. | Peloton Bike | unknown | 29 | 2021-05 |

## PineTime / InfiniTime

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [InfiniTime BLE services doc](https://github.com/InfiniTimeOrg/InfiniTime/blob/main/doc/ble.md) | Lists every BLE service and characteristic InfiniTime exposes (heart rate, motion, music, navigation, file system) for anyone writing a companion. | PineTime | GPL-3.0 |  |  |

## Polar

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Polar developers](https://www.polar.com/en/developers) | Polar's developer landing page linking the BLE SDK, AccessLink and research tools. | Polar watches, Polar H10 | docs-only |  |  |

## Raw sensor loggers

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [awesome-sensor-logger](https://github.com/tszheichoi/awesome-sensor-logger) | Docs, tools and sample code for the Sensor Logger app, whose Apple Watch and Wear OS companions log heart rate and wrist motion. | Wear OS watches, Apple Watch | MIT | 398 | 2026-12 |

## Samsung

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Samsung Health via Health Connect (FAQ)](https://developer.samsung.com/health/health-connect-faq.html) | Samsung's FAQ on reaching Samsung Health data through Android Health Connect. | Galaxy Watch, Galaxy Ring | docs-only |  |  |

## Sleep Number

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [sleepiq](https://github.com/erichelgeson/sleepiq) (quiet) | Early notes documenting the SleepIQ API. | Sleep Number 360 | unknown | 36 | 2014-12 |

## Suunto

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [suunto-t3c](https://github.com/lawnjam/suunto-t3c) (quiet) | Attempt to reverse engineer the Suunto t3c sync protocol. | Suunto t3c | unknown | 9 | 2011-06 |

## Ultrahuman

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Ultrahuman Partnership API post](https://www.ultrahuman.com/blog/accessing-the-ultrahuman-partnership-api) | Ultrahuman's post explaining how partners get OAuth access to user-consented ring data. | Ultrahuman Ring Air | docs-only |  |  |

## Wear OS

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [TicWatch Pro 3 sensor list](https://github.com/VictorRubia/TFM) | Thesis repository with a sensor dump of a TicWatch Pro 3 that lists a raw PPG sensor beside the heart rate sensor. | TicWatch Pro 3 | CC0-1.0 | 0 | 2025-01 |

## WHOOP

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [whoomp](https://github.com/k0n5n/whoomp) | Notes and scripts from reverse engineering the WHOOP 4.0 strap. | WHOOP 4.0 | unknown | 2 | 2025-02 |
