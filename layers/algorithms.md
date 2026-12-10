# Algorithms

Signal processing and analysis code, grouped by the signal it works on.

749 projects in 36 groups. Generated from [`data/projects/algorithms.jsonl`](../data/projects/algorithms.jsonl); to add one, see [CONTRIBUTING](../CONTRIBUTING.md). [Back to the index](../README.md).

[Accelerometry and physical activity](#accelerometry-and-physical-activity) · [Heart rate variability](#heart-rate-variability) · [Sleep](#sleep) · [ECG and beat detection](#ecg-and-beat-detection) · [Gait and mobility](#gait-and-mobility) · [Biosignal toolkits](#biosignal-toolkits) · [PPG and pulse rate](#ppg-and-pulse-rate) · [rPPG](#rppg) · [Activity recognition](#activity-recognition) · [Energy, fitness and training load](#energy-fitness-and-training-load) · [Blood pressure from PPG](#blood-pressure-from-ppg) · [Circadian rhythm and regularity](#circadian-rhythm-and-regularity) · [EDA and stress](#eda-and-stress) · [CGM glucose analytics](#cgm-glucose-analytics) · [Signal quality](#signal-quality) · [On-device and embedded](#on-device-and-embedded) · [Data preparation and sync](#data-preparation-and-sync) · [AF and arrhythmia](#af-and-arrhythmia) · [SpO2 and sleep apnoea](#spo2-and-sleep-apnoea) · [Step counting](#step-counting) · [Respiration](#respiration) · [Temperature, cycle and illness](#temperature-cycle-and-illness) · [Readiness, recovery and strain scores](#readiness-recovery-and-strain-scores) · [Falls and seizures](#falls-and-seizures) · [EMG](#emg) · [Gesture and behaviour detection](#gesture-and-behaviour-detection) · [Gadgetbridge database](#gadgetbridge-database) · [Aggregation](#aggregation) · [Biofeedback](#biofeedback) · [EEG](#eeg) · [Empatica](#empatica) · [Mood](#mood) · [Polar](#polar) · [Samsung](#samsung) · [Study data](#study-data) · [Xiaomi](#xiaomi)

## Accelerometry and physical activity

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [biobankAccelerometerAnalysis](https://github.com/OxWearables/biobankAccelerometerAnalysis) | Oxford pipeline that turns raw wrist accelerometer data into wear time, activity intensity and behaviour estimates, as used for UK Biobank. | Axivity AX3, GENEActiv, ActiGraph | unknown | 255 | 2025-11 |
| [pyActigraphy](https://github.com/ghammad/pyActigraphy) | Python package for actigraphy: reading many device formats, rest-activity rhythm metrics, sleep scoring (Cole-Kripke, Sadeh, others) and masking. | ActiGraph, Actiwatch, Axivity AX3, GENEActiv | GPL-3.0 | 170 | 2026-10 |
| [GGIR](https://github.com/wadpac/GGIR) | R package that turns raw wrist or hip accelerometer files into calibrated activity, sleep, non-wear and circadian summaries per day and person. | ActiGraph, Axivity AX3, GENEActiv | Apache-2.0 | 152 | 2026-12 |
| [scikit-digital-health](https://github.com/pfizer-opensource/scikit-digital-health) | Python package for inertial wearable data: reading, wear detection, activity, gait, sit-to-stand and sleep endpoints in pipelines. | GENEActiv, Axivity AX3, ActiGraph | MIT | 114 | 2026-11 |
| [UltraInertialPoser](https://github.com/eth-siplab/UltraInertialPoser) | Inertial motion capture and pose estimation from sparse IMUs. | accelerometer, gyroscope | MIT | 100 | 2025-05 |
| [sensormotion](https://github.com/thesimonho/sensormotion) | Python package for human motion data: physical activity counts, gait and step detection from accelerometry. | accelerometer, steps, activity | MIT | 94 | 2025-05 |
| [HumanInertialPose](https://github.com/ManuelPalermo/HumanInertialPose) (quiet) | Whole-body human pose estimation by fusing IMU and magnetometer sensors. | accelerometer, gyroscope | MIT | 76 | 2022-02 |
| [bioslam](https://github.com/tmcg0/bioslam) (quiet) | IMU-based skeletal pose estimation in C++. | accelerometer, gyroscope | MIT | 53 | 2023-12 |
| [agcounts](https://github.com/actigraph/agcounts) | Python implementation of the ActiGraph activity counts algorithm from raw acceleration, published by the vendor. | ActiGraph | GPL-3.0 | 46 | 2025-03 |
| [actigraph.sleepr](https://github.com/dipetkov/actigraph.sleepr) | R package detecting sleep (Sadeh, Cole-Kripke) and non-wear (Troiano, Choi) periods in ActiGraph count data. | ActiGraph | unknown | 37 | 2026-11 |
| [actipy](https://github.com/OxWearables/actipy) | Python toolkit to read and preprocess raw accelerometer files: calibration, non-wear detection, resampling and filtering. | Axivity AX3, GENEActiv, ActiGraph | unknown | 34 | 2026-12 |
| [ActigraphCounts](https://github.com/jbrond/ActigraphCounts) | Python code that generates ActiGraph-style counts from raw acceleration recorded by other monitors. | accelerometer, activity | unknown | 31 | 2025-08 |
| [read.gt3x](https://github.com/THLfi/read.gt3x) | R package to parse ActiGraph .gt3x files into raw acceleration. | ActiGraph | unknown | 23 | 2026-10 |
| [wristpy](https://github.com/childmindresearch/wristpy) | Python package for wrist accelerometer processing: calibration, non-wear, activity metrics and sleep windows. | ActiGraph, GENEActiv | LGPL-2.1 | 21 | 2026-12 |
| [pampro](https://github.com/Thomite/pampro) (quiet) | Python physical activity monitor processing: calibration, non-wear and summary statistics for large studies. | GENEActiv, Axivity AX3, ActiGraph | unknown | 20 | 2021-05 |
| [ActiPASS](https://github.com/Ergo-Tools/ActiPASS) | MATLAB tool for thigh-worn accelerometers that classifies posture and activity types for occupational and population studies. | Axivity AX3, SENS | unknown | 16 | 2026-12 |
| [actverse](https://github.com/danielvartan/actverse) | R package to process, visualise and analyse actigraphy data. | accelerometer, sleep, activity | GPL-3.0 | 16 | 2025-11 |
| [AGread](https://github.com/paulhibbing/AGread) (quiet) | R package that reads many ActiGraph file types, including IMU data. | ActiGraph | unknown | 16 | 2022-09 |
| [DISPEL](https://github.com/newcastleuniversity/DISPEL) (quiet) | Python library standardising extraction of sensor-derived measures from smartphone and wearable assessments. | accelerometer, gyroscope | MIT | 15 | 2023-12 |
| [DeepPostures](https://github.com/ADALabUCSD/DeepPostures) | Deep-learning models classifying sitting, standing and stepping from hip-worn accelerometry. | ActiGraph | Apache-2.0 | 14 | 2026-11 |
| [MIMSunit](https://github.com/mHealth-Research-Group/MIMSunit) | R package for MIMS units, a device-independent summary of raw acceleration that harmonises data across brands and sampling rates. | accelerometer, activity | unknown | 14 | 2026-05 |
| [AccelerometerRepository](https://github.com/clevengerkimberly/AccelerometerRepository) (quiet) | Repository collecting published methods for estimating physical activity or energy expenditure from accelerometers. | accelerometer, activity, energy | unknown | 13 | 2023-01 |
| [agcounts](https://github.com/bhelsel/agcounts) | R package computing ActiGraph counts from raw accelerometer data (also on CRAN). | ActiGraph | unknown | 12 | 2026-10 |
| [ActiGraph-ActiWave-Analysis](https://github.com/shaheen-syed/ActiGraph-ActiWave-Analysis) (quiet) | Python code comparing raw and epoch non-wear algorithms using ActiGraph and ActiWave recordings. | ActiGraph | unknown | 11 | 2020-08 |
| [hsmm4acc](https://github.com/wadpac/hsmm4acc) (quiet) | Hidden semi-Markov models for detecting behaviour segments in wearable movement data. | accelerometer, activity | Apache-2.0 | 11 | 2019-09 |
| [nhanesaccel](https://github.com/vandomed/nhanesaccel) (quiet) | R package for processing NHANES 2003-2006 accelerometer counts into activity variables. | ActiGraph | GPL-3.0 | 11 | 2020-07 |
| [Sleep-Wake-Classification](https://github.com/actigraph/Sleep-Wake-Classification) (quiet) | Analysis code comparing sleep-wake scoring algorithms on ActiGraph data. | ActiGraph | MIT | 11 | 2023-01 |
| [python-uos-activpal](https://github.com/R-Broadley/python-uos-activpal) (quiet) | Python package that reads and analyses activPAL3 accelerometer activity files. | activPAL3 | GPL-2.0 | 9 | 2018-08 |
| [interpretablePA](https://github.com/FSchwendinger/interpretablePA) | Shiny app to interpret cut-point-free accelerometer metrics such as intensity gradient and MX values. | accelerometer, activity | GPL-3.0 | 8 | 2026-11 |
| [accelerometry](https://github.com/vandomed/accelerometry) (quiet) | R functions for processing minute-level accelerometer counts: wear time, bouts and intensity. | ActiGraph | GPL-3.0 | 7 | 2018-12 |
| [ActiMotus](https://github.com/motus-nfa/ActiMotus) | Source code of the Motus system for thigh-worn accelerometer activity classification. | accelerometer, activity | BSD-3-Clause | 7 | 2025-08 |
| [chms](https://github.com/StatCan/chms) | Statistics Canada processing methods for ActiGraph wGT3X-BT data from the Canadian Health Measures Survey (CRAN). | ActiGraph | unknown | 7 | 2026-11 |
| [CNN-Non-Wear-Time-Algorithm](https://github.com/shaheen-syed/CNN-Non-Wear-Time-Algorithm) (quiet) | CNN that detects non-wear time in raw accelerometer data. | ActiGraph | unknown | 7 | 2024-02 |
| [padaco](https://github.com/informaton/padaco) | MATLAB app for exploring accelerometer activity and sleep patterns across large cohorts. | ActiGraph | unknown | 7 | 2026-09 |
| [actigraphy](https://github.com/junruidi/actigraphy) (quiet) | R feature extraction from minute-level actigraphy data. | accelerometer, activity | GPL-3.0 | 6 | 2019-09 |
| [ActivityIndex](https://github.com/javybai/ActivityIndex) (quiet) | R package computing the Activity Index summary from raw accelerometry (CRAN). | accelerometer, activity | unknown | 6 | 2021-02 |
| [GGIRread](https://github.com/wadpac/GGIRread) | R readers for raw accelerometer binary files (Axivity .cwa, GENEActiv .bin, ActiGraph and others), used by GGIR. | Axivity AX3, GENEActiv, ActiGraph | Apache-2.0 | 6 | 2026-11 |
| [paat](https://github.com/Trybnetic/paat) | Python toolbox for hip-worn raw acceleration: non-wear, time in bed, sleep and activity intensity. | ActiGraph | MIT | 6 | 2025-07 |
| [ActiGlobe](https://github.com/cwy20030/ActiGlobe) | R package pre-processing longitudinal actigraphy recordings. | accelerometer, sleep | AGPL-3.0 | 5 | 2026-07 |
| [Actigraphy](https://github.com/pliphd/Actigraphy) | MATLAB app streamlining actigraphy analysis. | accelerometer, activity | MIT | 5 | 2026-10 |
| [activityCounts](https://github.com/walkabillylab/activityCounts) | R package computing ActiLife-style counts from raw acceleration. | ActiGraph | GPL-3.0 | 5 | 2025-04 |
| [OS_Actigraphy_Toolbox](https://github.com/cliffordlab/OS_Actigraphy_Toolbox) (quiet) | MATLAB toolbox for open-source actigraphy, including an efficient embedded sleep-wake classifier. | accelerometer, sleep | BSD-3-Clause | 5 | 2020-12 |
| [actfast](https://github.com/childmindresearch/actfast) | Fast Rust-backed reader for actigraphy files (ActiGraph .gt3x, GENEActiv .bin) with Python bindings. | ActiGraph, GENEActiv | MIT | 4 | 2026-05 |
| [actilifecounts](https://github.com/jhmigueles/actilifecounts) (quiet) | R package deriving ActiGraph activity counts from raw acceleration (CRAN). | ActiGraph | unknown | 4 | 2023-03 |
| [activAnalyzer](https://github.com/pydemull/activAnalyzer) | R Shiny app analysing ActiGraph data and scoring the PROactive physical activity instruments for COPD. | ActiGraph | GPL-3.0 | 4 | 2025-03 |
| [nimbaldetach](https://github.com/nimbal/nimbaldetach) (quiet) | DETACH algorithm detecting non-wear from raw acceleration plus device temperature. | GENEActiv | MIT | 4 | 2024-01 |
| [pampro](https://github.com/MRC-Epid/pampro) (quiet) | Python physical activity monitor processing for GENEActiv, Axivity and ActiGraph files: calibration, non-wear, summaries. | GENEActiv, Axivity AX3, ActiGraph | GPL-3.0 | 4 | 2024-11 |
| [pyfew](https://github.com/OxWearables/pyfew) (quiet) | Lightweight feature extractor for windows of wearable accelerometer data. | accelerometer | MIT | 4 | 2021-12 |
| [Sojourn](https://github.com/paulhibbing/Sojourn) | R implementation of the Sojourn methods for classifying activity bouts from ActiGraph data. | ActiGraph | unknown | 4 | 2025-11 |
| [acc](https://github.com/github-js/acc) (quiet) | Source of the acc R package for processing and exploring accelerometer data. | ActiGraph | GPL-2.0 | 3 | 2024-05 |
| [cicada-develop](https://github.com/rickwassing/cicada-develop) | MATLAB software for analysing actigraphy and other wearable data, including sleep and light. | GENEActiv | unknown | 3 | 2026-02 |
| [imu-weartime](https://github.com/DMegaritis/imu-weartime) | Wear-time detection library for wearable IMUs. | accelerometer | Apache-2.0 | 3 | 2026-06 |
| [tu7-acceleration-sleep-wake-classification](https://github.com/Trybnetic/tu7-acceleration-sleep-wake-classification) (quiet) | Supporting code for sleep/wake discrimination from hip-worn raw acceleration. | ActiGraph | unknown | 3 | 2022-02 |
| [mMARCH.AC](https://github.com/WeiGuoNIMH/mMARCH.AC) (quiet) | R package processing accelerometry with GGIR for the mMARCH consortium: quality control and features. | accelerometer, sleep, activity | GPL-3.0 | 2 | 2023-07 |
| [noctsleepy](https://github.com/childmindresearch/noctsleepy) | Pipeline for nocturnal sleep metrics from already processed wrist accelerometer data. | accelerometer, sleep | LGPL-2.1 | 2 | 2026-12 |
| [Nonwear](https://github.com/MA-QUT/Nonwear) (quiet) | Sample code for non-wear detection with a decision-fusion algorithm. | accelerometer | unknown | 2 | 2023-03 |
| [walkboutr](https://github.com/rwalkbout/walkboutr) | R package generating walk bouts from GPS and accelerometry. | accelerometer, steps, gps | BSD-3-Clause | 2 | 2025-08 |
| [automatic_tib_supporting_code](https://github.com/Trybnetic/automatic_tib_supporting_code) | Supporting code for automatic time-in-bed detection from hip accelerometers in large studies. | ActiGraph | MIT | 1 | 2025-05 |
| [cardiac-prep](https://github.com/OxWearables/cardiac-prep) | Preprocessing toolkit for ECG and accelerometry from wearable cardiac monitors. | ecg, accelerometer | unknown | 1 | 2026-09 |
| [PAutilities](https://github.com/paulhibbing/PAutilities) | R utilities for physical activity research: bout detection, transition analysis and equations. | accelerometer, activity | GPL-3.0 | 1 | 2026-03 |
| [qc_diagnostics](https://github.com/MRC-Epid/qc_diagnostics) (quiet) | Standalone quality check script for Axivity AX3 or GENEActiv files. | Axivity AX3, GENEActiv | GPL-3.0 | 1 | 2024-11 |
| [swan](https://github.com/muschellij2/swan) | R port of SWaN, which labels wrist accelerometer data as sleep-wear, wake-wear or non-wear. | accelerometer, sleep | GPL-3.0 | 1 | 2026-01 |
| [actibase](https://github.com/jhuwit/actibase) | R package of baseline functions for actigraphy processing. | accelerometer | GPL-3.0 | 0 | 2026-11 |
| [actimetrics](https://github.com/jhuwit/actimetrics) | R package computing activity metrics from actigraphy. | accelerometer, activity | GPL-3.0 | 0 | 2026-11 |
| [actiread](https://github.com/jhuwit/actiread) | R package reading actigraphy files from several research devices. | accelerometer | GPL-3.0 | 0 | 2026-11 |
| [axivity-outdoor-light](https://github.com/OxWearables/axivity-outdoor-light) | Analysis of outdoor light exposure from the light sensor on Axivity AX3 devices. | Axivity AX3 | unknown | 0 | 2025-03 |
| [HMMpa](https://github.com/bips-hb/HMMpa) | R package analysing accelerometer counts with hidden Markov models to set intensity cut-points. | accelerometer, activity | GPL-2.0-or-later | 0 | 2025-02 |
| [mapnhanespa](https://github.com/jhuwit/mapnhanespa) | R package mapping physical activity summaries to NHANES quantiles. | accelerometer, activity | MIT | 0 | 2026-11 |
| [rester](https://github.com/jhuwit/rester) | R package estimating sleep stages and respiratory events from wrist accelerometry. | accelerometer, respiration, sleep | GPL-3.0 | 0 | 2026-10 |
| [weartime](https://github.com/jhuwit/weartime) | R package estimating wear time from accelerometer data with several published algorithms. | accelerometer | GPL-3.0 | 0 | 2025-03 |
| [acc](https://cran.r-project.org/package=acc) | R package processing uni- and tri-axial accelerometer data into summaries, plots and simulations. | accelerometer, activity | GPL-2.0 |  |  |
| [acc supplementary code](https://codeocean.com/capsule/4784632/tree/v1) | Example code for the acc R package that processes and analyses accelerometer recordings. | accelerometer | unknown |  |  |
| [actibase](https://cran.r-project.org/package=actibase) | Baseline R functions for actigraphy and activity processing, meant to be extended by overlay packages. | accelerometer | GPL-3.0 |  |  |
| [actilifecounts](https://cran.r-project.org/package=actilifecounts) | Generates activity counts from raw accelerometer data of any brand, ported from the agcounts Python package. | accelerometer, activity | LGPL-3.0 |  |  |
| [actimetrics](https://cran.r-project.org/package=actimetrics) | R package calibrating and summarising actigraphy into activity counts, steps and sleep measures. | accelerometer, sleep, steps, activity | GPL-3.0 |  |  |
| [activAnalyzer](https://joss.theoj.org/papers/10.21105/joss.04741) | R Shiny app that analyzes ActiGraph accelerometer data and runs PROactive COPD instruments. | accelerometer, activity | CC-BY-4.0 |  |  |
| [activAnalyzer](https://zenodo.org/record/7384191) | R Shiny app analysing daily hip-worn ActiGraph accelerometer recordings from .agd files and exporting summaries. | ActiGraph | GPL-3.0 |  |  |
| [ActivityIndex](https://cran.r-project.org/package=ActivityIndex) | R package computing the Activity Index from raw GT3X+ accelerometry. | GT3X+ | GPL-3.0 |  |  |
| [activPAL](https://cran.r-project.org/web/packages/activPAL/index.html) | R package processing activPAL event files into posture and stepping summaries. | activPAL | GPL-3.0 |  |  |
| [ACTman](https://bio.tools/ACTman) | Automated preprocessing and analysis of actigraphy data with a reusable software library. | accelerometer, activity | unknown |  |  |
| [agcounts](https://cran.r-project.org/package=agcounts) | R package calculating ActiGraph counts from triaxial accelerometer axes. | ActiGraph | MIT |  |  |
| [chms](https://cran.r-project.org/package=chms) | R package processing ActiGraph wGT3X-BT accelerometer data with the Canadian Health Measures Survey workflow. | ActiGraph wGT3X-BT | MIT |  |  |
| [GENEAclassify](https://cran.r-project.org/web/packages/GENEAclassify/index.html) | R package segmenting and classifying GENEActiv accelerometer data into activities. | GENEActiv | GPL-2.0-or-later |  |  |
| [GENEAcore](https://cran.r-project.org/web/packages/GENEAcore/index.html) | R package for GENEActiv preprocessing: calibration, non-wear and event segmentation. | GENEActiv | GPL-3.0-or-later |  |  |
| [GGIR](https://bio.tools/ggir) | R package deriving 24-hour movement metrics and sleep measures from accelerometer data. | accelerometer, sleep, activity | unknown |  |  |
| [impactr](https://cran.r-project.org/web/packages/impactr/index.html) | R package predicting mechanical loading (ground reaction forces) from raw accelerometry. | accelerometer | MIT |  |  |
| [impactr](https://zenodo.org/record/5035523) | R package processing raw accelerometer data for mechanical loading. | accelerometer | MIT |  |  |
| [millenniumcohort-acc](https://zenodo.org/record/1045208) | Processing pipeline for GENEActiv accelerometer data from the Millennium Cohort adolescent study. | GENEActiv | unknown |  |  |
| [mMARCH.AC](https://cran.r-project.org/package=mMARCH.AC) | R package running GGIR accelerometer processing for the mMARCH research consortium studies. | accelerometer | GPL-3.0 |  |  |
| [OS Actigraphy Toolbox](https://zenodo.org/record/4287769) | MATLAB software preprocessing raw accelerometer data and extracting rest-activity and circadian metrics. | accelerometer, sleep, activity | unknown |  |  |
| [PASenseWear R package](https://doi.org/10.32614/cran.package.pasensewear) | R package summarising daily physical activity from SenseWear armband accelerometer data. | SenseWear | unknown |  |  |
| [pawacc](https://cran.r-project.org/web/packages/pawacc/index.html) | R package for physical activity analysis with accelerometers. | accelerometer, activity | GPL-2.0-or-later |  |  |
| [PhysActBedRest](https://cran.r-project.org/package=PhysActBedRest) | R package marking bedrest periods in ActiGraph count data from free-living recordings. | ActiGraph | GPL-3.0 |  |  |
| [PhysActBedRest](https://cran.r-project.org/web/packages/PhysActBedRest/index.html) | R package marking bedrest periods in ActiGraph count data. | ActiGraph | GPL-3.0-or-later |  |  |
| [PhysicalActivity](https://cran.r-project.org/package=PhysicalActivity) | R package classifying monitor wear and non-wear time in accelerometer data and plotting it. | accelerometer, activity | GPL-3.0 |  |  |
| [PhysicalActivity](https://cran.r-project.org/web/packages/PhysicalActivity/index.html) | R package processing accelerometer counts: wear-time validation and activity summaries. | ActiGraph | GPL-3.0-or-later |  |  |
| [PhysicalActivity R package](https://doi.org/10.32614/cran.package.physicalactivity) | R package processing accelerometer data to measure physical activity. | accelerometer, activity | unknown |  |  |
| [pyActigraphy](https://bio.tools/pyactigraphy) | Python package for visualising and analysing actigraphy data. | accelerometer, activity | unknown |  |  |
| [Sojourn](https://cran.r-project.org/package=Sojourn) | R package applying Sojourn methods to process ActiGraph accelerometer data. | ActiGraph | GPL-3.0 |  |  |
| [wristpy](https://joss.theoj.org/papers/10.21105/joss.08637) | Python processing of wrist-worn accelerometer data for activity and sleep detection. | accelerometer, sleep, activity | CC-BY-4.0 |  |  |
| [zeitR](https://zenodo.org/doi/10.5281/zenodo.21315925) | R package parsing and analysing actigraphy data. | accelerometer, sleep, activity | MIT |  |  |

## Heart rate variability

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [hrv-analysis](https://github.com/Aura-healthcare/hrv-analysis) | Python package that cleans RR-interval series and computes time, frequency, geometric and nonlinear HRV indices. | hrv | GPL-3.0 | 467 | 2026-11 |
| [antropy](https://github.com/raphaelvallat/antropy) | Python package of entropy and fractal-dimension measures (sample entropy, DFA, Higuchi) for physiological time series. | hrv, eeg | BSD-3-Clause | 387 | 2026-12 |
| [pyhrv](https://github.com/PGomes92/pyhrv) | Python HRV toolbox: time, frequency and nonlinear indices from NN intervals or ECG, with plots and reports. | hrv, ecg | BSD-3-Clause | 343 | 2026-06 |
| [hrv](https://github.com/rhenanbartels/hrv) (quiet) | Small Python package for HRV time and frequency domain indices from RR intervals, with filtering and plotting. | hrv | BSD-3-Clause | 213 | 2024-06 |
| [EntropyHub](https://github.com/MattWillFlood/EntropyHub) | Toolkit of entropy measures (sample, fuzzy, multiscale and more) for Python, MATLAB and Julia, often used on RR series. | hrv | Apache-2.0 | 190 | 2026-12 |
| [OpenHRV](https://github.com/JanCBrammer/OpenHRV) | Desktop app for live HRV biofeedback from a Bluetooth ECG chest strap, with breathing pacer and running HRV estimate. | Polar H10, Standard BLE HR straps | LGPL-2.1 | 185 | 2026-06 |
| [HRVAS](https://github.com/jramshur/HRVAS) | MATLAB GUI for HRV analysis: preprocessing, ectopic beat handling, time, frequency, time-frequency and nonlinear indices. | hrv | unknown | 169 | 2026-01 |
| [MFDFA](https://github.com/LRydin/MFDFA) (quiet) | Python implementation of multifractal detrended fluctuation analysis, usable for DFA alpha1 and related HRV scaling exponents. | hrv | MIT | 166 | 2022-08 |
| [fathon](https://github.com/stfbnc/fathon) | Fast Python/Cython package for DFA, multifractal DFA and detrended cross-correlation of time series such as RR intervals. | hrv | GPL-3.0 | 136 | 2026-09 |
| [systole](https://github.com/embodied-computation-group/systole) | Python package for PPG and ECG peak detection, interactive beat correction, artefact handling and HRV, aimed at psychophysiology. | heart-rate, hrv, ppg-raw, ecg | Apache-2.0 | 96 | 2026-10 |
| [HRV](https://github.com/MarcusVollmer/HRV) (quiet) | MATLAB HRV toolbox with relative RR intervals, artefact filtering and a browser-based HRV app. | hrv | MIT | 90 | 2020-11 |
| [mhrv](https://github.com/physiozoo/mhrv) (quiet) | MATLAB toolbox computing HRV indices from ECG or RR intervals, with species-specific presets; engine behind PhysioZoo. | hrv, ecg | GPL-3.0 | 86 | 2023-11 |
| [ArduPi-ECG](https://github.com/ferdavid1/ArduPi-ECG) (quiet) | Full HRV analysis of an Arduino pulse sensor in Python. | hrv, ppg-raw | unknown | 65 | 2017-06 |
| [physiozoo](https://github.com/physiozoo/physiozoo) (quiet) | GUI platform for HRV analysis of human and animal ECG, with peak detection, annotation and quality marking. | hrv, ecg | GPL-3.0 | 42 | 2024-01 |
| [heartrate-monitor](https://github.com/miyosuda/heartrate-monitor) (quiet) | HRV analysis tool to detect autonomic nerve state. | hrv | unknown | 38 | 2021-03 |
| [Polar-HRV-data-analysis](https://github.com/iitis/Polar-HRV-data-analysis) (quiet) | Python library for analysing RR-interval recordings from Polar devices: cleaning, HRV indices and plots. | Polar H10 | GPL-3.0 | 16 | 2024-04 |
| [HRnV-Calc](https://github.com/nliulab/HRnV-Calc) | MATLAB software for heart rate n-variability and standard HRV from ECG, with QRS detection via the PhysioNet toolbox. | hrv, ecg | AGPL-3.0 | 14 | 2025-07 |
| [hrv-lib](https://github.com/HRVBand/hrv-lib) (quiet) | Library computing HRV statistics, including the Baevsky stress index and LF/HF ratio. | hrv | Apache-2.0 | 14 | 2021-05 |
| [hrvtoolkit](https://github.com/arthurkuhn/hrvtoolkit) (quiet) | MATLAB toolbox for HRV analysis on ECG signals with QRS detection and standard indices. | hrv, ecg | GPL-3.0 | 14 | 2019-05 |
| [KARDIA](https://github.com/perakakis/KARDIA) (quiet) | MATLAB interface for HRV analysis and phasic cardiac responses to events, aimed at psychophysiology experiments. | hrv | GPL-3.0 | 13 | 2023-02 |
| [kubios](https://github.com/PGomes92/kubios) (quiet) | Python helpers that export NN/RR series in Kubios HRV format and read Kubios result reports back in. | hrv | BSD-3-Clause | 13 | 2019-01 |
| [OS_HRV](https://github.com/apinzone/OS_HRV) | Open-source ECG HRV analysis in Python: R-peak detection, RMSSD, LF/HF and Poincare plots. | hrv, ecg | MIT | 12 | 2026-11 |
| [cardio-rs](https://github.com/bgallois/cardio-rs) | Rust crate computing HRV indices from ECG or PPG beat series, with WebAssembly bindings. | hrv, ppg-raw, ecg | MIT | 9 | 2025-03 |
| [CardioPy](https://github.com/CardioPy/CardioPy) (quiet) | Python HRV toolkit for long single-lead ECG recordings, with peak detection, artefact review and time/frequency indices. | hrv, ecg | BSD-3-Clause | 8 | 2022-07 |
| [Aerobic_Threshold_Estimation_from_DFA_Alpha1](https://github.com/pgalko/Aerobic_Threshold_Estimation_from_DFA_Alpha1) (quiet) | Python script that finds the heart rate where DFA alpha1 crosses 0.75 in workout RR data, as an aerobic threshold estimate. | Polar H10 | MIT | 7 | 2023-03 |
| [flutter_hrv](https://github.com/Open-HRV/flutter_hrv) (quiet) | Flutter/Dart library for HRV calculations from RR intervals inside mobile apps. | hrv | Apache-2.0 | 7 | 2023-04 |
| [hrv-correction](https://github.com/sokolmarek/hrv-correction) (archived) | MATLAB implementation of RR-interval artefact correction for HRV time series. | hrv | MIT | 7 | 2022-03 |
| [parseHRV](https://github.com/bale-go/parseHRV) (quiet) | R scripts parsing and plotting HRV change from Elite HRV and heart-rate-monitor exports. | Elite HRV | GPL-3.0 | 7 | 2021-01 |
| [research-project](https://github.com/JanBancerewicz/research-project) | Research code for AI-based HRV analysis from ECG and smartphone PPG, tied to a 2026 published study. | hrv, ppg-raw, ecg | MIT | 7 | 2026-01 |
| [PRSA](https://github.com/MassimoWRivolta/PRSA) (quiet) | MATLAB implementation of phase-rectified signal averaging for heart rate variability features. | hrv | MIT | 6 | 2023-08 |
| [RRational](https://github.com/saiko-psych/RRational) | Free Python HRV toolkit for RR-interval data from wearables and lab devices. | hrv | Apache-2.0 | 6 | 2026-11 |
| [Spectral_HRV](https://github.com/roytalman/Spectral_HRV) (quiet) | MATLAB code that computes frequency-domain heart rate variability measures. | hrv | unknown | 6 | 2017-06 |
| [ARTiiFACT](https://github.com/tobias-kaufmann/ARTiiFACT) (quiet) | Tool for detecting and correcting artefacts in inter-beat intervals and running HRV analysis. | hrv | unknown | 5 | 2021-11 |
| [dfa](https://github.com/deemeetree/dfa) | JavaScript port of detrended fluctuation analysis for HRV scaling exponents in the browser or Node. | hrv | unknown | 5 | 2026-11 |
| [FluctuationAnalysis.jl](https://github.com/MartinuzziFrancesco/FluctuationAnalysis.jl) | Julia package for DFA, multifractal DFA and detrended cross-correlation of time series. | hrv | MIT | 5 | 2026-10 |
| [Resting-Heart-Rate](https://github.com/DigitalBiomarkerDiscoveryPipeline/Resting-Heart-Rate) (quiet) | R code estimating resting heart rate from wearable heart-rate and step data. | heart-rate, steps | unknown | 5 | 2020-08 |
| [fast_hrv](https://github.com/omrylcn/fast_hrv) | Rust library for ECG cleaning, R-peak detection, artefact correction, signal quality and HRV, designed to match NeuroKit2. | hrv, ecg | unknown | 4 | 2026-11 |
| [HeartRateVariability.jl](https://github.com/LiScI-Lab/HeartRateVariability.jl) (quiet) | Julia package computing time, frequency and nonlinear HRV indices from RR intervals. | hrv | MIT | 4 | 2020-10 |
| [hrv_preprocessing](https://github.com/naim-adapt-lab/hrv_preprocessing) | Python artefact correction for RR intervals recorded with the Polar H10. | Polar H10 | unknown | 4 | 2025-08 |
| [ihr](https://github.com/IrinaStatsLab/ihr) | R package for summarising heart rate from wearables, with nonwear handling and day-level metrics. | Fitbit | GPL-3.0 | 4 | 2026-03 |
| [Open-HRV-SDK](https://github.com/Open-HRV/Open-HRV-SDK) (quiet) | SDK for running the Open HRV pipeline on recorded RR data. | hrv | GPL-3.0 | 4 | 2024-03 |
| [RHRT](https://github.com/VBlesius/RHRT) | R package that finds premature beats in RR series and computes heart rate turbulence indices. | hrv | GPL-2.0 | 4 | 2024-12 |
| [EasieRR](https://github.com/KatrinaRosenberger/EasieRR) (quiet) | MATLAB tool for IBI extraction and time-domain and nonlinear HRV analysis. | hrv, ecg | unknown | 3 | 2020-08 |
| [hrkit](https://github.com/josedab/hrkit) | TypeScript SDK for BLE heart rate sensors that adds HRV, zones, TRIMP and VO2max estimates on top of the stream. | heart-rate, hrv, energy | MIT | 3 | 2026-07 |
| [HRV-detrend](https://github.com/LucaCerina/HRV-detrend) (quiet) | MATLAB implementation of the smoothness-priors detrending of RR series by Tarvainen et al. 2002. | hrv | Apache-2.0 | 3 | 2019-05 |
| [hrv-algos](https://github.com/mat-kie/hrv-algos) | Rust collection of HRV algorithms: RR preprocessing, time and frequency indices, nonlinear measures. | hrv | MIT | 2 | 2024-12 |
| [DBDP-Autonomic](https://github.com/DigitalBiomarkerDiscoveryPipeline/DBDP-Autonomic) | DBDP notebooks for autonomic (heart rate and HRV) features from wearable data. | heart-rate, hrv | unknown | 0 | 2025-10 |
| [activity](https://physionet.org/content/activity) | PhysioNet code estimating physical activity level from instantaneous heart rate. | heart-rate, activity | ODC-By-1.0 |  |  |
| [dfa](https://physionet.org/content/dfa) | PhysioNet reference implementation of detrended fluctuation analysis. | hrv | ODC-By-1.0 |  |  |
| [heart-rate-fragmentation-code](https://physionet.org/content/heart-rate-fragmentation-code) | PhysioNet software computing heart rate fragmentation indices from RR intervals. | hrv | GPL-3.0-only |  |  |
| [mpp](https://physionet.org/content/mpp) | PhysioNet code for multiscale Poincare plots of heartbeat dynamics. | hrv | ODC-By-1.0 |  |  |
| [mse](https://physionet.org/content/mse) | PhysioNet reference implementation of multiscale entropy for heartbeat interval series. | hrv | ODC-By-1.0 |  |  |
| [multifractal](https://physionet.org/content/multifractal) | PhysioNet software for multifractal analysis of time series such as heartbeat intervals. | hrv | ODC-By-1.0 |  |  |
| [Open Wearables Resilience Score](https://github.com/the-momentum/open-wearables/blob/main/backend/app/algorithms/resilience.py) | Overnight HRV stability score (HRV coefficient of variation) computed from raw biometric data in Open Wearables. | hrv | MIT |  |  |
| [PhysioNet Cardiovascular Signal Toolbox](https://physionet.org/content/pcst/1.0.0) | Open-source MATLAB toolbox with evidence-based algorithms for calculating heart rate variability. | hrv | ODC-By-1.0 |  |  |
| [pnnx](https://physionet.org/content/pnnx) | PhysioNet software computing the pNNx family of time-domain HRV statistics. | hrv | ODC-By-1.0 |  |  |
| [pNNx](https://physionet.org/content/pnnx/1.0.0) | Time-domain HRV software that tests a range of pNN50 thresholds to separate populations. | hrv | ODC-By-1.0 |  |  |
| [Puka breath and HRV software](https://physionet.org/content/puka/1.0.0) | Software that computes HRV, respiratory sinus arrhythmia and breath variables from ECG and strain-gauge respiration data. | hrv, ecg, respiration | ODC-By-1.0 |  |  |
| [RHRV](https://cran.r-project.org/web/packages/RHRV/index.html) | R package for HRV analysis of ECG-derived beat series: filtering, time, frequency and nonlinear indices. | hrv, ecg | GPL-2.0-only |  |  |
| [sampen](https://physionet.org/content/sampen) | PhysioNet code estimating sample entropy of a time series. | hrv | ODC-By-1.0 |  |  |
| [tidyrhrv](https://cran.r-project.org/web/packages/tidyrhrv/index.html) | R package to read, iteratively filter and analyse multiple ECG/RR datasets with HRV indices. | hrv, ecg | MIT |  |  |

## Sleep

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [yasa](https://github.com/raphaelvallat/yasa) | Python package for sleep staging and analysis; its automatic stager also accepts ECG/heart features alongside EEG. | ecg, sleep, eeg | BSD-3-Clause | 605 | 2026-10 |
| [U-Time](https://github.com/perslev/U-Time) | Fully convolutional network for time-series segmentation used for U-Time and U-Sleep sleep staging; code and training. | sleep, eeg | MIT | 324 | 2026-06 |
| [sleep_classifiers](https://github.com/ojwalch/sleep_classifiers) | Classifies sleep/wake and stages from Apple Watch acceleration and heart rate, with the study pipeline and features. | Apple Watch | unknown | 229 | 2026-10 |
| [sleepecg](https://github.com/cbrnr/sleepecg) | Python package for fast heartbeat detection and sleep staging from ECG, with pretrained classifiers. | heart-rate, ecg, sleep | BSD-3-Clause | 144 | 2026-12 |
| [AutoSleepScorer](https://github.com/skjerns/AutoSleepScorer) | Python package for sleep-stage classification. | sleep, eeg | AGPL-3.0 | 113 | 2025-09 |
| [sleeppy](https://github.com/elyiorgos/sleeppy) (quiet) | Python package that finds sleep windows and sleep/wake in raw wrist accelerometry from GENEActiv-type devices. | GENEActiv | MIT | 68 | 2023-07 |
| [asleep](https://github.com/OxWearables/asleep) | Python sleep classifier for raw wrist accelerometry: non-wear, sleep window and sleep stage estimates with pretrained weights. | Axivity AX3, ActiGraph, GENEActiv | unknown | 63 | 2026-10 |
| [Sundararajan-SleepClassification-2021](https://github.com/wadpac/Sundararajan-SleepClassification-2021) (quiet) | Random-forest sleep/wake and sleep stage classifier for raw wrist accelerometry, with training and evaluation code. | GENEActiv | Apache-2.0 | 55 | 2022-07 |
| [quantified-sleep](https://github.com/gianlucatruda/quantified-sleep) (quiet) | Machine learning for n-of-1 sleep studies. | sleep | GPL-3.0 | 51 | 2021-05 |
| [SleepStagePrediction](https://github.com/MADSOLSEN/SleepStagePrediction) (quiet) | Deep-learning sleep stage prediction from wearable PPG and accelerometry with trained models. | ppg-raw, accelerometer, sleep | unknown | 51 | 2024-06 |
| [multimodal_sleep_stage_benchmark](https://github.com/bzhai/multimodal_sleep_stage_benchmark) (quiet) | Benchmark of sleep stage classifiers using actigraphy and heart rate from MESA, comparing modalities and models. | ActiGraph | MIT | 43 | 2021-10 |
| [wav2sleep](https://github.com/joncarter1/wav2sleep) | Single model that stages sleep from any mix of ECG, PPG and respiratory signals, trained across PSG cohorts. | ppg-raw, ecg, respiration, sleep | MIT | 42 | 2026-07 |
| [HypnosPy](https://github.com/HypnosPy/HypnosPy) (quiet) | Device-agnostic Python package for sleep and circadian analysis from wearable accelerometry and heart rate. | heart-rate, accelerometer, sleep | unknown | 39 | 2023-03 |
| [ecg-sleep-staging](https://github.com/adammj/ecg-sleep-staging) | ECG-only sleep staging model and code, reported to match expert scorers on large PSG cohorts. | ecg, sleep | AGPL-3.0 | 34 | 2026-03 |
| [physioex](https://github.com/guidogagl/physioex) | PyTorch library for explainable sleep staging from physiological signals, with standard datasets and models. | ecg, sleep, eeg | MIT | 34 | 2026-12 |
| [sleepkit](https://github.com/AmbiqAI/sleepkit) | Python framework for training and deploying sleep staging and apnea models on tiny edge processors. | Ambiq Apollo | BSD-3-Clause | 33 | 2026-10 |
| [sleep-analysis](https://github.com/tuchandra/sleep-analysis) (quiet) | Python analysis of one person's Fitbit sleep data. | Fitbit | MIT | 32 | 2018-01 |
| [Ubi-SleepNet](https://github.com/bzhai/Ubi-SleepNet) | Deep-learning three-stage sleep classifier from wrist movement and heart rate, evaluated on the Apple Watch Sleep-Accel data and MESA. | Apple Watch | MIT | 31 | 2026-12 |
| [ecg_respiration_sleep_staging](https://github.com/bdsp-core/ecg_respiration_sleep_staging) (quiet) | Sleep staging from ECG and respiration signals with deep learning, from the Brain Data Science Platform group. | ecg, respiration, sleep | MIT | 28 | 2022-12 |
| [sleep_analysis](https://github.com/mad-lab-fau/sleep_analysis) | Python package for sleep analysis from IMU and radar recordings: sleep/wake detection and sleep endpoints. | accelerometer, sleep | MIT | 28 | 2025-04 |
| [sleep_awake_benchmark](https://github.com/qcri/sleep_awake_benchmark) (quiet) | Benchmark of classic and machine-learning sleep/wake algorithms on large actigraphy data (MESA), with code. | ActiGraph | unknown | 28 | 2020-04 |
| [CountingSheepPSG](https://github.com/stuartfogel/CountingSheepPSG) | EEGLAB-compatible software for manual sleep scoring. | sleep, eeg | unknown | 25 | 2026-12 |
| [eegFloss](https://github.com/Niloy333/eegFloss) | Python package that finds artifacts in sleep EEG and rates data usability. | sleep, eeg | MIT | 20 | 2026-11 |
| [SleepStaging](https://github.com/zifanjiang/SleepStaging) (quiet) | Sleep staging from single-lead ECG with deep learning, with training scripts. | ecg, sleep | unknown | 15 | 2019-04 |
| [WatchSleepNet_public](https://github.com/WillKeWang/WatchSleepNet_public) | Sleep staging network from wrist-like IBI signals, pretrained on large PSG cohorts and transferred to watch data. | Empatica E4 (DREAMT) | MIT | 13 | 2026-04 |
| [hmmacc](https://github.com/xinyue-L/hmmacc) (quiet) | R code fitting a hidden Markov model to accelerometer activity counts to label sleep and wake without training data. | accelerometer, sleep | unknown | 12 | 2022-06 |
| [sleep_stage_ppg](https://github.com/deakin-deep-dreamer/sleep_stage_ppg) (quiet) | Sleep stage classification from PPG with deep learning, with training code. | ppg-raw, sleep | GPL-3.0 | 10 | 2022-05 |
| [actitect](https://github.com/bozeklab/actitect) | Python package for general-purpose actigraphy analysis: preprocessing, rest/activity and sleep features from raw accelerometry. | accelerometer, sleep, activity | unknown | 9 | 2026-08 |
| [Apple Watch sleep-stage classifier](https://github.com/Crone1/Sleep-Classification) (quiet) | Classifies sleep stages from a subject's Apple Watch data with tsfresh features, in a Colab notebook. | Apple Watch | unknown | 8 | 2021-01 |
| [InsightSleepNet](https://github.com/BorumNam/InsightSleepNet) (quiet) | Deep network for sleep staging from continuous PPG, with training code. | ppg-raw, sleep | unknown | 8 | 2023-12 |
| [Sleep](https://github.com/DigitalBiomarkerDiscoveryPipeline/Sleep) (quiet) | DBDP notebooks computing sleep metrics from wearable sleep/wake and heart-rate data. | heart-rate, sleep | unknown | 7 | 2022-10 |
| [smart-sleep](https://github.com/rynoV/smart-sleep) (quiet) | Machine-learning code using Fitbit data to suggest ways to improve sleep. | Fitbit | unknown | 5 | 2023-01 |
| [whitehall-acc-spt-detection-eval](https://github.com/wadpac/whitehall-acc-spt-detection-eval) (archived) | Code evaluating the GGIR heuristic for sleep period time detection without a diary on Whitehall II accelerometry. | GENEActiv | Apache-2.0 | 5 | 2019-03 |
| [CircaCP](https://github.com/ShanshanChen-Biostat/CircaCP) (quiet) | Generic sleep-wake cycle detector for actigraphy using change-point detection on circadian activity; also on CRAN. | accelerometer, sleep | GPL-3.0 | 4 | 2024-06 |
| [dpsleep](https://github.com/dptools/dpsleep) (quiet) | MATLAB pipeline for sleep and rest-activity estimates from long-term raw wrist accelerometry in deep-phenotyping studies. | GENEActiv | unknown | 4 | 2024-04 |
| [PulseStages](https://github.com/alien2003/PulseStages) | Android app estimating sleep stages from OHealth two-minute heart-rate data in Health Connect. | OPPO Watch | WTFPL | 4 | 2026-12 |
| [Sleep-detection-and-HRV-analysis](https://github.com/marcellosicbaldi/Sleep-detection-and-HRV-analysis) (quiet) | MATLAB implementation of a sleep detection algorithm with HRV analysis during sleep from wearable data. | hrv, accelerometer, sleep | Apache-2.0 | 4 | 2022-06 |
| [Actigraphy](https://github.com/CyclotronResearchCentre/Actigraphy) (quiet) | MATLAB toolbox for automatic actigraphy analysis: rest/sleep periods, non-wear and activity summaries. | accelerometer, sleep | GPL-2.0 | 3 | 2015-09 |
| [actigraphy-scripts](https://github.com/ojwalch/actigraphy-scripts) (quiet) | Scripts that process wrist actigraphy into sleep/wake and activity summaries using classic scoring rules. | accelerometer, sleep | unknown | 3 | 2019-01 |
| [actisleep-tracker](https://github.com/childmindresearch/actisleep-tracker) | Web app for annotating sleep windows on actigraphy data, built on GGIR output, to produce reference labels. | accelerometer, sleep | LGPL-3.0 | 3 | 2026-11 |
| [SingleChanSleepSimple](https://github.com/cliffordlab/SingleChanSleepSimple) (quiet) | Low-complexity single-channel sleep stager from the Clifford lab. | ecg, sleep | BSD-3-Clause | 1 | 2020-04 |
| [actisomni](https://github.com/jhuwit/actisomni) | R package creating sleep measures from actigraphy, part of a JHU set of activity processing packages. | accelerometer, sleep | GPL-3.0 | 0 | 2026-11 |
| [asleep](https://github.com/jhuwit/asleep) | R wrapper that runs the Oxford asleep sleep classifier on accelerometry from R. | accelerometer, sleep | MIT | 0 | 2026-12 |
| [pisces](https://github.com/Arcascope/pisces) (archived) | Earlier Arcascope toolkit for training and comparing sleep-wake classifiers on wrist accelerometer data. | Apple Watch | Apache-2.0 | 0 | 2026-02 |
| [pisces2](https://github.com/Arcascope/pisces2) | Python library for sleep-wake and four-class sleep staging from wrist acceleration, evaluated on Apple Watch and Empatica recordings with polysomnography. | Apple Watch, Empatica E4 | MIT | 0 | 2026-06 |
| [sleep-models](https://github.com/Arcascope/sleep-models) | Open-weights sleep/wake and stage models for wearable accelerometry and heart rate. | Apple Watch | MIT | 0 | 2026-12 |
| [sleep-wake-benchmarking](https://github.com/mad-lab-fau/sleep-wake-benchmarking) (quiet) | Benchmark comparing sleep/wake detection algorithms on wearable accelerometer and heart data with PSG labels. | heart-rate, accelerometer, sleep | unknown | 0 | 2022-06 |
| [sleeper](https://github.com/jhuwit/sleeper) | R package estimating sleep status from wrist accelerometry with a trained model. | accelerometer, sleep | GPL-3.0 | 0 | 2026-10 |
| [actigraph.sleepr](https://cran.r-project.org/package=actigraph.sleepr) | R package reading ActiGraph .agd files and detecting sleep and non-wear periods. | ActiGraph | GPL-2.0 |  |  |
| [actisomni](https://cran.r-project.org/package=actisomni) | R package estimating sleep from wrist accelerometry and epoch-level activity data. | wrist accelerometers | GPL-3.0 |  |  |
| [asleep](https://cran.r-project.org/package=asleep) | R interface to the asleep Python module that estimates sleep from accelerometry data. | accelerometer, sleep | MIT |  |  |
| [CircaCP](https://cran.r-project.org/package=CircaCP) | R package detecting sleep-wake cycles and circadian metrics from unlabelled actigraphy data. | accelerometer, sleep | GPL-3.0 |  |  |
| [DPSleep](https://bio.tools/dpsleep) | Tool for longitudinal sleep analysis from accelerometer data. | accelerometer, sleep | unknown |  |  |
| [Open Wearables Sleep Score](https://github.com/the-momentum/open-wearables/blob/main/backend/app/algorithms/sleep.py) | Nightly 0-100 sleep score computed from raw wearable sensor data synced through Open Wearables. | sleep | MIT |  |  |
| [sleeper](https://cran.r-project.org/package=sleeper) | R wrapper for a random-forest classifier that estimates sleep status from accelerometry. | accelerometer, sleep | GPL-3.0 |  |  |
| [SleepPy](https://joss.theoj.org/papers/10.21105/joss.01663) | Python package for sleep analysis from wrist accelerometer data. | accelerometer, sleep | CC-BY-4.0 |  |  |
| [SleepPy](https://zenodo.org/record/3572580) | Python package for sleep analysis from wearable accelerometer data. | accelerometer, sleep | CC-BY-4.0 |  |  |

## ECG and beat detection

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [ecg-classification](https://github.com/mondejar/ecg-classification) (quiet) | Machine-learning classifiers for MIT-BIH arrhythmia ECG data. | ecg | GPL-3.0 | 615 | 2022-01 |
| [py-ecg-detectors](https://github.com/berndporr/py-ecg-detectors) (quiet) | Python collection of classic QRS detectors (Pan-Tompkins, Hamilton, Christov, Engzee, wavelet and more) with a benchmark. | ecg | GPL-3.0 | 392 | 2024-02 |
| [ecg-kit](https://github.com/marianux/ecg-kit) (quiet) | MATLAB toolbox for cardiovascular signal processing: QRS detectors, delineation, heartbeat classification and file readers. | ppg-raw, ecg | GPL-2.0 | 291 | 2020-02 |
| [torch_ecg](https://github.com/DeepPSP/torch_ecg) | Deep-learning ECG models in PyTorch. | ecg | MIT | 275 | 2026-12 |
| [qrs_detector](https://github.com/c-labpl/qrs_detector) (archived) | Python online and offline QRS detector based on Pan-Tompkins. | ecg | MIT | 181 | 2019-03 |
| [Open-ECG-Digitizer](https://github.com/Ahus-AIM/Open-ECG-Digitizer) | Algorithm to digitise paper ECGs. | ecg | unknown | 115 | 2026-11 |
| [ecgxai](https://github.com/UMCUtrecht-ECGxAI/ecgxai) | Explainable-AI methods for ECG analysis. | ecg | AGPL-3.0 | 102 | 2026-07 |
| [DeepFilter](https://github.com/fperdigon/DeepFilter) (quiet) | DeepFilter: deep denoising model that removes baseline wander and noise from ECG. | ecg | MIT | 90 | 2024-10 |
| [fecgsyn](https://github.com/fernandoandreotti/fecgsyn) | Toolbox that simulates ECG and fetal ECG signals for algorithm testing. | ecg | GPL-3.0 | 87 | 2024-12 |
| [Pan_Tompkins_QRS_Detection](https://github.com/antimattercorrade/Pan_Tompkins_QRS_Detection) (quiet) | Python implementation of the Pan-Tompkins QRS detector. | ecg | unknown | 85 | 2021-12 |
| [wxECGAnalyzer](https://github.com/GCY/wxECGAnalyzer) | Desktop ECG analyzer for algorithm design and validation. | hrv, ecg | MIT | 67 | 2025-01 |
| [ECGdeli](https://github.com/KIT-IBT/ECGdeli) | MATLAB toolbox for ECG filtering and delineation of P, QRS and T waves. | ecg | GPL-3.0 | 60 | 2025-05 |
| [eplimited](https://github.com/gdupret/eplimited) (quiet) | R wrapper around the EP Limited (Hamilton) R-peak detector. | ecg | unknown | 42 | 2017-08 |
| [ecg-features](https://github.com/Seb-Good/ecg-features) (quiet) | Python library extracting a large set of features from single-lead ECG waveforms. | ecg | MIT | 40 | 2018-07 |
| [WTdelineator](https://github.com/caledezma/WTdelineator) (quiet) | Wavelet-based ECG delineator in Python. | ecg | unknown | 37 | 2018-07 |
| [R-Peak-Detection-1D-CNN](https://github.com/MUzairZahid/R-Peak-Detection-1D-CNN) (quiet) | 1D CNN R-peak detector aimed at noisy, low-quality Holter ECG. | ecg | unknown | 36 | 2022-04 |
| [OSEA-4-Java](https://github.com/MEDEVIT/OSEA-4-Java) (quiet) | Java port of the open-source ECG analysis (OSEA) QRS detector and beat classifier. | ecg | MIT | 30 | 2012-11 |
| [vg-beat-detectors](https://github.com/JonasEmrich/vg-beat-detectors) (quiet) | Python R-peak detectors based on visibility graphs, fast and sample-accurate. | ecg | GPL-3.0 | 28 | 2024-08 |
| [ecg-augmentations](https://github.com/klean2050/ecg-augmentations) | ECG time-series augmentation library for deep learning. | ecg | MIT | 27 | 2026-10 |
| [R-peak detection for Holter ECG](https://github.com/MUzairZahid/R-Peak-Detection-1D-SelfONN) (quiet) | Neural-network R-peak detector for Holter ECG recordings. | heart-rate, ecg | unknown | 20 | 2022-11 |
| [PanTompkins-Android](https://github.com/abhinav-adtechs/PanTompkins-Android) | Pan-Tompkins QRS front end written in Java for Android apps. | ecg | MIT | 19 | 2026-11 |
| [prominence-delineator](https://github.com/JonasEmrich/prominence-delineator) | ECG delineation (P, QRS, T boundaries) based on peak prominence. | ecg | GPL-3.0 | 17 | 2026-01 |
| [PeakSwift](https://github.com/CardioKit/PeakSwift) | Swift library of R-peak detectors for single-lead ECG, usable with Apple Watch ECG exports. | Apple Watch | Apache-2.0 | 16 | 2026-11 |
| [ecg_detector_assessment](https://github.com/floriankri/ecg_detector_assessment) (quiet) | Assessment of ECG beat detectors on synthetic and real-world data, including wearable recordings. | ecg | GPL-3.0 | 14 | 2024-10 |
| [Pan_Tompkins_QRS_Detection](https://github.com/adityatripathiiit/Pan_Tompkins_QRS_Detection) (quiet) | Python implementation of the Pan-Tompkins QRS detector for ECG beats, with MIT-BIH test data. | heart-rate, hrv, ecg | unknown | 14 | 2021-12 |
| [dynamic_ecg](https://github.com/Heartbeatman/dynamic_ecg) | Python package for processing Apple Watch ECG recordings. | Apple Watch | GPL-3.0 | 13 | 2026-01 |
| [ECG_Li](https://github.com/17jwk3/ECG_Li) (quiet) | Real-time ECG analysis with machine learning for wearable cardiac monitoring. | ecg | MIT | 13 | 2023-04 |
| [HeartBeats.jl](https://github.com/cbrnr/HeartBeats.jl) (quiet) | Julia package for R-peak detection in ECG. | ecg | BSD-3-Clause | 12 | 2024-09 |
| [ecg2rr](https://github.com/HealthSciTech/ecg2rr) (quiet) | LSTM-based robust R-peak detection for noisy ECG. | ecg | MIT | 11 | 2020-04 |
| [rpeaks](https://github.com/vankesteren/rpeaks) | Fast R-peak detection for ECG in R (C++ backend). | ecg | GPL-3.0 | 10 | 2025-07 |
| [JELY](https://github.com/mad-lab-fau/JELY) (quiet) | Java ECG library for handling, processing and classifying ECG signals. | ecg | unknown | 9 | 2023-10 |
| [ECG_PLATFORM](https://github.com/Gruschwick/ECG_PLATFORM) (quiet) | Framework for testing QRS detectors on public ECG datasets. | ecg | MIT | 8 | 2021-02 |
| [false.alarm](https://github.com/franzbischoff/false.alarm) | Matrix-profile and signal-processing code for detecting dangerous ECG patterns on low-end devices. | ecg | unknown | 7 | 2026-05 |
| [Extract_Apple_Watch_ECG](https://github.com/SullyChen/Extract_Apple_Watch_ECG) (quiet) | Python tool that extracts the lead I signal from Apple Watch ECG PDF exports. | Apple Watch | MIT | 6 | 2023-01 |
| [rpeak_benchmarking](https://github.com/WIMUniCologne/rpeak_benchmarking) | Benchmark of QRS detectors across ECG datasets and noise conditions. | ecg | unknown | 6 | 2026-05 |
| [ECG heartbeat CNN](https://github.com/Ayush-yadav11/ECG-Classification) | 1D CNN that classifies single heartbeats from the MIT-BIH arrhythmia database into five classes. | ecg | unknown | 5 | 2026-11 |
| [JMX-ECG-Benchmark](https://github.com/eleanorforsyth/JMX-ECG-Benchmark) (quiet) | Benchmark for ECG heartbeat detectors that counts every error type and jitter. | ecg | unknown | 5 | 2022-07 |
| [pyECGdeli](https://github.com/NPilia/pyECGdeli) (quiet) | Python port of the ECGdeli delineation algorithms. | ecg | GPL-3.0 | 5 | 2022-08 |
| [apple-watch-ecg-analyzer](https://github.com/TZPlus/apple-watch-ecg-analyzer) | Python tool that reads Apple Watch ECG PDFs and runs QRS detection, RR analysis and premature beat screening. | Apple Watch | MIT | 3 | 2026-11 |
| [hearthealth](https://github.com/mouad464/hearthealth) | Notebook workflow that extracts cardiac features from ECG recordings in the MIT-BIH arrhythmia database. | ecg | unknown | 3 | 2026-10 |
| [pyheartlib](https://github.com/devnums/pyheartlib) (quiet) | Python package for ECG preprocessing, beat segmentation and dataset preparation for arrhythmia models. | ecg | AGPL-3.0 | 3 | 2024-03 |
| [unsw_python](https://github.com/peterhcharlton/unsw_python) | Python implementation of the UNSW QRS detection algorithm. | ecg | MIT | 2 | 2025-11 |
| [Biosignalsplux ECG MATLAB scripts](https://zenodo.org/record/7858342) | MATLAB scripts analysing ECG recorded with portable biosignalsplux devices in OpenSignals. | biosignalsplux | CC-BY-4.0 |  |  |
| [ECGProcess](https://gitlab.com/SchmidtAF/ECGProcess) | Python module for processing and standardising ECG data. | ecg | unknown |  |  |
| [ecgpuwave](https://physionet.org/content/ecgpuwave) | PhysioNet ECG delineation software finding P, QRS and T wave boundaries. | ecg | ODC-By-1.0 |  |  |
| [ecgsyn](https://physionet.org/content/ecgsyn) | Realistic synthetic ECG generator, useful for testing beat detectors. | ecg | GPL-3.0-only |  |  |
| [r-deco](https://physionet.org/content/r-deco) | MATLAB GUI for detecting and correcting R-peaks in ECG, published on PhysioNet. | hrv, ecg | GPL-3.0-only |  |  |
| [R-DECO R-peak editor](https://physionet.org/content/r-deco/1.0.0) | MATLAB GUI for detecting and correcting R-peaks before deriving HRV features from ECG. | hrv, ecg | GPL-3.0 |  |  |

## Gait and mobility

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Gait-Tracking-With-x-IMU](https://github.com/xioTechnologies/Gait-Tracking-With-x-IMU) (quiet) | MATLAB example of foot-mounted IMU tracking with zero-velocity updates to reconstruct walking paths. | x-IMU | unknown | 1.1k | 2023-10 |
| [Gait-Tracking](https://github.com/xioTechnologies/Gait-Tracking) | Python foot-mounted IMU gait tracking with zero-velocity updates, from the x-IMU makers. | accelerometer, gyroscope | MIT | 249 | 2025-12 |
| [scikit-kinematics](https://github.com/thomas-haslwanter/scikit-kinematics) | Python functions for 3D kinematics and IMU orientation, used in gait and movement analysis. | accelerometer, gyroscope | BSD-3-Clause | 144 | 2026-12 |
| [gaitmap](https://github.com/mad-lab-fau/gaitmap) | Python gait analysis for foot-worn IMUs: stride segmentation, event detection, trajectory and spatial parameters. | accelerometer, gyroscope | unknown | 98 | 2026-10 |
| [mobgap](https://github.com/mobilise-d/mobgap) | Mobilise-D Python toolbox for real-world gait from a lower-back IMU: gait sequences, steps, cadence, stride length and walking speed. | McRoberts MoveMonitor | Apache-2.0 | 65 | 2026-12 |
| [GaitPy](https://github.com/matt002/GaitPy) (quiet) | Python gait analysis from a lower-back accelerometer: bouts, gait events and spatiotemporal features. | accelerometer | MIT | 44 | 2024-06 |
| [analyze-tremor-bradykinesia-PD](https://github.com/NikhilMahadevan/analyze-tremor-bradykinesia-PD) (quiet) | Python analytics for tremor and bradykinesia from wrist accelerometers in Parkinson's disease. | GENEActiv | MIT | 28 | 2019-08 |
| [Gait-Analysis](https://github.com/VU-HMS/Gait-Analysis) (quiet) | MATLAB toolbox estimating gait quality measures from trunk acceleration during daily-life walking. | accelerometer | unknown | 24 | 2023-07 |
| [paradigma](https://github.com/biomarkersParkinson/paradigma) | ParaDigMa: Python toolbox for Parkinson's digital biomarkers from wrist sensors: arm swing during gait, tremor and PPG pulse rate. | Verily Study Watch | Apache-2.0 | 19 | 2026-12 |
| [imu-fog-detection](https://github.com/stanfordnmbl/imu-fog-detection) (quiet) | Models detecting freezing of gait in Parkinson disease from wearable IMUs. | accelerometer, gyroscope | BSD-3-Clause | 15 | 2022-02 |
| [IMU_GaitAnalysis](https://github.com/SintMaartenskliniek/IMU_GaitAnalysis) | Python gait analysis with inertial sensors from a rehabilitation clinic. | accelerometer, gyroscope | unknown | 15 | 2025-03 |
| [imu_gait_analysis](https://github.com/Linn39/imu_gait_analysis) | Pipeline for analysing and visualising IMU-based gait data. | accelerometer, gyroscope | MIT | 14 | 2025-01 |
| [Recurrent GRF prediction](https://github.com/alcantarar/Recurrent_GRF_Prediction) (quiet) | Recurrent neural network that predicts ground reaction forces from accelerometers during uphill and downhill running. | accelerometer | Apache-2.0 | 13 | 2022-01 |
| [KielMAT](https://github.com/neurogeriatricskiel/KielMAT) | Python toolbox for motion data: gait sequence, initial contact, physical activity and turn detection. | accelerometer, gyroscope | unknown | 12 | 2026-06 |
| [GaitEventDetection-Validated](https://github.com/stamstamNitzan/GaitEventDetection-Validated) (quiet) | Wearable gait event detection device with real-time feedback; author reports heel-strike accuracy checks. | accelerometer, gyroscope | unknown | 11 | 2023-09 |
| [ElderNet](https://github.com/yonbrand/ElderNet) (quiet) | Self-supervised model detecting gait in daily living from wrist accelerometry in older adults. | accelerometer | unknown | 10 | 2024-09 |
| [my-gait-events-tcn](https://github.com/rmndrs89/my-gait-events-tcn) (quiet) | Temporal convolutional network detecting gait events from wearable IMUs. | accelerometer, gyroscope | unknown | 10 | 2022-05 |
| [eargait](https://github.com/mad-lab-fau/eargait) | Gait analysis package for ear-worn IMU sensors such as hearing aids. | accelerometer | MIT | 9 | 2025-12 |
| [LocalDynamicStability](https://github.com/SjoerdBruijn/LocalDynamicStability) | MATLAB code for local dynamic stability of gait (Rosenstein method). | accelerometer | GPL-3.0 | 9 | 2026-11 |
| [sit2standpy](https://github.com/pfizer-opensource/sit2standpy) (quiet) | Python module detecting and quantifying sit-to-stand transitions from a lumbar or wrist accelerometer. | accelerometer | MIT | 9 | 2021-05 |
| [find_walking](https://github.com/MStraczkiewicz/find_walking) (quiet) | MATLAB method that finds walking bouts in accelerometer data from a phone or watch at any body location. | accelerometer, activity | unknown | 8 | 2023-07 |
| [GaitEventDetection](https://github.com/kezhende/GaitEventDetection) (quiet) | MATLAB library detecting gait events from 3-axis accelerometer signals. | accelerometer | BSD-3-Clause | 8 | 2017-03 |
| [gait-quality](https://github.com/yonbrand/gait-quality) | Self-supervised wrist-accelerometer models estimating daily-living gait quality (speed, cadence). | accelerometer | unknown | 7 | 2026-08 |
| [GAIT_tool](https://github.com/matteonocilli/GAIT_tool) (quiet) | MATLAB tool for automatic detection of main gait events from inertial sensors. | accelerometer, gyroscope | unknown | 7 | 2023-03 |
| [ParaDigMa-Studio](https://github.com/biomarkersParkinson/ParaDigMa-Studio) | Windows app extracting digital biomarkers for Parkinson's from wearables. | accelerometer | Apache-2.0 | 6 | 2026-11 |
| [PD-and-ET-Tremor-Quantification](https://github.com/funsaized/PD-and-ET-Tremor-Quantification) (quiet) | Tremor quantification for Parkinsonian and essential tremor from a Bluetooth accelerometer. | accelerometer | MIT | 6 | 2017-01 |
| [IMU-GaitSpeed](https://github.com/amgeronimo/IMU-GaitSpeed) (quiet) | MATLAB code extracting walking speed from a foot-worn IMU. | accelerometer, gyroscope | unknown | 5 | 2022-09 |
| [PIN2GPI](https://github.com/Biolab-PoliTO/PIN2GPI) | Code that turns pressure-insole foot-contact sequences into gait-phase labels by clustering. |  | unknown | 5 | 2025-07 |
| [AGED_gait-event-detection](https://github.com/Roosje95/AGED_gait-event-detection) | Codes and example data for automatic gait event detection standardisation (Visscher et al.). | accelerometer, gyroscope | AGPL-3.0 | 4 | 2025-09 |
| [Mobilise-D-TVS-Recommended-Algorithms](https://github.com/mobilise-d/Mobilise-D-TVS-Recommended-Algorithms) (quiet) | MATLAB reference implementations of the algorithms Mobilise-D recommended after its technical validation study. | McRoberts MoveMonitor | unknown | 4 | 2024-11 |
| [multigait](https://github.com/DMegaritis/multigait) | Real-world gait pipeline for wrist-worn devices. | accelerometer, gyroscope, steps | Apache-2.0 | 4 | 2026-10 |
| [multimobility_wrist](https://github.com/DMegaritis/multimobility_wrist) | Python algorithms for validating digital mobility outcomes from wrist sensors. | accelerometer, gyroscope | Apache-2.0 | 4 | 2026-03 |
| [gaitmap-bench](https://github.com/mad-lab-fau/gaitmap-bench) (quiet) | Benchmarks of gaitmap algorithms on public gait datasets. | accelerometer, gyroscope | unknown | 3 | 2023-12 |
| [headgait](https://github.com/H-MOVE-LAB/headgait) | Machine learning for initial contact detection and walking speed from head-worn sensors in real-world settings. | accelerometer | MIT | 3 | 2025-12 |
| [tsc-for-wrist-motion-pd-detection](https://github.com/cedricdonie/tsc-for-wrist-motion-pd-detection) (quiet) | Time-series classification detecting Parkinson symptoms from wrist motion. | accelerometer | unknown | 3 | 2023-04 |
| [GaitEventDetection](https://github.com/etoshey/GaitEventDetection) (quiet) | C++ normal gait event detection from IMU data. | accelerometer, gyroscope | unknown | 2 | 2023-01 |
| [mobgap_validation](https://github.com/mobilise-d/mobgap_validation) | Official validation results for mobgap algorithms. | accelerometer | unknown | 1 | 2026-10 |
| [pd_walking](https://github.com/OxWearables/pd_walking) (quiet) | Detects walking in wrist accelerometer data from people with Parkinson's disease. | accelerometer, activity | unknown | 1 | 2024-08 |
| [pdathome_tremor](https://github.com/biomarkersParkinson/pdathome_tremor) | Research code for tremor detection in daily-life wrist sensor data (Timmermans et al. 2025). | accelerometer, gyroscope | Apache-2.0 | 1 | 2025-08 |
| [walking](https://github.com/jhuwit/walking) | R interface to the forest walking segmentation for accelerometry (CRAN). | accelerometer, steps | GPL-3.0 | 1 | 2026-11 |
| [pdathome_gait](https://github.com/biomarkersParkinson/pdathome_gait) | Research code for gait and arm-swing analysis in daily life (Post et al. 2025). | accelerometer, gyroscope | Apache-2.0 | 0 | 2025-01 |
| [Gait Signal Lab](https://zenodo.org/doi/10.5281/zenodo.22144360) | Quality-controlled pipeline for multi-joint wearable accelerometry in physiological and pathological gait. | accelerometer | CC-BY-4.0 |  |  |
| [GaitPy](https://joss.theoj.org/papers/10.21105/joss.01778) | Python package for gait analysis from a lower-back accelerometer. | accelerometer | CC-BY-4.0 |  |  |
| [GaitPy](https://zenodo.org/record/3528114) | Python package extracting clinical gait features from a lower-back accelerometer. | accelerometer | CC-BY-4.0 |  |  |
| [MoJoXlab joint kinematics from wearable IMUs](https://doi.org/10.21954/ou.rd.c.4815567.v5) | MATLAB toolkit that computes lower-limb joint kinematics waveforms from wearable inertial measurement unit data. | accelerometer, gyroscope | unknown |  |  |
| [PyComplexity](https://zenodo.org/doi/10.5281/zenodo.19324133) | Python module computing the Attractor Complexity Index from lower-back accelerometer gait recordings. | accelerometer | unknown |  |  |
| [RACING](https://zenodo.org/doi/10.5281/zenodo.18801996) | R pipeline computing nonlinear gait stability measures from low-back accelerometer data. | accelerometer | MIT |  |  |

## Biosignal toolkits

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [tsfresh](https://github.com/blue-yonder/tsfresh) | Python automatic time-series feature extraction with hypothesis-test feature selection. | accelerometer | MIT | 9.5k | 2026-11 |
| [NeuroKit](https://github.com/neuropsychology/NeuroKit) | Python toolbox that cleans ECG, PPG, EDA, respiration and EMG, finds peaks, corrects artefacts and computes HRV and other indices. | heart-rate, hrv, ppg-raw, ecg, eda, respiration and 1 more | MIT | 2.5k | 2026-12 |
| [tsfel](https://github.com/fraunhoferportugal/tsfel) | Python time-series feature extraction library with statistical, temporal and spectral features. | heart-rate, accelerometer | BSD-3-Clause | 1.1k | 2026-12 |
| [BioSPPy](https://github.com/PIA-Group/BioSPPy) (archived) | Biosignal processing in Python for ECG, EDA, EMG and respiration (archived; maintained fork exists). | ecg, eda, respiration, emg | unknown | 645 | 2022-08 |
| [BIOBSS](https://github.com/obss/BIOBSS) (quiet) | Python package for wearable signals (PPG, ECG, EDA, accelerometry): preprocessing, quality and features. | ppg-raw, ecg, accelerometer, eda | MIT | 154 | 2024-04 |
| [PhysioNet-Cardiovascular-Signal-Toolbox](https://github.com/cliffordlab/PhysioNet-Cardiovascular-Signal-Toolbox) (quiet) | MATLAB toolbox for ECG/PPG beat detection, signal quality and standardised HRV analysis. | hrv, ppg-raw, ecg | BSD-3-Clause | 134 | 2023-09 |
| [BioSPPy](https://github.com/scientisst/BioSPPy) | Python biosignal toolbox: filtering and feature extraction for ECG, PPG, EDA, EMG, respiration and accelerometry. | ppg-raw, ecg, accelerometer, eda, respiration, eeg and 1 more | unknown | 129 | 2026-11 |
| [BioSigKit](https://github.com/hooman650/BioSigKit) (quiet) | MATLAB toolkit for ECG, EMG, EEG and accelerometer analysis with several QRS detectors. | ecg, accelerometer, emg | MIT | 117 | 2019-03 |
| [PhysioPro](https://github.com/microsoft/PhysioPro) | Deep-learning framework for physiological time-series tasks with model zoo and data loaders. | ecg, eeg | MIT | 111 | 2026-12 |
| [wfdb-app-toolbox](https://github.com/ikarosilva/wfdb-app-toolbox) (quiet) | WFDB toolbox for MATLAB and Octave: read PhysioNet signals and run WFDB detectors. | ppg-raw, ecg | GPL-3.0 | 104 | 2023-03 |
| [elata-bio-sdk](https://github.com/Elata-Biosciences/elata-bio-sdk) | Cross-platform biosignal toolkit for neurotech and remote biosensing. | ppg-raw, eeg | MIT | 91 | 2026-12 |
| [flirt](https://github.com/im-ethz/flirt) (quiet) | Python feature extraction for wearable data (HRV, EDA, accelerometry) built for Empatica-style wristbands. | Empatica E4 | unknown | 83 | 2024-03 |
| [biopeaks](https://github.com/JanCBrammer/biopeaks) (quiet) | GUI and Python package for peak detection and features from ECG, PPG and breathing signals. | hrv, ppg-raw, ecg, respiration | GPL-3.0 | 77 | 2024-08 |
| [Pysiology](https://github.com/Gabrock94/Pysiology) | Python package for physiological signal processing (ECG, EDA, EMG) features. | ppg-raw, ecg, eda, emg | GPL-3.0 | 71 | 2026-07 |
| [pyphysio](https://github.com/MPBA/pyphysio) (quiet) | Python library for physiological signal processing: ECG, PPG, EDA, respiration and HRV indicators. | hrv, ppg-raw, ecg, eda, respiration | GPL-3.0 | 60 | 2023-03 |
| [BioPsyKit](https://github.com/mad-lab-fau/BioPsyKit) | Python package for biopsychological data: ECG/HRV, saliva, questionnaires and sleep from IMU. | hrv, ecg, accelerometer, eda, sleep | MIT | 50 | 2026-12 |
| [PhysioKit](https://github.com/PhysiologicAILab/PhysioKit) (quiet) | Open physiological computing toolkit with Arduino sensor acquisition. | ppg-raw, eda | MIT | 48 | 2024-06 |
| [peakdet](https://github.com/physiopy/peakdet) | Python toolbox for physiological peak detection and manual correction. | ppg-raw, ecg, respiration | Apache-2.0 | 28 | 2026-11 |
| [ts4health](https://github.com/markwk/ts4health) (quiet) | Python notebooks for time-series analysis and forecasting of health and self-tracking data. | heart-rate, activity | unknown | 25 | 2022-12 |
| [tpcp](https://github.com/mad-lab-fau/tpcp) | Python helpers for building and validating algorithm pipelines and datasets, used by gaitmap and mobgap. |  | MIT | 21 | 2026-12 |
| [wearablecompute](https://github.com/brinnaebent/wearablecompute) (quiet) | Python feature engineering for wearable sensor data (EDA, heart rate, temperature, accelerometry). | heart-rate, accelerometer, skin-temperature, eda | MIT | 21 | 2020-12 |
| [physio](https://github.com/samuelgarcia/physio) | Python toolbox for respiration and ECG analysis: cycle detection, features and RSA. | ecg, respiration | MIT | 18 | 2026-12 |
| [mhealthtools](https://github.com/Sage-Bionetworks/mhealthtools) | R package extracting features from phone and wearable sensors (tapping, walking, heart rate from camera). | heart-rate, accelerometer, gyroscope | Apache-2.0 | 17 | 2026-07 |
| [physiokit](https://github.com/AmbiqAI/physiokit) | Python toolkit for raw ambulatory biosignals: ECG, PPG, respiration and HRV processing. | hrv, ppg-raw, ecg, respiration | BSD-3-Clause | 15 | 2026-10 |
| [hsh-signal](https://github.com/cidermole/hsh-signal) (quiet) | Python signal library for heart and PPG research, including beat detection and quality. | ppg-raw, ecg | unknown | 14 | 2019-05 |
| [art-bio](https://github.com/vatte/art-bio) (quiet) | Real-time biosignal feature extraction in Python. | ecg, eda, respiration | GPL-3.0 | 13 | 2022-05 |
| [Verisense-Toolbox](https://github.com/ShimmerResearch/Verisense-Toolbox) (quiet) | Python tools to analyse data from the Verisense research wearable (accelerometry and PPG). | Verisense | unknown | 12 | 2023-08 |
| [nimbalwear](https://github.com/nimbal/nimbalwear) | Python toolkit for multi-device wearable data: reading, non-wear, sync, activity, gait and sleep. | Axivity AX6, GENEActiv, Bittium Faros | MIT | 11 | 2025-07 |
| [biosiglive](https://github.com/pyomeca/biosiglive) | Python package for real-time biosignal processing (EMG, IMU) during experiments. | accelerometer, emg | MIT | 10 | 2026-11 |
| [Tepna](https://github.com/Plantucha/Tepna) | Local-first analyzers for oximetry, HRV, CGM and ECG exports in the browser. | hrv, ecg, spo2, glucose | Apache-2.0 | 8 | 2026-12 |
| [wearables](https://github.com/PCdLf/wearables) | R functions reading Empatica E4 data and computing HRV, EDA and activity parameters. | Empatica E4 | unknown | 8 | 2026-05 |
| [physiodsp](https://github.com/matteo-serafino/physiodsp) | Python library for processing physiological sensor data from wearables: filtering, heart rate, activity and sleep features. | heart-rate, ppg-raw, ecg, accelerometer | GPL-3.0 | 6 | 2026-11 |
| [biosigmat](https://github.com/BSICoS/biosigmat) | MATLAB library for ECG, PPG and respiration processing from a biomedical signal research group. | ppg-raw, ecg, respiration | GPL-3.0 | 5 | 2026-12 |
| [sigclean](https://github.com/diptiman-mohanta/sigclean) | Python library for filtering, artefact removal and quality checks on ECG, EMG, EEG and other physiological signals. | ecg, eeg, emg | MIT | 5 | 2026-07 |
| [hexoskin-wav-analyzer](https://github.com/strikerdlm/hexoskin-wav-analyzer) | Desktop app analysing Hexoskin smart-shirt ECG, breathing and motion recordings with HRV and statistics. | Hexoskin | unknown | 4 | 2025-08 |
| [exg](https://github.com/eugenehp/exg) | Rust preprocessing for EEG, ECG and EMG with numerical parity against MNE-Python. | ecg, eeg, emg | GPL-3.0 | 3 | 2026-06 |
| [FOMO](https://github.com/DigitalBiomarkerDiscoveryPipeline/FOMO) | DBDP module (FOMO) for wearable data processing. | heart-rate | unknown | 2 | 2025-10 |
| [CerebralCortex-DataAnalysis](https://github.com/MD2Korg/CerebralCortex-DataAnalysis) (quiet) | MD2K feature modules: PPG quality, HRV, respiration cycles, stress from PPG/respiration/wrist, puffMarker smoking and sleep duration. | MotionSense, AutoSense | BSD-2-Clause | 1 | 2021-03 |
| [feature-engineering-and-extraction](https://github.com/DigitalBiomarkerDiscoveryPipeline/feature-engineering-and-extraction) (quiet) | DBDP module for feature engineering on wearable time series. | heart-rate, accelerometer | MIT | 0 | 2022-08 |
| [wfdb](https://physionet.org/content/wfdb) | WFDB C library and command-line tools for reading, writing and annotating physiological signals. | ppg-raw, ecg, respiration | GPL-3.0-only |  |  |

## PPG and pulse rate

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [heartrate_analysis_python](https://github.com/paulvangentcom/heartrate_analysis_python) | HeartPy: Python heart rate analysis for noisy PPG and ECG, with peak detection, rejection of bad segments and HRV output. | heart-rate, hrv, ppg-raw, ecg | MIT | 1.2k | 2025-12 |
| [E2E-PPG](https://github.com/HealthSciTech/E2E-PPG) (quiet) | End-to-end Python pipeline for wearable PPG: quality assessment, motion artefact removal, peak detection and HR/HRV. | heart-rate, hrv, ppg-raw | MIT | 93 | 2024-01 |
| [PPG](https://github.com/AlessandraGalli/PPG) (quiet) | MATLAB heart rate estimation from wrist PPG during exercise using subspace decomposition and a Kalman filter, on the IEEE SPC 2015 data. | heart-rate, ppg-raw, accelerometer | GPL-3.0 | 89 | 2017-10 |
| [ppg-beats](https://github.com/peterhcharlton/ppg-beats) | MATLAB library of many PPG beat detectors with a benchmarking framework against ECG reference beats. | heart-rate, ppg-raw | mixed | 89 | 2025-04 |
| [PPGI-Toolbox](https://github.com/partofthestars/PPGI-Toolbox) (quiet) | MATLAB toolbox for photoplethysmography imaging. | ppg-raw | LGPL-3.0 | 89 | 2022-10 |
| [GODA_pyPPG](https://github.com/godamartonaron/GODA_pyPPG) | pyPPG: Python toolbox for PPG preprocessing, beat detection, fiducial points and a large set of pulse-wave biomarkers. | ppg-raw | unknown | 79 | 2025-04 |
| [PPG](https://github.com/qiriro/PPG) (quiet) | PPG-based cognitive load assessment with feature fusion. | ppg-raw, stress | MIT | 76 | 2023-07 |
| [peak-detector](https://github.com/alistairewj/peak-detector) (quiet) | MATLAB multimodal beat detector that fuses ECG, arterial pressure, PPG and stroke volume for robust heart beat times. | ppg-raw, ecg | GPL-2.0 | 62 | 2017-08 |
| [RingTool](https://github.com/thuhci/RingTool) | Toolkit benchmarking methods that estimate heart rate, SpO2, respiration and blood pressure from smart-ring PPG. | smart ring | unknown | 58 | 2026-07 |
| [pwdb](https://github.com/peterhcharlton/pwdb) (quiet) | Scripts that generate and analyse a database of simulated arterial pulse waves for testing pulse wave analysis algorithms. | ppg-raw, blood-pressure | unknown | 43 | 2024-05 |
| [CNN_LSTM_HeartRateEstimation](https://github.com/HeewonChung92/CNN_LSTM_HeartRateEstimation) (quiet) | CNN-LSTM model estimating heart rate from wrist PPG and acceleration during exercise. | heart-rate, ppg-raw, accelerometer | unknown | 42 | 2020-11 |
| [BeliefPPG](https://github.com/eth-siplab/BeliefPPG) | Heart rate from wrist PPG and motion using a neural network plus belief propagation, giving uncertainty with each estimate. | heart-rate, ppg-raw, accelerometer | MIT | 41 | 2026-09 |
| [ppgprocessing](https://github.com/thinkng/ppgprocessing) (quiet) | MATLAB code that derives heart rate and SpO2 from red and infrared PPG. | heart-rate, ppg-raw, spo2 | BSD-2-Clause | 37 | 2017-06 |
| [PPG and accelerometer heart-rate estimation](https://github.com/ElliotY-ML/Heart_Rate_Estimation_PPG_Acc) (quiet) | Heart-rate estimation from PPG and accelerometer data using Fourier-transform signal processing; a Udacity course project. | heart-rate, ppg-raw, accelerometer | unknown | 35 | 2023-05 |
| [Pulse_Rate_Estimation](https://github.com/KJStrand/Pulse_Rate_Estimation) (quiet) | Motion-compensated pulse rate estimation from PPG and accelerometer data. | heart-rate, ppg-raw, accelerometer | unknown | 23 | 2020-09 |
| [VitalPy](https://github.com/SCAI-Lab/VitalPy) | Python package for vital-sign signal analysis with PPG feature extraction. | ppg-raw, ecg | GPL-3.0 | 23 | 2026-09 |
| [PPG-Synthesis](https://github.com/Elgendi/PPG-Synthesis) (quiet) | MATLAB toolbox for synthesising regular and irregular PPG waveforms to test algorithms. | ppg-raw | GPL-3.0 | 20 | 2024-10 |
| [pulse-analyse](https://github.com/peterhcharlton/pulse-analyse) (quiet) | MATLAB code for pulse wave analysis: beat detection, fiducial points and arterial stiffness indices from PPG or pressure waves. | ppg-raw | GPL-3.0 | 18 | 2021-05 |
| [KID-PPG](https://github.com/esl-epfl/KID-PPG) (quiet) | Python package for heart rate from smartwatch PPG using knowledge-informed deep learning with adaptive motion filtering. | heart-rate, ppg-raw, accelerometer | GPL-3.0 | 17 | 2024-09 |
| [Benchmarking-PPG-Peak-Detection-Algorithms-with-Reference-ECG](https://github.com/aim-lab/Benchmarking-PPG-Peak-Detection-Algorithms-with-Reference-ECG) (quiet) | Code that benchmarks PPG peak detectors against simultaneous ECG on public datasets. | ppg-raw, ecg | MIT | 15 | 2021-09 |
| [SPCUP2015_PPG_LEARNING](https://github.com/WeiTang114/SPCUP2015_PPG_LEARNING) (quiet) | MATLAB learning-based heart rate tracker for wrist PPG with motion artefacts, built for the IEEE Signal Processing Cup 2015. | heart-rate, ppg-raw, accelerometer | unknown | 15 | 2015-02 |
| [PPG-devices-comparison](https://github.com/marcoalt/PPG-devices-comparison) (quiet) | R analysis comparing RR intervals from several PPG devices with a Polar H7 chest strap. | Mio Alpha, Scosche Rhythm+, Kyto HRM-2931, Polar H7 | unknown | 14 | 2016-09 |
| [GalaxyPPG-Supplementary-Code](https://github.com/Kaist-ICLab/GalaxyPPG-Supplementary-Code) | Denoising and peak-detection scripts used to compare Galaxy Watch 5 PPG heart rate and HRV with a chest ECG strap. | Samsung Galaxy Watch 5 | unknown | 13 | 2025-04 |
| [Motion-compensated pulse rate (activity-aware)](https://github.com/aaryapatel007/Motion-Compensated-Pulse-Rate-Estimation) (quiet) | Activity-aware pulse-rate estimation from PPG and accelerometer sensors, using Fourier transforms. | heart-rate, ppg-raw, accelerometer | MIT | 11 | 2021-10 |
| [Matlab-Open-Source-ADI173-PPG-Heart-Rate-Algorithm](https://github.com/memsindustrygroup/Matlab-Open-Source-ADI173-PPG-Heart-Rate-Algorithm) (quiet) | Example heart rate algorithm (no motion compensation) with test vectors recorded on an Analog Devices PPG front end. | ADPD173 | unknown | 10 | 2015-06 |
| [PPGFeat](https://github.com/saadsur/PPGFeat) (quiet) | Extracts waveform features from single PPG pulses in MATLAB. | ppg-raw | MIT | 10 | 2024-05 |
| [TROIKA](https://github.com/hpi-dhc/TROIKA) (quiet) | Python reimplementation of TROIKA, the signal decomposition and spectral tracking method for heart rate from wrist PPG during exercise. | heart-rate, ppg-raw, accelerometer | unknown | 10 | 2022-01 |
| [PulseWaveform](https://github.com/stw32/PulseWaveform) (quiet) | R pipeline extracting PPG waveform features, including a Hybrid Excess and Decay model fit per beat. | ppg-raw | BSD-3-Clause | 9 | 2022-11 |
| [ECG vs noisy PPG dataset](https://github.com/biobeats/ECG-vs-Noisy-PPG) (quiet) | Band-recorded PPG and ECG data studying how noise in PPG distorts HRV features. | Microsoft Band | unknown | 8 | 2018-11 |
| [cardio-conductor_Heart-Rate-ppo-prediction](https://github.com/Hossein-Eskandari-a/cardio-conductor_Heart-Rate-ppo-prediction) | Reinforcement-learning model that predicts heart rate 3 seconds ahead from 60 seconds of PPG-DaLiA signals. | heart-rate, ppg-raw | MIT | 7 | 2025-10 |
| [AI-in-Wearable-Device-Data](https://github.com/vgees/AI-in-Wearable-Device-Data) (quiet) | Pulse-rate algorithm project using accelerometer, PPG and ECG data from wearable devices. | heart-rate, ppg-raw, ecg, accelerometer | unknown | 6 | 2020-07 |
| [HeartbeatMeasurement](https://github.com/armanr99/HeartbeatMeasurement) (quiet) | Estimates heartbeat from photoplethysmogram signals using a Fourier transform. | heart-rate, ppg-raw | unknown | 6 | 2020-01 |
| [ppg-js](https://github.com/sontakey/ppg-js) | JavaScript package producing PPG waveforms from a phone camera. | ppg-raw | MIT | 6 | 2026-10 |
| [pypg](https://github.com/hpi-dhc/pypg) | Python library for PPG processing: filtering, cycle segmentation and feature extraction. | ppg-raw | MIT | 6 | 2025-10 |
| [NAS-PPG heart-rate estimation](https://github.com/coloriz/NAS-PPG) (quiet) | Deep-learning heart-rate estimation from PPG signals with an LSTM whose architecture was found by neural architecture search. | heart-rate, ppg-raw | unknown | 5 | 2022-02 |
| [PPG-Data-Analysis](https://github.com/HuaxingR/PPG-Data-Analysis) (quiet) | Python and MATLAB algorithms that extract heart rate from PPG blood-flow signals and remove motion noise. | heart-rate, ppg-raw | unknown | 5 | 2023-04 |
| [BEATmonitor](https://github.com/beatlab-mcmaster/BEATmonitor) | Notebooks for measuring heart activity of many people at once with open-source smartwatches. | Bangle.js | GPL-3.0 | 4 | 2026-04 |
| [PPG-Peak-Detection-on-FPGA](https://github.com/EML-Labs/PPG-Peak-Detection-on-FPGA) | VHDL fixed-point digital filters that detect PPG pulse peaks on an FPGA. | heart-rate, ppg-raw | unknown | 3 | 2026-04 |
| [PPG pulse detection scripts](https://zenodo.org/doi/10.5281/zenodo.17307708) | Python scripts finding pulse peaks in PPG sensor recordings with FFT and amplitude statistics. | heart-rate, ppg-raw | CC-BY-4.0 |  |  |
| [pyPPG](https://bio.tools/pyppg) | Python toolbox for finger PPG analysis: beat detection, fiducial points and PPG biomarkers. | heart-rate, ppg-raw | unknown |  |  |

## rPPG

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Heart-rate-measurement-using-camera](https://github.com/habom2310/Heart-rate-measurement-using-camera) | Real-time heart-rate measurement from a camera. | heart-rate, ppg-raw | Apache-2.0 | 520 | 2026-11 |
| [HealthWatcher](https://github.com/YahyaOdeh/HealthWatcher) | Android app estimating heart rate, blood pressure, respiration and oxygen from the camera. | Android | BSL-1.0 | 269 | 2025-01 |
| [Deep-rPPG](https://github.com/terbed/Deep-rPPG) (quiet) | Deep-learning rPPG extracting pulse signals from video. | heart-rate, ppg-raw | unknown | 240 | 2024-01 |
| [faceHR](https://github.com/ajsteele/faceHR) (quiet) | Code behind a video demo of pulse detection from a face with a camera. | heart-rate, ppg-raw | unknown | 229 | 2022-12 |
| [MTTS-CAN](https://github.com/xliucs/MTTS-CAN) (quiet) | Multi-task temporal-shift attention network for on-device contactless vitals from video. | heart-rate, ppg-raw, respiration | MIT | 219 | 2024-08 |
| [iphys-toolbox](https://github.com/danmcduff/iphys-toolbox) (quiet) | MATLAB toolbox for imaging PPG analysis. | heart-rate, ppg-raw | unknown | 205 | 2020-01 |
| [Meta-rPPG](https://github.com/eugenelet/Meta-rPPG) (quiet) | Meta-learning approach to remote heart rate estimation from video. | heart-rate, ppg-raw | MIT | 185 | 2020-09 |
| [PhysFormer](https://github.com/ZitongYu/PhysFormer) (quiet) | PhysFormer: transformer for remote physiological measurement from video. | heart-rate, ppg-raw | MIT | 160 | 2023-02 |
| [heartbeat-js](https://github.com/prouast/heartbeat-js) | JavaScript remote PPG pulse measurement from facial video. | heart-rate, ppg-raw | GPL-3.0 | 113 | 2026-03 |
| [rPPG](https://github.com/marnixnaber/rPPG) (quiet) | MATLAB remote heart-rate and PPG detection software. | heart-rate, ppg-raw | unknown | 108 | 2023-11 |
| [contrast-phys](https://github.com/zhaodongsun/contrast-phys) (quiet) | Contrast-Phys: unsupervised contrastive facial-video physiological measurement. | heart-rate, ppg-raw | MIT | 102 | 2024-05 |
| [HeartBeat](https://github.com/berdosi/HeartBeat) (quiet) | Android pulse measurement from the camera. | Android | ISC | 98 | 2024-04 |
| [pulse](https://github.com/PChambino/pulse) (quiet) | Android Eulerian video magnification for vital-signs monitoring. | Android | ISC | 97 | 2016-10 |
| [PhysNet](https://github.com/ZitongYu/PhysNet) (quiet) | PhysNet: spatio-temporal networks for PPG from facial video. | heart-rate, ppg-raw | MIT | 90 | 2020-01 |
| [MA-rPPG-Video-Toolbox](https://github.com/yahskapar/MA-rPPG-Video-Toolbox) | Motion-robust rPPG toolbox using neural motion transfer, with pretrained models. | heart-rate, ppg-raw | unknown | 86 | 2025-12 |
| [rppg-pos](https://github.com/pavisj/rppg-pos) (quiet) | Position-based rPPG heart rate from face video. | heart-rate, ppg-raw | unknown | 86 | 2018-12 |
| [ALT](https://github.com/lvetech/ALT) | Non-contact heartbeat and respiration monitoring using artificial light texture. | heart-rate, respiration | unknown | 80 | 2025-12 |
| [Realtime-rPPG-Application](https://github.com/bughht/Realtime-rPPG-Application) (quiet) | Real-time rPPG heart-rate demo in Python. | heart-rate, ppg-raw | MIT | 78 | 2023-04 |
| [RhythmNet](https://github.com/AnweshCR7/RhythmNet) (quiet) | RhythmNet replication: end-to-end heart rate from face video. | heart-rate, ppg-raw | MIT | 71 | 2023-07 |
| [seeing-red](https://github.com/ssloxford/seeing-red) (quiet) | PPG from smartphone cameras for authentication. | ppg-raw | unknown | 68 | 2023-10 |
| [RemotePPG](https://github.com/ToyotaResearchInstitute/RemotePPG) (quiet) | Contrastive learning for remote PPG. | heart-rate, ppg-raw | unknown | 65 | 2021-10 |
| [MetaPhys](https://github.com/xliucs/MetaPhys) (quiet) | Few-shot adaptation for non-contact physiological measurement. | heart-rate, ppg-raw | unknown | 46 | 2021-09 |
| [Upcharika](https://github.com/smaranjitghose/Upcharika) (quiet) | Flutter app estimating vitals using photoplethysmography. | heart-rate, ppg-raw | MIT | 45 | 2023-03 |
| [Bounded-Kalman-filter-method-for-motion-robust-non-contact-heart-rate-estimation](https://github.com/AiPEX-Lab/Bounded-Kalman-filter-method-for-motion-robust-non-contact-heart-rate-estimation) (quiet) | Bounded Kalman filter for motion-robust non-contact heart-rate estimation. | heart-rate, ppg-raw | GPL-3.0 | 42 | 2020-07 |
| [HeartRateMeasure](https://github.com/Nuzhny007/HeartRateMeasure) | Estimates heart rate from face video using Eulerian motion magnification, no sensor worn. | heart-rate | MIT | 37 | 2026-11 |
| [raamen-sih](https://github.com/1407arjun/raamen-sih) (quiet) | Android app measuring SpO2, heart rate and respiratory rate. | Android | Apache-2.0 | 32 | 2022-08 |
| [Remote-photoplethysmography-to-monitor-Human-cardiac-activities-using-Commercial-Webcams](https://github.com/kaushik4444/Remote-photoplethysmography-to-monitor-Human-cardiac-activities-using-Commercial-Webcams) (quiet) | Remote PPG cardiac monitoring with commodity webcams. | heart-rate, ppg-raw | unknown | 24 | 2022-04 |
| [PRD rPPG 3DCNN method](https://github.com/florianG37/PRD_rPPG_method_3DCNN) (quiet) | Research code for a 3D-CNN remote photoplethysmography method built for the pyVHR framework. | ppg-raw | MIT | 21 | 2021-03 |
| [Spatial-Subspace-Rotation](https://github.com/partofthestars/Spatial-Subspace-Rotation) (quiet) | Reference code for the spatial subspace rotation remote photoplethysmography algorithm. | ppg-raw | GPL-3.0 | 18 | 2017-03 |
| [PPGI webcam demo](https://github.com/partofthestars/PPGI-WebcamDemo) (quiet) | Webcam demo code for photoplethysmography imaging using a diffusion-process model. | ppg-raw | unknown | 15 | 2019-07 |
| [CNN remote heart-rate from video](https://github.com/jayantj1j/Heart-rate-estimation-from-video-using-CNN) (quiet) | CNN that estimates heart rate from face video using remote photoplethysmography. | heart-rate | unknown | 13 | 2019-12 |
| [Heart-and-Breathing-Analysis](https://github.com/mskljns/Heart-and-Breathing-Analysis) (quiet) | Notebook analysing a blood-volume pulse signal for heart rate, HRV and breathing rate. | hrv, ppg-raw, respiration | unknown | 10 | 2022-10 |
| [CHROM_rPPG_implementation](https://github.com/etanak/CHROM_rPPG_implementation) (quiet) | Implementation of the CHROM remote photoplethysmography algorithm for pulse from video. | heart-rate, ppg-raw | unknown | 6 | 2023-05 |
| [vitallens-ios](https://github.com/Rouast-Labs/vitallens-ios) | Swift SDK estimating heart rate, HRV and breathing from face video. | heart-rate, hrv, ppg-raw, respiration | MIT | 6 | 2026-11 |
| [SpatialSubspaceRotation](https://github.com/Smorodov/SpatialSubspaceRotation) (quiet) | OpenCV code for visual heart-rate measurement with the spatial subspace rotation method. | heart-rate | MIT | 5 | 2019-12 |

## Activity recognition

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [LSTM-Human-Activity-Recognition](https://github.com/guillaume-chevalier/LSTM-Human-Activity-Recognition) (quiet) | TensorFlow LSTM example for human activity recognition on smartphone sensor data. | accelerometer, gyroscope, activity | MIT | 3.5k | 2022-11 |
| [Data-Augmentation-For-Wearable-Sensor-Data](https://github.com/terryum/Data-Augmentation-For-Wearable-Sensor-Data) (quiet) | Sample code of data augmentation methods for wearable sensor time series. | accelerometer | unknown | 412 | 2020-08 |
| [DeepConvLSTM](https://github.com/STRCWearlab/DeepConvLSTM) (quiet) | Reference DeepConvLSTM network for multimodal wearable activity recognition. | accelerometer, gyroscope, activity | unknown | 289 | 2018-06 |
| [WDK](https://github.com/avenix/WDK) (quiet) | MATLAB Wearables Development Toolkit for building activity recognition apps: labelling, segmentation, features and classifiers. | accelerometer, gyroscope, activity | unknown | 148 | 2020-01 |
| [WearableSensorData](https://github.com/arturjordao/WearableSensorData) (quiet) | Code and data for a human activity recognition paper on wearable sensors. | accelerometer, activity | unknown | 105 | 2019-10 |
| [har-with-imu-transformer](https://github.com/yolish/har-with-imu-transformer) | Transformer for inertial human activity recognition. | accelerometer, gyroscope, activity | MIT | 97 | 2026-06 |
| [ContrastiveLearningHAR](https://github.com/iantangc/ContrastiveLearningHAR) (quiet) | SimCLR-style contrastive learning for human activity recognition. | accelerometer, activity | GPL-3.0 | 83 | 2021-04 |
| [Deep-Learning-for-Human-Activity-Recognition](https://github.com/takumiw/Deep-Learning-for-Human-Activity-Recognition) (quiet) | Keras baselines (CNN, DeepConvLSTM, SDAE, LightGBM) for sensor-based activity recognition on UCI HAR. | accelerometer, gyroscope, activity | MIT | 74 | 2023-02 |
| [dl-for-har](https://github.com/mariusbock/dl-for-har) | Shallow-LSTM improvements for deep-learning HAR with benchmark code. | accelerometer, activity | MIT | 63 | 2025-03 |
| [capture24](https://github.com/OxWearables/capture24) (quiet) | Benchmark code and baselines for activity recognition on CAPTURE-24, a large free-living wrist accelerometer set with camera labels. | Axivity AX3 | proprietary | 61 | 2024-11 |
| [ActRecTut](https://github.com/andreas-bulling/ActRecTut) | MATLAB toolbox and tutorial pipeline for activity recognition from body-worn inertial sensors. | accelerometer, gyroscope, activity | GPL-3.0 | 56 | 2025-03 |
| [har-joint-model](https://github.com/drewanye/har-joint-model) (quiet) | Multi-task deep learning for simple and complex human activity recognition. | accelerometer, activity | unknown | 29 | 2018-05 |
| [MHEALTH activity recognition](https://github.com/G0rav/Human_Activity_Recognition) (quiet) | Activity recognition code on the MHEALTH dataset of body-worn sensor recordings. | accelerometer | unknown | 28 | 2021-03 |
| [csshar_tfa](https://github.com/bulatkh/csshar_tfa) (quiet) | Contrastive self-supervised learning for sensor-based activity recognition. | accelerometer, activity | unknown | 26 | 2024-02 |
| [auritus](https://github.com/nesl/auritus) (quiet) | Toolkit for training and deploying human movement models and filters on earables, including TinyML export. | eSense earable | BSD-3-Clause | 24 | 2024-09 |
| [MetaMotion barbell exercise data](https://github.com/Tahirpathan-AiLab/High_Level_Data_visualization) | Python scripts that clean and visualise accelerometer and gyroscope data from MetaMotion bands for exercise recognition. | MetaMotion | unknown | 24 | 2026-10 |
| [bandminton](https://github.com/Yixuan-Wu39/bandminton) | Wearable badminton motion analysis with on-device machine learning on accelerometer data. | Xiaomi | MIT | 20 | 2026-08 |
| [actinet](https://github.com/OxWearables/actinet) | Activity classifier for wrist accelerometer data built on a self-supervised network, giving sleep, sedentary, light and MVPA time. | Axivity AX3 | proprietary | 16 | 2026-10 |
| [Fitnetic](https://github.com/ushan-fernando/Fitnetic) (quiet) | Fitness tracker running TensorFlow Lite activity recognition on an Arduino Nano 33 BLE Sense. | Arduino Nano 33 BLE Sense | MIT | 5 | 2021-07 |
| [Wearable accelerometer posture classifier](https://github.com/rbr7/Practical_Machine_Learning_coursera) (quiet) | Random forest classifier for body postures and exercise from wearable accelerometer data. | accelerometer, activity | unknown | 5 | 2019-08 |
| [har-phd-thesis](https://github.com/sumeyye-agac/har-phd-thesis) | Lightweight deep models for sensor-based human activity recognition from accelerometer and gyroscope data. | accelerometer, gyroscope, activity | unknown | 3 | 2026-01 |
| [sensor_feature_extraction](https://github.com/gsprint23/sensor_feature_extraction) (quiet) | Computes over 100 statistical and spectral features from wearable inertial data. | accelerometer, gyroscope | GPL-3.0 | 3 | 2015-04 |
| [harnet](https://github.com/jhuwit/harnet) | R wrapper for self-supervised activity recognition features from accelerometry. | accelerometer, activity | unknown | 0 | 2026-12 |
| [ACT4Behav](https://zenodo.org/doi/10.5281/zenodo.12624785) | Machine-learning pipeline classifying behaviours from accelerometer recordings. | accelerometer, activity | CC-BY-4.0 |  |  |
| [Activity index from heart rate](https://physionet.org/content/activity/1.0.0) | Derives a physical activity index from a heart rate time series using mean heart rate and its power. | heart-rate, activity | ODC-By-1.0 |  |  |
| [GENEAclassify](https://cran.r-project.org/package=GENEAclassify) | R package segmenting and classifying behaviour from GENEActiv accelerometer data. | GENEActiv | GPL-2.0-only OR GPL-3.0-only |  |  |
| [HMMpa](https://cran.r-project.org/package=HMMpa) | R package using hidden Markov models to measure length and intensity of physical activity from accelerometer data. | accelerometer, activity | GPL-2.0 |  |  |
| [Infant motor growth-chart scripts](https://zenodo.org/doi/10.5281/zenodo.19088906) | MATLAB scripts behind a study of infant motor growth charts built from at-home wearable measurements. | activity | MIT |  |  |
| [Intelligent wearable infant motor analysis scripts](https://zenodo.org/record/6417486) | MATLAB scripts analysing an intelligent wearable's recordings of infant motor activity, with example data. | intelligent wearable | CC-BY-4.0 |  |  |
| [walkboutr](https://cran.r-project.org/package=walkboutr) | R package generating walk bouts by matching accelerometry movement with GPS travel. | accelerometer, activity, gps | BSD-3-Clause |  |  |
| [walking](https://cran.r-project.org/package=walking) | R package segmenting walking bouts from accelerometry using open-source Python methods. | accelerometer, activity | GPL-3.0 |  |  |

## Energy, fitness and training load

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [FatMaxxer](https://github.com/IanPeake/FatMaxxer) | Android app computing DFA alpha1 in real time from Polar H10 RR intervals to find aerobic threshold. | Polar H10 | unknown | 103 | 2025-05 |
| [trackeR](https://github.com/trackerproject/trackeR) | R infrastructure for running, cycling and swimming data from GPS devices, with work-capacity and zone analysis. | heart-rate, gps | GPL-3.0 | 91 | 2025-08 |
| [sweatpy](https://github.com/GoldenCheetah/sweatpy) (quiet) | Python library for endurance-sport analysis: power-duration models, W prime balance and training load. | heart-rate, energy | MIT | 80 | 2022-12 |
| [EnergyExpenditure](https://github.com/pslade2/EnergyExpenditure) (quiet) | Code estimating energy expenditure from leg-worn IMUs, from a study comparing with smartwatch estimates. | accelerometer, gyroscope, energy | unknown | 67 | 2022-06 |
| [Athlytics](https://github.com/ropensci/Athlytics) | R package for sports performance analysis: acute-chronic load, efficiency factor, decoupling and exposure. | heart-rate, energy | unknown | 66 | 2026-06 |
| [Cycling-Power-Calculator](https://github.com/royceschultz/Cycling-Power-Calculator) | Estimates a cyclist's power output from the GPS data of a ride. | gps | unknown | 31 | 2026-03 |
| [Data-driven cycling workout prediction](https://github.com/ikivanc/Data-Driven-Cycling-and-Workout-Prediction) (quiet) | Analyses Strava and GPX ride data to predict a cyclist's next workouts. | activity, gps | unknown | 29 | 2021-10 |
| [athlete_hr_predict](https://github.com/rikluost/athlete_hr_predict) (quiet) | LSTM model predicting running heart rate from altitude, speed and cadence in Garmin FIT files. | Garmin | MIT | 28 | 2023-06 |
| [cardiofitness](https://github.com/sdimi/cardiofitness) (quiet) | Models predicting lab-measured VO2max from free-living wearable heart rate and movement data. | heart-rate, accelerometer, energy | GPL-3.0 | 27 | 2023-09 |
| [runpandas](https://github.com/corriporai/runpandas) (quiet) | Python package analysing running data from GPS devices, including FIT, GPX and TCX files. | Garmin | MIT | 26 | 2023-03 |
| [sport-activities-features](https://github.com/firefly-cpp/sport-activities-features) | Python toolbox extracting features (hills, intervals, intensity) from GPX/TCX sport activity files. | heart-rate, gps | MIT | 22 | 2026-11 |
| [stressfactor](https://github.com/andrewhao/stressfactor) (quiet) | Ruby toolkit deriving running training stress score and grade-adjusted pace from GPX. | heart-rate, gps | MIT | 19 | 2014-11 |
| [spiro](https://github.com/ropensci/spiro) | R package for cardiopulmonary exercise test data: VO2max, thresholds and gas exchange summaries. | heart-rate, respiration, energy | unknown | 15 | 2026-06 |
| [smartphone-energy-expenditure](https://github.com/Harvard-Slade-Lab/A-smartphone-activity-monitor-that-accurately-estimates-energy-expenditure) | Code for estimating energy expenditure from a smartphone carried in the pocket, from the Slade lab. | smartphone | MIT | 14 | 2026-01 |
| [CardiacProfileR](https://github.com/VCCRI/CardiacProfileR) (quiet) | R package extracting heart-rate profiles (rise and recovery) around exercise from wearable data. | heart-rate | MIT | 13 | 2018-06 |
| [heartandsole](https://github.com/aaron-schroeder/heartandsole) (quiet) | Python library analysing running data files, including FIT files from Garmin devices. | Garmin | MIT | 13 | 2023-02 |
| [pypermod](https://github.com/faweigend/pypermod) | Python models predicting energy expenditure and recovery of W prime during intermittent exercise. | energy | MIT | 11 | 2025-12 |
| [stamina](https://github.com/aaronzpearson/stamina) (quiet) | R package modelling athlete player load and energy expenditure from GPS tracking. | gps, energy | unknown | 6 | 2022-02 |
| [activity-data-analysis](https://github.com/azaitsev/activity-data-analysis) | Analysis code for Garmin FIT activity files covering heart rate and power. | Garmin | AGPL-3.0 | 5 | 2026-08 |
| [cnn-wrist-model-freeliving](https://github.com/razmik/cnn-wrist-model-freeliving) (quiet) | Deep learning model predicting energy expenditure and activity intensity from a wrist accelerometer. | ActiGraph | unknown | 5 | 2020-04 |
| [football-heatmap](https://github.com/zhuliyang0/football-heatmap) | Local pipeline turning watch GPX, TCX or CSV exports into football heatmaps, sprint paths and heart-rate versus speed plots. | Garmin | MIT | 3 | 2026-09 |
| [Kalman-Fitness-Fatigue](https://github.com/DorotheaKolossa/Kalman-Fitness-Fatigue) (quiet) | MATLAB Kalman-filter estimation of fitness and fatigue on top of the Banister impulse-response model. | energy | unknown | 3 | 2020-09 |
| [tripy](https://github.com/etoumey/tripy) (quiet) | Python TRIMP calculator for running heart-rate data. | heart-rate | unknown | 3 | 2019-06 |
| [WristBased-EE-Estimation](https://github.com/HAbitsLab/WristBased-EE-Estimation) | Python model that estimates METs from a Wear OS watch's accelerometer and gyroscope in people with obesity, tested against a metabolic cart. | Fossil Sport Gen 4 | MIT | 1 | 2025-09 |
| [accelEE](https://github.com/paulhibbing/accelEE) | R package predicting energy expenditure from accelerometry with published equations. | ActiGraph | MIT | 0 | 2026-08 |
| [accelEE](https://cran.r-project.org/package=accelEE) | R package predicting energy expenditure from accelerometry using several published models. | accelerometer, energy | MIT |  |  |
| [Karvonen heart rate zone calculator](http://hdl.handle.net/10835/13879) | Spreadsheet that computes heart rate training zones from second-by-second device heart rate exports, such as Polar or Garmin. | Polar, Garmin, Fitbit | unknown |  |  |
| [paiesque](https://framagit.org/ojrandom/paiesque) | Privacy-focused analyser turning heart rate data into training load (TRIMP), injury risk (ACWR) and recovery (RHR, HRV) from published methods. | heart-rate, hrv | unknown |  |  |
| [Wrist ML API calorie comparison](https://zenodo.org/record/3964711) | Software comparing calorie estimates from a smartwatch with those from wrist actigraphy. | smartwatch | CC-BY-4.0 |  |  |

## Blood pressure from PPG

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [non-invasive-bp-estimation-using-deep-learning](https://github.com/Fabian-Sc85/non-invasive-bp-estimation-using-deep-learning) (quiet) | Deep-learning blood pressure estimation from PPG and rPPG signals. | ppg-raw, blood-pressure | GPL-3.0 | 230 | 2023-09 |
| [Cuff_less_BP_Prediction](https://github.com/jeya-maria-jose/Cuff_less_BP_Prediction) (quiet) | Regression models predicting blood pressure from ECG and PPG features. | ppg-raw, ecg, blood-pressure | MIT | 180 | 2020-07 |
| [PPG2ABP](https://github.com/nibtehaz/PPG2ABP) (quiet) | PPG2ABP: estimating arterial blood pressure waveform from PPG. | ppg-raw, blood-pressure | MIT | 167 | 2024-01 |
| [bp-benchmark](https://github.com/inventec-ai-center/bp-benchmark) | Benchmark of machine-learning blood pressure estimation from PPG across public datasets, with baselines and splits. | ppg-raw, blood-pressure | MIT | 73 | 2025-05 |
| [BloodPressure_PPG_ML](https://github.com/dedeus10/BloodPressure_PPG_ML) (quiet) | Systolic and diastolic BP estimation from PPG with machine learning. | ppg-raw, blood-pressure | unknown | 62 | 2020-04 |
| [NABNet](https://github.com/Sakib1263/NABNet) (quiet) | Nested attention network for blood pressure prediction. | ppg-raw, blood-pressure | MIT | 55 | 2023-03 |
| [Blood-Pressure-Prediction-and-Peronalized-Health-Behavior-Recommendation](https://github.com/kwanmolee/Blood-Pressure-Prediction-and-Peronalized-Health-Behavior-Recommendation) (quiet) | BP prediction and recommendation from Samsung Galaxy Watch health data. | Galaxy Watch | unknown | 38 | 2019-09 |
| [ABPImputation](https://github.com/brianhill11/ABPImputation) (quiet) | Imputes arterial BP waveforms from noninvasive physiological signals. | ppg-raw, blood-pressure | unknown | 36 | 2022-07 |
| [cuffless-BP-estimation](https://github.com/pedr0sorio/cuffless-BP-estimation) (quiet) | BP estimation from ECG and PPG in MATLAB. | ppg-raw, ecg, blood-pressure | unknown | 35 | 2021-08 |
| [CAS-BP](https://github.com/zdzdliu/CAS-BP) (quiet) | Code from a large-scale validation of cuffless blood pressure estimation on smartwatch PPG. | smartwatch | unknown | 34 | 2024-06 |
| [ppg-ood-generalization](https://github.com/AI4HealthUOL/ppg-ood-generalization) | Benchmark of deep learning PPG blood pressure models under out-of-distribution shifts. | ppg-raw, blood-pressure | GPL-3.0 | 22 | 2025-10 |
| [ACL-PITN](https://github.com/Zest86/ACL-PITN) | Physics-informed temporal network for cuffless blood pressure estimation. | ppg-raw, blood-pressure | unknown | 21 | 2025-12 |
| [Cuffless BP from PPG deep learning](https://github.com/MSA-Rafi/Domain-Knowledge-Integrated-CNN-xLSTM-xAtt-Multi-Stream-Feature-Fusion-Cuffless-BP-Estimation-PPG) | Deep learning framework that estimates blood pressure from PPG signals with multi-stream feature fusion. | ppg-raw, blood-pressure | unknown | 18 | 2025-11 |
| [BP_Prediction](https://github.com/GeorgeSaab/BP_Prediction) (quiet) | Keras model that predicts arterial blood pressure from ECG and PPG signals. | ppg-raw, ecg, blood-pressure | GPL-3.0 | 17 | 2022-04 |
| [SMART-BP](https://github.com/Ma-Chenbin/SMART-BP) (quiet) | Two-stage deep framework estimating cuffless blood pressure from PPG. | ppg-raw, blood-pressure | unknown | 16 | 2024-11 |
| [Hypertension_PPG](https://github.com/navidhasanzadeh/Hypertension_PPG) (quiet) | Classifies hypertension from high-dimensional representations of PPG pulse signals using MiniRocket. | ppg-raw, blood-pressure | unknown | 15 | 2024-01 |
| [pulselab](https://github.com/pulselabteam/pulselab) (quiet) | MATLAB toolbox covering pulse wave preprocessing, feature extraction and blood pressure estimation from PPG. | ppg-raw, blood-pressure | GPL-3.0 | 15 | 2022-06 |
| [deep_vital](https://github.com/wang-tf/deep_vital) (quiet) | Deep learning tools that estimate blood pressure from PPG signals. | ppg-raw, blood-pressure | Apache-2.0 | 13 | 2023-08 |
| [MD-ViSCo](https://github.com/fr-meyer/MD-ViSCo) | Model that converts PPG and ECG waveforms into other vital-sign waveforms, including blood pressure. | ppg-raw, ecg, blood-pressure | MIT | 13 | 2026-04 |
| [Blood-Pressure-Estimation](https://github.com/HoseinRanjbar/Blood-Pressure-Estimation) (quiet) | Estimates blood pressure from PPG signals with machine learning. | ppg-raw, blood-pressure | unknown | 9 | 2023-12 |
| [wearablebp-benchmarks](https://github.com/wearablebp/wearablebp-benchmarks) (quiet) | Benchmarks of cuffless blood pressure estimation methods for wearables. | ppg-raw, ecg, blood-pressure | MIT | 7 | 2024-08 |
| [FlowFusionBP](https://github.com/puddingforhealth/FlowFusionBP) | Model that predicts real-time blood pressure from several wearable PPG and ECG signal channels. | ppg-raw, ecg, blood-pressure | unknown | 5 | 2025-03 |
| [Deep-PPG-Research-Core](https://github.com/BuccKyy/Deep-PPG-Research-Core) | Research framework for predicting blood pressure from PPG with deep learning. | ppg-raw, blood-pressure | unknown | 3 | 2026-01 |
| [PhysioCAT](https://github.com/shangyr/PhysioCAT) | Model that estimates cuffless blood pressure from ECG and PPG signals across subjects. | ppg-raw, ecg, blood-pressure | BSD-3-Clause | 3 | 2026-07 |
| [SAQM-MedFuse](https://github.com/yazyeah/SAQM-MedFuse) | Reproducibility code for a multimodal framework that estimates cuffless blood pressure from PPG and ECG. | ppg-raw, ecg, blood-pressure | MIT | 3 | 2026-05 |
| [Mindful Kidney wrist PPG BP pipeline](https://zenodo.org/doi/10.5281/zenodo.23900895) | LSTM pipeline estimating blood pressure from wrist PPG recorded on wearables, with cuff calibration. | wrist PPG wearable | MIT |  |  |

## Circadian rhythm and regularity

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [CosinorPy](https://github.com/mmoskon/CosinorPy) | Python cosinor rhythmometry: single and multi-component cosinor fits and comparisons for rhythmic data. | heart-rate, activity | MIT | 26 | 2026-10 |
| [sleepreg](https://github.com/dpwindred/sleepreg) (quiet) | R package computing the Sleep Regularity Index from accelerometer data processed with GGIR. | accelerometer, sleep | LGPL-3.0 | 21 | 2024-04 |
| [LightLogR](https://github.com/tscnlab/LightLogR) | R package for importing, cleaning and analysing wearable light logger and optical radiation data. | activity | unknown | 20 | 2026-11 |
| [circadian](https://github.com/Arcascope/circadian) | Python tools to simulate and analyse human circadian rhythms from light and activity, including the Hannay model. | sleep, activity | MIT | 18 | 2026-11 |
| [ActCR](https://github.com/junruidi/ActCR) | R package extracting circadian rhythm metrics (cosinor, extended cosinor, nonparametric) from actigraphy. | accelerometer, activity | GPL-3.0 | 14 | 2026-01 |
| [predicting_dlmo](https://github.com/ojwalch/predicting_dlmo) (quiet) | MATLAB code predicting dim-light melatonin onset from wrist actigraphy with mathematical circadian models. | accelerometer, activity | unknown | 14 | 2023-07 |
| [actiCircadian](https://github.com/nsrr/actiCircadian) (quiet) | MATLAB parametric and nonparametric circadian rhythm analysis of actigraphy from the National Sleep Research Resource. | accelerometer, activity | unknown | 13 | 2020-08 |
| [sri](https://github.com/mengelhard/sri) (quiet) | Python tools for the Sleep Regularity Index from sleep/wake series. | sleep | MIT | 10 | 2023-11 |
| [circacompare](https://github.com/RWParsons/circacompare) (quiet) | R package comparing rhythm parameters (mesor, amplitude, phase) between groups. | activity | MIT | 9 | 2024-01 |
| [RAR](https://github.com/JessLGraves/RAR) | R package for rest-activity rhythm analysis with extended cosine models. | accelerometer, activity | GPL-2.0 | 9 | 2025-02 |
| [cosinor](https://github.com/sachsmc/cosinor) (quiet) | R package estimating and predicting single-component cosinor models. | activity | MIT | 7 | 2022-05 |
| [cosinor2](https://github.com/amutak/cosinor2) (quiet) | R package with extended cosinor tools: population-mean cosinor, rhythm detection and comparison. | activity | GPL-3.0 | 5 | 2018-10 |
| [hcrsimpy](https://github.com/Arcascope/hcrsimpy) (archived) | Python simulator of human circadian rhythms from light schedules. | activity | MIT | 5 | 2023-06 |
| [GLMMcosinor](https://github.com/ropensci/GLMMcosinor) | R package fitting cosinor models in a generalised mixed-model framework for repeated rhythmic measures. | heart-rate, activity | GPL-3.0 | 4 | 2026-09 |
| [circStudio](https://github.com/DiseaseTranscriptomicsLab/circStudio) | Python package for preprocessing, modelling and analysing actigraphy and light data for circadian research. | accelerometer, sleep, activity | GPL-3.0 | 3 | 2026-11 |
| [coretemp-cwt](https://github.com/Circadiaware/coretemp-cwt) (quiet) | MATLAB code inferring circadian temperature nadirs from continuous core or skin temperature with wavelet transforms. | skin-temperature | unknown | 2 | 2024-01 |
| [actiRhythm](https://github.com/rdazadda/actiRhythm) | R package for rest-activity rhythm analysis: cosinor, nonparametric indices and fragmentation from actigraphy. | accelerometer, activity | MIT | 1 | 2026-08 |
| [PredictDLMOHannay](https://github.com/Arcascope/PredictDLMOHannay) (archived) | Predicts DLMO from activity or light data using the Hannay single-population circadian model. | activity | unknown | 1 | 2023-06 |
| [sleep_regularity](https://github.com/ojwalch/sleep_regularity) (quiet) | Website code to batch compute the Sleep Regularity Index from sleep/wake data. | sleep | unknown | 1 | 2023-01 |
| [ActCR](https://cran.r-project.org/package=ActCR) | R package extracting circadian rhythm metrics from actigraphy data. | accelerometer | GPL-3.0 |  |  |
| [actiRhythm](https://cran.r-project.org/package=actiRhythm) | R package quantifying circadian rest-activity rhythms from activity counts or raw ActiGraph recordings. | ActiGraph | MIT |  |  |
| [CircaCP actigraphy sleep and circadian metrics](https://doi.org/10.32614/cran.package.circacp) | R package estimating sleep and circadian metrics from actigraphy data. | sleep, activity | unknown |  |  |
| [Nonparametric actigraphy clustering pipeline](https://zenodo.org/doi/10.5281/zenodo.18922403) | Pipeline extracting actigraphy data and clustering non-parametric circadian rest-activity patterns. | accelerometer, activity | MIT |  |  |
| [nparACT](https://cran.r-project.org/package=nparACT) | R package computing non-parametric actigraphy measures of rhythm stability and amplitude. | accelerometer | GPL-3.0 |  |  |
| [nparACT](https://cran.r-project.org/web/packages/nparACT/index.html) | R package computing nonparametric actigraphy rhythm measures: interdaily stability, intradaily variability, relative amplitude. | accelerometer, activity | GPL-3.0 |  |  |

## EDA and stress

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [eda-explorer](https://github.com/MITMediaLabAffectiveComputing/eda-explorer) (quiet) | Scripts that detect artefacts and peaks in wrist EDA data with a trained classifier. | Empatica E4 | unknown | 84 | 2023-07 |
| [cvxEDA](https://github.com/lciti/cvxEDA) | Convex-optimisation method that splits skin conductance into tonic and phasic driver components. | eda | GPL-3.0 | 75 | 2026-02 |
| [pyEDA](https://github.com/HealthSciTech/pyEDA) (quiet) | Python library for EDA preprocessing and feature extraction, including autoencoder features. | Empatica E4 | unknown | 75 | 2021-06 |
| [Stress_Detection_ECG](https://github.com/Edouard99/Stress_Detection_ECG) (quiet) | Stress detection from ECG. | ecg, stress | unknown | 74 | 2022-11 |
| [TEAP](https://github.com/Gijom/TEAP) (quiet) | MATLAB toolbox for emotion analysis from physiological signals: EDA, heart, respiration, skin temperature features. | heart-rate, ecg, skin-temperature, eda, respiration | GPL-3.0 | 59 | 2022-10 |
| [wearable_stress_classification](https://github.com/chriotte/wearable_stress_classification) (quiet) | Stress classifier on wearable data with AutoML. | Empatica E4 | unknown | 54 | 2019-05 |
| [stress_affect_detection](https://github.com/jagan-shanmugam/stress_affect_detection) | Stress and affect detection pipeline on the WESAD dataset using chest and wrist signals. | Empatica E4, RespiBAN | MIT | 52 | 2025-03 |
| [stress_classification_with_PPG](https://github.com/seongsilheo/stress_classification_with_PPG) (quiet) | Stress classification from PPG-derived features. | ppg-raw, stress | unknown | 37 | 2022-12 |
| [msc-stress](https://github.com/HermannLiang/msc-stress) (quiet) | MSc project quantifying stress from HRV and ECG. | ecg, stress | unknown | 20 | 2019-06 |
| [EDA](https://github.com/mateusjoffily/EDA) (quiet) | MATLAB toolbox for EDA preprocessing and analysis. | eda | GPL-3.0 | 18 | 2022-04 |
| [EDA-Artifact-Detection](https://github.com/IdeasLabUT/EDA-Artifact-Detection) (quiet) | Python machine-learning models detecting motion artefacts in wearable EDA. | Empatica E4 | BSD-3-Clause | 17 | 2017-07 |
| [PyTEAP](https://github.com/cheulyop/PyTEAP) (quiet) | Python port of TEAP for emotion and stress features from physiological signals. | ppg-raw, skin-temperature, eda | GPL-3.0 | 15 | 2020-12 |
| [BreatheEasyEDA](https://github.com/johnksander/BreatheEasyEDA) (quiet) | MATLAB toolbox for EDA data management, cleaning and analysis. | eda | GPL-3.0 | 14 | 2022-01 |
| [StressAffectDetection](https://github.com/nandahkrishna/StressAffectDetection) (quiet) | Stress and affect detection models sized for resource-constrained wearables. | ppg-raw, eda, stress | MIT | 13 | 2021-01 |
| [EDAQA](https://github.com/iankleckner/EDAQA) | MATLAB electrodermal activity quality assessment with automated rules for invalid data. | eda | GPL-3.0 | 12 | 2025-02 |
| [Pypsy](https://github.com/brennon/Pypsy) (quiet) | Python library for psychophysiological signals, mainly EDA decomposition and features. | eda | unknown | 9 | 2018-10 |
| [WESAD-Python-Implementation](https://github.com/Munroe-Meyer-Institute-VR-Laboratory/WESAD-Python-Implementation) (quiet) | Python implementation of the WESAD processing and training pipeline. | Empatica E4 | MIT | 9 | 2021-07 |
| [ECG and GSR emotion recognition code](https://github.com/bezareva/emotion_recognition_ECG_GSR) (quiet) | Code for processing ECG and galvanic skin response (GSR) signals and computing HRV features. | hrv, ecg, eda | unknown | 7 | 2023-05 |
| [RealTimePhysiologicalData](https://github.com/labsensacional/RealTimePhysiologicalData) | Real-time physiological signal pipeline using a Microsoft Band 2 and a Polar H9 for heart rate, HRV and EDA. | Microsoft Band 2, Polar H9 | unknown | 6 | 2026-06 |
| [stream-processor](https://github.com/MD2Korg/stream-processor) (quiet) | Real-time Java processor running AutoSense algorithms (cStress stress and puffMarker smoking) with shipped model files. | AutoSense, MotionSense | BSD-2-Clause | 4 | 2018-07 |
| [Stress-classification-by-Attention-based-CNN-LSTM](https://github.com/eejji/Stress-classification-by-Attention-based-CNN-LSTM) | Attention-based CNN-LSTM model that classifies stress from ECG and EEG in the DREAMER dataset. | ecg, eeg, stress | unknown | 3 | 2026-05 |
| [WatchPPG](https://github.com/Kaist-ICLab/WatchPPG) (quiet) | Wear OS raw PPG collection app, a stress-modelling notebook and a small Galaxy Watch PPG dataset. | Samsung Galaxy Watch | unknown | 2 | 2023-07 |
| [cStress-model](https://github.com/MD2Korg/cStress-model) (quiet) | Training and evaluation code for cStress, a continuous stress model from chest ECG and respiration features. | AutoSense | BSD-2-Clause | 1 | 2018-07 |
| [siawd Stress in Action wearables app](https://zenodo.org/doi/10.5281/zenodo.23317426) | R Shiny app with filters for analysing ambulatory wearable stress data from the Stress in Action database. | stress | GPL-3.0 |  |  |

## CGM glucose analytics

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [cgmquantify](https://github.com/brinnaebent/cgmquantify) (quiet) | Python package computing CGM glucose variability metrics. | Dexcom | MIT | 43 | 2024-11 |
| [GlucoBench](https://github.com/IrinaStatsLab/GlucoBench) (quiet) | Curated CGM datasets and benchmark code for glucose forecasting models. | glucose | unknown | 42 | 2024-08 |
| [iglu](https://github.com/irinagain/iglu) | R package computing CGM glucose metrics (time in range, variability, AGP) with a Shiny app. | Dexcom, FreeStyle Libre | GPL-2.0 | 41 | 2026-10 |
| [GluPredKit](https://github.com/replicahealth/GluPredKit) | Python package for training and evaluating blood glucose prediction models. | glucose | MIT | 36 | 2026-12 |
| [Glucodash](https://github.com/solanovisitor/Glucodash) (quiet) | Glucose data visualisation tool. | glucose | MIT | 28 | 2022-07 |
| [cgmguru](https://github.com/shstat1729/cgmguru) | R package for CGM analysis with fast event detection (hypo/hyper episodes) and summary metrics. | glucose | GPL-2.0 | 24 | 2026-08 |
| [GLU](https://github.com/MRCIEU/GLU) (quiet) | R tool for analysing CGM data in epidemiological studies: cleaning, imputation and summary metrics. | glucose | MIT | 15 | 2022-02 |
| [agp_tool](https://github.com/daedalus/agp_tool) | Python tool producing ambulatory glucose profile reports from CGM data. | glucose | MIT | 7 | 2026-03 |
| [cgm-tools](https://github.com/samuelefiorini/cgm-tools) (quiet) | Python tools for CGM analysis and forecasting. | glucose | GPL-3.0 | 7 | 2018-09 |
| [CGMprocessing](https://github.com/alicelouisejane/CGMprocessing) | R functions preparing, cleaning and analysing CGM data. | glucose | GPL-3.0 | 5 | 2026-08 |
| [cgmr](https://github.com/personalscience/cgmr) (quiet) | R package for working with personal CGM data, aimed at self-experimenters. | FreeStyle Libre | unknown | 4 | 2023-06 |
| [glyco](https://github.com/nidhog/glyco) | Python library for exploring glucose data alongside food and activity. | FreeStyle Libre | MIT | 4 | 2026-01 |
| [iglu-py](https://github.com/IrinaStatsLab/iglu-py) (quiet) | Python interface to the iglu CGM metrics. | glucose | GPL-2.0 | 4 | 2024-09 |
| [smartwatches-hypo-detection](https://github.com/im-ethz/smartwatches-hypo-detection) (quiet) | Code detecting hypoglycaemia from smartwatch heart and motion signals while driving. | heart-rate, accelerometer, glucose | unknown | 3 | 2023-12 |
| [TNN-analysis](https://github.com/im-ethz/TNN-analysis) (quiet) | Analysis of cycling and diabetes CGM data from a pro cycling team. | glucose | MIT | 3 | 2023-02 |
| [cleanCGM](https://github.com/PROFITH/cleanCGM) | R package reading and cleaning CGM data from several sensors for research. | glucose | Apache-2.0 | 2 | 2026-01 |
| [cgmquantify](https://github.com/marhenriq/cgmquantify) (quiet) | R port of cgmquantify glucose variability metrics. | glucose | unknown | 1 | 2024-01 |
| [wearablevar](https://github.com/brinnaebent/wearablevar) (quiet) | Python package of variability metrics for wearable time series, originally for glucose and heart rate. | heart-rate, glucose | MIT | 1 | 2020-06 |
| [imputeCGMr](https://github.com/ZhangLabUKY/imputeCGMr) | R package imputing missing glucose values in CGM data. | glucose | GPL-2.0 | 0 | 2026-10 |
| [cgmanalysis](https://cran.r-project.org/web/packages/cgmanalysis/index.html) | R package computing CGM summary metrics from common device exports. | Dexcom, FreeStyle Libre | CC0-1.0 |  |  |
| [CGManalyzer](https://cran.r-project.org/web/packages/CGManalyzer/index.html) | R package for CGM data analysis including multiscale entropy measures. | glucose | MIT |  |  |
| [gluvarpro](https://cran.r-project.org/web/packages/gluvarpro/index.html) | R package of glucose variability measures from CGM. | glucose | GPL-2.0-only |  |  |
| [rGV](https://cran.r-project.org/web/packages/rGV/index.html) | R package for CGM analysis and glucose variability metrics. | glucose | MIT |  |  |

## Signal quality

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [PPGraw](https://github.com/fwolling/PPGraw) (quiet) | Tool for reviewing the quality of raw PPG with seven multi-wavelength indicators, for checking sensor recordings. | ppg-raw | unknown | 52 | 2021-02 |
| [ecg_qc](https://github.com/Aura-healthcare/ecg_qc) (quiet) | Python library computing ECG signal quality indices and a trained quality classifier. | ecg | GPL-3.0 | 48 | 2022-11 |
| [vital_sqi](https://github.com/meta00/vital_sqi) (quiet) | Python package of signal quality indices and rule sets for PPG and ECG quality control. | ppg-raw, ecg | MIT | 44 | 2024-11 |
| [SMoLK](https://github.com/SullyChen/SMoLK) | Small interpretable kernel model for PPG signal quality assessment and artefact segmentation that can run on device. | ppg-raw | MIT | 26 | 2025-01 |
| [CP-PPG](https://github.com/manhph2211/CP-PPG) | Method for detecting and correcting poor skin-sensor contact in wrist PPG (Scientific Reports paper code). | ppg-raw | unknown | 25 | 2026-04 |
| [Segade](https://github.com/chengstark/Segade) (quiet) | Supervised segmentation model that marks artefacts in PPG signals. | ppg-raw | unknown | 21 | 2021-11 |
| [ECGAssess](https://github.com/LinusKra/ECGAssess) (quiet) | Python toolbox for ECG lead signal quality assessment. | ecg | unknown | 20 | 2022-04 |
| [physioview](https://github.com/cbslneu/physioview) | Dashboard for cleaning and checking quality of ECG, PPG and EDA from wearables before analysis. | ppg-raw, ecg, eda | GPL-3.0 | 12 | 2026-10 |
| [hrcomparison](https://github.com/andgineer/hrcomparison) | Python tool that plots heart-rate readings from several devices side by side from TCX, GPX or FIT files. | heart-rate | MIT | 11 | 2026-12 |
| [data-quality-challenges-wearables](https://github.com/predict-idlab/data-quality-challenges-wearables) (quiet) | Notebooks addressing data quality issues in ambulatory wrist wearable data: gaps, non-wear, artefacts. | Empatica E4 | unknown | 10 | 2024-05 |
| [pyPPGqa](https://github.com/HealthSciTech/pyPPGqa) (quiet) | Python PPG signal quality assessment from the E2E-PPG group. | ppg-raw | MIT | 10 | 2022-12 |
| [GPX-Analyzer](https://github.com/alexgasconn/GPX-Analyzer) | Streamlit app analysing GPX tracks: elevation smoothing, GPS-noise detection and climb difficulty. | gps | unknown | 9 | 2025-09 |
| [PPG-RemoveMotion](https://github.com/smalvar/PPG-RemoveMotion) (quiet) | Removes motion artifacts from wearable PPG and ECG signals using both together. | ppg-raw, ecg | unknown | 7 | 2021-02 |
| [PPG_QI](https://github.com/brianhill11/PPG_QI) (quiet) | Python PPG quality index algorithm. | ppg-raw | unknown | 7 | 2022-03 |
| [ppg-sqa-ee](https://github.com/HealthSciTech/ppg-sqa-ee) (quiet) | Lightweight unsupervised anomaly-detection model for PPG quality, sized for energy-constrained wearables. | ppg-raw | unknown | 5 | 2021-03 |
| [biomedical-signal-forensics-lab](https://github.com/ceyhunolcan/biomedical-signal-forensics-lab) | Toolkit auditing wearable physiological signals for artefacts, gaps and implausible values. | heart-rate, ppg-raw, ecg | unknown | 4 | 2026-11 |
| [ecg-signal-quality](https://github.com/sharonho1215/ecg-signal-quality) | Code for an ECG signal quality study (Ho et al. 2025) from the wearable AF screening group. | ecg | GPL-3.0 | 4 | 2025-11 |
| [PPG_quality_determinants_analysis](https://github.com/peterhcharlton/PPG_quality_determinants_analysis) | MATLAB code from a study of what drives wrist PPG signal quality (activity, skin tone, device) in free-living recordings. | ppg-raw | unknown | 4 | 2025-06 |
| [PPG motion artifact removal](https://github.com/Jovenstriker/RemovingPPGMotionArtifacts) | Simulates real-time PPG collection and removes motion artifacts with multiprocessing. | ppg-raw | unknown | 3 | 2026-08 |
| [ppg-quality](https://github.com/peterhcharlton/ppg-quality) | MATLAB library of PPG signal quality algorithms (template matching and others) for flagging unusable segments. | ppg-raw | MIT | 2 | 2026-01 |
| [Cepstral ECG quality code for HRV](https://zenodo.org/record/6552328) | MATLAB code scoring ECG segment quality for heart-rate variability, for wearable mobile ECG monitoring. | hrv, ecg | CC-BY-4.0 |  |  |
| [vital_sqi](https://bio.tools/vital_sqi) | Signal quality control pipeline for ECG and PPG recordings. | ppg-raw, ecg | MIT |  |  |
| [Wearable Signal Quality Toolkit](https://zenodo.org/doi/10.5281/zenodo.18755517) | Signal-quality checks and timestamp alignment for wearable sensor time series, with synthetic demo data. |  | Apache-2.0 |  |  |

## On-device and embedded

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [CMSIS-DSP](https://github.com/ARM-software/CMSIS-DSP) | Embedded DSP library for Cortex-M (filters, FFT, statistics) that most on-device wearable algorithms build on. | ppg-raw, ecg, accelerometer | Apache-2.0 | 1.1k | 2026-11 |
| [embedded_pedometer](https://github.com/nerajbobra/embedded_pedometer) (quiet) | Accelerometer pedometer algorithm in C for embedded use, with Python prototype. | accelerometer, steps | unknown | 103 | 2020-07 |
| [PanTompkinsQRS](https://github.com/rafaelmmoreira/PanTompkinsQRS) (quiet) | Portable ANSI C implementation of the Pan-Tompkins real-time QRS detector. | ecg | MIT | 83 | 2022-10 |
| [heartkit](https://github.com/AmbiqAI/heartkit) | Framework for training and deploying ECG/PPG heart models (rhythm, beat, denoising) on tiny edge processors. | Ambiq Apollo | BSD-3-Clause | 59 | 2026-10 |
| [real_time_QRS_detection](https://github.com/blakeMilner/real_time_QRS_detection) (quiet) | Real-time Pan-Tompkins QRS detection for Arduino. | ecg | unknown | 54 | 2015-12 |
| [Pan-Tompkins-FixedPoint](https://github.com/hooman650/Pan-Tompkins-FixedPoint) (quiet) | Fixed-point C implementation of Pan-Tompkins for low-power processors. | ecg | MIT | 36 | 2022-08 |
| [q-ppg](https://github.com/eml-eda/q-ppg) (quiet) | Quantised deep networks estimating heart rate from PPG on microcontrollers. | heart-rate, ppg-raw | Apache-2.0 | 26 | 2023-03 |
| [heartrate_analysis_Arduino](https://github.com/paulvangentcom/heartrate_analysis_Arduino) (quiet) | Arduino sketches for real-time PPG heart rate and peak detection on small microcontrollers, from the HeartPy author. | heart-rate, ppg-raw | GPL-3.0 | 21 | 2019-04 |
| [Smart-Alarm-using-tinyML](https://github.com/cargilgar/Smart-Alarm-using-tinyML) (quiet) | TinyML sleep state prediction on a microcontroller from accelerometer and heart-rate data. | heart-rate, accelerometer, sleep | Apache-2.0 | 14 | 2022-08 |
| [biomedbench](https://github.com/esl-epfl/biomedbench) (quiet) | Benchmark suite of biomedical applications (ECG, PPG, EEG) for low-power wearable processors. | ppg-raw, ecg, eeg | Apache-2.0 | 13 | 2024-09 |
| [Cpp_Ecg_Detectors](https://github.com/Foxpace/Cpp_Ecg_Detectors) (quiet) | C++ ports of several R-wave detectors from py-ecg-detectors. | ecg | GPL-3.0 | 8 | 2020-11 |
| [Human-Activity-Recognition](https://github.com/AmbiqAI/Human-Activity-Recognition) (quiet) | Model zoo for activity recognition sized for Ambiq Apollo microcontrollers. | accelerometer, activity | Apache-2.0 | 7 | 2023-02 |
| [engzee_ecg_detector](https://github.com/berndporr/engzee_ecg_detector) (quiet) | C++ implementation of the Engzee QRS detector for real-time use. | ecg | Apache-2.0 | 4 | 2022-11 |
| [QrsDetector](https://github.com/bugadani/QrsDetector) (quiet) | Rust real-time QRS detector (no_std) for embedded ECG. | ecg | MIT | 2 | 2023-10 |
| [TwoMovingAverageQRSdetector](https://github.com/berndporr/TwoMovingAverageQRSdetector) (quiet) | C++ real-time QRS detector based on two moving averages (Elgendi method). | ecg | Apache-2.0 | 2 | 2024-08 |
| [sensor_preprocessing_cpp](https://github.com/Arcascope/sensor_preprocessing_cpp) | C++ library with Python bindings implementing accelerometer preprocessing for sleep models. | accelerometer | unknown | 0 | 2026-10 |
| [Espruino heart rate](https://github.com/espruino/Espruino/blob/master/libs/misc/heartrate.c) | Heart-rate-from-PPG C code in the Espruino firmware used by Bangle.js watches. | Bangle.js | MPL-2.0 |  |  |
| [Espruino step counter](https://github.com/espruino/Espruino/blob/master/libs/misc/stepcount.c) | Step counting C code in the Espruino firmware used by Bangle.js watches. | Bangle.js | MPL-2.0 |  |  |
| [InfiniTime PPG](https://github.com/InfiniTimeOrg/InfiniTime/blob/main/src/components/heartrate/Ppg.cpp) | PPG heart-rate estimator in the InfiniTime firmware for the PineTime watch. | PineTime | GPL-3.0 |  |  |
| [Pebble activity algorithm](https://github.com/google/pebble/blob/main/src/fw/services/normal/activity/kraepelin/activity_algorithm_kraepelin.c) | Original Pebble firmware activity service using the Kraepelin step and sleep algorithm. | Pebble | Apache-2.0 |  |  |
| [PebbleOS Kraepelin](https://github.com/coredevices/PebbleOS/blob/main/lib/kraepelin/kraepelin.c) | Kraepelin step and sleep algorithm in the open-sourced PebbleOS firmware. | Pebble | Apache-2.0 |  |  |
| [wasp-os PPG](https://github.com/wasp-os/wasp-os/blob/main/wasp/ppg.py) | MicroPython PPG heart-rate code in wasp-os for PineTime-class watches. | PineTime | GPL-3.0 |  |  |

## Data preparation and sync

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [imucal](https://github.com/mad-lab-fau/imucal) | Python library to calibrate 6-axis IMUs (accelerometer and gyroscope). | accelerometer, gyroscope | MIT | 57 | 2025-04 |
| [rap_wearables](https://github.com/OxWearables/rap_wearables) (quiet) | Demo pipeline for analysing wearables data with the Reproducible Analytical Pipelines (RAP) framework. |  | unknown | 20 | 2024-07 |
| [EmotiBit biometric library](https://github.com/EmotiBit/EmotiBit_Biometric_Lib) | Library for processing biometric data recorded by the EmotiBit wearable. | EmotiBit | MIT | 17 | 2025-11 |
| [Apple Watch heart-rate time series](https://github.com/leehaesung/My_Heart_Rate_For_Time_Series_Analysis) (quiet) | Time-series analysis code for one person's Apple Watch heart-rate data. | Apple Watch | unknown | 14 | 2019-08 |
| [jointly](https://github.com/hpi-dhc/jointly) (quiet) | Python package synchronising sensors by aligning shake events in their accelerometer signals. | accelerometer | MIT | 11 | 2022-01 |
| [PulSync](https://github.com/fwolling/PulSync) (quiet) | Uses HRV as a fingerprint to align sensor recordings from several wearable devices in time. | hrv, ppg-raw, ecg | unknown | 7 | 2021-03 |
| [Sensor-based fatigue modelling](https://github.com/Yahnnosh/Sensor-Based-Modeling-of-Fatigue-Using-Transformer-Model) (quiet) | Transformer model for modelling fatigue from wearable sensor data, with missing-data imputation. |  | MIT | 7 | 2023-04 |
| [timesync](https://github.com/openmovementproject/timesync) (quiet) | Open Movement tool aligning clocks of multiple accelerometer recordings. | Axivity AX3 | unknown | 0 | 2022-01 |
| [accelmissing](https://cran.r-project.org/package=accelmissing) | R package imputing missing values in accelerometer data with multiple-imputation methods. | accelerometer | GPL-2.0 |  |  |
| [accelmissing](https://cran.r-project.org/web/packages/accelmissing/index.html) | R package imputing missing values in accelerometer count data. | accelerometer | GPL-2.0-or-later |  |  |
| [CardiacProfileR](https://bio.tools/CardiacProfileR) | R package extracting and plotting heart-rate profiles from wearable fitness trackers. | wearable fitness trackers | MIT |  |  |
| [Friedreich's ataxia wearable biomarker software](https://figshare.com/articles/software/Software_for_the_paper_Data-derived_wearable_digital_biomarkers_predict_Frataxin_gene_expression_levels_and_longitudinal_disease_progression_in_Friedreich_s_Ataxia_/20440449) | Analysis software behind a paper on wearable digital biomarkers in Friedreich's ataxia. |  | CC-BY-4.0 |  |  |
| [Jointly](https://zenodo.org/record/5833858) | Python package that synchronises multiple sensor recordings using a shared accelerometer shake. | accelerometer | unknown |  |  |
| [mhealthtools](https://joss.theoj.org/papers/10.21105/joss.02106) | R package that extracts features from mobile and wearable sensor data, including accelerometer and heart rate. | heart-rate, accelerometer | CC-BY-4.0 |  |  |
| [mhealthtools](https://zenodo.org/record/3731707) | Modular R package that preprocesses and extracts features from mobile and wearable sensor data. | heart-rate, accelerometer | Apache-2.0 |  |  |
| [wearable-sensor-ml-pipeline](https://zenodo.org/record/7745742) | R pipeline for processing wearable sensor data with feature extraction and machine-learning tuning. |  | CC-BY-4.0 |  |  |

## AF and arrhythmia

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [ecg](https://github.com/awni/ecg) (quiet) | Deep network detecting 12 rhythm classes, including AF, from single-lead ambulatory ECG patches. | Zio patch | GPL-3.0 | 822 | 2023-03 |
| [cinc-challenge2017](https://github.com/fernandoandreotti/cinc-challenge2017) (quiet) | MATLAB entry to the PhysioNet/CinC 2017 challenge: AF and other rhythms from short single-lead ECG. | AliveCor KardiaMobile | GPL-3.0 | 159 | 2019-11 |
| [physionet](https://github.com/awerdich/physionet) (quiet) | CNN for atrial fibrillation detection from single-lead ECG, trained on the 2017 challenge data. | AliveCor KardiaMobile | unknown | 125 | 2020-01 |
| [deepecg](https://github.com/Seb-Good/deepecg) (quiet) | Python library classifying single-lead ECG as normal, AF or other rhythm with a deep network. | AliveCor KardiaMobile | MIT | 81 | 2023-03 |
| [ENCASE](https://github.com/hsd1503/ENCASE) (quiet) | Winning PhysioNet/CinC 2017 entry: AF classification from short single-lead ECG with expert features and deep features. | AliveCor KardiaMobile | GPL-3.0 | 47 | 2020-03 |
| [deepbeat](https://github.com/AshleyLab/deepbeat) (quiet) | DeepBeat: multi-task network that scores wrist PPG quality and detects atrial fibrillation; code and weights. | ppg-raw | GPL-3.0 | 35 | 2020-05 |
| [SiamAF](https://github.com/chengstark/SiamAF) (quiet) | Model that learns from paired ECG and PPG and then detects atrial fibrillation from PPG alone. | ppg-raw, ecg | MIT | 32 | 2024-06 |
| [BayesBeat](https://github.com/Sarathismg/BayesBeat) (quiet) | Bayesian deep learning model for atrial fibrillation detection from noisy wrist PPG with uncertainty. | ppg-raw | unknown | 17 | 2022-04 |
| [cpsc2021](https://github.com/DeepPSP/cpsc2021) | Code for detecting paroxysmal AF episodes in long dynamic ECG, from the China Physiological Signal Challenge 2021. | ecg | MIT | 16 | 2026-12 |
| [rnn-based-af-detection](https://github.com/al3xsh/rnn-based-af-detection) (quiet) | LSTM model detecting atrial fibrillation from RR-interval sequences. | hrv | GPL-3.0 | 10 | 2018-10 |
| [AndroidPolarPVC2](https://github.com/kbroman/AndroidPolarPVC2) (quiet) | Android app estimating premature ventricular contraction burden from Polar H10 ECG. | Polar H10 | MIT | 9 | 2024-06 |
| [Robust-DL-pipeline-for-PVC-localization](https://github.com/ucuapps/Robust-DL-pipeline-for-PVC-localization) (quiet) | Deep learning pipeline for locating premature ventricular contractions in ECG. | ecg | unknown | 8 | 2020-11 |
| [CPSC-2020-PVC-And-SPB-Detection](https://github.com/yshanyes/CPSC-2020-PVC-And-SPB-Detection) (quiet) | Challenge code detecting premature ventricular and supraventricular beats in long single-lead ECG. | ecg | unknown | 5 | 2020-11 |
| [PulsewatchRelease](https://github.com/Cassey2016/PulsewatchRelease) | Pretrained models and code that detect AF and premature beats from Samsung watch PPG and motion, validated against an ECG patch in stroke survivors. | Samsung Gear S3, Samsung Galaxy Watch 3 | MIT | 4 | 2025-02 |
| [ecg-ppg-simulator-arrhythmia](https://physionet.org/content/ecg-ppg-simulator-arrhythmia) | Model simulating ECG and PPG with arrhythmia episodes such as AF, for testing detectors. | ppg-raw, ecg | GPL-3.0-only |  |  |

## SpO2 and sleep apnoea

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [MAX30102_by_RF](https://github.com/aromring/MAX30102_by_RF) | Arduino C code for heart rate and SpO2 from the MAX30102 using autocorrelation, as an alternative to the vendor routine. | MAX30102 | unknown | 211 | 2025-04 |
| [ESP32_MAX30102_simple-SpO2_plotter](https://github.com/coniferconifer/ESP32_MAX30102_simple-SpO2_plotter) (quiet) | Simple SpO2 and pulse estimator for MAX30102 on ESP32, written from scratch. | MAX30102 | Apache-2.0 | 66 | 2024-06 |
| [Apnea-ECG](https://github.com/ChiQiao/Apnea-ECG) (quiet) | Detects sleep apnea from heart-rate series of the kind wearables record. | heart-rate | MIT | 37 | 2024-08 |
| [CNN_sleep_apnea](https://github.com/arlenejohn/CNN_sleep_apnea) (quiet) | 1D-CNN sleep apnea detection from single-lead ECG. | ecg | GPL-3.0 | 24 | 2024-11 |
| [Spo2_evaluation](https://github.com/CoVital-Project/Spo2_evaluation) (quiet) | Scripts evaluating SpO2 estimation algorithms (including phone-camera methods) against reference oximeters. | ppg-raw, spo2 | unknown | 21 | 2020-05 |
| [SPO2_HR](https://github.com/hzzhangqf0558/SPO2_HR) (quiet) | C++ code computing SpO2 and heart rate from red and infrared PPG. | heart-rate, ppg-raw, spo2 | unknown | 21 | 2021-06 |
| [spo2](https://github.com/Kerollmops/spo2) (quiet) | Rust crate estimating SpO2 from red and infrared PPG samples. | ppg-raw, spo2 | MIT | 19 | 2024-06 |
| [Detection-of-sleep-apnea-from-single-lead-ECG-signal-using-a-time-window-artificial-neural-network](https://github.com/JackAndCole/Detection-of-sleep-apnea-from-single-lead-ECG-signal-using-a-time-window-artificial-neural-network) (quiet) | Sleep apnea detection from single-lead ECG using RR and amplitude features in a time-window neural network. | ecg | Apache-2.0 | 18 | 2020-01 |
| [Sleep_apnea_SpO2](https://github.com/arlenejohn/Sleep_apnea_SpO2) (quiet) | Deep-learning sleep apnea detection from SpO2, with code and trained models. | spo2 | GPL-3.0 | 13 | 2024-11 |
| [ApSense](https://github.com/IoBT-VISTEC/ApSense) (quiet) | Deep-learning sleep apnea screening from PPG, with training code. | ppg-raw, spo2 | unknown | 9 | 2024-10 |
| [Oximetry_Toolbox (pobm)](https://github.com/aim-lab/Oximetry_Toolbox) (quiet) | Python toolbox computing desaturation, hypoxic burden, periodicity and complexity measures from a continuous SpO2 time series. | spo2 | GPL-3.0 | 5 | 2024-01 |
| [o2ring-analyzer](https://github.com/nighttimecf/o2ring-analyzer) | Command-line analyzer for Wellue O2Ring overnight oximetry: desaturation index, time below thresholds and reports. | Wellue O2Ring | MIT | 4 | 2026-07 |
| [Sleep-Apnea-Detection](https://github.com/dattran-itrvn/Sleep-Apnea-Detection) (quiet) | Deep-learning sleep apnea detection from SpO2 and pulse rate. | heart-rate, spo2 | unknown | 3 | 2024-12 |
| [apdet](https://physionet.org/content/apdet) | PhysioNet software detecting obstructive sleep apnea from single-lead ECG. | ecg | ODC-By-1.0 |  |  |

## Step counting

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [stepcount](https://github.com/finnfu/stepcount) (quiet) | Java pedometer algorithm for phone accelerometers. | accelerometer, steps | unknown | 379 | 2023-10 |
| [stepcount](https://github.com/OxWearables/stepcount) | Step counter for raw wrist accelerometer data using a self-supervised network plus peak detection, with daily step summaries. | Axivity AX3, GENEActiv, ActiGraph | proprietary | 57 | 2026-11 |
| [step-detect](https://github.com/thomasbkahn/step-detect) (quiet) | Python algorithms for step detection in one-dimensional acceleration data. | accelerometer, steps | unknown | 24 | 2019-04 |
| [Java-Step-Counter](https://github.com/Oxford-step-counter/Java-Step-Counter) (quiet) | Java step counter for phone accelerometry with tuned filtering and peak detection. | accelerometer, steps | MIT | 22 | 2018-02 |
| [Matlab-Open-Source-Pedometer-Algorithm](https://github.com/memsindustrygroup/Matlab-Open-Source-Pedometer-Algorithm) (quiet) | Reference pedometer algorithm with sample test vectors from the MEMS Industry Group. | accelerometer, steps | unknown | 9 | 2015-06 |
| [Smartwatch-Step-Count-Offline](https://github.com/m-nogas/Smartwatch-Step-Count-Offline) (quiet) | Python implementation of a published smartwatch step counting algorithm. | accelerometer, steps | unknown | 7 | 2019-05 |
| [UK Biobank steps and mortality analysis](https://github.com/OxWearables/UKB_steps_mortality) (quiet) | Statistical analysis code for the association between steps and mortality in UK Biobank data. | steps | unknown | 7 | 2023-07 |
| [steps](https://github.com/pipacs/steps) (quiet) | Small C++ step counter for accelerometer streams. | accelerometer, steps | unknown | 6 | 2012-08 |
| [RealtimeStepCounterForiOS](https://github.com/tsuboyan/RealtimeStepCounterForiOS) (quiet) | Real-time step counting for iOS from acceleration and attitude. | iPhone | unknown | 5 | 2019-01 |
| [OneStepAtATime](https://github.com/hermanwongkm/OneStepAtATime) (quiet) | C step counter using autocorrelation of accelerometer data. | accelerometer, steps | unknown | 4 | 2020-01 |
| [stepmetrics](https://github.com/jhmigueles/stepmetrics) | R package for step and cadence metrics from wearable step data (CRAN). | Fitbit, ActiGraph | LGPL-3.0 | 4 | 2026-12 |
| [stepcadence](https://github.com/jhuwit/stepcadence) | R package computing cadence metrics from NHANES step count data. | steps | GPL-3.0 | 0 | 2026-10 |
| [stepcount](https://cran.r-project.org/package=stepcount) | R interface to a Python module estimating step counts and activities from accelerometry. | accelerometer, steps, activity | MIT |  |  |
| [stepmetrics](https://cran.r-project.org/package=stepmetrics) | R package computing step and cadence metrics from ActiGraph AGD, Fitbit CSV and accelerometer files. | ActiGraph, Fitbit | AGPL-3.0 |  |  |

## Respiration

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [RRest](https://github.com/peterhcharlton/RRest) (quiet) | MATLAB toolbox of many algorithms estimating respiratory rate from ECG and PPG, with an assessment framework. | ppg-raw, ecg, respiration | unknown | 198 | 2023-12 |
| [dont-hold-your-breath](https://github.com/kieranabrennan/dont-hold-your-breath) (quiet) | Desktop app analysing breathing from the Polar H10 chest strap accelerometer alongside heart rate. | Polar H10 | MIT | 144 | 2023-04 |
| [Respiratory-Rate-PPG-ECG](https://github.com/Oucru-Innovations/Respiratory-Rate-PPG-ECG) | Derives respiratory rate from wearable ECG and PPG signals. | ppg-raw, ecg, respiration | unknown | 8 | 2026-10 |
| [RespiratoryRate](https://github.com/stephb23/RespiratoryRate) (quiet) | MATLAB files for estimating respiratory rate from PPG, accompanying a published study. | ppg-raw, respiration | unknown | 8 | 2021-03 |
| [acc_sensor_rr-python](https://github.com/MadMax93/acc_sensor_rr-python) (quiet) | Python implementation extracting respiration rate from accelerometer signals. | accelerometer, respiration | MIT | 7 | 2016-05 |
| [RRWaveNet](https://github.com/IoBT-VISTEC/RRWaveNet) (quiet) | Compact multiscale residual CNN estimating respiratory rate from PPG. | ppg-raw, respiration | MIT | 7 | 2024-07 |
| [BR-estimation-with-KS](https://github.com/dge996/BR-estimation-with-KS) (quiet) | MATLAB GUI estimating breathing rate with a Kalman smoother. | respiration | GPL-3.0 | 5 | 2020-05 |
| [correncoder_ppg_respiration](https://github.com/harryjdavies/correncoder_ppg_respiration) (quiet) | Deep convolutional model that extracts respiratory waveforms from PPG. | ppg-raw, respiration | MIT | 5 | 2023-10 |
| [RR_Estimation](https://github.com/kazemikianoosh/RR_Estimation) (quiet) | End-to-end explainable respiratory rate estimation from PPG with a multiscale CNN. | ppg-raw, respiration | MIT | 5 | 2024-10 |
| [breathing-rate-rsa](https://github.com/arturomoncadatorres/breathing-rate-rsa) (quiet) | Notebook implementing breathing rate estimation from heart rate (respiratory sinus arrhythmia). | ecg, respiration | MIT | 4 | 2022-06 |
| [edr](https://physionet.org/content/edr) | PhysioNet software deriving a respiration signal from ECG beat morphology. | ecg, respiration | ODC-By-1.0 |  |  |
| [puka](https://physionet.org/content/puka) | PhysioNet software detecting breaths in strain-gauge respiration recordings. | respiration | ODC-By-1.0 |  |  |
| [RespirAnalyzer](https://cran.r-project.org/web/packages/RespirAnalyzer/index.html) | R package with analysis functions for respiratory signals: breath detection, rate and variability. | respiration | MIT |  |  |

## Temperature, cycle and illness

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [AnomalyDetect](https://github.com/gireeshkbogu/AnomalyDetect) (quiet) | Python code that flags anomalous resting heart rate from smartwatch data as an early illness signal. | Fitbit | MIT | 33 | 2022-06 |
| [NightSignal](https://github.com/StanfordBioinformatics/wearable-infection) (quiet) | Stanford's rule-based alert that flags possible infection from overnight resting heart rate on Fitbit and Apple Watch data. | Fitbit, Apple Watch | Apache-2.0 | 18 | 2021-09 |
| [LAAD](https://github.com/gireeshkbogu/LAAD) (quiet) | LSTM autoencoder detecting abnormal resting heart rate during COVID-19 infection from smartwatch data. | Fitbit | MIT | 12 | 2021-01 |
| [mcphases example scripts](https://github.com/chai-toronto/mcphases) | Example analysis scripts from the authors of the mcPHASES dataset of Fitbit, glucose and hormone data across menstrual cycles. | Fitbit Sense | unknown | 10 | 2025-12 |
| [menstrualcycleR](https://github.com/eisenlohrmoullab/menstrualcycleR) | R package that prepares longitudinal menstrual-cycle data and models outcomes across cycle phase. | cycle | GPL-3.0 | 8 | 2026-12 |
| [CovIdentify](https://github.com/DigitalBiomarkerDiscoveryPipeline/CovIdentify) (quiet) | Features from wearable heart rate and steps to track and predict COVID-19 infection. | Fitbit, Garmin | MIT | 5 | 2022-04 |
| [mcanalysis](https://github.com/kyradelray/mcanalysis) | Package that models how wearable and self-reported outcomes change across the days of the menstrual cycle. | cycle | MIT | 3 | 2026-03 |
| [garmin-training-analytics](https://github.com/hakan-ay/garmin-training-analytics) | SQL pipeline and dashboard applying the NightSignal illness rule, Plews HRV baseline and TRIMP load to Garmin data. | Garmin | unknown | 0 | 2026-10 |
| [hormone-from-physiology](https://github.com/skykauf/hormone-from-physiology) | Cycle-phase classifier and LH-surge detector from Fitbit resting heart rate and nightly wrist temperature, scored on hormone-labelled data. | Fitbit Sense | MIT | 0 | 2026-09 |
| [womens-health-ml](https://github.com/YaaOppong/womens-health-ml) | Cycle-phase models on mcPHASES Fitbit data that compare wearable physiology with cycle day alone as a predictor. | Fitbit Sense | MIT | 0 | 2026-08 |

## Readiness, recovery and strain scores

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [geniemax-core](https://github.com/satayutata/geniemax-core) | Swift health-analytics engine computing recovery, sleep and HRV scores from Apple Health data. | Apple Watch, WHOOP | MIT | 159 | 2026-06 |
| [pulse](https://github.com/Luraxx/pulse) | Swift readiness tracker computing WHOOP-style scores for the Fitbit Air from the Google Health API. | Fitbit Air | Apache-2.0 | 64 | 2026-12 |
| [analytics](https://github.com/OpenStrap/analytics) | Open recovery, strain and sleep scores computed from WHOOP band heart data, written in Dart. | WHOOP 4.0, WHOOP 5.0, WHOOP MG, WHOOP | AGPL-3.0 | 18 | 2026-12 |
| [Fitbit-Sleep-Score](https://github.com/JoBe10/Fitbit-Sleep-Score) (quiet) | Notebook that reverse-engineers how the Fitbit sleep score relates to the sleep and heart data behind it. | Fitbit | unknown | 13 | 2020-08 |
| [zepp-health-analytics](https://github.com/n0Pnyk/zepp-health-analytics) | Python scoring engine for Zepp/Amazfit exports: recovery, sleep and training scores. | Amazfit | MIT | 7 | 2026-10 |
| [Watch2Whoop](https://github.com/SongyuQi-Francisco/Watch2Whoop) | Python WHOOP-style recovery, strain and sleep analysis from Apple Health exports. | Apple Watch | AGPL-3.0 | 6 | 2026-12 |
| [ios-core](https://github.com/superageapp/ios-core) | Reference Swift implementation of a fitness-age score from HealthKit data. | Apple Watch | Apache-2.0 | 4 | 2026-10 |
| [whoopsy](https://github.com/nousacademy/whoopsy) | Swift health-analytics package with recovery and readiness style scores from HealthKit. | Apple Watch | Apache-2.0 | 3 | 2026-11 |

## Falls and seizures

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [PebbleSeizureDetect](https://github.com/PebbleSeizureDetect/PebbleSeizureDetect) (quiet) | Seizure detection and alerting on Pebble watches from wrist accelerometry. | Pebble | GPL-3.0 | 203 | 2016-04 |
| [Posture-and-Fall-Detection-System-Using-3D-Motion-Sensors](https://github.com/Health-Devices-Research-Group/Posture-and-Fall-Detection-System-Using-3D-Motion-Sensors) (quiet) | Supervised posture classifier and fall detection from body-worn 3D motion sensors. | accelerometer | unknown | 54 | 2018-06 |
| [OpenSeizureDatabase](https://github.com/OpenSeizureDetector/OpenSeizureDatabase) | Toolkit for building and analysing a database of seizure and false-alarm events from wrist detectors, used to test algorithms. | Garmin, PineTime, Bangle.js | mixed, application | 20 | 2026-10 |
| [LEBRef](https://github.com/xm2284/LEBRef) | Training and evaluation code for continuous wrist-worn fall detection with event-bag refinement. | accelerometer | MIT | 10 | 2026-10 |
| [Body-area network fall detection](https://github.com/Kunal70616c/Fall-Detection-and-Alert-System-Using-Body-Area-Network) | IoT fall-detection and alert system built on wearable sensors, with a random-forest classifier and a MAX30100 sensor. | heart-rate, spo2 | MIT | 7 | 2025-06 |
| [ozone](https://github.com/godwin-binoy/ozone) | Rust seizure detection algorithm from accelerometer and gyroscope data. | accelerometer, gyroscope | unknown | 4 | 2026-09 |
| [ecg_seizure_detection_benchmarks](https://github.com/Aura-healthcare/ecg_seizure_detection_benchmarks) (quiet) | Benchmarks of seizure detection from ECG-derived HRV features. | hrv, ecg | MIT | 3 | 2022-05 |

## EMG

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [EMG-Feature-Extraction-Toolbox](https://github.com/JingweiToo/EMG-Feature-Extraction-Toolbox) (quiet) | Toolbox of 40 EMG feature extraction methods. | emg | BSD-3-Clause | 106 | 2021-01 |
| [ICASSP2019_TCN](https://github.com/DSIP-UPatras/ICASSP2019_TCN) (quiet) | Temporal convolutional network for sEMG gesture recognition. | emg | MIT | 68 | 2019-11 |
| [musclesyneRgies](https://github.com/alesantuz/musclesyneRgies) | R package extracting muscle synergies from EMG. | emg | unknown | 55 | 2026-11 |
| [EMG_SignalClassification](https://github.com/kaviles22/EMG_SignalClassification) (quiet) | Preprocessing and classification of EMG signals with TensorFlow Lite deployment. | emg | unknown | 37 | 2023-09 |
| [subvocalization-emg](https://github.com/MateusAquino/subvocalization-emg) (quiet) | Records and trains subvocalization EMG data with the OpenBCI Cyton. | OpenBCI Cyton | BSD-3-Clause | 23 | 2024-09 |

## Gesture and behaviour detection

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [handwash](https://github.com/edi-riga/handwash) (quiet) | Classifies hand-washing movements according to WHO steps with neural networks. | accelerometer | unknown | 23 | 2023-12 |
| [HandsFreeWear](https://github.com/jsalatas/HandsFreeWear) (quiet) | Android Wear code recognising wrist gestures from the watch accelerometer to control the phone. | Wear OS | GPL-3.0 | 11 | 2018-11 |
| [wear-your-scales](https://github.com/april-tools/wear-your-scales) (quiet) | Code for monitoring mood-disorder symptoms from multivariate wearable time-series sensor data. |  | MIT | 10 | 2024-03 |
| [tang_pervhealth_14](https://github.com/qutang/tang_pervhealth_14) (quiet) | Dataset and code for detecting puffing and smoking from wrist accelerometers. | accelerometer | MIT | 1 | 2020-12 |

## Gadgetbridge database

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [miband_analytics](https://github.com/ckesc/miband_analytics) (quiet) | Desktop analytics for Mi Band data taken from a Gadgetbridge database. | Mi Band | unknown | 95 | 2018-04 |
| [miband2_analysis](https://framagit.org/chabotsi/miband2_analysis) | Analysis scripts for Mi Band 2 data from a Gadgetbridge database. | Mi Band 2 | unknown |  |  |

## Aggregation

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [tasrif](https://github.com/qcri/tasrif) (quiet) | Python library for processing wearable data from fitness trackers. | Fitbit | BSD-3-Clause | 16 | 2022-11 |

## Biofeedback

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [exciteometer](https://github.com/luisqtr/exciteometer) | Unity plugin integrating physiological signals into XR experiences. | heart-rate, eda | GPL-3.0 | 51 | 2026-06 |

## EEG

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [pybci](https://github.com/LMBooth/pybci) | Python framework for real-time BCIs on LSL with PyTorch, scikit-learn and TensorFlow. | eeg | MIT | 33 | 2025-07 |

## Empatica

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [empaticaHRV](https://github.com/Jegama/empaticaHRV) (quiet) | Computes HRV from Empatica E4 inter-beat data. | Empatica E4 | GPL-3.0 | 17 | 2017-11 |

## Mood

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [big-mood-detector](https://github.com/Clarity-Digital-Twin/big-mood-detector) | Mood-episode detector from Apple Health sleep and activity data. | Apple Watch | Apache-2.0 | 32 | 2025-08 |

## Polar

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [every-breath-you-take](https://github.com/kieranabrennan/every-breath-you-take) (quiet) | HRV breathing-training app that reads RR intervals and chest motion from a Polar H10. | Polar H10 | MIT | 651 | 2024-10 |

## Samsung

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [peck-it-health](https://github.com/wonderchook/peck-it-health) | Wear OS app estimating blood pressure on a Galaxy Watch 7 from signals read through the Samsung Health Sensor SDK. | Galaxy Watch7 | unknown | 1 | 2026-03 |

## Study data

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [MDEN](https://github.com/DepressionCenter/MDEN) | University of Michigan code for cleaning mobile sleep and activity data from Fitbit studies. | Fitbit | GPL-3.0 | 5 | 2026-09 |

## Xiaomi

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [bodymiscale](https://github.com/dckiller51/bodymiscale) | Home Assistant integration computing body-composition estimates from Xiaomi scale readings. | Xiaomi Mi Body Composition Scale 2 | Apache-2.0 | 355 | 2026-12 |
