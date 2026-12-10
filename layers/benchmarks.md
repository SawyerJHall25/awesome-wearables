# Benchmarks

Leaderboards, challenges and shared tasks for comparing methods on wearable data.

79 projects in 15 groups. Generated from [`data/projects/benchmarks.jsonl`](../data/projects/benchmarks.jsonl); to add one, see [CONTRIBUTING](../CONTRIBUTING.md). [Back to the index](../README.md).

[Challenges](#challenges) · [Signal benchmarks](#signal-benchmarks) · [Activity](#activity) · [Glucose](#glucose) · [Foundation-model suites](#foundation-model-suites) · [LLM health evals](#llm-health-evals) · [Kaggle](#kaggle) · [ECG](#ecg) · [Digital phenotyping](#digital-phenotyping) · [EEG](#eeg) · [Sleep](#sleep) · [Biosignals](#biosignals) · [Emotion](#emotion) · [Research platforms](#research-platforms) · [Time series](#time-series)

## Challenges

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [e-Prevention ICASSP 2024 Signal Processing Grand Challenge](https://github.com/filby89/spgc-eprevention-icassp2024) (quiet) | Baselines for detecting psychotic and non-psychotic relapse from months of smartwatch motion, heart rate, sleep and step data. | Samsung Gear S3 | application | 7 | 2023-12 |
| [BEAT-PD DREAM Challenge](https://www.synapse.org/Synapse:syn20825169) | Predict Parkinson's medication state, dyskinesia and tremor severity from consumer smartwatch accelerometer data matched to symptom reports. | accelerometer | proprietary, application |  |  |
| [EEG/EMG Foundation Challenge 2026](https://neural-interfaces26.github.io) | NeurIPS 2026 competition with a sleep-onset track on consumer Muse headband EEG and a wrist sEMG-to-pose track. | Muse headband | unknown |  |  |
| [George B. Moody PhysioNet Challenge 2026: cognitive impairment from sleep](https://moody-challenge.physionet.org/2026) | Predict future cognitive impairment from a sleep study plus demographics; training PSG on Kaggle, example and scoring code, official leaderboard. | ecg, respiration, sleep, eeg | mixed, registration |  |  |
| [IEEE Signal Processing Cup 2015 (IEEEPPG)](https://zenodo.org/records/3902710) | Wrist PPG (two channels) and accelerometer with chest ECG reference at 125 Hz during running; the standard test for heart rate under motion. | wristband PPG prototype | CC-BY-4.0 |  |  |
| [IEEE Signal Processing Cup 2015 PPG](https://sites.google.com/site/researchbyzhang/ieeespcup2015) | Competition training and test recordings of wrist PPG during exercise, for heart-rate tracking at 125 Hz. | heart-rate, ppg-raw | application |  |  |
| [Muse sleep-onset EEG challenge dataset](https://nemar.org/dataset/nm000287) | 540 at-home four-channel Muse headband EEG recordings from 203 participants, for sleep-onset prediction. | Muse | CC-BY-NC-SA-4.0 |  |  |
| [Parkinson's Disease Digital Biomarker DREAM Challenge](https://www.synapse.org/Synapse:syn8717496) | Extract features from phone accelerometer and gyroscope walking and balance tests (mPower) that predict Parkinson's diagnosis. | accelerometer, gyroscope | proprietary, application |  |  |
| [PhysioNet/CinC Challenge 2000: Apnea-ECG](https://physionet.org/content/challenge-2000) | Screen and annotate sleep apnea minute by minute from a single overnight ECG lead at 100 Hz; open data and results tables. | ecg, respiration, sleep | ODC-By-1.0 |  |  |
| [PhysioNet/CinC Challenge 2011: ECG quality on mobile phones](https://physionet.org/content/challenge-2011) | Judge whether an ECG captured by a layperson is good enough to read, with an on-phone event; open data and final score tables. | ecg | ODC-By-1.0 |  |  |
| [PhysioNet/CinC Challenge 2014: Robust heart beat detection](https://physionet.org/content/challenge-2014) | Find heartbeats in multichannel records using ECG, blood pressure and fingertip PPG together; sample detector, training data and ranked scores. | ppg-raw, ecg, blood-pressure | ODC-By-1.0 |  |  |
| [PhysioNet/CinC Challenge 2017: AF from a short single-lead ECG](https://physionet.org/content/challenge-2017) | Classify AF, normal, other and noisy rhythms from 8,528 short single-lead ECGs recorded on an AliveCor handheld device; scoring code and ranked entries. | AliveCor | ODC-By-1.0 |  |  |
| [PhysioNet/CinC Challenge 2018: You Snooze You Win](https://physionet.org/content/challenge-2018) | Detect arousals in 1,985 overnight sleep-lab recordings (EEG, EOG, EMG, ECG, SpO2 at 200 Hz); scoring code in Python and MATLAB plus results. | ecg, spo2, sleep, eeg | ODC-By-1.0 |  |  |
| [PhysioNet/CinC Challenge 2021: Will Two Do?](https://physionet.org/content/challenge-2021) | ECG diagnosis from 12, 6, 4, 3 and 2 leads over 88,000 training records, testing how far reduced-lead devices can go; evaluation code and leaderboard. | ecg | CC-BY-4.0 |  |  |
| [SPHERE challenge activity dataset](https://data.bris.ac.uk/data/dataset/8gccwpx47rav19vk8x4xapcog) | Wrist acceleration in an instrumented home, with environmental and vision sensors, for daily-living activity recognition. | accelerometer | application |  |  |

## Signal benchmarks

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [PulseImpute](https://github.com/rehg-lab/pulseimpute) (quiet) | Benchmark for filling gaps in ECG and PPG using missingness patterns taken from real mobile-health recordings; data scripts and checkpoints. | ppg-raw, ecg | MIT | 29 | 2024-11 |
| [ecg-representation-clustering](https://github.com/TheAxeC/ecg-representation-clustering) | Benchmark of ECG representations for unsupervised arrhythmia clustering on PTB-XL and MIT-BIH data. | ecg | MIT | 3 | 2026-12 |
| [MIMIC-III-Ext-PPG benchmarks](https://github.com/AI4HealthUOL/MIMIC-III-Ext-PPG_benchmarking) | Baselines for deriving AF, heart rate, respiratory rate, blood pressure and more from PPG on the MIMIC-III-Ext-PPG dataset. | heart-rate, ppg-raw, respiration, blood-pressure | MIT, credentialed | 1 | 2026-03 |
| [UTSA-PPG](https://github.com/utsanpb2-234/UTSA-PPG) | Wrist and finger PPG with accelerometer, Holter ECG reference, and Fitbit Charge 6 and O2Ring outputs, for testing HR and HRV estimation. | Fitbit Charge 6, Wellue O2Ring | MIT | 1 | 2025-08 |
| [GalaxyPPG_HRV](https://github.com/NibrasAz7/GalaxyPPG_HRV) | Scores four PPG beat detectors and an ensemble on Galaxy Watch 5 and Empatica E4 wrist PPG against Polar H10 ECG, beat by beat, across six activity conditions. | Samsung Galaxy Watch 5, Empatica E4, Polar H10 | MIT | 0 | 2026-12 |
| [hormonesignal-bench](https://github.com/ccamposlozano/hormonesignal-bench) | Benchmark harness comparing wearable features for four-phase menstrual cycle classification on the mcPHASES data. | Fitbit Sense | MIT | 0 | 2026-07 |
| [PPG-PRV Benchmark](https://github.com/aphassler/ppg-prv-benchmark) | Scores six PPG beat detectors on beat-interval and HRV (RMSSD) error rather than detection F1, on resting finger PPG with ECG reference. | heart-rate, hrv, ppg-raw | MIT | 0 | 2026-09 |
| [BigIdeasLab_STEP: smartwatch heart rate vs ECG](https://physionet.org/content/bigideaslab-step-hr-smartwatch/1.0) | Heart rate from six consumer wearables (Apple Watch 4, Fitbit, Garmin, Mi Band, Empatica, Biovotion) against an ECG patch across skin tones and activities. | Apple Watch 4, Fitbit Charge 2, Garmin Vivosmart 3, Xiaomi Mi Band, Empatica E4, Biovotion Everion | proprietary, registration |  |  |
| [EgoInertia-MI motor impairment benchmark](https://zenodo.org/doi/10.5281/zenodo.21128232) | Synchronized egocentric video and inertial sensor recordings of daily and motor tasks under simulated impairment. | accelerometer, gyroscope | unknown |  |  |
| [Monash/UEA/UCR TSER archive (PPG tasks)](http://tseregression.org) | Regression benchmark archive with published results for 13 methods; includes heart rate from PPG-DaLiA and IEEE SP Cup PPG, and BIDMC HR, RR and SpO2. | heart-rate, ppg-raw, accelerometer, spo2, respiration | mixed |  |  |
| [OpenOximetry Repository](https://physionet.org/content/openox-repo/1.1.1) | Paired pulse-oximeter SpO2 and arterial SaO2 with PPG, skin-colour measurements and vitals, for checking oximeter accuracy across skin tones. | ppg-raw, spo2 | proprietary, registration |  |  |
| [PRISM heart-rate imputation benchmark](https://zenodo.org/doi/10.5281/zenodo.21241007) | Benchmark built from two public wearable heart-rate datasets for scoring heart-rate imputation methods. | heart-rate | CC-BY-4.0 |  |  |
| [WBAN-OBAB on-body attack benchmark](https://ieee-dataport.org/documents/wban-obab-body-attack-benchmark-wireless-body-area-network-intrusion-detection) | Intrusion-detection benchmark with features from wearable physiological recordings of 22 healthy subjects, plus synthetic attacks. |  | CC-BY-4.0, registration |  |  |

## Activity

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [wear](https://github.com/mariusbock/wear) | WEAR: outdoor sports dataset for wearable and egocentric activity recognition with baselines. | accelerometer, activity | unknown | 30 | 2026-06 |
| [WHAR Datasets](https://github.com/teco-kit/whar-datasets) | Python library that downloads and converts many wearable HAR datasets into one format so methods can be compared on the same splits. | accelerometer, gyroscope, activity | MIT | 23 | 2026-11 |
| [BenchHAR (HAR-Bench)](https://github.com/saiketa/HAR-Bench) | Benchmarks eight self-supervised HAR methods across 14 public accelerometer and gyroscope datasets under subject, device and body-position shifts. | accelerometer, gyroscope, activity | unknown | 8 | 2026-10 |
| [HARENA](https://github.com/teco-kit/HARena) | Living HAR leaderboard: one protocol over 29 public datasets and 19 models, ranking unseen-subject F1 against latency, memory and energy on phone, watch, MCU. | accelerometer, gyroscope, activity | unknown | 4 | 2026-12 |
| [WAVES](https://github.com/WAVES-Collaborative/WAVES) | R package that runs many open wrist-accelerometer algorithms for activity, energy, steps and sleep against collaborators' validation data. | accelerometer, sleep, steps, activity, energy | MIT | 2 | 2026-12 |
| [Wearable fall detection under real-world scarcity (fall-lm)](https://github.com/mlgig/fall-lm) | Streaming evaluation pipeline comparing motion representations for wearable fall detection on real falls (FARSEEING) and simulated falls (FallAllD). | accelerometer | unknown | 1 | 2026-10 |
| [3rd WEAR Dataset Challenge @ HASCA 2026](https://www.kaggle.com/competitions/3rd-wear-dataset-challenge-hasca-2026) | Recognise 18 outdoor workout activities from inertial windows (plus video features) on unseen participants; Kaggle leaderboards, macro-F1. | accelerometer, activity | CC-BY-NC-SA-4.0, registration |  |  |
| [DAGHAR](https://zenodo.org/records/13987073) | Six public smartphone accelerometer HAR datasets harmonised (units, rate, labels, user splits) to test cross-dataset adaptation and generalisation. | accelerometer, activity | CC-BY-4.0 |  |  |
| [OpenPack Challenge](https://open-pack.github.io/challenge2022) | Recognise ten packaging work operations from four wearable IMUs plus keypoints and IoT logs; Codalab-scored competition with code checks. | accelerometer, gyroscope, activity | CC-BY-NC-SA-4.0 |  |  |
| [OpenWatch](https://huggingface.co/datasets/pietrobonazzi/openwatch) | Benchmark of 59 hand gestures recorded by a custom smartwatch with PPG, accelerometer and gyroscope, for wrist gesture recognition. | ppg-raw, accelerometer, gyroscope | CC-BY-4.0, registration |  |  |
| [SHL Activity Recognition Challenge](http://www.shl-dataset.org/challenges) | Yearly challenge on recognising eight locomotion and transport modes from smartphone motion data; 2025-2026 editions require frozen foundation models. | accelerometer, gyroscope, activity, gps | registration |  |  |
| [WristHARBench](https://huggingface.co/datasets/Zipeng365/WristHARBench) | Suite of wrist-accelerometer activity tasks built from public datasets (CAPTURE-24, WISDM watch and others) with fixed participant-held-out splits. | accelerometer, activity | unknown |  |  |

## Glucose

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [GlucoFM-Bench](https://github.com/Augmented-Health-Lab/GlucoseML_benchmark) | Evaluates time-series foundation models and baselines on glucose forecasting at 15-90 minutes, zero-, few- and full-shot, over pooled public CGM data. | glucose | unknown | 4 | 2026-11 |
| [MetaboNet-Glucose benchmark and leaderboard](https://github.com/replicahealth/glucose-prediction-submission-toolkit) | Scoring kit for MetaboNet glucose forecasting: submit 30-120 minute predictions, scored by RMSE, MARD and DTS on a live leaderboard and a yearly round. | glucose | unknown | 4 | 2026-08 |
| [CGM forecasting with TSFMs and diet](https://github.com/BowenZhang2001/CGM_Forecasting) | Evaluates zero-shot and fine-tuned time-series foundation models, plus meal context, on eight public CGM datasets. | glucose | MIT | 3 | 2026-02 |
| [MetaboNet-Bench](https://github.com/njeffrie/MetaboNet-Bench) | Reproduces the MetaboNet forecasting baselines (LSTM, UniTS, GluForecast, Gluformer, ridge, LightGBM) on the public MetaboNet test split. | glucose | unknown | 2 | 2026-12 |
| [CGM TSFM benchmark (AI-READI)](https://github.com/aireadi-ml4h/cgm-tsfm-benchmark) | Benchmarks general and CGM-specific foundation models for personal glucose forecasting on the AI-READI cohort. | glucose | registration | 1 | 2026-11 |
| [FairGlucoseBench](https://github.com/JHU-CDHAI/FairGlucoseBench) | Tests whether glucose forecasters (statistical, neural, TimeGPT, LLMs) are equally accurate across 12 age, sex and diabetes-type groups of CGM users. | glucose | application | 0 | 2026-11 |
| [BGLP Challenge (OhioT1DM)](https://sites.google.com/view/kdh-2020/bglp-challenge) | Blood glucose prediction challenge on OhioT1DM: 12 people's CGM, insulin, meals, events and fitness-band data over 8 weeks; 30 and 60 min horizons. | Basis Peak, Empatica Embrace, Medtronic 530G/630G pumps | proprietary, application |  |  |
| [GlucoTune leaderboard](https://unimib-islab.github.io/glucotune/leaderboard) | Interactive table of glucose forecasting results across datasets, horizons and preprocessing settings, with error grids and downloadable results. | glucose | unknown |  |  |

## Foundation-model suites

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [OpenMHC](https://github.com/AshleyLab/OpenMHC) | Benchmark and leaderboard for wearable foundation models on My Heart Counts HealthKit data: outcome prediction, imputation and forecasting tracks. | Apple Watch, iPhone | mixed, application | 119 | 2026-12 |
| [SignalMC-MED](https://github.com/fregu856/SignalMC-MED) | Benchmark of biosignal foundation models on synchronised 10-minute single-lead ECG and PPG from 22,256 emergency department visits. | ppg-raw, ecg | MIT, credentialed | 12 | 2026-03 |
| [PPG-Bench](https://github.com/mannas-ai/ppg-bench) | Harness that scores any PPG encoder on 9 datasets and 17 tasks (incl. PPG-DaLiA, WESAD, WildPPG, DREAMT) with probes and fine-tuning. | heart-rate, ppg-raw, sleep, blood-pressure, stress | GPL-3.0 | 5 | 2026-10 |
| [Movement foundation-model benchmark](https://github.com/AI4HealthUOL/movement-fm-benchmarking) | Compares four open accelerometer foundation models with supervised baselines on 19 activity, clinical and physiology tasks. | accelerometer, sleep, activity | MIT | 3 | 2026-08 |
| [leaf-eeg](https://github.com/yyds-8686/leaf-eeg) | Tests how EEG foundation models (LaBraM, CBraMod, BIOT, EEGPT) hold up at the few channels a wearable headset has. | eeg | MIT | 2 | 2026-12 |
| [PPG foundation models for biological age (ppg-age-benchmark)](https://github.com/Misterbra/ppg-age-benchmark) | Linear-probe comparison of open PPG foundation models (Pulse-PPG, PaPaGei-S) and HR/HRV baselines for predicting age from PPG on VitalDB. | hrv, ppg-raw | MIT | 1 | 2026-03 |
| [IMU-Bench](https://github.com/SPICExLAB/imubench) | Benchmark of wrist IMU representations over kinematic, activity and clinical tasks; this repo is the static site holding its task cards and leaderboard. | accelerometer, gyroscope, activity | unknown | 0 | 2026-12 |

## LLM health evals

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Health Agent Environment (HAEnv)](https://github.com/thetahealth/Health-Agent-Environment) | Synthetic longitudinal patients (labs, meds, home and wearable streams) with code-derived gold answers and a published results board for health agents. | heart-rate, glucose, blood-pressure | MIT | 326 | 2026-12 |
| [MoveBench](https://github.com/Keep-Tech/MoveBench) | Chinese benchmark of LLMs as sports and health coaches: training-plan generation, sports-data analysis and knowledge questions, with a leaderboard. | heart-rate, activity | unknown | 49 | 2026-11 |
| [WearableQA](https://github.com/facebookresearch/WearableQA) | 4,084 ten-option questions over up to 500 days of real wearable data, blood biomarkers and demographics for 200 users, testing data and health reasoning. | heart-rate, sleep, steps, activity | CC-BY-NC-4.0 | 27 | 2026-09 |
| [SensorQA](https://github.com/benjamin-reichman/SensorQA) | 5.6K human-written questions and answers about weeks of phone and smartwatch activity data (ExtraSensory), with baselines for edge devices. | accelerometer, activity | unknown | 20 | 2025-04 |
| [PhysioBench](https://github.com/Leanna97/PhysioBench) | Question-answering benchmark for models reading ECG, EEG, PPG and PSG waveforms, built from 22 source datasets the user downloads. | ppg-raw, ecg, sleep, eeg | MIT | 2 | 2026-07 |
| [PH-LLM sleep and fitness case studies](https://github.com/Google-Health/consumer-health-research/tree/main/phllm) | Released expert-written sleep and fitness coaching case studies built from aggregated wearable data, with rubrics, AutoEval ratings and exam-style MCQ code. | Fitbit, Pixel Watch | Apache-2.0 |  |  |

## Kaggle

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Kaggle: BrisT1D Blood Glucose Prediction Competition](https://www.kaggle.com/competitions/brist1d) | Forecast blood glucose an hour ahead from CGM, insulin, carbs and smartwatch activity and heart rate of young adults with type 1 diabetes. | heart-rate, steps, activity, glucose | registration |  |  |
| [Kaggle: Child Mind Institute - Detect Sleep States](https://www.kaggle.com/competitions/child-mind-institute-detect-sleep-states) | Detect sleep onset and wake events in multi-day wrist accelerometer recordings; public and private leaderboards plus shared winning solutions. | accelerometer, sleep | registration |  |  |
| [Kaggle: Child Mind Institute - Problematic Internet Use](https://www.kaggle.com/competitions/child-mind-institute-problematic-internet-use) | Relate children's physical activity data, including wrist actigraphy series, to problematic internet use severity; leaderboards and notebooks. | accelerometer, activity | registration |  |  |
| [Kaggle: CMI - Detect Behavior with Sensor Data](https://www.kaggle.com/competitions/cmi-detect-behavior-with-sensor-data) | Classify body-focused repetitive behaviours such as hair pulling from a wrist-worn device's motion and other sensors; leaderboards and code. | accelerometer, gyroscope, skin-temperature | registration |  |  |
| [Kaggle: Parkinson's Freezing of Gait Prediction](https://www.kaggle.com/competitions/tlvmc-parkinsons-freezing-gait-prediction) | Detect freezing-of-gait events from wearable motion sensor recordings of people with Parkinson's, in lab and daily life; leaderboards and solutions. | accelerometer, activity | registration |  |  |

## ECG

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [ecg_ptbxl_benchmarking](https://github.com/helme/ecg_ptbxl_benchmarking) | Benchmarks of deep learning ECG analysis on the PTB-XL dataset. | ecg | GPL-3.0 | 326 | 2025-06 |
| [ECG-Bench](https://github.com/willxxy/ECG-Bench) (archived) | Benchmark framework for generative ECG-language models. | ecg | MIT | 50 | 2026-02 |
| [ECG-Language-Models](https://github.com/ELM-Research/ECG-Language-Models) | Training and evaluation framework for ECG-language models. | ecg | MIT | 20 | 2026-12 |

## Digital phenotyping

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [GLOBEM](https://github.com/UW-EXP/GLOBEM) (quiet) | Platform and multi-year phone plus Fitbit data testing whether depression-detection models generalise across years and cohorts; reimplements published methods. | Fitbit | Apache-2.0, credentialed | 352 | 2024-01 |
| [Neurai-VN benchmark](https://github.com/neurai-vn/Neurai-VN-benchmark) | Standard ML pipelines for depression and anxiety classification from two weeks of phone and wearable sensing in 100 Vietnamese adults. | heart-rate, sleep, steps, activity | application | 3 | 2026-08 |

## EEG

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [moabb](https://github.com/NeuroTechX/moabb) | Benchmark and dataset collection for brain-computer interface algorithms. | eeg | BSD-3-Clause | 1.1k | 2026-12 |
| [Ear-EEG FM Benchmark checkpoints](https://huggingface.co/Zachary1150/ear-eeg-fm-benchmark-loso) | 386 leave-one-subject-out checkpoints from a benchmark of EEG foundation models on in-ear versus scalp EEG sleep staging. | sleep, eeg | unknown |  |  |

## Sleep

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [SLEEPYLAND](https://github.com/biomedical-signal-processing/sleepyland) | Sleep-staging evaluation framework with pretrained models and one protocol across many PSG datasets, in- and out-of-domain, shipped in Docker. | sleep, eeg | MIT | 54 | 2026-11 |
| [eval_ssl_ssc](https://github.com/emadeldeen24/eval_ssl_ssc) (quiet) | Code comparing self-supervised methods for sleep staging from single-channel EEG when only few labelled nights exist. | sleep, eeg | MIT | 46 | 2023-09 |

## Biosignals

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [biodg](https://github.com/aristotelisballas/biodg) | BioDG: framework to evaluate domain generalisation on biosignals. | ecg, eeg | Apache-2.0 | 27 | 2025-12 |

## Emotion

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [egoEMOTION](https://github.com/eth-siplab/egoEMOTION) | Code for egoEMOTION: egocentric vision and physiological signals for emotion recognition. | ppg-raw, eda | unknown | 33 | 2026-01 |

## Research platforms

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [EmotiBit biometric validation methods](https://github.com/EmotiBit/Biometric_Validation_Methods) | Standard tests, device protocols and datasets for scoring wearable algorithms against ground-truth devices. | EmotiBit | MIT | 0 | 2026-04 |

## Time series

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [AdaTime](https://github.com/emadeldeen24/AdaTime) (quiet) | Benchmark suite for domain adaptation on time series including human activity data. | accelerometer | MIT | 242 | 2023-06 |
