# Standards

Schemas, file formats, device profiles and validation protocols.

242 projects in 40 groups. Generated from [`data/projects/standards.jsonl`](../data/projects/standards.jsonl); to add one, see [CONTRIBUTING](../CONTRIBUTING.md). [Back to the index](../README.md).

[Validation](#validation) · [Bluetooth health services](#bluetooth-health-services) · [FIT](#fit) · [File formats](#file-formats) · [FHIR](#fhir) · [Raw signal containers](#raw-signal-containers) · [Data standards](#data-standards) · [BLE](#ble) · [IEEE](#ieee) · [Regulatory](#regulatory) · [Google](#google) · [Open mHealth](#open-mhealth) · [Apple](#apple) · [Clinical codes](#clinical-codes) · [Concept2](#concept2) · [OMOP](#omop) · [Phone health stores](#phone-health-stores) · [Unified schemas](#unified-schemas) · [WHOOP](#whoop) · [ANT](#ant) · [Empatica](#empatica) · [Garmin](#garmin) · [GPX](#gpx) · [Hevy](#hevy) · [Huawei](#huawei) · [iHealth](#ihealth) · [intervals.icu](#intervalsicu) · [Omron](#omron) · [Oura](#oura) · [PineTime / InfiniTime](#pinetime--infinitime) · [Polar](#polar) · [Samsung](#samsung) · [Sleep as Android](#sleep-as-android) · [Strava](#strava) · [Suunto](#suunto) · [Training data](#training-data) · [TrainingPeaks](#trainingpeaks) · [Ultrahuman](#ultrahuman) · [Wahoo](#wahoo) · [Withings](#withings)

## Validation

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [pingouin](https://github.com/raphaelvallat/pingouin) | General Python statistics package whose functions include Bland-Altman plots, handy for device agreement work. |  | GPL-3.0 | 1.9k | 2026-12 |
| [pyCompare](https://github.com/jaketmp/pyCompare) (quiet) | Python module for Bland-Altman plots when comparing a new measurement method with a reference. |  | MIT | 37 | 2023-07 |
| [blandr](https://github.com/deepankardatta/blandr) (quiet) | R package for Bland-Altman method comparison statistics and plots. |  | GPL-3.0 | 23 | 2024-06 |
| [sleep-trackers-performance](https://github.com/SRI-human-sleep/sleep-trackers-performance) (quiet) | R functions that run the standard sleep-tracker-versus-polysomnography analysis: agreement, epoch-by-epoch error and plots. | sleep | GPL-3.0 | 16 | 2024-01 |
| [SimplyAgree](https://github.com/arcaldwell49/SimplyAgree) | R package and jamovi module for agreement and reliability analyses, including limits of agreement and sample size. |  | GPL-3.0 | 15 | 2026-11 |
| [WearableHRV](https://github.com/Aminsinichi/wearable-hrv) (quiet) | Python package for validating wearable heart rate and HRV against a criterion device, with agreement statistics and plots. | Polar H10, Apple Watch, Garmin watches | MIT | 14 | 2024-10 |
| [CST-performance](https://github.com/SRI-human-sleep/CST-performance) (quiet) | Analysis reports from studies comparing consumer sleep trackers with reference methods such as polysomnography. | sleep | GPL-3.0 | 0 | 2022-03 |
| [AASM consumer sleep technology position](https://pmc.ncbi.nlm.nih.gov/articles/PMC5940440) | Sleep medicine society's position on consumer sleep trackers: useful for engagement, not for diagnosis, and in need of validation. | sleep | unknown |  |  |
| [ANSI/CTA-2056-A step counting](https://www.cta.tech/standards/ansicta-2056-a) | Test protocol and accuracy threshold for step counting by consumer wearables and phones. | steps | proprietary, paid |  |  |
| [ANSI/CTA-2065-A heart rate (lab)](https://www.cta.tech/standards/ansicta-2065-a) | Definitions and performance criteria for consumer tech that measures heart rate under controlled lab conditions. | heart-rate | proprietary, paid |  |  |
| [ANSI/CTA-2065.1 heart rate (real world)](https://www.cta.tech/standards/ansicta-20651) | Method for checking wearable heart rate accuracy in everyday, free-living use instead of the lab, built on the CTA-2108 framework. | heart-rate | proprietary, paid |  |  |
| [ANSI/CTA-2074 intensity metrics](https://www.cta.tech/standards/ansicta-2074-r-2025) | Definitions and measurement of the physical activity intensity metrics that consumer activity monitors report. | activity | proprietary, paid |  |  |
| [ANSI/CTA-2105 consumer cardiovascular tech](https://www.cta.tech/standards/ansicta-2105) | Best practices for consumer cardiovascular technology across prevention, screening and ongoing management. | heart-rate | proprietary, paid |  |  |
| [ANSI/CTA-2108 naturalistic validation framework](https://www.cta.tech/standards/ansicta-2108) | Framework for validating metrics from digital health tech under everyday, unconstrained conditions rather than in the lab. |  | proprietary, paid |  |  |
| [ANSI/CTA/NSF-2052.1-A sleep definitions](https://www.cta.tech/standards/ansictansf-20521-a) | Shared definitions for consumer sleep-tracking wearables, so sleep measures mean the same thing across devices. | sleep | proprietary, registration |  |  |
| [ANSI/CTA/NSF-2052.2-A sleep measurement methods](https://www.cta.tech/standards/ansictansf-20522-a) | How to measure a consumer sleep tracker's performance against a sleep-lab reference: study design, metrics and reporting. | sleep | proprietary |  |  |
| [ANSI/CTA/NSF-2052.3-A sleep performance criteria](https://www.cta.tech/standards/ctansf-20523-a) | Minimum accuracy criteria a consumer sleep tracker should meet, building on the 2052 definitions and test methods. | sleep | proprietary, paid |  |  |
| [BigIdeasLab_STEP](https://physionet.org/content/bigideaslab-step-hr-smartwatch) | Heart rate from six wearables recorded beside an ECG patch across skin tones and activities, for checking optical HR accuracy. | Apple Watch 4, Fitbit Charge 2, Garmin Vivosmart 3, Xiaomi Mi Band, Empatica E4, Biovotion Everion | proprietary, registration |  |  |
| [bpAcc](https://cran.r-project.org/package=bpAcc) | R package for statistical accuracy evaluation of blood pressure devices under the AAMI/ANSI SP10 method. | blood-pressure | GPL-2.0 |  |  |
| [CTA-2128 gait biomechanics](https://www.cta.tech/standards/cta-2128) | Covers measuring human gait biomechanics with networked wearable sensors as a physical activity measure. | accelerometer, gyroscope, activity | proprietary, paid |  |  |
| [DATAcc Core Digital Measures of Sleep](https://dimesociety.org/core-measures-sleep) | Resources for using DATAcc's agreed core set of sleep measures from digital tools. | sleep | unknown |  |  |
| [DATAcc Digital Measures: Physical Activity](https://dimesociety.org/digital-measures-physical-activity) | Strategy and resources to standardize how physical activity is measured with digital tools. | activity | unknown |  |  |
| [Digital Measures That Matter](https://dimesociety.org/digital-measures-that-matter) | Four-level process for building digital measures around what patients value most. |  | unknown |  |  |
| [DiMe Analytical Validation Library](https://dimesociety.org/analytical-validation-library) | Curated list of peer-reviewed analytical validation studies for sensor-derived measures, chosen against DATAcc criteria. |  | unknown |  |  |
| [DiMe Library of Digital Endpoints](https://dimesociety.org/library-of-digital-endpoints) | Catalogue of 600+ digital endpoints from industry-sponsored trials, downloadable as a CSV for benchmarking new endpoints. |  | unknown |  |  |
| [DiMe Library of Digital Measurement Products](https://dimesociety.org/digital-measurement-library) | Library of digital health tools and the evidence behind them, to find validated products and gaps by measure. |  | unknown |  |  |
| [DiMe validating novel digital clinical measures](https://dimesociety.org/validating-novel-digital-clinical-measures) | Resources for statisticians and developers validating new digital clinical measures in clinical research. |  | unknown |  |  |
| [Fitabase Research Library](https://www.fitabase.com/research-library) | Searchable list of published studies that used Fitbit devices, tagged by device, data type, population and study design. | Fitbit | unknown |  |  |
| [IEEE 1708 wearable cuffless blood pressure](https://standards.ieee.org/ieee/1708/7031) | Evaluation method and accuracy requirements for wearable blood pressure monitors that work without a cuff. | blood-pressure | proprietary, paid |  |  |
| [INTERLIVE: energy expenditure validation](https://link.springer.com/article/10.1007/s40279-022-01665-4) | Expert recommendations for validating energy expenditure estimates from consumer wearables and phones against criterion methods. | energy | CC-BY-4.0 |  |  |
| [INTERLIVE: heart rate validation](https://pmc.ncbi.nlm.nih.gov/articles/PMC8273688) | Expert checklist for testing consumer wearable heart rate against a reference such as ECG: conditions, sample, statistics, reporting. | heart-rate | CC-BY-NC-4.0 |  |  |
| [INTERLIVE: step count validation](https://pmc.ncbi.nlm.nih.gov/articles/PMC8273687) | Expert checklist for testing how accurately a consumer wearable or phone counts steps: protocol, reference, sample and reporting. | steps | CC-BY-4.0 |  |  |
| [INTERLIVE: VO2max validation](https://pmc.ncbi.nlm.nih.gov/articles/PMC9213394) | Meta-analysis of how well consumer wearables estimate VO2max, ending in an INTERLIVE expert statement on how to validate it. | heart-rate, activity | CC-BY-4.0 |  |  |
| [Living umbrella review of wearable accuracy](https://pmc.ncbi.nlm.nih.gov/articles/PMC11560992) | Living umbrella review of how accurately consumer wearables measure heart rate, sleep, activity and more, updated as new reviews appear. | heart-rate, sleep, activity | CC-BY-4.0 |  |  |
| [Living wearable review working files (OSF)](https://osf.io/fqvms) | Working files for the living wearable accuracy review: protocol, screening logs, extraction sheets and change logs. | heart-rate, sleep, activity | unknown |  |  |
| [Mobilise-D Technical Validation Study dataset](https://zenodo.org/records/15861907) | Lower-back IMU recordings in lab and free living with motion-capture and multi-sensor references, for validating real-world gait measures. | McRoberts MoveMonitor+, lower-back wearable, multi-sensor reference system | CC-BY-NC-ND-4.0 |  |  |
| [SCOPE-MOVE](https://zenodo.org/doi/10.5281/zenodo.18704633) | Interactive web app exploring how well wrist-accelerometer models classify 24-hour movement behaviour. | wrist accelerometer | GPL-3.0 |  |  |
| [sDHT Adoption Navigator](https://navigator.dimesociety.org) | Guide for building or adopting sensor-based digital health technologies in clinical trials for medical products. |  | unknown |  |  |
| [Sleep tracker testing framework (Menghini et al.)](https://pmc.ncbi.nlm.nih.gov/articles/PMC7879416) | Step-by-step guide to testing a sleep tracker against polysomnography, epoch by epoch and for whole-night measures. | sleep | unknown |  |  |
| [Sleep-tracker performance testing pipeline](https://zenodo.org/record/3762086) | R functions implementing a standard framework for testing consumer sleep-tracker accuracy. | consumer sleep trackers | GPL-3.0 |  |  |
| [The Playbook: digital clinical measures](https://playbook.dimesociety.org) | Shared foundation for remote monitoring and digital clinical measures across research, care and public health. |  | unknown |  |  |
| [V3 framework](https://www.nature.com/articles/s41746-020-0260-4) | Framework for judging whether a sensor-based health tool fits its purpose: verify the sensor, validate the algorithm, then validate clinically. |  | CC-BY-4.0 |  |  |
| [V3+ framework](https://www.nature.com/articles/s41746-024-01322-2) | Extends V3 with usability validation, so a wearable measure is shown to work for the people who will actually wear it. |  | CC-BY-NC-ND-4.0 |  |  |

## Bluetooth health services

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [nRF Toolbox (Android)](https://github.com/nordicsemi/Android-nRF-Toolbox) | Nordic app that talks to standard Bluetooth health and fitness services: heart rate, glucose, CGM, blood pressure and more. | heart-rate, skin-temperature, glucose, blood-pressure | BSD-3-Clause | 1.2k | 2026-12 |
| [BLE GHS client example (Philips)](https://github.com/philips-labs/BLE-GHS-Client-Example) (quiet) | Android app that receives and decodes data from a Bluetooth Generic Health Sensor peripheral. | heart-rate, ecg, spo2 | MIT | 11 | 2023-08 |
| [BLE GHS server simulator (Philips)](https://github.com/philips-labs/BLE-GHS-Server-Simulator) (quiet) | Android app that pretends to be a Generic Health Sensor so collectors can be tested. | heart-rate, ecg, spo2 | MIT | 10 | 2024-03 |
| [STM32WBA Generic Health Sensor](https://github.com/stm32-hotspot/STM32WBA-BLE-GenericHealthSensor) | ST example firmware implementing the Bluetooth Generic Health Sensor profile on STM32WBA chips. | heart-rate | unknown | 1 | 2026-05 |
| [GHS server example](https://github.com/weliem/ghs-server-example) (quiet) | Reference Generic Health Sensor peripheral implementation. | heart-rate | MIT | 0 | 2023-03 |
| [Bluetooth Blood Pressure Service](https://www.bluetooth.com/specifications/specs/blood-pressure-service-1-1-1) | Standard Bluetooth service for blood-pressure readings from cuffs. | Omron cuffs, Standard BLE BP cuffs | docs-only |  |  |
| [Bluetooth Body Composition Service](https://www.bluetooth.com/specifications/specs/body-composition-service-1-0) | Standard Bluetooth service for body fat, muscle and water from scales. | Standard BLE scales | docs-only |  |  |
| [Bluetooth Continuous Glucose Monitoring Service](https://www.bluetooth.com/specifications/specs/continuous-glucose-monitoring-service-1-0-2) | Standard Bluetooth service for CGM readings and sessions. | glucose | docs-only |  |  |
| [Bluetooth Cycling Power Service](https://www.bluetooth.com/specifications/specs/cycling-power-service-1-1) | Standard Bluetooth service for power output from bike power meters. | Bluetooth power meters | docs-only |  |  |
| [Bluetooth Cycling Speed and Cadence Service](https://www.bluetooth.com/specifications/specs/cycling-speed-and-cadence-service) | Standard Bluetooth service for wheel and crank revolutions from bike sensors. | activity | docs-only |  |  |
| [Bluetooth Elapsed Time Service](https://www.bluetooth.com/specifications/specs/elapsed-time-service) | Bluetooth service for device time and clock sync, used by Generic Health Sensor devices. |  | docs-only |  |  |
| [Bluetooth Fitness Machine Service](https://www.bluetooth.com/specifications/specs/fitness-machine-service-1-0-1) | Standard Bluetooth service for treadmills, trainers, rowers and other machines. | heart-rate, activity, energy | docs-only |  |  |
| [Bluetooth GATT Specification Supplement](https://www.bluetooth.com/specifications/gss) | Bluetooth document that defines every characteristic's binary format, including the health ones. |  | docs-only |  |  |
| [Bluetooth Generic Health Sensor Profile](https://www.bluetooth.com/specifications/specs/generic-health-sensor-profile) | Bluetooth profile describing how collectors talk to Generic Health Sensor devices. | Standard BLE health sensors | docs-only |  |  |
| [Bluetooth Generic Health Sensor Service](https://www.bluetooth.com/specifications/specs/generic-health-sensor-service) | Bluetooth service for any health sensor, carrying IEEE 11073-10206 observations including waveforms. | Standard BLE health sensors | docs-only |  |  |
| [Bluetooth Glucose Service](https://www.bluetooth.com/specifications/specs/glucose-service-1-0-1) | Standard Bluetooth service for glucose meter readings and records. | glucose | docs-only |  |  |
| [Bluetooth Health Device Profile](https://www.bluetooth.com/specifications/specs/health-device-profile-1-1) | Classic Bluetooth profile that carried IEEE 11073-20601 data before the Low Energy services. | spo2, glucose, blood-pressure, weight | docs-only |  |  |
| [Bluetooth Health Thermometer Service](https://www.bluetooth.com/specifications/specs/health-thermometer-service-1-0) | Standard Bluetooth service for body temperature readings. | Standard BLE thermometers | docs-only |  |  |
| [Bluetooth Heart Rate Service](https://www.bluetooth.com/specifications/specs/heart-rate-service-1-0) | Standard Bluetooth service for heart rate and RR intervals used by chest straps, watches and armbands. | Polar H10, Garmin HRM-Pro, Wahoo TICKR, Standard BLE HR straps | docs-only |  |  |
| [Bluetooth Insulin Delivery Service](https://www.bluetooth.com/specifications/specs/insulin-delivery-service-1-0-2) | Standard Bluetooth service for insulin pumps. | glucose | docs-only |  |  |
| [Bluetooth Location and Navigation Service](https://www.bluetooth.com/specifications/specs/location-and-navigation-service-1-0-1) | Standard Bluetooth service for position and navigation data from GPS devices. | gps | docs-only |  |  |
| [Bluetooth Physical Activity Monitor Service](https://www.bluetooth.com/specifications/specs/physical-activity-monitor-service-1-0) | Bluetooth service for activity trackers: steps, energy, sleep and activity sessions without a vendor protocol. | Standard BLE activity trackers | docs-only |  |  |
| [Bluetooth Pulse Oximeter Service](https://www.bluetooth.com/specifications/specs/pulse-oximeter-service-1-0-1) | Standard Bluetooth service for SpO2 and pulse rate, spot and continuous. | Standard BLE oximeters | docs-only |  |  |
| [Bluetooth Running Speed and Cadence Service](https://www.bluetooth.com/specifications/specs/running-speed-and-cadence-service) | Standard Bluetooth service for running speed, cadence and stride from foot pods. | steps, activity | docs-only |  |  |
| [Bluetooth specifications in development](https://www.bluetooth.com/specifications/specifications-in-development) | Bluetooth SIG list of specs being drafted, useful for spotting new health and sensor work. |  | docs-only |  |  |
| [Bluetooth User Data Service](https://www.bluetooth.com/specifications/specs/user-data-service-1-1) | Bluetooth service for user attributes (age, weight, height) that health sensors need. |  | docs-only |  |  |
| [Bluetooth Weight Scale Service](https://www.bluetooth.com/specifications/specs/weight-scale-service-1-0-1) | Standard Bluetooth service for weight and BMI from scales. | weight | docs-only |  |  |

## FIT

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [GarminTools](https://github.com/jpickup/GarminTools) | Suite of tools for creating Garmin FIT files for workouts, schedules and courses. | Garmin | GPL-3.0 | 67 | 2026-10 |
| [fit-sdk-tools](https://github.com/garmin/fit-sdk-tools) | Garmin's official FIT SDK tools, including FIT-to-CSV conversion. | Garmin watches, Garmin | unknown | 61 | 2026-12 |
| [fit-java-sdk](https://github.com/garmin/fit-java-sdk) | Garmin's official FIT SDK for Java. | Garmin watches, Garmin | unknown | 38 | 2026-12 |
| [fit-objective-c-sdk](https://github.com/garmin/fit-objective-c-sdk) | Garmin's official FIT SDK for Objective-C. | Garmin watches, Garmin | unknown | 35 | 2026-12 |
| [fit-csharp-sdk](https://github.com/garmin/fit-csharp-sdk) | Garmin's official FIT SDK for C#. | Garmin watches, Garmin | unknown | 28 | 2026-12 |
| [fit-swift-sdk](https://github.com/garmin/fit-swift-sdk) | Garmin's official FIT SDK for Swift. | Garmin watches, Garmin | unknown | 26 | 2026-12 |
| [fitplotter](https://github.com/karaul/fitplotter) | Plots and compares FIT and TKL activity files from Garmin and Suunto devices. | Garmin, Suunto | MIT | 17 | 2025-04 |
| [FIT test files](https://github.com/ThomasKuehne/FIT-test-files) | Corpus of FIT activity files for testing parser interoperability. |  | unknown | 14 | 2026-10 |
| [fit](https://github.com/lindig/fit) | Minimal OCaml library to parse Garmin FIT files. | Garmin | unknown | 11 | 2026-09 |
| [Rowing data standard](https://github.com/Rowing-Industry-Trade-Association/rowing-data-standard) | Open, vendor-neutral spec for rowing session data in Garmin FIT developer fields, still a release candidate. |  | unknown | 11 | 2026-12 |
| [FIT-to-GPX](https://github.com/jeffrey-friedl/FIT-to-GPX) (quiet) | Converts Garmin FIT files (versions 1 and 2) into GPX tracks for upload to Strava. | Garmin | MIT | 10 | 2017-05 |
| [f4r](https://github.com/jpablobr/f4r) (quiet) | Ruby library that encodes, decodes and edits FIT and ANT+ binary files. |  | MIT | 6 | 2020-12 |
| [fit-c-sdk](https://github.com/garmin/fit-c-sdk) | Garmin's official FIT SDK for C. | Garmin watches, Garmin | unknown | 5 | 2026-12 |
| [fit-cpp-sdk](https://github.com/garmin/fit-cpp-sdk) | Garmin's official FIT SDK for C++. | Garmin watches, Garmin | unknown | 3 | 2026-12 |
| [derailleur](https://crates.io/crates/derailleur) | Fast no_std Rust deserializer for Garmin's FIT file protocol. | Garmin | MIT |  |  |
| [fit](https://central.sonatype.com/artifact/com.garmin/fit) | Maven Central package of Garmin's FIT SDK for Java. | Garmin watches | unknown |  |  |
| [fit-encoder](https://crates.io/crates/fit-encoder) | no_std Rust encoder that writes Garmin FIT activity files as a stream, independent of Garmin. | Garmin | MIT OR Apache-2.0 |  |  |
| [fit-route](https://gitlab.com/nwholloway/fit-route) | Turns a GPX route into a FIT course file for Garmin devices. | Garmin | unknown |  |  |
| [fit-sdk-rust](https://crates.io/crates/fit-sdk-rust) | Pure-Rust encoder and decoder for Garmin's FIT activity file protocol. | Garmin | Apache-2.0 |  |  |
| [fitfile4j-parser](https://codeberg.org/meistermeier/fitfile4j-parser) | Java library for parsing Garmin .FIT files. | Garmin | unknown |  |  |
| [fitparse](https://crates.io/crates/fitparse) | Rust library parsing Garmin FIT activity files. | Garmin | MIT |  |  |
| [Garmin FIT file types](https://developer.garmin.com/fit/file-types) | Reference for the FIT file types (activity, monitoring, sleep, HRV and others). | Garmin watches | docs-only |  |  |
| [Garmin.FIT.Sdk](https://www.nuget.org/packages/Garmin.FIT.Sdk) | NuGet package of Garmin's FIT SDK for .NET. | Garmin watches | unknown |  |  |
| [GPX 1.1](https://www.topografix.com/gpx.asp) | Home of the GPX 1.1 schema used for GPS tracks, often extended with heart rate. | Garmin watches | docs-only |  |  |
| [pace2fit](https://codeberg.org/Solal/pace2fit) | Generates Garmin FIT workout files from a plain text description. | Garmin | unknown |  |  |
| [rusty-but-fit](https://crates.io/crates/rusty-but-fit) | Reads Garmin FIT files and writes their contents out as JSON. | Garmin | MIT |  |  |

## File formats

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [wfdb-python](https://github.com/MIT-LCP/wfdb-python) | Python package for reading, writing and processing WFDB signals and annotations. | ppg-raw, ecg, respiration | MIT | 864 | 2026-12 |
| [BIDS specification](https://github.com/bids-standard/bids-specification) | Brain Imaging Data Structure: folder and metadata conventions that now include motion and physiological recordings. | ecg, accelerometer, gyroscope, respiration | CC-BY-4.0 | 383 | 2026-12 |
| [pyEDFlib](https://github.com/holgern/pyedflib) | Python library for reading and writing EDF, EDF+ and BDF files. | ecg, eeg | BSD-3-Clause | 248 | 2026-11 |
| [FIT SDK for Python](https://github.com/garmin/fit-python-sdk) | Garmin's official Python decoder and encoder for FIT files. | Garmin watches, Garmin | proprietary | 174 | 2026-12 |
| [FIT SDK for JavaScript](https://github.com/garmin/fit-javascript-sdk) | Garmin's official JavaScript decoder and encoder for FIT files. | Garmin watches, Garmin | proprietary | 81 | 2026-12 |
| [WFDB software (C)](https://github.com/bemoody/wfdb) | Reference C library and tools for reading and writing WFDB records. | ecg | GPL-2.0 | 70 | 2026-09 |
| [NWB schema](https://github.com/NeurodataWithoutBorders/nwb-schema) | Schema of Neurodata Without Borders, an HDF5-based format for neurophysiology data and metadata. | eeg | unknown | 67 | 2026-11 |
| [phys2bids](https://github.com/physiopy/phys2bids) | Converts physiological recordings from lab systems into BIDS format. | ppg-raw, ecg, respiration | Apache-2.0 | 67 | 2026-12 |
| [edfio](https://github.com/the-siesta-group/edfio) | Fast, lightweight Python library for EDF and EDF+ files. | ecg, eeg | Apache-2.0 | 40 | 2026-10 |
| [running_skyline](https://github.com/yihong0618/running_skyline) (quiet) | Turns a running GPX track into a 3D skyline STL file for printing. | gps | MIT | 21 | 2021-04 |
| [WFDB specification](https://github.com/wfdb/wfdb-spec) | Specification of the PhysioNet WFDB format for signals and annotations such as ECG beats. | ppg-raw, ecg, respiration | MIT | 18 | 2026-12 |
| [gpxcsv](https://github.com/astrowonk/gpxcsv) | Python module that converts Garmin GPX activity files to CSV. | Garmin | MIT | 16 | 2026-10 |
| [derive.rs](https://github.com/erik/derive.rs) (quiet) | Generates heatmap images and videos from GPX tracks. | gps | MIT | 13 | 2018-01 |
| [gpx3d](https://github.com/matt-dray/gpx3d) (quiet) | R package that draws an interactive 3D chart of a workout route from a GPX file. | gps | unknown | 9 | 2021-12 |
| [maph](https://github.com/JeffIrwin/maph) (quiet) | Heat-map tool that draws fitness GPX tracks as a density map. | gps | BSD-3-Clause | 8 | 2022-02 |
| [BDF (BioSemi)](https://www.biosemi.com/faq/file_format.htm) | 24-bit variant of EDF used by BioSemi and some research wearables. | ecg, eeg | docs-only |  |  |
| [BIDS motion](https://bids-specification.readthedocs.io/en/stable/modality-specific-files/motion.html) | BIDS rules for storing motion-capture and IMU recordings with channel and tracking-system metadata. | accelerometer, gyroscope | CC-BY-4.0 |  |  |
| [BIDS physiological recordings](https://bids-specification.readthedocs.io/en/stable/modality-specific-files/physiological-recordings.html) | BIDS rules for continuous physiological recordings such as cardiac and respiratory traces. | ppg-raw, ecg, respiration | CC-BY-4.0 |  |  |
| [EDF and EDF+](https://www.edfplus.info) | European Data Format for multichannel biosignals such as EEG, ECG and polysomnography. | ecg, spo2, respiration, sleep, eeg | docs-only |  |  |
| [FIT protocol](https://developer.garmin.com/fit/protocol) | Garmin's binary file protocol for activity, health and sensor records, used by most sport watches and bike computers. | Garmin watches, Wahoo ELEMNT, Coros watches, Suunto watches, Polar watches, Garmin and 3 more | proprietary |  |  |
| [GPX 1.1](https://www.topografix.com/GPX/1/1) | XML schema for GPS tracks, routes and waypoints; heart rate rides in vendor extensions. | gps | docs-only |  |  |
| [tcx](https://crates.io/crates/tcx) | Rust reader for TCX (Garmin Training Center XML) activity files. | Garmin | MIT |  |  |
| [TCX schema](https://www8.garmin.com/xmlschemas/TrainingCenterDatabasev2.xsd) | XML schema for Garmin Training Center files, an older text format for laps, tracks and heart rate. | Garmin watches, Garmin | docs-only |  |  |

## FHIR

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [hapi-fhir](https://github.com/hapifhir/hapi-fhir) | Java API and server for HL7 FHIR. |  | Apache-2.0 | 2.5k | 2026-12 |
| [android-fhir](https://github.com/ohs-foundation/android-fhir) | Android FHIR SDK for offline-first health apps. |  | Apache-2.0 | 613 | 2026-03 |
| [kotlin-fhir](https://github.com/ohs-foundation/kotlin-fhir) | Kotlin Multiplatform implementation of the HL7 FHIR data model. |  | Apache-2.0 | 72 | 2026-11 |
| [HealthKitOnFHIR](https://github.com/StanfordBDHG/HealthKitOnFHIR) | Swift package that converts Apple HealthKit samples into FHIR Observations. | Apple Watch | MIT | 30 | 2026-12 |
| [fhir-converter](https://github.com/fhirfli/fhir-converter) (quiet) | Converter that maps health and lifestyle data, including Fitbit exports, into FHIR resources. | Fitbit | MIT | 12 | 2017-08 |
| [Open mHealth to FHIR mapping (mFHIR)](https://github.com/Healthedata1/mFHIR) (quiet) | Draft mapping of Open mHealth schemas onto FHIR resources by an HL7 contributor. | heart-rate, hrv, sleep, steps, activity | unknown | 12 | 2022-12 |
| [HealthConnectOnFHIR](https://github.com/vishnuravi/HealthConnectOnFHIR) | Converts Android Health Connect records into FHIR resources. | Health Connect | unknown | 1 | 2025-08 |
| [CardinalKit OMH-to-FHIR](https://github.com/CardinalKit/CardinalKit-OMH-to-FHIR) (quiet) | Converts Open mHealth data into HL7 FHIR resources. | heart-rate, hrv, sleep, steps, activity | unknown | 0 | 2022-04 |
| [Apple Health Records (HealthKit)](https://developer.apple.com/documentation/healthkit/accessing-health-records) | Apple docs for reading clinical FHIR records in HealthKit; they sit beside, not inside, wearable samples. | iPhone | proprietary |  |  |
| [FHIR core vital-signs profiles](https://hl7.org/fhir/R4/observation-vitalsigns.html) | Base FHIR R4 profiles and LOINC codes every vital-sign Observation must use, including heart rate and SpO2. | heart-rate, spo2, skin-temperature, respiration, blood-pressure, weight | CC0-1.0 |  |  |
| [gematik Health Device Data Transfer (HDDT)](https://gemspec.gematik.de/ig/fhir/hddt/1.0.1/index.html) | German FHIR guide that obliges medical aids and implants to hand device data to prescribed health apps: glucose, lung function, blood pressure. | glucose, blood-pressure | unknown |  |  |
| [HL7 CardX hypertension management IG](https://hl7.org/fhir/uv/cardx-htn-mng) | FHIR guide for home blood-pressure readings and hypertension care plans. | blood-pressure | CC0-1.0 |  |  |
| [HL7 CGM IG](https://hl7.org/fhir/uv/cgm) | FHIR guide for sharing continuous glucose monitor data and summary reports with clinicians. | glucose | CC0-1.0 |  |  |
| [HL7 mHealth App Data Exchange Framework](https://hl7.org/fhir/uv/mhealth-framework) | Early FHIR draft for exchanging data between mobile health apps and EHRs. |  | CC0-1.0 |  |  |
| [HL7 Personal Health Device IG](https://hl7.org/fhir/uv/phd) | FHIR guide for representing data from personal health devices (IEEE 11073 and Bluetooth) as FHIR Observations and Devices. | heart-rate, spo2, skin-temperature, glucose, blood-pressure, weight | CC0-1.0 |  |  |
| [HL7 Personal Health Record Format IG](https://hl7.org/fhir/uv/phr) | FHIR guide for a portable personal health record that a person can hold and move between systems. |  | CC0-1.0 |  |  |
| [HL7 Physical Activity IG](https://hl7.org/fhir/us/physical-activity) | US FHIR guide for exchanging physical-activity measures, prescriptions and goals between patients, devices and clinicians. | heart-rate, steps, activity | CC0-1.0 |  |  |
| [HL7 Point-of-Care Device IG](https://hl7.org/fhir/uv/pocd) | FHIR guide for mapping IEEE 11073 point-of-care device data; hospital devices, but the same modelling as wearables. | heart-rate, ecg, spo2 | CC0-1.0 |  |  |
| [HL7 Vital Signs IG](https://hl7.org/fhir/us/vitals) | US FHIR guide for vital signs beyond the core profiles, including device and measurement context. | heart-rate, spo2, skin-temperature, respiration, blood-pressure, weight | CC0-1.0 |  |  |
| [IHE Remote Patient Monitoring](https://wiki.ihe.net/index.php/Remote_Patient_Monitoring) | IHE profile for moving personal health device readings from home to clinical systems. | spo2, glucose, blood-pressure, weight | docs-only |  |  |
| [MedCom HomeCareObservation IG](http://medcomfhir.dk/ig/homecareobservation) | Danish national FHIR guide for sharing measurements taken at home by patients and care staff. | heart-rate, spo2, blood-pressure, weight | unknown |  |  |

## Raw signal containers

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Lab Streaming Layer](https://github.com/sccn/labstreaminglayer) | Network protocol and tools for streaming time-synchronised sensor data between devices, with many wearable apps. | OpenBCI, Muse | unknown | 804 | 2026-11 |
| [XDF format](https://github.com/sccn/xdf) (quiet) | Extensible Data Format for multi-stream recordings with clock offsets, written by Lab Streaming Layer recorders. | ppg-raw, ecg, accelerometer, eeg | BSD-2-Clause | 106 | 2020-12 |
| [pyxdf](https://github.com/xdf-modules/pyxdf) | Python reader for XDF multi-stream recordings. | ecg, accelerometer, eeg | BSD-2-Clause | 59 | 2026-10 |
| [GT3X file format](https://github.com/actigraph/GT3X-File-Format) (quiet) | ActiGraph's public description of its GT3X raw accelerometer file format. | ActiGraph | MIT | 27 | 2022-08 |
| [pygt3x](https://github.com/actigraph/pygt3x) | ActiGraph's Python reader for GT3X raw accelerometer files. | ActiGraph | GPL-3.0 | 18 | 2025-04 |
| [pcore_cpp](https://github.com/preventicus/pcore_cpp) | C++ library that reads, writes and validates Pcore sensor time-series files. | ppg-raw, ecg, accelerometer | BSD-3-Clause | 5 | 2026-12 |
| [pyunisens](https://github.com/Unisens/pyunisens) | Python library for reading and writing Unisens recordings. | movisens | MIT | 5 | 2026-10 |
| [pcore](https://github.com/preventicus/pcore) | Protobuf file format and compression spec for PPG, accelerometer and ECG time series. | ppg-raw, ecg, accelerometer | BSD-3-Clause | 4 | 2026-12 |
| [pcore_ts](https://github.com/preventicus/pcore_ts) | TypeScript library that reads and writes Pcore sensor time-series files. | ppg-raw, ecg, accelerometer | BSD-3-Clause | 3 | 2026-12 |
| [pcore_vsce](https://github.com/preventicus/pcore_vsce) | VS Code extension that opens and edits Pcore sensor data files as JSON. | ppg-raw, ecg, accelerometer | BSD-3-Clause | 3 | 2026-12 |
| [tsdf](https://github.com/biomarkersParkinson/tsdf) | Time Series Data Format: binary files with JSON metadata for raw wearable sensor data. | ppg-raw, accelerometer, gyroscope | Apache-2.0 | 3 | 2026-02 |
| [SensoMatrix sensocore](https://github.com/sensomatrix/sensocore) (quiet) | Attempt at a unifying data format and framework for wearable physiological sensors. | ppg-raw, ecg, accelerometer, eda | MIT | 2 | 2020-10 |
| [ndx-wearables](https://github.com/BCM-Neurosurgery/ndx-wearables) | NWB extension for storing data from human wearables alongside neural recordings. | heart-rate, ppg-raw, accelerometer, sleep | BSD-3-Clause | 0 | 2026-09 |
| [Unisens](https://www.unisens.org) | Open format for multi-sensor recordings: XML header with CSV or binary signal files, used by movisens devices. | movisens | unknown |  |  |

## Data standards

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [OMOP Common Data Model](https://github.com/OHDSI/CommonDataModel) | OHDSI's common model for observational health data; wearable data has no dedicated convention and goes in measurement tables. |  | unknown | 1.1k | 2026-10 |
| [ANSI/CTA-2124 iCGM consumer use](https://www.cta.tech/standards/cta-2124) | Design requirements for consumer apps built on integrated continuous glucose monitor data for general wellness. | glucose | proprietary, paid |  |  |
| [ANSI/CTA-2134 women's health technologies](https://www.cta.tech/standards/cta-2134) | Requirements for inclusive design, data practices and security in digital health technology for women's health. | cycle | proprietary, paid |  |  |
| [CDISC DHT Portal](https://www.cdisc.org/kb/dht) | CDISC and DiMe resources for fitting wearable and other DHT data into clinical trial data standards, with example datasets. |  | unknown |  |  |
| [CTA-2093-A health data reporting formats](https://www.cta.tech/standards/health-data-reporting-format-best-practices) | Best practices for formats used to report health, fitness and wellness data. |  | proprietary, paid |  |  |
| [DiMe Sensor Data Integrations toolkits](https://dimesociety.org/access-resources/sensor-data-integrations/resource-catalog) | Four DiMe toolkits for using sensor data in care and research: data architecture, standards landscape, implementation and readiness. |  | unknown |  |  |
| [Fundamental Sleep Measures minimum viable standard](https://research.google/pubs/a-joint-academic-industry-data-architecture-specification-of-fundamental-sleep-measures-for-wearable-consumer-health-trackers) | Academic-industry spec giving shared meanings, metadata and quality flags for sleep measures from consumer trackers. | sleep | paid |  |  |
| [ITU-T H.810 personal connected health guidelines](https://www.itu.int/rec/T-REC-H.810) | Free ITU-T interoperability design guidelines for personal connected health devices and services, from the Continua work. |  | docs-only |  |  |
| [Mobilise-D data standardization procedure](https://www.nature.com/articles/s41597-023-01930-9) | Procedure and common format for storing wearable gait data alongside gold-standard references, from the Mobilise-D consortium. | accelerometer, gyroscope, activity | CC-BY-4.0 |  |  |
| [NIMH: standards for wearable data and metadata](https://www.nimh.nih.gov/funding/grant-writing-and-application-process/concept-clearances/2024/establishing-standards-for-data-and-metadata-from-wearable-devices) | NIMH plan to fund standards for wearable data and collection metadata, stating no meaningful standards exist yet. |  | docs-only |  |  |
| [Open mHealth](http://www.openmhealth.org) | Open source health data integration tools. |  | unknown |  |  |
| [Samsung Health Data SDK data types](https://developer.samsung.com/health/data/overview.html) | Samsung's list of readable health data types, from heart rate and SpO2 to sleep, skin temperature and blood glucose. | Galaxy Watch4, Galaxy Ring, Galaxy Watch | proprietary, application |  |  |

## BLE

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Bluetooth Blood Pressure Profile 1.1.1](https://www.bluetooth.com/specifications/specs/blood-pressure-profile-1-1-1) | Bluetooth SIG Blood Pressure Profile. | Standard BLE BP cuffs | docs-only |  |  |
| [Bluetooth Cycling Speed And Cadence Service 1.0](https://www.bluetooth.com/specifications/specs/cycling-speed-and-cadence-service-1-0) | Bluetooth SIG Cycling Speed and Cadence Service. | Bluetooth cadence sensors | docs-only |  |  |
| [Bluetooth Fitness Machine Service 1.0](https://www.bluetooth.com/specifications/specs/fitness-machine-service-1-0) | Bluetooth SIG Fitness Machine Service (FTMS) for treadmills, bikes, rowers and cross-trainers. | FTMS treadmills, FTMS bikes, FTMS rowers | docs-only |  |  |
| [Bluetooth GATT Specification Supplement](https://www.bluetooth.com/specifications/specs/gatt-specification-supplement) | Bluetooth SIG GATT Specification Supplement defining the data formats of every standard health characteristic. | Standard BLE health sensors | docs-only |  |  |
| [Bluetooth Health Thermometer Profile 1.0](https://www.bluetooth.com/specifications/specs/health-thermometer-profile-1-0) | Bluetooth SIG Health Thermometer Profile. | Standard BLE thermometers | docs-only |  |  |
| [Bluetooth Physical Activity Monitor Profile 1.0](https://www.bluetooth.com/specifications/specs/physical-activity-monitor-profile-1-0) | Bluetooth SIG Physical Activity Monitor Profile. | Standard BLE activity trackers | docs-only |  |  |
| [Bluetooth Pulse Oximeter Profile 1.0](https://www.bluetooth.com/specifications/specs/pulse-oximeter-profile-1-0) | Bluetooth SIG Pulse Oximeter Profile. | Standard BLE oximeters | docs-only |  |  |
| [Bluetooth Running Speed And Cadence Service 1.0](https://www.bluetooth.com/specifications/specs/running-speed-and-cadence-service-1-0) | Bluetooth SIG Running Speed and Cadence Service for foot pods and some watches. | Bluetooth foot pods | docs-only |  |  |
| [Bluetooth User Data Service 1.0](https://www.bluetooth.com/specifications/specs/user-data-service-1-0) | Bluetooth SIG User Data Service that stores a user's profile (age, height) on health devices such as scales. | Standard BLE scales | docs-only |  |  |
| [Bluetooth Weight Scale Profile 1.0](https://www.bluetooth.com/specifications/specs/weight-scale-profile-1-0) | Bluetooth SIG Weight Scale Profile. | Standard BLE scales | docs-only |  |  |
| [Bluetooth Weight Scale Service 1.0](https://www.bluetooth.com/specifications/specs/weight-scale-service-1-0) | Bluetooth SIG Weight Scale Service. | Standard BLE scales | docs-only |  |  |

## IEEE

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Antidote](https://github.com/signove/antidote) (quiet) | Open-source IEEE 11073-20601 stack for talking to personal health devices. | spo2, glucose, blood-pressure, weight | unknown | 51 | 2021-05 |
| [IEEE 11073 Personal Health Device working group](https://sagroups.ieee.org/11073/phd-wg) | Working group for the IEEE 11073 personal health device family: the 20601 protocol, the 10206 model and per-device specializations. |  | docs-only |  |  |
| [IEEE 11073-10406 basic ECG](https://standards.ieee.org/ieee/11073-10406/6848) | Device specialization defining how basic ECG devices report their data. | ecg | proprietary, paid |  |  |
| [IEEE 11073-10441 cardiovascular fitness and activity monitor](https://standards.ieee.org/ieee/11073-10441/7503) | Device specialization defining how cardiovascular fitness and activity monitors report their data. | heart-rate, activity | proprietary, paid |  |  |
| [IEEE 11073-20601 personal health device protocol](https://standards.ieee.org/ieee/11073-20601/10857) | Core IEEE exchange protocol that personal health devices such as cuffs, scales and oximeters use to talk to a phone or hub. |  | proprietary, paid |  |  |
| [IEEE 1752 working group](https://sagroups.ieee.org/1752) | IEEE group that standardises Open mHealth schemas; 1752.1 covers sleep and activity, 1752.2 covers cardiovascular and respiratory data. | heart-rate, hrv, spo2, respiration, sleep, steps and 2 more | docs-only |  |  |
| [IEEE 1752.1 Open mHealth schemas](https://opensource.ieee.org/omh/1752) | IEEE 1752.1 Open mHealth schemas for mobile health metadata, sleep and physical activity, in IEEE's open-source GitLab. | sleep, steps, activity | Apache-2.0 |  |  |
| [IEEE 360 wearable consumer electronic devices](https://standards.ieee.org/ieee/360/6244) | Overview, terms and categories for wearable consumer electronics, and the architecture for a family of wearable standards. |  | proprietary, paid |  |  |
| [IEEE P1752.2 Open mHealth schemas (draft)](https://opensource.ieee.org/omh/1752-2) | Draft next set of Open mHealth schemas: sleep, activity, environment and survey schemas with sample data and a validator. | sleep, activity | Apache-2.0 |  |  |
| [IEEE/ISO 11073-10206 ACOM](https://standards.ieee.org/ieee/11073-10206/11702) | Transport-independent information model for personal health device data; the model behind Bluetooth's Generic Health Sensor. |  | proprietary, paid |  |  |
| [IEEE/UL 2933 clinical IoT interoperability (TIPPSS)](https://standards.ieee.org/ieee/2933/7592) | Framework for trust, identity, privacy, protection, safety and security in clinical IoT devices and wearables that share data. |  | proprietary, paid |  |  |

## Regulatory

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [EMA draft opinion: PROactive (COPD)](https://www.ema.europa.eu/en/documents/scientific-guideline/draft-qualification-opinion-proactive-chronic-obstructive-pulmonary-disease-copd_en.pdf) | EMA draft opinion on PROactive tools, which pair a questionnaire with activity monitor data to measure physical activity in COPD. | activity | docs-only |  |  |
| [EMA letter of support: Mobilise-D mobility outcomes](https://www.ema.europa.eu/en/documents/other/letter-support-mobilise-d-digital-mobility-outcomes-monitoring-biomarkers_en.pdf) | EMA letter backing further work on Mobilise-D's wearable-derived digital mobility outcomes as monitoring biomarkers. | accelerometer, activity | docs-only |  |  |
| [EMA opinion: SV95C primary endpoint (Duchenne)](https://www.ema.europa.eu/en/documents/scientific-guideline/qualification-opinion-stride-velocity-95th-centile-primary-endpoint-studies-ambulatory-duchenne_en.pdf) | EMA opinion qualifying stride velocity 95th centile, measured by a wearable, as a primary endpoint in ambulatory Duchenne trials. | accelerometer, activity | docs-only |  |  |
| [EMA opinion: SV95C secondary endpoint (Duchenne)](https://www.ema.europa.eu/en/documents/scientific-guideline/qualification-opinion-stride-velocity-95th-centile-secondary-endpoint-duchenne-muscular-dystrophy-measured-valid-and-suitable-wearable-device_en.pdf) | EMA opinion qualifying wearable-measured stride velocity 95th centile as a secondary endpoint in Duchenne trials. | accelerometer, activity | docs-only |  |  |
| [Evolving regulatory perspectives on DHTs](https://www.nature.com/articles/s41746-023-00790-2) | Four case studies of how EU device and medicine rules apply to digital health tools used across drug development. |  | CC-BY-4.0 |  |  |
| [FDA DHTs for drug development](https://www.fda.gov/science-research/science-and-research-special-topics/digital-health-technologies-dhts-drug-development) | FDA hub for its digital health technology work in drug development: framework, guidances and related activities. |  | docs-only |  |  |
| [FDA general wellness policy](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/general-wellness-policy-low-risk-devices) | FDA policy on which low-risk wellness products, many fitness wearables among them, it does not regulate as medical devices. |  | docs-only |  |  |
| [FDA guidance: DHTs for remote data acquisition](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/digital-health-technologies-remote-data-acquisition-clinical-investigations) | FDA guidance on using wearables and other digital health tools to collect data remotely in clinical investigations. |  | docs-only |  |  |
| [FDA MDDT summary: Apple AFib History Feature](https://www.fda.gov/media/178230/download) | FDA summary of evidence for qualifying Apple Watch's AFib History feature as a tool for measuring AFib burden. | Apple Watch | docs-only |  |  |
| [FDA Medical Device Development Tools (MDDT)](https://www.fda.gov/medical-devices/medical-device-development-tools-mddt) | FDA program that qualifies tools, digital ones included, so device makers can reuse them in regulatory submissions. |  | docs-only |  |  |

## Google

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Android Health Connect](https://developer.android.com/health-and-fitness/health-connect) | Android Health Connect: on-phone store and permissioned API through which Android apps read and write health records from many wearables. | Pixel Watch, Galaxy Watch, Fitbit Charge 6 | docs-only |  |  |
| [Fitbit Device API accelerometer](https://dev.fitbit.com/build/reference/device-api/accelerometer) | Fitbit OS Device API accelerometer reference: on-watch apps can read raw accelerometer samples on Fitbit OS watches. | Fitbit Sense, Fitbit Versa 3, Fitbit Versa 2 | docs-only, registration |  |  |
| [Fitbit Web API](https://dev.fitbit.com/build/reference/web-api) | Fitbit Web API reference, including intraday heart rate, steps and HRV for personal apps. | Fitbit Charge 6, Fitbit Sense 2, Fitbit Versa 4, Fitbit Inspire 3, Pixel Watch | docs-only, registration |  |  |
| [Google Health API](https://developers.google.com/health) | Google Health API, the successor to the Fitbit Web API: OAuth access to Fitbit and Pixel Watch activity, sleep, heart rate and other data. | Fitbit Charge 6, Fitbit Sense 2, Fitbit Inspire 3, Pixel Watch, Fitbit Air | docs-only, registration |  |  |
| [Wear OS Health Services](https://developer.android.com/health-and-fitness/health-services) | Wear OS Health Services: on-watch API for live heart rate, exercise metrics and passive data on Wear OS watches. | Pixel Watch, Galaxy Watch4 | docs-only |  |  |

## Open mHealth

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Open mHealth schemas](https://github.com/openmhealth/schemas) | JSON schemas for common health data points (heart rate, steps, sleep, blood pressure) that became the basis of IEEE 1752.1. | heart-rate, hrv, spo2, sleep, steps, activity and 3 more | Apache-2.0 | 82 | 2026-08 |
| [CARP Open mHealth schemas (Dart)](https://github.com/carp-dk/openmhealth_schemas) | Dart implementation of the Open mHealth schemas used by CARP Mobile Sensing. | heart-rate, hrv, sleep, steps, activity | MIT | 7 | 2026-11 |
| [OMHModels](https://github.com/StanfordBDHG/OMHModels) | Swift types for Open mHealth and IEEE 1752 schemas. | heart-rate, hrv, sleep, steps, activity | MIT | 5 | 2026-11 |
| [HealthKitOnOMH](https://github.com/StanfordBDHG/HealthKitOnOMH) | Converts Apple HealthKit samples into Open mHealth data points. | Apple Watch | MIT | 3 | 2026-11 |

## Apple

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Apple HealthKit](https://developer.apple.com/documentation/healthkit) | Apple's HealthKit framework documentation: on-device read and write of Health records on iPhone and Apple Watch, with per-type user permission. | Apple Watch | proprietary |  |  |
| [Apple HealthKit](https://developer.apple.com/documentation/healthkit/hkelectrocardiogram) | HealthKit's electrocardiogram type: the Apple Watch ECG app's single-lead voltage samples readable by permitted apps. | Apple Watch Series 4+ | proprietary |  |  |

## Clinical codes

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [LOINC search via NLM Clinical Tables](https://clinicaltables.nlm.nih.gov) | Free NLM search API for LOINC codes, handy for mapping wearable measures like steps, heart rate, HRV, SpO2 and sleep duration. | heart-rate, hrv, spo2, respiration, sleep, steps | unknown |  |  |
| [SNOMED CT at NLM](https://www.nlm.nih.gov/healthit/snomedct/index.html) | US home for SNOMED CT clinical terms, available to UMLS licensees for coding conditions and findings. |  | proprietary, registration |  |  |

## Concept2

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Concept2 Logbook API](https://log.concept2.com/developers/documentation) | Concept2 Logbook API documentation for rowing, ski and bike workouts including stroke data. | Concept2 PM5 | docs-only, registration |  |  |
| [Concept2 software development (PM5 interfaces)](https://www.concept2.com/support/software-development) | Concept2's page for developers, including the PM5 Bluetooth and USB interface definitions. | Concept2 PM5 | docs-only |  |  |

## OMOP

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [samsung-omop-etl](https://github.com/twoonex/samsung-omop-etl) | ETL that turns Samsung Health Stack wearable data into OMOP CDM 5.4 tables. | Samsung Galaxy Watch | Apache-2.0 | 0 | 2026-03 |
| [HL7 FHIR-to-OMOP IG](https://hl7.org/fhir/uv/omop) | Guide for moving FHIR data, including device Observations, into the OMOP common data model. |  | CC0-1.0 |  |  |

## Phone health stores

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Health Connect data types](https://developer.android.com/health-and-fitness/guides/health-connect/plan/data-types) | Android Health Connect catalogue of record types, the shared schema for Android wearable apps. | Health Connect | proprietary |  |  |
| [HealthKit data types](https://developer.apple.com/documentation/healthkit/data-types) | Apple's catalogue of HealthKit sample types, the de facto schema for Apple Watch data. | Apple Watch, iPhone | proprietary |  |  |

## Unified schemas

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [RADAR-base schemas](https://github.com/RADAR-base/RADAR-Schemas) | Avro schemas for every RADAR-base data topic, including raw Empatica, Faros and phone sensor streams. | Empatica E4, Bittium Faros, Fitbit, Garmin, Oura | Apache-2.0 | 15 | 2026-12 |
| [sleep-diary-formats](https://github.com/andrew-sayers/sleep-diary-formats) (quiet) | Descriptions of the export formats of many sleep-tracking apps. | sleep | MIT | 3 | 2021-06 |

## WHOOP

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [whoop-api-spec](https://github.com/pelo-tech/whoop-api-spec) (quiet) | Unofficial OpenAPI description of WHOOP's private app API. | WHOOP 4.0 | unknown | 23 | 2022-01 |
| [WHOOP Developer Platform API](https://developer.whoop.com/api) | Official WHOOP Developer API reference: OAuth endpoints for cycles, recovery, sleep, workouts and body measurements as daily summaries. | WHOOP 4.0, WHOOP 5.0, WHOOP MG | docs-only, registration |  |  |

## ANT

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [ANT+ developer program](https://developer.garmin.com/ant-program) | ANT+ developer site with device profiles (heart rate, power, speed and cadence, fitness equipment) and ANT-FS file transfer. | Garmin HRM-Pro, ANT+ heart-rate straps, ANT+ power meters | docs-only, registration |  |  |

## Empatica

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [empatica.github.io](https://github.com/empatica/empatica.github.io) | Empatica's documentation site source, covering research data access for EmbracePlus raw data files. | Empatica EmbracePlus, Empatica E4 | unknown | 12 | 2025-02 |

## Garmin

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Garmin Connect Developer Program](https://developer.garmin.com/gc-developer-program/overview) | Garmin Connect Developer Program overview, now with a Personal tier (your own API key, pull access) alongside Business and Enterprise partner tiers. | Garmin watches, Garmin Edge, Garmin Index scale | docs-only, registration |  |  |

## GPX

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [gpxpy](https://github.com/tkrajina/gpxpy) | Python GPX parser and generator. | gps | Apache-2.0 | 1.1k | 2026-11 |

## Hevy

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Hevy API](https://developers.hevy.com/docs) | Hevy public API documentation for workouts and routines (Hevy Pro accounts). | Hevy | docs-only, paid |  |  |

## Huawei

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Huawei Health Kit](https://developer.huawei.com/consumer/en/hms/huaweihealth) | Huawei Health Kit: app and cloud APIs for reading Huawei Health data such as steps, heart rate, sleep and SpO2 with user consent. | Huawei Watch GT 5, Huawei Watch 4, Huawei Band 9 | proprietary, application |  |  |

## iHealth

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [iHealth developer portal](https://developer.ihealthlabs.com) | iHealth developer portal for its device SDKs and cloud API (blood pressure, scales, oximeters, glucose). | iHealth cuffs, iHealth scales, iHealth oximeters | docs-only, registration |  |  |

## intervals.icu

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [intervals.icu API](https://intervals.icu/api-docs.html) | intervals.icu API reference: activities, wellness (HRV, sleep, weight) and FIT downloads with a personal API key. | Garmin watches, Oura Gen 3, WHOOP 4.0 | docs-only, registration |  |  |

## Omron

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [OMRON connect digital health](https://www.digitalhealth.omronconnect.com) | Omron's digital-health partner site for the OMRON connect platform and its APIs. | Omron cuffs | docs-only, application |  |  |

## Oura

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Oura API v2](https://cloud.ouraring.com/v2/docs) | Official Oura API v2 reference: OAuth2 endpoints for sleep, readiness, activity, heart rate, SpO2, stress, workouts and ring configuration. | Oura Gen 3, Oura Ring 4 | docs-only, registration |  |  |

## PineTime / InfiniTime

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [InfiniTime Motion Service spec](https://github.com/InfiniTimeOrg/InfiniTime/blob/main/doc/MotionService.md) | BLE service definition for reading step count and raw X/Y/Z accelerometer values from a PineTime running InfiniTime. | PineTime | GPL-3.0 |  |  |

## Polar

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Polar AccessLink API](https://www.polar.com/accesslink-api) | Polar AccessLink API v3 reference: OAuth access to Polar Flow exercises (FIT/TCX/GPX), daily activity, sleep, Nightly Recharge and continuous heart rate. | Polar watches, Polar Loop, Polar H10 | docs-only, registration |  |  |

## Samsung

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Samsung Health SDK for Android](https://developer.samsung.com/health/android/overview.html) | Samsung Health SDK for Android, the older phone SDK for reading Samsung Health data. | Galaxy Watch | proprietary, registration |  |  |

## Sleep as Android

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Sleep as Android automation](https://sleep.urbandroid.org/docs/services/automation.html) | Sleep as Android's automation docs: broadcast intents and webhooks that expose sleep tracking events to other apps. | Wear OS watches, Garmin watches | docs-only |  |  |

## Strava

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Strava API v3](https://developers.strava.com) | Strava API v3 documentation: OAuth access to activities, laps and streams (heart rate, power, GPS) synced from many wearables. | Garmin watches, Wahoo ELEMNT, Apple Watch | docs-only, registration |  |  |

## Suunto

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Suunto API Zone](https://apizone.suunto.com) | Suunto API Zone: partner API for workouts (FIT), daily activity and sleep from the Suunto app. | Suunto Race, Suunto Vertical, Suunto 9 | docs-only, application |  |  |

## Training data

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [ath](https://github.com/mwhitham/ath) | Open local-first file format for an athlete's training and recovery data for AI agents. | heart-rate, hrv, activity | MIT | 3 | 2026-12 |

## TrainingPeaks

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [TrainingPeaks API](https://developers.trainingpeaks.com) | TrainingPeaks partner API documentation for workouts and metrics. | Garmin watches, Wahoo ELEMNT | docs-only, application |  |  |

## Ultrahuman

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Ultrahuman Partner API docs](https://vision.ultrahuman.com/developer-docs) | Ultrahuman's developer documentation for the Partner API, which returns daily ring metrics for users who authorise an approved app. | Ultrahuman Ring Air | docs-only, registration |  |  |

## Wahoo

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Wahoo Cloud API](https://developers.wahooligan.com) | Wahoo Cloud API documentation for workouts and FIT files from Wahoo devices and apps. | Wahoo ELEMNT, Wahoo KICKR, Wahoo TICKR | docs-only, registration |  |  |

## Withings

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Withings Public Health Data API](https://developer.withings.com/api-reference) | Withings' OAuth API for weight, blood pressure, sleep, activity, temperature and ECG recordings (Heart v2) returned as signal samples. | Withings ScanWatch, Withings ScanWatch 2, Withings Body+, Withings Body Scan, Withings BPM Connect, Withings Sleep Analyzer | docs-only, registration |  |  |
