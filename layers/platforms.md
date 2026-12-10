# Platforms

Servers, personal record stores, study platforms and dashboards that gather data from many devices.

309 projects in 29 groups. Generated from [`data/projects/platforms.jsonl`](../data/projects/platforms.jsonl); to add one, see [CONTRIBUTING](../CONTRIBUTING.md). [Back to the index](../README.md).

[Aggregation platforms](#aggregation-platforms) · [Training logs](#training-logs) · [RADAR-base](#radar-base) · [Mobile sensing frameworks](#mobile-sensing-frameworks) · [Personal record stores](#personal-record-stores) · [Stanford Spezi](#stanford-spezi) · [Quantified-self platforms](#quantified-self-platforms) · [Self-hosted dashboards](#self-hosted-dashboards) · [Commercial unified APIs (open SDKs)](#commercial-unified-apis-open-sdks) · [Gadgetbridge data](#gadgetbridge-data) · [Study platforms](#study-platforms) · [CARP](#carp) · [ResearchKit family](#researchkit-family) · [Study data pipelines](#study-data-pipelines) · [Home Assistant](#home-assistant) · [Activity analysis](#activity-analysis) · [AWARE](#aware) · [Beiwe](#beiwe) · [JITAI](#jitai) · [mCerebrum](#mcerebrum) · [mindLAMP](#mindlamp) · [Personal data](#personal-data) · [Sleep diaries](#sleep-diaries) · [EMA tools](#ema-tools) · [Commercial study platforms (open pieces)](#commercial-study-platforms-open-pieces) · [Bangle.js / Espruino](#banglejs--espruino) · [FIT files](#fit-files) · [Recovery scores](#recovery-scores) · [Route status](#route-status)

## Aggregation platforms

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Open Wearables](https://github.com/the-momentum/open-wearables) | Self-hosted service that pulls wearable clouds and phone health stores into one schema behind a REST API and an MCP server. | Garmin, Oura, WHOOP, Polar, Suunto, Withings and 5 more | MIT | 2.9k | 2026-12 |
| [Medplum](https://github.com/medplum/medplum) | Open FHIR server and app platform that can store wearable observations and run integration bots. |  | Apache-2.0 | 2.9k | 2026-12 |
| [Fasten On-Prem](https://github.com/fastenhealth/fasten-onprem) (archived) | Self-hosted personal and family medical record manager that pulls records from providers over FHIR. |  | GPL-3.0 | 2.8k | 2026-02 |
| [mirobody](https://github.com/thetahealth/mirobody) | Self-hosted personal health record that merges wearables, labs and genetics into one schema and exposes it to AI agents over MCP. | Apple Watch, Garmin, Oura, WHOOP | Apache-2.0 | 2k | 2026-12 |
| [Metriport](https://github.com/metriport/metriport) | Open health data platform; its API package holds connectors for Fitbit, Garmin, Oura, WHOOP, Withings, Dexcom and Apple Health. | Fitbit, Garmin, Oura, WHOOP, Withings, Dexcom and 1 more | unknown | 804 | 2026-08 |
| [Shimmer (Open mHealth)](https://github.com/openmhealth/shimmer) (quiet) | Reads the Fitbit, Withings, Google Fit, iHealth, Misfit and RunKeeper APIs and normalises them to Open mHealth schemas. | Fitbit, Withings, Google Fit, iHealth, Misfit, RunKeeper | Apache-2.0 | 462 | 2021-05 |
| [Granola](https://github.com/openmhealth/Granola) (quiet) | iOS library that serialises HealthKit samples into Open mHealth JSON. | Apple Health | Apache-2.0 | 207 | 2021-04 |
| [Tidepool Uploader](https://github.com/tidepool-org/uploader) | Desktop app that reads data from many glucose meters, CGMs and pumps over USB and uploads it to Tidepool. | glucose | BSD-2-Clause | 131 | 2026-12 |
| [Pryv.io (open)](https://github.com/pryv/open-pryv.io) | Open-source personal data server for consented health data streams, used for research data collection and bridges. | activity | unknown | 128 | 2026-12 |
| [Open Humans](https://github.com/OpenHumans/open-humans) | Code behind openhumans.org, where members pool their own data sources (wearables, genomes) and share them with studies. | Fitbit, Oura, Apple Health | MIT | 89 | 2026-12 |
| [open-health-sync](https://github.com/soma-intelligence/open-health-sync) | Self-hosted aggregator offering one API over Apple Health, Health Connect, Garmin, Oura and WHOOP data. | Garmin, Oura, WHOOP, Apple Health, Health Connect, Apple Watch | AGPL-3.0 | 88 | 2026-12 |
| [Open mHealth web visualizations](https://github.com/openmhealth/web-visualizations) (quiet) | JavaScript charts for Open mHealth data points such as steps, heart rate and sleep. | heart-rate, hrv, sleep, steps, activity | Apache-2.0 | 69 | 2018-02 |
| [Wearipedia](https://github.com/Stanford-Health/wearipedia) | Python package and notebooks for extracting data from many consumer wearables through their cloud APIs. | heart-rate, hrv, sleep, steps, activity | MIT | 60 | 2025-07 |
| [Open mHealth DSU reference](https://github.com/openmhealth/omh-dsu-ri) (quiet) | Reference data storage unit that stores Open mHealth data points and authorises access to them. |  | Apache-2.0 | 42 | 2021-04 |
| [Open mHealth sample data generator](https://github.com/openmhealth/sample-data-generator) (quiet) | Generates realistic synthetic Open mHealth data for testing pipelines. | heart-rate, hrv, sleep, steps, activity | Apache-2.0 | 39 | 2016-06 |
| [Tidepool platform](https://github.com/tidepool-org/platform) | Open backend API of Tidepool, a nonprofit diabetes data platform that stores device uploads under one data model. | glucose | BSD-2-Clause | 31 | 2026-12 |
| [Polar Flow server](https://github.com/StuMason/polar-flow-server) | Self-hosted store that syncs everything from Polar Flow and keeps it for analysis and AI access. | Polar, Polar watches | unknown | 29 | 2026-12 |
| [Quantified Flu](https://github.com/OpenHumans/quantified-flu) (quiet) | Open Humans citizen-science project checking whether wearable heart rate and temperature flag illness early. | Fitbit, Oura, Apple Watch | MIT | 26 | 2024-11 |
| [Open Wearables Flutter SDK](https://github.com/the-momentum/open_wearables_health_sdk) | Flutter plugin for background sync of HealthKit and Health Connect data into an Open Wearables server. | Apple Health, Health Connect | MIT | 24 | 2026-11 |
| [JupyterHealth Exchange](https://github.com/jupyterhealth/jupyterhealth-exchange) | Server for consented collection and sharing of wearable and patient-generated data as FHIR-wrapped Open mHealth records. | heart-rate, hrv, sleep, steps, activity | MIT | 19 | 2026-12 |
| [Open Wearables React Native SDK](https://github.com/the-momentum/open-wearables-react-native-sdk) | React Native bindings for pushing phone health-store data to an Open Wearables server. | Apple Health, Health Connect | MIT | 16 | 2026-11 |
| [Open Wearables Android SDK](https://github.com/the-momentum/open_wearables_android_sdk) | Android SDK that syncs Health Connect records to a self-hosted Open Wearables server. | Health Connect | unknown | 14 | 2026-12 |
| [Open Wearables iOS SDK](https://github.com/the-momentum/open_wearables_ios_sdk) | Swift SDK that syncs HealthKit data from an iPhone in the background to a self-hosted Open Wearables server. | Apple Watch, iPhone | MIT | 14 | 2026-12 |
| [walk2win](https://github.com/99x/walk2win) (quiet) | Online walking challenge for workplaces that counts steps for team competitions. | Google Fit | MIT | 12 | 2023-09 |
| [Drishti](https://github.com/E-Health/drishti) (quiet) | Open mHealth sense-plan-act framework built on FHIR for health data. |  | unknown | 11 | 2022-10 |
| [vytalLink](https://github.com/xmartlabs/vytalLink) | Open app and bridge that exposes Apple Health and Health Connect data to AI assistants and other tools. | Apple Health, Health Connect, Apple Watch | MIT | 10 | 2026-12 |
| [Wearables-Merged](https://github.com/WearableAnalytics/Wearables-Merged) | Cloud-native wearable analytics framework with FHIR output from Charite. | heart-rate, activity | unknown | 9 | 2026-12 |
| [cardioguard-mg](https://github.com/firatmio/cardioguard-mg) | Platform that collects real-time Holter ECG data, runs anomaly detection and shows the results to patients and doctors. | ecg | unknown | 8 | 2026-09 |
| [@clipin/convex-wearables](https://github.com/clipinfit/convex-wearables) | Convex component that normalises integrations with several wearable vendors and generates deterministic synthetic health data. | Garmin, Samsung, WHOOP, Suunto | Apache-2.0 | 5 | 2026-10 |
| [VitaSync](https://github.com/biosync-io/vitasync) | Self-hosted platform that syncs several wearable clouds into one store with analysis and charts. | heart-rate, hrv, sleep, steps, activity | AGPL-3.0 | 4 | 2026-05 |
| [W4H integrated toolkit](https://github.com/USC-InfoLab/w4h-integrated-toolkit) (quiet) | Research toolkit for ingesting, storing and analysing multi-device wearable data in one database. | heart-rate, hrv, sleep, steps, activity | unknown | 4 | 2024-05 |
| [Wearsync](https://github.com/malik3d/Wearsync) | Open multi-wearable aggregator for Garmin, WHOOP, Oura and Apple Health data. | Garmin, WHOOP, Oura, Apple Health | unknown | 4 | 2026-04 |
| [aggregator](https://github.com/alzyras/aggregator) | Python app that collects health and productivity records from Google Fit and other services into MySQL. | Google Fit | unknown | 3 | 2026-08 |
| [Resilient platform](https://github.com/tmi-lab/Resilient-Platform-and-Dataset) | Digital platform that integrates data from wearable devices for remote monitoring, with a dataset. |  | MIT | 3 | 2026-04 |
| [omh-shim (JupyterHealth)](https://github.com/jupyterhealth/omh-shim) | Converts vendor wearable data into Open mHealth schemas for JupyterHealth. | heart-rate, hrv, sleep, steps, activity | MIT | 2 | 2026-11 |
| [Open Wearables Apple Health](https://openwearables.io/docs/providers/apple-health) | Open Wearables docs for bringing Apple Health data into a self-hosted REST API under one schema. | Apple Health | MIT |  |  |
| [Open Wearables Garmin](https://openwearables.io/docs/providers/garmin-api-integration) | Open Wearables docs for bringing Garmin data into a self-hosted REST API under one schema. | Garmin | MIT |  |  |
| [Open Wearables Google Health](https://openwearables.io/docs/providers/google-api-integration) | Open Wearables docs for bringing Google Health data into a self-hosted REST API under one schema. | Google Health | MIT |  |  |
| [Open Wearables Health Connect and Samsung Health](https://openwearables.io/docs/sdk/android/integration) | Open Wearables Android SDK docs for bringing Health Connect and Samsung Health data into one schema. | Health Connect, Samsung Health | MIT |  |  |
| [Open Wearables Oura](https://openwearables.io/docs/providers/oura-api-integration) | Open Wearables docs for bringing Oura data into a self-hosted REST API under one schema. | Oura | MIT |  |  |
| [Open Wearables Polar](https://openwearables.io/docs/providers/polar-api-integration) | Open Wearables docs for bringing Polar data into a self-hosted REST API under one schema. | Polar | MIT |  |  |
| [Open Wearables SensorBio](https://openwearables.io/docs/providers/sensorbio-api-integration) | Open Wearables docs for bringing SensorBio data into a self-hosted REST API under one schema. | SensorBio | MIT |  |  |
| [Open Wearables Strava](https://openwearables.io/docs/providers/strava-api-integration) | Open Wearables docs for bringing Strava activity data into a self-hosted REST API under one schema. | Strava | MIT |  |  |
| [Open Wearables Suunto](https://openwearables.io/docs/providers/suunto-api-integration) | Open Wearables docs for bringing Suunto data into a self-hosted REST API under one schema. | Suunto | MIT |  |  |
| [Open Wearables Ultrahuman](https://openwearables.io/docs/providers/ultrahuman-api-integration) | Open Wearables docs for bringing Ultrahuman data into a self-hosted REST API under one schema. | Ultrahuman | MIT |  |  |
| [Open Wearables WHOOP](https://openwearables.io/docs/providers/whoop-api-integration) | Open Wearables docs for bringing WHOOP data into a self-hosted REST API under one schema. | WHOOP | MIT |  |  |
| [Open Wearables Withings](https://openwearables.io/docs/providers/withings-api-integration) | Open Wearables docs for bringing Withings data into a self-hosted REST API under one schema. | Withings | MIT |  |  |
| [pulse-health-core](https://crates.io/crates/pulse-health-core) | Rust core library that syncs Garmin Connect and Intervals.icu data and scores it. | Garmin | MIT |  |  |

## Training logs

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Workout.cool](https://github.com/Snouzy/workout-cool) | Open workout planning and logging web app. | activity | MIT | 8.7k | 2026-12 |
| [wger](https://github.com/wger-project/wger) | Self-hosted workout, nutrition and weight logger with an API; no direct wearable sync, but a common target for imports. | Fitbit, Garmin | AGPL-3.0 | 7.4k | 2026-12 |
| [SparkyFitness](https://github.com/CodeWithCJ/SparkyFitness) | Self-hosted family tracker for food, exercise, water and health metrics with health-app sync. | steps, activity, weight | unknown | 7k | 2026-12 |
| [wanderer](https://github.com/open-wanderer/wanderer) | Self-hosted trail database that imports GPX/FIT tracks and can sync from Strava and Komoot. | gps | AGPL-3.0 | 4.1k | 2026-12 |
| [Endurain](https://github.com/endurain-project/endurain) | Self-hosted fitness tracker that imports activities and health data from Garmin Connect, Strava and FIT/GPX/TCX files. | Garmin | AGPL-3.0 | 2.5k | 2026-12 |
| [GoldenCheetah](https://github.com/GoldenCheetah/GoldenCheetah) | Desktop training-analysis software that reads FIT and other files from most bike computers, watches and power meters. | Garmin, Wahoo, Polar, Suunto, Garmin watches, Polar H10 | GPL-3.0 | 2.3k | 2026-12 |
| [elevate](https://github.com/thomaschampagne/elevate) | Electron app tracking fitness and progress from Strava activities, with per-activity analysis. | Strava | MPL-2.0 | 1.5k | 2025-08 |
| [OpenTracks](https://github.com/OpenTracksApp/OpenTracks) (archived) | Android app that records outdoor tracks and reads Bluetooth heart-rate straps; the repository has moved to Codeberg. | heart-rate, gps | Apache-2.0 | 1.4k | 2025-08 |
| [GPXSee](https://github.com/tumic0/GPXSee) | Desktop viewer and analyser for GPX, TCX, FIT and other track files, including heart rate and cadence. | Garmin | GPL-3.0 | 1.3k | 2026-12 |
| [workout-tracker](https://github.com/jovandeginste/workout-tracker) | Self-hosted workout tracker for running and other GPX-based activities. | gps | unknown | 1.3k | 2026-12 |
| [wingfit](https://github.com/itskovacs/wingfit) | Self-hosted fitness app for planning workouts and personal records that can use smartwatch data. |  | unknown | 539 | 2025-08 |
| [NutriTrace](https://github.com/TraceApps/nutritrace) | Self-hosted nutrition tracker with integrations for Fitbit, Withings, Garmin and Health Connect. | Fitbit, Withings, Garmin | AGPL-3.0 | 439 | 2026-12 |
| [Runalyze](https://github.com/Runalyze/Runalyze) (archived) | Training log and analysis platform that imports FIT, TCX and GPX files with HRV and heart-rate analysis. | Garmin, Polar, Suunto | unknown | 226 | 2019-11 |
| [OpenAthlete](https://github.com/openathleteorg/openathlete) | Self-hostable endurance training platform (TrainingPeaks-style) that imports activity files. | heart-rate, hrv, sleep, steps, activity, gps | AGPL-3.0 | 176 | 2026-12 |
| [pytrainer](https://github.com/pytrainer/pytrainer) | Desktop training log that imports GPX, TCX and FIT files from sport watches. | Garmin | GPL-2.0 | 130 | 2025-10 |
| [OpenWorkoutTracker](https://github.com/msimms/OpenWorkoutTracker) | iOS workout tracker for cycling, running and strength that reads Bluetooth sensors. | activity | unknown | 87 | 2026-11 |
| [ConnectStats](https://github.com/roznet/connectstats) | iOS apps and tools for analysing Garmin and Strava fitness data; has a companion Garmin Health API server. | Garmin | MIT | 86 | 2026-12 |
| [MyTourbook](https://github.com/mytourbook/mytourbook) | Desktop tour and training log that imports data from many GPS watches and bike computers. | Garmin, Polar, Suunto | GPL-2.0 | 82 | 2026-12 |
| [PerfectGymCoach](https://github.com/alessioGalatolo/PerfectGymCoach) | Android gym workout app with Wear OS integration, built in Jetpack Compose. | Wear OS | GPL-3.0 | 67 | 2026-12 |
| [GoldenCheetah OpenData](https://github.com/GoldenCheetah/OpenData) | Project and tools for an open dataset of anonymised workouts donated by GoldenCheetah users. | heart-rate, activity, gps | unknown | 48 | 2026-10 |
| [velomate](https://github.com/elduty/velomate) | Self-hosted cycling analytics with Strava ingestion and Grafana dashboards. | heart-rate, activity, gps | unknown | 47 | 2026-11 |
| [athlete_data_warehouse](https://github.com/pgalko/athlete_data_warehouse) (quiet) | Bulk-downloads exercise, wellness and glucose data from trackers into a local SQL database. | Garmin, FreeStyle Libre | GPL-3.0 | 30 | 2023-03 |
| [activities (flopp)](https://github.com/flopp/activities) (quiet) | Self-hosted overview of Strava-synced running and cycling activities. | heart-rate, activity, gps | MIT | 28 | 2024-01 |
| [Apex-Velo-Lab](https://github.com/dacronje-quant/Apex-Velo-Lab) | Desktop cycling app with ERG indoor rides over Bluetooth, training analytics and Strava sync. | Strava | MIT | 22 | 2026-12 |
| [fittrackee-uploader](https://github.com/ebrithiljonas/fittrackee-uploader) | Desktop companion that uploads workout files to FitTrackee. | heart-rate, activity, gps | MIT | 22 | 2026-12 |
| [trk training diary](https://github.com/munzaz1/trk) (quiet) | Self-hosted PHP training diary that holds routes, statistics and photos on the owner's server. | gps | MIT | 22 | 2021-09 |
| [MRC_creator](https://github.com/helderlopes/MRC_creator) | Generates indoor cycling workout files in .mrc, .erg, .zwo and .fit formats from a text plan. | Garmin | MIT | 17 | 2026-07 |
| [PWRX](https://github.com/cyclenoid/pwrx_public) | Self-hosted training analytics that imports FIT, GPX and TCX files and Strava exports. | heart-rate, activity, gps | Apache-2.0 | 15 | 2026-10 |
| [Tempo](https://github.com/trevordavies095/tempo) | Self-hosted Strava alternative that imports GPX, FIT and CSV files from Garmin, Apple Watch and Strava. | Garmin, Apple Watch | MIT | 15 | 2026-11 |
| [TrainingGeeks](https://github.com/arin-jaff/TrainingGeeks) | Self-hosted training log with fitness and fatigue modelling over your activity files. | heart-rate, activity, gps | AGPL-3.0 | 15 | 2026-09 |
| [velocorner.com](https://github.com/peregin/velocorner.com) | Cycling platform for tracking and analysing rides. |  | MIT | 13 | 2026-12 |
| [velorki](https://github.com/orkitec/velorki) | Offline bike route planner and navigator that records rides with sensors and exports GPX, FIT and TCX. | activity, gps | AGPL-3.0 | 12 | 2026-12 |
| [Statistics for Strava](https://github.com/robiningelbrecht/statistics-for-strava) | Self-hosted dashboard that builds detailed statistics from your Strava activities. | heart-rate, activity, gps | unknown | 11 | 2026-07 |
| [garmin-to-fittrackee](https://github.com/Dryusdan/garmin-to-fittrackee) | Script that copies Garmin Connect activities into a FitTrackee instance. | Garmin | GPL-3.0 | 10 | 2026-08 |
| [mytral](https://github.com/dvorka/mytral) | Desktop athlete training log that analyses FIT and GPX activity files. | activity | AGPL-3.0 | 8 | 2026-11 |
| [WattLoom](https://github.com/Ashikaga1974/WattLoom) | Local-first analytics for cyclists covering training load, fitness, power estimates and personal records. | activity | AGPL-3.0 | 8 | 2026-12 |
| [Apollo-Running](https://github.com/LetsLearntocodeforfun/Apollo-Running) | Local-first marathon training app with 33 plans, Garmin Connect and intervals.icu sync, and FIT, GPX and TCX import. | Garmin | MIT | 7 | 2026-12 |
| [biketracking](https://github.com/heyteacher/biketracking) | Android bike tracker that records routes on a map and reads Bluetooth LE heart-rate sensors. | heart-rate, gps | Apache-2.0 | 6 | 2026-05 |
| [sports-data-sync-web](https://github.com/kylin2005-art/sports-data-sync-web) | Self-hosted cycling workspace that syncs Garmin Connect, keeps FIT and GPX backups and builds ride reports. | Garmin | unknown | 5 | 2026-11 |
| [cycling-analyzer](https://github.com/999bug/cycling-analyzer) | Browser-only cycling analyser that parses FIT ride files locally into IndexedDB, with no upload to a server. | activity, gps | MIT | 4 | 2026-12 |
| [Pulse-Run](https://github.com/killernay/Pulse-Run) | Heart-rate-capped run and walk plans for people with AF, using Garmin and Apple Watch data. | Garmin, Apple Watch | unknown | 3 | 2026-12 |
| [Stryder](https://github.com/gchris79/Stryder) | Parses and stores Stryd running power data with a terminal UI and Django web views. | Stryd | MIT | 3 | 2026-04 |
| [tevling](https://github.com/veloek/tevling) | Web app for running challenges and competitions built from members' Strava activities. | Strava | AGPL-3.0 | 3 | 2026-08 |
| [velovigil](https://github.com/velovigil/velovigil) | Data-sovereign cycling platform that combines Karoo and Polar data with HRV and AI analysis. | Karoo, Polar | Apache-2.0 | 1 | 2026-08 |
| [FitoTrack](https://codeberg.org/jannis/FitoTrack) | Android fitness tracker that records workouts with GPS and Bluetooth heart-rate sensors, no account. | BLE heart rate straps, PineTime, Bangle.js 2 | GPL-3.0 |  |  |
| [FitTrackee](https://codeberg.org/FitTrackee/FitTrackee) | Self-hosted outdoor activity tracker that imports GPX, FIT, TCX and KML files from watches and bike computers. | heart-rate, activity, gps | AGPL-3.0 |  |  |
| [goffline](https://gitlab.com/a_ba/goffline) | Self-hosted Strava and Garmin Connect alternative built with Django and React. | Garmin | unknown |  |  |
| [OpenTracks](https://codeberg.org/OpenTracksApp/OpenTracks) | Privacy-first Android sport tracker that records GPS and Bluetooth heart rate, cadence and power sensors locally. | BLE heart rate straps | Apache-2.0 |  |  |

## RADAR-base

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [RADAR-base pRMT Android](https://github.com/RADAR-base/radar-prmt-android) | Passive remote-monitoring Android app that streams phone sensors and Bluetooth wearables into a RADAR-base study server. | Empatica E4, Faros, Polar, Fitbit | Apache-2.0 | 27 | 2026-11 |
| [RADAR-Kubernetes](https://github.com/RADAR-base/RADAR-Kubernetes) | Kubernetes deployment of the whole RADAR-base platform. |  | Apache-2.0 | 25 | 2026-12 |
| [RADAR-base Management Portal](https://github.com/RADAR-base/ManagementPortal) | Study, participant and device management service for RADAR-base deployments. |  | Apache-2.0 | 23 | 2026-10 |
| [RADAR-base Active app (aRMT)](https://github.com/RADAR-base/RADAR-Questionnaire) | Questionnaire app that delivers scheduled surveys within a RADAR-base study. |  | Apache-2.0 | 18 | 2026-11 |
| [radarpipeline](https://github.com/RADAR-base/radarpipeline) | Python package for feature generation and charts from RADAR-base study data. |  | Apache-2.0 | 8 | 2026-12 |
| [radar-commons-android](https://github.com/RADAR-base/radar-commons-android) | RADAR-base Android plugins that stream raw ECG, optical, RR and motion samples from Polar, Empatica, Faros and other devices into the platform. | Polar H10, Polar Verity Sense, Polar Vantage V3, Empatica E4, Bittium Faros | Apache-2.0 | 6 | 2026-11 |
| [RADAR-base REST connector](https://github.com/RADAR-base/RADAR-REST-Connector) | Kafka source that pulls wearable vendor APIs such as Fitbit into a RADAR-base study. | Fitbit, Oura | Apache-2.0 | 5 | 2026-12 |
| [RADAR-base Biovotion plugin](https://github.com/RADAR-base/radar-android-biovotion) (archived) | Archived pRMT plugin for the Biovotion Everion armband. | Biovotion Everion | Apache-2.0 | 2 | 2021-08 |
| [RADAR-base Empatica plugin](https://github.com/RADAR-base/radar-android-empatica) (archived) | Archived pRMT plugin that streamed raw Empatica E4 signals (BVP, EDA, temperature, motion) into RADAR-base. | Empatica E4 | Apache-2.0 | 2 | 2021-08 |
| [RADAR-base push endpoint](https://github.com/RADAR-base/RADAR-PushEndpoint) | Gateway that accepts push-based vendor data, such as the Garmin Health API, into RADAR-base. | Garmin | Apache-2.0 | 2 | 2026-12 |
| [RADAR-base docs](https://github.com/RADAR-base/radar-base-docs) | Source of the RADAR-base developer documentation. |  | Apache-2.0 | 1 | 2026-12 |
| [RADAR-base Faros plugin](https://github.com/RADAR-base/radar-android-faros) (archived) | Archived pRMT plugin for the Bittium Faros ECG patch. | Bittium Faros | Apache-2.0 | 1 | 2021-08 |
| [RADAR-base REST source auth](https://github.com/RADAR-base/RADAR-Rest-Source-Auth) | Service that runs the OAuth flow so participants can link wearable accounts to a study. | Fitbit, Garmin, Oura | Apache-2.0 | 1 | 2026-12 |
| [RADAR-base upload connector](https://github.com/RADAR-base/radar-upload-source-connector) | Lets researchers upload device files (for example Axivity or Empatica exports) into RADAR-base. | Axivity, Empatica | Apache-2.0 | 1 | 2026-10 |
| [radar-output-restructure](https://github.com/RADAR-base/radar-output-restructure) | Turns RADAR-base Avro archives into per-participant, per-topic CSV or JSON files. |  | Apache-2.0 | 1 | 2026-10 |
| [RADAR-base pRMT iOS](https://github.com/RADAR-base/radar-prmt-ios) (quiet) | iOS version of the RADAR-base passive monitoring app. | iPhone | Apache-2.0 | 0 | 2023-06 |
| [RADAR-base SensorKit plugin](https://github.com/RADAR-base/radar-sensorkit-cordova) (quiet) | Cordova plugin that brings Apple SensorKit data into the RADAR-base active app. | Apple Watch, iPhone | unknown | 0 | 2024-11 |
| [RADAR-base](https://bio.tools/RADAR-base) | Open mobile health platform that collects and analyses streaming data from sensors, wearables and phones. |  | unknown |  |  |

## Mobile sensing frameworks

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [phyphox Android](https://github.com/phyphox/phyphox-android) | Open app that records and exports phone sensor data, and reads external Bluetooth sensors. | accelerometer, gyroscope, audio | GPL-3.0 | 679 | 2026-12 |
| [PACO](https://github.com/google/paco) (archived) | Google's Personal Analytics Companion for experience-sampling studies. |  | Apache-2.0 | 331 | 2023-12 |
| [EmotionSense SensorManager](https://github.com/emotionsense/SensorManager) (archived) | Android sensor-sampling library from the EmotionSense project. | accelerometer, activity, gps | unknown | 226 | 2017-04 |
| [SensingKit iOS](https://github.com/SensingKit/SensingKit-iOS) | iOS framework for continuous mobile sensing in research apps. | iPhone | LGPL-3.0 | 116 | 2026-03 |
| [phyphox Arduino BLE](https://github.com/phyphox/phyphox-arduino) | Library that lets a homemade Bluetooth sensor stream data to the phyphox app. |  | LGPL-3.0 | 99 | 2026-11 |
| [funf](https://github.com/funf-org/funf-core-android) (quiet) | Early open Android sensing framework from MIT Media Lab. | accelerometer, activity, gps | unknown | 90 | 2017-08 |
| [phyphox iOS](https://github.com/phyphox/phyphox-ios) | iOS version of the phyphox sensor recording app. | accelerometer, gyroscope, audio | GPL-3.0 | 88 | 2026-12 |
| [Purple Robot](https://github.com/cbitstech/Purple-Robot) (quiet) | Northwestern CBITs Android sensing and automation platform. | accelerometer, activity, gps | unknown | 40 | 2017-04 |
| [Sensus](https://github.com/predictive-technology-laboratory/sensus) (quiet) | Cross-platform (Xamarin) mobile sensing system for research studies. | accelerometer, activity, gps | Apache-2.0 | 37 | 2023-09 |
| [ExtraSensory Android](https://github.com/cal-ucsd/ExtraSensoryAndroid) (quiet) | In-the-wild data collection app pairing phone and watch sensors with self-reported labels. | Pebble | MIT | 32 | 2018-05 |
| [CrowdSense iOS](https://github.com/SensingKit/CrowdSense-iOS) | Free continuous-sensing app for iOS built on SensingKit. | iPhone | LGPL-3.0 | 4 | 2026-03 |
| [Passive Data Kit (Django)](https://github.com/bric-digital/PassiveDataKit-Django) | Server for data collected by the Passive Data Kit mobile libraries. | accelerometer, activity, gps | Apache-2.0 | 4 | 2026-12 |
| [Passive Data Kit Android](https://github.com/bric-digital/PassiveDataKit-Android) | Android library for building passive sensing apps that report to Passive Data Kit. | accelerometer, activity, gps | Apache-2.0 | 3 | 2025-10 |
| [Purple Watch](https://github.com/cbitstech/Purple-Watch) (quiet) | Pebble watchface that collected accelerometer data for Purple Robot. | Pebble | GPL-3.0 | 1 | 2015-04 |
| [Open Sensing Research Platform](https://github.com/open-sensor-research-platform/osrp) | Multi-modal mobile sensing platform for academic studies. | accelerometer, activity, gps | Apache-2.0 | 0 | 2026-01 |
| [Passive Data Kit external sensors](https://github.com/bric-digital/PassiveDataKit-External-Sensors) (quiet) | Passive Data Kit module for collecting data from external sensors. |  | Apache-2.0 | 0 | 2024-03 |
| [Passive Data Kit HealthKit](https://github.com/bric-digital/PassiveDataKit-iOS-HealthKit) (quiet) | Passive Data Kit module that collects HealthKit data on iOS. | Apple Health | Apache-2.0 | 0 | 2021-10 |

## Personal record stores

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [HealthLog](https://github.com/MBombeck/HealthLog) | Self-hosted PWA for weight, blood pressure, glucose, sleep and more, with companion apps syncing Apple Health and Health Connect. | Apple Health, Health Connect, Withings, Apple Watch | unknown | 374 | 2026-12 |
| [health-workbench](https://github.com/notoriouslab/health-workbench) | Local desktop app that merges Taiwan's health passbook and Apple Health exports into a searchable personal record. | Apple Watch | MIT | 100 | 2026-11 |
| [HealthWallet.me](https://github.com/LifeValue/HealthWallet.me) | Patient-controlled health record app with on-device AI. | heart-rate | GPL-3.0 | 76 | 2026-11 |
| [aurboda](https://github.com/fiddur/aurboda) | Self-hosted personal data warehouse that pulls Health Connect, Oura, Garmin and Strava data and answers assistants through MCP. | Oura Ring, Garmin | AGPL-3.0 | 44 | 2026-12 |
| [haelan](https://github.com/bardesss/haelan) | Self-hosted dashboard and SQLite mirror of a household's Google Health (Fitbit) data. | Fitbit, Pixel Watch | AGPL-3.0 | 43 | 2026-12 |
| [Health Assistant](https://github.com/health-assistant-io/health-assistant) | Self-hosted health record joining labs, visits, medications and wearable data. | heart-rate, hrv, sleep, steps, activity | Apache-2.0 | 41 | 2026-12 |
| [PulsHealth](https://github.com/PulsHealth/pulshealth) | Moves Apple Health data into your own database with dashboards and a read-only MCP endpoint. | Apple Watch | Apache-2.0 | 34 | 2026-12 |
| [FreeReps](https://github.com/meltforce/FreeReps) | Self-hosted health data server with charts and an MCP interface. | heart-rate, hrv, sleep, steps, activity | MIT | 31 | 2026-12 |
| [healthquery](https://github.com/nikira-studio/healthquery) | Self-hosted dashboard that receives Android Health Connect data by webhook and stores it losslessly. | Health Connect | MIT | 12 | 2026-11 |
| [OwnHealth](https://github.com/GeiserX/OwnHealth) | Self-hosted health data layer for labs, records, wearables and genome. | Apple Watch | AGPL-3.0 | 7 | 2026-12 |
| [sanguity](https://github.com/sanguity/sanguity) | Self-hosted household health record that puts labs, visits and wearable data on one timeline. |  | AGPL-3.0 | 4 | 2026-12 |
| [vitametr](https://github.com/ACiDekCZ/vitametr) | Offline-first PWA tracking lab results and home measurements. | blood-pressure, weight | MPL-2.0 | 3 | 2026-11 |
| [@mstuart/vitals](https://github.com/mstuart/vitals) | Local-first archive of Google Health API data from Fitbit and Pixel Watch, with baseline-deviation alerts and an MCP server. | Fitbit, Pixel Watch | MIT | 1 | 2026-12 |
| [oura-platform](https://github.com/Egoushka/oura-platform) | Self-hosted warehouse that copies Oura data into your own Postgres or TimescaleDB. | Oura | Apache-2.0 | 1 | 2026-12 |

## Stanford Spezi

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [HealthGPT](https://github.com/StanfordBDHG/HealthGPT) | iOS app that lets you query your own Apple Health data in plain language. | Apple Watch, iPhone | MIT | 2k | 2026-07 |
| [Spezi](https://github.com/StanfordSpezi/Spezi) | Stanford modular Swift framework for building digital health and study apps. | Apple Watch | MIT | 262 | 2026-11 |
| [CardinalKit](https://github.com/CardinalKit/CardinalKit) | Earlier Stanford framework for digital health study apps (predecessor of Spezi). | Apple Watch | MIT | 183 | 2025-11 |
| [Spezi template app](https://github.com/StanfordSpezi/SpeziTemplateApplication) | Starting point for a new Spezi study app. |  | MIT | 142 | 2026-12 |
| [SpeziHealthKit](https://github.com/StanfordSpezi/SpeziHealthKit) | Spezi module for collecting HealthKit data in study apps. | Apple Watch | MIT | 40 | 2026-11 |
| [SpeziBluetooth](https://github.com/StanfordSpezi/SpeziBluetooth) | Spezi module for talking to Bluetooth devices, including standard health GATT services. | heart-rate, blood-pressure, weight | MIT | 20 | 2026-10 |
| [SpeziKt](https://github.com/StanfordSpezi/SpeziKt) | Kotlin and Android version of the Spezi framework. | Health Connect | MIT | 17 | 2026-09 |
| [SpeziFHIR](https://github.com/StanfordSpezi/SpeziFHIR) | Spezi modules for handling FHIR resources in apps. |  | MIT | 15 | 2026-04 |
| [Pediatric Apple Watch Study](https://github.com/StanfordBDHG/PediatricAppleWatchStudy) | Spezi-based study app collecting Apple Watch ECG and heart data from children. | Apple Watch | MIT | 12 | 2026-02 |
| [SpeziDataPipeline](https://github.com/StanfordSpezi/SpeziDataPipeline) | Tools for exporting, analysing and plotting data collected with Spezi apps. | heart-rate, hrv, sleep, steps, activity | MIT | 12 | 2026-11 |
| [MyHeart Counts (2025 app)](https://github.com/SchmiedmayerLab/MyHeartCounts-iOS) | Source of the relaunched MyHeart Counts iOS study app, built on Stanford Spezi and collecting Apple Watch data. | Apple Watch, iPhone | MIT | 7 | 2026-12 |
| [SpeziStudy](https://github.com/StanfordSpezi/SpeziStudy) | Definitions for reusable study components in Spezi apps. |  | MIT | 3 | 2026-12 |
| [Spezi Study Platform (web)](https://github.com/StanfordSpezi/SpeziStudyPlatform-Web) | Web console for setting up and managing Spezi studies. |  | MIT | 2 | 2026-05 |
| [SpeziSensorKit](https://github.com/StanfordSpezi/SpeziSensorKit) | Spezi module for reading Apple SensorKit research data. | Apple Watch, iPhone | MIT | 2 | 2026-04 |

## Quantified-self platforms

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [HPI (Human Programming Interface)](https://github.com/karlicoss/HPI) | Python layer that turns personal exports, including some wearable and fitness sources, into one queryable interface. | heart-rate, hrv, sleep, steps, activity | MIT | 1.7k | 2026-12 |
| [qs_ledger](https://github.com/markwk/qs_ledger) (quiet) | Notebooks that collect and analyse personal data from Fitbit, Oura, Apple Health and other trackers. | Fitbit, Oura, Apple Health, Apple Watch | MIT | 1.1k | 2022-08 |
| [Nomie 6 (open source)](https://github.com/open-nomie/nomie6-oss) | Open-sourced final version of the Nomie self-tracking app. |  | MIT | 588 | 2025-10 |
| [Perfice](https://github.com/p0lloc/perfice) | Open self-tracking app for custom trackers, correlations and goals. |  | MIT | 473 | 2026-06 |
| [heedy](https://github.com/heedy/heedy) (quiet) | Self-hosted aggregator for personal metrics with plugins and an analysis engine. | Fitbit | Apache-2.0 | 424 | 2022-06 |
| [Fluxtream](https://github.com/fluxtream/fluxtream-app) (quiet) | Early open personal-data aggregator that pulled Fitbit, Withings, Zeo and other devices into one timeline. | Fitbit, Withings, Zeo | unknown | 152 | 2022-12 |
| [quantifiedme](https://github.com/ErikBjare/quantifiedme) | Notebooks joining ActivityWatch with sleep, heart rate and other self-tracking data. | Fitbit, Oura | unknown | 101 | 2026-10 |
| [data-diary](https://github.com/pleonova/data-diary) (quiet) | Personal dashboard that pulls tracker APIs, including Fitbit, into a minute-by-minute view of the day. | Fitbit | MIT | 22 | 2021-02 |
| [lifebot](https://github.com/cjroth/lifebot) (quiet) | Logs life events to Google Sheets from text messages and pulls daily Fitbit data in automatically. | Fitbit | MIT | 22 | 2023-03 |
| [qs (mcwaage1)](https://github.com/mcwaage1/qs) (quiet) | Personal data aggregator and dashboard for self-trackers. | Fitbit | MIT | 21 | 2023-05 |
| [Open-Everything-App](https://github.com/ChrisQGeorge/Open-Everything-App) | Self-hosted quantified-self aggregator and dashboard. | heart-rate, hrv, sleep, steps, activity | MIT-0 | 18 | 2024-12 |
| [Nomie Apple Watch app](https://github.com/RdeLange/nomie-applewatch-app) | Apple Watch app that logs to the open Nomie self-tracker. | Apple Watch | unknown | 7 | 2026-08 |
| [heedy Fitbit plugin](https://github.com/heedy/heedy-fitbit-plugin) (quiet) | Syncs Fitbit data into a heedy server. | Fitbit | unknown | 5 | 2023-03 |

## Self-hosted dashboards

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [fitness-dashboard (Fitbit)](https://github.com/jlai/fitness-dashboard) | Web dashboard for viewing Fitbit statistics. | Fitbit | MIT | 95 | 2026-12 |
| [Healthkit-influxdb-grafana](https://github.com/ivailop7/Healthkit-influxdb-grafana) (quiet) | Flask endpoint that receives HealthKit data and stores it in InfluxDB for Grafana. | Apple Watch | MIT | 38 | 2022-11 |
| [wristside](https://github.com/samiamjidkhan/wristside) | Open web dashboard for Fitbit and Google Health data. | Fitbit, Pixel Watch | MIT | 20 | 2026-10 |
| [reactfit](https://github.com/learnetto/reactfit) (quiet) | Rails and React fitness dashboard fed by Fitbit data. | Fitbit | unknown | 17 | 2017-08 |
| [life-dashboard-stack](https://github.com/owen282000/life-dashboard-stack) | Postgres and Grafana stack with ready dashboards for Health Connect and Apple Health data. | Health Connect, Apple Health, Android, Apple Watch | MIT | 16 | 2026-12 |
| [healthier](https://github.com/cbukenya/healthier) | Self-hostable dashboard for Google Health (Fitbit) sleep, HRV and activity. | Fitbit, Pixel Watch | AGPL-3.0 | 15 | 2026-12 |
| [wrist-wearables-data-monitor](https://github.com/zenalytiks/wrist-wearables-data-monitor) (quiet) | Plotly Dash web app that visualises wrist wearable heart rate, mood and emotion data. | heart-rate | GPL-3.0 | 9 | 2022-03 |
| [fitbit-health-explorer](https://github.com/Paari/fitbit-health-explorer) | Local-first Fitbit dashboard with recovery-style views. | Fitbit | unknown | 8 | 2026-06 |
| [MMM-GConnect](https://github.com/tderflinger/MMM-GConnect) | MagicMirror module that shows sports data from a Garmin Connect account. | Garmin | MIT | 7 | 2026-02 |
| [gallant-dashboard](https://github.com/ChrisTitusTech/gallant-dashboard) | Self-hosted dashboard for a private WHOOP history of strain, sleep and recovery. | WHOOP | MIT | 4 | 2026-12 |
| [tonnd](https://github.com/hemati/tonnd) | Self-hosted dashboard joining Fitbit, Renpho scale and Hevy workout data. | Fitbit, Renpho | AGPL-3.0 | 4 | 2026-05 |
| [EmbracePlus Visualizer](https://github.com/JocelynVelarde/EmbracePlus-Visualizer) (quiet) | Visualises raw Avro files exported from the Empatica EmbracePlus research watch. | Empatica EmbracePlus | unknown | 3 | 2024-08 |
| [Vitals Command Center](https://github.com/8tp/Vitals-Command-Center) | Self-hosted dashboard unifying Fitbit, Oura, WHOOP and Apple Health. | Fitbit, Oura, WHOOP, Apple Health | MIT | 3 | 2026-07 |

## Commercial unified APIs (open SDKs)

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Junction (Vital) iOS SDK](https://github.com/tryVital/vital-ios) | Swift client for the commercial Junction (formerly Vital) API, covering HealthKit and Bluetooth device integrations. | Apple Health, Apple Watch | unknown | 31 | 2026-12 |
| [Sahha React Native SDK](https://github.com/sahha-ai/sahha-react-native) | Open SDK for the commercial Sahha API, which scores phone and wearable data. | Apple Health, Health Connect | MIT | 17 | 2026-12 |
| [@pshkv/bridge-health](https://github.com/sint-ai/sint-protocol) | Open health-data governance layer over FHIR and HealthKit or Health Connect, adding consent controls. | Apple Watch | Apache-2.0 | 15 | 2026-11 |
| [Terra SDK for iOS](https://github.com/tryterra/TerraiOS) | Open SDK for the commercial Terra API that reads Apple Health and other sources on the phone. | Apple Health | MIT | 13 | 2026-12 |
| [Terra React Native SDK](https://github.com/tryterra/terra-react) | React Native wrapper over the Terra iOS and Android SDKs. | Apple Health, Health Connect, Samsung Health | MIT | 12 | 2026-10 |
| [Junction (Vital) Android SDK](https://github.com/tryVital/vital-android) | Android client for the Junction (formerly Vital) API with Health Connect and Bluetooth device support. | Health Connect | unknown | 11 | 2026-12 |
| [Junction (Vital) docs](https://github.com/tryVital/docs) | Source of the Junction (formerly Vital) API documentation, including its unified data model. | heart-rate, hrv, sleep, steps, activity | AGPL-3.0 | 10 | 2026-12 |
| [pryv-bridge-thryve](https://github.com/perki/pryv-bridge-thryve) (quiet) | Bridge that moves data from the commercial Thryve wearable API into a Pryv data server. | heart-rate, hrv, sleep, steps, activity | GPL-3.0 | 3 | 2023-03 |
| [ROOK sample data structures](https://github.com/RookeriesDevelopment/rook-data-datasets) | Sample JSON from the commercial ROOK API for each source it supports: a readable view of its unified schema. | Garmin, Oura, Fitbit, Apple Health | unknown | 2 | 2026-05 |
| [Terra OpenAPI spec](https://github.com/tryterra/openapi) | OpenAPI description of the Terra unified wearable API: a readable example of a commercial unified schema. | heart-rate, hrv, sleep, steps, activity | Apache-2.0 | 2 | 2026-12 |
| [@healthsync/core](https://github.com/Vinamra111/health-sync-sdk) | Core TypeScript SDK for a health integration platform that reads HealthKit, Health Connect, Fitbit and Garmin data. | Garmin, Fitbit | MIT | 1 | 2026-01 |
| [ROOK iOS SDK](https://github.com/RookeriesDevelopment/rook-ios-sdk) | Swift package for the commercial ROOK API that reads Apple Health with consent and syncs it. | Apple Health | unknown | 1 | 2026-11 |

## Gadgetbridge data

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Nextcloud Gadgetbridge app](https://github.com/nickv-nextcloud/gadgetbridge) (quiet) | Nextcloud app that charts the data in an uploaded Gadgetbridge database. |  | AGPL-3.0 | 29 | 2018-03 |
| [gadgetStats](https://github.com/tomthe/gadgetStats) (quiet) | Android companion that charts step and heart rate data from Gadgetbridge. | heart-rate, steps | unknown | 19 | 2018-04 |
| [Gadgetbridge Nextcloud client](https://github.com/Freeyourgadget/nextcloud-client) (quiet) | Companion app that syncs Gadgetbridge health data to Nextcloud. | heart-rate, hrv, sleep, steps, activity | AGPL-3.0 | 16 | 2022-09 |
| [FitBridge](https://github.com/moh53n/FitBridge) (quiet) | Syncs Gadgetbridge exports into Google Fit. | Gadgetbridge | GPL-3.0 | 12 | 2024-06 |
| [GadgetbridgeMqtt](https://github.com/Progaros/GadgetbridgeMqtt) | Publishes Gadgetbridge data over MQTT for home servers. | heart-rate, hrv, sleep, steps, activity | unknown | 8 | 2025-09 |
| [gadgetbridge_plotter](https://github.com/JanKrAppel/gadgetbridge_plotter) (quiet) | Plotting script for Gadgetbridge databases. | heart-rate, hrv, sleep, steps, activity | MIT | 3 | 2018-02 |
| [strava-gadgetbridge-uploader](https://github.com/ermshiperete/strava-gadgetbridge-uploader) | Uploads Gadgetbridge workout exports to Strava. | heart-rate, activity, gps | MIT | 3 | 2025-12 |
| [gadgetbridge-pulse](https://github.com/KaiserRuben/gadgetbridge-pulse) | Dashboard over a Gadgetbridge SQLite export with a local-LLM coach. | heart-rate, hrv, sleep, steps, activity | unknown | 2 | 2026-07 |
| [gadgetbridge_visualizer](https://github.com/mpope9/gadgetbridge_visualizer) (quiet) | Application for charting Gadgetbridge data in more depth than the app. |  | MIT | 2 | 2022-07 |
| [gadgetStatsWeb](https://github.com/tomthe/gadgetStatsWeb) (quiet) | Web app that charts Mi Band and Amazfit data from a Gadgetbridge database. | Mi Band, Amazfit | unknown | 1 | 2022-06 |
| [PyFit](https://codeberg.org/jdom/PyFit) | GTK desktop fitness tracker that can import a Gadgetbridge database (Mi Bands so far). | Mi Band | unknown |  |  |

## Study platforms

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Mining-Minds](https://github.com/ubiquitous-computing-lab/Mining-Minds) (quiet) | Services and tools for recognising activities and health from smartphone and wearable sensors. | accelerometer, activity | Apache-2.0 | 57 | 2022-04 |
| [Platform](https://github.com/StanfordScreenomics/Platform) | Android framework capturing screenshots for behavioural research. | Android | unknown | 31 | 2026-04 |
| [octopus-sensing](https://github.com/octopus-sensing/octopus-sensing) | Experiment framework that runs sessions with Shimmer, EEG and galvanic-skin-response sensors plus questionnaires. | Shimmer | GPL-3.0 | 19 | 2026-02 |
| [neurobooth-os](https://github.com/neurobooth/neurobooth-os) | Python package for synchronised multi-device data acquisition in digital phenotyping studies. | heart-rate, accelerometer | BSD-3-Clause | 10 | 2026-11 |
| [omnitrack_android](https://github.com/yghokim/omnitrack_android) (quiet) | Android app for flexible self-tracking in studies, from KAIST and Seoul National University. | activity | MIT | 10 | 2021-03 |
| [Grove](https://github.com/SchmiedmayerLab/Grove) | Stanford framework for building interoperable digital health apps. | heart-rate, activity | MIT | 5 | 2026-12 |
| [Sage Bridge server](https://github.com/Sage-Bionetworks/BridgeServer2) | Backend of Sage Bionetworks' Bridge platform for mobile health studies. |  | unknown | 5 | 2026-07 |
| [etc-lab tempo](https://github.com/etc-lab/tempo) | Self-hosted, unattended Fitbit data collection for research studies through the Google Health API. | Fitbit | unknown | 1 | 2026-07 |
| [Apple SensorKit](https://developer.apple.com/documentation/sensorkit) | Apple research-only API that exposes Apple Watch and iPhone sensor data to approved studies. | Apple Watch, iPhone | proprietary, application |  |  |
| [Nightscout Data Commons](https://www.openhumans.org/activity/nightscout-data-commons) | Open Humans collection that gathers Nightscout CGM data sets from community members for research. | glucose | unknown |  |  |

## CARP

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Flutter health plugin](https://github.com/carp-dk/flutter-plugins) | CARP-maintained Flutter plugins, including the widely used health plugin for HealthKit and Health Connect. | Apple Health, Health Connect | unknown | 609 | 2026-11 |
| [CARP Mobile Sensing (Flutter)](https://github.com/carp-dk/carp.sensing-flutter) | Flutter framework for mobile sensing studies, with packages for wearables such as Polar and Movesense. | Polar, Movesense, Android, iPhone | MIT | 84 | 2026-11 |
| [CARP Core](https://github.com/carp-dk/carp.core-kotlin) | Infrastructure-agnostic domain model for distributed study data collection (the CAMS core). |  | MIT | 24 | 2026-12 |
| [CARP Study App](https://github.com/carp-dk/carp_study_app) | Generic participant app for running CARP studies. |  | MIT | 10 | 2026-11 |
| [CARP Web Services](https://github.com/carp-dk/carp-webservices-spring) | Spring Boot server implementing the CARP study and data API. |  | MIT | 3 | 2026-12 |
| [CARP Gardener](https://github.com/carp-dk/carp-gardener) | Framework for server-side integration of wearable and activity-tracker clouds into CARP. | heart-rate, hrv, sleep, steps, activity | MIT | 1 | 2026-11 |
| [Movesense Plus](https://github.com/carp-dk/movesense_plus) | Flutter plugin bundling the Movesense MDS SDK for Movesense sensors. | Movesense | MIT | 1 | 2026-11 |
| [mpathsenser](https://github.com/koenniem/mpathsenser) | R package for processing passive sensing data from m-Path Sense, which builds on CARP. | accelerometer, activity, gps | GPL-3.0 | 1 | 2026-10 |
| [carp_polar_package](https://github.com/carp-dk/carp.sensing-flutter/tree/main/packages/carp_polar_package) | CARP Mobile Sensing package that samples ECG, optical, PP-interval and motion data from Polar H10, H9 and Verity Sense into a CARP study. | Polar H10, Polar H9, Polar Verity Sense | MIT |  |  |

## ResearchKit family

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [ResearchKit](https://github.com/ResearchKit/ResearchKit) | Apple open-source framework for building research study apps with consent, surveys and active tasks. | iPhone, Apple Watch | unknown | 5.8k | 2026-09 |
| [CareKit](https://github.com/carekit-apple/CareKit) | Apple open-source framework for care-plan and symptom-tracking apps that can use HealthKit. | iPhone, Apple Watch | unknown | 2.5k | 2026-04 |
| [ResearchStack](https://github.com/ResearchStack/ResearchStack) (quiet) | Android SDK for research study apps modelled on ResearchKit. |  | Apache-2.0 | 150 | 2024-03 |
| [mPower](https://github.com/ResearchKit/mPower) (archived) | Source of the mPower Parkinson's study app (Sage Bionetworks) using phone motion tasks. | iPhone | BSD-3-Clause | 94 | 2020-04 |
| [MyHeart Counts (2015)](https://github.com/ResearchKit/MyHeartCounts) (archived) | Source of Stanford's original MyHeart Counts ResearchKit app that collected activity and fitness data. | iPhone, Apple Watch | unknown | 65 | 2015-10 |
| [ParseCareKit](https://github.com/netreconlab/ParseCareKit) | Syncs CareKit apps (iOS and watchOS) to a self-hosted Parse server. | Apple Watch | MIT | 42 | 2026-06 |
| [SMART Markers](https://github.com/SMARTMarkers/smartmarkers-ios) (quiet) | iOS framework that sends patient-generated data, including HealthKit, to clinicians via SMART on FHIR. | Apple Health | unknown | 25 | 2024-08 |
| [Mindful-Moves](https://github.com/Jason-TsangGL/Mindful-Moves) (quiet) | ResearchKit pilot-study app on 24-hour movement guideline adherence from personal smart devices. | activity | unknown | 5 | 2023-05 |

## Study data pipelines

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [RAPIDS](https://github.com/carissalow/rapids) | Reproducible pipeline that extracts behavioural features from phone sensing and Fitbit data (AWARE, Beiwe and others). | Fitbit | AGPL-3.0 | 45 | 2026-03 |
| [StudentLife R tools](https://github.com/frycast/studentlife) | R package for loading and navigating the StudentLife phone-sensing dataset. | accelerometer, sleep, gps, audio | GPL-3.0 | 25 | 2026-11 |
| [Devicely](https://github.com/hpi-dhc/devicely) (quiet) | Python package that reads, time-shifts and writes data from Empatica, Everion, Faros, Muse, Shimmer and other research wearables. | Empatica E4, Biovotion Everion, Bittium Faros, Muse, Shimmer, Everion | MIT | 16 | 2024-02 |
| [niimpy](https://github.com/digitraceslab/niimpy) | Python toolbox for preprocessing and analysing behavioural data from AWARE and wearables. | accelerometer, activity, gps | MIT | 15 | 2026-09 |
| [Yawnalyzer](https://github.com/DepressionCenter/Yawnalyzer) | Cleans Apple Watch data collected through SensorKit and derives sleep and gait metrics. | Apple Watch, Fitbit | GPL-3.0 | 3 | 2026-12 |
| [Accelerometry Annotation Tool](https://zenodo.org/doi/10.5281/zenodo.19023755) | Web app for research teams to view and label activity segments in wearable accelerometry recordings. | accelerometer, activity | MIT |  |  |
| [Devicely](https://joss.theoj.org/papers/10.21105/joss.03679) | Python package for reading, time-shifting and writing wearable sensor data files. |  | CC-BY-4.0 |  |  |
| [Digital Days pipeline](https://zenodo.org/doi/10.5281/zenodo.23788441) | Measurement-burst pipeline for EMA, passive sensing and Fitbit data donation, with a read-only interactive explorer. | Fitbit | CC-BY-4.0 |  |  |

## Home Assistant

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Health_Bridge](https://github.com/gregt1993/Health_Bridge) | Home Assistant integration receiving Apple Health and Apple Watch data from a companion app. | Apple Watch | unknown | 60 | 2026-12 |
| [ha-workouts](https://github.com/mrvautin/ha-workouts) | Home Assistant integration for Garmin, Coros, Strava and Apple Health workout data. | Garmin, Coros, Apple Watch | MIT | 8 | 2026-12 |
| [life-dashboard-sleep-card](https://github.com/owen282000/life-dashboard-sleep-card) | Home Assistant card that draws one night of sleep stages as a hypnogram from Life Dashboard or the Companion app. | sleep | MIT | 7 | 2026-12 |
| [hass-polar-bluetooth](https://github.com/dnx231/hass-polar-bluetooth) | Reads a Polar heart-rate sensor over Bluetooth into Home Assistant. | Polar | MIT | 4 | 2026-11 |
| [ble_heart_rate_ha](https://github.com/chalimov/ble_heart_rate_ha) | Home Assistant integration that reads standard Bluetooth heart-rate straps directly, no vendor cloud. | Polar, Coospo, Wahoo | unknown | 3 | 2026-05 |
| [life-dashboard-activity-card](https://github.com/owen282000/life-dashboard-activity-card) | Home Assistant card showing daily steps, energy and exercise rings with a seven-day view and streak. | steps, activity | MIT | 3 | 2026-12 |
| [life-dashboard-year-card](https://github.com/owen282000/life-dashboard-year-card) | Home Assistant card showing a year of daily sensor values, such as steps and sleep, as a heatmap. | sleep, steps | MIT | 3 | 2026-12 |

## Activity analysis

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [FitTrackee](https://github.com/SamR1/FitTrackee) | Self-hosted outdoor activity tracker importing GPX and FIT files. | Garmin | AGPL-3.0 | 1.2k | 2026-12 |
| [ActivityLog2](https://github.com/alex-hhh/ActivityLog2) | Racket app analysing swim, bike and run activity data. | Garmin | GPL-3.0 | 371 | 2026-12 |
| [openivity.github.io](https://github.com/openivity/openivity.github.io) | Open fitness analytics platform with visualisation and import of FIT, GPX and TCX files. | Garmin | GPL-3.0 | 44 | 2026-11 |
| [cairn-core](https://github.com/opencairn-org/cairn-core) | Self-hosted activity tracker importing Strava, Garmin and GPX/TCX/FIT files. | Garmin | AGPL-3.0 | 4 | 2026-12 |
| [openRun](https://github.com/stretch0/openRun) | Self-hosted running log with watch sync. | Garmin | AGPL-3.0 | 3 | 2026-12 |
| [GoldenCheetah](https://www.goldencheetah.org) | FOSS software to import and analyse fitness data locally on Linux, MacOS and Windows. | heart-rate, activity | unknown |  |  |

## AWARE

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [AWARE Android client](https://github.com/denzilferreira/aware-client) (archived) | Android client that collects phone sensor data for researchers locally or to an AWARE server. |  | unknown | 89 | 2023-06 |
| [AWARE client](https://github.com/awareframework/aware-client) | Android client of the AWARE smartphone sensing framework for research studies. | accelerometer, activity, gps | Apache-2.0 | 23 | 2026-08 |
| [AWARE Micro](https://github.com/denzilferreira/aware-micro) | Lightweight server for collecting AWARE client data. |  | Apache-2.0 | 17 | 2024-12 |
| [AWARE Apple Watch sensor](https://github.com/awareframework/com.awareframework.ios.sensor.applewatch) | AWARE iOS module that collects Apple Watch data into AWARE studies. | Apple Watch | Apache-2.0 | 3 | 2026-12 |
| [AWARE Configurator](https://github.com/awareframework/AWARE-Configurator) | Tool for configuring AWARE study sensors and settings. |  | Apache-2.0 | 3 | 2026-07 |
| [AWARE Fitbit plugin](https://github.com/denzilferreira/com.aware.plugin.fitbit) (archived) | Archived AWARE plugin collecting Fitbit steps, heart rate and sleep. | Fitbit | unknown | 1 | 2019-10 |

## Beiwe

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Beiwe backend](https://github.com/onnela-lab/beiwe-backend) | Server for the Beiwe digital phenotyping platform: study setup, encrypted upload and data access. | accelerometer, activity, gps | BSD-3-Clause | 77 | 2026-11 |
| [Forest](https://github.com/onnela-lab/forest) | Python library that turns Beiwe phone-sensing data into mobility, sociability and activity summaries. | accelerometer, activity, gps | BSD-3-Clause | 38 | 2026-11 |
| [Beiwe Android](https://github.com/onnela-lab/beiwe-android) | Beiwe Android app that collects phone sensor data and surveys for studies. | accelerometer, activity, gps | BSD-3-Clause | 28 | 2026-09 |
| [Beiwe iOS](https://github.com/onnela-lab/beiwe-ios) | Beiwe iOS app for passive phone sensing and surveys. | accelerometer, activity, gps | BSD-3-Clause | 24 | 2026-12 |
| [Mano](https://github.com/onnela-lab/mano) | Python client for the Beiwe research platform API. |  | BSD-3-Clause | 4 | 2026-11 |
| [Beiwe sample data](https://github.com/onnela-lab/beiwe-data-sample) | Public sample of raw Beiwe phone-sensing data for testing pipelines. | accelerometer, activity, gps | CC-BY-SA-4.0 | 0 | 2026-11 |

## JITAI

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [HeartSteps 2.0](https://github.com/kpwhri/heartsteps) (quiet) | Application code of HeartSteps, a just-in-time physical-activity intervention driven by Fitbit data. | Fitbit | unknown | 11 | 2023-09 |
| [StepCountJITAI](https://github.com/reml-lab/StepCountJITAI) | Simulation environment for testing RL policies in step-count JITAIs. | steps | unknown | 6 | 2025-01 |
| [time-fit](https://github.com/peiyaoh/time-fit) | Framework for building time-based just-in-time adaptive interventions. | Fitbit | unknown | 6 | 2026-12 |
| [pJITAI](https://github.com/mDOT-Center/pJITAI) (quiet) | mDOT Center service for personalised just-in-time adaptive interventions using reinforcement learning. |  | unknown | 1 | 2024-01 |
| [pJITAI toolbox](https://github.com/MIACollaborative/pJITAI-toolbox) | Toolbox for designing personalised JITAIs. |  | unknown | 1 | 2026-07 |
| [HeartSteps V2 microservices](https://github.com/StatisticalReinforcementLearningLab/HeartSteps-V2-microservices) (quiet) | Decision-making microservices behind the HeartSteps V2 micro-randomised trial. | Fitbit | unknown | 0 | 2023-02 |

## mCerebrum

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [mCerebrum](https://github.com/MD2Korg/mCerebrum) (quiet) | MD2K Android platform for high-rate sensing from wearables and phones in field studies. | AutoSense, MotionSense, Microsoft Band | BSD-2-Clause | 7 | 2019-01 |
| [Cerebral Cortex](https://github.com/MD2Korg/CerebralCortex) (quiet) | MD2K cloud backend on Apache Spark for storing and analysing large mobile-sensor datasets. |  | BSD-2-Clause | 4 | 2021-07 |
| [mCerebrum DataKit](https://github.com/MD2Korg/mCerebrum-DataKit) (quiet) | Core mCerebrum component that receives, stores and serves data streams from sensor apps. |  | BSD-2-Clause | 4 | 2020-12 |
| [mCerebrum AutoSense](https://github.com/MD2Korg/mCerebrum-AutoSense) (quiet) | mCerebrum app for the AutoSense chest band (ECG and respiration). | AutoSense | BSD-2-Clause | 3 | 2018-07 |
| [mCerebrum Microsoft Band](https://github.com/MD2Korg/mCerebrum-MicrosoftBand) (quiet) | mCerebrum app streaming Microsoft Band sensors. | Microsoft Band | BSD-2-Clause | 1 | 2018-07 |
| [mCerebrum MotionSense](https://github.com/MD2Korg/mCerebrum-MotionSense) (quiet) | mCerebrum app for the MotionSense wristband (motion and PPG). | MotionSense | BSD-2-Clause | 0 | 2019-06 |

## mindLAMP

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [mindLAMP platform](https://github.com/BIDMCDigitalPsychiatry/LAMP-platform) | Issues and docs hub for mindLAMP, an open digital psychiatry platform with phone and wearable sensing. | accelerometer, activity, gps | unknown | 17 | 2026-12 |
| [mindLAMP dashboard](https://github.com/BIDMCDigitalPsychiatry/LAMP-dashboard) | Clinician and researcher dashboard for mindLAMP. |  | unknown | 13 | 2026-12 |
| [mindLAMP server](https://github.com/BIDMCDigitalPsychiatry/LAMP-server) | Server of the mindLAMP platform. |  | unknown | 10 | 2026-12 |
| [LAMP core iOS](https://github.com/BIDMCDigitalPsychiatry/LAMP-core-ios) | iOS sensing scaffolding for mindLAMP apps, including HealthKit data. | Apple Watch | unknown | 5 | 2026-11 |
| [LAMP Cortex](https://github.com/BIDMCDigitalPsychiatry/LAMP-cortex) | Python pipeline that turns mindLAMP sensor data into features. | accelerometer, activity, gps | BSD-3-Clause | 5 | 2026-12 |
| [LAMP core Android](https://github.com/BIDMCDigitalPsychiatry/LAMP-core-android) | Android sensing scaffolding for mindLAMP apps, including Health Connect data. | Health Connect | unknown | 3 | 2026-12 |

## Personal data

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [activitywatch](https://github.com/ActivityWatch/activitywatch) | Automated open-source time tracker for computers and phones; a quantified-self reference with watcher and importer plugins, not a wearable tool. | activity | MPL-2.0 | 20k | 2026-12 |
| [timelinize](https://github.com/timelinize/timelinize) | Imports data from many accounts and devices into one local timeline you own. |  | AGPL-3.0 | 3.7k | 2026-05 |
| [stethoscope](https://github.com/stethoscope-js/stethoscope) | Tool that gathers health, location and other life data into a visual personal profile via GitHub Actions. | Oura | MIT | 144 | 2026-12 |
| [buho](https://github.com/adurivault/buho) | Browser-only charts of personal data exports from Garmin, Apple Health and other services. | Garmin | unknown | 9 | 2026-12 |
| [apps](https://github.com/memair/apps) | App store for the Memair personal-data service. | activity | MIT | 3 | 2026-10 |
| [life-graph](https://github.com/Evermaple/life-graph) | Syncs Garmin, GitHub and other life data into one graph. | Garmin | MIT | 3 | 2026-03 |

## Sleep diaries

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [sleepdiary dashboard](https://github.com/sleepdiary/dashboard) (quiet) | Web dashboard for viewing a sleep diary built from app exports. | sleep | GPL-2.0 | 7 | 2023-01 |
| [Seebie](https://github.com/thinkbigthings/seebie) | Open sleep diary and sleep-coaching web app. | sleep | Apache-2.0 | 4 | 2026-04 |
| [SleepDataAutomation](https://github.com/DepressionCenter/SleepDataAutomation) | Cleans and harmonises Fitbit sleep data obtained through Fitabase for research. | Fitbit | GPL-3.0 | 4 | 2026-09 |
| [MiNap](https://github.com/DepressionCenter/MiNap) | Code and docs for MiNap, a smartwatch sleep-diary app and its research infrastructure from the University of Michigan. | Apple Watch | GPL-3.0 | 3 | 2026-09 |
| [sleepdiary core](https://github.com/sleepdiary/core) (quiet) | Library and docs for reading and converting sleep diaries between many sleep-app formats. | sleep | MIT | 3 | 2023-09 |
| [recover-sleep-measures](https://github.com/Sage-Bionetworks/recover-sleep-measures) | Code from the RECOVER study that derives daily sleep measures from Fitbit data. | Fitbit | unknown | 0 | 2026-08 |

## EMA tools

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Cozie (Apple)](https://github.com/cozie-app/cozie-apple) | Apple Watch app for quick in-situ surveys alongside watch sensor data. | Apple Watch | LGPL-3.0 | 20 | 2026-12 |
| [Cozie (Fitbit)](https://github.com/cozie-app/cozie) | Fitbit clockface for one-tap micro-surveys in field studies. | Fitbit | LGPL-3.0 | 18 | 2026-06 |
| [UMich DOSE](https://github.com/iansulin/UMich_DOSE) | Configurable watchOS framework for experience sampling and EMA on Apple Watch. | Apple Watch | unknown | 3 | 2026-06 |
| [emaforge](https://github.com/keeganwhitacre/emaforge) | No-code builder for web-based EMA studies with smartphone heart-rate measurement. | heart-rate | MIT | 1 | 2026-11 |

## Commercial study platforms (open pieces)

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [MyDataHelps UI](https://github.com/CareEvolution/MyDataHelpsUI) | Open React component library for views inside MyDataHelps, a commercial study platform that ingests Fitbit, Garmin and Apple Health data. | Fitbit, Garmin, Apple Watch | MIT | 1 | 2026-12 |
| [fitbitfields (MyDataHelps)](https://github.com/UArizonaCB2/fitbitfields) (quiet) | Describes the Fitbit tables and fields a MyDataHelps study receives, from a university research group. | Fitbit | GPL-3.0 | 0 | 2023-10 |
| [MyDataHelpsKit iOS](https://github.com/CareEvolution/MyDataHelpsKit-iOS) | iOS SDK for building apps on the MyDataHelps study platform. | Apple Watch | unknown | 0 | 2026-11 |

## Bangle.js / Espruino

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [EspruinoHub](https://github.com/espruino/EspruinoHub) | Bridge that relays Bluetooth LE advertisements and connections from Espruino devices to MQTT on a Raspberry Pi. | Bangle.js 2, Bangle.js 1, Puck.js | unknown | 247 | 2026-02 |

## FIT files

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [fit2segments](https://framagit.org/Zi1mo5zo/fit2segments) | Self-hosted segment tracking over FIT files from a Garmin device, a small Strava alternative. | Garmin | unknown |  |  |

## Recovery scores

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [leap](https://github.com/h0tman5/leap) | Android app giving WHOOP-style recovery, sleep and strain scores for the Amazfit Helio Strap and Health Connect devices. | Amazfit Helio Strap | unknown | 3 | 2026-11 |

## Route status

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Terra API status](https://status.tryterra.co) | Commercial aggregator's public status page: uptime for its 89 provider integrations and dated notices when a vendor route changes. |  | proprietary |  |  |
