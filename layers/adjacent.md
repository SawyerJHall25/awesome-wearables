# Adjacent sensing

EEG, AI pendants and glasses, hearing, CPAP and camera-based sensing.

494 projects in 16 groups. Generated from [`data/projects/adjacent.jsonl`](../data/projects/adjacent.jsonl); to add one, see [CONTRIBUTING](../CONTRIBUTING.md). [Back to the index](../README.md).

[EEG](#eeg) · [CPAP](#cpap) · [Smart glasses](#smart-glasses) · [Camera vital signs](#camera-vital-signs) · [Lab Streaming Layer](#lab-streaming-layer) · [Hearing](#hearing) · [AI pendants](#ai-pendants) · [HRV biofeedback](#hrv-biofeedback) · [Cycle tracking](#cycle-tracking) · [ECG viewers](#ecg-viewers) · [Run and ride sensors](#run-and-ride-sensors) · [fNIRS](#fnirs) · [Wi-Fi sensing](#wi-fi-sensing) · [EMG](#emg) · [Light exposure](#light-exposure) · [Personal analytics](#personal-analytics)

## EEG

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [MNE-Python](https://github.com/mne-tools/mne-python) | The standard Python toolkit for EEG and MEG analysis that most headband tools build on. | eeg | BSD-3-Clause | 3.6k | 2026-12 |
| [BrainFlow](https://github.com/brainflow-dev/brainflow) | One API in many languages for reading raw EEG, EMG, ECG, PPG and motion from Muse, OpenBCI, Neurosity, BrainBit, Unicorn, EmotiBit and more. | Muse 2016, Muse 2, Muse S, Muse S Athena, OpenBCI Cyton, OpenBCI Ganglion and 11 more | MIT | 1.8k | 2026-12 |
| [arl-eegmodels](https://github.com/vlawhern/arl-eegmodels) (quiet) | Collection of convolutional networks for EEG from the Army Research Lab. | eeg | unknown | 1.6k | 2022-05 |
| [awesome-bci](https://github.com/NeuroTechX/awesome-bci) | Community list of BCI hardware, software, datasets and courses. | eeg | unknown | 1.6k | 2026-12 |
| [fieldtrip](https://github.com/fieldtrip/fieldtrip) | MATLAB toolbox for EEG, MEG and iEEG analysis. | eeg | GPL-3.0 | 994 | 2026-12 |
| [OpenBCI GUI](https://github.com/OpenBCI/OpenBCI_GUI) | Desktop app that records and streams Cyton and Ganglion EEG, EMG and ECG, with LSL, OSC and UDP outputs. | OpenBCI Cyton, OpenBCI Ganglion | MIT | 992 | 2026-04 |
| [Brain (Arduino)](https://github.com/kitschpatrol/brain) | Arduino library that reads NeuroSky EEG chips, often from hacked toy headsets. | NeuroSky MindFlex, NeuroSky TGAM, NeuroSky MindWave | LGPL-3.0 | 986 | 2026-11 |
| [PiEEG-8](https://github.com/pieeg-club/EEGwithRaspberryPI) | Raspberry Pi shield measuring eight channels of EEG, EMG and ECG with an ADS1299. | PiEEG | unknown | 957 | 2026-11 |
| [eeglab](https://github.com/sccn/eeglab) | MATLAB environment for EEG and other electrophysiology signal processing and visualisation. | eeg | unknown | 816 | 2026-12 |
| [muse-lsl](https://github.com/alexandrebarachant/muse-lsl) | Python tool that streams raw EEG, PPG and motion from Muse headbands into Lab Streaming Layer over Bluetooth. | Muse 2016, Muse 2, Muse S | BSD-3-Clause | 791 | 2026-09 |
| [pyRiemann](https://github.com/pyRiemann/pyRiemann) | Machine learning for multivariate signals using Riemannian geometry, widely used for EEG. | eeg | BSD-3-Clause | 788 | 2026-12 |
| [Epoc.js](https://github.com/charliegerard/Epoc.js) (quiet) | Node.js addon over the Emotiv C++ SDK. | Emotiv EPOC, Emotiv Insight | MIT | 786 | 2020-12 |
| [ironbci](https://github.com/pieeg-club/ironbci) | Wearable Bluetooth LE brain-computer interface on ADS1299 and STM32 with mobile SDK. | ironbci | unknown | 649 | 2026-10 |
| [torcheeg](https://github.com/torcheeg/torcheeg) | PyTorch library for EEG signal analysis. | eeg | unknown | 588 | 2026-11 |
| [EEG-ExPy](https://github.com/NeuroTechX/EEG-ExPy) | Runs classic EEG experiments (ERP, SSVEP) on consumer headsets such as Muse, OpenBCI and Neurosity, built on MNE. | Muse 2, OpenBCI Cyton, OpenBCI Ganglion, Neurosity Crown | BSD-3-Clause | 581 | 2026-11 |
| [emokit](https://github.com/openyou/emokit) (archived) | Reverse-engineered driver for raw data from the original Emotiv EPOC without the vendor SDK. | Emotiv EPOC | unknown | 565 | 2019-07 |
| [Ultracortex](https://github.com/OpenBCI/Ultracortex) (quiet) | 3D-printable EEG headset frame for OpenBCI boards. | Ultracortex, OpenBCI Cyton, OpenBCI Ganglion | GPL-3.0 | 417 | 2022-09 |
| [eegsynth](https://github.com/eegsynth/eegsynth) | Converts real-time EEG, ECG and EMG into sound and visuals. | ecg, eeg, emg | GPL-3.0 | 415 | 2026-02 |
| [Neurosity JavaScript SDK](https://github.com/neurosity/neurosity-sdk-js) | Official SDK for Neurosity Crown and Notion headsets: raw EEG, signal quality and focus/calm scores. | Neurosity Crown, Neurosity Notion | MIT | 374 | 2026-06 |
| [muse-js](https://github.com/urish/muse-js) (quiet) | JavaScript library that reads Muse EEG over Web Bluetooth in the browser. | Muse 2016, Muse 2 | MIT | 308 | 2024-09 |
| [Emotiv Cortex examples](https://github.com/Emotiv/cortex-example) | Official example clients for the Emotiv Cortex API in several languages. | Emotiv Insight, Emotiv EPOC X | MIT | 268 | 2026-12 |
| [eeg-101](https://github.com/NeuroTechX/eeg-101) (archived) | React Native tutorial app that teaches EEG basics with a Muse. | Muse 2016 | ISC | 266 | 2021-04 |
| [EEGrunt](https://github.com/curiositry/EEGrunt) (quiet) | Python analysis utilities for OpenBCI and Muse recordings. | OpenBCI Cyton, Muse 2016, OpenBCI, Muse | unknown | 261 | 2017-06 |
| [BlueMuse](https://github.com/kowalej/BlueMuse) | Windows app that streams Muse 2016, Muse 2 and Muse S data to Lab Streaming Layer. | Muse 2016, Muse 2, Muse S | GPL-3.0 | 247 | 2026-11 |
| [python-mindwave](https://github.com/akloster/python-mindwave) (quiet) | Python scripts for the NeuroSky MindWave headset. | NeuroSky MindWave | unknown | 223 | 2021-09 |
| [EEGEdu](https://github.com/kylemath/EEGEdu) | Browser EEG playground and tutorials using a Muse over Web Bluetooth. | Muse 2016, Muse 2, Muse, OpenBCI | MIT | 206 | 2026-12 |
| [Timeflux](https://github.com/timeflux/timeflux) (quiet) | Python framework for real-time acquisition and processing of biosignals, with BrainFlow, LSL and OpenBCI plugins. | ppg-raw, ecg, eeg, emg | MIT | 192 | 2024-12 |
| [Low-cost SSVEP BCI](https://github.com/RonanB96/Low-Cost-EEG-Based-BCI) | Student EEG BCI that types on a simple keyboard using steady-state visual evoked potentials. | SSVEP BCI | Apache-2.0 | 173 | 2026-10 |
| [FreeEEG32](https://github.com/neuroidss/FreeEEG32-beta) | 32-channel mobile EEG board using four AD7771 converters and an STM32H7. | FreeEEG32 | AGPL-3.0 | 168 | 2025-11 |
| [Dreamento](https://github.com/dreamento/dreamento) (quiet) | Python toolbox for recording, monitoring and offline analysis of Hypnodyne ZMax sleep EEG, with autoscoring and stimulation. | Hypnodyne ZMax | MIT | 154 | 2024-03 |
| [neuromore Studio](https://github.com/neuromore/studio) | Visual neurofeedback and biofeedback editor that connects many consumer biosensors. | Muse 2, OpenBCI Cyton, Emotiv EPOC, Polar H10 | mixed | 154 | 2026-11 |
| [OpenBCI documentation](https://github.com/OpenBCI/Documentation) | Source of docs.openbci.com: board protocols, firmware commands, electrode guides and third-party software lists. | OpenBCI Cyton, OpenBCI Ganglion | unknown | 152 | 2026-12 |
| [python-emotiv](https://github.com/ozancaglayan/python-emotiv) (archived) | Python module for the Emotiv EPOC on Linux. | Emotiv EPOC | GPL-3.0 | 134 | 2024-07 |
| [python-mindwave-mobile](https://github.com/robintibor/python-mindwave-mobile) (quiet) | Reads data from a NeuroSky MindWave Mobile on Linux. | NeuroSky MindWave Mobile | MIT | 123 | 2019-05 |
| [eeg-pipes](https://github.com/neurosity/eeg-pipes) (quiet) | RxJS operators for filtering and band-power on EEG streams in Node and the browser. | eeg | MIT | 116 | 2023-05 |
| [OpenMuse](https://github.com/DominiqueMakowski/OpenMuse) | Python decoder that records and streams Muse S Athena EEG, optics and motion over LSL. | Muse S Athena | unknown | 115 | 2026-01 |
| [skill](https://github.com/NeuroSkill-com/skill) | Brain-computer interface system for consumer EEG headsets with an agent interface. | eeg | GPL-3.0 | 109 | 2026-12 |
| [EEGFrontier](https://github.com/TheusHen/EEGFrontier) | RP2040 and ADS1299 EEG board; V1 has pending fixes and V2 is in development. | EEGFrontier | MIT | 107 | 2026-09 |
| [mindwave-python](https://github.com/BarkleyUS/mindwave-python) (quiet) | Python parser for one or more NeuroSky MindWave headsets at once. | NeuroSky MindWave | unknown | 104 | 2013-10 |
| [dreem-learning-open](https://github.com/Dreem-Organization/dreem-learning-open) | Benchmark code for sleep-staging models on the Dreem Open Datasets recorded with headband and PSG. | Dreem | MIT | 103 | 2026-08 |
| [node-neurosky](https://github.com/dluxemburg/node-neurosky) (quiet) | Node.js client for NeuroSky's ThinkGear socket protocol. | NeuroSky MindWave | MIT | 96 | 2019-04 |
| [MNE-LSL](https://github.com/mne-tools/mne-lsl) | Real-time LSL streaming framework built on MNE-Python, usable with any headset that publishes LSL. | eeg | BSD-3-Clause | 95 | 2026-12 |
| [HackEEG shield](https://github.com/starcat-io/hackeeg-shield) (quiet) | TI ADS1299 Arduino Due shield for EEG and other biopotentials. | HackEEG | CERN-OHL-1.2 | 85 | 2021-06 |
| [emotiv-lsl](https://github.com/vtr0n/emotiv-lsl) | LSL server for the Emotiv EPOC X. | Emotiv EPOC X | unknown | 84 | 2024-12 |
| [EEG-GPT (Neurosity)](https://github.com/neurosity/EEG-GPT) (quiet) | Foundation model work trained for the Neurosity Crown. | Neurosity Crown | MIT | 79 | 2024-07 |
| [amused-py](https://github.com/Amused-EEG/amused-py) | Direct BLE implementation for Muse S Athena streaming EEG, heart rate and SpO2 without the vendor SDK. | Muse S Athena | MIT | 70 | 2026-04 |
| [OpenBCI cEEGrid adapter](https://github.com/MKnierim/openbci-ceegrids) (quiet) | Build guide for connecting around-the-ear cEEGrid electrodes to OpenBCI boards. | cEEGrid, OpenBCI, OpenBCI Cyton | CC-BY-SA-4.0 | 70 | 2024-09 |
| [Mind Monitor Python samples](https://github.com/Enigma644/MindMonitorPython) (quiet) | Python examples for receiving the Mind Monitor app's OSC stream of Muse data. | Muse 2, Muse S | GPL-3.0 | 69 | 2022-08 |
| [pyMuse](https://github.com/PolyCortex/pyMuse) (quiet) | Python tools for working with Muse headband data. | Muse 2016 | MIT | 68 | 2019-04 |
| [Unicorn Suite](https://github.com/gtec-neurotechnology/unicorn-suite-hybrid-black) (quiet) | g.tec's software, APIs and examples for the Unicorn Hybrid Black eight-channel EEG headset. | g.tec Unicorn | unknown | 67 | 2023-04 |
| [PiEEG-16](https://github.com/pieeg-club/PiEEG-16) | Sixteen-channel EEG shield for Raspberry Pi with two ADS1299s. | PiEEG-16 | unknown | 65 | 2026-10 |
| [OpenBCI LSL](https://github.com/openbci-archive/OpenBCI_LSL) (quiet) | Older Python app that streams OpenBCI boards into Lab Streaming Layer. | OpenBCI Cyton, OpenBCI Ganglion | unknown | 63 | 2024-01 |
| [Neurosity Python SDK](https://github.com/neurosity/neurosity-sdk-python) | Official Python SDK for Neurosity headsets. | Neurosity Crown | MIT | 58 | 2026-02 |
| [neurosky-android-sdk](https://github.com/pwittchen/neurosky-android-sdk) (quiet) | Android SDK for the NeuroSky MindWave Mobile. | NeuroSky MindWave Mobile, NeuroSky MindWave | Apache-2.0 | 58 | 2020-11 |
| [Emotiv LSL](https://github.com/Emotiv/labstreaminglayer) | Official bridge from Emotiv headsets into Lab Streaming Layer. | Emotiv Insight, Emotiv EPOC X | MIT | 56 | 2025-05 |
| [explorepy](https://github.com/Mentalab-hub/explorepy) | Python API for Mentalab Explore wearable ExG amplifiers, with LSL output. | Mentalab Explore | unknown | 56 | 2026-12 |
| [eegOSCworkshop](https://github.com/evsc/eegOSCworkshop) (quiet) | OSC broadcaster and clients for Zeo, ThinkGear and Muse headbands. | Zeo, NeuroSky MindWave, Muse 2016 | unknown | 55 | 2024-01 |
| [ardEEG](https://github.com/pieeg-club/ardEEG) | Eight-channel ADS1299 shield for Arduino UNO R4 WiFi streaming EEG, EMG and ECG over Wi-Fi. | ardEEG | unknown | 53 | 2026-10 |
| [rustymind](https://github.com/junjunjd/rustymind) (quiet) | Rust driver, parser and live plotter for the NeuroSky MindWave. | NeuroSky MindWave | MIT | 52 | 2022-04 |
| [pythinkgear](https://github.com/groner/pythinkgear) (quiet) | Python parser for NeuroSky's ThinkGear protocol. | NeuroSky MindSet, NeuroSky MindWave | BSD-3-Clause | 47 | 2021-08 |
| [Emotiv Unity plugin](https://github.com/Emotiv/unity-plugin) | Official Unity integration for the Cortex API. | Emotiv Insight, Emotiv EPOC X | MIT | 46 | 2026-11 |
| [Muse Analysis Tools](https://github.com/digital-cinema-arts/Muse-Analysis-Tools) (quiet) | Analyses and charts Muse recordings exported from Mind Monitor. | Muse 2, Muse S | AGPL-3.0 | 42 | 2024-01 |
| [NeuroskyHacking](https://github.com/JimRoskind/NeuroskyHacking) (quiet) | Arduino code that reads and graphs EEG from a Star Wars Force Trainer's NeuroSky chip. | Star Wars Force Trainer | Apache-2.0 | 42 | 2024-01 |
| [cosleep](https://github.com/Frederik-D-Weber/cosleep) (quiet) | Closed- and open-loop auditory slow-oscillation stimulation during sleep using OpenBCI recordings. | OpenBCI Cyton | unknown | 41 | 2023-07 |
| [Open ExG Headphones](https://github.com/MKnierim/openbci-headphones) (quiet) | Build guide for headphones with ear-cup electrodes that record EEG through an OpenBCI board. | OpenBCI Cyton, OpenBCI | unknown | 38 | 2023-04 |
| [RobustSleepNet](https://github.com/Dreem-Organization/RobustSleepNet) (quiet) | Transfer-learning sleep stager that adapts across montages, including the Dreem headband's. | Dreem | MIT | 38 | 2021-08 |
| [muse-lsl (Node.js)](https://github.com/urish/muse-lsl) (quiet) | Node.js bridge from a Muse 2016 headset to Lab Streaming Layer. | Muse 2016 | unknown | 36 | 2017-11 |
| [Emotiv OSC](https://github.com/Emotiv/opensoundcontrol) (quiet) | Official Open Sound Control output for Emotiv headsets. | Emotiv Insight, Emotiv EPOC X | MIT | 33 | 2024-03 |
| [ironbci-32](https://github.com/pieeg-club/ironbci-32) | 32-channel 24-bit acquisition board with four AD7771 converters and an STM32H7 over USB. | ironbci-32 | unknown | 33 | 2026-10 |
| [OpenBCI Ganglion firmware](https://github.com/OpenBCI/OpenBCI_Ganglion_Library) | Firmware for the four-channel Ganglion board and its Bluetooth LE packet format. | OpenBCI Ganglion | MIT | 32 | 2026-01 |
| [ganglion-ble](https://github.com/neurosity/ganglion-ble) (archived) | Web Bluetooth client for the OpenBCI Ganglion board. | OpenBCI Ganglion | unknown | 29 | 2018-02 |
| [Lucid Scribe ThinkGear plugin](https://github.com/lucidcode/LucidScribe-ThinkGear-EEG) (quiet) | Lucid Scribe plugin for NeuroSky MindSet and MindWave that detects REM and triggers audio. | NeuroSky MindWave | unknown | 28 | 2022-05 |
| [XvMuse](https://github.com/jasonjsnell/XvMuse) | Swift library that connects to Muse headbands from Apple platforms. | Muse 2, Muse S | unknown | 27 | 2026-11 |
| [emotiv-cortex2-python-client](https://github.com/methylDragon/emotiv-cortex2-python-client) (quiet) | Threaded asynchronous Python client for the Emotiv Cortex 2 API. | Emotiv Insight, Emotiv EPOC X | MIT | 24 | 2020-01 |
| [web-muse](https://github.com/itayinbarr/web-muse) | Maintained Web Bluetooth library for Muse EEG devices, an alternative to muse-js. | Muse 2, Muse S | MIT | 24 | 2026-10 |
| [ironbci 3D-printable EEG headset](https://github.com/pieeg-club/ironbci_3D_EEG_Printable_Headset) | Fully 3D-printable EEG cap designed for ironbci and adaptable to other boards. | ironbci headset | unknown | 23 | 2025-11 |
| [Ear-EEG sleep knowledge distillation](https://github.com/Mithunjha/EarEEG_KnowledgeDistillation) (quiet) | Sleep-staging model that transfers scalp-EEG knowledge to ear-EEG recordings. | sleep, eeg | unknown | 22 | 2022-11 |
| [Muse EEG Toolkit (Android)](https://github.com/padster/Muse-EEG-Toolkit) (quiet) | Utilities for building Muse apps on Android. | Muse 2016 | MIT | 22 | 2018-02 |
| [MuseLSL2](https://github.com/DominiqueMakowski/MuseLSL2) | Lighter, updated muse-lsl interface for streaming and recording Muse EEG. | Muse 2, Muse S | MIT | 21 | 2025-10 |
| [cnn_eeg](https://github.com/smellslikeml/cnn_eeg) (quiet) | Wearable EEG device on a Raspberry Pi that runs a CNN to predict seizures. | eeg | unknown | 20 | 2020-01 |
| [uvicMuse](https://github.com/Venryx/uvicMuse) (quiet) | Connects a Muse headband and streams to LSL or MATLAB. | Muse 2016, Muse 2 | BSD-3-Clause | 18 | 2020-04 |
| [ESPMuseOSC](https://github.com/Enigma644/ESPMuseOSC) (quiet) | ESP8266 receiver for Mind Monitor's OSC stream. | Muse 2, Muse S | unknown | 17 | 2021-05 |
| [UnicornHybridBlack tools](https://github.com/mattpontifex/UnicornHybridBlack) (quiet) | EEGLAB and Python functions for the Unicorn Hybrid Black. | g.tec Unicorn | GPL-3.0 | 17 | 2024-04 |
| [BioRon active EEG electrode](https://github.com/pieeg-club/BioRon_EEG) | Open active EEG electrode with low-noise supply, two-stage amplifier and driven right leg. | BioRon | unknown | 15 | 2026-09 |
| [zeoLibrary](https://github.com/evsc/zeoLibrary) (quiet) | Processing library to import, stream and analyse Zeo headband sleep data. | Zeo | unknown | 15 | 2024-05 |
| [MicroBCI](https://github.com/pieeg-club/MicroBCI) | Eight-channel ADS1299 EEG shield for the STM32 NUCLEO-WB55 streaming over BLE. | MicroBCI | unknown | 13 | 2026-10 |
| [MuseJS](https://github.com/Respiire/MuseJS) (quiet) | Vanilla JavaScript library for Muse 2 and Muse S over Web Bluetooth. | Muse 2, Muse S | MIT | 13 | 2022-06 |
| [Petal API getting started](https://github.com/PetalTech/petal-api-getting-started) (quiet) | Example scripts for LSL streaming and the Petal Metrics EEG processing API. | Muse 2, Muse S | MIT | 13 | 2021-11 |
| [tgam1Arduino](https://github.com/woolgathering/tgam1Arduino) (quiet) | Notes and code for hacking the NeuroSky TGAM1 EEG module with an Arduino. | NeuroSky TGAM | GPL-3.0 | 13 | 2018-02 |
| [fNIRS-EEG-Server](https://github.com/CaydenPierce/fNIRS-EEG-Server) (quiet) | Live-streams fNIRS from Blueberry glasses and EEG from a Muse. | Muse 2, Blueberry glasses | GPL-3.0 | 12 | 2023-07 |
| [BrainFlow Android example](https://github.com/brainflow-dev/BrainFlowAndroidTest) | Android example app streaming Muse EEG and accelerometer through BrainFlow over BLE. | Muse 2, Muse S | MIT | 10 | 2026-09 |
| [MaxMuse](https://github.com/lched/MaxMuse) | Max/MSP externals for Muse 2 or any LSL EEG stream. | Muse 2 | MIT | 10 | 2026-09 |
| [nosc-toolkit](https://github.com/roberttwomey/nosc-toolkit) (quiet) | Unity toolkit for consciousness-state work that reads Muse EEG and Polar heart-rate variability. | Muse, Polar | unknown | 10 | 2019-03 |
| [Lucid Scribe Muse plugin](https://github.com/lucidcode/LucidScribe-InteraXon-Muse-EEG) (quiet) | Lucid Scribe plugin that monitors Muse EEG and motion during sleep. | Muse 2, Muse S | unknown | 9 | 2015-05 |
| [DreemEEG](https://github.com/jabituyaben/DreemEEG) (quiet) | Proof-of-concept scripts that capture the Dreem headband's low-quality fitting-check EEG stream over Bluetooth. | Dreem, Dreem 2 | unknown | 8 | 2022-02 |
| [ESP-BlueMuse](https://github.com/pkerspe/ESP-BlueMuse) (archived) | ESP32 library that reads EEG, gyro and accelerometer from a Muse over BLE. | Muse 2016 | unknown | 8 | 2020-07 |
| [IDUN Guardian client examples](https://github.com/iduntech/idun-guardian-client-examples) (archived) | Examples for the IDUN Guardian in-ear EEG SDK, including LSL streaming. | IDUN Guardian | unknown | 8 | 2024-01 |
| [Muse Athena data format parser](https://github.com/AbosaSzakal/MuseAthenaDataformatParser) | Early public write-up and parser of the Muse S Athena Bluetooth packet format. | Muse S Athena | unknown | 8 | 2025-10 |
| [Muse.Net](https://github.com/mharthoorn/Muse.Net) (quiet) | C# .NET client library for Muse headbands. | Muse 2016, Muse 2 | MIT | 8 | 2018-11 |
| [oyu EEG](https://github.com/enkhbold470/oyu) | ESP32-S3 EEG front end with an alpha-wave eyes-open/closed test in the README. | oyu | MIT | 8 | 2026-08 |
| [muse-athena-test](https://github.com/OliverACollins/muse-athena-test) | Experiment code that records EEG from a Muse S Athena headband with stimulus markers in a face-categorisation task. | Muse S Athena | unknown | 7 | 2026-07 |
| [Neurosity pylsl starter](https://github.com/neurosity/neurosity-pylsl-starter) (quiet) | Starter project for reading a Crown's LSL stream in Python for custom analysis. | Neurosity Crown | MIT | 7 | 2020-02 |
| [remind-eeg](https://github.com/yuriy-mikityuk/remind-eeg) | REM-gated targeted memory reactivation research engine for Muse S Athena. | Muse S Athena | MIT | 7 | 2026-10 |
| [Altiumeeg 32-channel EEG board](https://github.com/shiva16/Altiumeeg) | Open-hardware 32-channel EEG and BCI acquisition board using four ADS1299 front ends and an ARM Cortex-M3. | eeg | Apache-2.0 | 6 | 2026-08 |
| [ChannelSigExplorer](https://github.com/listplot3d/ChannelSigExplorer) | Real-time processing and display of biosignal channels, aimed at a DIY EEG headband. | eeg | MIT | 6 | 2025-11 |
| [CyKit](https://github.com/CymatiCorp/CyKit-Python-3.3) (quiet) | Python tool for raw Emotiv EPOC data without the vendor SDK. | Emotiv EPOC, Emotiv EPOC+ | unknown | 6 | 2018-12 |
| [EEG-ECG-TGAM-Toolkit](https://github.com/ChenYY-Offical/EEG-ECG-TGAM-Toolkit) | Real-time visualization and analysis for single-channel EEG and ECG from TGAM-protocol sensors, for research use. | ecg, eeg | unknown | 6 | 2026-01 |
| [FreeMyZeo](https://github.com/ericblue/FreeMyZeo) (quiet) | Exporter for sleep data from the defunct myzeo.com. | Zeo | unknown | 6 | 2013-05 |
| [mendi-ble-python](https://github.com/BioMycoBit/mendi-ble-python) | Unofficial Python BLE client that streams Mendi fNIRS headband optics with browser visualisation. | Mendi | MIT | 6 | 2025-08 |
| [muse (Athena recorder)](https://github.com/antonio-pedro-ribeiro/muse) | Records, views and analyses Muse S Athena EEG on your own computer over direct Bluetooth. | Muse S Athena | unknown | 6 | 2026-12 |
| [unicorn-lsl](https://github.com/mesca/unicorn-lsl) (quiet) | Streams a g.tec Unicorn into Lab Streaming Layer. | g.tec Unicorn | unknown | 6 | 2019-11 |
| [pieeg-home-lab](https://github.com/jurecerkez-code/pieeg-home-lab) | Setup guide, streaming, recording and NWB conversion for an 8-channel PiEEG-8 EEG on a Raspberry Pi. | PiEEG-8 | MIT | 5 | 2026-11 |
| [Sleep-Apnea-Guardian](https://github.com/dreambigzhang/Sleep-Apnea-Guardian) (quiet) | Hackathon app that monitors sleep apnea from EEG streamed through BrainFlow, with a sleep quality report. | eeg | unknown | 5 | 2023-05 |
| [sleep-waffle](https://github.com/chadjoan/sleep-waffle) (quiet) | C reimplementation of the Zeo Raw Data Library under the Boost licence. | Zeo | BSL-1.0 | 5 | 2012-01 |
| [DIY 8-channel EEG](https://github.com/RauLLorenzon/DIY_EEG) | Personal eight-channel ADS1299 EEG board with bipolar supply. | DIY_EEG | unknown | 4 | 2026-05 |
| [Muse OSC to LSL](https://github.com/StefanieStoppel/Muse-OSC-to-LSL) (quiet) | Forwards Muse EEG OSC messages into an LSL outlet. | Muse 2 | unknown | 4 | 2015-04 |
| [muse-jsx](https://github.com/fuji3to4/muse-jsx) | Reconstructed muse-js supporting Muse 2, S and Athena. | Muse 2, Muse S, Muse S Athena | MIT | 4 | 2026-12 |
| [muse.js (Athena)](https://github.com/Polobase/muse.js) | TypeScript Muse library with Muse S Athena support. | Muse 2, Muse S, Muse S Athena | MIT | 4 | 2026-09 |
| [neurofeedback-muse](https://github.com/matpb/neurofeedback-muse) | Raw-EEG viewer and neurofeedback toolkit for Muse 2 on Linux over native Bluetooth. | Muse 2 | MIT | 4 | 2026-06 |
| [cordova-plugin-muse](https://github.com/AmbrosIA-Institute/cordova-plugin-muse) (quiet) | Cordova plugin for Muse headsets in hybrid mobile apps. | Muse 2016 | LGPL-3.0 | 3 | 2019-02 |
| [eeg-collect](https://github.com/OS-EEG-COLLECT/eeg-collect) | Application for simplified EEG data collection. | eeg | AGPL-3.0 | 3 | 2026-11 |
| [emotiv-rs](https://github.com/eugenehp/emotiv-rs) | Async Rust client, CLI and TUI for Emotiv headsets via the Cortex API. | Emotiv Insight, Emotiv EPOC X | MIT | 3 | 2026-10 |
| [Lucid Scribe BrainFlow plugin](https://github.com/lucidcode/LucidScribe-BrainFlow) (quiet) | Lucid Scribe plugin for any BrainFlow-supported EEG device. | sleep, eeg | unknown | 3 | 2024-10 |
| [NeuEEG](https://github.com/NeuPivot/NeuEEG) | Open BCI hardware stack from NeuPivot built on an STM32F103. | NeuEEG | unknown | 3 | 2026-09 |
| [neuroscope](https://github.com/dopalici/neuroscope) | Real-time Muse 2 EEG pipeline with spectral analysis, PPG and IMU context, and a React view. | Muse 2 | unknown | 3 | 2026-11 |
| [openbci (Rust)](https://github.com/nataliyakosmyna/openbci) | Native Rust driver for OpenBCI Cyton, Cyton+Daisy, Ganglion and Galea boards. | OpenBCI Cyton, OpenBCI Ganglion, OpenBCI Galea | unknown | 3 | 2026-03 |
| [BrainBit neurosdk2](https://github.com/BrainbitLLC/neurosdk2-cpp) | Vendor SDK for BrainBit, BrainBit Black and Callibri sensors. | BrainBit, BrainBit Black, Callibri | unknown | 2 | 2025-04 |
| [Lucid Scribe ZMax plugin](https://github.com/lucidcode/LucidScribe-Hypnodyne-ZMax) (quiet) | Lucid Scribe plugin that watches ZMax EEG for REM eye movements and plays cues. | Hypnodyne ZMax | unknown | 2 | 2023-09 |
| [madEEG](https://github.com/timkoval/madEEG) (quiet) | Revival of the OpenEEG design using currently available SMD parts. | madEEG | MIT | 2 | 2020-08 |
| [MuFuse](https://github.com/iLevyTate/MuFuse) | Local-first stack for Muse S Athena that streams EEG, fNIRS, heart rate and motion and journals state shifts. | Muse S Athena | MIT | 2 | 2026-12 |
| [Muse sleep dashboard](https://github.com/southsko/muse-sleep-dashboard) | Raspberry Pi pipeline that records Muse S Athena overnight and stages sleep into a self-hosted dashboard. | Muse S Athena | unknown | 2 | 2026-11 |
| [neurofeed](https://github.com/windwerfer/neurofeed) | EEG monitor and feedback program for Muse 2, S and Athena, with experimental Crown support, on desktop and Android. | Muse 2, Muse S, Muse S Athena, Neurosity Crown | Apache-2.0 | 2 | 2026-12 |
| [neurosity-wifi-setup](https://github.com/ProbablePrime/neurosity-wifi-setup) | Sets up a Crown's Wi-Fi without the outdated Android app. | Neurosity Crown | GPL-3.0 | 2 | 2026-01 |
| [openlucid](https://github.com/emolionl/openlucid) | Muse headband, Flutter app and local server that play sound cues during REM sleep. | Muse S | MIT | 2 | 2026-12 |
| [BA_EEG_Driver](https://github.com/jansaklak/BA_EEG_Driver) | macOS driver with web panel for BrainAccess HALO and MINI EEG. | BrainAccess HALO, BrainAccess MINI | unknown | 1 | 2026-11 |
| [BlueMuse for macOS](https://github.com/wah644/BlueMuse-macOS) | macOS app that streams Muse headsets to Lab Streaming Layer. | Muse 2, Muse S | GPL-3.0 | 1 | 2026-11 |
| [crown-focus-logger](https://github.com/samanthalin130/crown-focus-logger) | Records a Crown session to a CSV you keep and reads it back in the browser. | Neurosity Crown | MIT | 1 | 2026-09 |
| [EEG32](https://github.com/Iwetter/EEG32) | 32-channel EEG acquisition board in KiCad with four ADS1299s and an nRF52832. | EEG32 | unknown | 1 | 2026-10 |
| [In-ear EEG vs PSG](https://github.com/GianpaoloPalo13/In_ear_EEG_vs_PSG) (quiet) | Code for a study comparing in-ear EEG sleep staging with polysomnography. | IDUN Guardian | unknown | 1 | 2024-06 |
| [mielophone](https://github.com/blandger/mielophone) | Unofficial BrainBit BLE data-gathering project. | BrainBit | GPL-3.0 | 1 | 2026-08 |
| [Muse S Athena protocol](https://github.com/mind-vault-lab/muse-athena-protocol) | Written specification of the Muse S Athena BLE protocol: GATT characteristics and EEG packet unpacking. | Muse S Athena | MIT | 1 | 2026-09 |
| [muse2-neurofeedback](https://github.com/ontionos/muse2-neurofeedback) | Browser console for the Muse 2: live view, EDF+ recording, replay and alpha neurofeedback. | Muse 2 | AGPL-3.0 | 1 | 2026-10 |
| [Neurosity Crown LSL to EDF](https://github.com/programmatix/Neurosity-Crown-LSL) (quiet) | Saves a Neurosity Crown LSL stream to EDF files. | Neurosity Crown | unknown | 1 | 2024-07 |
| [NeuroSync](https://github.com/DrDraesel/neurosync) | Local-only live EEG viewer for BrainBit headsets. | BrainBit | unknown | 1 | 2026-12 |
| [openfrenz](https://github.com/ljchang/openfrenz) | Unofficial Rust BLE client for the FRENZ brainband with lossless recording and time-aligned export. | FRENZ Brainband | MIT | 1 | 2026-12 |
| [somnio](https://github.com/alitsaberi/somnio) | Python library and CLI for sleep and physiological data workflows, including EDF I/O. | sleep, eeg | MIT | 1 | 2026-11 |
| [squid-16](https://github.com/inspizzz/squid-16) | 16-channel dry-electrode EEG sensor on one 40 mm board with spring pins and BLE. | squid-16 | CERN-OHL-P-2.0 | 1 | 2026-11 |
| [BrainBit LSL viewer](https://github.com/waowave/BRAINBIT-Black-Viewer-LSL) | Streams a BrainBit Black into Lab Streaming Layer. | BrainBit Black | unknown | 0 | 2026-03 |
| [eeg-idun-sleep](https://github.com/Maniacravi/eeg-idun-sleep) | Sleep analysis of IDUN Guardian in-ear EEG. | IDUN Guardian | GPL-3.0 | 0 | 2025-12 |
| [frontal EEG sleep benchmark](https://github.com/Maximon2004/frontal-eeg-sleep-benchmark) | Leak-free sleep-staging benchmark for two-channel frontal headband EEG (BOAS) against Sleep-EDF. | sleep, eeg | unknown | 0 | 2026-12 |
| [FSR (Mendi recorder)](https://github.com/ja-pa/FSR) | Windows fNIRS session recorder for the Mendi V4 headband. | Mendi | unknown | 0 | 2026-12 |
| [idun-rs](https://github.com/eugenehp/idun-rs) | Async Rust client, CLI and TUI for IDUN Guardian EEG earbuds over BLE. | IDUN Guardian | MIT | 0 | 2026-10 |
| [muse-2014-lsl](https://github.com/mtpiercey/muse-2014-lsl) | LSL integration for the first-generation Muse (MU-01). | Muse 2014 | MIT | 0 | 2026-04 |
| [muse-web](https://github.com/braindynamicslab/muse-web) | Web Bluetooth Muse EEG lab built for teaching, with no data leaving the browser. | Muse 2, Muse S | unknown | 0 | 2026-11 |
| [Synchronise Dreem headband](https://github.com/KiranKGR/Synchronise_DreemHeadband) | Code and docs for aligning Dreem headband recordings with polysomnography. | Dreem | GPL-3.0 | 0 | 2025-08 |
| [Traumschreiber](https://github.com/sd20-org/traumschreiber) | Open, non-profit forehead EEG/EOG/EMG device for overnight sleep and dream recording. | Traumschreiber | unknown | 0 | 2026-11 |
| [Traumschreiber minimal app](https://github.com/sd20-org/Traumschreiber_Flutter_Minimal-App) | Small Flutter app that streams, records and sleep-stages EEG from the Traumschreiber headband. | Traumschreiber | MIT | 0 | 2026-11 |
| [4-channel EEG for VR](https://doi.org/10.1016/j.ohx.2024.e00507) | Low-cost wireless four-channel EEG used in virtual reality. | 4-channel EEG | unknown |  |  |
| [DreamMachine mobile EEG](https://doi.org/10.1016/j.ohx.2025.e00689) | Paper on software and performance of the DreamMachine mobile EEG. | DreamMachine | unknown |  |  |
| [Ear-EEG from a neck speaker](https://doi.org/10.5334/joh.25) | Ear-EEG system built by hacking a commercial neck speaker and EEG amplifier. | ear-EEG | unknown |  |  |
| [Emotiv Cortex API](https://emotiv.gitbook.io/cortex-api) | Documentation for Emotiv's JSON/WebSocket Cortex API to its headsets; raw EEG needs a premium developer licence on EPOC devices. | Emotiv Insight, Emotiv EPOC X, Emotiv EPOC Flex, Emotiv MN8 | proprietary, registration |  |  |
| [frenztoolkit](https://pypi.org/project/frenztoolkit) | Earable's Python toolkit for streaming and processing FRENZ brainband signals. | FRENZ Brainband | unknown |  |  |
| [Mobile SSVEP EEG (HardwareX)](https://doi.org/10.17605/OSF.IO/UN5YA) | Low-cost mobile EEG hardware for SSVEP experiments. | SSVEP EEG | unknown |  |  |
| [Muse SDK](https://choosemuse.com/pages/developers) | Interaxon's SDK for iOS, Android, Windows and macOS that handles the Muse Bluetooth link and .muse files. | Muse 2, Muse S, Muse S Athena | proprietary, registration |  |  |
| [OPM-Array-Opt](https://zenodo.org/doi/10.5281/zenodo.18091627) | Single-file optimiser for wearable MEG sensor-array layouts built from optically pumped magnetometers. |  | MIT |  |  |

## CPAP

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [airbreak](https://github.com/osresearch/airbreak) (quiet) | Firmware patching for ResMed AirSense 10 that unlocks hidden modes, with notes on the machine's internals. | ResMed AirSense 10 | MIT | 338 | 2020-05 |
| [resmed_myair_sensors](https://github.com/prestomation/resmed_myair_sensors) | Home Assistant integration that pulls daily CPAP summaries from ResMed's myAir cloud through its undocumented API. | ResMed AirSense 10, ResMed AirSense 11 | MIT | 211 | 2026-12 |
| [hms-cpap](https://github.com/hms-homelab/hms-cpap) | Fully local CPAP viewer reading ResMed, DreamStation 2, Lowenstein, Sefam and BMC Luna over Wi-Fi SD, Bluetooth or card folder. | ResMed AirSense 10, ResMed AirSense 11, Philips DreamStation 2, Lowenstein Prisma, Sefam, BMC Luna | MIT | 112 | 2026-12 |
| [SomnoTrace](https://github.com/ilyakruchinin/SomnoTrace) | Firmware for a small bedside ESP32 that pulls ResMed Series 11 data over Bluetooth (Series 10 via Wi-Fi SD) and O2Ring oximetry into EDF files. | ResMed AirSense 11, ResMed AirCurve 11, ResMed AirSense 10, Wellue O2Ring | GPL-3.0 | 75 | 2026-12 |
| [ESP32 CPAP Data Uploader](https://github.com/amanuense/CPAP_data_uploader) | ESP32 Wi-Fi SD-card firmware that uploads ResMed Series 9/10/11 data to a network share or SleepHQ minutes after therapy. | ResMed S9, ResMed AirSense 10, ResMed AirSense 11 | unknown | 62 | 2026-04 |
| [CPAP-AutoSync](https://github.com/ilyakruchinin/CPAP-AutoSync) | ESP32 firmware for a Wi-Fi SD card that uploads ResMed therapy files to a network share or SleepHQ after each night. | ResMed S9, ResMed AirSense 10, ResMed AirSense 11 | unknown | 58 | 2026-10 |
| [AirwayLab](https://github.com/airwaylab-app/airwaylab) | Browser app that reads the raw ResMed flow waveform and scores flow limitation (Glasgow Index, NED, WAT) plus oximetry. | ResMed AirSense 10, ResMed AirSense 11, ResMed AirCurve 10, ResMed CPAP | unknown | 49 | 2026-08 |
| [docker-oscar](https://github.com/rogerrum/docker-oscar) | Runs OSCAR in a container with a browser desktop, so CPAP data can be reviewed from a home server. | respiration, sleep | GPL-3.0 | 49 | 2026-06 |
| [CPAP data from EZShare SD](https://github.com/JCOvergaar/CPAP-data-from-EZShare-SD) | Script that copies CPAP data off an ez Share Wi-Fi SD card so the card never leaves the machine. | ResMed AirSense 10, ResMed AirSense 11 | MIT | 39 | 2025-05 |
| [Raspberry Pi ez Share to SleepHQ](https://github.com/murraydavis/SleepApnea_WifiUploads_SleepHQ) (quiet) | How-to for a Raspberry Pi box that captures ResMed data from an ez Share card and uploads it to OSCAR or SleepHQ. | ResMed AirSense 10, ResMed AirSense 11 | unknown | 36 | 2024-01 |
| [SleepLab](https://github.com/joshuamyers-dev/sleeplab) | Local-first web dashboard that imports, stores and analyses ResMed CPAP sessions. | ResMed AirSense 10, ResMed AirSense 11 | GPL-3.0 | 31 | 2026-12 |
| [AirBridge](https://github.com/m-kozlowski/airbridge) | ESP32 bridge wired into a ResMed AirSense 10 for live waveforms, settings, EDF recording and Bluetooth oximeter input. | ResMed AirSense 10, ResMed AirCurve 10 | GPL-3.0 | 30 | 2026-12 |
| [AirCANnect](https://github.com/m-kozlowski/aircannect) | ESP32 bridge for ResMed AirSense 11, AirCurve 11 and AirMini with live pressure, flow and leak charts and settings access. | ResMed AirSense 11, ResMed AirCurve 11, ResMed AirMini | AGPL-3.0 | 23 | 2026-12 |
| [resmed-scraper](https://github.com/handyman5/resmed-scraper) (quiet) | Scrapes nightly CPAP scores from the ResMed myAir website. | ResMed AirSense 10 | BSD-2-Clause | 23 | 2023-05 |
| [ezshare_cpap](https://github.com/iitggithub/ezshare_cpap) | Linux and macOS script that pulls AirSense 10/11 data from an ez Share card for OSCAR or SleepHQ. | ResMed AirSense 10, ResMed AirSense 11 | MIT | 21 | 2025-05 |
| [SleepyHead](https://github.com/jedimark/sleepyhead) (quiet) | The original open CPAP data viewer that OSCAR was forked from; useful for its early ResMed and PRS1 format notes. | ResMed S9, Philips System One | GPL-3.0 | 21 | 2014-04 |
| [cpap-lib](https://github.com/EEGKit/cpap-lib) (quiet) | C#/.NET library that reads CPAP SD-card data and extracts sessions, events and waveforms. | ResMed AirSense 10, ResMed AirCurve 10 | MIT | 19 | 2024-07 |
| [edf-importer](https://github.com/tedpearson/edf-importer) | Loads CPAP EDF files into InfluxDB or VictoriaMetrics for Grafana dashboards. | ResMed AirSense 10, ResMed AirSense 11 | MIT | 16 | 2026-09 |
| [GlasgowIndex](https://github.com/DaveSkvn/GlasgowIndex) | Scores breath-by-breath flow limitation (the Glasgow Index) from ResMed S10 SD-card flow data. | ResMed AirSense 10 | GPL-3.0 | 16 | 2025-02 |
| [SLEEPHQ-CPAP-UPLOADER](https://github.com/Jacmich/SLEEPHQ-CPAP-UPLOADER) | Automated uploader that pulls files from a FlashAir card in an AirSense 11 and sends them to SleepHQ. | ResMed AirSense 11 | MIT | 16 | 2025-06 |
| [Multi-Night Glasgow Index Analyzer](https://github.com/VibeCoder75321/Multi-Night-Glasgow-Index-Analyzer) | Tracks Glasgow Index flow-limitation trends across many nights of ResMed data. | ResMed AirSense 10, ResMed AirSense 11 | GPL-3.0 | 15 | 2026-12 |
| [BreatheLens](https://github.com/luodaoyi/BreatheLens) | Local analyser that turns a ResMed SD-card folder into daily tables, trend charts and leak review sheets. | ResMed AirSense 10, ResMed AirSense 11 | MIT | 13 | 2026-05 |
| [ezfetch](https://github.com/dwbrott/ezfetch) (quiet) | PowerShell script that fetches ResMed data from an ez Share Wi-Fi SD card on Windows. | ResMed AirSense 10, ResMed AirSense 11 | MIT | 11 | 2024-06 |
| [PAPLens](https://github.com/GChavez0210/PAPLens) | Offline desktop analytics for PAP SD-card data across several machine models. | respiration, sleep | GPL-3.0 | 10 | 2026-12 |
| [CPAP-Exporter](https://github.com/CascadePass/CPAP-Exporter) | Exports CPAP and BiLevel SD-card data to CSV. | ResMed AirSense 10 | MIT | 9 | 2025-08 |
| [airmini-sync](https://github.com/adityachandak287/airmini-sync) | Extracts CPAP therapy data from a ResMed AirMini. | ResMed AirMini | unknown | 8 | 2026-06 |
| [djmed](https://github.com/Centurix/djmed) | Reads files from Yuwell/DJMed CPAP and APAP machines and charts them. | Yuwell | unknown | 8 | 2026-05 |
| [CPAPShare](https://github.com/pcboy/CPAPShare) | Single-board-computer station next to the CPAP that moves SD-card data without swapping cards. | respiration | Unlicense | 7 | 2025-09 |
| [ezShareCPAP](https://github.com/adrianRfeeger/ezShareCPAP) | Desktop program that syncs an ez Share Wi-Fi SD card used in a CPAP. | ResMed AirSense 10, ResMed AirSense 11 | unknown | 7 | 2026-10 |
| [prisma-smart-utils](https://github.com/axt/prisma-smart-utils) (quiet) | Proof-of-concept code that parses Lowenstein Prisma Smart sleep data files. | Lowenstein Prisma | MIT | 7 | 2022-10 |
| [resmed-influx](https://github.com/vdbg/resmed-influx) (quiet) | Imports myAir CPAP data into InfluxDB. | ResMed AirSense 10, ResMed AirSense 11 | MIT | 7 | 2024-10 |
| [cpap-sleephq-uploader](https://github.com/jmasarweh/cpap-sleephq-uploader) | Uploads CPAP SD-card data to SleepHQ through its API. | respiration | MIT | 6 | 2025-05 |
| [cpap-viewer](https://github.com/xpaulso/cpap-viewer) | Electron app that decodes and displays ResMed CPAP data. | ResMed AirSense 10 | unknown | 6 | 2026-01 |
| [myair-py](https://github.com/silverman63/myair-py) | Python client for ResMed's myAir API. | ResMed AirSense 10, ResMed AirSense 11 | MIT | 6 | 2025-08 |
| [AirMiniKit](https://github.com/psychoticbeef/AirMiniKit) | Swift package that connects an iPhone to a ResMed AirMini, syncs therapy data and charts sessions. | ResMed AirMini | BSD-2-Clause | 5 | 2026-07 |
| [apnea](https://github.com/jlaumonier/apnea) (quiet) | Python notebooks and code for analysing CPAP and other apnea data. | respiration | MIT | 5 | 2024-07 |
| [BmcCpapData](https://github.com/riaancillie/BmcCpapData) | Write-up and decoder notes for the BMC G3 A20 (Luna G3) SD-card format. | BMC G3, BMC Luna | unknown | 5 | 2025-03 |
| [libairmini](https://github.com/psychoticbeef/libairmini) | Reverse-engineered C library for the ResMed AirMini: pairing, settings, 25 Hz flow and pressure waveforms, events and history. | ResMed AirMini | BSD-2-Clause | 5 | 2026-07 |
| [Lowenstein Prisma Viewer](https://github.com/semyonf/Lowenstein-Prisma-Viewer) | Viewer for Lowenstein Prisma CPAP SD-card data. | Lowenstein Prisma | GPL-3.0 | 5 | 2026-02 |
| [emay2medview](https://github.com/ElectricalPaul/emay2medview) | Converts EMAY SleepO2 oximeter CSV into ChoiceMMed .DAT for OSCAR. | EMAY SleepO2 | BSD-3-Clause | 4 | 2026-08 |
| [LowensteinLiberator](https://github.com/MrRobLowenstein/LowensteinLiberator) | Scripts that switch a Lowenstein prismaLINE device into its service mode during updates to unlock other therapy modes. | Lowenstein Prisma | unknown | 4 | 2026-10 |
| [ResMed S10 reverse engineering](https://github.com/AlexVianna123/resmed-s10-reverse-engineering) | Hardware reverse-engineering notes for the AirSense 10: SWD firmware dump, EEPROM reading and run-hour decoding. | ResMed AirSense 10 | unknown | 4 | 2026-09 |
| [Resvent iBreeze Data Puller](https://github.com/Ryush806/Resvent_iBreeze_Data_Puller) (quiet) | Pulls and parses therapy data from a Resvent iBreeze before OSCAR supported it. | Resvent iBreeze | GPL-3.0 | 4 | 2022-12 |
| [hass-resmed-airsense](https://github.com/maroliar/hass-resmed-airsense) | Home Assistant integration that reads a ResMed AirSense 11 over local Bluetooth, no cloud or myAir account. | ResMed AirSense 11 | MIT | 3 | 2026-10 |
| [OSCAR for iPadOS](https://github.com/JYinLaw/OSCAR-iPadOS) | Experimental iPadOS port of OSCAR for reading CPAP SD-card data on a tablet. | respiration, sleep | GPL-3.0 | 3 | 2026-11 |
| [papsee](https://github.com/mr-blithe/papsee) | Self-hostable online suite for tracking PAP therapy data. | CPAP | AGPL-3.0 | 3 | 2026-08 |
| [hms-cpap-arduino](https://github.com/hms-homelab/hms-cpap-arduino) | ESP8285 firmware for a Wi-Fi SD card that serves ResMed therapy files over Wi-Fi and MQTT. | ResMed AirSense 10, ResMed AirSense 11 | MIT | 2 | 2026-05 |
| [Lowenstein SleepHQ Integration](https://github.com/venno-sudo/Lowenstein-SleepHQ-Integration) | Uploads Lowenstein SD-card data to SleepHQ. | Lowenstein Prisma | unknown | 2 | 2025-06 |
| [SleepHQTools](https://github.com/DeniseSkidmore/SleepHQTools) | Converts outside sleep and oximetry data into SleepHQ-importable files. | spo2, respiration | GPL-3.0 | 2 | 2025-07 |
| [SNORE](https://github.com/wpfleger96/SNORE) | Parses ResMed binary data and rescores respiratory events against AASM rules, with CLI, REST API and web UI. | ResMed AirSense 10, ResMed AirSense 11 | MIT | 2 | 2026-12 |
| [SomnoBridge](https://github.com/ilyakruchinin/somnobridge) | Companion to SomnoTrace that bridges ResMed Series 10 data from an ez Share Wi-Fi SD card. | ResMed AirSense 10 | GPL-3.0 | 2 | 2026-11 |
| [airbreak-station](https://github.com/luckyabsoluter/airbreak-station) | ResMed AirSense/AirCurve emulator and firmware patching support. | ResMed AirSense 10, ResMed AirCurve 10 | GPL-3.0 | 1 | 2026-06 |
| [AnxietyWatch2](https://github.com/chenders/AnxietyWatch2) | Rust local-first collector for Bluetooth health sensors and CPAP data, including an AirSense 11 integration. | ResMed AirSense 11 | MIT | 1 | 2026-12 |
| [cpap-analyzer-skill](https://github.com/Maklu/cpap-analyzer-skill) | Parses Philips P-series SD-card binary data into SQLite and HTML trend reports. | Philips DreamStation, Philips System One | MIT | 1 | 2026-02 |
| [garmin_to_oscar](https://github.com/mrbluematrix/garmin_to_oscar) | Turns a Garmin watch's overnight SpO2, pulse, movement and sleep stages into files OSCAR imports. | Garmin | unknown | 1 | 2026-11 |
| [hms-cpapdash-parser](https://github.com/hms-homelab/hms-cpapdash-parser) | Shared C++ parser for ResMed and Lowenstein therapy data producing OSCAR-compatible metrics. | ResMed AirSense 10, ResMed AirSense 11, Lowenstein Prisma | MIT | 1 | 2026-12 |
| [innnobics SAHS adapters](https://github.com/imec-int/innnobics-sahs-adapters) (quiet) | REST API that extracts therapy data from ResMed AirView PDF reports. | respiration | Apache-2.0 | 1 | 2022-11 |
| [oscar-etl](https://github.com/ecwilsonaz/oscar-etl) | Pulls clean CSV tables out of an OSCAR profile so CPAP nights can be analysed in other tools. | respiration, sleep | MIT | 1 | 2026-03 |
| [PAPvault](https://github.com/ozankiratli/PAPvault) | Private viewer for PAP data. | respiration | GPL-3.0 | 1 | 2026-10 |
| [SleepHQ Uploader for Prisma 20A](https://github.com/Dolivent/SleepHQ_Uploader) | Raspberry Pi uploader that sends Lowenstein Prisma 20A data to SleepHQ when plugged in. | Lowenstein Prisma | unknown | 1 | 2026-01 |
| [sleephq-client](https://github.com/frohoff/sleephq-client) | Python client for the SleepHQ OpenAPI. | respiration | unknown | 1 | 2026-01 |
| [SleepStyle SleepHQ uploader](https://github.com/Jessili8/SleepHQ_AutoUploader_ForSleepStyle) (quiet) | Windows console program that uploads Fisher & Paykel SleepStyle data to SleepHQ. | Fisher & Paykel SleepStyle | unknown | 1 | 2024-08 |
| [bmc-e6-ha](https://github.com/HerbertGao/bmc-e6-ha) | Home Assistant integration that syncs BMC E5/E6 history over local Bluetooth through an ESPHome proxy. | BMC E5, BMC E6 | MIT | 0 | 2026-12 |
| [contecRS01_2_oscar](https://github.com/mrbluematrix/contecRS01_2_oscar) | Converts Contec RS01 recordings into Viatom format for OSCAR. | Contec RS01 | unknown | 0 | 2026-11 |
| [cpap-link](https://github.com/l4b-d/cpap-link) | Android take on OSCAR that reads CPAP data and writes it to Google Health Connect. | respiration, sleep | MIT | 0 | 2026-04 |
| [cpap-relay](https://github.com/kloptops/cpap-relay) | Bedside Bluetooth relay that records each CPAP night locally and forwards it to hms-cpap. | respiration | MIT | 0 | 2026-12 |
| [CpapDash for Home Assistant](https://github.com/hms-homelab/cpapdash-homeassistant) | Home Assistant integration that exposes hms-cpap nights and live night data as entities. | respiration, sleep | MIT | 0 | 2026-12 |
| [cpapdash-ds2-ble](https://github.com/hms-homelab/cpapdash-ds2-ble) | Documents and implements the Philips DreamStation 2 Bluetooth LE protocol: frames, commands and record walk. | Philips DreamStation 2 | MIT | 0 | 2026-11 |
| [docker-oscar (Compose and Helm)](https://github.com/frisbeecz/docker-oscar) | Packages OSCAR for Docker Compose and Kubernetes with a browser desktop and web uploads of SD-card data. | respiration, sleep | Apache-2.0 | 0 | 2026-11 |
| [dreamstation](https://github.com/mattjoyce/dreamstation) | Reads sessions, settings, events and nightly statistics from a Philips DreamStation SD card without vendor software. | Philips DreamStation | Apache-2.0 | 0 | 2026-10 |
| [ds-viewer](https://github.com/markomarkovic/ds-viewer) | In-browser viewer for DreamSleep .ds1 CPAP logs. | respiration | MIT | 0 | 2026-12 |
| [fitbit2oscar](https://github.com/ashrobertsdragon/fitbit2oscar) (archived) | Converts Fitbit sleep and health exports into a format OSCAR can import. | Fitbit | unknown | 0 | 2025-03 |
| [FlashAir to SleepHQ](https://github.com/ApeWare/FlashAir-to-SleepHQ) | Syncs CPAP data from a FlashAir card, zips it and uploads it to SleepHQ when a night is present. | respiration | MIT | 0 | 2025-08 |
| [nocta-card-readers](https://github.com/jmchiang1/nocta-card-readers) | Reads DreamStation 2, Luna, Prisma, SleepStyle and iBreeze SD cards in the browser, adapted from OSCAR's loaders. | Philips DreamStation 2, BMC Luna, Lowenstein Prisma, Fisher & Paykel SleepStyle, Resvent iBreeze | GPL-3.0 | 0 | 2026-10 |
| [OpenCPAP](https://github.com/cdelcollado/OpenCPAP) | Local-first web viewer for CPAP data, starting with the Philips DreamStation 2. | Philips DreamStation 2 | GPL-3.0 | 0 | 2026-10 |
| [oscar-cli](https://github.com/sg3510/oscar-cli) | Command-line interface over OSCAR CPAP data designed to be driven by an AI agent. | respiration, sleep | unknown | 0 | 2026-05 |
| [oscar-cpap-android](https://github.com/raulramirezc/oscar-cpap-android) | Native Android CPAP analyser with its own EDF/EDF+ engine for ResMed SD-card files. | ResMed AirSense 10, ResMed AirSense 11 | GPL-3.0 | 0 | 2026-12 |
| [oscar-export](https://github.com/dwin/oscar-export) | Command-line tool that extracts CPAP sessions from OSCAR's data folder for analysis elsewhere. | respiration, sleep | GPL-3.0 | 0 | 2026-03 |
| [oscar-js](https://github.com/ZacSadan/oscar-js) | Builds a full therapy report from a Lowenstein Prisma SD card entirely in the browser. | Lowenstein Prisma | unknown | 0 | 2026-11 |
| [PRS1_CPAP](https://github.com/8xespace/PRS1_CPAP) | iOS app for Philips DreamStation Auto CPAP data. | Philips DreamStation | AGPL-3.0 | 0 | 2026-02 |
| [React Health for Home Assistant](https://github.com/gigabytegrove/react-health-ha) | Read-only Home Assistant integration for React Health CPAP and BiPAP therapy summaries from the vendor cloud. | React Health | unknown | 0 | 2026-12 |
| [SleepHQ EZshare Uploader](https://github.com/stckz/SleepHQ-EZshare-Uploader) | Automatic uploader from an ez Share Wi-Fi SD card to SleepHQ. | ResMed AirSense 10, ResMed AirSense 11 | MIT | 0 | 2025-05 |
| [SleepLens](https://github.com/goodtreefaith/sleeplens) | Local-first macOS app that explains Aeonmed AS100 CPAP data in plain language. | Aeonmed AS100 | MIT | 0 | 2026-11 |
| [Wellue to OSCAR](https://github.com/crotalustigris/Wellue-to-OSCAR-Converter) | Converts Wellue oximeter CSV files into OSCAR's import format. | Wellue O2Ring | GPL-3.0 | 0 | 2025-11 |
| [OSCAR](https://gitlab.com/CrimsonNape/OSCAR-SQL) | Desktop app that reads CPAP, BiPAP and oximeter SD-card data from about twenty machine families and charts flow, pressure, leak and events. | ResMed AirSense 10, ResMed AirSense 11, ResMed AirCurve 10, ResMed AirCurve 11, ResMed S9, Philips DreamStation and 14 more | GPL-3.0 |  |  |

## Smart glasses

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [OpenGlass](https://github.com/BasedHardware/OpenGlass) | Turns ordinary glasses into AI smart glasses with a clip-on camera board and app. | OpenGlass, Seeed XIAO ESP32S3 Sense | MIT | 4.3k | 2025-09 |
| [MentraOS](https://github.com/Mentra-Community/MentraOS) | Open smart-glasses operating system and app platform running on several brands of glasses. | Mentra Live, Even Realities G1, Vuzix Z100, Vuzix | Apache-2.0 | 2.5k | 2026-12 |
| [Open Source Smart Glasses](https://github.com/Mentra-Community/OpenSourceSmartGlasses) (quiet) | Open hardware design for all-day-wearable smart glasses. | OSSG | MIT | 1.3k | 2024-11 |
| [QuietFrame](https://github.com/DresdenGman/QuietFrame) | ESP32 AI navigation glasses for blind and low-vision users, buildable for under $35. | QuietFrame | MIT | 811 | 2026-12 |
| [Meta Wearables Device Access Toolkit (iOS)](https://github.com/meta/meta-wearables-dat-ios) | Meta's SDK for iOS apps to use Ray-Ban and Oakley Meta glasses' camera and audio. | Ray-Ban Meta, Oakley Meta | proprietary | 608 | 2026-12 |
| [Frame codebase](https://github.com/brilliantlabsAR/frame-codebase) | Complete firmware, FPGA and tooling for Brilliant Labs Frame glasses. | Brilliant Labs Frame | ISC | 534 | 2025-10 |
| [Linux AI glasses platform](https://github.com/Iam5tillLearning/OpenSource-Ai-Glasses) | Standalone embedded-Linux AI glasses platform with a C/C++ SDK. | AI glasses | Apache-2.0 | 485 | 2026-11 |
| [EvenDemoApp](https://github.com/even-realities/EvenDemoApp) | Even Realities' official demo app showing the G1 glasses' Bluetooth protocol. | Even Realities G1 | BSD-2-Clause | 475 | 2026-06 |
| [Meta Wearables Device Access Toolkit (Android)](https://github.com/meta/meta-wearables-dat-android) | Meta's Android SDK for camera and audio access on Ray-Ban and Oakley Meta glasses. | Ray-Ban Meta, Oakley Meta | proprietary | 418 | 2026-12 |
| [Meta wearables webapp toolkit](https://github.com/meta/meta-wearables-webapp) | Meta's toolkit for building web apps on Ray-Ban Display glasses. | Meta Ray-Ban Display | unknown | 251 | 2026-11 |
| [OpenVision](https://github.com/rayl15/OpenVision) | Open iOS app that connects Ray-Ban Meta glasses to on-device or cloud AI. | Ray-Ban Meta, Meta Ray-Ban | MIT | 249 | 2026-12 |
| [Monocle MicroPython](https://github.com/brilliantlabsAR/monocle-micropython) (quiet) | MicroPython firmware for the Brilliant Labs Monocle. | Brilliant Labs Monocle | ISC | 235 | 2024-04 |
| [SmartGlassesManager](https://github.com/Mentra-Community/SmartGlassesManager) | Framework for writing one app that runs on many brands of smart glasses. | audio | MIT | 217 | 2025-02 |
| [even-g2-protocol](https://github.com/i-soxi/even-g2-protocol) | Reverse-engineered BLE protocol notes for Even Realities G2 glasses. | Even Realities G2 | unknown | 203 | 2026-01 |
| [Wearable Intelligence System](https://github.com/emexlabs/WearableIntelligenceSystem) (quiet) | Research framework for smart-glasses apps with voice commands and on-device intelligence. | audio | MIT | 178 | 2023-08 |
| [OpenGlasses](https://github.com/straff2002/OpenGlasses) | iPhone assistant that works with AirPods, Apple Watch and Meta Ray-Ban glasses. | Meta Ray-Ban, AirPods | unknown | 148 | 2026-12 |
| [Brilliant SDK](https://github.com/brilliantlabsAR/brilliant_sdk) | Brilliant Labs' SDKs for Frame and Halo in one monorepo. | Brilliant Labs Frame, Brilliant Labs Halo | BSD-3-Clause | 138 | 2026-12 |
| [Noa app](https://github.com/brilliantlabsAR/noa-flutter) | Open Flutter app for iOS and Android that pairs with Frame glasses. | Brilliant Labs Frame | unknown | 87 | 2025-05 |
| [even_glasses](https://github.com/emingenc/even_glasses) (quiet) | Python package for BLE control of Even Realities G1 glasses. | Even Realities G1 | GPL-3.0 | 79 | 2024-11 |
| [Halo firmware](https://github.com/brilliantlabsAR/halo-firmware) | Zephyr firmware with a Lua runtime for Brilliant Labs Halo AI glasses. | Brilliant Labs Halo | unknown | 72 | 2026-12 |
| [Brilliant Labs docs](https://github.com/brilliantlabsAR/docs) | Source of the technical documentation for all Brilliant Labs devices. | Brilliant Labs Frame, Brilliant Labs Monocle, Brilliant Labs Halo | unknown | 70 | 2026-12 |
| [g2flash](https://github.com/jimrandomh/g2flash) | Script that applies custom firmware to Even Realities G2 glasses. | Even Realities G2 | GPL-3.0 | 59 | 2026-11 |
| [Even Hub templates](https://github.com/even-realities/evenhub-templates) | Official starter templates for Even Realities G2 apps. | Even Realities G2 | MIT | 58 | 2026-08 |
| [xg-glass-sdk](https://github.com/hkust-spark/xg-glass-sdk) | One API for camera, mic, display and audio across Rokid, Meta, Frame, RayNeo, Even G1, INMO and Omi glasses. | Rokid, Ray-Ban Meta, Brilliant Labs Frame, Even Realities G1, Meta Ray-Ban | Apache-2.0 | 58 | 2026-11 |
| [OpenSQZ Glass](https://github.com/OpenSQZ/OpenGlass) | 3D-printed research glasses that stream first-person images and audio to a nearby computer for local inference. | OpenSQZ OpenGlass | unknown | 56 | 2026-10 |
| [Monocle FPGA](https://github.com/brilliantlabsAR/monocle-fpga) (quiet) | FPGA design for Monocle's display, camera and microphone accelerators. | Monocle, Brilliant Labs Monocle | CERN-OHL-P-2.0 | 55 | 2023-12 |
| [Rokid docs](https://github.com/buildwithfenna/rokid-docs) | Community documentation for Rokid AR glasses: CXR SDK suite, YodaOS internals and hardware. | Rokid | MIT | 51 | 2026-02 |
| [spare-io](https://github.com/owenc1122/spare-io) | Open launcher, app SDK and workshop for RayNeo smart glasses. | RayNeo | unknown | 48 | 2026-12 |
| [g2-kit-unofficial](https://github.com/Commute773/g2-kit-unofficial) | Direct-BLE transport and UI libraries for Even Realities G2, reverse-engineered. | Even Realities G2 | MIT | 43 | 2026-04 |
| [eveng1_python_sdk](https://github.com/binarythinktank/eveng1_python_sdk) | Python SDK for the Even Realities G1. | Even Realities G1 | unknown | 42 | 2025-12 |
| [SidekickOS](https://github.com/siersidekick/SidekickOS) | Open hardware and software for a camera-and-audio smart-glasses clip. | Sidekick | unknown | 42 | 2025-08 |
| [FirstSight](https://github.com/safishamsi/FirstSight) | Meta Ray-Ban app that estimates heart rate from video (rPPG) and runs a first-aid voice agent. | Meta Ray-Ban | unknown | 33 | 2026-04 |
| [Mentra Bluetooth SDK starter kit](https://github.com/Mentra-Community/Mentra-Bluetooth-SDK-Starter-Kit) | Connects to smart glasses over BLE from Android, iOS or React Native using MentraOS's SDK. | audio | Apache-2.0 | 22 | 2026-12 |
| [g1-basis-android](https://github.com/rodrigofalvarez/g1-basis-android) | Low-level library and Android service for the Even Realities G1. | Even Realities G1 | BSD-2-Clause | 18 | 2025-02 |
| [frame-sdk-python](https://github.com/OkGoDoIt/frame-sdk-python) | Python SDK for Brilliant Labs Frame. | Brilliant Labs Frame | MIT | 17 | 2025-04 |
| [T-Glass-Applications](https://github.com/0015/T-Glass-Applications) | Application code for LilyGO T-Glass V2 smart glasses on ESP-IDF. | LilyGO T-Glass V2 | MIT | 17 | 2025-02 |
| [Vuzix Ultralite SDK (iOS)](https://github.com/Vuzix/UltraliteSDK-releases-iOS) | Vendor library for connecting iOS and watchOS apps to Vuzix Z100 glasses. | Vuzix Z100 | unknown | 16 | 2025-03 |
| [G1 Extended](https://github.com/LabbeSimon/G1_Extended) | Telemetry-free Android client for Even Realities G1 with low-level BLE control. | Even Realities G1 | EUPL-1.2 | 12 | 2026-12 |
| [Smart glasses translation app](https://github.com/Mentra-Community/SmartGlassesLanguageTranslation) (quiet) | Example app that overlays translations on smart glasses through the Smart Glasses Manager. |  | MIT | 12 | 2023-04 |
| [Edge AI Smart Glasses](https://github.com/Mentra-Community/Edge_AI_SmartGlasses) | Fully offline speech, language and vision assistant for MentraOS glasses. | audio | Apache-2.0 | 10 | 2026-09 |
| [glxss-client](https://github.com/happyme531/glxss-client) | Open client for llvision Glxss Me smart glasses. | llvision Glxss Me | AGPL-3.0 | 9 | 2026-10 |
| [spectra](https://github.com/jacksonmafra-umain/spectra) | Kotlin Multiplatform wrapper around Meta's Wearables Device Access Toolkit for smart glasses. | Meta Wearables | MIT | 9 | 2026-06 |
| [Even G1 firmware](https://github.com/JohnRThomas/Even-G1-Firmware) | Unofficial open firmware for Even Realities G1 that stays compatible with the official app. | Even Realities G1 | unknown | 8 | 2026-11 |
| [openg1-sdk](https://github.com/gabrielevierti/openg1-sdk) | Open Python SDK and emulator for Even Realities G1. | Even Realities G1 | MIT | 8 | 2026-11 |
| [rayban-meta-mac](https://github.com/yass-dev/rayban-meta-mac) | Mac app and CLI that imports photos and videos from Ray-Ban Meta Gen 2 glasses over Bluetooth and Wi-Fi. | Ray-Ban Meta Gen 2 | AGPL-3.0 | 8 | 2026-11 |
| [Rokid AI glasses guide](https://github.com/aimindseye/rokid-ai-glasses) | Consumer and developer guide to Rokid AI Glasses, with independently validated notes. | Rokid AI Glasses | unknown | 8 | 2026-08 |
| [brilliant-monocle-driver-python](https://github.com/fixermark/brilliant-monocle-driver-python) (quiet) | Python driver for the Brilliant Labs Monocle. | Brilliant Labs Monocle | ISC | 7 | 2024-05 |
| [even-terminal-pi](https://github.com/lallenlowe/even-terminal-pi) | Provider that runs the pi coding agent on Even Realities G2 smart glasses and R1 ring. | Even Realities G2, Even Realities R1 | unknown | 7 | 2026-06 |
| [frame_msg](https://github.com/CitizenOneX/frame_msg) | Message types and Lua parsers for exchanging data with Frame glasses. | Brilliant Labs Frame | BSD-3-Clause | 5 | 2025-04 |
| [SmartGlassesStream](https://github.com/edsonlima2000/SmartGlassesStream) | Android app that streams a live camera preview from Ray-Ban Meta smart glasses. | Ray-Ban Meta | unknown | 5 | 2026-08 |
| [OpenRing meeting recorder](https://github.com/NexusGPT/openring) | Complete design of a ring-worn meeting recorder with joystick, screen and two microphones. | OpenRing | unknown | 3 | 2026-11 |
| [OpenZilo ring](https://github.com/ziloai/OpenZilo-Hardware) | Mechanical STEP models and assembly guide for the OpenZilo AI ring. | OpenZilo | CERN-OHL-W-2.0 | 3 | 2026-12 |
| [SmartGlassesNotes](https://github.com/edsonlima2000/SmartGlassesNotes) | Offline voice notes for Android, tested with Ray-Ban Meta glasses. | Ray-Ban Meta | MIT | 3 | 2026-08 |
| [Even enterprise SDK](https://github.com/even-realities/enterprise_sdk) | Native Android and iOS SDKs for authorised enterprise Even G2 glasses. | Even Realities G2 | Apache-2.0 | 2 | 2026-12 |
| [EDGE glasses SDK](https://github.com/narbiscorp/edge-SDK) | Python and JavaScript SDKs for LCD-lens glasses driven by EEG, HRV or GSR feedback from OpenBCI, Muse or Polar. | Narbis EDGE, Muse 2, Polar H10, OpenBCI Cyton | unknown | 0 | 2026-09 |

## Camera vital signs

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [rPPG-Toolbox](https://github.com/ubicomplab/rPPG-Toolbox) | Deep-learning and classic toolbox for training and testing camera-based pulse and breathing models on public datasets. | heart-rate, ppg-raw, respiration | unknown | 1.3k | 2025-09 |
| [heartbeat](https://github.com/prouast/heartbeat) | Desktop app that measures heart rate from facial video. | heart-rate, ppg-raw | GPL-3.0 | 631 | 2026-03 |
| [pyVHR](https://github.com/phuselab/pyVHR) (quiet) | Python framework for heart rate from face video, with classic and deep methods and benchmarking. | heart-rate, ppg-raw | GPL-3.0 | 601 | 2024-11 |
| [rppg benchmark](https://github.com/remotebiosensing/rppg) | Benchmark framework for fair evaluation of camera pulse methods. | heart-rate, ppg-raw | Apache-2.0 | 344 | 2025-12 |
| [MMPD dataset](https://github.com/McJackTang/MMPD_rPPG_dataset) (quiet) | Mobile phone video dataset with physiological ground truth for camera vital-sign research. | heart-rate, ppg-raw | MIT, application | 195 | 2024-09 |
| [open-rppg](https://github.com/KegangWangCCNU/open-rppg) | Easy rPPG inference toolbox that returns pulse and HRV from video with pretrained models. | heart-rate, hrv | MIT | 102 | 2026-11 |
| [rppg-web](https://github.com/ubicomplab/rppg-web) (quiet) | Browser demo of camera-based pulse sensing from the rPPG-Toolbox group. | heart-rate, ppg-raw | unknown | 96 | 2021-03 |
| [vitallens-python](https://github.com/Rouast-Labs/vitallens-python) | Official Python client for the VitalLens API, with batch and real-time streaming estimates of pulse, breathing and HRV. | heart-rate, hrv, ppg-raw, respiration | MIT, registration | 89 | 2026-12 |
| [yarppg](https://github.com/SamProell/yarppg) (quiet) | Python implementation of remote photoplethysmography with a live webcam viewer. | heart-rate, ppg-raw | MIT | 84 | 2024-12 |
| [oximetry-phone-cam-data](https://github.com/ubicomplab/oximetry-phone-cam-data) | Smartphone-camera fingertip recordings with reference SpO2 from 70% to 100%, with example code for estimating oxygen saturation. | ppg-raw, spo2 | MIT | 50 | 2025-02 |
| [DeepPulse-pytorch](https://github.com/Oichii/DeepPulse-pytorch) | PyTorch implementation of neural networks measuring pulse from face video. | heart-rate | unknown | 40 | 2025-05 |
| [Heart-Rate-Monitor (Flutter)](https://github.com/7-USH/Heart-Rate-Monitor) (quiet) | Flutter app estimating heart rate from PPG-style signal data. | heart-rate | GPL-3.0 | 38 | 2022-07 |
| [Corvo](https://github.com/Ayushxxy/Corvo) | Offline Android running companion that estimates heart rate from the phone camera and tracks GPS. | heart-rate, gps | GPL-3.0 | 20 | 2026-12 |
| [vitallens.js](https://github.com/Rouast-Labs/vitallens.js) | Official JavaScript client for the VitalLens API for vital-sign estimates in the browser. | heart-rate, hrv, ppg-raw, respiration | MIT, registration | 18 | 2026-12 |
| [rppg-datasets](https://github.com/Simplar/rppg-datasets) (quiet) | Notes and loaders for public camera-pulse datasets. | heart-rate | MIT | 15 | 2021-08 |
| [StreamMyHeart](https://github.com/maciejrytlewski/StreamMyHeart) | OBS plugin that estimates heart rate in real time from webcam video of the face. | heart-rate | GPL-2.0 | 11 | 2025-03 |
| [Video-based blood pressure estimate](https://github.com/iAmGiG/ImproveBloodPressureMeasurements) (quiet) | Estimates heart rate from facial video with face tracking, then derives blood pressure from it. | heart-rate, blood-pressure | unknown | 11 | 2024-06 |
| [webcam-heart-rate-monitor](https://github.com/pamudu123/webcam-heart-rate-monitor) (quiet) | Measures heart rate from a webcam video. | heart-rate | MIT | 11 | 2023-06 |
| [Heart rate from facial video](https://github.com/ArvindSubramaniam/Heart_Rate_from_Facial_Video) (quiet) | Estimates heart rate from facial video, robust to motion and lighting, using independent component analysis. | heart-rate | unknown | 10 | 2020-08 |
| [LifeLens](https://github.com/zalo/LifeLens) (quiet) | Browser demo estimating heart rate from webcam face video. | heart-rate | MIT | 8 | 2021-07 |
| [rPPG blood pressure](https://github.com/DanilLugli/rPPG_BloodPressure) | Estimates blood pressure from camera-based remote PPG, as a university affective-computing project. | blood-pressure | unknown | 8 | 2025-03 |
| [HeartBest](https://github.com/0ry0n/HeartBest) (quiet) | Android app that estimates heart rate from the phone camera with face detection. | heart-rate | MIT | 7 | 2021-05 |
| [VitalSense rPPG](https://github.com/Arhamurrahemeen/VitalSense) | Webcam-based vital-signs monitor using rPPG that estimates heart rate, HRV and stress without sensors. | heart-rate, hrv, stress | MIT | 7 | 2026-08 |
| [Ip_Project](https://github.com/sauravrao637/Ip_Project) (quiet) | Android app computing HRV from a fingertip over the phone camera. | hrv | unknown | 6 | 2022-06 |
| [remotePPG](https://github.com/dnwjddl/remotePPG) (quiet) | Estimates heart rate from subtle skin-colour changes in camera video. | heart-rate | unknown | 6 | 2020-12 |
| [vitalcamera-sdk](https://github.com/KegangWangCCNU/vitalcamera-sdk) | Browser SDK that estimates heart rate, HRV and emotion from a webcam picture in real time. | heart-rate, hrv | MIT | 6 | 2026-08 |
| [gd-mobile-physiology](https://github.com/kiwijuice56/gd-mobile-physiology) | Godot library that turns smartphone sensor data into heart and respiratory rate estimates. | heart-rate, respiration | unknown | 5 | 2025-05 |
| [vault-vital-trace](https://github.com/Primatio/vault-vital-trace) | Flutter collector that records face video in sync with Polar H10 ground truth. | Polar H10 | Apache-2.0 | 0 | 2026-09 |
| [Blood pressure data acquisition app](https://figshare.com/articles/bpdataacquisition_apk/7725320) | Android app that records fingertip camera and microphone signals to support blood pressure estimation. | Android phone | CC-BY-4.0 |  |  |
| [rt-rppg](https://zenodo.org/doi/10.5281/zenodo.23485902) | C++ real-time app estimating heart rate from a webcam video of the face, with a REST API. | heart-rate | unknown |  |  |
| [Three-wavelength camera-PPG lighting](https://doi.org/10.1016/j.ohx.2026.e00787) | Low-cost three-wavelength illumination system for camera-based PPG. | camera PPG light | unknown |  |  |
| [VitalLens API](https://www.rouast.com/api) | Hosted API estimating heart rate, breathing rate and HRV from face video; free key tier, HRV on paid plans. | heart-rate, hrv, respiration | proprietary, registration |  |  |
| [VitRad Doppler radar](https://doi.org/10.17605/OSF.IO/8D429) | Low-cost continuous-wave Doppler radar with 3D-printed horn antennas for contactless vital signs. | VitRad | unknown |  |  |

## Lab Streaming Layer

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [LabRecorder](https://github.com/labstreaminglayer/App-LabRecorder) | Records any set of LSL streams to one time-aligned XDF file. |  | MIT | 214 | 2026-11 |
| [pylsl](https://github.com/labstreaminglayer/pylsl) | Python bindings for LSL, the usual way scripts publish or read wearable streams. |  | MIT | 203 | 2026-12 |
| [liblsl](https://github.com/sccn/liblsl) | Core C++ library of Lab Streaming Layer, which time-synchronises streams from many sensors over a local network. | heart-rate, ppg-raw, ecg, accelerometer, eda, eeg | MIT | 187 | 2026-12 |
| [SigVisualizer](https://github.com/labstreaminglayer/App-SigVisualizer) (quiet) | Live plotting of any LSL stream. |  | GPL-3.0 | 44 | 2020-11 |
| [libxdf](https://github.com/xdf-modules/libxdf) | C++ library for loading XDF recordings. |  | BSD-2-Clause | 19 | 2026-07 |
| [SENDA](https://github.com/AliAyub007/SENDA) (quiet) | Android app that streams phone sensor data into LSL. | Android phone | GPL-3.0 | 16 | 2018-11 |
| [App-WearableSensing](https://github.com/labstreaminglayer/App-WearableSensing) | LSL integration for Wearable Sensing dry-electrode EEG headsets. | Wearable Sensing DSI | MIT | 10 | 2025-08 |
| [App-Zephyr](https://github.com/labstreaminglayer/App-Zephyr) (quiet) | Streams ECG, respiration and accelerometry from a Zephyr BioHarness chest strap into LSL. | Zephyr BioHarness | GPL-2.0 | 9 | 2024-01 |
| [Pulse-Ox-BLE](https://github.com/tonyfu97/Pulse-Ox-BLE) (quiet) | Streams and plots PPG from a Wellue Bluetooth pulse oximeter over LSL. | Wellue pulse oximeter | MIT | 9 | 2023-10 |
| [bitalino_lsl](https://github.com/fsuarezj/bitalino_lsl) (quiet) | Python module that streams BITalino biosignals into LSL. | BITalino | GPL-3.0 | 7 | 2022-12 |
| [faros-streamer](https://github.com/bwrc/faros-streamer) (quiet) | Streams a Bittium Faros ECG patch into LSL. | Bittium Faros | unknown | 6 | 2014-11 |
| [liblsl for Android](https://github.com/labstreaminglayer/liblsl-Android) (quiet) | Android bindings for LSL, used by phone and watch streaming apps. |  | MIT | 6 | 2020-07 |
| [Nervous Sensors](https://github.com/sensors-inl/Nervous-Sensors) | Python package for Nervous ECG and EDA sensors with LSL output. | Nervous ECG, Nervous EDA | MIT | 6 | 2025-07 |
| [shimmer_lsl_streamer](https://github.com/pmavros/shimmer_lsl_streamer) (quiet) | Script and GUI that stream a Shimmer GSR device into LSL. | Shimmer3 GSR+ | unknown | 6 | 2022-11 |
| [App-Cognionics](https://github.com/labstreaminglayer/App-Cognionics) (quiet) | LSL connector for Cognionics dry wireless EEG headsets. | Cognionics | unknown | 4 | 2018-11 |
| [App-emotiv](https://github.com/labstreaminglayer/App-emotiv) (quiet) | Older LSL connector for Emotiv headsets. | Emotiv EPOC | unknown | 3 | 2020-02 |
| [App-nonin](https://github.com/labstreaminglayer/app-nonin) (quiet) | Streams PPG from a Nonin Xpod USB oximeter into LSL. | Nonin Xpod 3012 | unknown | 2 | 2021-11 |
| [RRStreamer](https://github.com/abcsds/RRStreamer) | Android app that streams heart rate and RR intervals from BLE bands to LSL. | Polar H10 | MIT | 2 | 2026-07 |
| [Shimmer liblsl C# examples](https://github.com/ShimmerResearch/liblsl-Csharp) (quiet) | Shimmer's fork of the LSL C# bindings with examples that send Shimmer sensor data. | Shimmer3 | MIT | 2 | 2022-10 |
| [emotibit-rs](https://github.com/eugenehp/emotibit-rs) | Rust tools for EmotiBit over Wi-Fi or BLE with oscilloscopes, SD parsing and LSL/OSC/UDP output. | EmotiBit | Apache-2.0 | 1 | 2026-11 |
| [HRBand-LSL](https://github.com/abcsds/HRBand-LSL) | Connects any standard BLE heart-rate band to LSL. | Polar H10, Polar H9, Garmin HRM | MIT | 1 | 2026-07 |
| [PolarBLE](https://github.com/markspan/PolarBLE) | C# relay that streams Polar H10 raw ECG, accelerometer and RR intervals into LSL. | Polar H10 | LGPL-2.1 | 1 | 2026-10 |
| [App-Enobio](https://github.com/labstreaminglayer/App-Enobio) (quiet) | LSL connector for Neuroelectrics Enobio wireless dry EEG (untested per docs). | Neuroelectrics Enobio | unknown | 0 | 2019-12 |
| [App-MINDO](https://github.com/labstreaminglayer/App-MINDO) (quiet) | LSL connector for MINDO dry wireless EEG. | MINDO | unknown | 0 | 2018-11 |
| [cordova-plugin-lsl](https://github.com/Mindfield-Biosystems-Ltd/cordova-plugin-lsl) | Cordova plugin that streams physiological data from mobile apps to LSL. | Mindfield eSense | MIT | 0 | 2026-04 |
| [Engagement (Garmin to LSL)](https://github.com/Whorton-J-A/Engagement) | Android app that relays live biometrics from a Garmin wearable to a computer over LSL. | Garmin | unknown | 0 | 2026-11 |
| [galaxy_watch_lsl](https://github.com/JohnGF/galaxy_watch_lsl) | Wear OS app that streams IMU and PPG from Android watches to LSL. | Samsung Galaxy Watch | unknown | 0 | 2026-10 |
| [polar-h7-lsl](https://github.com/siipo/polar-h7-lsl) | Streams Polar H7 heart rate and RR intervals to LSL with CSV backup. | Polar H7 | unknown | 0 | 2026-10 |
| [polar-lsl](https://github.com/afkrause/polar-lsl) | Streams Polar H10 ECG over LSL. | Polar H10 | GPL-3.0 | 0 | 2026-05 |
| [Polar-Stream](https://github.com/GeorgeFejer91/Polar-Stream) | Low-latency bridge from Polar H10 raw ECG and accelerometer to LSL and OSC. | Polar H10 | MIT | 0 | 2026-12 |
| [PolarMobile](https://github.com/markspan/PolarMobile) | Android relay from a Polar H10 to LSL, the mobile counterpart of PolarBLE. | Polar H10 | LGPL-2.1 | 0 | 2026-11 |
| [streaminghub](https://github.com/bwmabe/streaminghub) (quiet) | Python connectors that stream Empatica E4 and other device data through LSL. | Empatica E4 | MIT | 0 | 2020-01 |
| [Wearable Sensing LSL](https://github.com/WearableSensing/LSL) | Vendor's current LSL app for Wearable Sensing DSI dry EEG headsets. | Wearable Sensing DSI | BSD-3-Clause | 0 | 2025-12 |

## Hearing

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [LibrePods](https://github.com/librepods-org/librepods) | Implements Apple's AirPods protocol on Android and Linux, including hearing-aid and transparency settings from an audiogram. | AirPods Pro 2, AirPods Pro 3 | GPL-3.0 | 31k | 2026-12 |
| [openMHA](https://github.com/HoerTech-gGmbH/openMHA) | Open Master Hearing Aid: real-time hearing-aid signal processing platform used in research and on Raspberry Pi-class hardware. | audio | AGPL-3.0 | 351 | 2026-08 |
| [Tympan Library](https://github.com/Tympan/Tympan_Library) | Arduino/Teensy audio library for the Tympan open hearing aid: filters, compression, feedback cancellation and app control. | Tympan | MIT | 155 | 2026-11 |
| [hearingaid-prototype](https://github.com/m-r-s/hearingaid-prototype) (quiet) | Instructions for a near-consumer-hardware hearing-aid prototype running openMHA. | audio | GPL-3.0 | 137 | 2021-10 |
| [audiometry (Android)](https://github.com/woheller69/audiometry) | Android pure-tone hearing test app. | audio | GPL-3.0 | 86 | 2026-09 |
| [Hark](https://github.com/thivyan-studios/hark-app) | Android app that streams to hearing aids and transcribes speech. | audio | BSD-3-Clause | 42 | 2026-11 |
| [chapro](https://github.com/BoysTownOrg/chapro) | Library of modular hearing-aid signal processing functions from Boys Town National Research Hospital. | audio | CC0-1.0 | 27 | 2026-12 |
| [OpenHearing](https://github.com/HMAKT99/OpenHearing) | Android app that runs a hearing check, builds a per-ear profile and applies it as hearing assistance. | audio | GPL-3.0 | 25 | 2026-07 |
| [Tympan Rev D](https://github.com/Tympan/Tympan_Rev_D_Hardware) (quiet) | Tympan Rev D on Teensy 3.6 with TLV320AIC3206 codec, MEMS mic and Bluetooth audio. | Tympan | CC-BY-SA-4.0 | 16 | 2021-06 |
| [Tympan docs](https://github.com/Tympan/Docs) (quiet) | Documentation for building with and programming the Tympan open hearing-aid platform. | Tympan | MIT | 14 | 2022-06 |
| [Tympan Rev E](https://github.com/Tympan/Tympan_Rev_E_Hardware) (quiet) | Tympan Rev E electronics and case on Teensy 4.1. | Tympan | MIT | 14 | 2024-01 |
| [tinnitus-suite](https://github.com/Aaronminer1/tinnitus-suite) | Browser tinnitus assessment and therapy tool with hearing test and tone matching. | audio | unknown | 12 | 2026-03 |
| [BALaudiogram](https://github.com/cambridge-mlg/BALaudiogram) (quiet) | Bayesian active-learning procedure for measuring an audiogram. | audio | unknown | 9 | 2020-02 |
| [ewo-core](https://github.com/earswideopen/ewo-core) (quiet) | Open-source hearing-aid system. | ewo | GPL-2.0 | 9 | 2019-11 |
| [Tympan Audio Design Tool](https://github.com/Tympan/Tympan_Audio_Design_Tool) (quiet) | Browser tool for wiring Tympan audio processing graphs. | Tympan | MIT | 9 | 2018-07 |
| [openhear](https://github.com/ljbudgie/openhear) | Turns an audiogram into a plain-language record and wristband vibration patterns. | audio | Apache-2.0 | 7 | 2026-12 |
| [Tympan Rev C](https://github.com/Tympan/Tympan_Rev_C_Hardware) (quiet) | First certified Tympan board on Teensy 3.6. | Tympan | MIT | 7 | 2018-03 |
| [Tympan Rev F hardware](https://github.com/Tympan/Tympan_Rev_F_Hardware) | Open electronics and case design files for the Tympan Rev F hearing-aid board. | Tympan | CERN-OHL-P-2.0 | 7 | 2025-12 |
| [Tympan BTE-RIC earpiece](https://github.com/Tympan/Earpiece_BTE-RIC_V1) (quiet) | Behind-the-ear earpiece with receiver-in-canal for Tympan. | Tympan earpiece | unknown | 6 | 2022-11 |
| [openha](https://github.com/openaudiology/openha) (quiet) | Open-source hearing aid project. | audio | GPL-3.0 | 5 | 2018-10 |
| [FlyEQ](https://github.com/janhurn9400/FlyEQ) | App for Airoha AB157x earbuds with EQ and personal tuning from a hearing test. | Airoha AB157x earbuds | GPL-3.0 | 4 | 2026-12 |
| [Tympan Remote app](https://github.com/Tympan/Tympan_Remote_App) (quiet) | Mobile app that controls a Tympan device over Bluetooth. | Tympan | unknown | 3 | 2024-11 |
| [asha-windows](https://github.com/stythelad/asha-windows) | Python implementation of ASHA hearing-aid audio streaming on Windows. | audio | MIT | 2 | 2026-11 |
| [audifern](https://github.com/sabino/audifern) | Local Bluetooth hearing-aid controls for macOS. | audio | GPL-3.0 | 2 | 2026-10 |
| [OpenAirCare](https://github.com/7nihilate/OpenAirCare) | Linux utility for AirPods Pro transparency and hearing-health profiles over BlueZ. | AirPods Pro 2 | AGPL-3.0 | 2 | 2026-12 |
| [Auren hearing probe](https://github.com/Tympan/auren-hardware) | Hardware for the Auren hearing-test probe and shield from the Tympan team. | Auren | CC0-1.0 | 1 | 2025-10 |
| [ashavol](https://github.com/lpintes/ashavol) | No-root override of ASHA hearing-aid volume on Android. | Cochlear Nucleus | unknown | 0 | 2026-11 |
| [ESP32 hearing aid with audiometry](https://github.com/MrPaivas/ESP32-hearing-aid-with-audiometry) | Experimental ESP32 hearing aid with built-in pure-tone audiometry and NAL-R fitting. | ESP32 | Apache-2.0 | 0 | 2026-12 |

## AI pendants

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Omi](https://github.com/BasedHardware/omi) | Open-source AI wearable platform: pendant hardware, firmware, phone app and backend that capture and transcribe conversations. | Omi, Omi DevKit | MIT | 14k | 2026-12 |
| [ADeus](https://github.com/adamcohenhillel/ADeus) (quiet) | Open-source AI wearable that records what you hear and say, transcribes it and stores it in your own backend. | ADeus | unknown | 3.4k | 2024-04 |
| [Owl](https://github.com/OwlAIProject/Owl) (quiet) | Personal wearable AI that records and processes conversations on your own machine, with several capture devices. | Owl | MIT | 664 | 2024-03 |
| [Whomane](https://github.com/BasedHardware/Whomane) (quiet) | Open-source wearable camera from the Omi team, with hardware and firmware. | Whomane | GPL-3.0 | 627 | 2024-05 |
| [pi-pin](https://github.com/liltom-eth/pi-pin) (quiet) | Open AI wearable built on a Raspberry Pi. | Pi Pin | MIT | 69 | 2024-03 |
| [AllDayRec](https://github.com/suyiiyii/alldayrec) | All-day audio recording from devices you already own so an agent can learn your day. | audio | MIT | 27 | 2026-12 |
| [limitless-libre](https://github.com/shade-familiar/limitless-libre) | Open firmware for the Limitless AI Pendant (nRF5340) that sends audio to your own server instead of the vendor cloud. | Limitless Pendant | Apache-2.0 | 20 | 2026-03 |
| [pendant-cli (Bluetooth)](https://github.com/MAkcanca/pendant-cli) | Client tool that pulls recordings from the Pendant voice recorder over Bluetooth. | Limitless Pendant | MIT | 18 | 2026-05 |
| [pendant-cli (Limitless)](https://github.com/sdelcore/pendant-cli) | Command-line client that talks to the Limitless pendant directly. | Limitless Pendant | unknown | 11 | 2026-04 |
| [OpenLifelogCam](https://github.com/lucaro/OpenLifelogCam) (quiet) | Low-cost open-source wearable lifelogging camera platform. |  | BSD-3-Clause | 8 | 2024-02 |
| [omi-collector](https://github.com/j2h4u/omi-collector) | Self-hosted Linux collector that drains offline audio from Omi pendants over BLE. | Omi | unknown | 7 | 2026-12 |
| [pendant-sync](https://github.com/aldrinjenson/pendant-sync) | Keeps a Limitless Pendant useful without the cloud: BLE sync, local Whisper transcripts and daily notes. | Limitless Pendant | MIT | 6 | 2026-12 |
| [limitful](https://github.com/andreibondarev/limitful) | Open client for the Limitless Pendant that syncs over Bluetooth and transcribes locally. | Limitless Pendant | MIT | 5 | 2026-12 |
| [open-pendant](https://github.com/adirsingh96/open-pendant) | DIY AI audio pendant firmware and build for the Seeed XIAO nRF52840 Sense. | open-pendant, Seeed XIAO nRF52840 Sense | Apache-2.0 | 5 | 2026-10 |
| [ainvil](https://github.com/sottey/ainvil) | Exports data from several AI pendants and wearables. | Limitless Pendant, Bee, Omi | MIT | 3 | 2025-07 |
| [FreeBee](https://github.com/lucataco/beefree) | Uses the Bee wearable without the Bee app or cloud, with an iPhone app, macOS client and protocol notes. | Bee | MIT | 3 | 2026-10 |
| [Release the Bee](https://github.com/pablo-collantes/Release-the-Bee) | Keeps a Bee wearable connected to Android and streams its audio to your own machine for local transcription. | Bee | MIT | 3 | 2026-10 |
| [Nytka Android](https://github.com/nytka-app/android) | Android app that sends audio from AI recorders such as the Omi pendant to your own server. | Omi | Apache-2.0 | 2 | 2026-12 |
| [OhMyOmi](https://github.com/acidvegas/OhMyOmi) | DIY take on the Omi pendant that records conversations. | OhMyOmi | ISC | 2 | 2026-12 |
| [hearloom](https://github.com/wynn-dev/hearloom) | Self-hosted always-on audio memory for the Omi pendant. | Omi | AGPL-3.0 | 1 | 2026-10 |
| [omi-pendant-chronicle](https://github.com/cgallic/omi-pendant-chronicle) | Android and desktop capture clients that record an Omi pendant over BLE to your own backend, no Omi cloud. | Omi | MIT | 1 | 2026-07 |
| [OhMyOmi](https://gitlab.com/acidvegas/OhMyOmi) | DIY build of the Omi pendant, a small wearable that records conversations. | Omi | unknown |  |  |

## HRV biofeedback

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [breathe-cli](https://github.com/marekkowalczyk/breathe-cli) | Terminal pacer for resonance breathing. | respiration | MIT | 326 | 2026-09 |
| [BLE HRV demo](https://github.com/oerjanti/BLE-Heart-rate-variability-demo) (quiet) | Android demo reading HRV from Bluetooth heart-rate sensors. | heart-rate, hrv | MIT | 107 | 2014-04 |
| [polar-h10-alert](https://github.com/nikashitsa/polar-h10-alert) | Sound alert for high or low heart rate from a Polar H10. | Polar H10 | MIT | 35 | 2025-05 |
| [hrv-biofeedback toolkit](https://github.com/joegle/hrv-biofeedback) (quiet) | Toolkit for heart-rate-variability biofeedback from a heart-rate sensor. | hrv | unknown | 26 | 2017-05 |
| [HRV Band](https://github.com/HRVBand/hrv-band) (quiet) | Android app measuring HRV with Microsoft Band 2 and ANT+ straps. | Microsoft Band 2 | Apache-2.0 | 22 | 2018-04 |
| [LensHRV](https://github.com/LensHRV/lenshrv-app) | Android app that measures HRV from the phone camera, no extra sensor. | heart-rate, hrv | GPL-3.0 | 19 | 2026-10 |
| [Lumenis HealthAssist](https://github.com/mirzafarangi/Lumenis_HealthAssist) | HRV analytics platform with an iOS app that records Polar H10 sessions. | Polar H10, Polar, Apple Watch | MIT | 12 | 2026-02 |
| [PolarH10Data](https://github.com/ibuda/PolarH10Data) (quiet) | Monitors, exports and stores HRV data from a Polar H10. | Polar H10 | unknown | 10 | 2019-11 |
| [HertzAndHearts](https://github.com/JoelAtHome/HertzAndHearts) | Desktop HRV biofeedback for ECG chest straps or a DIY microcontroller ECG board. | Polar H10 | GPL-3.0 | 6 | 2026-10 |
| [hrv-rf-toolkit](https://github.com/olispc/hrv-rf-toolkit) | Tools for finding your HRV resonance frequency from live Polar H10 data or Elite HRV exports. | Polar H10 | unknown | 6 | 2026-08 |
| [polar-h10-ribbon](https://github.com/glebis/polar-h10-ribbon) | Real-time HRV biofeedback from a Polar H10 driving lights, music and a breathing coach. | Polar H10 | unknown | 5 | 2026-12 |
| [hrv-balloon](https://github.com/odinokov/hrv-balloon) | Android resonance-breathing and HRV biofeedback trainer. | hrv | MIT | 3 | 2026-12 |
| [HRV_biofeedback](https://github.com/semvdn/HRV_biofeedback) | HRV biofeedback trainer with a breathing pacer, BLE heart-rate input and an automatic resonance finder. | heart-rate, hrv | MIT | 3 | 2025-11 |
| [HRVBioFeedback (Android)](https://github.com/jlamprou/HRVBioFeedback) | Android HRV biofeedback and resonance-frequency trainer using Polar H10 sensor streams. | Polar H10 | unknown | 2 | 2026-04 |
| [polar-hrv](https://github.com/wldevries/polar-hrv) | Web app showing real-time HRV metrics from BLE heart-rate sensors. | Polar H10 | MIT | 1 | 2025-07 |
| [TrueHRV](https://github.com/jramosg/true-hrv) | Garmin Connect IQ app for morning rMSSD and orthostatic tests from a chest strap's RR intervals over ANT+. | Garmin watches | unknown | 1 | 2026-12 |
| [android-hrv-tracker](https://github.com/signalforge-labs/android-hrv-tracker) | Local-first Android app for chest-strap HRV tracking and recovery analysis. | hrv | unknown | 0 | 2026-06 |
| [hrv-resonance-breathing](https://github.com/tjmehta/hrv-resonance-breathing) | Haptic resonance-breathing app for iPhone and Apple Watch that uses HRV feedback. | Apple Watch | unknown | 0 | 2026-04 |
| [hrv-tuner](https://github.com/mightymercado/hrv-tuner) | Browser resonance-breathing pacer showing live HRV coherence from a Bluetooth chest strap. | heart-rate, hrv | MIT | 0 | 2026-10 |
| [resonant](https://github.com/cb-314/resonant) | Finds your HRV resonance breathing frequency with a Polar H10. | Polar H10 | MIT | 0 | 2026-03 |
| [RRLogger](https://github.com/akimura753/RRLogger) | Android app logging every RR interval from a BLE chest strap with phone timestamps. | hrv | MIT | 0 | 2026-10 |
| [Still Point](https://github.com/Anonaconda-CodeLab/still-point) | Web and Android app for morning HRV readings and paced breathing with Polar H10 and other straps. | Polar H10 | GPL-3.0 | 0 | 2026-12 |

## Cycle tracking

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Mensinator](https://github.com/EmmaTellblom/Mensinator) | Privacy-focused Android period tracker with data import and export. | cycle | MIT | 153 | 2026-11 |
| [Ovumcy](https://github.com/ovumcy/ovumcy-web) | Self-hosted cycle tracker that refines ovulation from temperature and mucus entries, with CSV and JSON export. | skin-temperature, cycle | AGPL-3.0 | 151 | 2026-12 |
| [Menstrudel](https://github.com/J-shw/Menstrudel) | Free offline open-source period tracking app. | cycle | GPL-3.0 | 119 | 2026-11 |
| [Mooneva](https://github.com/aradar46/Mooneva-Cycle-Private-Period-Tracker) | Offline period tracker for Android and iOS that imports from drip, Flo, Clue and other apps. | cycle | GPL-3.0 | 70 | 2026-12 |
| [eggtimer](https://github.com/jessamynsmith/eggtimer-server) (quiet) | Server for an online menstrual tracker with an API. | cycle | MIT | 52 | 2023-02 |
| [drip.](https://github.com/jfr3000/drip) | Open symptothermal cycle-tracking app for Android and iOS with local storage, charts and import/export. | skin-temperature, cycle | GPL-3.0 | 44 | 2026-01 |
| [menstrual_cycle_analysis](https://github.com/iurteaga/menstrual_cycle_analysis) (quiet) | Research code characterising menstrual cycles from self-tracked app data. | cycle | MIT | 36 | 2023-07 |
| [MonCycle backend](https://github.com/moncycle-app/MCA-backend-and-API) | Backend and API for a natural family planning cycle app, with CSV export of temperatures. | skin-temperature, cycle | AGPL-3.0 | 24 | 2026-12 |
| [canihavesex.today](https://github.com/neizsche/canihavesex.today) | Self-hosted period and fertility tracker that estimates fertility from bleeding, BBT, fluid and LH entries. | skin-temperature, cycle | AGPL-3.0 | 22 | 2026-08 |
| [cyclist](https://github.com/ringleader/cyclist) | Home Assistant integration for cycle tracking that confirms ovulation from BBT, mucus and LH entries. | skin-temperature, cycle | unknown | 16 | 2026-05 |
| [Euki (Android)](https://github.com/Euki-Inc/Euki-Android) | Privacy-first sexual and reproductive health app with on-device cycle tracking. | cycle | GPL-3.0 | 16 | 2026-05 |
| [abby-healthkit](https://github.com/jc4p/abby-healthkit) (quiet) | Simple iOS period tracker that stores its data in HealthKit. | cycle | unknown | 13 | 2015-09 |
| [Euki (iOS)](https://github.com/Euki-Inc/Euki-iOS) | iOS version of the Euki privacy-first reproductive health and cycle app. | cycle | GPL-3.0 | 8 | 2026-05 |
| [clue-to-drip](https://github.com/fabfabretti/clue-to-drip) (quiet) | Web page converting a Clue data takeout into a drip. import file. | cycle | MIT | 6 | 2024-03 |
| [ebbwell](https://github.com/Maxren2/ebbwell) | Self-hosted symptothermal tracker PWA applying Sensiplan temperature and mucus rules. | skin-temperature, cycle | AGPL-3.0 | 4 | 2026-12 |
| [Ember](https://github.com/ticklish-bear/ember) | Offline Android charting app for the symptothermal method, with sources for each rule. | skin-temperature, cycle | MIT | 3 | 2026-06 |
| [wx-nfp](https://github.com/gszura/wx-nfp) (quiet) | Cross-platform desktop app for natural family planning cycle observations. | skin-temperature, cycle | GPL-3.0 | 3 | 2013-06 |
| [Rise](https://github.com/acidg/rise) | Symptothermal tracker that reads the Ovy OT35 Bluetooth BBT thermometer directly, no vendor cloud. | Ovy OT35 | GPL-3.0 | 2 | 2026-09 |
| [Fertility awareness tools list](https://github.com/loricallum/fertility-awareness-app) (quiet) | Curated list of fertility awareness method tools, resources and research. | cycle | unknown | 0 | 2017-05 |
| [LyfeCycle](https://github.com/annamariahadj/LyfeCycle) | React Native prototype that reads BBT from a Bluetooth fertility ring and predicts ovulation. | skin-temperature, cycle | unknown | 0 | 2025-04 |
| [Ondea](https://github.com/0x0SegFault/Ondea) | Android and iPhone tracker built on basal temperature and cervical mucus charts. | skin-temperature, cycle | EUPL-1.2 | 0 | 2026-12 |

## ECG viewers

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [loophole](https://github.com/rsc-dev/loophole) (quiet) | Python API and CLI for Polar devices. | Polar H10, Polar | MIT | 146 | 2021-01 |
| [Einthoven](https://github.com/ylboerner/Einthoven) (quiet) | iOS app converting Apple Watch ECG recordings to FHIR and sending them to a FHIR server. | Apple Watch | MIT | 27 | 2021-04 |
| [ECG-Viewer](https://github.com/HTM-Workshop/ECG-Viewer) | PyQt viewer that plots live data from an Arduino ECG Reader sensor. | ECG Reader sensor | GPL-2.0 | 11 | 2025-03 |
| [FingerPulseLatency](https://github.com/cjs30/FingerPulseLatency) (quiet) | Browser tool timing the gap between Polar H10 ECG R-waves and finger pulse. | Polar H10 | GPL-3.0 | 11 | 2023-12 |
| [gtk-ecg-viewer](https://github.com/kirushyk/gtk-ecg-viewer) (quiet) | Desktop viewer for Holter monitor ECG recordings. | ecg | MIT | 10 | 2024-12 |
| [kardia-rs](https://github.com/ShaneBreazeale/kardia-rs) | Rust BLE workbench for the KardiaMobile 6L ECG. | Kardia 6L, KardiaMobile 6L | unknown | 9 | 2026-07 |
| [SJLIFE Apple Watch ECG data](https://github.com/akbilgic/SJLIFE-Paired-Clinical-and-Apple-Watch-ECG-Repository) | Paired Apple Watch and clinical ECG recordings for research. | Apple Watch | unknown | 7 | 2025-07 |
| [Real-time ECG processing app](https://github.com/zakaria-aabbou/Real-time_ECG_signal_processing) (quiet) | Android app that processes live ECG streamed from an Arduino sensor. | ecg | unknown | 6 | 2022-11 |
| [AppleWatchECG-Insights](https://github.com/ale-giustina/AppleWatchECG-Insights) (quiet) | Visualisation tools for Apple Watch ECG waveform exports. | Apple Watch | MIT | 4 | 2024-12 |
| [EKGextractor](https://github.com/horrion/EKGextractor) (quiet) | Extracts Apple Watch ECG data into CSV. | Apple Watch | unknown | 3 | 2021-03 |
| [KardiaMobile 6L reverse engineering](https://github.com/ipanalytics/KardiaMobile-6L-Unlocked-Reverse-Engineering) | Notes and code on the KardiaMobile 6L's BLE handshake and ECG stream layout. | KardiaMobile 6L | MIT | 2 | 2026-09 |
| [lead-one-ecg](https://github.com/Anonaconda-CodeLab/lead-one-ecg) | Single-lead ECG and HRV analysis for chest-strap monitors. | Polar H10 | GPL-3.0 | 1 | 2026-11 |

## Run and ride sensors

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Pedal Guru](https://github.com/juliannojungle/pedal.guru) | Bike computer software for Raspberry Pi Pico and ESP32. | heart-rate, gps | AGPL-3.0 | 27 | 2026-10 |
| [open-bike-computer](https://github.com/seichris/open-bike-computer) | Open bike computer with iPhone and Apple Watch apps. | Apple Watch | GPL-3.0 | 24 | 2026-12 |
| [RunPowerWorkout](https://github.com/tommyvdz/RunPowerWorkout) (quiet) | Garmin Connect IQ data field for structured running workouts with Stryd power. | Stryd, Garmin watches, Garmin | GPL-3.0 | 22 | 2023-06 |
| [ANT+ Plugins Service](https://github.com/ant-wireless/Android_ANTPlusPluginsService) (quiet) | Official ANT+ plugin service for Android apps that talk to ANT+ sensors. | heart-rate | unknown | 12 | 2019-11 |
| [obs-ant-hrm](https://github.com/julr/obs-ant-hrm) (quiet) | Shows heart rate from an ANT+ strap as an OBS overlay. | heart-rate | MIT | 9 | 2022-02 |
| [stryd (Go client)](https://github.com/leeeboo/stryd) (quiet) | Go client for the Stryd running-power API. | Stryd | MIT | 8 | 2022-09 |
| [bike_computer](https://github.com/adrian-soch/bike_computer) (quiet) | Head-up display for a cycling computer showing cadence and heart rate from BLE sensors. | heart-rate | MIT | 5 | 2021-08 |
| [footpod-power](https://github.com/olympum/footpod-power) (quiet) | Re-broadcasts running footpod power as a BLE cycling power service. | Stryd | MIT | 2 | 2016-01 |
| [fitsim](https://github.com/michidk/fitsim) | ESP32 test bench emulating a smart trainer, heart-rate strap and power meter over BLE. | heart-rate | Apache-2.0 | 1 | 2026-12 |

## fNIRS

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [HEGduino Delobotomizer](https://github.com/joshbrew/HEG_ESP32_Delobotomizer) (quiet) | ESP32 hemoencephalography headband firmware, software and MAX86141 board designs. | HEGduino | MIT | 53 | 2022-01 |
| [OpenNIRScap](https://github.com/tonykim07/fNIRS) | Low-cost wearable fNIRS cap on an STM32L476 for real-time brain activity monitoring. | OpenNIRScap | BSD-3-Clause | 32 | 2026-03 |
| [DIY fNIRS headband](https://doi.org/10.17605/OSF.IO/AG46P) | Low-cost wearable do-it-yourself fNIRS device. | DIY fNIRS | unknown |  |  |
| [Openwater Open-Motion](https://docs.openwater.health/openmotion) | Near-infrared optical imaging system for non-invasive blood flow and micro-motion measurement. | Open-Motion | CERN-OHL-P-2.0 |  |  |

## Wi-Fi sensing

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [wifisense-pi](https://github.com/The-Masked-Bear/wifisense-pi) (archived) | Archived ESP32 Wi-Fi CSI project detecting motion, presence and breathing. | respiration | Apache-2.0 | 123 | 2026-09 |
| [espectre-sense](https://github.com/outputlayer/espectre-sense) | ESP32 Wi-Fi CSI sensing for room presence, movement, vital signs and sleep, with no wearable. | respiration, sleep | MIT | 10 | 2026-03 |

## EMG

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [kinesis](https://github.com/callbacked/kinesis) | macOS controls for the Meta Neural Band EMG wristband (experimental). | Meta Neural Band | MIT | 160 | 2026-10 |

## Light exposure

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Wearable light logger](https://doi.org/10.17632/c3m4tdyvfm.1) | Wearable logger of light intensity and colour for studying light's physiological and psychological effects. | light logger | unknown |  |  |

## Personal analytics

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Dogsheep](https://dogsheep.github.io) | A collection of data exporters and tools for personal analytics using SQLite and/or Datasette. |  | unknown |  |  |
