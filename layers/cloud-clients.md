# Cloud and export clients

Code that reads a vendor's cloud, an export file or the phone's health store.

716 projects in 44 groups. Generated from [`data/projects/cloud-clients.jsonl`](../data/projects/cloud-clients.jsonl); to add one, see [CONTRIBUTING](../CONTRIBUTING.md). [Back to the index](../README.md).

[Apple](#apple) · [Garmin](#garmin) · [Google](#google) · [FIT](#fit) · [Oura](#oura) · [Multi-vendor](#multi-vendor) · [WHOOP](#whoop) · [Health stores](#health-stores) · [Strava](#strava) · [Withings](#withings) · [Samsung](#samsung) · [Polar](#polar) · [Scales](#scales) · [Health Connect](#health-connect) · [Huawei](#huawei) · [Zepp](#zepp) · [Suunto](#suunto) · [Xiaomi](#xiaomi) · [Eight Sleep](#eight-sleep) · [Gadgetbridge database](#gadgetbridge-database) · [COROS](#coros) · [Ultrahuman](#ultrahuman) · [Auth keys](#auth-keys) · [Hevy](#hevy) · [Peloton](#peloton) · [Emfit](#emfit) · [Sleep as Android](#sleep-as-android) · [Wahoo](#wahoo) · [Zwift](#zwift) · [Kardia](#kardia) · [Sleep Number](#sleep-number) · [Activity files](#activity-files) · [Apple Health export](#apple-health-export) · [Beddit](#beddit) · [Biostrap](#biostrap) · [Datasets](#datasets) · [Empatica](#empatica) · [intervals.icu](#intervalsicu) · [Live heart rate](#live-heart-rate) · [Omron](#omron) · [Rings](#rings) · [Sleeptracker](#sleeptracker) · [Strong](#strong) · [TrainingPeaks](#trainingpeaks)

## Apple

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [react-native-health](https://github.com/agencyenterprise/react-native-health) | React Native module that reads and writes Apple HealthKit data. | Apple Watch | MIT | 1.2k | 2026-04 |
| [react-native-healthkit](https://github.com/kingstinct/react-native-healthkit) | HealthKit bindings for React Native with TypeScript types. | Apple Watch | MIT | 722 | 2026-12 |
| [apple-health-grafana](https://github.com/k0rventen/apple-health-grafana) | Loads an Apple Health export into InfluxDB and ships Grafana dashboards for it. | Apple Watch, iPhone | unknown | 589 | 2026-05 |
| [rn-apple-healthkit](https://github.com/lucaspbordignon/rn-apple-healthkit) (quiet) | React Native module for Apple HealthKit. | Apple Watch | MIT | 527 | 2023-01 |
| [applehealth](https://github.com/krumjahn/applehealth) | Local Apple Health export analyzer that writes CSV/JSON and charts. | Apple Watch, iPhone | unknown | 475 | 2026-11 |
| [healthkit-to-sqlite](https://github.com/dogsheep/healthkit-to-sqlite) (quiet) | Converts an Apple Health export zip into a SQLite database for Datasette. | Apple Watch, iPhone | Apache-2.0 | 252 | 2023-01 |
| [SleepChartKit](https://github.com/DanielJamesTronca/SleepChartKit) | SwiftUI chart that reproduces Apple's detailed sleep-stage view from HealthKit data. | Apple Watch | MIT | 251 | 2025-10 |
| [health-auto-export-server](https://github.com/HealthyApps/health-auto-export-server) | Self-hosted receiver that stores Health Auto Export posts and charts them in Grafana. | Apple Watch, iPhone, Apple Health | unknown | 214 | 2025-12 |
| [Simple-Apple-Health-XML-to-CSV](https://github.com/jameno/Simple-Apple-Health-XML-to-CSV) | Script that flattens every record in an Apple Health export.xml into one CSV. | Apple Watch, iPhone | unknown | 198 | 2026-08 |
| [hadge](https://github.com/ashtom/hadge) | iOS app that exports Health app workout data to a GitHub repository. | Apple Watch | MIT | 196 | 2026-03 |
| [atlas](https://github.com/atlaslib/atlas) (quiet) | App for exploring Apple Health data with visualisations. | Apple Watch | Apache-2.0 | 119 | 2024-05 |
| [healthkit-on-fhir](https://github.com/microsoft/healthkit-on-fhir) (archived) | Swift library that exported HealthKit data to a FHIR server. | Apple Watch, iPhone | MIT | 118 | 2022-03 |
| [apple-health-ingester](https://github.com/irvinlim/apple-health-ingester) | Go HTTP server that ingests Health Auto Export posts into local files or InfluxDB. | Apple Watch, iPhone, Apple Health | MIT | 116 | 2026-10 |
| [HealthKitHeartRateExporter](https://github.com/BradLarson/HealthKitHeartRateExporter) (quiet) | Sample iOS app exporting heart-rate samples from HealthKit. | Apple Watch | unknown | 116 | 2016-10 |
| [applehealthdata](https://github.com/tdda/applehealthdata) (quiet) | Python that extracts each record type from the Apple Health XML export into CSV files. | Apple Watch, iPhone | MIT | 109 | 2021-12 |
| [apple-health-parser](https://github.com/alxdrcirilo/apple-health-parser) | Python package to parse, analyse and plot Apple Health export data. | Apple Watch, iPhone | MIT | 104 | 2026-11 |
| [healthkit-sample-generator](https://github.com/mseemann/healthkit-sample-generator) (archived) | Exports, imports and generates HealthKit sample data, useful for testing. | iPhone | MIT | 95 | 2020-10 |
| [HealthKitReporter](https://github.com/kvs-coder/HealthKitReporter) | Swift wrapper for reading and writing HealthKit objects. | Apple Watch | MIT | 91 | 2026-10 |
| [Apple-Health-Pro](https://github.com/leecdiang/Apple-Health-Pro) | Extracts Apple Health XML or ZIP exports into organised CSV files. | Apple Watch, iPhone | MIT | 90 | 2026-11 |
| [healthkit-data-generator](https://github.com/aminbenarieb/healthkit-data-generator) | Swift package that generates realistic HealthKit test data. | Apple Watch | MIT | 80 | 2026-09 |
| [apple-health-to-fitbit](https://github.com/simonkrenger/apple-health-to-fitbit) (quiet) | Converts Apple Health XML into Fitbit-style CSV files. | Apple Watch, iPhone | unknown | 74 | 2024-05 |
| [healthsync](https://github.com/BRO3886/healthsync) | Go tool that parses Apple Health exports into a local SQLite database. | Apple Watch, iPhone | MIT | 74 | 2026-10 |
| [GpxExport](https://github.com/pilif/GpxExport) (quiet) | iOS app that exports Apple Workout routes from HealthKit as GPX files. | Apple Watch | MIT | 73 | 2022-04 |
| [apple-health-exporter](https://github.com/mganjoo/apple-health-exporter) (quiet) | Python module that loads an Apple Health dump into a data frame. | Apple Watch, iPhone | MIT | 69 | 2023-11 |
| [healthdata_influx](https://github.com/twstokes/healthdata_influx) (quiet) | Imports an Apple Health export into InfluxDB. | Apple Watch, iPhone | MIT | 68 | 2022-03 |
| [apple-health-analyst](https://github.com/RuochenLyu/apple-health-analyst) | Apple Health export analyzer producing health and multi-sport training reports, with agent skills. | Apple Watch | MIT | 65 | 2026-10 |
| [hkimport](https://github.com/ashtom/hkimport) | Imports HealthKit data into the iOS simulator or a test device. | Apple Watch | MIT | 56 | 2026-05 |
| [Loopr](https://github.com/datPascal/Loopr) | Open iPhone longevity app combining a band, Apple Health, food and protocols. | WHOOP, Apple Watch | MIT | 48 | 2026-12 |
| [ai-health-sync-ios](https://github.com/mneves75/ai-health-sync-ios) | Syncs HealthKit data from iPhone to a Mac over the local network with encryption. | Apple Watch, iPhone | Apache-2.0 | 47 | 2026-11 |
| [apple-health-api](https://github.com/emreloper/apple-health-api) (quiet) | Recipe for a personal Apple Health API using Shortcuts and Firebase. | Apple Watch | unknown | 44 | 2023-01 |
| [health_kit_reporter](https://github.com/kvs-coder/health_kit_reporter) | Flutter wrapper over HealthKitReporter for reading and writing Apple Health. | Apple Watch | MIT | 37 | 2026-10 |
| [HealthKitUsageDemo](https://github.com/apdevzhang/HealthKitUsageDemo) (quiet) | Demo reading and writing several HealthKit data types on iPhone. |  | MIT | 37 | 2018-12 |
| [Friendly-Competitions](https://github.com/EvanCooper9/Friendly-Competitions) | SwiftUI fitness competition app for friend groups, reading activity from HealthKit. | activity | unknown | 36 | 2025-09 |
| [Shortcuts](https://github.com/The-Quantifying-Stack/Shortcuts) (quiet) | Collection of Apple Shortcuts and scripts for exporting self-tracking data. | Oura, Apple Watch | MIT | 35 | 2024-04 |
| [apple-health](https://github.com/fedecalendino/apple-health) (quiet) | Python library that reads Apple Health exports into typed objects. | Apple Watch, iPhone | MIT | 33 | 2024-03 |
| [applehealth2csv](https://github.com/muquit/applehealth2csv) | Cross-platform Go CLI converting Apple Watch health export data to CSV. | Apple Watch | MIT | 31 | 2026-04 |
| [AppleHealthAnalysis](https://github.com/deepankardatta/AppleHealthAnalysis) (quiet) | R package for importing and analysing Apple Health XML exports. | Apple Watch, iPhone | GPL-3.0 | 28 | 2018-08 |
| [healthsync](https://github.com/mannotfood/healthsync) | Home Assistant integration (HACS default) paired with an iOS app that syncs Apple Health stats. | Apple Watch, iPhone | MIT | 27 | 2026-11 |
| [MindfulMinuteDemo](https://github.com/bnchrch/MindfulMinuteDemo) (quiet) | Demo reading and writing mindful minutes to HealthKit. |  | unknown | 26 | 2018-08 |
| [healthpulse](https://github.com/MaximeHeckel/healthpulse) (quiet) | iOS app that pushes HealthKit data to a chosen endpoint. |  | unknown | 24 | 2017-02 |
| [HealthLens](https://github.com/wkaisertexas/HealthLens) | Open iOS app that exports Apple Health data to CSV from the phone. | Apple Watch, iPhone | unknown | 23 | 2026-08 |
| [applehealth](https://github.com/AlekSi/applehealth) (quiet) | Go module for reading Apple Health export data. | Apple Watch, iPhone | MIT | 22 | 2023-04 |
| [heal-healthkit-generator](https://github.com/getheal/heal-healthkit-generator) (quiet) | Generates HealthKit sample data for the iOS simulator. |  | MIT | 22 | 2020-08 |
| [Health-Data-Analysis](https://github.com/ivailop7/Health-Data-Analysis) (quiet) | Jupyter notebooks analysing personal health data, including CSV activity exports. | activity | unknown | 22 | 2019-01 |
| [XCTHealthKit](https://github.com/StanfordBDHG/XCTHealthKit) | XCTest framework for testing HealthKit sample creation. | Apple Watch | MIT | 21 | 2026-11 |
| [apple-health-dashboard](https://github.com/nixfred/apple-health-dashboard) | Self-hosted dashboard fed by Health Auto Export with recovery and training charts. | Apple Watch, iPhone | unknown | 20 | 2026-09 |
| [healthlog-iOS](https://github.com/MBombeck/healthlog-iOS) | iPhone and Apple Watch companion for a self-hosted health tracker, with FHIR export. | Apple Watch | unknown | 20 | 2026-12 |
| [healthysync](https://github.com/megabyte0x/healthysync) | iOS app that syncs Apple Health to your own API or self-hosted backend. | Apple Watch, iPhone | Apache-2.0 | 20 | 2026-12 |
| [HEART_by_Metadata_Forensics](https://github.com/MetadataForensics/HEART_by_Metadata_Forensics) | Forensic parser for the Health and Fitness databases inside an iPhone file-system extraction. | Apple Watch, iPhone | unknown | 19 | 2026-09 |
| [watchlib](https://github.com/marcjulianschwarz/watchlib) | Python module that loads, analyses and plots Apple Watch health data exports. | Apple Watch | MIT | 19 | 2025-04 |
| [HealthKitExtensions](https://github.com/christophhagen/HealthKitExtensions) | Swift types and helpers that make Apple HealthKit easier to use. |  | MIT | 18 | 2025-03 |
| [medplum-healthkit](https://github.com/rkirkendall/medplum-healthkit) (quiet) | Reference implementation sending iOS HealthKit data to a Medplum FHIR server. |  | unknown | 18 | 2022-11 |
| [Fit-Vein](https://github.com/ljaniszewski00/Fit-Vein) (quiet) | iOS fitness app with a social activity feed built on HealthKit data. | activity | CC0-1.0 | 17 | 2022-06 |
| [junction2018](https://github.com/kvld/junction2018) (quiet) | iOS app building a personalised diet plan from HealthKit data and a diet API. |  | unknown | 17 | 2018-11 |
| [HealthkitImportInfluxDB](https://github.com/Evs91/HealthkitImportInfluxDB) (quiet) | Processes a HealthKit export.xml into InfluxDB. | Apple Watch, iPhone | Unlicense | 16 | 2018-03 |
| [NC2-iWalker](https://github.com/kevicebryan/NC2-iWalker) (quiet) | Step-count tracker with gamification for a daily step goal, reading steps from HealthKit. | steps | unknown | 16 | 2023-06 |
| [weight-tracker](https://github.com/Jackson-S/weight-tracker) (quiet) | iOS and watchOS app for entering body weight and saving it to HealthKit. | weight | MIT | 14 | 2019-06 |
| [apple_health](https://github.com/artxgj/apple_health) (quiet) | Converts Apple Health XML exports to CSV, with notebooks on Apple Watch and iPhone data. | Apple Watch | unknown | 13 | 2020-11 |
| [health-parse](https://github.com/jonfuller/health-parse) (quiet) | C# parser for Apple Health data exports. | Apple Watch, iPhone | unknown | 13 | 2022-12 |
| [healthbridge](https://github.com/runesleo/healthbridge) | iOS app plus Mac receiver that copies Apple Health data to your own Mac each day, encrypted, without a cloud. | Apple Watch, iPhone | MIT | 13 | 2026-12 |
| [HealthDB](https://github.com/christophhagen/HealthDB) | Notes and code for reading the iOS Health SQLite database. | Apple Watch | unknown | 13 | 2025-01 |
| [healthkit-to-sqlite](https://github.com/jshrake/healthkit-to-sqlite) (quiet) | Rust command-line tool that converts an Apple Health export into SQLite. | Apple Watch, iPhone | Apache-2.0 | 13 | 2023-01 |
| [HealthPit](https://github.com/doctorspreter/HealthPit) | iOS app syncing Apple Health with Home Assistant and other targets. | Apple Watch, iPhone, Garmin | Apache-2.0 | 13 | 2026-10 |
| [karla-health](https://github.com/soma-intelligence/karla-health) | Open health app for Apple devices that reads Apple Health, including Oura and WHOOP data. | Oura, WHOOP, Apple Watch | AGPL-3.0 | 13 | 2026-11 |
| [LifePal](https://github.com/shengyuan-lu/LifePal) (quiet) | Machine-learning health companion iOS app that reads HealthKit data. |  | unknown | 13 | 2023-11 |
| [Project SF](https://github.com/Activity-App/App) (quiet) | Challenge app for competing with friends using Apple HealthKit activity data. | activity | MIT | 13 | 2021-07 |
| [HealthKit-Mindfulness](https://github.com/kodekarim/HealthKit-Mindfulness) (quiet) | Demo that writes mindfulness entries into the iOS Health app. |  | unknown | 12 | 2017-02 |
| [iSteps](https://github.com/bd986650/iSteps) (quiet) | SwiftUI fitness app showing step counts read from HealthKit. | steps | unknown | 12 | 2023-07 |
| [NightShift](https://github.com/AndreasInk/NightShift) | SwiftUI app and FastAPI backend that uses HealthKit sleep data to support caregivers' sleep. | sleep | unknown | 12 | 2026-11 |
| [pulso](https://github.com/lenilsonjr/pulso) | Syncs HealthKit data to a server you own. | Apple Watch, iPhone | MIT | 12 | 2026-11 |
| [Stair-climbing challenge app](https://github.com/StairMasterClimber/mobile) | SwiftUI app where friends compete on flights climbed, read from HealthKit. | activity | MIT | 12 | 2024-12 |
| [apple-health-extractor](https://github.com/martinkelly23/apple-health-extractor) (quiet) | Python library for parsing and extracting records from Apple Health XML exports. | Apple Watch, iPhone | MIT | 11 | 2024-10 |
| [Harlo](https://github.com/JosephOIbrahim/Harlo) | Coaching app reading Apple Watch sleep and HRV to estimate burnout risk. | Apple Watch | Apache-2.0 | 11 | 2026-06 |
| [HealthKitCombine](https://github.com/CombineHarvesters/HealthKitCombine) (quiet) | Combine extensions for HealthKit. |  | BSD-3-Clause | 11 | 2019-10 |
| [HKWorkoutActivityType-Name](https://github.com/dkasaj/HKWorkoutActivityType-Name) (quiet) | Readable names for HealthKit workout activity types, including iOS 16 cases. |  | MIT | 11 | 2022-08 |
| [life-dashboard-companion-app-ios](https://github.com/owen282000/life-dashboard-companion-app-ios) | iOS app sending Apple Health data to Home Assistant, MQTT or a webhook. | Apple Watch, iPhone | MIT | 11 | 2026-12 |
| [apple-health-card](https://github.com/riccardoq76/apple-health-card) | Home Assistant Lovelace card styled after Apple Health. | Apple Watch | MIT | 10 | 2026-10 |
| [Swift-FHIR-Iris](https://github.com/grongierisc/Swift-FHIR-Iris) (quiet) | Exports HealthKit data to InterSystems IRIS or any FHIR repository. |  | MIT | 10 | 2023-08 |
| [yoga](https://github.com/AnandChowdhary/yoga) (quiet) | iOS app that forwards HealthKit data to a webhook endpoint. |  | unknown | 10 | 2024-04 |
| [Healthy](https://github.com/cedricbahirwe/Healthy) (quiet) | SwiftUI exploration of the HealthKit framework. |  | MIT | 9 | 2022-12 |
| [HKCombine](https://github.com/javierdemartin/HKCombine) (quiet) | Combine-based wrapper for common HealthKit operations. |  | unknown | 9 | 2021-06 |
| [iHealth](https://github.com/rcasanovan/iHealth) (quiet) | Simple iOS app that integrates HealthKit to show the user's health information. |  | Apache-2.0 | 9 | 2019-02 |
| [WorkoutTransferer](https://github.com/andre0707/WorkoutTransferer) (quiet) | SwiftUI app that reads workouts from HealthKit, exports them to a file and imports them on another device. | activity | MIT | 9 | 2024-09 |
| [apple-health-export](https://github.com/brtkwr/apple-health-export) | Converts Apple Watch workouts into Garmin FIT files with full-resolution heart rate and running dynamics. | Apple Watch | unknown | 7 | 2026-05 |
| [apple-health-export](https://github.com/meganmakela/apple-health-export) (quiet) | Exports Apple Health data through iOS Shortcuts to a serverless endpoint. | Apple Health | unknown | 7 | 2020-12 |
| [health-dashboard-export](https://github.com/baccula/health-dashboard-export) | iOS app that exports HealthKit data to JSON on a schedule, with Shortcuts actions. | Apple Watch, iPhone | unknown | 7 | 2026-03 |
| [healthlog](https://github.com/anym001/healthlog) | Self-hosted Apple Health analysis with Grafana, no cloud. | Apple Watch | AGPL-3.0 | 7 | 2026-12 |
| [RxHealthKit](https://github.com/DaylightLtd/RxHealthKit) (quiet) | RxSwift extensions for Apple HealthKit. |  | MIT | 7 | 2022-04 |
| [sleeprings](https://github.com/MulletBoy/sleeprings) | Apple-style sleep score card and integration for Home Assistant. | Apple Watch | MIT | 7 | 2026-12 |
| [apple-health-parser](https://github.com/cvyl/apple-health-parser) | TypeScript XML parser and viewer for Apple Health exports. | Apple Watch, iPhone | MIT | 6 | 2025-11 |
| [Apple2Dreem](https://github.com/ThisMakesSenseToMe/Apple2Dreem) | Converts Apple Watch sleep from a Health export into a format the OSCAR sleep-apnea software imports. | Apple Watch | MIT | 6 | 2026-08 |
| [applehealth](https://github.com/jtb21091/applehealth) | Apple Health data import and analysis scripts. | Apple Watch | MIT | 6 | 2026-10 |
| [health-stats](https://github.com/dangoldin/health-stats) (quiet) | Scripts that load exported Apple Health data into MySQL. | Apple Watch, iPhone | MIT | 6 | 2022-06 |
| [HealthFlux](https://github.com/FelixKohlhas/HealthFlux) (quiet) | Script importing Apple Health data into InfluxDB. | Apple Watch | unknown | 6 | 2023-06 |
| [ahcd](https://github.com/freddiefujiwara/ahcd) | Converts Apple Health clinical and health XML to CSV. | Apple Watch, iPhone | MIT | 5 | 2026-11 |
| [BayMax](https://github.com/josephzhang23/BayMax) (quiet) | iOS app estimating daily weight change from HealthKit active, resting and dietary energy. | energy | unknown | 5 | 2017-03 |
| [CreateWorkoutSampleData](https://github.com/andre0707/CreateWorkoutSampleData) (quiet) | Helper app that writes sample workouts into HealthKit on the iPhone simulator. |  | MIT | 5 | 2022-02 |
| [health](https://github.com/and3rn3t/health) | Apple Health insights app with fall-risk detection and caregiver dashboards. | Apple Watch | MIT | 5 | 2026-12 |
| [HealthKitDashboard](https://github.com/biswa932/HealthKitDashboard) | SwiftUI app that charts iPhone fitness data read from HealthKit. | activity | unknown | 5 | 2025-01 |
| [HRLApp](https://github.com/HeartRateLearning/HRLApp) (quiet) | Deprecated iOS app applying machine learning to HealthKit heart-rate data to track workouts. | heart-rate | MIT | 5 | 2017-03 |
| [apple-health-cloudflare](https://github.com/subzet/apple-health-cloudflare) | iOS Shortcut that syncs Apple Health to Cloudflare Workers as a free Health Auto Export alternative. | Apple Watch | MIT | 4 | 2026-10 |
| [health2R](https://github.com/marianamarianamariana/health2R) (quiet) | R package to import, visualise and analyse Apple Health and Watch data. | Apple Watch | GPL-3.0 | 4 | 2023-11 |
| [healthkit-relay](https://github.com/leblancfg/healthkit-relay) | Self-hosted Apple Health export that syncs iPhone and Watch heart rate, HRV and sleep to your server. | Apple Watch, iPhone | MIT | 4 | 2026-12 |
| [HealthKitGrafana](https://github.com/trumpetsherald/HealthKitGrafana) (quiet) | Parses export.xml into PostgreSQL for Grafana dashboards. | Apple Watch, iPhone | unknown | 4 | 2022-04 |
| [ownsoma](https://github.com/tsella/ownsoma) | Self-hosted HealthKit sync and on-device iOS dashboard for 57 biometric metrics. | Apple Watch | MIT | 4 | 2026-12 |
| [@bibixx/workoutkit](https://github.com/bibixx/workoutkit) | TypeScript SDK for reading and writing Apple's WorkoutKit .workout files used by Apple Watch. | Apple Watch | MIT | 3 | 2026-04 |
| [AnxietyWatch](https://github.com/chenders/AnxietyWatch) | iOS and watchOS app correlating journals with HealthKit physiology and CPAP data. | Apple Watch | MIT | 3 | 2026-12 |
| [apple-health-integration](https://github.com/briankfung/apple-health-integration) | Swift HealthKit app and Python analysis toward HL7 FHIR mapping. | Apple Watch | unknown | 3 | 2026-10 |
| [apple-health-reader](https://github.com/jamiedumbill/apple-health-reader) | Java tool that extracts records from an Apple Health export XML. | Apple Watch, iPhone | MIT | 3 | 2026-11 |
| [apple-watch](https://github.com/tangka/apple-watch) | Parses Apple Watch exports into an HTML report with benchmarks. | Apple Watch | MIT | 3 | 2026-06 |
| [hae-vault](https://github.com/mrkhachaturov/hae-vault) | CLI and HTTP server that stores Apple Health data posted by Health Auto Export. | Apple Watch, iPhone | unknown | 0 | 2026-02 |
| [apple-health-parser](https://www.npmjs.com/package/apple-health-parser) | Streaming, constant-memory TypeScript parser for Apple Health export.xml that runs in Bun, Node and browsers. | Apple Watch, iPhone | MIT |  |  |
| [OH Data Port for Apple Health](https://www.openhumans.org/activity/oh-data-port-for-apple-health) | iPhone app that exports Apple Health heart rate and resting heart rate data to Open Humans. | heart-rate | unknown |  |  |
| [Open Humans HealthKit Integration](https://www.openhumans.org/activity/open-humans-healthkit-integration) | Third-party iOS app that uploads selected HealthKit data as JSON to Open Humans. |  | unknown |  |  |

## Garmin

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [garmin-grafana](https://github.com/arpanghosh8453/garmin-grafana) | Docker service that pulls Garmin health data into InfluxDB with Grafana dashboards, including intraday heart rate and HRV. | Garmin watches, Garmin | BSD-3-Clause | 3.6k | 2026-12 |
| [GarminDB](https://github.com/tcgoetz/GarminDB) | Downloads Garmin Connect data or copies FIT files off a watch over USB and parses them into SQLite databases. | Garmin watches, Garmin, Fitbit | GPL-2.0 | 3.4k | 2026-12 |
| [python-garminconnect](https://github.com/cyberjunky/python-garminconnect) | Python wrapper for the unofficial Garmin Connect web API covering activities, daily health, sleep, HRV, body composition and more. | Garmin watches, Garmin Index scale, Garmin | MIT | 3.3k | 2026-12 |
| [garth](https://github.com/matin/garth) | Python Garmin SSO auth and Connect client that many tools relied on; now deprecated. | Garmin watches, Garmin | MIT | 821 | 2026-06 |
| [home-assistant-garmin_connect](https://github.com/cyberjunky/home-assistant-garmin_connect) | Home Assistant integration (HACS default) exposing Garmin Connect health and activity sensors. | Garmin watches, Garmin | MIT | 597 | 2026-12 |
| [garminexport](https://github.com/petergardfjall/garminexport) | Incremental Garmin Connect activity backup tool; the author stopped maintaining it after fighting Garmin's bot protection. | Garmin watches, Garmin | Apache-2.0 | 561 | 2026-05 |
| [garmin-connect-export](https://github.com/pe-st/garmin-connect-export) | Downloads a copy of your Garmin Connect activities with stats and GPX/FIT/TCX files. | Garmin watches, Garmin | MIT | 498 | 2026-04 |
| [garmin-connect](https://github.com/Pythe1337N/garmin-connect) (quiet) | JavaScript client for reading and writing Garmin Connect data. | Garmin watches | MIT | 197 | 2024-11 |
| [quick-plan](https://github.com/mgifos/quick-plan) | Defines and schedules Garmin workouts. | Garmin | Apache-2.0 | 157 | 2026-03 |
| [garmin-connect](https://github.com/abrander/garmin-connect) (archived) | Go client for the reverse-engineered Garmin Connect API. | Garmin watches, Garmin | MIT | 153 | 2025-10 |
| [garmin-health-data](https://github.com/diegoscarabelli/garmin-health-data) | CLI that downloads Garmin Connect data as local files and loads them into a database. | Garmin watches, Garmin | Apache-2.0 | 137 | 2026-12 |
| [connect-personal-api-python](https://github.com/garmin/connect-personal-api-python) | Garmin's own Python client and CLI for the Garmin Connect Personal API. | Garmin watches, Garmin | Apache-2.0 | 136 | 2026-11 |
| [garmin-workouts](https://github.com/mkuthan/garmin-workouts) | Command-line tool for managing Garmin workouts. | Garmin | Apache-2.0 | 128 | 2026-11 |
| [Fit-File-Faker](https://github.com/jat255/Fit-File-Faker) | Edits and uploads FIT files from virtual cycling apps to Garmin Connect. | Garmin | unknown | 101 | 2026-11 |
| [php-garmin-connect](https://github.com/10REM/php-garmin-connect) | PHP adapter for the Garmin Connect web API. | Garmin watches | MIT | 86 | 2026-04 |
| [garmin](https://github.com/magsol/garmin) (quiet) | Python scripts that analyze a user's exported Garmin data. | Garmin | MIT | 77 | 2018-04 |
| [FitFileViewer](https://github.com/Nick2bad4u/FitFileViewer) | Cross-platform app for viewing and analysing FIT files. | Garmin | MIT | 71 | 2026-12 |
| [garmy](https://github.com/bes-dev/garmy) | Python library for the Garmin Connect API. | Garmin | Apache-2.0 | 66 | 2025-07 |
| [garmin-csv-plan](https://github.com/Raistlfiren/garmin-csv-plan) | Uploads CSV training plans as scheduled workouts to Garmin Connect. | Garmin | unknown | 60 | 2025-12 |
| [garmin-cli](https://github.com/vicentereig/garmin-cli) | Rust command-line client for Garmin Connect. | Garmin watches | MIT | 58 | 2026-11 |
| [swim-data-analyser](https://github.com/PeterK-end/swim-data-analyser) | Tool that analyses swim data from Garmin FIT files. | Garmin | GPL-3.0 | 58 | 2026-11 |
| [dotnet.garmin.connect](https://github.com/sealbro/dotnet.garmin.connect) | Unofficial .NET client for Garmin Connect. | Garmin watches, Garmin | MIT | 46 | 2026-09 |
| [bodycomposition](https://github.com/davidkroell/bodycomposition) (quiet) | Go tool managing body measurements and composition stored in Garmin FIT files. | Garmin | Apache-2.0 | 41 | 2023-12 |
| [garmin-api](https://github.com/santoshyadavdev/garmin-api) | FastAPI service that fetches a user's data from Garmin Connect. | Garmin | MIT | 35 | 2025-01 |
| [Garmin Connect workout creator](https://github.com/sydspost/Garmin-Connect-Workout-and-Schedule-creator) (quiet) | Writes Garmin Connect workouts from a short turbo language and schedules them to the account. | Garmin | GPL-3.0 | 33 | 2023-06 |
| [gimporter](https://github.com/gimportexportdevs/gimporter) | Garmin Connect app that imports GPX and FIT activity files into the account. | Garmin | Apache-2.0 | 32 | 2026-11 |
| [Garmin_Local_Archive](https://github.com/Wewoc/Garmin_Local_Archive) | Local archive combining Garmin Connect API pulls with the GDPR data export for offline analysis. | Garmin watches, Garmin | GPL-3.0 | 29 | 2026-12 |
| [garpy](https://github.com/felipeam86/garpy) (quiet) | Python tool for downloading your Garmin activities and data. | Garmin watches | Apache-2.0 | 28 | 2023-04 |
| [share-your-garmin-workout](https://github.com/fulippo/share-your-garmin-workout) | Chrome extension that shares a Garmin Connect workout with friends. | Garmin | MIT | 27 | 2026-05 |
| [jg-garmin-to-sheets](https://github.com/jagbanana/jg-garmin-to-sheets) | Exports Garmin data to Google Sheets and CSV. | Garmin watches | MIT | 25 | 2026-03 |
| [nimrag](https://github.com/arathunku/nimrag) | Elixir client for the Garmin Connect API, fetching activities and steps. | Garmin | MIT | 23 | 2026-12 |
| [garmin-influxdb](https://github.com/stratus-ss/garmin-influxdb) | Script that downloads Garmin Connect data into InfluxDB. | Garmin watches, Garmin | LGPL-2.1 | 22 | 2026-11 |
| [Golden-Cheetah-Garmin-Connect](https://github.com/johannesh83/Golden-Cheetah-Garmin-Connect) (quiet) | Downloads, archives and backs up Garmin Connect activities into Golden Cheetah. | Garmin | MIT | 21 | 2021-02 |
| [garmin-connect-influxdb](https://github.com/maust/garmin-connect-influxdb) (quiet) | Loads a Garmin GDPR data export into InfluxDB. | Garmin watches | unknown | 20 | 2019-03 |
| [pygce](https://github.com/sirfoga/pygce) (quiet) | Exports Garmin Connect data to a local database for analysis. | Garmin | MIT | 20 | 2021-04 |
| [garmdown](https://github.com/garmin-data/garmdown) (quiet) | Downloads Garmin Connect data to Google Drive and Google Sheets. | Garmin | MIT | 18 | 2023-07 |
| [garmin_exporter](https://github.com/barnes-c/garmin_exporter) | Prometheus exporter for Garmin Connect metrics. | Garmin watches, Garmin | Apache-2.0 | 17 | 2026-12 |
| [GarminServerLess](https://github.com/abadiet/GarminServerLess) (quiet) | Python library for using Garmin devices locally, without a server, for privacy. | Garmin | MIT | 17 | 2024-11 |
| [garmin-connect-cli](https://github.com/eddmann/garmin-connect-cli) | Command-line Garmin Connect client with JSON output for scripts and agents. | Garmin | MIT | 16 | 2026-05 |
| [garmin-data-bridge](https://github.com/Flo976/garmin-data-bridge) | Syncs Garmin Connect health data by driving the web app in a browser and capturing its own calls. | Garmin watches | MIT | 16 | 2026-12 |
| [pirate-garmin](https://github.com/jeffton/pirate-garmin) | Thin Python CLI for Garmin Connect written for Garmin's newer sign-in flow. | Garmin watches | MIT | 16 | 2026-12 |
| [Rust-Garmin](https://github.com/poster515/Rust-Garmin) (quiet) | Rust library for downloading Garmin Connect data. | Garmin watches | GPL-3.0 | 16 | 2024-12 |
| [garmin-connect-client](https://github.com/marazt/garmin-connect-client) (quiet) | C# library for Garmin Connect. | Garmin watches | MIT | 15 | 2022-12 |
| [ride-recap](https://github.com/ianmacomber/ride-recap) | Ranks GoPro footage against Garmin FIT ride data with an LLM to cut a 60-second highlight reel. | Garmin | unknown | 15 | 2026-11 |
| [wahoo-garmin-fit-bridge](https://github.com/ntrance/wahoo-garmin-fit-bridge) | Self-hosted bridge syncing Wahoo and iGPSPORT FIT activities to Garmin Connect. | Garmin, Wahoo | MIT | 15 | 2026-11 |
| [body-battery-to-slack-status](https://github.com/hitode909/body-battery-to-slack-status) | Logs into Garmin Connect with a headless browser and sets the Slack status to the current Body Battery value. | Garmin | unknown | 14 | 2026-12 |
| [connectstats_server](https://github.com/roznet/connectstats_server) | Server that receives Garmin Health API pushes for the ConnectStats app. | Garmin watches, Garmin | Apache-2.0 | 14 | 2026-12 |
| [garmin-connect-api](https://github.com/mroest/garmin-connect-api) (quiet) | Fetches activity and wellness data from Garmin Connect on an AWS serverless stack. | Garmin | unknown | 13 | 2022-12 |
| [python-garminconnect-aio](https://github.com/cyberjunky/python-garminconnect-aio) | Asynchronous Python wrapper for Garmin Connect. | Garmin watches | MIT | 13 | 2026-12 |
| [garmin-api-handler](https://github.com/fabulator/garmin-api-handler) (archived) | Unofficial handler for Garmin Connect's API, for reading a person's Garmin activity and health data. | Garmin | Apache-2.0 | 12 | 2026-09 |
| [garmin-running-data-normalizer](https://github.com/tsubotti63/garmin-running-data-normalizer) | Turns a Garmin account data export into running, FIT, sleep and HRV datasets, with QA and provenance. | Garmin | Apache-2.0 | 11 | 2026-12 |
| [dreeve-garmin-connector](https://github.com/dreeveapp/dreeve-garmin-connector) | Pulls activity files from Garmin Connect into a watch folder for the Dreeve app. | Garmin | GPL-3.0 | 10 | 2026-12 |
| [Garmin-Client](https://github.com/jakubtrzcinski/Garmin-Client) (quiet) | JVM library that fetches activities from Garmin Connect. | Garmin watches | MIT | 10 | 2021-01 |
| [TelemetryExporter](https://github.com/M-Yankov/TelemetryExporter) | Exports telemetry overlay frames from a Garmin activity as PNG images for video editing. | Garmin | MIT | 10 | 2026-12 |
| [go-garminconnect](https://github.com/barnes-c/go-garminconnect) | Go wrapper for Garmin Connect metrics and activities. | Garmin watches | Apache-2.0 | 9 | 2026-12 |
| [garminconnect-js](https://github.com/DynamicsNinja/garminconnect-js) | Unofficial TypeScript client for Garmin Connect for Node. | Garmin watches, Garmin | MIT | 8 | 2026-11 |
| [runtastic-gpx-converter](https://github.com/GiacomoGarbin/runtastic-gpx-converter) (quiet) | Converts Runtastic (Adidas Running) account exports to GPX files for Garmin Connect. | Runtastic | unknown | 8 | 2024-07 |
| [garmin-connect-sdk](https://github.com/marcel-tuinstra/garmin-connect-sdk) | Unofficial TypeScript SDK for reading your own Garmin Connect data. | Garmin watches | unknown | 7 | 2026-12 |
| [GarminCSVr](https://github.com/quantixed/GarminCSVr) | R code that processes Garmin Connect CSV exports. | Garmin | GPL-3.0 | 7 | 2026-09 |
| [garth-ng](https://github.com/cyberfossa/garth-ng) | Maintained fork of the deprecated garth library that restores Garmin Connect sign-in and keeps the same import name. | Garmin | MIT, credentialed | 7 | 2026-09 |
| [Garmin PT workout generator](https://github.com/tylergpeterson-endurance/garmin-pt-workout-generator) | Chrome extension that generates Garmin FIT workout files for physical-therapy exercises. | Garmin | MIT | 6 | 2026-09 |
| [garmin-analysis](https://github.com/unboagable/garmin-analysis) | Pipeline that turns GarminDB exports into SQLite health metrics, with anomaly detection and plots. | Garmin | MIT | 6 | 2026-07 |
| [garmin-runner](https://github.com/Lallassu/garmin-runner) | Overlays stats from Garmin watch data onto running videos. | Garmin | AGPL-3.0 | 6 | 2026-12 |
| [rw_tcx](https://github.com/BirdyF/rw_tcx) (quiet) | Dart package reading and writing TCX activity files. | Garmin, Strava | unknown | 6 | 2024-03 |
| [connect-personal-api-ts](https://github.com/Likenttt/connect-personal-api-ts) | TypeScript client for the official Garmin Connect Personal API. | Garmin watches | Apache-2.0 | 5 | 2026-10 |
| [CoreTCX](https://github.com/vincentneo/CoreTCX) (quiet) | Swift library creating and reading TCX files. | Garmin | MIT | 5 | 2022-04 |
| [garmin-backup](https://github.com/osso73/garmin-backup) | Script that backs up a user's Garmin activities to local disk. | Garmin | unknown | 5 | 2026-05 |
| [Garmin-Connect-Auto-Uploader](https://github.com/Inc21/Garmin-Connect-Auto-Uploader) | Background uploader that sends Wahoo, MyWhoosh and TrainerDay workouts to Garmin Connect. | Garmin, Wahoo, TrainerDay | unknown | 5 | 2026-05 |
| [garmin-connect-to-json](https://github.com/Uninen/garmin-connect-to-json) | Saves a Garmin Connect account's data to a JSON file. | Garmin | MIT | 5 | 2026-12 |
| [garmin-local-sync](https://github.com/ebelo/garmin-local-sync) | Syncs the Garmin Personal API into a local GeoPackage, keeping activity geometry intact. | Garmin watches | MIT | 5 | 2026-10 |
| [Weight2Fit](https://github.com/SukkaW/Weight2Fit) | Web app that converts weight and body-composition readings into a FIT file for Garmin Connect upload. | Garmin | Apache-2.0 | 5 | 2026-09 |
| [Garmin-Activities-Tool](https://github.com/drkostas/Garmin-Activities-Tool) | Python tool that corrects wrong distances and adds geolocation to Garmin TCX activities. | Garmin | unknown | 4 | 2026-10 |
| [garmin-connect-workout-cli](https://github.com/jiahongc/garmin-connect-workout-cli) | Go CLI that creates running workouts in Garmin Connect from plain-language descriptions. | Garmin | Apache-2.0 | 4 | 2026-10 |
| [garmin-daily](https://github.com/andgineer/garmin-daily) | Copies daily data from Garmin Connect into Google Sheets. | Garmin | MIT | 4 | 2026-04 |
| [fit2garmin](https://github.com/Jacopo1891/fit2garmin) | Python script that automatically uploads .fit activity files to Garmin Connect. | Garmin | unknown | 3 | 2026-11 |
| [garmin-activities-map](https://github.com/MareenCZE/garmin-activities-map) | Plots a user's Garmin activities on a map from Garmin Connect data. | Garmin | MIT | 3 | 2026-10 |
| [garmin-connect-client](https://github.com/orpjones/garmin-connect-client) | TypeScript library for reading data from Garmin Connect. | Garmin | MIT | 3 | 2026-12 |
| [garmin-run-gsheets-sync](https://github.com/daviderubio/garmin-run-gsheets-sync) | Daily job that copies a Garmin Connect running log into Google Sheets. | Garmin | unknown | 3 | 2026-06 |
| [gc2everywhere](https://github.com/azaitsev/gc2everywhere) | Syncs Garmin Connect workouts to Intervals.icu and EffortSignal, with optional archiving. | Garmin | MIT | 3 | 2026-10 |
| [jiajiechi-app](https://github.com/wueleven/jiajiechi-app) | Android app syncing sports activities between Garmin China, Garmin global and COROS, with no server. | Garmin, COROS | GPL-3.0 | 3 | 2026-12 |
| [Obsidian-Garmin-Connect](https://github.com/tareqayz/Obsidian-Garmin-Connect) | Obsidian plugin that syncs Garmin health and activity data into a vault. | Garmin | MIT | 3 | 2026-11 |
| [ha-garmin-personal](https://github.com/cameronengineer/ha-garmin-personal) | Home Assistant integration (HACS default) using the Garmin Connect Personal API. | Garmin watches | MIT | 2 | 2026-11 |
| [ioBroker.garmin](https://github.com/TA2k/ioBroker.garmin) | ioBroker adapter for Garmin Connect data. | Garmin watches | MIT | 2 | 2026-02 |
| [@dofek/garmin-connect](https://github.com/Asherlc/dofek) | Unofficial Garmin Connect API client that signs in through Garmin's internal single sign-on and OAuth flow. | Garmin | MIT | 1 | 2026-12 |
| [garmin-cli](https://github.com/riogod/garmin-cli) | Command-line tool for reading health and activity data from Garmin Connect. | Garmin | MIT | 1 | 2026-02 |
| [garmin-connect-2fa](https://github.com/la-joj/garmin-connect-2fa) | Fork of the garmin-connect client that adds two-factor sign-in for reading a person's Garmin Connect data. | Garmin | MIT | 1 | 2026-06 |
| [garmin-ts-client](https://github.com/sctg-development/garmin-ts-client) | Read-only, dependency-free TypeScript client for Garmin Connect recovery records and activities. | Garmin watches | MIT | 1 | 2026-11 |
| [garmin_connect](https://github.com/DRBragg/garmin_connect) | Ruby client for Garmin Connect health, activity and device data. | Garmin watches | MIT | 1 | 2026-02 |
| [garmin-connect-personal-api](https://github.com/mic-sob/garmin-connect-personal-api) | TypeScript client package for the Garmin Connect Personal API. | Garmin watches | Apache-2.0 | 0 | 2026-11 |
| [garmin-connect-rs](https://github.com/nunenuh/garmin-connect-rs) | Unofficial Rust Garmin Connect client ported from the JavaScript library. | Garmin watches | unknown | 0 | 2026-12 |
| [garmin-rs](https://github.com/cameronpickham/garmin-rs) | Rust SDK for the Garmin Connect Personal API. | Garmin watches | Apache-2.0 | 0 | 2026-10 |
| [garmin-babel](https://codeberg.org/michael-simons/garmin-babel) | Tools for querying and converting the data archive Garmin's account export gives you. | Garmin | unknown |  |  |
| [garmin-cli](https://crates.io/crates/garmin-cli) | Command-line client for the Garmin Connect API covering activities and health metrics. | Garmin | MIT |  |  |
| [garmin-data-analysis](https://gitlab.com/castnutt/garmin-data-analysis) | Retrieves wellness data from Garmin and plots it. | Garmin | unknown |  |  |
| [garmin-rs](https://crates.io/crates/garmin-rs) | Async Rust client for the Garmin Connect personal API covering activities, sleep, HRV, stress and weight. | Garmin | MIT OR Apache-2.0 |  |  |
| [livetrack-export](https://gitlab.com/dsantini/livetrack-export) | Unofficial exporter for Garmin LiveTrack sessions. | Garmin | unknown |  |  |

## Google

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [fitbit-grafana](https://github.com/arpanghosh8453/fitbit-grafana) | Fetches Fitbit API data, including intraday heart rate, into InfluxDB for Grafana. | Fitbit Charge 6, Fitbit Sense 2, Pixel Watch, Fitbit | BSD-4-Clause | 932 | 2026-11 |
| [python-fitbit](https://github.com/orcasgit/python-fitbit) (quiet) | Python client for the Fitbit Web API. | Fitbit Charge 6, Fitbit Sense 2 | unknown | 632 | 2024-07 |
| [fitbit-googlefit](https://github.com/pkpio/fitbit-googlefit) (quiet) | Copies Fitbit data into Google Fit. | Fitbit Charge, Fitbit | GPL-3.0 | 516 | 2023-05 |
| [react-native-google-fit](https://github.com/StasDoskalenko/react-native-google-fit) (archived) | React Native bridge for reading fitness data from Google Fit on Android. |  | MIT | 373 | 2026-11 |
| [google-health-cli](https://github.com/Google-Health-API/google-health-cli) | Command-line tool for the Google Health API. | Fitbit Charge 6, Pixel Watch, Fitbit Air, Fitbit | Apache-2.0 | 285 | 2026-07 |
| [Fitbit.NET](https://github.com/aarondcoleman/Fitbit.NET) | .NET client library for the Fitbit Web API. | Fitbit Charge 6 | MIT | 195 | 2026-07 |
| [fitgem](https://github.com/whazzmaster/fitgem) (quiet) | Ruby OAuth client for the Fitbit REST API. | Fitbit Charge | MIT | 180 | 2018-02 |
| [fitbit2garmin](https://github.com/simonepri/fitbit2garmin) | Downloads lifetime Fitbit data and converts it into files Garmin Connect imports. | Fitbit Charge, Fitbit | MIT | 112 | 2025-09 |
| [fitbit-node](https://github.com/lukasolson/fitbit-node) (quiet) | Node.js client for the Fitbit API. | Fitbit Charge 6 | MIT | 107 | 2019-10 |
| [ha-google-fit](https://github.com/YorkshireIoT/ha-google-fit) (archived) | Archived Home Assistant Google Fit component. | steps | MIT | 107 | 2025-03 |
| [home-assistant-google_fit](https://github.com/cyberjunky/home-assistant-google_fit) (archived) | Deprecated Home Assistant Google Fit integration. | steps | MIT | 98 | 2026-12 |
| [fitbit-js](https://github.com/smurthas/fitbit-js) (quiet) | Simple client for the Fitbit API. | Fitbit | MIT | 82 | 2016-03 |
| [data-at-hand-mobile](https://github.com/umdsquare/data-at-hand-mobile) (quiet) | Mobile app for exploring fitness data with speech and touch. | Fitbit | MIT | 79 | 2022-12 |
| [decomissioned-fitbit-export](https://github.com/NickHeiner/decomissioned-fitbit-export) (quiet) | Decommissioned web app for easier Fitbit data export. | Fitbit | MIT | 71 | 2019-07 |
| [Google-Health-CLI](https://github.com/rudrankriyam/Google-Health-CLI) | Unofficial Go command-line client for the Google Health API. | Fitbit Charge 6, Pixel Watch, Fitbit Air, Fitbit | MIT | 64 | 2026-12 |
| [fitbitr](https://github.com/teramonagi/fitbitr) (quiet) | R package for Fitbit API data. | Fitbit Charge | MIT | 49 | 2022-09 |
| [ifitsync](https://github.com/omriasta/ifitsync) | Python script that syncs iFIT workout data into Google Fit. | iFIT | GPL-3.0 | 38 | 2026-11 |
| [fitbit](https://github.com/p-m-p/node-fitbit) (archived) | Fitbit API client for reading a person's Fitbit data. | Fitbit | MIT | 37 | 2016-02 |
| [myfitbit](https://github.com/Knio/myfitbit) (archived) | Fitbit data exporter. | Fitbit Charge | GPL-3.0 | 37 | 2022-06 |
| [gofit](https://github.com/timatooth/gofit) (quiet) | Exports Fitbit API data to InfluxDB. | Fitbit Charge | unknown | 30 | 2020-05 |
| [jfitbit](https://github.com/claygregory/jfitbit) (archived) | Java scraper that downloaded intraday Fitbit data before the API offered it. | Fitbit Charge | MIT | 29 | 2017-04 |
| [react-native-google-fitness](https://github.com/YBRAIN/react-native-google-fitness) (quiet) | React Native module for reading data from Google Fit on Android. |  | MIT | 29 | 2019-10 |
| [fitbit_api](https://github.com/zokioki/fitbit_api) (quiet) | Ruby interface to the Fitbit Web API. | Fitbit Charge 6 | MIT | 26 | 2024-09 |
| [Google-Fit-consolidate-data-export](https://github.com/DavidMetcalfe/Google-Fit-consolidate-data-export) (quiet) | Merges Google Fit Takeout files into a single CSV. | Wear OS watches | unknown | 23 | 2022-07 |
| [google_fit_hass](https://github.com/hemantkamalakar/google_fit_hass) (quiet) | Home Assistant custom component that reads fitness information from the Google Fitness API. | Google Fit, Xiaomi Mi Band | unknown | 23 | 2020-12 |
| [fitbitter](https://github.com/gcappon/fitbitter) | Flutter package for the Fitbit APIs. | Fitbit Charge 6 | BSD-3-Clause | 21 | 2025-07 |
| [obsidian-health-connect](https://github.com/jare0014/obsidian-health-connect) | Obsidian plugin that syncs Google Health and Fitbit biometrics into notes. | Fitbit | MIT | 21 | 2026-12 |
| [fitbit-client-oauth2](https://github.com/thegameofcode/fitbit-client-oauth2) (quiet) | Fitbit client that uses OAuth 2.0 to read a person's Fitbit data. | Fitbit | MIT | 20 | 2016-06 |
| [fit_api](https://github.com/UoA-eResearch/fit_api) (quiet) | Web interface that collects a user's consent and fetches their Google Fit data from the API. | Google Fit | MIT | 18 | 2019-02 |
| [Fitness-Tracker (Google Fit)](https://github.com/AtilMohAmine/Fitness-Tracker) | Android app reading steps, distance and calories from the Google Fit API. | Google Fit | MIT | 18 | 2025-03 |
| [fitgem_oauth2](https://github.com/gupta-ankit/fitgem_oauth2) | Ruby gem that wraps the Fitbit web API with OAuth 2.0. | Fitbit | MIT | 16 | 2026-05 |
| [fitbitr](https://github.com/mrkaye97/fitbitr) (quiet) | R package for reading a user's own Fitbit data through the Fitbit API. | Fitbit | GPL-3.0 | 15 | 2024-10 |
| [fitbit](https://github.com/technotablet/fitbit) | PHP example for downloading Fitbit intraday heart rate with OAuth2. | Fitbit Charge | unknown | 14 | 2024-12 |
| [fitbit-cli](https://github.com/veerendra2/fitbit-cli) (archived) | Command-line access to Fitbit data with JSON output. | Fitbit Charge 6 | MIT | 13 | 2026-11 |
| [go-fitbit](https://github.com/Thomas2500/go-fitbit) (archived) | Go client for reading and writing Fitbit data over the REST API. | Fitbit Charge 6 | MIT | 13 | 2026-08 |
| [health](https://github.com/cedricbonhomme/health) (quiet) | Command-line tool that fetches, stores and plots Fitbit data. | Fitbit | GPL-3.0 | 13 | 2017-04 |
| [fitbit-to-sqlite](https://github.com/mrphil007/fitbit-to-sqlite) (quiet) | Loads Fitbit data into an SQLite database. | Fitbit | Apache-2.0 | 12 | 2021-02 |
| [fitbit-oauth2](https://github.com/peebles/fitbit-oauth2) (quiet) | Fitbit API client with OAuth 2 sign-in for reading a person's Fitbit data. | Fitbit | ISC | 11 | 2015-11 |
| [pulse](https://github.com/mm/pulse) (quiet) | Python web app that shows heart-rate data from a Fitbit account. | Fitbit | unknown | 11 | 2017-11 |
| [fitbit (Go client)](https://github.com/galeone/fitbit) (quiet) | Go client for the Fitbit Web API, with an OAuth2 server application flow. | Fitbit | MPL-2.0 | 10 | 2024-08 |
| [fitbit_webservice](https://github.com/1x-eng/fitbit_webservice) | Python REST wrapper over the Fitbit API. | Fitbit | MIT | 9 | 2026-11 |
| [fitbitViz](https://github.com/mlampros/fitbitViz) | R and blogdown project that builds visualisations of Fitbit data through the Fitbit API. | Fitbit | unknown | 9 | 2026-04 |
| [Heartful](https://github.com/rrangith/Heartful) (quiet) | Maps stressful places from Fitbit data and can send an emergency text when triggered. | Fitbit | unknown | 8 | 2022-12 |
| [sofit](https://github.com/Blazeiscoding/sofit) | Open WHOOP-style app for the Fitbit Air and other Google Health trackers. | Fitbit Air | MIT | 8 | 2026-10 |
| [fitbit-sleep-vis](https://github.com/carrotflakes/fitbit-sleep-vis) | Web app that visualises Fitbit sleep data. | Fitbit | unknown | 7 | 2026-05 |
| [fitexport](https://github.com/8bitgentleman/fitexport) (quiet) | Exports all Google Fit data to files as a personal backup. |  | MIT | 7 | 2021-11 |
| [google-fit-to-nextcloud-health-importer](https://github.com/jaywink/google-fit-to-nextcloud-health-importer) (quiet) | Python script that writes SQL to import Google Fit weight data into Nextcloud Health. | Google Fit | unknown | 7 | 2021-03 |
| [sync-fit](https://github.com/The-Powerpuff-Rangers/sync-fit) (quiet) | Flutter health memo app syncing Fitbit data through a Flask backend. | Fitbit | GPL-3.0 | 7 | 2023-01 |
| [@crvouga/mockingbird-service-fitbit](https://github.com/crvouga/mockingbird) | Emulator of the legacy Fitbit Web API with OAuth and synthetic sleep and activity data, for testing Fitbit clients. | Fitbit | MIT | 6 | 2026-12 |
| [FitbitToGarminConverter](https://github.com/armixlabs/FitbitToGarminConverter) | Converts Fitbit Takeout data into Garmin Connect CSV imports. | Fitbit Charge 6 | unknown | 6 | 2026-02 |
| [rebit](https://github.com/zwenza/rebit) (quiet) | React web client that visualises Fitbit data. | Fitbit | unknown | 6 | 2017-01 |
| [airlift](https://github.com/santekotturi/airlift) | iOS app that copies Fitbit Air sleep and health data from the Google Health API into Apple Health. | Fitbit Air | MIT | 5 | 2026-11 |
| [Fitbit Web API project](https://github.com/VasilikiZarkadoula/Fitbit-Web-API-Tutorial-Auth-2023) (quiet) | Python project that pulls Fitbit Web API data into MongoDB and shows it in a Streamlit app. | Fitbit | unknown | 5 | 2023-05 |
| [fitbitAPI20-scribe-java](https://github.com/alexthered/fitbitAPI20-scribe-java) (quiet) | Java OAuth 2.0 client for the Fitbit API, built on scribe-java. | Fitbit | MIT | 5 | 2018-04 |
| [FitbitImport](https://github.com/robbalmbra/FitbitImport) (quiet) | Imports a user's Fitbit data over OAuth into Apple HealthKit. | Fitbit | unknown | 5 | 2024-01 |
| [FitOut](https://github.com/kev-m/FitOut) | Python library that reads Fitbit data from a Google Takeout export. | Fitbit Charge 6, Fitbit Sense 2 | Apache-2.0 | 5 | 2026-03 |
| [google-health-local-sync](https://github.com/wysie/google-health-local-sync) | Syncs the Google Health API into a local SQLite database. | Fitbit Charge 6, Pixel Watch, Fitbit Air | MIT | 4 | 2026-06 |
| [python-google-health-api](https://github.com/allenporter/python-google-health-api) | Python client library for the Google Health API, used by Home Assistant's google_health integration. | Fitbit Charge 6, Pixel Watch, Fitbit Air, Fitbit | unknown | 4 | 2026-12 |
| [Fitbit-air-app](https://github.com/Kahaan83/Fitbit-air-app) | Android companion app for a Fitbit Air dashboard via Health Connect. | Fitbit Air | MIT | 3 | 2026-10 |
| [Fitbit-air-dashboard](https://github.com/Kahaan83/Fitbit-air-dashboard) | Next.js and FastAPI dashboard on the Google Health API for Fitbit Air. | Fitbit Air | MIT | 3 | 2026-12 |
| [fitbit_dumper](https://github.com/rprinz08/fitbit_dumper) (quiet) | Exports Fitbit data to SQLite or CSV. | Fitbit Charge | unknown | 3 | 2016-08 |
| [fitbit_export](https://github.com/raymond-edgerly/fitbit_export) (quiet) | Converts Fitbit Takeout JSON back into the older Fitbit export format. | Fitbit Charge | MIT | 3 | 2024-08 |
| [MMM-FitbitAir](https://github.com/Hkattelu/MMM-FitbitAir) | MagicMirror module showing last night's Fitbit Air sleep. | Fitbit Air | MIT | 3 | 2026-09 |
| [FitZip.local](https://github.com/punchagan/FitZip.local) (quiet) | Local web page that reads step data from a Fitbit export zip. | Fitbit Charge | AGPL-3.0 | 2 | 2024-08 |
| [django-google-health](https://github.com/django-health/django-google-health) | Django app for the Google Health API. | Fitbit Charge 6, Pixel Watch | unknown | 1 | 2026-12 |
| [fitbit2garmin](https://github.com/eshirvana/fitbit2garmin) | Converts a Fitbit Google Takeout export into FIT, TCX, GPX and CSV files for Garmin Connect. | Fitbit Charge 6 | unknown | 1 | 2026-08 |
| [fitflux](https://github.com/smeukinou/fitflux) | Imports a Fitbit Google Takeout export into InfluxDB. | Fitbit Charge 6 | unknown | 1 | 2025-05 |
| [google-health](https://github.com/msavas2544/google-health) | Python client for the Google Health API with sync and async calls and webhooks. | Fitbit Charge 6, Pixel Watch | Apache-2.0 | 1 | 2026-10 |
| [react-native-recording-api](https://github.com/Mister-Gee/react-native-recording-api) | Android step recording for React Native apps that uses Google's on-device Recording API, with no Google account needed. | steps | MIT | 1 | 2026-10 |
| [Fitbit Connection](https://www.openhumans.org/activity/fitbit-connection) | Connects a Fitbit account to Open Humans so activity tracker data can be added to a personal archive. | Fitbit | unknown |  |  |
| [Fitbit data pipeline](https://zenodo.org/doi/10.5281/zenodo.15351924) | Pipeline collecting sleep, activity and heart-rate data from Fitbit trackers through the Fitbit Web API for multi-participant studies. | Fitbit | MIT |  |  |
| [fitbit-rs](https://crates.io/crates/fitbit-rs) | Rust client for the Fitbit Web API. | Fitbit | MIT OR Apache-2.0 |  |  |
| [fitbitScraper](https://cran.r-project.org/package=fitbitScraper) | R package that scrapes Fitbit dashboard data through the web app's own endpoints, not the official API. | Fitbit | MIT |  |  |
| [google-fit-to-sqlite](https://crates.io/crates/google-fit-to-sqlite) | Rust tool that loads Google Fit Takeout data into SQLite. | Wear OS watches | EUPL-1.2 |  |  |
| [Home Assistant Google Health](https://www.home-assistant.io/integrations/google_health) | Home Assistant's built-in Google Health integration, which replaced its removed Fitbit integration. | Fitbit Charge 6, Pixel Watch, Fitbit Air | Apache-2.0 |  |  |

## FIT

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [python-fitparse](https://github.com/dtcooper/python-fitparse) | Python library for parsing FIT files. | Garmin watches, Wahoo ELEMNT, Coros watches, Garmin | MIT | 827 | 2025-01 |
| [derive](https://github.com/erik/derive) | Builds a personal heatmap from GPX, TCX, FIT and IGC activity files. | activity, gps | MIT | 591 | 2026-09 |
| [fit](https://github.com/tormoder/fit) | Go package for decoding and encoding FIT files. | Garmin watches, Garmin | MIT | 265 | 2026-07 |
| [fit-dashboard](https://github.com/arpanghosh8453/fit-dashboard) | Offline desktop app to store and chart FIT activity files. | Garmin watches, Wahoo ELEMNT, Garmin | unknown | 260 | 2026-12 |
| [fitdecode](https://github.com/polyvertex/fitdecode) | Fast Python FIT decoder, including chained and unknown messages. | Garmin watches, Garmin | MIT | 224 | 2025-08 |
| [fit](https://github.com/muktihari/fit) | Go FIT SDK supporting FIT protocol v2 for decoding and encoding. | Garmin watches, Garmin | BSD-3-Clause | 185 | 2026-12 |
| [sports-lib](https://github.com/sports-alliance/sports-lib) | TypeScript library that reads FIT, TCX, GPX and Suunto JSON activity files into one model. | Garmin watches, Suunto watches, Coros watches, Garmin, Suunto, Coros and 1 more | AGPL-3.0 | 178 | 2026-11 |
| [fit2gpx](https://github.com/dodo-saba/fit2gpx) | Python library converting FIT files to GPX, plus bulk conversion of Strava data downloads. | Strava | GPL-3.0 | 140 | 2025-06 |
| [php-fit-file-analysis](https://github.com/adriangibbons/php-fit-file-analysis) (archived) | PHP class for reading and analysing FIT files. | Garmin watches, Garmin | MIT | 128 | 2025-05 |
| [fit_processing](https://github.com/mcandocia/fit_processing) (quiet) | Converts FIT or GPX files to CSV with optional location censoring. | Garmin watches | unknown | 81 | 2022-08 |
| [easy-fit](https://github.com/pierremtb/easy-fit) (quiet) | JavaScript FIT file parser. | Garmin watches, Garmin | unknown | 77 | 2023-11 |
| [Garmin-FIT](https://github.com/mrihtar/Garmin-FIT) (quiet) | Perl code that reads Garmin FIT binary files and converts them to other formats. | Garmin | unknown | 75 | 2023-05 |
| [fitparse-rs](https://github.com/stadelmanma/fitparse-rs) | Rust library for parsing FIT files. | Garmin watches, Garmin | MIT | 74 | 2026-11 |
| [FITfileR](https://github.com/grimbough/FITfileR) | R package that reads FIT files in native R. | Garmin watches | unknown | 73 | 2025-01 |
| [python-fitanalysis](https://github.com/mtraver/python-fitanalysis) (quiet) | Python library for analyzing ANT and Garmin FIT files. | Garmin | MIT | 68 | 2017-06 |
| [OVRLEY](https://github.com/spirokai/OVRLEY) | Telemetry overlay for sports videos, built from FIT and GPX activity files from Garmin and other devices. | Garmin | GPL-3.0 | 61 | 2026-12 |
| [FIT-to-TCX](https://github.com/Tigge/FIT-to-TCX) (quiet) | Converts FIT activity files from sports devices to TCX. | Garmin | MIT | 57 | 2023-10 |
| [fit](https://github.com/tjwallace/fit) (quiet) | Ruby gem for reading FIT files. | Garmin watches | MIT | 45 | 2022-10 |
| [FitFileParser](https://github.com/roznet/FitFileParser) | Swift package for parsing FIT files. | Garmin watches | MIT | 42 | 2026-12 |
| [fit2gpx](https://github.com/MaksVasilev/fit2gpx) | Java converter from FIT to GPX, CSV, HR, HRV and SpO2 tables or SQLite. | Garmin watches, Garmin | Apache-2.0 | 39 | 2025-10 |
| [WanSync](https://github.com/Tyan66666/WanSync) | Flutter app that downloads FIT files from OneLap and uploads them to Strava, Intervals.icu and other platforms. | OneLap | GPL-3.0 | 37 | 2026-12 |
| [fit](https://github.com/kuperov/fit) (archived) | R package parsing FIT files, built for a Garmin Edge 500. | Garmin Edge 500 | MIT | 31 | 2019-02 |
| [fit4ruby](https://github.com/scrapper/fit4ruby) (quiet) | Ruby library to read and write FIT files. | Garmin watches | GPL-2.0 | 28 | 2024-08 |
| [MPowerTCX](https://github.com/j33433/MPowerTCX) | Converts stationary-bike data into FIT or TCX files and shares them to Strava, Garmin Connect and Golden Cheetah. | Garmin | GPL-3.0 | 25 | 2026-11 |
| [fit-rs](https://github.com/richardbrodie/fit-rs) (quiet) | Rust crate that reads and decodes FIT files from sports devices. | Garmin | MIT | 21 | 2021-07 |
| [FitReader](https://github.com/scubajorgen/FitReader) | Java library for reading FIT files. | Garmin watches | unknown | 21 | 2026-03 |
| [fit](https://github.com/mgiles/fit) (quiet) | Haskell FIT file decoder. | Garmin watches | BSD-3-Clause | 19 | 2016-03 |
| [tourgaze](https://github.com/tourgaze/tourgaze) | Replays rides from Garmin FIT and GPX activity files as a race-day style visualisation. | Garmin | AGPL-3.0 | 19 | 2026-10 |
| [gofit](https://github.com/kcfwpi/gofit) | FIT file parser in Go. | Garmin watches | unknown | 18 | 2026-10 |
| [rustyfit](https://github.com/muktihari/rustyfit) | no_std Rust library for decoding and encoding FIT protocol v2 files. | Garmin watches, Garmin | BSD-3-Clause | 17 | 2026-11 |
| [fit-decoder](https://github.com/ask77nl/fit-decoder) (quiet) | JavaScript library for parsing FIT files. | Garmin watches | MIT | 15 | 2023-10 |
| [fit-sdk-swift](https://github.com/roznet/fit-sdk-swift) (quiet) | Swift library that parses Garmin FIT files on iOS and macOS. | Garmin | MIT | 15 | 2020-12 |
| [fit-rust](https://github.com/zzyandzzy/fit-rust) | Rust library for reading, writing and merging FIT files. | Garmin watches, Garmin | MIT | 13 | 2026-12 |
| [fit2gpx-rs](https://github.com/jarjk/fit2gpx-rs) | Command-line converter from Garmin FIT activity files to GPX. | Garmin | unknown | 12 | 2026-12 |
| [garminfit](https://github.com/jmackie/garminfit) (quiet) | Rust library for working with FIT files. | Garmin watches, Garmin | MIT | 10 | 2018-11 |
| [ext_fit](https://github.com/arathunku/ext_fit) | Elixir library that decodes Garmin FIT activity files. | Garmin | MIT | 9 | 2026-12 |
| [fit-file-writer](https://github.com/markw65/fit-file-writer) | JavaScript and TypeScript FIT file writer. | Garmin watches | MIT | 9 | 2026-09 |
| [gpx2fit](https://github.com/bubendorf/gpx2fit) (quiet) | Command-line converter from GPX tracks to Garmin FIT files. | Garmin | unknown | 8 | 2023-03 |
| [rusty-but-fit](https://github.com/meistermeier/rusty-but-fit) | Converts FIT files to JSON in Rust. | Garmin watches | MIT | 8 | 2025-03 |
| [fit_parser](https://github.com/3schweinehunde/fit_parser) (quiet) | Dart FIT file parser. | Garmin watches | AGPL-3.0 | 7 | 2023-04 |
| [fitnotes2fit](https://github.com/tihawk/fitnotes2fit) (quiet) | Converts FitNotes Excel exports into FIT files that Garmin Connect can import. | Garmin | unknown | 7 | 2024-09 |
| [fit-to-edn](https://github.com/janherich/fit-to-edn) (quiet) | Clojure library for parsing and querying FIT binary files. | Garmin | EPL-1.0 | 6 | 2017-04 |
| [gpxtrack.xyz](https://github.com/mkasberg/gpxtrack.xyz) | Turns GPX activity tracks into 3D-printable models. | gps | unknown | 6 | 2026-06 |
| [PyFIT](https://github.com/JoanPuig/PyFIT) (quiet) | Python library that reads Garmin FIT files. | Garmin | Apache-2.0 | 6 | 2019-09 |
| [fitreader](https://github.com/richardbrodie/fitreader) (quiet) | Ruby gem that reads FIT files from Garmin and Wahoo devices. | Garmin, Wahoo | MIT | 5 | 2023-10 |
| [fittie](https://github.com/marcelblijleven/fittie) | FIT file tool for reading and inspecting activity files from Garmin devices. | Garmin | MIT | 5 | 2026-10 |
| [flowfit](https://github.com/hacdias/flowfit) | Converts FIT files exported by Bosch's eBike Flow app into valid FIT files other tools can import. | Bosch eBike Flow | MIT | 5 | 2026-11 |
| [kotlin-fit-converter](https://github.com/james-millner/kotlin-fit-converter) | Kotlin library converting FIT activity files to Kotlin data classes, JSON and Protobuf. | Garmin | unknown | 5 | 2026-07 |
| [tcxparse](https://github.com/zzo/parseTCX) (quiet) | Parses TCX activity files into objects and includes a footpod calibration helper. | Garmin | unknown | 5 | 2013-07 |
| [fitfast](https://github.com/lukaszkolodziejczyk/fitfast) | Python FIT file parser backed by a Rust crate, converting FIT activity files to NumPy arrays. | Garmin | BSD-3-Clause | 4 | 2026-08 |
| [activity-merge](https://github.com/mrloop/activity-merge) | Browser app that merges two activity recordings that were saved as separate files, handling FIT, GPX and TCX. | activity | AGPL-3.0 | 3 | 2026-12 |
| [bikedump](https://github.com/hifly81/bikedump) | Java GUI that imports GPX and TCX ride files, shows stats and graphs, and has Strava integration. | Strava | unknown | 3 | 2026-07 |
| [GPXSpliceApp](https://github.com/pelmers/GPXSpliceApp) | Phone app that splits and combines GPX files and Strava activities. | Strava | unknown | 3 | 2026-06 |
| [runsketch](https://github.com/yukij3/runsketch) | Draws a route on a map and writes FIT, TCX or GPX activity files with generated pace and heart rate. | heart-rate, gps | unknown | 3 | 2026-09 |
| [dart_fit_sdk](https://github.com/floatinghotpot/dart_fit_sdk) | Pure Dart port of the Garmin FIT SDK. | Garmin watches | unknown | 1 | 2026-02 |
| [trainctl-export](https://github.com/dithiothreitol/trainctl) | Exports training plans as FIT workouts for Garmin watches, with an ICS calendar and a printable race-day pack. | Garmin | MIT | 1 | 2026-11 |
| [fit-dart-sdk](https://github.com/glandais/fit-dart-sdk) | Dart and Flutter FIT decoder and encoder generated from the official SDK. | Garmin watches | unknown | 0 | 2026-12 |
| [fit-kotlin-sdk](https://github.com/glandais/fit-kotlin-sdk) | Kotlin Multiplatform FIT decoder and encoder generated from the official SDK profile. | Garmin watches | unknown | 0 | 2026-12 |
| [Dreeve Upload](https://f-droid.org/packages/net.glsk.dreeve.upload) | Uploads FIT and GPX activity files to a self-hosted Dreeve instance, retitling them by sport and commute flags. | activity, gps | GPL-3.0 |  |  |

## Oura

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [OuraAppleHealth](https://github.com/James-2879/OuraAppleHealth) | Apple Shortcuts that copy Oura data into Apple Health. | Oura Gen 3, Oura Ring 4, Oura | unknown | 155 | 2026-06 |
| [oura-custom-component](https://github.com/nitobuendia/oura-custom-component) (quiet) | Older Home Assistant custom component that adds Oura sleep data. | Oura Gen 2, Oura Gen 3, Oura | unknown | 152 | 2023-12 |
| [python-ouraring](https://github.com/turing-complet/python-ouraring) (quiet) | Python client for the Oura cloud API. | Oura Gen 3, Oura | MIT | 144 | 2024-04 |
| [oura-data-visualiser](https://github.com/sam-roberts/oura-data-visualiser) | Grabs Oura sleep data, stores it in a local database and charts it. | Oura Gen 3, Oura | GPL-3.0 | 112 | 2025-03 |
| [oura-ring](https://github.com/hedgertronic/oura-ring) | Python client for the Oura API v2 with OAuth2. | Oura Gen 3, Oura Ring 4, Oura | MIT | 91 | 2026-11 |
| [open_health](https://github.com/Th0rgal/open_health) | Local-first health apps built on the open_oura toolkit. | Oura | MIT | 81 | 2026-12 |
| [Oura-Home-Assistant-Integration](https://github.com/louispires/Oura-Home-Assistant-Integration) | Home Assistant integration for Oura using the v2 API and OAuth2, in the HACS default list. | Oura Gen 3, Oura Ring 4, Oura | MIT | 69 | 2026-12 |
| [obsidian-oura-plugin](https://github.com/kinabalu/obsidian-oura-plugin) | Obsidian plugin that pulls Oura data into notes. | Oura Gen 3, Oura Ring 4, Oura | MIT | 52 | 2026-10 |
| [ouradb](https://github.com/ExtremeEmpress/ouradb) (quiet) | Docker container that posts Oura data to InfluxDB and browses it in Grafana. | Oura Gen 3, Oura | unknown | 44 | 2024-02 |
| [oura-ring-api-etl](https://github.com/stevenschmatz/oura-ring-api-etl) (quiet) | Loads Oura API data into a personal data warehouse. | Oura Gen 3, Oura | MIT | 43 | 2023-01 |
| [oura_api](https://github.com/Pinta365/oura_api) | TypeScript/Deno client for the Oura API v2 with OAuth helpers. | Oura Gen 3, Oura Ring 4, Oura | MIT | 41 | 2026-09 |
| [oura](https://github.com/samuelmr/oura) | Unofficial Node.js client for the Oura cloud API. | Oura Gen 3 | ISC | 26 | 2026-04 |
| [OuraCloudConnector](https://github.com/jussiroine/OuraCloudConnector) (quiet) | Power BI custom connector for the Oura cloud API. | Oura Gen 2 | unknown | 24 | 2019-03 |
| [oura](https://github.com/lildude/oura) (archived) | Archived unofficial Go client for the Oura Cloud API. | Oura | MIT | 15 | 2023-10 |
| [oura-ring-wrapper](https://github.com/henrihapponen/oura-ring-wrapper) (quiet) | Small Python wrapper around the Oura Ring API. | Oura Gen 3, Oura | MIT | 15 | 2023-09 |
| [ouracli](https://github.com/visionik/ouracli) | Command-line tool for pulling Oura Ring data. | Oura Gen 3, Oura Ring 4 | unknown | 15 | 2026-01 |
| [vital-view](https://github.com/zwgnr/vital-view) (quiet) | Analytics dashboard for Oura data. | Oura | MIT | 13 | 2023-04 |
| [analyze-oura](https://github.com/entorb/analyze-oura) | Python analysis of Oura ring exports. | Oura | GPL-3.0 | 10 | 2026-12 |
| [oura](https://github.com/arzzen/oura) | Bash script for querying the Oura Ring API. | Oura Gen 3, Oura | MIT | 10 | 2025-04 |
| [OuraRing](https://github.com/IreneVDB/OuraRing) (quiet) | Code that collects, analyses and charts data from an Oura Ring. | Oura Ring | unknown | 9 | 2024-04 |
| [oura-dashboard](https://github.com/MaximeMichaud/oura-dashboard) | Oura v2 dashboard storing sleep, readiness, activity, stress and body data in PostgreSQL with Grafana. | Oura Gen 3, Oura Ring 4, Oura | unknown | 8 | 2026-12 |
| [oura-exporter](https://github.com/legnoh/oura-exporter) | Prometheus/OpenMetrics exporter for Oura Ring data. | Oura Gen 3, Oura Ring 4 | MIT | 7 | 2026-12 |
| [oura](https://github.com/paveg/oura) (archived) | Unofficial Ruby client for the Oura cloud API. | Oura Gen 3 | MIT | 6 | 2024-09 |
| [ouraring](https://github.com/jordan-chalupka/ouraring) (quiet) | Go client plus an OpenAPI v3 description of the Oura API. | Oura Gen 3 | unknown | 6 | 2021-12 |
| [echarts4r_oura](https://github.com/IreneVDB/echarts4r_oura) (quiet) | R chart code built with echarts4r on Oura Ring data. | Oura Ring | unknown | 5 | 2021-08 |
| [oura-to-runalyze](https://github.com/lildude/oura-to-runalyze) (archived) | Synced Oura health data to Runalyze; archived once Runalyze added direct support. | Oura Gen 3 | MIT | 5 | 2023-10 |
| [oura-cli](https://github.com/ruhrpotter/oura-cli) | Go command-line client for the Oura v2 API. | Oura | MIT | 4 | 2026-01 |
| [oura-ring-api](https://github.com/pavelgordon/oura-ring-api) (quiet) | Kotlin library for the Oura API. | Oura Gen 3 | unknown | 4 | 2022-04 |
| [ring-stats](https://github.com/PetriLahdelma/ring-stats) | macOS menu bar app for Oura ring stats. | Oura | MIT | 4 | 2026-11 |
| [goura](https://github.com/paveg/goura) | Go client for the Oura cloud API. | Oura Gen 3, Oura Ring 4 | MIT | 3 | 2026-11 |
| [orbn](https://github.com/earlyspark/orbn) | Android app that plays music from an Oura Ring's fitness data. | Oura Ring | AGPL-3.0 | 3 | 2026-07 |
| [oura-rs](https://github.com/imogenkinsman/oura-rs) (quiet) | Rust client for the Oura REST API. | Oura Gen 2, Oura Gen 3 | MIT | 3 | 2020-10 |
| [@mirage-cli/oura-cli](https://github.com/alexbruf/mirage-cli) | CLI for the Oura Ring API v2 that reads sleep, activity, readiness, HRV, SpO2 and workouts. | Oura Ring | MIT | 2 | 2026-12 |
| [oura-intervals-integration](https://github.com/neillfontes/oura-intervals-integration) (quiet) | Uploads Oura sleep data to intervals.icu. | Oura Gen 2 | unknown | 2 | 2021-04 |
| [ouraring-exporter](https://github.com/tetsuya28/ouraring-exporter) (quiet) | Go Prometheus exporter for Oura Ring metrics. | Oura Gen 3 | Apache-2.0 | 2 | 2023-12 |
| [@lpezet/oura-ring-api-client](https://github.com/lpezet/oura-ring-api-client) | API client for the Oura Ring cloud API. | Oura Ring | MIT | 1 | 2026-02 |
| [ex_oura](https://github.com/tgrk/ex_oura) | Elixir client for the Oura API. | Oura Gen 3, Oura Ring 4 | MIT | 1 | 2026-12 |
| [oura](https://github.com/ArcaneArts/oura) (quiet) | Dart client for the Oura API generated from its OpenAPI description. | Oura Gen 3, Oura Ring 4 | GPL-3.0 | 1 | 2024-12 |
| [oura-to-sqlite](https://github.com/mfa/oura-to-sqlite) (archived) | Exports all Oura data into a SQLite database. | Oura Gen 2, Oura Gen 3 | Apache-2.0 | 1 | 2021-10 |
| [oura-toolkit](https://github.com/spxrogers/oura-toolkit) | Generated Oura API v2 clients for TypeScript, Rust and .NET with a CLI and token-refresh helpers. | Oura Gen 3, Oura Ring 4 | MIT | 1 | 2026-11 |
| [ouraringapi](https://github.com/leemacaulay/ouraringapi) (quiet) | R package that retrieves data from the Oura Ring API. | Oura Gen 3 | unknown | 1 | 2021-02 |
| [oura](https://github.com/juergen-kc/oura) | Go command-line client for the Oura API v2 with JSON/CSV export and HTML reports. | Oura Gen 3, Oura Ring 4 | MIT | 0 | 2026-06 |
| [oura-api-php](https://github.com/tai-sho/oura-api-php) | PHP client library for the Oura Ring API. | Oura Gen 3, Oura Ring 4 | MIT | 0 | 2026-06 |
| [oura-rs](https://github.com/yoshiori/oura-rs) | Rust client library and CLI for the Oura API v2. | Oura Gen 3, Oura Ring 4 | Apache-2.0 | 0 | 2026-12 |
| [oura-api](https://crates.io/crates/oura-api) | Rust client for the Oura V2 REST API. | Oura | MIT |  |  |
| [oura-toolkit-api](https://crates.io/crates/oura-toolkit-api) | Generated Rust client for the Oura Ring API v2. | Oura Ring | MIT |  |  |
| [ouractl](https://crates.io/crates/ouractl) | Command-line tool that indexes Oura data into SQLite and lets you inspect it. | Oura | MIT |  |  |
| [ouraring-cli](https://crates.io/crates/ouraring-cli) | Command-line client for the Oura Ring API v2 that prints data as JSON or keeps a local copy. | Oura Ring | MIT OR Apache-2.0 |  |  |

## Multi-vendor

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [tapiriik](https://github.com/cpfair/tapiriik) (quiet) | Self-hostable service that keeps workouts in sync across Garmin Connect, Strava, TrainingPeaks, Polar and other fitness sites. | Garmin watches, Polar watches, Suunto watches | Apache-2.0 | 1.7k | 2023-11 |
| [react-native-health-connect](https://github.com/matinzd/react-native-health-connect) | React Native library for Android Health Connect. | Pixel Watch, Galaxy Watch, Android | MIT | 426 | 2026-12 |
| [HCGateway](https://github.com/ShuchirJ/HCGateway) | Bridges Android Health Connect to a self-hosted REST API and database. | Pixel Watch, Galaxy Watch, Fitbit Charge 6, Health Connect, Android | GPL-3.0 | 420 | 2025-12 |
| [personal-influxdb](https://github.com/c99koder/personal-influxdb) (archived) | Imports data from Fitbit, Garmin and other personal-data APIs into InfluxDB. | Fitbit Charge, Garmin watches | Apache-2.0 | 269 | 2025-10 |
| [quantified-self](https://github.com/jimmykane/quantified-self) | Self-hostable web app that collects and analyses activities from Garmin, Suunto, COROS, Wahoo and others. | Garmin watches, Suunto watches, Coros watches, Wahoo ELEMNT, Garmin, Suunto and 2 more | unknown | 240 | 2026-12 |
| [health-connect-webhook](https://github.com/mcnaveen/health-connect-webhook) | Android app that posts Health Connect data to your own webhook. | Pixel Watch, Galaxy Watch, Fitbit Charge 6, Health Connect, Android | AGPL-3.0 | 195 | 2026-12 |
| [life-dashboard-companion-app](https://github.com/owen282000/life-dashboard-companion-app) | Android app that sends Health Connect data to Home Assistant. | Pixel Watch, Galaxy Watch, Health Connect, Android | MIT | 133 | 2026-12 |
| [healthsave-observatory](https://github.com/umutkeltek/healthsave-observatory) | Self-hosted health-data store that syncs Apple Health and Garmin with plugins for other wearables. | Apple Watch, Garmin watches, Garmin, Samsung Galaxy Watch, Samsung | unknown | 111 | 2026-12 |
| [OpenVitals](https://github.com/Hale-MTU/OpenVitals) | Private Android dashboard for viewing and adding Health Connect data on the phone. | Pixel Watch, Galaxy Watch | AGPL-3.0 | 100 | 2026-12 |
| [TaskerHealthConnect](https://github.com/RafhaanShah/TaskerHealthConnect) | Tasker plugin that reads Health Connect records. | Pixel Watch, Galaxy Watch | MIT | 96 | 2026-12 |
| [HealthKMP](https://github.com/vitoksmile/HealthKMP) | Kotlin Multiplatform wrapper over HealthKit and Health Connect. | Pixel Watch, Apple Watch, Android | Apache-2.0 | 95 | 2026-12 |
| [Leo-Health-Core](https://github.com/sandseb123/Leo-Health-Core) | Parses Apple Health and WHOOP exports into one local SQLite database with no network use. | Apple Watch, WHOOP 4.0, WHOOP | MIT | 95 | 2026-12 |
| [KHealth](https://github.com/shubhamsinghshubham777/KHealth) | Kotlin Multiplatform wrapper over Health Connect and HealthKit. | Pixel Watch, Apple Watch, Android | Apache-2.0 | 86 | 2026-09 |
| [fitness_tracker_data_parsing](https://github.com/bunburya/fitness_tracker_data_parsing) (quiet) | Example scripts parsing GPX and TCX exports from fitness trackers. |  | MIT | 58 | 2022-01 |
| [HealthConnect_to_HomeAssistant](https://github.com/AyraHikari/HealthConnect_to_HomeAssistant) | Syncs Android Health Connect into Home Assistant entities. | Pixel Watch, Galaxy Watch, Health Connect | GPL-3.0 | 48 | 2025-10 |
| [SyncOnelapToXoss](https://github.com/moruoxian/SyncOnelapToXoss) | Syncs cycling activities as FIT files between OneLap, XOSS, Giant, iGPSport and Strava. | OneLap, XOSS, iGPSport, Strava | unknown | 43 | 2026-12 |
| [HealthConnectExports](https://github.com/angeloanan/HealthConnectExports) (quiet) | Android app that exports Health Connect data to files. | Pixel Watch, Galaxy Watch, Android | unknown | 28 | 2024-06 |
| [life-dashboard-ha](https://github.com/owen282000/life-dashboard-ha) | Home Assistant integration that turns Health Connect and Apple Health steps, sleep and heart rate into sensors. | Apple Watch, Wear OS watches, Health Connect, Apple Health, Android | MIT | 27 | 2026-12 |
| [gpx-visualizer](https://github.com/augustinbegue/gpx-visualizer) (quiet) | Shows the live path from a GPX file on a map, with speed display. | gps | MIT | 25 | 2023-06 |
| [Hp2Fit](https://github.com/YoshihideShirai/Hp2Fit) (quiet) | Google Apps Script that sends HealthPlanet body-composition readings to Google Fit or Fitbit. | HealthPlanet, Google Fit, Fitbit | MIT | 23 | 2022-01 |
| [health-disconnect](https://github.com/Monkopedia/health-disconnect) | Android app for browsing and charting Health Connect data. | Pixel Watch, Galaxy Watch, Android | Apache-2.0 | 22 | 2026-12 |
| [built-with-marrow](https://github.com/MarrowHealth/built-with-marrow) | Examples of dashboards and agents built on a commercial health-data connection service. | Apple Watch | MIT | 18 | 2026-12 |
| [E4-TimeStamper](https://github.com/imranture/E4-TimeStamper) | Adds timestamps to physiological data exported from Empatica E4 wristbands, for researchers. | Empatica E4 | GPL-3.0 | 18 | 2026-05 |
| [gadgetbridge_to_influxdb](https://github.com/bentasker/gadgetbridge_to_influxdb) | Pulls a copy of the Gadgetbridge database and writes its health data to InfluxDB. | Amazfit Bip, Xiaomi Mi Band 6, Fossil Hybrid HR, Huami, Amazfit, Mi Band | unknown | 18 | 2026-01 |
| [FromSamToGarm](https://github.com/PhilippImhof/FromSamToGarm) | Imports Samsung Health data into Garmin Connect. | Samsung Health, Garmin Connect | GPL-3.0 | 13 | 2024-12 |
| [health-md-android](https://github.com/CodyBontecou/health-md-android) | Local Android exporter from Health Connect to Markdown, JSON and CSV. | Pixel Watch, Galaxy Watch | AGPL-3.0 | 13 | 2026-07 |
| [fitbit2garminconnect](https://github.com/xperseguers/fitbit2garminconnect) (quiet) | Syncs data from Fitbit to Garmin Connect. | Fitbit, Garmin | MIT | 12 | 2018-07 |
| [FitSync](https://github.com/Dunky-Z/FitSync) | Syncs sports data between Strava, Garmin Connect, IGPSport, OneDrive and Intervals.icu. | Garmin, Strava, IGPSport | MIT | 12 | 2026-01 |
| [SyncHealth](https://github.com/AkshayMathur92/SyncHealth) (quiet) | Android app that moves fitness data from Samsung Health to Google Fit. | Samsung Health, Google Fit | unknown | 11 | 2018-09 |
| [gpsmap](https://github.com/vitalych/gpsmap) | Makes animated MP4 maps from GPX activity traces. | gps | MIT | 8 | 2026-09 |
| [integrations](https://github.com/stethoscope-js/integrations) | Node.js and TypeScript packages that pull life data from services including Oura and Google Fit. | Oura, Google Fit | MIT | 8 | 2026-12 |
| [PythonHeatmap](https://github.com/mrhheffernan/PythonHeatmap) | Personal heatmaps built from GPS activity files exported from Strava, Garmin Connect and Polar. | Strava, Garmin, Polar | MIT | 7 | 2026-03 |
| [healthconnect-export](https://github.com/kas-cor/healthconnect-export) | Android app exporting Health Connect data as daily JSON files. | Pixel Watch, Galaxy Watch | unknown | 6 | 2026-12 |
| [healthlog-android-sync](https://github.com/MBombeck/healthlog-android-sync) | Android app syncing Health Connect data to a self-hosted HealthLog server. | Pixel Watch, Galaxy Watch | Apache-2.0 | 6 | 2026-12 |
| [ts-watches](https://github.com/stacksjs/ts-watches) | TypeScript library that downloads, parses and analyses data from Apple, COROS, Garmin, Polar and Suunto watches. | Apple Watch, COROS, Garmin, Polar, Suunto | MIT | 6 | 2026-12 |
| [vitals](https://github.com/DocStream-Oficial/vitals) | Self-hosted WHOOP and Fitbit alternative scoring recovery, sleep and strain from Google Health and HealthKit. | Fitbit, Apple Watch | MIT | 6 | 2026-09 |
| [HadesFit](https://github.com/h9zdev/HadesFit) | Flask app that syncs fitness data from Google Fit and smartwatches into one place. | Google Fit | unknown | 5 | 2025-01 |
| [health-connect-webhook-receiver](https://github.com/wysie/health-connect-webhook-receiver) | Self-hosted SQLite receiver for Health Connect webhook exports. | Pixel Watch, Galaxy Watch, Health Connect, Android | MIT | 5 | 2026-06 |
| [@kuranov/intervals-client](https://github.com/kuranov/intervals-icu-tools) | Type-safe TypeScript client for the Intervals.icu API, which holds a rider's training and device data. | activity | MIT | 2 | 2026-02 |
| [HealthConnect-to-Grafana](https://github.com/SourceAirbender/HealthConnect-to-Grafana) | Parses the Health Connect database export file for Grafana. | Pixel Watch, Galaxy Watch | unknown | 2 | 2026-04 |
| [vault-health-exporter](https://github.com/irontiga/vault-health-exporter) | Offline Android app exporting Health Connect data into a synced Obsidian folder. | Pixel Watch, Galaxy Watch | unknown | 2 | 2026-09 |
| [actiread](https://cran.r-project.org/package=actiread) | R package reading Axivity CWA and ActiGraph GT3X accelerometer files. | Axivity, ActiGraph | GPL-3.0 |  |  |
| [GGIRread](https://cran.r-project.org/package=GGIRread) | R file readers for wearable accelerometer formats including GENEActiv binary and Axivity CWA. | GENEActiv, GENEA, Axivity | Apache-2.0 |  |  |
| [pawacc](https://cran.r-project.org/package=pawacc) | R functions that process, format and store ActiGraph GT1M and GT3X accelerometer data. | ActiGraph GT1M, ActiGraph GT3X | GPL-2.0 |  |  |
| [read.gt3x](https://cran.r-project.org/package=read.gt3x) | C++-backed parser for ActiGraph GT3X and GT3X+ raw accelerometer files. | ActiGraph GT3X, ActiGraph GT3X+ | EUPL-1.1 OR EUPL-1.2 |  |  |

## WHOOP

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [whoop](https://github.com/hedgertronic/whoop) | Python client for the official WHOOP API v2 with OAuth2. | WHOOP 4.0, WHOOP 5.0, WHOOP MG, WHOOP | MIT | 101 | 2026-11 |
| [mywhoop](https://github.com/karl-cardenas-coding/mywhoop) | Go tool that pulls and keeps your own WHOOP data from the official API, with exporters. | WHOOP 4.0, WHOOP 5.0, WHOOP | Apache-2.0 | 80 | 2026-04 |
| [whoop-downloader](https://github.com/irickman/whoop-downloader) (quiet) | Python functions that download WHOOP data, including heart-rate series, through the app's unofficial API. | WHOOP 4.0, WHOOP | MIT | 63 | 2022-04 |
| [aura](https://github.com/gdorgian/aura) | iPhone health app showing sleep, recovery and HRV, working with WHOOP straps without a subscription. | WHOOP | unknown | 42 | 2026-12 |
| [unofficialWhoopAPI](https://github.com/ianm199/unofficialWhoopAPI) (quiet) | Notes and Python for WHOOP's unofficial app API, from before the public developer API existed. | WHOOP 4.0, WHOOP | unknown | 42 | 2021-09 |
| [hassio-whoop](https://github.com/prankstr/hassio-whoop) | Home Assistant integration that fetches WHOOP recovery, sleep and workout data. | WHOOP 4.0, WHOOP 5.0, WHOOP | MIT | 39 | 2026-08 |
| [kindle-for-whoop](https://github.com/kaibuildsai/kindle-for-whoop) | Turns a spare Kindle into a low-power WHOOP dashboard. | WHOOP | MIT | 23 | 2026-08 |
| [whoops](https://github.com/kryoseu/whoops) | Imports WHOOP data into a Postgres or MySQL database for your own queries. | WHOOP 4.0 | Apache-2.0 | 18 | 2026-10 |
| [whoop-data](https://github.com/ald0405/whoop-data) | Notebook-style exploration of WHOOP data with AI. | WHOOP | MIT | 17 | 2026-09 |
| [go-whoop](https://github.com/marekq/go-whoop) | Go command that downloads your WHOOP user data. | WHOOP 4.0, WHOOP | MIT | 13 | 2026-11 |
| [backend](https://github.com/OpenStrap/backend) | Optional companion worker for the OpenStrap app handling import and update pointers. | WHOOP | MIT | 7 | 2026-08 |
| [whoopy](https://github.com/felixnext/whoopy) | Unofficial Python client for the public WHOOP API. | WHOOP 4.0 | MIT | 5 | 2025-07 |
| [whoop-cli](https://github.com/xonika9/whoop-cli) | Command-line tool that fetches WHOOP health data including HRV, recovery and sleep. | WHOOP | MIT | 4 | 2026-01 |
| [whoop-sleep-HR-data-api](https://github.com/jjur/whoop-sleep-HR-data-api) | Python library reading sleep, sport and heart-rate data from the WHOOP web app's internal API. | WHOOP 4.0, WHOOP 5.0, WHOOP | MIT | 4 | 2025-10 |
| [gnome-whoop-extension](https://github.com/juanmagdev/gnome-whoop-extension) | GNOME Shell extension showing daily WHOOP metrics in the top bar. | WHOOP | unknown | 3 | 2026-03 |
| [health-data-bridge](https://github.com/xoselourido/health-data-bridge) | iOS app bridging WHOOP sleep, heart rate and recovery to Apple Health. | WHOOP | MIT | 3 | 2026-09 |
| [whoop_export](https://github.com/hashb/whoop_export) | Python exporter that pulls your data out of the WHOOP web app. | WHOOP 4.0, WHOOP 5.0 | MIT | 3 | 2026-11 |
| [go-whoop](https://github.com/ferueda/go-whoop) (quiet) | Go client for the WHOOP developer API. | WHOOP 4.0 | MIT | 2 | 2022-12 |
| [whoosh](https://github.com/diwakergupta/whoosh) | CLI that syncs and backs up your WHOOP data into SQLite or JSON. | WHOOP 4.0, WHOOP 5.0 | Apache-2.0 | 2 | 2026-09 |
| [oauth2-whoop](https://github.com/flyingflip/oauth2-whoop) (quiet) | WHOOP OAuth 2.0 provider for the PHP League OAuth2 client. | WHOOP 4.0 | MIT | 1 | 2023-08 |
| [Whoop](https://github.com/tryAGI/Whoop) | C# SDK for the WHOOP API. | WHOOP 4.0, WHOOP 5.0 | MIT | 1 | 2026-12 |
| [whoop-api](https://github.com/zmanian/whoop-api) | Rust client library for the WHOOP developer API. | WHOOP 4.0, WHOOP 5.0 | Apache-2.0 | 1 | 2026-03 |
| [whoop-data-exporter](https://github.com/verevkaa/whoop-data-exporter) | Python script that exports WHOOP data from the official API to CSV files. | WHOOP 4.0, WHOOP 5.0 | MIT | 1 | 2026-03 |
| [whoop_scraper](https://github.com/rharber/whoop_scraper) (quiet) | Script that polls WHOOP's unofficial API and writes InfluxDB line protocol. | WHOOP 4.0 | unknown | 1 | 2022-01 |
| [whoogoo](https://github.com/joaodrp/whoogoo) | Imports a WHOOP data export into Google Health through Android Health Connect. | WHOOP 4.0, WHOOP 5.0 | MIT | 0 | 2026-09 |
| [whoop.sdk](https://github.com/TarasKovalenko/whoop.sdk) | .NET Standard client for the WHOOP v2 developer API. | WHOOP 4.0, WHOOP 5.0 | MIT | 0 | 2026-11 |
| [whoop2garmin](https://github.com/manimohans/whoop2garmin) | Converts WHOOP exports (workouts, sleep, recovery) into Garmin FIT files for migration. | WHOOP 4.0, WHOOP 5.0 | MIT | 0 | 2026-05 |
| [whoopper](https://github.com/car1os/whoopper) | TypeScript WHOOP API client with full types and no runtime dependencies. | WHOOP 4.0, WHOOP 5.0 | MIT | 0 | 2026-03 |
| [whoopSDK](https://github.com/HuseinJ/whoopSDK) | Java SDK for the WHOOP API. | WHOOP 4.0, WHOOP 5.0 | MIT | 0 | 2026-09 |
| [whoop-sync](https://www.npmjs.com/package/@armsteadj1/whoop-sync) | npm package that syncs WHOOP workouts, sleep and cycles into a local SQLite database. | WHOOP 4.0, WHOOP 5.0 | unknown |  |  |

## Health stores

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [react-native-fitness](https://github.com/OvalMoney/react-native-fitness) (quiet) | React Native module for Apple HealthKit and Google Fit. | Apple Watch, Android | MIT | 362 | 2022-01 |
| [react-native-apple-healthkit](https://github.com/GregWilson/react-native-apple-healthkit) (quiet) | React Native bridge module that reads Apple HealthKit data on iOS. |  | MIT | 177 | 2017-10 |
| [rn-fitness-tracker](https://github.com/kilohealth/rn-fitness-tracker) (quiet) | React Native module for Google Fit and Apple HealthKit. | Apple Watch, Android | MIT | 126 | 2024-05 |
| [HealthKit-Swift](https://github.com/Darktt/HealthKit-Swift) (quiet) | Swift sample code for reading Apple HealthKit data. |  | unknown | 119 | 2020-03 |
| [@perfood/capacitor-healthkit](https://github.com/perfood/capacitor-healthkit) | Capacitor plugin that reads and writes data in Apple Health. |  | MIT | 87 | 2025-02 |
| [nativescript-health-data](https://github.com/nativescript-community/nativescript-health-data) | NativeScript plugin for HealthKit and Google Fit. | Apple Watch, Android | Apache-2.0 | 49 | 2026-11 |
| [react-native-healthql](https://github.com/glisom/HealthQL) | SQL-like query language for reading Apple HealthKit data in React Native. |  | MIT | 48 | 2026-02 |
| [apple-health](https://github.com/EvanBacon/apple-health) | HealthKit bindings for Expo that read and write a phone's Apple Health data. | Apple Watch | MIT | 43 | 2026-05 |
| [health-data-to-lynx](https://github.com/PrimoPan/HealthDatatoLynx) | Lynx health SDK with adapters for Apple HealthKit, Huawei Health and Xiaomi Health that returns typed health snapshots. | Huawei, Xiaomi | MIT | 28 | 2026-03 |
| [WorkoutExporter](https://github.com/WorkoutExporter/WorkoutExporter) (quiet) | Exports Apple Watch workouts into files that can be shared. | Apple Watch | MIT | 28 | 2019-08 |
| [capacitor-google-fit](https://github.com/perfood/capacitor-google-fit) (quiet) | Capacitor plugin for reading and writing Google Fit data on Android. | Google Fit | MIT | 23 | 2023-11 |
| [react-native-health-link](https://github.com/xmartlabs/react-native-health-link) | Common interface over react-native-health and react-native-health-connect for reading health data on iOS and Android. |  | MIT | 21 | 2025-12 |
| [react-native-nitro-healthkit](https://github.com/N0ku/react-native-nitro-healthkit) | React Native Nitro module with one TypeScript API over HealthKit and Health Connect. | Apple Watch, Android | MIT | 19 | 2026-06 |
| [Plugin.Maui.Health](https://github.com/0xc3u/Plugin.Maui.Health) | .NET MAUI plugin reading and writing HealthKit and Health Connect data. | Apple Watch, Android | MIT | 15 | 2026-11 |
| [@mbdayo/react-native-health-kits](https://github.com/dayaki/react-native-health-kits) | Unified React Native interface for reading steps and health data from Health Connect and HealthKit. | steps | MIT | 11 | 2026-08 |
| [health-and-exercise-app](https://github.com/erayfazilordanuc/health-and-exercise-app) | Patient-focused mobile app with live Health Connect and HealthKit tracking. | Android, Apple Watch | MIT | 9 | 2026-09 |
| [rn-apple-healthkit-healthrecords](https://github.com/calebmackdavenport/rn-apple-healthkit-healthrecords) (quiet) | React Native package for reading Apple HealthKit data, including health records. |  | MIT | 7 | 2019-06 |
| [health_fit](https://github.com/AfriwanAhda/health_fit) | Flutter plugin that reads and writes health data in Apple HealthKit and Google Fit. | Apple Health, Google Fit | MIT | 5 | 2026-03 |
| [mhealthdata](https://github.com/timpyrkov/mhealthdata) | Parsers for data exported from mobile and wearable health apps. |  | MIT | 5 | 2026-12 |
| [rn-healthkit](https://github.com/ErlichChen/react-native-healthkit) (quiet) | React Native HealthKit module that reads and saves health data on iOS. |  | ISC | 5 | 2018-11 |
| [@kayzmann/expo-healthkit](https://github.com/Kayz-mann/expo-healthkit) | Expo module that reads over 50 health metrics from Apple HealthKit, built with Swift and TypeScript. |  | MIT | 3 | 2026-10 |
| [pulsecommit](https://github.com/gaiverrr/pulsecommit) | iOS app that exports Apple Health data to a user's own GitHub repo or Telegram chat, with no backend. |  | MIT | 1 | 2026-12 |
| [apple-health-rust](https://crates.io/crates/apple-health-rust) | Streaming converter from an Apple Health export.xml file into SQLite, with Node and Python bindings. | Apple Health | MIT |  |  |
| [Cairn](https://f-droid.org/packages/com.luminaapps.cairn) | Reads Apple Health or Health Connect and saves the data as Open mHealth JSON files in the user's own Nextcloud. |  | MIT |  |  |
| [leptoskit_plugin_health](https://crates.io/crates/leptoskit_plugin_health) | Reads heart rate, sleep and steps from Health Connect and HealthKit in LeptosKit apps. | heart-rate, sleep, steps | Unlicense |  |  |
| [objc2-health-kit](https://crates.io/crates/objc2-health-kit) | Rust bindings to Apple's HealthKit framework. | Apple Health | Zlib OR Apache-2.0 OR MIT |  |  |
| [tauri-plugin-health](https://crates.io/crates/tauri-plugin-health) | Tauri 2 plugin reading activity, sleep, heart-rate and workouts from Apple HealthKit and Health Connect. | heart-rate, sleep, activity | MIT |  |  |
| [tauri-plugin-healthkit](https://crates.io/crates/tauri-plugin-healthkit) | Tauri plugin reading health data from Apple HealthKit on iOS and Health Connect on Android. |  | MIT OR Apache-2.0 |  |  |
| [waterkit-health](https://crates.io/crates/waterkit-health) | Cross-platform Rust access to HealthKit and Health Connect health data. |  | MIT OR Apache-2.0 |  |  |

## Strava

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [stravalib](https://github.com/stravalib/stravalib) | Python client for the Strava v3 API. | Garmin watches, Wahoo ELEMNT | Apache-2.0 | 1k | 2026-12 |
| [node-strava-v3](https://github.com/node-strava/node-strava-v3) | Node.js wrapper for the Strava v3 API. | Garmin watches | MIT | 378 | 2026-09 |
| [go.strava](https://github.com/strava/go.strava) (archived) | Go client library for the Strava v3 API. | Garmin watches | unknown | 282 | 2023-01 |
| [sauce4strava](https://github.com/SauceLLC/sauce4strava) | Browser add-on that adds analysis such as cadence to a user's Strava activities. | activity | MIT | 278 | 2026-11 |
| [StravaPHP](https://github.com/basvandorst/StravaPHP) | PHP client for the Strava API with OAuth. | Garmin watches | MIT | 189 | 2025-09 |
| [Strava-local-heatmap](https://github.com/remisalmon/Strava-local-heatmap) (quiet) | Python script generating a high-resolution heatmap from Strava GPX files. | Strava | MIT | 183 | 2024-02 |
| [rStrava](https://github.com/fawda123/rStrava) | R functions for Strava's v3 API. | Garmin watches | unknown | 167 | 2026-07 |
| [strava PHP API client](https://github.com/iamstuartwilson/strava) (quiet) | PHP class wrapping the Strava v3 API. |  | MIT | 123 | 2020-09 |
| [strava-ruby-client](https://github.com/dblock/strava-ruby-client) | Ruby client for the Strava v3 API. | Garmin watches | MIT | 113 | 2026-12 |
| [StravaSwift](https://github.com/mpclarkson/StravaSwift) | Swift wrapper for the Strava v3 API. | Garmin watches | MIT | 111 | 2025-02 |
| [strava-offline](https://github.com/liskin/strava-offline) | Keeps a local mirror of a user's Strava activities as GPX tracks for later analysis. | activity, gps | MIT | 101 | 2026-11 |
| [javastravav3api](https://github.com/danshannon/javastravav3api) (quiet) | Java implementation of the Strava v3 API. | Garmin watches | unknown | 87 | 2022-03 |
| [laravel-strava](https://github.com/RichieMcMullen/laravel-strava) | Laravel package for reading Strava athlete and activity data. | Strava | MIT | 74 | 2026-03 |
| [StravaKit](https://github.com/StravaKit/StravaKit) (quiet) | Swift client library for the Strava API. |  | MIT | 61 | 2022-07 |
| [strava-home-runs](https://github.com/AlFontal/strava-home-runs) | Animates every run or activity that started within a radius of one place as a 3D Blender video, from Strava and GPX data. | gps | MIT | 57 | 2026-11 |
| [strava-box](https://github.com/JohnPhamous/strava-box) (quiet) | Updates a GitHub gist with a person's year-to-date Strava exercise totals. | activity | ISC | 55 | 2022-06 |
| [MMM-Strava](https://github.com/ianperrin/MMM-Strava) | MagicMirror display module showing a person's Strava data. | Strava | MIT | 52 | 2026-02 |
| [strava-backup](https://github.com/pR0Ps/strava-backup) | Downloads a person's own Strava data for backup. | Strava | unknown | 50 | 2026-03 |
| [stravalyse](https://github.com/felixvanoost/stravalyse) | Python tool to analyse and visualise Strava activity data. | Strava | MIT | 50 | 2026-05 |
| [strava](https://github.com/slashdotdash/strava) (quiet) | Elixir wrapper for the Strava v3 API. | Garmin watches | MIT | 49 | 2024-05 |
| [ha-strava-automation](https://github.com/ayn/ha-strava-automation) | Home Assistant integration (HACS default) driven by Strava webhooks. | Garmin watches | MIT | 0 | 2026-11 |
| [Athlytics](https://cran.r-project.org/package=Athlytics) | R package for offline analysis of endurance training data exported from Strava, with workload indicators. | Strava | MIT |  |  |
| [rStrava](https://cran.r-project.org/package=rStrava) | R client for the Strava v3 API. | Strava | CC0-1.0 |  |  |
| [strava](https://crates.io/crates/strava) | Rust client for the Strava API v3. | Strava | MPL-2.0 |  |  |
| [strava-client-rs](https://crates.io/crates/strava-client-rs) | Rust library for the Strava API. | Strava | MIT |  |  |
| [strava-data](https://crates.io/crates/strava-data) | Rust bindings for the Strava data API. | Strava | MIT OR Apache-2.0 |  |  |
| [strava-wrapper](https://crates.io/crates/strava-wrapper) | Async Rust wrapper for the Strava API. | Strava | MIT |  |  |
| [strava_client](https://crates.io/crates/strava_client) | Client library for the Strava API. | Strava | MIT OR Apache-2.0 |  |  |

## Withings

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [withings-sync](https://github.com/jaroslawhartman/withings-sync) | Syncs Withings weight and body composition to Garmin Connect and TrainerRoad. | Withings Body+, Withings Body Scan, Withings | MIT | 705 | 2026-12 |
| [Withings2Garmin](https://github.com/sodelalbert/Withings2Garmin) | Syncs Withings weight data to Garmin Connect. | Withings, Garmin | unknown | 116 | 2025-08 |
| [python_withings_api](https://github.com/vangorra/python_withings_api) (quiet) | Python library for the Withings Health API. | Withings ScanWatch, Withings Body+, Withings | MIT | 112 | 2022-04 |
| [python-withings](https://github.com/maximebf/python-withings) (quiet) | Older Python library for the Withings API. | Withings Body+ | MIT | 82 | 2019-10 |
| [withings-gpx](https://github.com/vertongen/withings-gpx) (quiet) | Exports Withings activities as GPX. | Withings ScanWatch, Withings | CC0-1.0 | 33 | 2023-01 |
| [nokiahealth](https://github.com/jrmycanady/nokiahealth) (quiet) | Go library for the Nokia Health (Withings) API. | Withings Body+, Withings | MIT | 17 | 2019-01 |
| [php-withings](https://github.com/Zn4rK/php-withings) (quiet) | PHP client for the Withings body metrics API. | Withings Body+ | unknown | 17 | 2017-09 |
| [python-withings](https://github.com/joostlek/python-withings) | Async Python library for the Withings API (aiowithings), used by Home Assistant. | Withings ScanWatch, Withings Body+ | MIT | 11 | 2026-12 |
| [rwithings](https://github.com/mathesong/rwithings) | R tools for querying the Withings API. | Withings ScanWatch, Withings Body+ | unknown | 11 | 2025-09 |
| [withings-lib](https://github.com/amida-tech/withings-lib) (archived) | Node.js library for the Withings API. | Withings | Apache-2.0 | 10 | 2016-07 |
| [withings-exporter](https://github.com/issyl0/withings-exporter) (archived) | Prometheus exporter for Withings scale data. | Withings Body+ | MIT | 8 | 2023-02 |
| [withings-sdk](https://github.com/paulosman/withings-sdk) (quiet) | Ruby gem for the Withings API. | Withings Body+ | MIT | 8 | 2016-01 |
| [ioBroker.withings](https://github.com/TA2k/ioBroker.withings) | ioBroker adapter for Withings data. | Withings ScanWatch, Withings Body+ | MIT | 7 | 2026-02 |
| [scalebridge-sync](https://github.com/ulfdalen/scalebridge-sync) | Self-hosted Withings-to-Garmin weight sync as one Go binary. | Withings Body+ | MIT | 6 | 2026-10 |
| [sync-withings2garmin](https://github.com/jeanpch/sync-withings2garmin) | Syncs Withings scale weigh-ins and body composition to Garmin Connect via GitHub. | Withings | MIT | 6 | 2026-12 |
| [withings-go](https://github.com/zono-dev/withings-go) (quiet) | Unofficial Go client for the Withings API. | Withings Body+ | Apache-2.0 | 6 | 2021-09 |
| [withings-oauth2](https://github.com/mpicciolli/withings-oauth2) (quiet) | Node.js client for the Withings API with OAuth 2 sign-in. | Withings | ISC | 6 | 2022-03 |
| [Withings.NET](https://github.com/antarr/Withings.NET) | .NET wrapper for the Withings Health Data API. | Withings Body+ | MIT | 6 | 2026-05 |
| [withoutings](https://github.com/roessland/withoutings) | Web app that gives Withings device owners access to their health data, including sleep tracking. | Withings | unknown | 6 | 2026-05 |
| [withings-influxdb2](https://github.com/dbsqp/withings-influxdb2) | Docker image that pushes Withings API data into InfluxDB 2. | Withings Body+, Withings ScanWatch, Withings | MIT | 5 | 2026-02 |
| [withings-request](https://github.com/tellnes/withings-request) (quiet) | Request helper for the Withings API. | Withings | MIT | 5 | 2014-09 |
| [docker-withings-sync](https://github.com/maruina/docker-withings-sync) | Docker image that packages withings-sync to move Withings data to Garmin Connect. | Withings, Garmin | MIT | 4 | 2026-11 |
| [withings-node-oauth2](https://github.com/desirekaleba/withings-node-oauth2) | Node.js OAuth 2.0 client library for the Withings API. | Withings | MIT | 3 | 2026-10 |
| [withings-rs](https://github.com/qgriffith/withings-rs) | Rust client for the Withings API. | Withings Body+ | MIT | 2 | 2025-03 |
| [Home Assistant Withings](https://www.home-assistant.io/integrations/withings) | Home Assistant's built-in Withings integration (cloud API, webhooks). | Withings ScanWatch, Withings Body+, Withings Sleep Analyzer, Withings BPM Connect, Withings | Apache-2.0 |  |  |
| [IDERHA Withings API integration](https://zenodo.org/doi/10.5281/zenodo.15789448) | Withings OAuth and API client files used for remote patient monitoring in the IDERHA project. | Withings | GPL-3.0 |  |  |
| [withings-cli](https://crates.io/crates/withings-cli) | Command-line client for the Withings API covering body measurements, activity, sleep and workouts. | Withings | MIT OR Apache-2.0 |  |  |
| [withings-rs](https://crates.io/crates/withings-rs) | Rust client library for the Withings API. | Withings | MIT |  |  |

## Samsung

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [rn-samsung-health](https://github.com/GaneshSinghPapola/rn-samsung-health) (quiet) | React Native module that reads Samsung Health through the older Samsung Health Android SDK. | Galaxy Watch | Unlicense | 36 | 2021-02 |
| [gpxmaker](https://github.com/shaderzz/gpxmaker) (quiet) | Converts Samsung Health JSON exercise files to GPX. | Galaxy Watch | unknown | 31 | 2020-11 |
| [Samsung-Health-API](https://github.com/klangenk/Samsung-Health-API) (quiet) | Old proxy app that exposed your Samsung Health data to other platforms. | Galaxy Watch | unknown | 23 | 2017-07 |
| [SamsungHealthForXamarin](https://github.com/etheriau/SamsungHealthForXamarin) (quiet) | Xamarin bindings for the Samsung Health SDK. | Galaxy Watch | Apache-2.0 | 11 | 2020-05 |
| [health-csv-importer-samsung](https://github.com/lionheart/health-csv-importer-samsung) | Imports Samsung Health exports into Apple Health via Health CSV Importer. | Galaxy Watch | unknown | 7 | 2026-01 |
| [Samsung_Health_revamp](https://github.com/MargotMarchais/Samsung_Health_revamp) (quiet) | Python analysis of six years of Samsung Health pedometer data combined with location history. | Samsung Health | unknown | 7 | 2024-05 |
| [shealth2tcx](https://github.com/peje66/shealth2tcx) (quiet) | Converts exported S Health exercises to TCX. | Galaxy Watch | MIT | 6 | 2016-04 |
| [shealth_to_gpx](https://github.com/DrA1ex/shealth_to_gpx) (quiet) | Converts Samsung Health exercises to GPX. | Galaxy Watch | MPL-2.0 | 5 | 2020-05 |
| [rn-samsung-health-data-api](https://github.com/cjae/rn-samsung-health-data-api) | React Native wrapper for the Samsung Health Data SDK. | Galaxy Watch4, Galaxy Ring | MIT | 4 | 2025-04 |
| [samsung-health-sdk](https://github.com/Devasy/samsung-health-sdk) | Python package that parses Samsung Health exports into data frames. | Galaxy Watch, Galaxy Ring | MIT | 4 | 2026-04 |
| [samsung_health_reporter](https://github.com/kvs-coder/samsung_health_reporter) | Flutter wrapper that reads, writes and observes Samsung Health data through the Samsung Health Data SDK. | Galaxy Watch4, Galaxy Ring | MIT | 4 | 2026-10 |
| [samsunghealthR](https://github.com/scottmmjackson/samsunghealthR) (quiet) | R functions that load a Samsung Health data export. | Galaxy Watch | unknown | 4 | 2020-01 |
| [samsung-health-to-garmin](https://github.com/joaoruimatos/samsung-health-to-garmin) | Converts Samsung Health exports into Garmin FIT files and Garmin-style activity CSVs. | Galaxy Watch | GPL-3.0 | 3 | 2026-08 |
| [samsung-health-export](https://github.com/v-2841/samsung-health-export) | Turns a Samsung Health export into a single self-describing JSON file with no dependencies. | Galaxy Watch, Galaxy Ring | MIT | 1 | 2026-10 |
| [samsung-health-ha-bridge](https://github.com/KruseLuds/samsung-health-ha-bridge) | Tools for bridging Samsung watch and phone health data into Home Assistant. | Galaxy Watch | MIT | 1 | 2026-11 |
| [sHealthParser](https://github.com/bfaure/sHealthParser) (quiet) | Python helpers for parsing S Health data exports. | Galaxy Watch | unknown | 1 | 2016-08 |
| [samsung-health-export](https://github.com/theperfectpunk/samsung-health-export) | Android app that extracts Samsung Health workouts to CSV with GPS, speed, pace and heart rate. | Galaxy Watch | unknown | 0 | 2026-09 |

## Polar

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [accesslink-example-python](https://github.com/polarofficial/accesslink-example-python) | Polar's own example Python app for the AccessLink API. | Polar watches | MIT | 177 | 2025-02 |
| [bipolar](https://github.com/pcolby/bipolar) | Frees data from Polar FlowSync to TCX, GPX and HRM files. | Polar | GPL-3.0 | 113 | 2025-10 |
| [polar-flow-export](https://github.com/gabrielreid/polar-flow-export) (quiet) | Command-line tool that bulk-exports TCX files from Polar Flow. | Polar watches | Apache-2.0 | 45 | 2023-10 |
| [hass-polar](https://github.com/Aohzan/hass-polar) | Home Assistant integration (HACS default) for Polar AccessLink data. | Polar watches, Polar | Apache-2.0 | 24 | 2026-12 |
| [polar](https://github.com/Rexios80/polar) | Dart and Flutter wrapper for the Polar BLE SDK. | Polar H10, Polar Verity Sense | BSD-3-Clause | 22 | 2026-12 |
| [polar-flow-export](https://github.com/asib/polar-flow-export) (archived) | Exports training sessions from Polar Flow. | Polar watches | unknown | 13 | 2023-05 |
| [flow-client](https://github.com/campbellr/flow-client) (archived) | Python client library for Polar Flow. | Polar watches | Apache-2.0 | 9 | 2021-02 |
| [polar-flow-export](https://github.com/scanban/polar-flow-export) (quiet) | Rust utility that exports training sessions from the Polar Flow website. | Polar watches | MIT | 6 | 2019-08 |
| [polarbeer](https://github.com/roessland/polarbeer) (quiet) | Polar AccessLink API client. | Polar watches | unknown | 5 | 2019-05 |
| [capacitor-polar-sdk](https://github.com/antenucci96/capacitor-polar-sdk) | Capacitor (Ionic) plugin wrapping the Polar SDK. | Polar H10 | unknown | 3 | 2026-05 |
| [oauth2-polar-open-accesslink](https://github.com/Runalyze/oauth2-polar-open-accesslink) (quiet) | PHP OAuth2 provider for Polar AccessLink. | Polar watches | MIT | 3 | 2020-07 |
| [polar-flow](https://github.com/StuMason/polar-flow) | Async Python client covering the full Polar AccessLink v3 API. | Polar watches, Polar | MIT | 3 | 2026-11 |
| [react-native-polar-bridge](https://github.com/omatt/react-native-polar-bridge) | React Native wrapper for the Polar BLE SDK. | Polar H10, Polar Verity Sense | MIT | 2 | 2026-12 |

## Scales

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [SmartScaleConnect](https://github.com/AlexxIT/SmartScaleConnect) | Moves smart-scale data between Garmin, Home Assistant, Mi Fitness, My TANITA, Picooc, Zepp Life and files. | Tanita scales, Xiaomi Mi Scale, Picooc scales, Xiaomi scales, Garmin | MIT | 171 | 2025-12 |
| [hass-renpho](https://github.com/neilzilla/hass-renpho) | Home Assistant integration fetching weight from the Renpho cloud. | Renpho scales | unknown | 85 | 2026-06 |
| [openScale-sync](https://github.com/oliexdev/openScale-sync) | Syncs openScale measurements to external services. | Bluetooth scales | GPL-3.0 | 74 | 2026-12 |
| [yunmai-data-extract](https://github.com/conoro/yunmai-data-extract) | Extracts your data from the Yunmai scales cloud API. | Yunmai scales | MIT | 34 | 2026-02 |
| [RenphoGarminSync-CLI](https://github.com/forkerer/RenphoGarminSync-CLI) | CLI that syncs Renpho scale data to Garmin Connect. | Renpho scales | GPL-3.0 | 23 | 2026-11 |
| [renpho-api](https://github.com/danvaneijck/renpho-api) | Python client for Renpho's cloud health data. | Renpho scales | unknown | 20 | 2026-12 |
| [eufylife-api-hacs](https://github.com/m4ary/eufylife-api-hacs) | Home Assistant integration for EufyLife cloud scale data. | Eufy scales | MIT | 14 | 2026-09 |
| [tanita-chart](https://github.com/guzu/tanita-chart) (quiet) | Charts data exported from Tanita scales. | Tanita BC-601 | unknown | 14 | 2015-04 |
| [Fitbit-HealthKit](https://github.com/justinmfischer/Fitbit-HealthKit) (quiet) | iOS app that bulk-imports Fitbit Aira scale CSV weight, BMI and body-fat readings into HealthKit. | Fitbit Aira scale | MIT | 12 | 2019-07 |
| [feelfit](https://github.com/Sanji78/feelfit) | Home Assistant integration (HACS default) fetching Feelfit scale body composition. | Feelfit scales | MIT | 7 | 2026-11 |
| [HA-Fitdays](https://github.com/AboveColin/HA-Fitdays) | Home Assistant integration (HACS default) pulling Fitdays/ICOMON scale body composition from the cloud. | Fitdays scales | MIT | 6 | 2026-12 |
| [tuya_body_fat_scale](https://github.com/Korkuttum/tuya_body_fat_scale) | Home Assistant integration (HACS default) for Tuya body-fat scales. | Tuya scales | MIT | 6 | 2026-11 |
| [ha-renpho-health](https://github.com/DiscountDarcy/ha-renpho-health) | Home Assistant integration (HACS default) for Renpho Health data. | Renpho scales | MIT | 1 | 2026-08 |

## Health Connect

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [expo-healthkit](https://github.com/appeeky/expo-healthkit) | Expo module for Apple HealthKit and Android Health Connect with one API. | Apple Watch, Android | unknown | 113 | 2026-10 |
| [VitalSlayer](https://github.com/P8-QS/VitalSlayer) | Unity dungeon-crawler game that turns Health Connect health data into gameplay on Android. |  | MIT | 13 | 2025-05 |
| [OHSync](https://github.com/bqj6666/OHSync) | Syncs OPPO Health data into Android Health Connect. | OPPO Watch | MIT | 10 | 2026-11 |
| [@ohos-ports/react-native-health-connect](https://github.com/ohos-ports/ohos-ports) | React Native library for reading and writing Android Health Connect records. |  | MIT | 6 | 2026-12 |
| [ReactNative-Health-Connect](https://github.com/Haider-Mukhtar/ReactNative-Health-Connect) | Expo React Native app that reads Google Health Connect data on Android. |  | MIT | 6 | 2025-10 |
| [Aidelle](https://github.com/MokhtarOuardi/Aidelle) | Personal AI nurse app connected to Health Connect data. | Android | unknown | 5 | 2026-04 |
| [health-data-relay](https://github.com/Ali-Sdg90/health-data-relay) | Android app that summarises Health Connect data and backs it up to Google Drive. | Android | Apache-2.0 | 5 | 2026-11 |
| [Aero](https://github.com/dilan012345/Aero) | Android app that merges Samsung Health, Google Fit and Strava data through Health Connect and Samsung's API. | Samsung | unknown | 3 | 2026-08 |
| [marginalia](https://github.com/bigdevwhale/marginalia) | Android step-counter game that reads steps from Health Connect and drives a medieval story. | steps | unknown | 3 | 2026-12 |
| [Heartwood](https://f-droid.org/packages/dev.easonhuang.heartwood) | Read-only Android viewer for Health Connect health and fitness data; nothing it shows leaves the device. |  | GPL-3.0 |  |  |
| [OpenVitals](https://f-droid.org/packages/tech.mmarca.openvitals) | Private Android dashboard that reads Health Connect for activity, sleep, heart, body and cycle data, with no cloud. | heart-rate, sleep, activity, cycle | AGPL-3.0 |  |  |
| [Temperance Companion](https://f-droid.org/packages/com.temperance.companion) | Offline bridge that reads Health Connect health and fitness metrics for the Obsidian Temperans habit plugin. |  | MIT |  |  |

## Huawei

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Hitrava](https://github.com/CTHRU/Hitrava) | Converts Huawei Health sport activities from the app's backup or export into TCX for Strava. | Huawei Watch GT, Huawei Band, Huawei, Honor | unknown | 440 | 2026-11 |
| [huawei-health-to-gpx](https://github.com/tommyblue/huawei-health-to-gpx) (quiet) | Converts Huawei Health activities to GPX. | Huawei Watch GT, Huawei Band | MIT | 66 | 2019-04 |
| [hms-health-demo-java](https://github.com/HMS-Core/hms-health-demo-java) (quiet) | Huawei HMS Health demo code for reading fitness and health data. | Huawei | Apache-2.0 | 50 | 2023-11 |
| [hms-health-demo-kotlin](https://github.com/HMS-Core/hms-health-demo-kotlin) (quiet) | Kotlin demo code reading sports and health data from Huawei Health. | Huawei Health | Apache-2.0 | 32 | 2023-11 |
| [HMS-Wearable-Example](https://github.com/ferPrieto/HMS-Wearable-Example) (quiet) | Example companion app using Huawei Health Kit and WearEngine. | Huawei Watch GT | unknown | 26 | 2021-09 |
| [huawei_health](https://github.com/and7ey/huawei_health) | Home Assistant integration reading the Huawei Health cloud for steps, sleep, heart rate and stress. | Huawei Watch GT 5, Huawei Band 9 | MIT | 22 | 2026-10 |
| [HuaweiToGPX](https://github.com/Flaykz/HuaweiToGPX) (archived) | Exports Huawei HiTrack files from a Watch GT to GPX. | Huawei Watch GT | MIT | 20 | 2026-04 |
| [huawei-health-to-health-connect](https://github.com/christianeirich/huawei-health-to-health-connect) | Moves weight and body-fat data from a Huawei Health JSON export into Health Connect. | Huawei scales | MIT | 14 | 2025-06 |
| [gt5-health-monitor](https://github.com/ZaZ712/gt5-health-monitor) | Pipeline that takes Huawei Watch GT 5 data out through Gadgetbridge and Termux for local analysis. | Huawei Watch GT 5 | unknown | 4 | 2026-07 |
| [Huawei Health AstrBot plugin](https://github.com/HuangGuaKnn/astrbot_plugin_Tricy_huawei_health) | AstrBot plugin that pulls Huawei Health web data (sleep, resting heart rate, HRV, stress, weight) into a chatbot. | Huawei Health | MIT | 4 | 2026-11 |
| [aether-health](https://github.com/HyperionOS-dev/aether-health) | Health app that reads Huawei wearable data through Gadgetbridge. | Huawei | AGPL-3.0 | 3 | 2026-10 |
| [huaweistrava](https://gitlab.com/tvequaud/huaweistrava) | Exports TCX workout files for Strava from Huawei and Honor watches. | Huawei Watch GT 2, Honor MagicWatch | unknown |  |  |

## Zepp

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [huami-token](https://github.com/argrento/huami-token) | Script that logs in to Huami/Zepp servers to fetch a watch or band's Bluetooth auth key so open clients can pair. | Amazfit Bip, Amazfit GTR, Xiaomi Mi Band 5, Xiaomi Mi Band 6, Amazfit Helio Ring, Amazfit and 3 more | MIT | 461 | 2026-11 |
| [ZeppBridge](https://github.com/lingcang728/ZeppBridge) | Copies Zepp and Amazfit health records to your own computer and charts them. | Amazfit GTR 4, Amazfit Balance, Amazfit Helio Ring, Amazfit | MIT | 298 | 2026-12 |
| [Mi-Fit-and-Zepp-workout-exporter](https://github.com/rolandsz/Mi-Fit-and-Zepp-workout-exporter) | Python script that exports workouts with GPS and heart rate from the Mi Fit and Zepp cloud. | Amazfit Bip, Xiaomi Mi Band 6, Amazfit GTR | MIT | 220 | 2025-09 |
| [ha-zepp](https://github.com/ga2mer/ha-zepp) (quiet) | Home Assistant companion app for Zepp OS devices. | Amazfit GTR 4 | unknown | 128 | 2024-02 |
| [zepp2hass](https://github.com/davidepalleschi/zepp2hass) | Home Assistant integration (HACS default) fed by a Zepp OS watch app. | Amazfit GTR 4, Amazfit Balance, Amazfit | MIT | 67 | 2026-08 |
| [zepp-fit-extractor](https://github.com/H3llK33p3r/zepp-fit-extractor) | Kotlin tool that exports Zepp activities as FIT files. | Amazfit GTR 4, Amazfit T-Rex | Apache-2.0 | 33 | 2025-11 |
| [zepp_to_influxdb](https://github.com/bentasker/zepp_to_influxdb) | Pulls data from the Zepp/Huami/Mi Fit API into InfluxDB. | Amazfit Bip, Xiaomi Mi Band 6 | unknown | 15 | 2026-01 |
| [zepp-health-cli](https://github.com/m4ary/zepp-health-cli) | Unofficial CLI that reads personal health data from the Zepp/Huami mobile API. | Amazfit GTR 4, Amazfit Helio Ring | MIT | 11 | 2026-04 |
| [ridge-helio-strap](https://github.com/TheCommishDeuce/ridge-helio-strap) | Light Android app that takes Amazfit Helio Strap data off the Zepp cloud. | Amazfit Helio Strap | AGPL-3.0 | 8 | 2026-12 |
| [MiFitDataExport](https://github.com/mireq/MiFitDataExport) (quiet) | Exports GPX from the Mi Fit app database. | Xiaomi Mi Band 4 | unknown | 6 | 2021-04 |
| [AGPS Helper](https://codeberg.org/citizenserious/agps-helper-android) | Alpha Android app that downloads AGPS files from Zepp-compatible services and hands them to Gadgetbridge. | Amazfit, Zepp OS | unknown |  |  |
| [huafetcher](https://codeberg.org/vanous/huafetcher) | GUI (desktop and Android) around huami-token for fetching Huami device keys. | Amazfit Bip, Xiaomi Mi Band 6, Amazfit, Zepp OS | unknown |  |  |

## Suunto

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [openmoves](https://github.com/bwaldvogel/openmoves) (archived) | Open alternative to the Movescount website for storing Suunto moves. | Suunto Ambit | MIT | 26 | 2023-05 |
| [ha-suunto](https://github.com/MichalZaniewicz/ha-suunto) | Unofficial Home Assistant integration for Suunto sleep, recovery and workouts. | Suunto Race, Suunto Vertical, Suunto | MIT | 23 | 2026-11 |
| [movescount-batch-exporter](https://github.com/alexbr/movescount-batch-exporter) (quiet) | Batch exporter for moves from the retired movescount.com. | Suunto Ambit | unknown | 20 | 2019-01 |
| [suunto-api-wrapper](https://github.com/Marius-Ar/suunto-api-wrapper) | Unofficial typed TypeScript client for the Suunto app's backend API. | Suunto Race, Suunto Vertical | unknown | 20 | 2026-07 |
| [ha-suunto-cards](https://github.com/MichalZaniewicz/ha-suunto-cards) | Lovelace cards for the ha-suunto integration showing workouts, HR zones, sleep and recovery. | Suunto | MIT | 10 | 2026-11 |
| [pyambit](https://github.com/jvtm/pyambit) (quiet) | Python library for Suunto Ambit data files. | Suunto Ambit | ISC | 10 | 2014-08 |
| [SdeToFit](https://github.com/nradov/SdeToFit) | Converts Suunto dive log files to FIT. | Suunto dive computers | LGPL-2.1 | 9 | 2025-11 |
| [SuuntoAnalyzer](https://github.com/isazi/SuuntoAnalyzer) | Analyses Suunto JSON activity files. | Suunto 9, Suunto Race | unknown | 8 | 2026-11 |
| [suuntoapp2gpx](https://github.com/mrvdb/suuntoapp2gpx) (archived) | Converts Suunto app data to GPX. | Suunto 9, Suunto Ambit3 | unknown | 6 | 2025-08 |
| [suunto2python](https://github.com/Snijderfrey/suunto2python) (quiet) | Imports Suunto app JSON exercise files into Python. | Suunto Ambit3 | MIT | 5 | 2021-01 |
| [Movescount](https://github.com/StefSchenkelaars/Movescount) (quiet) | Ruby wrapper for the Movescount API. | Suunto Ambit | MIT | 2 | 2017-03 |

## Xiaomi

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [export2garmin](https://github.com/RobertWojtowicz/export2garmin) | Sends Xiaomi Mi scale and Omron blood-pressure readings to Garmin Connect. | Xiaomi Mi Body Composition Scale 2, Omron cuffs, Xiaomi scales, Omron | GPL-3.0 | 276 | 2026-11 |
| [mi-scale-exporter](https://github.com/lswiderski/mi-scale-exporter) | Mobile app that reads a Mi Body Composition Scale and uploads results to Garmin Connect. | Xiaomi Mi Body Composition Scale 2, Xiaomi Mi scale | Apache-2.0 | 245 | 2026-10 |
| [WebBodyComposition](https://github.com/lswiderski/WebBodyComposition) | Web app that reads a Mi Body Composition Scale and uploads to Garmin Connect. | Xiaomi Mi Body Composition Scale 2, Xiaomi Mi scale | unknown | 90 | 2026-10 |
| [better-mi-fitness-sync](https://github.com/ilyasaftr/better-mi-fitness-sync) | Syncs Mi Fitness (Mi Band, Mi Watch, Redmi Watch) data into Health Connect. | Xiaomi Smart Band 8, Xiaomi Smart Band 9, Redmi Watch 4 | MIT | 77 | 2026-12 |
| [HealthMi](https://github.com/ShawnDiego/HealthMi) | Writes Mi Fitness cloud health data into Apple Health. | Xiaomi Smart Band 9, Xiaomi Watch S3 | Apache-2.0 | 47 | 2026-12 |
| [Mi-Fitness-Sync](https://github.com/kevinkwee/Mi-Fitness-Sync) | Unofficial CLI for Mi Fitness workout data, including re-syncing activities. | Xiaomi Smart Band 8, Redmi Watch 4 | MIT | 23 | 2026-11 |
| [mihealth-api](https://github.com/Aaron-gx/mihealth-api) | Tool that logs in to Xiaomi Mi Fitness, syncs 17 health data types to local SQLite and serves them over HTTP. | Xiaomi Mi Fitness | MIT | 20 | 2026-12 |
| [mifit](https://github.com/Jenwein/mifit) | Unofficial Python SDK and CLI for reading your own Mi Fitness cloud health data. | Xiaomi Smart Band 8, Xiaomi Smart Band 9, Xiaomi Watch S3, Amazfit watches, Xiaomi Smart Band | MIT | 17 | 2026-12 |
| [miband run dashboard](https://github.com/onlyphantom/miband) (quiet) | One-page dashboard that charts runs exported from Mi Fit on a Mi Band. | Mi Band | MIT | 13 | 2022-07 |
| [my-band](https://github.com/matheusdanoite/my-band) | iOS app that syncs Mi Band 10 data into Apple Health. | Xiaomi Smart Band 10 | unknown | 10 | 2026-11 |
| [mi-band-sleep-data-plotter](https://github.com/stephaneseng/mi-band-sleep-data-plotter) (quiet) | Python script that plots sleep data exported from the Mi Fit app. | Mi Band | MIT | 6 | 2022-06 |

## Eight Sleep

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [eight_sleep](https://github.com/lukas-clarke/eight_sleep) | Home Assistant integration using Eight Sleep's newer cloud API for sleep data and control. | Eight Sleep Pod 3, Eight Sleep Pod 4, Eight Sleep Pod 5 | MIT | 265 | 2026-11 |
| [eightsleep-nosub-app](https://github.com/aerotow/eightsleep-nosub-app) (quiet) | Web app to control Eight Sleep mattresses without a subscription. | Eight Sleep Pod 3 | GPL-3.0 | 177 | 2024-09 |
| [eightctl](https://github.com/steipete/eightctl) | Go CLI that fetches Eight Sleep data and controls pods. | Eight Sleep Pod 3, Eight Sleep Pod 4 | MIT | 108 | 2026-11 |
| [pyEight](https://github.com/mezz64/pyEight) (archived) | Older Python library for the Eight Sleep API. | Eight Sleep Pod 2, Eight Sleep Pod 3 | MIT | 65 | 2024-03 |
| [pyEight](https://github.com/lukas-clarke/pyEight) | Python client for Eight Sleep's OAuth2 cloud API. | Eight Sleep Pod 3, Eight Sleep Pod 4 | Apache-2.0 | 20 | 2025-07 |
| [clim8](https://github.com/blacktop/clim8) | Go CLI for controlling Eight Sleep pods. | Eight Sleep Pod 4 | MIT | 10 | 2026-09 |

## Gadgetbridge database

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Mi Band 5 step extraction with R](https://github.com/methodmatters/data_extraction_mi_band_gadgetbridge) (quiet) | R code for pulling Mi Band 5 step counts out of a Gadgetbridge database. | Mi Band 5 | unknown | 5 | 2020-12 |
| [Gadgetbridge-Garmin-Sync](https://github.com/ArnyminerZ/Gadgetbridge-Garmin-Sync) | Copies Gadgetbridge data into Garmin Connect. | heart-rate, steps, activity | unknown | 2 | 2025-02 |
| [gadgetbridge-influxdb-exporter](https://github.com/fspv/gadgetbridge-influxdb-exporter) | Automates exporting Gadgetbridge data into InfluxDB for charts. |  | unknown | 1 | 2026-04 |
| [gadgetbridge-to-json](https://github.com/robin13/gadgetbridge-to-json) (quiet) | Converts a Gadgetbridge SQLite database into JSON documents. |  | unknown | 1 | 2017-03 |
| [gadgetbridge2mqtt](https://github.com/jdschi/gadgetbridge2mqtt) | Docker container that publishes Gadgetbridge database data to MQTT. |  | Apache-2.0 | 1 | 2025-09 |
| [mibandsync](https://github.com/matyasmatta/mibandsync) (quiet) | Simple analysis of Mi Band data exported from Gadgetbridge as SQLite. | Mi Band | MIT | 1 | 2023-09 |

## COROS

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [coros-api](https://github.com/xballoy/coros-api) | Bulk-exports COROS activities to FIT through the Training Hub's web API. | Coros Pace 3, Coros Apex 2 | MIT | 66 | 2026-12 |
| [Coros-Training-Hub-Exporter](https://github.com/futoshita/Coros-Training-Hub-Exporter) (quiet) | Exports COROS Training Hub activities and calendar. | Coros watches | MIT | 23 | 2023-07 |
| [coros-connect](https://github.com/NYT87/coros-connect) | Node library for COROS Training Hub's non-public web API. | Coros watches | MIT | 16 | 2026-05 |
| [coros_data_extractor](https://github.com/gandroz/coros_data_extractor) | Extracts activity data from COROS Training Hub for analysis. | Coros watches | MIT | 13 | 2025-12 |
| [Laps](https://github.com/coderang-gk/Laps) | Open Android companion for COROS runners showing training and recovery metrics. | Coros watches | MIT | 9 | 2026-10 |

## Ultrahuman

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [ultrahuman_dashboard](https://github.com/hareshsuppiah/ultrahuman_dashboard) | Local Python dashboard for exploring Ultrahuman ring data. | Ultrahuman Ring Air, Ultrahuman Ring | MIT | 8 | 2026-09 |
| [Ultrahuman](https://github.com/anant-j/Ultrahuman) | Home Assistant integration (HACS default list) exposing key Ultrahuman ring metrics. | Ultrahuman Ring Air | unknown | 1 | 2026-02 |
| [ultrahuman-api-poller](https://github.com/shadowandy/ultrahuman-api-poller) | Python poller that fetches Ultrahuman API metrics on a schedule. | Ultrahuman Ring Air | unknown | 1 | 2025-02 |
| [ultrahuman_api_client](https://github.com/bueckerlars/ultrahuman_api_client) | Python client for the Ultrahuman Partner API. | Ultrahuman Ring Air | MIT | 1 | 2026-01 |
| [ioBroker.ultrahuman](https://github.com/SmarterPapa/ioBroker.ultrahuman) | ioBroker adapter for Ultrahuman ring sleep, heart rate, HRV, SpO2, temperature and activity. | Ultrahuman Ring Air | MIT | 0 | 2026-12 |

## Auth keys

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Xiaomi Cloud Tokens Extractor](https://github.com/PiotrMachowski/Xiaomi-cloud-tokens-extractor) | Pulls device tokens and BLE encryption keys for all devices on a Xiaomi cloud account, which newer Xiaomi wearables need for Gadgetbridge. | Xiaomi | MIT | 5k | 2025-11 |
| [WatchAuthenticator](https://github.com/dakhnod/WatchAuthenticator) | Android app that fetches the shared key of Fossil Hybrid HR and similar watches from the vendor account. | Fossil Hybrid HR | unknown | 29 | 2026-03 |
| [Zelp](https://github.com/otaj/zelp) | Android app that signs in to an Amazfit/Zepp account to fetch Gadgetbridge pairing keys, GPS assistance files and firmware. | Amazfit | GPL-3.0, credentialed | 7 | 2026-11 |
| [huami-token](https://codeberg.org/argrento/huami-token) | Python script that logs into Zepp or Xiaomi servers with your own account and prints the Bluetooth key and AGPS files for your Huami devices. | Amazfit, Zepp OS, Mi Band | MIT |  |  |

## Hevy

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [LiftShift](https://github.com/aree6/LiftShift) | Visualises Hevy, Strong and Lyfta workout logs. | Hevy, Strong | unknown | 534 | 2026-11 |
| [hevy2garmin](https://github.com/drkostas/hevy2garmin) | Syncs Hevy strength workouts to Garmin Connect with sets, reps, weights and heart rate. | Hevy, Garmin watches | MIT | 205 | 2026-12 |
| [hevy-api](https://github.com/remuzel/hevy-api) | Python client for the Hevy API. | Hevy | MIT | 32 | 2026-12 |
| [ha-hevy-tracker](https://github.com/DisplacedForest/ha-hevy-tracker) | Home Assistant integration (HACS default) for Hevy workouts. | Hevy | MIT | 25 | 2026-12 |

## Peloton

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [peloton-to-garmin](https://github.com/philosowaffle/peloton-to-garmin) | Converts Peloton workouts to JSON, TCX or FIT and uploads them to Garmin Connect. | Peloton Bike, Peloton Tread | GPL-3.0 | 360 | 2026-04 |
| [peloton-client-library](https://github.com/geudrik/peloton-client-library) (quiet) | Python client for parts of the unofficial Peloton API. | Peloton Bike, Peloton Tread | MIT | 231 | 2020-11 |
| [homeassistant-peloton-sensor](https://github.com/edwork/homeassistant-peloton-sensor) | Home Assistant integration (HACS default) with live Peloton workout sensors. | Peloton Bike | Apache-2.0 | 103 | 2026-12 |
| [pylotoncycle](https://github.com/justmedude/pylotoncycle) | Python library for fetching Peloton workout data. | Peloton Bike, Peloton Tread | BSD-2-Clause | 59 | 2026-07 |

## Emfit

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [emfit](https://github.com/mpc-ucl/emfit) (quiet) | MATLAB code for working with Emfit QS data. | Emfit QS | GPL-3.0 | 30 | 2024-08 |
| [ha-emfitqs](https://github.com/jxlarrea/ha-emfitqs) (quiet) | Home Assistant component (HACS default) reading an Emfit QS sleep tracker on the local network. | Emfit QS | LGPL-3.0 | 21 | 2024-01 |
| [emfit-qs](https://github.com/samuelmr/emfit-qs) (archived) | Unofficial Node client for the Emfit QS cloud. | Emfit QS | ISC | 12 | 2018-10 |

## Sleep as Android

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [HA-SleepAsAndroid](https://github.com/IATkachenko/HA-SleepAsAndroid) | Home Assistant integration (HACS default) for Sleep as Android events. | Wear OS watches | Apache-2.0 | 192 | 2025-09 |
| [py-sleep-influxdb](https://github.com/knowhy/py-sleep-influxdb) (archived) | Parses Sleep as Android CSV exports into InfluxDB. | Wear OS watches | MIT | 10 | 2017-02 |
| [Home Assistant Sleep as Android](https://www.home-assistant.io/integrations/sleep_as_android) | Home Assistant's built-in Sleep as Android integration (webhook). | Wear OS watches | Apache-2.0 |  |  |

## Wahoo

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [ELEMNTViewer](https://github.com/harborsiem/ELEMNTViewer) | Windows viewer for Wahoo ELEMNT ride files. | Wahoo ELEMNT | MIT | 14 | 2026-12 |
| [hawahooligan](https://github.com/mrebbert/hawahooligan) | Home Assistant integration that imports cycling workouts from the Wahoo Cloud API. | Wahoo ELEMNT, Wahoo KICKR | MIT | 4 | 2026-11 |
| [wahoo_cloud_client](https://github.com/reddiyo-os/wahoo_cloud_client) (quiet) | Go client for the Wahoo Cloud API. | Wahoo ELEMNT | MIT | 3 | 2021-04 |

## Zwift

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [zwift-mobile-api](https://github.com/Ogadai/zwift-mobile-api) (quiet) | JavaScript client for the Zwift mobile API. | Zwift | MIT | 122 | 2023-02 |
| [zwift_hass](https://github.com/snicker/zwift_hass) | Home Assistant sensor integration (HACS default) for Zwift riders. | Zwift | unknown | 79 | 2026-07 |
| [zwift-client](https://github.com/jsmits/zwift-client) | Python client for the Zwift mobile API. | Zwift | MIT | 62 | 2026-04 |

## Kardia

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [atc2json](https://github.com/alivecor/atc2json) | AliveCor's converter from its ATC ECG file format to JSON. | Kardia Mobile | unknown | 4 | 2025-03 |
| [kardiamobile-1l-ecg-convert-pdf-to-edf-python](https://github.com/joelparkerhenderson/kardiamobile-1l-ecg-convert-pdf-to-edf-python) | Converts KardiaMobile single-lead ECG PDF exports into EDF signal files. | Kardia Mobile, KardiaMobile | unknown | 3 | 2026-02 |

## Sleep Number

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [sleepyq](https://github.com/technicalpickles/sleepyq) (quiet) | Python client for the SleepIQ API. | Sleep Number 360 | unknown | 44 | 2021-04 |
| [Home Assistant SleepIQ](https://www.home-assistant.io/integrations/sleepiq) | Home Assistant's built-in SleepIQ integration for Sleep Number beds (cloud). | Sleep Number 360 | Apache-2.0 |  |  |

## Activity files

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [ts-health](https://github.com/stacksjs/ts-health) | TypeScript library for health, fitness and smartwatch data from Apple Health and Fitbit. | Apple Watch, Fitbit | MIT | 5 | 2026-12 |

## Apple Health export

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Apple Health Data Pipeline](https://github.com/messeb/py-apple-health-data-pipeline) | Turns an Apple Health export into tables, an app and forecasts, including a zero-shot run of the Chronos-Bolt pretrained model on resting heart rate and HRV. | Apple Watch, iPhone | MIT | 0 | 2026-10 |

## Beddit

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [beddit-python](https://github.com/giginet/beddit-python) (quiet) | Python client for the Beddit sleep tracker API. | Beddit 3 | MIT | 10 | 2017-02 |

## Biostrap

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [pyostrap](https://github.com/uwmadison-chm/pyostrap) | Python wrapper for the Biostrap API from a university research lab, published on PyPI. | Biostrap | MIT, credentialed | 0 | 2026-09 |

## Datasets

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [pynhanes](https://github.com/timpyrkov/pynhanes) | Python parser and scraper for NHANES, including its accelerometer files. | accelerometer, activity | MIT | 7 | 2026-11 |

## Empatica

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [LOTUS](https://github.com/jack-fogarty/LOTUS) | MATLAB GUI that reads, compiles and analyses raw Empatica EmbracePlus data files. | Empatica EmbracePlus, Empatica E4 | GPL-3.0 | 12 | 2026-09 |

## intervals.icu

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [homeassistant-intervalsicu](https://github.com/jelmer/homeassistant-intervalsicu) | Home Assistant integration (HACS default) for intervals.icu wellness and fitness data. | Garmin watches | Apache-2.0 | 3 | 2026-11 |

## Live heart rate

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [HypeRate-Python](https://gitlab.com/Serpensin/HypeRate-Python) | Python WebSocket client for the HypeRate.io live heart rate API. | heart-rate | unknown |  |  |

## Omron

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [omramin](https://github.com/bugficks/omramin) | Syncs blood pressure and weight from OMRON connect to Garmin Connect. | Omron cuffs, OMRON, Garmin | GPL-2.0 | 57 | 2026-04 |

## Rings

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [ring-health-tracker](https://github.com/jonas-werner/ring-health-tracker) | Self-hosted pipeline from a Colmi R02 through a custom Android app to your own database. | Colmi R02 | MIT | 9 | 2026-04 |

## Sleeptracker

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [ha-tempur-sleeptracker-ai](https://github.com/cantrowitz/ha-tempur-sleeptracker-ai) | Home Assistant integration (HACS default) for Tempur Sleeptracker-AI beds. | Tempur Sleeptracker-AI | MIT | 0 | 2026-11 |

## Strong

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [strong-statistics](https://github.com/DaKheera47/strong-statistics) | Self-hosted analytics for Strong app CSV exports. | Strong | MIT | 27 | 2026-08 |

## TrainingPeaks

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [tp2intervals](https://github.com/freekode/tp2intervals) | Syncs plans between TrainingPeaks, TrainerRoad and intervals.icu. | Garmin watches | GPL-3.0 | 101 | 2026-04 |
