# Models

Pretrained and foundation models for wearable signals.

189 projects in 15 groups. Generated from [`data/projects/models.jsonl`](../data/projects/models.jsonl); to add one, see [CONTRIBUTING](../CONTRIBUTING.md). [Back to the index](../README.md).

[LLM agents](#llm-agents) · [Motion](#motion) · [Sleep](#sleep) · [PPG](#ppg) · [ECG](#ecg) · [Multimodal](#multimodal) · [ECG (12-lead clinical)](#ecg-12-lead-clinical) · [EEG headband](#eeg-headband) · [General time series](#general-time-series) · [Glucose](#glucose) · [EMG](#emg) · [EDA](#eda) · [Model hubs](#model-hubs) · [On-device](#on-device) · [Periodic](#periodic)

## LLM agents

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [OpenTSLM](https://github.com/OpenTSLM/OpenTSLM) | Time-series language models (soft-prompt and Flamingo variants on Llama 3.2 and Gemma 3) that reason in text over ECG, accelerometer HAR and sleep signals. | ecg, accelerometer, sleep, eeg | MIT | 1.3k | 2026-07 |
| [ChatTS](https://github.com/NetManAIOps/ChatTS) | Multimodal LLM that takes raw time series alongside text for question answering and reasoning; general-purpose, not trained on wearable data. |  | MIT | 499 | 2026-07 |
| [IronM](https://github.com/thetahealth/ironm) | Open-source AI fitness coach using your own LLM that plans training and food from workouts, sleep and context, with Apple Health and Oura inputs. | Apple Watch, Oura Ring | Apache-2.0 | 383 | 2026-12 |
| [SpeziLLM](https://github.com/StanfordSpezi/SpeziLLM) | Swift package for adding on-device, OpenAI or local-network LLMs to iOS health apps built on Stanford Spezi; the LLM layer under HealthGPT-style apps. | iPhone, Apple Watch | MIT | 290 | 2026-12 |
| [GymCoach](https://github.com/gymcoach-app/gymcoach) | Self-hosted workout tracker whose weekly AI coaching runs on Claude, OpenRouter or a local model; imports from Apple Health, Strava and Garmin. | Apple Watch, Garmin | MIT | 208 | 2026-12 |
| [OpenCHA (Conversational Health Agents)](https://github.com/Institute4FutureHealth/CHA) | Python framework for building LLM health agents that orchestrate data sources, analysis tools and knowledge bases; used for wearable-signal agents. |  | MIT | 150 | 2025-11 |
| [SensorLLM](https://github.com/cruiseresearchgroup/SensorLLM) | Two-stage training code that aligns an LLM with motion-sensor time series via a time-series encoder, for activity recognition on five public HAR sets. | accelerometer, gyroscope, activity | mixed | 116 | 2026-06 |
| [Health-LLM](https://github.com/mitmedialab/Health-LLM) (quiet) | Prompting and fine-tuning code that tests 12 LLMs on 10 health predictions from Fitbit and Apple Watch daily data (PMData, LifeSnaps, GLOBEM, AW_FB). | Fitbit, Apple Watch | MIT | 108 | 2024-08 |
| [PLSI (Personal Longevity State Interface)](https://github.com/Insilico-org/plsi) | Turns a personal health record and Apple Health or Google Health data into a deidentified event log and state document for an agent to propose screened actions. | Apple Watch | MIT | 100 | 2026-12 |
| [HiMe](https://github.com/thinkwee/HiMe) | Self-hosted personal health agent that ingests Apple Watch and iPhone data in real time and sends proactive, chart-backed insights via app or chat. | Apple Watch, iPhone | PolyForm-Noncommercial-1.0.0 | 77 | 2026-10 |
| [PHIA (Personal Health Insights Agent)](https://github.com/yahskapar/personal-health-insights-agent) | Code-writing ReAct agent that answers questions over a person's wearable day summaries, with 4,000 objective and 172 open-ended evaluation queries. | heart-rate, hrv, sleep, steps, activity | CC-BY-NC-4.0 | 77 | 2026-08 |
| [SleepLM](https://github.com/yang-ai-lab/SleepLM) | Sleep-language model that writes targeted text (brain, cardiac, respiratory) from 10-channel PSG epochs at 64 Hz and embeds signals and text together. | ecg, spo2, respiration, sleep, eeg | MIT | 53 | 2026-10 |
| [IMUGPT](https://github.com/ZikangLeng/IMUGPT) | Generates labelled virtual wrist and body IMU data from LLM-written activity descriptions via text-to-motion, to train activity recognisers. | accelerometer, gyroscope, activity | Apache-2.0 | 51 | 2026-10 |
| [LLaSA](https://github.com/BASHLab/LLaSA) | IMU-plus-language assistant (LIMU-BERT encoder with Vicuna) that answers questions about activity from motion data, with 7B and 13B weights. | accelerometer, gyroscope, activity | unknown | 51 | 2026-08 |
| [OpenSLA](https://github.com/yang-ai-lab/OpenSLA) | Sensor-language-action models (Qwen3.5-2B base) that read multi-channel physiological history plus text and output an action and a sensor caption. | ppg-raw, ecg, respiration, glucose | MIT | 48 | 2026-10 |
| [PulseLM](https://github.com/manhph2211/PulseLM) | PPG-language framework, dataset and benchmark: PPG encoders joined to an LLM, with QA pairs over 12 tasks such as AF, heart rate, HRV, SpO2 and stress. | heart-rate, hrv, ppg-raw, spo2, blood-pressure, stress | CC-BY-4.0, registration | 34 | 2026-10 |
| [ZARA](https://github.com/cruiseresearchgroup/ZARA) | Training-free LLM agent that recognises and explains activities from motion time series by retrieving evidence and domain statistics, no fine-tuning. | accelerometer, gyroscope, activity | unknown | 23 | 2026-05 |
| [ALPHA (LLM-HealthAssistant)](https://github.com/McJackTang/LLM-HealthAssistant) | Scripts and demo PPG and heart-rate files that test how well API LLMs compute vitals and judge health status from raw wearable signals. | heart-rate, ppg-raw | unknown | 19 | 2025-02 |
| [HealthMes Agent](https://github.com/NomaDamas/healthmes-agent) | Local-first wellness-agent infrastructure that turns wearable recovery, sleep, HRV, stress and activity plus context into explainable daily decisions. | heart-rate, hrv, sleep, steps, activity, stress | AGPL-3.0 | 14 | 2026-11 |
| [TimeCAP](https://github.com/SchmiedmayerLab/TimeCAP) | Pipeline that turns multi-channel wearable recordings into statistical, structural and semantic text captions for training sensor-language models. | iPhone, Apple Watch | MIT | 14 | 2026-10 |
| [Triathlon Agent](https://github.com/stijnverpoest/triathlon-agent-public) | Prompt chain any coding agent can run to plan one training week at a time for triathlon, running or trail, reading training data from Intervals.icu. | heart-rate, hrv, sleep, activity | unknown | 11 | 2026-12 |
| [CHA-PPGHR](https://github.com/mohammadfeli/CHA-PPGHR) | OpenCHA agent that estimates heart rate from raw PPG by calling a signal-processing pipeline as a tool, compared against GPT-4o alone. | heart-rate, ppg-raw | MIT | 10 | 2025-02 |
| [Time2Lang](https://github.com/arvind1609/time2lang) | Adapter that maps a time-series foundation model's output into an LLM's input space for health-sensing tasks, skipping text prompts of raw data. | steps, activity | MIT | 10 | 2025-02 |
| [garmin_ai (Garmin Health Pipeline)](https://github.com/TolmachevKirill/garmin_ai) | Self-hosted agent that caches Garmin Connect sleep, HRV, stress, Body Battery and workouts, answers questions and creates workouts via Telegram or local LLMs. | Garmin, Garmin watches | unknown | 9 | 2026-10 |
| [LanHAR](https://github.com/DASHLab/LanHAR) | Uses LLM-written descriptions of sensor readings and activity labels to train a small cross-dataset activity model that can run on edge devices. | accelerometer, gyroscope, activity | Apache-2.0 | 9 | 2025-12 |
| [SLIP](https://github.com/yuc0805/SLIP) | Sensor-language pretrained model (402M, CoCa-style) for any channel count and sampling rate: classification, sensor-text retrieval, captioning and QA. | heart-rate, accelerometer, activity | MIT | 8 | 2026-09 |
| [HARGPT](https://github.com/aiot-lab/HARGPT) (quiet) | Prompt templates and dialogue examples for feeding raw IMU readings to GPT-4 as a zero-shot activity recogniser. | accelerometer, gyroscope, activity | MIT | 7 | 2024-03 |
| [RAG-Wearable-Health](https://github.com/THE-DEEPDAS/RAG-Wearable-Health) | Local-LLM health advisor that answers from retrieved wearable data and simulated vitals. |  | unknown | 7 | 2025-07 |
| [HealthGuru sleep chatbot](https://github.com/xingbow/sleephealthLLM) | Multi-agent LLM sleep-health chatbot that combines wearable sleep data, context and a bandit model to suggest sleep-improving activities. | Oura Ring | unknown | 6 | 2025-05 |
| [ZeroCoach](https://github.com/ntsd/zerocoach) | React Native fitness-coaching app running a Gemma 2 GGUF model on the phone, with workout plans, nutrition and Health Connect activity data. | Android phone | Apache-2.0 | 6 | 2026-11 |
| [dexta-intelligence](https://github.com/IshaanRSharma/dexta-intelligence) | Self-hosted agent harness that turns type 1 diabetes CGM, insulin, pump and wearable history into traceable, evidence-grounded findings. | Dexcom | MIT | 5 | 2026-08 |
| [digital-athlete-hub](https://github.com/jotheautomator/digital-athlete-hub) | AI agents that draft weekly training, nutrition and recovery plans from Garmin data. | Garmin | unknown | 5 | 2026-01 |
| [Heart2Mind](https://github.com/Analytics-Everywhere-Lab/heart2mind) | Web tools that stream wearable ECG and let a clinician contest an LLM-assisted psychiatric-disorder prediction built from heart-rate variability. | hrv, ecg | unknown | 5 | 2026-06 |
| [Aixle](https://github.com/kuukuu/Aixle) | Cycling coach that reads a training log and suggests the day's session against the rider's goals. | Wahoo | MIT | 4 | 2025-12 |
| [SensorChat](https://github.com/Orienfish/SensorChat) | Question-answering system over weeks of phone and watch sensor data that mixes sensor queries with a fine-tuned LLaMA 2 7B, runnable on one GPU. | accelerometer, activity, gps, audio | MIT | 4 | 2025-07 |
| [VitalAgent](https://github.com/DKSEZD/VitalAgent) | Tool-augmented agent that answers questions and raises alerts directly from raw ECG and PPG, using signal tools, an ECGFounder encoder and VitalBench. | heart-rate, hrv, ppg-raw, ecg | MIT | 4 | 2026-11 |
| [Motion2Meaning](https://github.com/hungdothanh/motion2meaning) | Clinician-facing tool that explains Parkinson's gait classifications from foot-sensor force signals with XAI and lets the clinician challenge the LLM. |  | MIT | 3 | 2025-11 |
| [WearableDeviceAgents](https://github.com/yangkunpeng-coder/WearableDeviceAgents) | Multi-agent framework that splits multi-intent questions about wearable health records into dependent tasks and structured queries, cutting LLM tokens. | heart-rate, hrv, sleep, steps, activity | MIT | 3 | 2026-12 |
| [Personalized Sleep Guidance](https://github.com/cwanlab/Personalized-Sleep-Guidance) | Multi-agent LLM pipeline that writes evidence-backed sleep guidance from a person's wearable records, then distils it into small Qwen models. | Fitbit | MIT | 1 | 2026-11 |
| [PocketTSLM](https://github.com/SchmiedmayerLab/PocketTSLM) | Swift/MLX package and demo app that runs an OpenTSLM soft-prompt model fully on an iPhone to describe ECG and EEG time series in text. | iPhone | MIT | 1 | 2026-10 |
| [AI Health Bot](https://github.com/xSzpo/ai-health-assistant) | Telegram health assistant whose Gemini function-calling agent answers from your Garmin and other records via a dlt and dbt pipeline on AWS. | Garmin | MIT | 0 | 2026-06 |
| [Ask Your Wearable](https://github.com/sumeyye-agac/ask-your-wearable) | Claude tool-use agent that answers plain-language questions on daily steps, sleep and heart rate using tested Python functions over a public Fitbit dataset. | Fitbit | MIT | 0 | 2026-12 |
| [EpiCoach](https://github.com/Bmoradi93/epicoach-agent) | N-of-1 coaching research system: Garmin ingestion, a physiological digital twin, a hypothesis registry and a weekly LLM-agent experiment-design cycle. | Garmin | MIT | 0 | 2026-10 |
| [TRACE-TS](https://github.com/SparshRastogi/TRACE-TS) | Training and evaluation code for attribution-grounded sensor-language reasoning that explains activity predictions across seven HAR benchmarks. | accelerometer, gyroscope, activity | unknown | 0 | 2026-10 |
| [fitness-gpt2-124m](https://huggingface.co/MS846/fitness-gpt2-124m) | GPT-2 sized language model with weights, trained mostly on text built from PMData, a Fitbit Versa 2 daily dataset. | Fitbit Versa 2 | CC-BY-NC-4.0 |  |  |
| [Personal Health Agent (PHA)](https://github.com/Google-Health/consumer-health-research/tree/main/personal_health_agent) | Google's multi-agent framework (data-science, domain-expert and coach agents plus orchestrator) over daily wearable CSVs, with a web portal and PHIA baseline. | heart-rate, sleep, steps, activity | Apache-2.0 |  |  |
| [PMData readiness LoRA](https://huggingface.co/xw17/gemma-3-270m-it_SFT_lora_pmdata) | LoRA adapter that scores fatigue, stress, readiness and sleep from a week of wearable data, for Apple Watch. | Apple Watch Series 9 | unknown |  |  |
| [SensorLM reference code](https://github.com/Google-Health/consumer-health-research/tree/main/sensorlm) | Hierarchical caption-generation pipeline and SigLIP-style training code from Google's SensorLM sensor-language models; no weights or data released. | heart-rate, sleep, steps, activity | Apache-2.0 |  |  |
| [signalfit-slm-1.7b-4bit](https://huggingface.co/adidshaft/signalfit-slm-1.7b-4bit) | On-device language model that explains recovery, sleep, HRV and training load from wearable data on Apple Silicon. | heart-rate, hrv, sleep | Apache-2.0 |  |  |
| [smartwatch-lm-0.1](https://huggingface.co/prathamkode/smartwatch-lm-0.1) | Small language model for wrist-wearable assistant chat that emits intent tags for device handlers. |  | MIT |  |  |

## Motion

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [ssl-wearables (HARNet)](https://github.com/OxWearables/ssl-wearables) (quiet) | Self-supervised ResNet for wrist accelerometry pretrained on 700,000 UK Biobank person-days; loads by torch.hub at 30 Hz. | Axivity AX3 | proprietary | 174 | 2024-10 |
| [LIMU-BERT](https://github.com/dapowan/LIMU-BERT-Public) | Lightweight BERT-style IMU encoder for phones and wearables; trained models and preprocessed datasets included in the repo. | accelerometer, gyroscope, activity | MIT | 145 | 2025-12 |
| [IMU2CLIP](https://github.com/facebookresearch/imu2clip) (archived) | Aligns head-worn IMU with video and text in CLIP space for motion search and language tasks. | Ego4D head-mounted camera IMU | CC-BY-NC-4.0 | 105 | 2023-08 |
| [LIMU-BERT-X](https://github.com/WANDS-HKUST/LIMU-BERT_Experience) | Successor to LIMU-BERT pretrained on 1.43 million hours of real-world IMU data; weights in the repo for fine-tuning. | accelerometer, gyroscope, activity | MIT | 75 | 2025-12 |
| [UniMTS](https://github.com/xiyuanzh/UniMTS) (quiet) | Motion time-series model pretrained by aligning simulated IMU from motion-capture with text, for zero-shot activity recognition at any body position. | accelerometer, gyroscope, activity | Apache-2.0 | 45 | 2024-12 |
| [Inertia-1](https://github.com/yang-ai-lab/Inertia-1) | Open recipe for pretraining wearable motion foundation models on NHANES accelerometry, with knobs for axes, rate and window. | accelerometer, gyroscope | MIT | 44 | 2026-09 |
| [RelCon](https://github.com/maxxu05/relcon) | Relative-contrastive pretraining code for an accelerometer foundation model from Apple's research; weights are not released. | accelerometer | MIT | 38 | 2025-03 |
| [COMODO](https://github.com/cruiseresearchgroup/COMODO) | Distils egocentric video models into IMU students for activity recognition, using MOMENT or Mantis as the IMU backbone. | accelerometer, gyroscope, activity | MIT | 29 | 2026-06 |
| [Pretrained Actigraphy Transformer (PAT)](https://github.com/njacobsonlab/Pretrained-Actigraphy-Transformer) | Transformer pretrained on week-long minute-level NHANES actigraphy; small, medium and large Keras weights for mental-health and other tasks. | ActiGraph | CC-BY-4.0 | 26 | 2026-05 |
| [CrossHAR](https://github.com/kingdomrush2/CrossHAR) (quiet) | Hierarchical self-supervised pretraining code for activity recognition that transfers across datasets and devices. | accelerometer, gyroscope, activity | unknown | 22 | 2024-06 |
| [IMUDINO](https://github.com/Cambrian-yzt/IMUDINO-Release) | Self-distilled foundation model for inertial sensing that accepts varied sampling rates; checkpoint on Hugging Face. | accelerometer, gyroscope | GPL-3.0 | 18 | 2026-11 |
| [Sensori](https://github.com/OxWearables/Sensori) | Foundation model for 24-hour wrist accelerometry that turns whole days of movement into health embeddings; reads raw CWA and GT3X files. | Axivity AX3, ActiGraph | proprietary | 18 | 2026-09 |
| [AnyMo](https://github.com/Breezelled/AnyMo) | Motion model for IMUs at any body location and setup, resampled to 60 Hz; encoder, tokenizer and codebook on Hugging Face. | accelerometer, gyroscope, activity | MIT | 13 | 2026-09 |
| [whar-models](https://github.com/teco-kit/whar-models) | Library of 24 wearable activity-recognition architectures behind one registry and input shape; untrained models, not checkpoints. | accelerometer, gyroscope, activity | unknown | 4 | 2026-12 |
| [BioPM](https://github.com/Prithvitarale/biopm) | Bio-inspired self-supervised model for wrist accelerometry that separates gravity and body motion; three checkpoints in the repo. | accelerometer | MIT | 3 | 2026-08 |
| [GaitFM](https://github.com/saiketa/GaitFM) | Cross-modal foundation model for gait from wearable IMUs, with a tiny checkpoint and a freezing-of-gait demo Space. | accelerometer, gyroscope | unknown | 2 | 2026-12 |
| [actinet](https://cran.r-project.org/package=actinet) | R interface to a self-supervised model that classifies activity from wrist accelerometry. | wrist accelerometers | MIT |  |  |
| [AnyMo](https://huggingface.co/CRUISEResearchGroup/AnyMo) | IMU motion model that generalizes across wearable placements by simulating body-surface sensors. | accelerometer, gyroscope, activity | Apache-2.0 |  |  |
| [Chronic pain activity-intensity model](https://zenodo.org/doi/10.5281/zenodo.17801498) | Open deep-learning model classifying activity intensity from wrist-worn accelerometry in people with chronic pain. | wrist-worn accelerometer | CC-BY-4.0 |  |  |
| [COMODO-AnyMo-Bench](https://huggingface.co/CRUISEResearchGroup/COMODO-AnyMo-Bench) | Head-worn IMU encoder distilled from a video teacher, for motion embeddings and activity classification. | accelerometer, activity | Apache-2.0 |  |  |
| [imu-activity-classifier](https://huggingface.co/raj5517/imu-activity-classifier) | Compact 1D-CNN for activity recognition from 6-axis IMU signals, quantized for microcontrollers. | accelerometer, gyroscope, activity | MIT |  |  |
| [IMU-SelfSupEncoder-v1](https://huggingface.co/NikoKKK/IMU-SelfSupEncoder-v1) | Small self-supervised Transformer for 6-axis IMU windows, trained on the WISDM phone and smartwatch set; loads with from_pretrained. | smartwatch (WISDM) | MIT |  |  |
| [InrtlWrist](https://huggingface.co/YiquanLi/InrtlWrist) | 21M-parameter masked-autoencoder encoder for one wrist's accelerometer and gyroscope at 50 Hz; the reference model of IMU-Bench. | accelerometer, gyroscope, activity | MIT |  |  |
| [MoCA](https://huggingface.co/zou-research-lab/MoCA) | Masked-pretrained model for wearable gyroscope and accelerometer data that learns movement without labels. | accelerometer, gyroscope | CC-BY-NC-4.0 |  |  |
| [pace-cnn](https://huggingface.co/mobility-model-zoo/pace-cnn) | Int8 CNN that classifies accelerometer and gyroscope windows into six walking and activity classes for microcontrollers. | accelerometer, gyroscope, activity | Apache-2.0 |  |  |
| [pat-small-29k](https://huggingface.co/RISEUP-Lab/pat-small-29k) | Pretrained actigraphy transformer weights, converted to safetensors for PyTorch. | accelerometer | CC-BY-4.0 |  |  |
| [SetCon](https://huggingface.co/lschiweck/SetCon) | IMU foundation model that recognizes activities zero-shot from a wearable on any body site. | accelerometer, activity | CC-BY-NC-4.0 |  |  |
| [Sojourn.Data](https://cran.r-project.org/package=Sojourn.Data) | Stores the neural networks and objects that the Sojourn accelerometer methods need. | accelerometer | GPL-3.0 |  |  |
| [watch-activity-wisdm](https://huggingface.co/GlucoseDao/watch-activity-wisdm) | 130 KB ONNX activity classifier trained on the smartwatch part of WISDM. | LG G Watch | CC-BY-4.0 |  |  |
| [WISP](https://huggingface.co/Zipeng365/WISP) | CPU-only scikit-learn method family and checkpoints for wrist accelerometer activity recognition, paired with WristHARBench. | accelerometer, activity | mixed |  |  |

## Sleep

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [SleepFM (clinical)](https://github.com/zou-group/sleepfm-clinical) | Multimodal polysomnography foundation model with base, disease-prediction and sleep-staging checkpoints in the repository. | ecg, respiration, sleep, eeg | CC-BY-NC-4.0 | 745 | 2026-03 |
| [deepsleepnet](https://github.com/akaraspt/deepsleepnet) (quiet) | DeepSleepNet: sleep-stage scoring from single-channel raw EEG. | sleep, eeg | Apache-2.0 | 500 | 2024-07 |
| [AttnSleep](https://github.com/emadeldeen24/AttnSleep) (quiet) | Attention-based deep network for sleep-stage classification from EEG. | sleep, eeg | MIT | 288 | 2023-09 |
| [SleepFM (2024 codebase)](https://github.com/rthapa84/sleepfm-codebase) (quiet) | Earlier SleepFM release: contrastive multimodal PSG model with one checkpoint included. | ecg, respiration, sleep, eeg | MIT | 182 | 2024-06 |
| [tinysleepnet](https://github.com/akaraspt/tinysleepnet) (quiet) | Efficient deep model for sleep-stage scoring from single-channel raw EEG. | sleep, eeg | Apache-2.0 | 178 | 2023-08 |
| [MultiChannelSleepNet](https://github.com/yangdai97/MultiChannelSleepNet) (quiet) | Transformer model for multichannel sleep-stage classification. | sleep, eeg | unknown | 62 | 2023-06 |
| [OSF (Open Sleep Foundation model)](https://github.com/yang-ai-lab/OSF-Open-Sleep-FM) | Sleep foundation model study with an open ViT backbone over 12-channel PSG at 64 Hz. | ecg, respiration, sleep, eeg | MIT | 39 | 2026-03 |
| [SynthSleepNet](https://github.com/dlcjfgmlnasa/SynthSleepNet) | Multimodal hybrid self-supervised framework for PSG sleep analysis from the same group as other sleep foundation models. | ecg, respiration, sleep, eeg | MIT | 35 | 2025-10 |
| [IITNet-official](https://github.com/gist-ailab/IITNet-official) (quiet) | Intra and inter-epoch temporal context network for sleep staging. | sleep, eeg | MIT | 34 | 2022-03 |
| [SleepDG](https://github.com/wjq-learning/SleepDG) | Generalizable sleep staging via domain alignment. | sleep, eeg | MIT | 32 | 2025-06 |
| [yasa_classifier](https://github.com/raphaelvallat/yasa_classifier) (quiet) | Notebooks training the YASA sleep staging classifier. | sleep, eeg | BSD-3-Clause | 27 | 2021-11 |
| [Sleep_Staging_KD](https://github.com/acrophase/Sleep_Staging_KD) (quiet) | Sleep staging from ECG assisted by EEG knowledge distillation. | ecg, sleep | MIT | 24 | 2022-05 |
| [Hypnos](https://github.com/joncarter1/hypnos) | Next-token-prediction model of sleep physiology that outputs 1 Hz embeddings per signal from PSG channels. | ecg, respiration, sleep, eeg | MIT | 15 | 2026-11 |
| [PFTSleep](https://github.com/benmfox/PFTSleep) | Transformer over full-night multichannel sleep studies for sleep staging; encoder and classifier checkpoints on Hugging Face. | ecg, respiration, sleep, eeg | mixed, registration | 13 | 2026-07 |
| [sleep2vec](https://github.com/JinZr/sleep2vec) | Modular self-supervised toolkit for nocturnal signals where wearable channels such as PPG or actigraphy can be added by config. | ppg-raw, accelerometer, sleep, eeg | unknown | 6 | 2026-12 |
| [sleepfm-wearable-health](https://github.com/morningpython/sleepfm-wearable-health) | Prototype apps for Apple Watch and Galaxy Watch that adapt SleepFM to watch signals resampled to 128 Hz. | Apple Watch, Samsung Galaxy Watch | unknown | 6 | 2026-01 |
| [SleepMaMi](https://github.com/KeondoPark/SleepMaMi) | Sleep foundation model combining night-level and epoch-level structure; checkpoints on Hugging Face. | sleep, eeg | MIT | 4 | 2026-10 |
| [AcceleRest](https://github.com/NielsRLorenzen/AcceleRest) | Representation model for wrist accelerometry tuned to sleep staging and breathing-event detection; weights as release assets. | accelerometer, sleep | unknown | 2 | 2026-09 |
| [Omni-Sleep](https://github.com/AutoBrain-sleep/OmniSleep) | Sleep foundation model linking brain and autonomic signals through hierarchical contrastive learning. | ecg, sleep, eeg | MIT | 2 | 2026-07 |
| [PPGStage](https://github.com/Micha098/PPGStage) | Sleep stager for children from an Empatica EmbracePlus wristband's raw pulse and motion, with final weights in the repo. | Empatica EmbracePlus | MIT | 0 | 2026-12 |
| [rester](https://cran.r-project.org/package=rester) | R wrapper for the AcceleRest model estimating sleep stages and respiratory events from wrist accelerometry. | wrist accelerometers | GPL-3.0 |  |  |

## PPG

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [PaPaGei](https://github.com/Nokia-Bell-Labs/papagei-foundation-model) (archived) | Pretrained PPG encoders (PaPaGei-P and -S) that turn short optical pulse segments into embeddings for downstream health tasks. | ppg-raw | BSD-3-Clause | 180 | 2025-07 |
| [Pulse-PPG](https://github.com/maxxu05/pulseppg) | PPG foundation model pretrained on raw wrist PPG collected in the field rather than the clinic, with weights and evaluation code. | Fossil Sport | MIT | 85 | 2025-11 |
| [ppg2ecg-cardiogan](https://github.com/pritamqu/ppg2ecg-cardiogan) (quiet) | CardioGAN: generates ECG from PPG. | ppg-raw, ecg | unknown | 76 | 2022-04 |
| [Cardiac Sensing Foundation Model (CSFM)](https://github.com/guxiao0822/Cardiac-Sensing-FM) | Multimodal ECG and PPG foundation model meant to work across devices and recording scenarios; weights only by signed academic agreement. | ppg-raw, ecg | application | 55 | 2026-12 |
| [HeartGPT (PPG-PT and ECG-PT)](https://github.com/harryjdavies/HeartGPT) | Small GPT-style models pretrained separately on tokenised PPG and ECG, with checkpoints, generation and fine-tuning scripts in the repo. | ppg-raw, ecg | MIT | 53 | 2025-08 |
| [SIGMA-PPG](https://github.com/ZonghengGuo/SigmaPPG) | Generative masked-pretraining PPG model; code plus a checkpoint on Hugging Face. | ppg-raw | unknown | 33 | 2026-05 |
| [AnyPPG](https://github.com/Ngk03/AnyPPG) | PPG encoder aligned to simultaneous ECG during pretraining; checkpoint ships in the repository and returns 512-d embeddings per 10 s segment. | ppg-raw, ecg | MIT | 26 | 2026-12 |
| [SiamQuality](https://github.com/chengding0713/SiamQuality) (quiet) | Code for a SimSiam-style PPG model pretrained to be robust to poor-quality segments; training and inference scripts, no released weights found. | ppg-raw | unknown | 20 | 2024-02 |
| [ppg-analysis](https://github.com/pmwaniki/ppg-analysis) (quiet) | Self-supervised learning to extract features from PPG. | ppg-raw | MIT | 18 | 2023-01 |
| [HiMAE](https://github.com/Simonlee711/HiMAE) | Hierarchical masked autoencoder for wearable waveforms; code plus a demo checkpoint trained on synthetic data only. | ppg-raw, ecg | MIT | 15 | 2026-01 |
| [CardioState-JEPA](https://github.com/hamzashafiq28/CardioState-Jepa) | Self-supervised cardiac encoder that learns one shared representation from ECG, PPG and heart sounds; gated checkpoint on Hugging Face. | ppg-raw, ecg, audio | CC-BY-NC-4.0, registration | 14 | 2026-12 |
| [hrv-stress-prediction-model](https://github.com/kamaravichow/hrv-stress-prediction-model) (quiet) | Keras model estimating psychological stress from heart rate variability. | hrv, stress | MIT | 10 | 2022-03 |
| [PulseOx-FM](https://github.com/SarahKohn/PulseOx-FM) | Architecture and pretraining code for a pulse-oximetry PPG foundation model from overnight sleep recordings; no weights are distributed. | ppg-raw, spo2 | MIT | 1 | 2026-07 |
| [PPG-Distill](https://github.com/xiaoyuli0575/PPG-Distill) | Distils large PPG foundation models (starting from PaPaGei weights) into small students for cheaper inference. | ppg-raw | unknown | 0 | 2025-12 |
| [kron-ppg-age](https://huggingface.co/GlucoseDao/kron-ppg-age) | Small PPG model with weights, pretrained on 30-second windows from VitalDB and the Galaxy Watch GalaxyPPG set, then tuned to estimate age. | Samsung Galaxy Watch 5 | AGPL-3.0 |  |  |
| [ppg-heart-rate-estimator](https://huggingface.co/raj5517/ppg-heart-rate-estimator) | Lightweight CNN and LSTM that estimates heart rate from raw PPG, in TensorFlow Lite for phones and embedded boards. | heart-rate, ppg-raw | MIT |  |  |
| [PPG-VascularAge](https://huggingface.co/Ngks03/PPG-VascularAge) | Model that estimates vascular age from finger PPG, trained on UK Biobank pulse waveforms; PyTorch weights and usage code. | ppg-raw | MIT |  |  |
| [revised_deepbeat](https://huggingface.co/llan00/revised_deepbeat) | PPG model for atrial fibrillation detection and signal quality at 32 Hz. | ppg-raw | unknown |  |  |

## ECG

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [automatic-ecg-diagnosis](https://github.com/antonior92/automatic-ecg-diagnosis) (quiet) | Neural network for automatic 12-lead ECG classification with scripts. | ecg | MIT | 461 | 2023-03 |
| [ECG-FM](https://github.com/bowang-lab/ecg-fm) | wav2vec-style ECG foundation model (about 91M parameters) pretrained on MIMIC-IV-ECG and PhysioNet 2021; pretrained and fine-tuned checkpoints. | ecg | MIT | 331 | 2026-01 |
| [ECGFounder](https://github.com/PKUDigitalHealth/ECGFounder) | ECG foundation model with separate 12-lead and single-lead checkpoints, the single-lead one usable on watch- or patch-style ECG. | ecg | MIT | 175 | 2026-02 |
| [fairseq-signals](https://github.com/Jwoo5/fairseq-signals) | Fairseq-based collection of deep learning models for ECG signals. | ecg | unknown | 167 | 2026-11 |
| [ecg-age-prediction](https://github.com/antonior92/ecg-age-prediction) (quiet) | Neural network predicting age from the ECG. | ecg | MIT | 100 | 2023-09 |
| [HuBERT-ECG](https://github.com/Edoar-do/HuBERT-ECG) | HuBERT-style self-supervised ECG models in small, base and large sizes, reported on single-lead benchmarks as well as 12-lead. | ecg | CC-BY-NC-4.0 | 84 | 2026-12 |
| [CLEF](https://github.com/Nokia-Bell-Labs/ecg-foundation-model) (archived) | Single-lead ECG foundation model guided by clinical risk scores during contrastive pretraining; small, medium and large checkpoints. | ecg | BSD-3-Clause-Clear | 58 | 2025-12 |
| [CLOPS](https://github.com/danikiyasseh/CLOPS) (quiet) | Continual learning on ECG data with CLOPS. | ecg | unknown | 21 | 2022-10 |
| [TolerantECG](https://github.com/Fsoft-AIC/TolerantECG) | ECG foundation model trained to stay useful on noisy recordings and with missing leads; encoder checkpoint on Hugging Face. | ecg | CC-BY-NC-SA-4.0 | 10 | 2026-10 |
| [HeartLens-AppleWatch](https://github.com/patr1ckzhu/HeartLens-AppleWatch) | Classifies five arrhythmia types from Apple Watch ECG recordings, running offline. | Apple Watch | MIT | 8 | 2026-03 |
| [Ambulatory ECG self-supervised study (Icentia11k)](https://github.com/muha-0/ecg-ssl-representation-learning) | Self-supervised encoders for long single-lead ambulatory ECG, comparing 16 s and 10 min context; four checkpoints and codebooks released. | ecg | MIT | 3 | 2026-08 |
| [SEQUEL-ECG](https://github.com/zw0597/SEQUEL-ECG) | Small ECG encoder (6.8M parameters) that accepts any subset of leads, built for comparing serial ECGs including wearable-style leads. | ecg | MIT | 0 | 2026-12 |
| [HADT web app](https://huggingface.co/spaces/fabriciojm/hadt-app) | Hosted demo that classifies heartbeats from an uploaded ECG CSV, with an experimental Apple Watch ECG option. | Apple Watch | unknown |  |  |
| [Kardio-Net](https://huggingface.co/outofray/kardionet) | Weights for estimating serum potassium from 12-lead or single-lead ECG, validated on Apple Watch ECG in dialysis patients. | Apple Watch | AFL-3.0 |  |  |
| [pacl-rri-af](https://huggingface.co/niroshanyi/pacl-rri-af) | Encoder with weights, pretrained by patient-aware contrastive learning on RR-interval windows, for atrial fibrillation onset work. | hrv | MIT |  |  |
| [twelve-to-one-ecg](https://huggingface.co/rigel08/twelve-to-one-ecg) | ResNet models that score ECG classes, including a Lead I model for what a smartwatch records. | ecg | CC-BY-4.0 |  |  |

## Multimodal

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [PhysioWave and PhysioWave-T](https://github.com/ForeverBlue816/PhysioWave) | Wavelet-based foundation models for ECG, sEMG and EEG with per-signal checkpoints and multimodal fusion. | ecg, eeg, emg | MIT | 258 | 2026-11 |
| [SOTER](https://github.com/SII-fkchen/SOTER) | Generative mixture-of-experts time-series model for wearable physiology: forecasting, imputation and linear-probe classification. | heart-rate, ppg-raw, ecg, accelerometer, respiration | MIT | 97 | 2026-12 |
| [NormWear](https://github.com/Mobile-Sensing-and-UbiComp-Laboratory/NormWear) | Foundation model for multichannel wearable signals (PPG, ECG, EDA, accelerometer and more) with zero-shot and embedding APIs. | ppg-raw, ecg, accelerometer, eda, respiration | Apache-2.0 | 72 | 2026-04 |
| [NeuroRVQ](https://github.com/KonstantinosBarmpas/NeuroRVQ) | Multi-scale tokenizer that turns EEG, ECG, EMG and PPG into discrete codes for generative biosignal models. | ppg-raw, ecg, eeg, emg | unknown | 63 | 2026-11 |
| [More2Less](https://github.com/comp-well-org/More2Less) (quiet) | Health-recognition models that keep accuracy with fewer wearable sensor modalities, tested on stress. | stress | Apache-2.0 | 5 | 2022-06 |
| [SPOTR](https://github.com/5GYYYYY/SPOTR) | Self-supervised encoder that compresses multichannel physiological windows into one token; checkpoint on Hugging Face. | ecg, eeg, emg | MIT | 4 | 2026-10 |
| [sensorlm-rs](https://github.com/nataliyakosmyna/sensorlm-rs) | Rust implementation of SensorLM, a language model for wearable sensor data. |  | unknown | 3 | 2026-03 |
| [FemMHC (FemWear)](https://github.com/YifanWang-China/FemMHC) | Low-rank adapters on the OpenMHC-LSM2 backbone for menstrual and women's-health tasks; code only, weights excluded. | heart-rate, sleep, cycle | unknown | 2 | 2026-08 |
| [auricle-sv-calibration-cnn](https://huggingface.co/rsunkara/auricle-sv-calibration-cnn-v2) | Stroke-volume model with weights over in-ear cardiac audio, PPG and seismocardiography, trained on the PhysioNet Auricle set. | ppg-raw, audio | ODC-By-1.0 |  |  |
| [Cardiac_micro_model_Android_Wear](https://huggingface.co/litert-community/Cardiac_micro_model_Android_Wear) | Compact cardiology language models for Wear OS and watchOS, run with LiteRT and Core ML. | ppg-raw | Apache-2.0 |  |  |
| [NormWear](https://huggingface.co/mosaic-laboratory/normwear) | Foundation model for multivariate wearable sensing of physiological signs, from accelerometer, PPG and ECG. | ppg-raw, ecg, accelerometer | Apache-2.0 |  |  |
| [NormWear2](https://huggingface.co/mosaic-laboratory/normwear2) | Successor to NormWear framed as a world model that forecasts multivariate physiological dynamics; weights load with AutoModel. | ppg-raw, ecg, accelerometer, eda | Apache-2.0 |  |  |
| [OpenMHC LSM2 checkpoints](https://huggingface.co/MyHeartCounts/openmhc-lsm2-daily) | Open re-implementation of Google's LSM-2 masked autoencoder, pretrained on minute-level Apple Watch and iPhone data from My Heart Counts. | Apple Watch, iPhone | BigScience-OpenRAIL-M |  |  |
| [OpenMHC WBM checkpoint](https://huggingface.co/MyHeartCounts/openmhc-wbm-dp) | Re-implementation of Apple's Wearable Behavior Model: a Mamba2 encoder mapping a week of hourly Apple Watch data to a 256-d vector. | Apple Watch, iPhone | BigScience-OpenRAIL-M |  |  |
| [whoop-overtraining-detector](https://huggingface.co/iserrano0511/whoop-overtraining-detector) | Overtraining classifier with weights and a CSV helper, trained on synthetic WHOOP-style daily data. | WHOOP | MIT |  |  |
| [xmae](https://huggingface.co/itshardtogetaname/xmae) | Masked autoencoder for multi-site PPG and ECG biosignals that learns temporal order across body locations. | ppg-raw, ecg | unknown |  |  |

## ECG (12-lead clinical)

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [MERL](https://github.com/cheliu-computation/MERL-ICML2024) | ECG-report contrastive pretraining for zero-shot ECG classification; checkpoints via Google Drive. | ecg | MIT | 98 | 2025-09 |
| [ST-MEM](https://github.com/vuno/ST-MEM) | Masked ECG model that learns spatio-temporal lead relationships; checkpoints via Google Drive under a restrictive VUNO licence. | ecg | proprietary | 78 | 2026-03 |
| [HeartLang](https://github.com/PKUDigitalHealth/HeartLang) | Treats heartbeats as words and rhythms as sentences to pretrain an ECG language model; checkpoints on Hugging Face. | ecg | MIT | 60 | 2025-07 |
| [ECG-JEPA](https://github.com/sehunfromdaegu/ECG_JEPA) | Joint-embedding predictive pretraining for 12-lead ECG, with checkpoints as GitHub release assets. | ecg | MIT | 43 | 2025-08 |
| [D-BETA](https://github.com/manhph2211/D-BETA) | ECG-text masked autoencoder used as a discriminative ECG encoder; gated checkpoint on Hugging Face. | ecg | CC-BY-NC-4.0, registration | 38 | 2026-10 |
| [xECG (BenchECG)](https://github.com/dlaskalab/bench-xecg) | ECG foundation-model baseline plus a benchmark for comparing ECG encoders; weights on Hugging Face. | ecg | MIT | 26 | 2026-09 |
| [ESI (ECG Semantic Integrator)](https://github.com/comp-well-org/ESI) | ECG encoder pretrained with LLM-enriched cardiology text; pretraining code and Google Drive checkpoints. | ecg | GPL-3.0 | 21 | 2026-02 |
| [ecgflow](https://github.com/4dm-labs/ecgflow) | 1-D ViT ECG models with a self-supervised MIMIC checkpoint and PTB-XL fine-tunes on Hugging Face. | ecg | Apache-2.0 | 12 | 2026-02 |

## EEG headband

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Universal Brain Model](https://github.com/facebookresearch/universal-brain) | One foundation model across EEG, MEG, iEEG, fMRI and fNIRS from Meta, in four sizes. | eeg | mixed | 983 | 2026-12 |
| [LaBraM](https://github.com/935963004/LaBraM) | Large brain model pretrained on thousands of hours of EEG; checkpoints re-hosted on Hugging Face. | eeg | MIT | 697 | 2025-09 |
| [CBraMod](https://github.com/wjq-learning/CBraMod) | EEG foundation model with criss-cross attention; widely re-hosted pretrained weights. | eeg | MIT | 398 | 2026-08 |
| [ZUNA](https://github.com/Zyphra/zuna) | EEG foundation model trained to reconstruct dropped channels, relevant to sparse consumer headsets. | eeg | mixed | 340 | 2026-09 |
| [EEGPT](https://github.com/BINE022/EEGPT) | Pretrained transformer for universal EEG representations; weights via figshare and Hugging Face. | eeg | Apache-2.0 | 324 | 2026-09 |
| [BIOT](https://github.com/ycq091044/BIOT) (quiet) | Biosignal transformer that handles mismatched channels and lengths; EEG checkpoints including one trained with SHHS sleep EEG. | ecg, eeg | MIT | 219 | 2023-12 |
| [BrainOmni](https://github.com/OpenTSLab/BrainOmni) | BrainOmni: foundation model for unified EEG and MEG signals. | eeg | unknown | 85 | 2025-12 |
| [mulEEG](https://github.com/likith012/mulEEG) | Multi-view representation learning for EEG. | eeg | Apache-2.0 | 36 | 2025-10 |

## General time series

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [TimesFM](https://github.com/google-research/timesfm) | Google's decoder-only forecasting foundation model; Apache-2.0 weights up to 2.5, version 3.0 weights under different terms. |  | mixed | 36k | 2026-11 |
| [Chronos](https://github.com/amazon-science/chronos-forecasting) | Amazon's pretrained forecasting models (Chronos, Chronos-Bolt, Chronos-2) with Apache-2.0 weights. |  | Apache-2.0 | 6.5k | 2026-12 |
| [Moirai (uni2ts)](https://github.com/SalesforceAIResearch/uni2ts) | Salesforce's universal forecasting models; one of three foundation models tested on consumer-wearable HRV forecasting. |  | mixed | 1.6k | 2026-06 |
| [MOMENT](https://github.com/moment-timeseries-foundation-model/moment) | Open family of time-series foundation models (small, base, large) for forecasting, classification, anomaly detection and imputation. |  | MIT | 890 | 2026-02 |
| [UniTS](https://github.com/mims-harvard/UniTS) (quiet) | Unified multi-task time-series model with checkpoints as GitHub release assets. |  | MIT | 650 | 2024-09 |
| [Toto](https://github.com/DataDog/toto) | Datadog's forecasting foundation model; OpenMHC publishes a Toto checkpoint fine-tuned for Apple Watch daily forecasting. |  | Apache-2.0 | 581 | 2026-11 |
| [Mantis](https://github.com/vfeofanov/mantis) | Lightweight (8M) foundation model for time-series classification, with MantisV2 and MantisPlus. |  | Apache-2.0 | 162 | 2026-10 |
| [UME-eda-foundation-model](https://huggingface.co/PCC-Lab-USI/UME-eda-foundation-model) | EDA foundation model pretrained on electrodermal activity from wearables. | eda | MIT |  |  |

## Glucose

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [GluFormer](https://github.com/Guylu/GluFormer) | Generative transformer foundation model for CGM traces trained on 10,812 adults; code released, weights not found. | glucose | Apache-2.0 | 103 | 2026-01 |
| [Gluformer (forecasting)](https://github.com/mrsergazinov/gluformer) (quiet) | Transformer that forecasts the next hour of CGM with uncertainty; separate from GluFormer above. | glucose | unknown | 57 | 2023-03 |
| [CGM-LSM](https://github.com/JHU-CDHAI/cgmlsm) | Official code for CGM-LSM, a decoder-only model over glucose-value tokens from continuous glucose monitors. | glucose | unknown | 6 | 2025-07 |
| [GlucoPRISM](https://github.com/genmilab/GlucoPRISM) | CGM encoder built on the GlucoFM backbone that separates sensor, physiology and behaviour bands in its embedding. | glucose | unknown | 2 | 2026-12 |
| [OpenCGM](https://github.com/sfourdrinier/opencgm) | Independent public-data reconstruction of GlucoFM for CGM, since Google published no code or weights at the time. | glucose | Apache-2.0 | 2 | 2026-08 |
| [GlucoFM (Google reference code)](https://github.com/Google-Health/consumer-health-research/tree/main/glucofm) | Reference code for Google's dual-stream CGM foundation model; official weights are not public. | glucose | Apache-2.0 |  |  |

## EMG

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [emg2pose](https://github.com/facebookresearch/emg2pose) | Wrist sEMG to hand-pose dataset with pretrained checkpoints for several regression models. | Meta sEMG research wristband | CC-BY-NC-4.0 | 305 | 2024-12 |
| [generic-neuromotor-interface](https://github.com/facebookresearch/generic-neuromotor-interface) | Meta's wrist sEMG data and models for gestures, handwriting and wrist control that generalise to new users. | Meta sEMG research wristband | CC-BY-NC-4.0 | 281 | 2026-11 |
| [BioFoundation (TinyMyo, FEMBA, LUNA, PanLUNA)](https://github.com/pulp-bio/BioFoundation) | ETH Zurich's small biosignal foundation models for EMG and EEG aimed at microcontroller deployment. | ecg, eeg, emg | mixed | 155 | 2026-10 |
| [emg2qwerty](https://github.com/facebookresearch/emg2qwerty) (archived) | Wrist sEMG typing dataset with generic and per-user fine-tuned checkpoints. | Meta sEMG research wristband | CC-BY-NC-4.0 | 146 | 2025-06 |

## EDA

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [UME (EDA foundation model)](https://github.com/LeonardoAlchieri/ume-eda-foundation-model) | First foundation model for wrist electrodermal activity: 60 s windows at 4 Hz, weights included, pip package ume-eda. | Empatica E4 | MIT | 0 | 2026-10 |

## Model hubs

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [braindecode pretrained models](https://github.com/braindecode/braindecode) | Deep-learning library for EEG, ECG and EMG that hosts ready-to-load pretrained biosignal models (BIOT, SleepFM, CBraMod, TinyMyo and more). | ppg-raw, ecg, sleep, eeg, emg | BSD-3-Clause | 1.4k | 2026-12 |

## On-device

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [compressionkit](https://github.com/AmbiqAI/compressionkit) | Learned ECG and PPG compression models sized for microcontrollers, with TFLite and Keras weights on Hugging Face. | Ambiq Apollo MCU | mixed | 1 | 2026-10 |

## Periodic

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [SimPer](https://github.com/YyzHarry/SimPer) (quiet) | Self-supervised learning of periodic targets such as heart rate. | heart-rate, ppg-raw | unknown | 128 | 2023-07 |
