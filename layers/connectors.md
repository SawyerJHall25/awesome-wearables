# AI connectors

MCP servers and other bridges between health data and AI assistants.

704 projects in 40 groups. Generated from [`data/projects/connectors.jsonl`](../data/projects/connectors.jsonl); to add one, see [CONTRIBUTING](../CONTRIBUTING.md). [Back to the index](../README.md).

[Garmin](#garmin) · [Dexcom, Libre and Nightscout](#dexcom-libre-and-nightscout) · [Multi-vendor](#multi-vendor) · [Apple Health](#apple-health) · [COROS](#coros) · [Withings](#withings) · [Zepp, Amazfit and Xiaomi](#zepp-amazfit-and-xiaomi) · [Oura](#oura) · [Strava](#strava) · [WHOOP](#whoop) · [Fitbit and Google Health](#fitbit-and-google-health) · [AI pendants and glasses](#ai-pendants-and-glasses) · [Health Connect](#health-connect) · [Scales and blood pressure](#scales-and-blood-pressure) · [intervals.icu](#intervalsicu) · [TrainingPeaks](#trainingpeaks) · [Huawei](#huawei) · [Polar](#polar) · [EEG and lab instruments](#eeg-and-lab-instruments) · [Samsung Health](#samsung-health) · [CPAP](#cpap) · [Suunto](#suunto) · [Ultrahuman](#ultrahuman) · [Eight Sleep](#eight-sleep) · [Hevy](#hevy) · [Other devices](#other-devices) · [Nutrition](#nutrition) · [Peloton](#peloton) · [Gadgetbridge](#gadgetbridge) · [Runalyze](#runalyze) · [Wahoo](#wahoo) · [Health apps](#health-apps) · [Health record](#health-record) · [Training apps](#training-apps) · [Biostrap / Sensor Bio](#biostrap--sensor-bio) · [iGPSport](#igpsport) · [Training](#training) · [Wellness](#wellness) · [Zepp / Amazfit](#zepp--amazfit) · [Zwift](#zwift)

## Garmin

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [garmin_mcp](https://github.com/Taxuspt/garmin_mcp) | The most widely used Garmin MCP server, with tools for activities, health metrics, sleep and workouts. | Garmin watches, Garmin | MIT | 1.6k | 2026-12 |
| [garmin-connect-mcp](https://github.com/Nicolasvegam/garmin-connect-mcp) | MCP server with 61 Garmin Connect tools for health, fitness and activity data. | Garmin watches, Garmin | unknown | 193 | 2026-11 |
| [garmin-givemydata](https://github.com/nrvim/garmin-givemydata) | Copies Garmin Connect data into a local SQLite database and serves it over MCP. | Garmin watches, Garmin | AGPL-3.0 | 177 | 2026-10 |
| [garmin-ai-coach](https://github.com/leonzzz435/garmin-ai-coach) | Multi-agent system that produces Garmin training analysis and coaching reports with an LLM. | Garmin watches, Garmin | MIT | 158 | 2026-01 |
| [garmin-personal-mcp](https://github.com/Mason-Levyy/garmin-personal-mcp) | MCP server on Garmin's official Personal API for sleep, HRV, Body Battery and activities. | Garmin watches, Garmin | MIT | 91 | 2026-12 |
| [garmin-connect-mcp](https://github.com/eddmann/garmin-connect-mcp) | MCP server for Garmin Connect activities, health metrics, sleep and training analysis. | Garmin watches, Garmin | MIT | 71 | 2026-05 |
| [garth-mcp-server](https://github.com/matin/garth-mcp-server) | Garmin Connect MCP server built on the Garth library. | Garmin watches, Garmin | MIT | 65 | 2026-02 |
| [garmin-connect-plugin-for-dsh](https://github.com/Likenttt/garmin-connect-plugin-for-dsh) | TypeScript Garmin Connect plugin and MCP server with browser-based MFA, built for DeepSeek Harness. | Garmin watches | MIT | 60 | 2026-11 |
| [garmin-personal-mcp](https://github.com/indaco/garmin-personal-mcp) | Read-only MCP server for the official Garmin Connect Personal API, for Claude, Codex and other stdio clients. | Garmin watches, Garmin | MIT | 52 | 2026-12 |
| [garmin-connect-mcp](https://github.com/etweisberg/garmin-connect-mcp) | Garmin Connect MCP server. | Garmin watches, Garmin | unknown | 47 | 2026-07 |
| [garmin-intervals-bridge](https://github.com/futureweb/garmin-intervals-bridge) | Restores data Garmin strips from FIT files sent to Intervals.icu and syncs Garmin wellness data to it. | Garmin | MIT | 45 | 2026-12 |
| [gccli](https://github.com/bpauli/gccli) | Command-line tool for Garmin Connect with JSON output, credential storage and a bundled agent skill. | Garmin watches, Garmin | MIT | 33 | 2026-12 |
| [garmin-workouts-mcp](https://github.com/st3v/garmin-workouts-mcp) | MCP server that uploads, schedules and deletes workouts on Garmin Connect. | Garmin watches | MIT | 29 | 2025-07 |
| [claude-garmin](https://github.com/Jack-Abyss/claude-garmin) | MCP server that brings Garmin Connect data into Claude Desktop for plans and recovery checks. | Garmin watches | MIT | 26 | 2026-09 |
| [garmin-data-export](https://github.com/sirredbeard/garmin-data-export) | Extracts every available Garmin Connect dataset into files an LLM can read. | Garmin watches | Apache-2.0 | 23 | 2026-11 |
| [garminskill](https://github.com/freakyflow/garminskill) | OpenClaw skill that syncs Garmin Connect data into daily markdown summaries for an agent. | Garmin watches | unknown | 19 | 2026-02 |
| [garmin-mcp-app](https://github.com/chenhunghan/garmin-mcp-app) | Garmin MCP app for Claude and ChatGPT that renders interactive charts. | Garmin watches | MIT | 18 | 2026-12 |
| [ai-skill-garmin](https://github.com/dsebastien/ai-skill-garmin) | Agent skill for querying Garmin Connect steps, sleep, HRV, Body Battery and activities in plain language. | Garmin watches | MIT | 16 | 2026-04 |
| [garmin-mcp](https://github.com/davidmosiah/garmin-mcp) | Local MCP server for Garmin Body Battery, HRV, sleep and training data. | Garmin watches, Garmin | MIT | 15 | 2026-12 |
| [prompt-garmin-workout](https://github.com/veelenga/prompt-garmin-workout) | Chrome extension that asks GPT to write workouts into Garmin Connect. | Garmin watches | MIT | 14 | 2026-09 |
| [kaiord](https://github.com/pablo-albaladejo/kaiord) | TypeScript SDK, command-line tool and MCP server that convert workouts and activities between FIT, TCX, ZWO and Garmin formats. | Garmin watches, Garmin, WHOOP | MIT | 13 | 2026-12 |
| [garmin-express bridge to Strava](https://github.com/salomvary/gramin-express) (quiet) | Syncs activities from any Garmin device to Strava. | Garmin | MIT | 12 | 2022-04 |
| [garmin-grafana-mcp-server](https://github.com/ghighi3f/garmin-grafana-mcp-server) | MCP server over the garmin-grafana InfluxDB store, so an agent reads already-synced Garmin data. | Garmin watches, Garmin | MIT | 12 | 2026-06 |
| [Threshold](https://github.com/KareemmSayed/Threshold) | Garmin MCP server on Cloudflare Workers with readiness, HRV, training load and FIT file analysis. | Garmin watches, Garmin | MIT | 12 | 2026-11 |
| [garmer](https://github.com/garrza/garmer) | Garmin data command-line tool meant for OpenClaw agents. | Garmin watches | unknown | 11 | 2026-02 |
| [garmin-documentation-mcp-server](https://github.com/ztuskes/garmin-documentation-mcp-server) | MCP server for offline search of Garmin Connect IQ SDK documentation. | Garmin watches | unknown | 11 | 2025-09 |
| [runspector](https://github.com/edxleon/runspector) | AI running coach that syncs Garmin Connect locally, explains HRV and VO2max and puts workouts on the watch. | Garmin watches, Garmin | MIT | 11 | 2026-12 |
| [fitness-ai-connector](https://github.com/fmp-projects/fitness-ai-connector) | Hosted MCP server on Garmin's partner Health API, so no password is shared. | Garmin watches | MIT | 10 | 2026-11 |
| [garminsynapse](https://github.com/kaivyy/garminsynapse) | Connects Garmin health and training data to agents through MCP and a web dashboard. | Garmin watches | unknown | 10 | 2026-12 |
| [openclaw-coach](https://github.com/sctg-development/openclaw-coach) | OpenClaw endurance-coach plugin backed by a Garmin command-line tool. | Garmin watches | MIT | 10 | 2026-11 |
| [garmin-local-mcp](https://github.com/anup-shesh/garmin-local-mcp) | Local Garmin data warehouse with an analysis MCP server that keeps working when Garmin's API is down. | Garmin watches, Garmin | MIT | 9 | 2026-10 |
| [garmin_mcp](https://github.com/dshvadskiy/garmin_mcp) | Garmin Connect MCP server for activity and workout management. | Garmin watches | unknown | 9 | 2025-03 |
| [garmin-connect-mcp](https://github.com/epodivilov/garmin-connect-mcp) | Garmin Connect MCP server. | Garmin watches | MIT | 8 | 2026-01 |
| [garmin-health-mcp-server](https://github.com/eversonl/garmin-health-mcp-server) | Garmin health MCP server for Claude Desktop and Claude Code. | Garmin watches | MIT | 8 | 2026-01 |
| [garmin-mcp](https://github.com/Bartolome69/garmin-mcp) | Local MCP server that reads Garmin Connect data and builds structured workouts. | Garmin watches, Garmin | MIT | 8 | 2026-12 |
| [ha-garmin-fitness-coach-addon](https://github.com/askb/ha-garmin-fitness-coach-addon) | Home Assistant add-on that syncs Garmin Connect and shows an AI coaching dashboard. | Garmin watches | Apache-2.0 | 8 | 2026-12 |
| [garmin-coach-mcp](https://github.com/fabio983/garmin-coach-mcp) | MCP link between Claude and Garmin Connect for coaching. | Garmin watches | MIT | 7 | 2026-11 |
| [garmin-mcp](https://github.com/Tyler-Irving/garmin-mcp) | MCP server for Garmin sleep, HRV, training load and Body Battery, with an opt-in strength-workout builder. | Garmin watches | MIT | 7 | 2026-08 |
| [garmin-mcp](https://github.com/endurancetools/garmin-mcp) | Unofficial Garmin MCP server for training load, form and HRV readiness that can send workouts to the watch. | Garmin watches | MIT | 7 | 2026-11 |
| [garmin-stats-ai](https://github.com/dandwhelan/garmin-stats-ai) | Self-hosted Claude coach for Garmin data that also reads a Bluetooth smart scale and CGM data. | Garmin watches, Garmin | MIT | 7 | 2026-12 |
| [garmin_mcp](https://github.com/k8sautom8/garmin_mcp) | Garmin MCP server with MFA support that can add weigh-ins and body composition. | Garmin watches | MIT | 7 | 2025-11 |
| [go-garmin](https://github.com/llehouerou/go-garmin) | Go client library and command-line tool for Garmin Connect with an MCP server. | Garmin watches | unknown | 7 | 2026-02 |
| [fitlek](https://github.com/sesh/fitlek) (quiet) | Adds a randomised workout to Garmin Connect. | Garmin | unknown | 6 | 2024-02 |
| [garmin-cn-mcp](https://github.com/xinyuxinyuxintaihaohao/garmin-cn-mcp) | MCP server for Garmin Connect China accounts (Chinese README). | Garmin watches | MIT | 6 | 2026-06 |
| [garmin-coach-mcp](https://github.com/Alejandrlucena/garmin-coach-mcp) | MCP server with 95 Garmin Connect tools and a web viewer (Spanish README). | Garmin watches | unknown | 6 | 2026-07 |
| [garmin-personal-mcp](https://github.com/Shape-Calendar/garmin-personal-mcp) | MCP server for the user's own Garmin data using a Personal API key. | Garmin watches | MIT | 6 | 2026-10 |
| [garmin-stride](https://github.com/tysee/garmin-stride) | Local-first Garmin training companion with a command-line tool and MCP server. | Garmin watches | MIT | 6 | 2026-12 |
| [garmin-workouts-mcp](https://github.com/brunosantos/garmin-workouts-mcp) | MCP server that reads Garmin activities and writes workouts and plans to the Garmin calendar. | Garmin watches | MIT | 6 | 2026-04 |
| [ha-garmin-dashboard](https://github.com/hozdemir/ha-garmin-dashboard) | Home Assistant panel that finds a user's Garmin Connect sensors automatically and shows them. | Garmin | MIT | 6 | 2026-11 |
| [tracing-run](https://github.com/yuchong-li/tracing-run) | Mobile-first training analysis for runners built on Garmin data and the user's own LLM. | Garmin watches | MIT | 6 | 2026-06 |
| [divetracx](https://github.com/michidk/divetracx) (archived) | Self-hosted dive log that imports from Garmin and DiveMate and serves a read-only MCP endpoint. | Garmin watches, Garmin | MIT | 5 | 2026-12 |
| [garmin-connect-mcp](https://github.com/leewnsdud/garmin-connect-mcp) | MCP server that feeds Garmin running data to an LLM and creates running workouts (Korean README). | Garmin watches | unknown | 5 | 2026-02 |
| [garmin-connect-skill](https://github.com/ZXFqwert/garmin-connect-skill) | Skill that connects Garmin watch data to OpenClaw, including mainland China accounts. | Garmin watches | unknown | 5 | 2026-03 |
| [garmin-mcp](https://github.com/tamcore/garmin-mcp) | Garmin Connect MCP server written in Go. | Garmin watches | MIT | 5 | 2026-12 |
| [mapmyrun-to-garmin](https://github.com/blaskovicz/mapmyrun-to-garmin) (quiet) | Website that exports MapMyRun routes and imports them into Garmin Connect. | Garmin Connect | unknown | 5 | 2018-07 |
| [PenguCoach](https://github.com/Borderlane-HA/PenguCoach) | Self-hosted training platform with Garmin data, FIT analysis, recovery metrics and AI coaching. | Garmin watches | unknown | 5 | 2026-11 |
| [ai-garmin-trainer](https://github.com/eye1/ai-garmin-trainer) | Private AI coach for Garmin data that runs on the user's computer with a model they choose. | Garmin watches | Apache-2.0 | 4 | 2026-12 |
| [Coach-Claudio](https://github.com/Escoto/Coach-Claudio) | AI training coach that plans and reviews sessions from Garmin, Strava or CSV data. | Garmin, Strava | GPL-3.0 | 4 | 2026-04 |
| [garmin-mcp-server](https://github.com/bmccarn/garmin-mcp-server) | MCP server with 34 tools for Garmin health metrics, workouts and reports, in Python with Docker. | Garmin watches | MIT | 4 | 2026-11 |
| [garmin-skill](https://github.com/nftechie/garmin-skill) | Garmin Connect skill for Claude Code and OpenClaw. | Garmin watches | unknown | 4 | 2026-02 |
| [Garmin-Workout-Pipeline](https://github.com/k-schmidt/Garmin-Workout-Pipeline) | Builds and uploads Garmin workouts from YAML or plain language through a command-line tool and MCP server. | Garmin watches | MIT | 4 | 2026-04 |
| [garmin-workouts-mcp](https://github.com/wklm/garmin-workouts-mcp) | Uploads training plans written in plain language to a Garmin watch. | Garmin watches | unknown | 4 | 2025-07 |
| [GC-MCP](https://github.com/macakdev/GC-MCP) | MCP server that connects assistants to Garmin Connect health metrics and training load. | Garmin watches | unknown | 4 | 2026-08 |
| [local-fitness](https://github.com/natejswenson/local-fitness) | Running coach that turns Garmin data into daily briefings and an adaptive plan, driven over MCP. | Garmin watches | MIT | 4 | 2026-12 |
| [mcp-garmin](https://github.com/StefanOOEOrg/mcp-garmin) | MCP server exposing eleven read-only Garmin Connect tools, built on garth-ng. | Garmin watches, Garmin | MIT | 4 | 2026-11 |
| [ai-run-workout-builder-garmin](https://github.com/maidi29/ai-run-workout-builder-garmin) | Turns text, screenshots or mood notes into running workouts that are pushed to a Garmin watch. | Garmin | unknown | 3 | 2026-10 |
| [athletly-backend](https://github.com/RnltLabs/athletly-backend) | Backend for an LLM coaching agent that talks with athletes about their Garmin data. | Garmin watches | MIT | 3 | 2026-05 |
| [claude-coach](https://github.com/dwedigital/claude-coach) | Endurance coaching setup that runs in Claude Code and works from training files from Garmin and Strava. | Garmin, Strava | MIT | 3 | 2026-07 |
| [claude-garmin-mcp](https://github.com/yershalom/claude-garmin-mcp) | Free, private MCP server on Cloudflare Workers using Garmin's official Personal API. | Garmin watches | MIT | 3 | 2026-11 |
| [Claude4Garmin](https://github.com/beccasolomont/Claude4Garmin) | Connects Garmin sleep, recovery and training data to Claude for coaching questions. | Garmin | unknown | 3 | 2026-03 |
| [coach-mcp](https://github.com/snoozelieb/coach-mcp) | Opinionated AI training coach as an MCP server over Garmin data. | Garmin watches | MIT | 3 | 2026-11 |
| [fitness-monitor-and-assistant](https://github.com/fdsimoes-git/fitness-monitor-and-assistant) | Raspberry Pi platform that feeds Garmin metrics to a Claude-powered Telegram assistant and a dashboard. | Garmin | MIT | 3 | 2026-07 |
| [garmin-cf-mcp](https://github.com/shyim/garmin-cf-mcp) | Multi-tenant Garmin Connect MCP server on Cloudflare Workers with a public hosted instance. | Garmin watches | MIT | 3 | 2026-11 |
| [garmin-connect-health](https://github.com/dw1161/garmin-connect-health) | OpenClaw skill for 40-plus Garmin Connect metrics including sleep, HRV, stress and race predictions. | Garmin watches | unknown | 3 | 2026-08 |
| [garmin-mcp](https://github.com/Sinfjell/garmin-mcp) | Read-only Garmin MCP server for activities, sleep, heart rate and Body Battery. | Garmin watches | MIT | 3 | 2026-11 |
| [garmin-mcp](https://github.com/barcia/garmin-mcp) | Remote MCP server for the Garmin Connect Personal API on Cloudflare Workers. | Garmin watches | MIT | 3 | 2026-11 |
| [garmin-sailing-mcp](https://github.com/vinicius-saraiva/garmin-sailing-mcp) | MCP server for sailing analysis from Garmin GPS tracks and Open-Meteo weather. | Garmin watches | unknown | 3 | 2026-03 |
| [garmin-workouts-mcp](https://github.com/pranciskus/garmin-workouts-mcp) | Garmin Connect workouts MCP server with strength-workout support. | Garmin watches | MIT | 3 | 2026-03 |
| [garmincn-mcp](https://github.com/guaidaoyiyoudao/garmincn-mcp) | MCP server for Garmin China users' health data (Chinese README). | Garmin watches | unknown | 3 | 2025-05 |
| [ha-garmin-livetrack](https://github.com/tjuuljensen/ha-garmin-livetrack) | Home Assistant integration that brings Garmin LiveTrack sessions into Home Assistant. | Garmin | MIT | 3 | 2026-11 |
| [ha-garmin-livetrack-monitor](https://github.com/aikrana/ha-garmin-livetrack-monitor) | Home Assistant integration that follows Garmin LiveTrack runs and rides in real time, with position, speed and heart rate. | Garmin | MIT | 3 | 2026-12 |
| [openclaw-skill-garmin-connect](https://github.com/thebyteio/openclaw-skill-garmin-connect) | OpenClaw skill that fetches Garmin metrics, sleep and Body Battery for recovery-aware nudges. | Garmin watches | unknown | 3 | 2026-02 |
| [slipstream](https://github.com/yhecht/slipstream) | Self-hosted Garmin training chat for Claude and ChatGPT, offered as a free alternative to Strava's paid MCP. | Garmin watches | MIT | 3 | 2026-09 |
| [dsh-garmin-coach](https://github.com/csustyang/dsh-garmin-coach) | DeepSeek Harness plugin that syncs Garmin Connect activity, health and HRV data for AI training advice and plans. | Garmin | MIT | 2 | 2026-09 |
| [garmin-ai-notifier](https://github.com/deep0410/garmin-ai-notifier) | Pulls Garmin Connect into SQLite and sends a daily AI brief. | Garmin | MIT | 2 | 2026-09 |
| [garmin-connect-api](https://github.com/happyc0der/garmin-connect-api) | Reads and writes Garmin Connect activities, strength sets, health data, workouts and weigh-ins over MCP or HTTP. | Garmin watches | MIT | 2 | 2026-10 |
| [garmin-insights-mcp](https://github.com/durely/garmin-insights-mcp) | MCP server on Garmin's Personal API that caches the full history locally. | Garmin watches | Apache-2.0 | 2 | 2026-11 |
| [garmin-mcp](https://github.com/colincooperio/garmin-mcp) | MCP server for Garmin data on the official Personal API, with no password. | Garmin watches | unknown | 2 | 2026-12 |
| [garmin-mcp](https://github.com/tomkp/garmin-mcp) | MCP server on Garmin's official Personal API for activities, sleep, HRV and health data. | Garmin watches | MIT | 2 | 2026-12 |
| [paicer-claude-plugin](https://github.com/cvitan/paicer) | Claude Code skills that create training plans and sync them to Garmin Connect. | Garmin | MIT | 2 | 2026-09 |
| [@duongtungls/garmin-mcp](https://github.com/duongtungls/garmin-mcp) | MCP server for Garmin Connect covering activities, sleep, weight, workouts and training metrics for an AI assistant. | Garmin | MIT | 1 | 2026-12 |
| [@mrfentmen/tcx-mcp](https://github.com/mrfentmen/awesome-servers) | MCP server that parses TCX training files and validates activities, laps, time and distance for an AI assistant. | Garmin, Suunto | MIT | 1 | 2026-12 |
| [coach-mcp-for-garmin](https://github.com/ivgenich/coach-mcp-for-garmin) | Self-hosted Garmin MCP server that computes daily and weekly training status with fixed rules on the server. | Garmin watches | MIT | 1 | 2026-12 |
| [garmin-coach-mcp](https://github.com/Yeisonfjrd/garmin-coach-mcp) | MCP server that writes structured multi-sport training plans into Garmin Connect, with scheduling and performance metrics. | Garmin | MIT | 1 | 2026-10 |
| [garmin-codemode-mcp](https://github.com/bidulelabs/garmin-codemode-mcp) | Garmin Connect MCP server in code mode: the model writes a script and only the answer enters its context. | Garmin watches | MIT | 1 | 2026-12 |
| [garmin-dynamic-mcp](https://github.com/fabriziodebortoli/garmin-dynamic-mcp) (archived) | Read-only MCP server for the Garmin Personal API with the key kept in the OS keychain. | Garmin watches | MIT | 1 | 2026-11 |
| [garmin-personal-api-mcp](https://github.com/aaronhaddad/garmin-connect-mcp-claude-connector) | MCP server for a person's Garmin Connect activities, sleep, HRV, Body Battery and weight via the Personal API. | Garmin | MIT | 1 | 2026-11 |
| [hybridlog](https://github.com/Imgrund/hybridlog) | Mirrors Garmin Connect into PostgreSQL, computes training load and serves it to Claude and ChatGPT over MCP. | Garmin watches | MIT | 1 | 2026-12 |
| [ownmetrics-mcp](https://github.com/badisbenhamida/ownmetrics-mcp) | MCP server for questions about the user's own Garmin data via the Personal API. | Garmin watches | MIT | 1 | 2026-10 |
| [caddie-mcp](https://github.com/mbrionesalvarez/caddie-mcp) | AI golf caddie that reads the user's Garmin golf shot data over MCP. | Garmin watches | MIT | 0 | 2026-08 |
| [connect-personal-api-js](https://github.com/DynamicsNinja/connect-personal-api-js) | Dependency-free Node.js client and command-line tool for the Garmin Connect Personal API. | Garmin watches | Apache-2.0 | 0 | 2026-10 |
| [garmin-athlete-mcp](https://github.com/Petrit23/garmin-athlete-mcp) | Garmin MCP server on the Personal API with training load, readiness, FIT analysis and race-plan context. | Garmin watches | MIT | 0 | 2026-12 |
| [garmin-connect-personal-api-mcp](https://github.com/hannta/garmin-connect-personal-api-mcp) | Self-hosted read-only MCP server for the Garmin Personal API, local or on Cloudflare Workers. | Garmin watches | MIT | 0 | 2026-11 |
| [garmin-connect-workouts-mcp](https://github.com/slaat/garmin-connect-workouts-mcp) | Builds structured Garmin workouts with pace, heart-rate and cadence targets from plain language. | Garmin watches | MIT | 0 | 2026-09 |
| [garmin-mcp](https://github.com/cotlet-connect/garmin-mcp) | Garmin Connect MCP server that needs no Garmin API key. | Garmin watches | unknown | 0 | 2026-11 |
| [garmin-mcp](https://github.com/mcp-dir/garmin-mcp) | MCP server that lists, creates, edits, deletes and schedules structured Garmin workouts for several sports. | Garmin watches, Garmin | MIT | 0 | 2026-08 |
| [garmin-mcp](https://github.com/sasha-sup/garmin-mcp) | Read-only MCP server for Garmin sleep, HRV, heart rate, stress and Body Battery via the Personal API. | Garmin watches | MIT | 0 | 2026-12 |
| [garmlink.ai](https://github.com/garmlink/garmlink.ai) | Docs and client configs for a hosted, read-only Garmin MCP service. | Garmin watches | MIT, registration | 0 | 2026-12 |
| [paceva-garmin-mcp](https://github.com/OwenScheuer/paceva-garmin-mcp) | Free MCP server for the user's own Garmin data, run locally or used at the author's hosted endpoint. | Garmin watches | MIT | 0 | 2026-12 |
| [trainbud](https://github.com/Zsadigzade/trainbud) | Lets an assistant talk to Garmin training data over MCP, with a companion Connect IQ watch app for check-ins. | Garmin watches | MIT | 0 | 2026-11 |
| [Garmin & Strava for Claude and ChatGPT](https://stats.training/garmin-mcp) | Read-only Garmin and Strava data for your AI: activities, sleep, HRV, readiness, training load. | Garmin, Strava | unknown |  |  |
| [Garmin by geekist.co](https://garmin.geekist.co) | Explore Garmin activity and health data with your AI assistant. | Garmin | unknown |  |  |
| [Garmin Connect](https://garmin.ficdev.xyz/claude) | Unofficial Garmin Connect access: sleep, HRV, training, activities, workouts and weight. | Garmin | unknown |  |  |
| [Garmin Connect MCP Server and API by Cotlet](https://cotlet.dev/integrations/garmin-api-mcp-server) | Garmin Connect fitness and health tracking MCP server: list activities, download FIT file. | Garmin | unknown |  |  |
| [Garmin Connect Personal API](https://developer.garmin.com/gc-developer-program/personal/personal-api) | Garmin's official API that lets a person read their own Garmin Connect data with a personal key, no partner approval. | Garmin watches | docs-only, registration |  |  |
| [Garmin MCP](https://garminmcp.com) | Read-only Garmin data for your AI: sleep, Body Battery, activities, laps, and training status. | Garmin | unknown |  |  |
| [Garmin — MissingMCP](https://missingmcp.com/garmin) | Garmin data in Claude: 135 tools — activities, sleep, HRV, training, workouts. Free, open source. | Garmin | unknown |  |  |
| [Pulsai — Garmin for any AI](https://pulsai.me) | Hosted MCP: your Garmin data (activities, sleep, HRV) in Claude, ChatGPT & Gemini. | Garmin | unknown |  |  |

## Dexcom, Libre and Nightscout

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [librelink-mcp-server](https://github.com/amansk/librelink-mcp-server) | MCP server that brings FreeStyle Libre readings into LLMs through LibreLinkUp. | FreeStyle Libre 2, FreeStyle Libre 3 | unknown | 16 | 2025-07 |
| [dexcom_g7_mcp_server](https://github.com/phildougherty/dexcom_g7_mcp_server) | MCP server for current and past Dexcom glucose readings through Dexcom Share. | Dexcom G6, Dexcom G7 | unknown | 14 | 2025-06 |
| [sally-skills](https://github.com/a1c-ai-agent/sally-skills) | Skill pack that feeds CGM and biomarker data into OpenClaw, Claude and Hermes agents. | glucose | unknown | 8 | 2026-09 |
| [nightscout](https://github.com/b77ai/nightscout) | Nightscout MCP server that reads glucose and can log, edit and remove treatments. | glucose | MIT | 7 | 2026-07 |
| [GlucoPilot](https://github.com/Paco5687/GlucoPilot) | Self-hosted type 1 diabetes platform unifying CGM, pump, wearables, cycle and labs with AI summaries and a clinician report. | heart-rate, glucose | MIT | 3 | 2026-12 |
| [GlucoseGoose](https://github.com/wlaszkiewicz/GlucoseGoose) | Real-time CGM app with Nightscout, Gemini meal analysis and Health Connect. | glucose | unknown | 3 | 2026-05 |
| [nightscout-mcp](https://github.com/ssuppe/nightscout-mcp) | MCP server that lets agents read a Nightscout site. | glucose | MIT | 3 | 2026-12 |
| [omni-endo-ai-mcp](https://github.com/rilhia/omni-endo-ai-mcp) | MCP server that brings Glooko and Omnipod 5 data to Claude for plain-language questions about glucose control. | Omnipod 5 | unknown | 3 | 2026-06 |
| [cgm-get-agent](https://github.com/johnmartinez/cgm-get-agent) | Go MCP server with eleven tools linking Claude and ChatGPT to a Dexcom G7 through the official API, tokens encrypted. | Dexcom G6, Dexcom G7 | BSD-3-Clause | 2 | 2026-03 |
| [dexcom-mcp](https://github.com/wyattjoh/dexcom-mcp) | Dexcom MCP server with an OAuth bridge to the official Dexcom API. | Dexcom G6, Dexcom G7 | MIT | 2 | 2026-11 |
| [dexcom_mcp](https://github.com/cybertheory/dexcom_mcp) | MCP server for the official Dexcom API, for natural-language questions about glucose. | Dexcom G6, Dexcom G7 | unknown | 2 | 2025-05 |
| [freestyle-libre-mcp-server](https://github.com/jonnyhaynes/freestyle-libre-mcp-server) | MCP server that gives Claude FreeStyle Libre data through LibreLinkUp. | FreeStyle Libre 2, FreeStyle Libre 3 | MIT | 2 | 2026-07 |
| [zgluco](https://github.com/ETolboom/zgluco) | Exports Nightscout data into plain text tables built for LLM analysis. | glucose | unknown | 2 | 2026-05 |
| [cgm-whatsapp-assistant](https://github.com/abdullah49r/cgm-whatsapp-assistant) | WhatsApp assistant for Libre and Dexcom wearers with alerts, photo carb counting and an insulin-on-board tracker. | FreeStyle Libre 2, FreeStyle Libre 3 | MIT | 1 | 2026-07 |
| [diabetes-m-mcp](https://github.com/sedoglia/diabetes-m-mcp) | TypeScript MCP server that connects Claude to Diabetes:M glucose, insulin, logbook and nutrition data. | glucose | MIT | 1 | 2026-12 |
| [librelink-mcp-rs](https://github.com/johnohhh1/librelink-mcp-rs) | Rust MCP server for LibreLinkUp data that reports how fresh each reading is. | FreeStyle Libre 2, FreeStyle Libre 3 | MIT | 1 | 2026-11 |
| [librelink-mcp-server](https://github.com/sedoglia/librelink-mcp-server) | MCP server for natural-language questions about FreeStyle Libre readings via LibreLinkUp. | FreeStyle Libre 2, FreeStyle Libre 3 | MIT | 1 | 2026-12 |
| [mcp-nightscout](https://github.com/lozit/mcp-nightscout) | Read-only stdio MCP server for Nightscout readings, treatments and fixed aggregates. | glucose | MIT | 1 | 2026-10 |
| [mcp-nightscout-csharp](https://github.com/andremauricio4/mcp-nightscout-csharp) | Nightscout MCP server in C#. | glucose | unknown | 1 | 2025-08 |
| [nightflux](https://github.com/nielsmaerten/nightflux) (archived) | Analyses Nightscout data with an AI model. | glucose | unknown | 1 | 2026-04 |
| [nightscout-mcp](https://github.com/ColebyPearson/nightscout-mcp) | MCP server that lets LLMs read glucose, treatments and analytics from a personal Nightscout site. | glucose | MIT | 1 | 2026-07 |
| [nightscout-mcp](https://github.com/vgmakeev/nightscout-mcp) | MCP server for Nightscout. | glucose | unknown | 1 | 2026-01 |
| [wellness-cgm-mcp](https://github.com/davidmosiah/wellness-cgm-mcp) | Local CGM MCP server for the official Dexcom API and FreeStyle Libre via LibreLinkUp. | Dexcom G6, Dexcom G7 | MIT | 1 | 2026-11 |
| [bloodsugar-genie](https://github.com/austinjhunt/bloodsugar-genie) | AI summaries and pattern spotting for Dexcom CGM data. | Dexcom G6, Dexcom G7 | MIT | 0 | 2026-09 |
| [dex-insights-core](https://github.com/bowedcontainer2/dex-insights-core) | CGM pattern detection and Q&A for Dexcom data. | Dexcom G6, Dexcom G7 | unknown | 0 | 2026-04 |
| [dexcom-agent-tools](https://github.com/patryk-oleniuk/dexcom-agent-tools) | MCP server and skills for Dexcom CGM data through Dexcom Share. | Dexcom G6, Dexcom G7 | MIT | 0 | 2026-10 |
| [dexcom-api-oauth-mcp](https://github.com/jeremyclee/dexcom-api-oauth-mcp) | Beginner-friendly MCP server for the official Dexcom API. | Dexcom G6, Dexcom G7 | MIT | 0 | 2026-02 |
| [dexcom-cgm-mcp](https://github.com/ciprix-yp/dexcom-cgm-mcp) | Dexcom MCP server on Cloudflare Workers using the official API with a Share fallback. | Dexcom G6, Dexcom G7 | MIT | 0 | 2026-09 |
| [dexcom-glucose-mcp](https://github.com/elderengineer/dexcom-glucose-mcp) | MCP server for the official Dexcom API. | Dexcom G6, Dexcom G7 | unknown | 0 | 2026-02 |
| [dexcom-mcp](https://github.com/ConnorGraham12/dexcom-mcp) | Local read-only stdio MCP server for Dexcom Share data built on pydexcom. | Dexcom G6, Dexcom G7 | unknown | 0 | 2026-11 |
| [dexcom-mcp](https://github.com/chadlavoie/dexcom-mcp) | Dexcom MCP and HTTP server that combines Dexcom Share readings with food and correction notes from Dexbar. | Dexcom G6, Dexcom G7 | GPL-3.0 | 0 | 2026-08 |
| [dexcom-mcp](https://github.com/jachian22/dexcom-mcp) | FastAPI MCP server that loads Dexcom CSV exports. | glucose | unknown | 0 | 2026-08 |
| [dexcom-mcp](https://github.com/sobek34/dexcom-mcp) | MCP server for real-time Dexcom readings through Dexcom Share. | Dexcom G6, Dexcom G7 | unknown | 0 | 2026-02 |
| [dexcom-mcp-server](https://github.com/cykj40/dexcom-mcp-server) | Dexcom MCP server on Fly.io with trends, AGP charts, drift detection and human-approved event logging. | Dexcom G6, Dexcom G7 | MIT | 0 | 2026-10 |
| [dexcom-share-mcp-node](https://github.com/jeremyclee/dexcom-share-mcp-node) | Node.js MCP server for Dexcom Share readings. | Dexcom G6, Dexcom G7 | MIT | 0 | 2026-02 |
| [Diabetes-Data-MCP](https://github.com/sfls1397/Diabetes-Data-MCP) | Syncs Nightscout into SQLite on a Mac and serves it over a read-only MCP. | glucose | MIT | 0 | 2026-12 |
| [diabetes-mcp](https://github.com/MeirKaD/diabetes-mcp) | Combines Dexcom readings with a carb-search tool to help with food decisions. | Dexcom G6, Dexcom G7 | unknown | 0 | 2025-12 |
| [freestyle-libre-mcp](https://github.com/osjayaprakash/freestyle-libre-mcp) | MCP server for FreeStyle Libre readings from LibreLinkUp. | FreeStyle Libre 2, FreeStyle Libre 3 | MIT | 0 | 2026-09 |
| [gcm-mcp](https://github.com/chrishannam/gcm-mcp) | MCP server that connects Claude to Libre 2 Plus data through LibreLinkUp. | FreeStyle Libre 2, FreeStyle Libre 3 | BSD-2-Clause | 0 | 2026-01 |
| [glucobeat-mcp](https://github.com/dmbejar/glucobeat-mcp) | Hosted MCP server for the GlucoBeat glucose diary. | glucose | MIT | 0 | 2026-11 |
| [glucobridge](https://github.com/taejeong1126/glucobridge) | MCP server that connects i-SENS CareSens Air CGM data to ChatGPT and Claude. | CareSens Air | AGPL-3.0 | 0 | 2026-10 |
| [glyco-mcp](https://github.com/stephanebaribeau/glyco-mcp) | MCP server that explains blood glucose data from Nightscout or exports in plain language. | glucose | Apache-2.0 | 0 | 2026-12 |
| [iAPS-AI](https://github.com/JordBliss/iAPS-AI) | App that checks iAPS loop settings against Nightscout results with an AI model. | glucose | unknown | 0 | 2025-11 |
| [librelink-mcp](https://github.com/mcp-dir/librelink-mcp) | Read-only remote MCP server for LibreLinkUp readings, graph, logbook and stats. | FreeStyle Libre 2, FreeStyle Libre 3 | MIT | 0 | 2026-08 |
| [librelink-mcp-http](https://github.com/donnycrash/librelink-mcp-http) | LibreLink glucose MCP server with a Streamable HTTP entry point for hosted deployment. | FreeStyle Libre 2, FreeStyle Libre 3 | unknown | 0 | 2026-10 |
| [librelink_business-mcp](https://github.com/mcp-dir/librelink_business-mcp) | Remote MCP server for teams following several LibreLinkUp patients, read-only. | FreeStyle Libre 2, FreeStyle Libre 3 | MIT | 0 | 2026-08 |
| [LibreLinkUp-MCP](https://github.com/77nnit/LibreLinkUp-MCP) | MCP server for real-time LibreLinkUp glucose data. | FreeStyle Libre 2, FreeStyle Libre 3 | unknown | 0 | 2026-08 |
| [librelinkup-mcp](https://github.com/ujjwalbsoni/librelinkup-mcp) | MCP server for LibreLinkUp current reading, 12-hour graph and two-week logbook, built on pylibrelinkup. | FreeStyle Libre 2, FreeStyle Libre 3 | MIT | 0 | 2026-09 |
| [mcp-dexcom](https://github.com/IshaanRSharma/mcp-dexcom) | MCP server for Dexcom glucose data through Dexcom Share. | Dexcom G6, Dexcom G7 | MIT | 0 | 2026-10 |
| [mcp-freestyle](https://github.com/lozit/mcp-freestyle) | Read-only MCP server for a FreeStyle sensor through LibreLinkUp, with credentials in the OS keychain. | FreeStyle Libre 2, FreeStyle Libre 3 | MIT | 0 | 2026-08 |
| [mcp-glucose](https://github.com/rangelvarnier/mcp-glucose) | FastMCP glucose log for recording and analysing readings (Portuguese README). | glucose | unknown | 0 | 2025-04 |
| [mcp-server-dexcom](https://github.com/Supermaxman/mcp-server-dexcom) | MCP server that fetches and charts Dexcom readings through the Share web service. | Dexcom G6, Dexcom G7 | MIT | 0 | 2025-08 |
| [MCPServerFreeStyleLibre](https://github.com/mskerwiderski/MCPServerFreeStyleLibre) | Read-only local MCP server for FreeStyle Libre via LibreLinkUp that keeps its own history. | FreeStyle Libre 2, FreeStyle Libre 3 | MIT | 0 | 2026-11 |
| [metatwin-physiology-mcp](https://github.com/zeyang01/metatwin-physiology-mcp) | Read-only MCP server for glucose, ketones, heart rate and weight from several personal sources. | glucose | Apache-2.0 | 0 | 2026-11 |
| [nightscout-cgm-mcp-server](https://github.com/jeavvea/nightscout-cgm-mcp-server) | Beta MCP server that adds carb treatments to Nightscout and fetches glucose ranges. | glucose | MIT | 0 | 2026-02 |
| [Nightscout-MCP](https://github.com/adminpb/Nightscout-MCP) | Nightscout MCP server for real-time glucose, treatments, statistics and pattern detection. | glucose | unknown | 0 | 2026-03 |
| [nightscout-mcp](https://github.com/oliver-virt/nightscout-mcp) | Read-only Nightscout MCP server for Claude. | glucose | MIT | 0 | 2026-11 |
| [nightscout-mcp-js](https://github.com/jeremyclee/nightscout-mcp-js) | Local MCP server that reads and writes Nightscout insulin, glucose and loop data. | glucose | MIT | 0 | 2026-05 |
| [nightscoutMCP](https://github.com/rustytek/nightscoutMCP) | MCP server that connects to a Nightscout site. | glucose | unknown | 0 | 2026-01 |
| [ns_ai](https://github.com/Nugget2000/ns_ai) | AI app that analyses Nightscout and Loop data through personas with different roles. | glucose | GPL-3.0 | 0 | 2026-04 |

## Multi-vendor

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [open-health](https://github.com/OpenHealthForAll/open-health) | Health assistant app that parses records and wearable exports and answers questions with an LLM. | heart-rate, hrv, sleep, steps, activity | AGPL-3.0 | 4k | 2026-01 |
| [WellAlly-health](https://github.com/huifer/WellAlly-health) | AI health assistant that reads health records and data in plain language. | heart-rate, hrv, sleep, steps, activity | MIT | 974 | 2026-07 |
| [guizang-sports-skill](https://github.com/op7418/guizang-sports-skill) | Claude Code and Codex skill for analysing FIT and KML tracks into reports, charts and videos. | heart-rate, hrv, sleep, steps, activity, gps | AGPL-3.0 | 159 | 2026-08 |
| [Self-Evolving_HealthJev](https://github.com/HC-Guo/Self-Evolving_HealthJev) | Self-evolving personal health copilot that connects several wearables. | heart-rate, hrv, sleep, steps, activity | MIT | 145 | 2026-11 |
| [healthcare-mcp-public](https://github.com/Cicatriiz/healthcare-mcp-public) | MCP server giving assistants access to public healthcare data. |  | MIT | 135 | 2025-08 |
| [Hermes-iOS](https://github.com/dylan-buck/Hermes-iOS) | iPhone app that gives a Hermes agent the phone's camera, microphone, health data and location as one MCP tool. | heart-rate, hrv, sleep, steps, activity | MIT | 133 | 2026-10 |
| [DayoTag](https://github.com/ai-maker-lab/DayoTag) | Open-source always-on memory agent for wearables that turns recorded days into searchable memory. | heart-rate, hrv, sleep, steps, activity, audio | unknown | 94 | 2026-11 |
| [health-record-mcp](https://github.com/jmandel/health-record-mcp) (archived) | MCP server that connects to an electronic health record through SMART on FHIR and serves clinical data to an assistant. | heart-rate, hrv, sleep, steps, activity | MIT | 88 | 2025-08 |
| [Open-Health-Atlas](https://github.com/kajeesan/Open-Health-Atlas) | Explores sleep, training, mood and nutrition together from local records, with optional MCP tools. | heart-rate, hrv, sleep, steps, activity | AGPL-3.0 | 68 | 2026-12 |
| [tula](https://github.com/realactivity/tula) | Collection of OpenClaw skills and patterns that turn a general agent into a personal health assistant. | heart-rate, hrv, sleep, steps, activity | Apache-2.0 | 51 | 2026-10 |
| [mediwise-health-suite](https://github.com/JuneYaooo/mediwise-health-suite) | Family health-management skill for agents with records, diet and weight tracking in local SQLite (Chinese README). | heart-rate, hrv, sleep, steps, activity | MIT | 40 | 2026-09 |
| [claude-fitness-cn](https://github.com/BorisBW/claude-fitness-cn) | AI fitness coach for Claude Code over Garmin, COROS, WHOOP and Apple Watch data, with Obsidian memory. | Garmin, Coros, WHOOP, Apple Watch | MIT | 38 | 2026-10 |
| [delx-wellness](https://github.com/davidmosiah/delx-wellness) | Registry and profile for a family of local-first wellness MCP servers by one author. | heart-rate, hrv, sleep, steps, activity | MIT | 29 | 2026-12 |
| [hermes-health-apollo](https://github.com/Infinite-Labs-AI/hermes-health-apollo) | Local-first wearable, calendar and daily-context intelligence for the Hermes agent. | heart-rate, hrv, sleep, steps, activity | MIT | 29 | 2026-08 |
| [missingmcp](https://github.com/VelkyVenik/missingmcp) | OAuth gateway that hosts MCP servers for services Claude lacks connectors for, such as Garmin and WHOOP. | heart-rate, hrv, sleep, steps, activity | MIT | 26 | 2026-12 |
| [quantified-self-mcp](https://github.com/Thecimal/quantified-self-mcp) | Local MCP server for exports from Apple Health, Oura, Health Connect, Google Fit and WHOOP, with provenance and data-quality notes. | Oura, WHOOP, Apple Watch | MIT | 24 | 2026-12 |
| [nucleus-apple-mcp](https://github.com/zish-rob-crur/nucleus-apple-mcp) | macOS MCP server that bridges Calendar, Reminders, Notes and HealthKit for an agent. | heart-rate, hrv, sleep, steps, activity | MIT | 23 | 2026-09 |
| [bio-vibing](https://github.com/Itsokay-co/bio-vibing) | Claude Code plugin for biohacking with Oura, WHOOP, Fitbit and Apple Health data. | heart-rate, hrv, sleep, steps, activity | Apache-2.0 | 17 | 2026-08 |
| [intervals-mcp-server](https://github.com/futureweb/intervals-mcp-server) | Intervals.icu MCP server for ChatGPT and Claude with custom fields, streams and recovery insights. | Garmin | GPL-3.0 | 17 | 2026-12 |
| [OpenMed](https://github.com/ianrowan/OpenMed) | Agentic personal medical assistant over the user's own health data. | heart-rate, hrv, sleep, steps, activity | AGPL-3.0 | 16 | 2025-11 |
| [vitals](https://github.com/ilodezis/vitals) | Self-hosted health data lake with MCP tools over Garmin, Hevy, GLP-1, nutrition and lab data. | heart-rate, hrv, sleep, steps, activity | unknown | 12 | 2026-12 |
| [resurge](https://github.com/shashankbhat2/resurge) | Calm AI health coach that uses Health Connect data and reads Bluetooth scales. | heart-rate, hrv, sleep, steps, activity | GPL-3.0 | 8 | 2026-11 |
| [syntropy-health](https://github.com/EnriqueNeyra/syntropy-health) | Self-hosted health record joining patient-portal records with Apple Health, Oura, WHOOP and Fitbit data. | Oura, Fitbit, Apple Watch | AGPL-3.0 | 8 | 2026-12 |
| [HealthReporting](https://github.com/EduardPetraeus/HealthReporting) | Personal health intelligence platform pulling 68 sources into a warehouse with 16 MCP tools. | heart-rate, hrv, sleep, steps, activity | unknown | 5 | 2026-05 |
| [quantified-self-mcp](https://github.com/degtrdg/quantified-self-mcp) | SQL-based self-tracking store with AI tools that create their own tables. | heart-rate, hrv, sleep, steps, activity | MIT | 5 | 2025-07 |
| [twin-llm](https://github.com/Opening-Science/twin-llm) | Answers questions about health data with open language models and shows which numbers each answer used. | heart-rate, hrv, sleep, steps, activity | Apache-2.0 | 5 | 2026-12 |
| [longevity-os](https://github.com/ikheet7734/longevity-os) | Agent setup for tracking health data, spotting patterns and designing self-experiments with Claude Code and OpenClaw. | heart-rate, hrv, sleep, steps, activity | unknown | 4 | 2026-10 |
| [open-running-coach](https://github.com/MathisCertenais/open-running-coach) | Local-first running analytics from Strava, Garmin and OpenTracks imports with an AI race coach. | heart-rate, hrv, sleep, steps, activity | AGPL-3.0 | 4 | 2026-10 |
| [scholion](https://github.com/CrossRead/scholion) | Local health insights over labs, genetics, prescriptions and wearable data, with web, CLI and MCP front ends. | heart-rate, hrv, sleep, steps, activity | Apache-2.0 | 4 | 2026-12 |
| [cycling-fitness-coach](https://github.com/chuazj/cycling-fitness-coach) | Claude Code skill for cycling coaching with intervals.icu analysis and Zwift workout generation. | heart-rate, hrv, sleep, steps, activity | MIT | 3 | 2026-07 |
| [health-os](https://github.com/andronaft/health-os) | Local-first personal health record over MCP, with deterministic safety checks, in the user's Postgres. | heart-rate, hrv, sleep, steps, activity | AGPL-3.0 | 3 | 2026-12 |
| [health-sync](https://github.com/manikverma675/health-sync) | AI coaching from Fitbit and Health Connect data. | heart-rate, hrv, sleep, steps, activity | MIT | 3 | 2026-05 |
| [mcp](https://github.com/athletedata-health/mcp) | MCP server client for a hosted aggregator covering Garmin, Oura, WHOOP, Hevy and about 35 other apps. | Garmin, Oura, WHOOP | MIT | 3 | 2026-10 |
| [mcp-server](https://github.com/tredict-com/mcp-server) | Docs and config for Tredict's official hosted MCP server. | heart-rate, hrv, sleep, steps, activity | registration | 3 | 2026-04 |
| [strideflux](https://github.com/GbComG/strideflux) | Local-first running platform joining Garmin, COROS and manual data for agent-assisted training (Chinese README). | heart-rate, hrv, sleep, steps, activity | MIT | 3 | 2026-12 |
| [tactwell](https://github.com/benkilcoyne10-dev/tactwell) | Self-hosted assistant that answers from Apple Health, WHOOP and Garmin data, using Claude or a local model. | Garmin, WHOOP | Apache-2.0 | 3 | 2026-12 |
| [wearable-analysis-skill](https://github.com/tonyazhuuki/wearable-analysis-skill) | Literature-first n-of-1 analysis skill for WHOOP, Oura and Garmin exports in Claude Code. | heart-rate, hrv, sleep, steps, activity | unknown | 3 | 2026-07 |
| [wellness-project-mcp](https://github.com/turnnoblindeye/wellness-project-mcp) | Hosted MCP server that connects Apple Health, Fitbit, Oura and Health Connect to Claude and ChatGPT. | Fitbit, Oura | MIT | 3 | 2026-11 |
| [macrofactor-mcp](https://github.com/NasserAlbusaidi/macrofactor-mcp) | MCP server that joins MacroFactor nutrition with Garmin training for recovery and fuelling decisions. | heart-rate, hrv, sleep, steps, activity | MIT | 2 | 2026-07 |
| [cadence](https://github.com/rajanshxrma/cadence) | Pulls WHOOP and Apple Health into one local store and serves it to Claude over MCP. | heart-rate, hrv, sleep, steps, activity | MIT | 1 | 2026-12 |
| [catence](https://github.com/rifusaki/catence) | Local MCP server that gives AI assistants normalized Garmin, Intervals.icu and Strava data. | Garmin | AGPL-3.0 | 1 | 2026-12 |
| [health-mcp](https://github.com/lukaisailovic/health-mcp) | Self-hosted MCP server that gives an assistant a person's nutrition, biomarkers and wearable data from Oura and WHOOP. | Oura Ring, WHOOP | MIT | 1 | 2026-07 |
| [aidlab-mcp](https://github.com/Aidlab/aidlab-mcp) | Aidlab's own MCP server for data from its chest-strap wearable. | Aidlab | MIT | 0 | 2026-10 |
| [claude-plugin](https://github.com/telo-inc/claude-plugin) | Telo's Claude plugin: skills plus an Apple Health connector for its hosted service. | heart-rate, hrv, sleep, steps, activity | MIT | 0 | 2026-10 |
| [health-mcp](https://github.com/almostjacked/health-mcp) | Health data as an MCP layer in the user's own Supabase. | heart-rate, hrv, sleep, steps, activity | MIT | 0 | 2026-08 |
| [healthschema](https://github.com/techinpark/healthschema) | One JSON schema for Health Connect and HealthKit data plus a local MCP server. | heart-rate, hrv, sleep, steps, activity | MIT | 0 | 2026-12 |
| [lean-race-plan-mcp](https://github.com/Lean-Race-Plan/lean-race-plan-mcp) | Hosted MCP server for cycling plans that syncs workouts to Zwift and Wahoo. | heart-rate, hrv, sleep, steps, activity | CC-BY-4.0 | 0 | 2026-12 |
| [nefesh-mcp-server](https://github.com/nefesh-ai/nefesh-mcp-server) | MCP server that gives agents real-time estimates of a person's state from biometric signals. | heart-rate, hrv, sleep, steps, activity | MIT | 0 | 2026-04 |
| [openathlete](https://github.com/whz14/openathlete) | Coding-agent plugin for the OpenAthlete training platform. | heart-rate, hrv, sleep, steps, activity | MIT | 0 | 2026-11 |
| [rn-connected-health](https://github.com/Sumeyya-Eser/rn-connected-health) | Claude Code plugin with skills for building React Native apps that read BLE health devices into HealthKit and Health Connect. | heart-rate, hrv, sleep, steps, activity | MIT | 0 | 2026-09 |
| [vitabridge-server](https://github.com/Loo1015/vitabridge-server) | Self-hosted backend for the VitaBridge Android app: takes health updates over HTTPS and serves a read-only MCP server and REST API. |  | MIT | 0 | 2026-12 |
| [vital-agent-sync](https://github.com/Coooder-Crypto/vital-agent-sync) | Local-first Apple Health connector for WorkBuddy and other MCP agents. | heart-rate, hrv, sleep, steps, activity | MIT | 0 | 2026-11 |
| [Marrow Health: Apple Health for your AI](https://marrowhealthapp.com/connect) | Your Apple Health data, food diary and lifts, for ChatGPT, Claude and Gemini. Approved on iPhone. |  | unknown |  |  |

## Apple Health

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [apple-health-mcp](https://github.com/neiltron/apple-health-mcp) | Local MCP server that loads an Apple Health export and answers questions about sleep, workouts and heart data. | Apple Watch | MIT | 580 | 2026-11 |
| [apple-health-mcp-server](https://github.com/the-momentum/apple-health-mcp-server) | MCP server that queries an Apple Health XML export with DuckDB; from the team behind Open Wearables. | Apple Watch | MIT | 292 | 2026-07 |
| [health-auto-export-mcp-server](https://github.com/HealthyApps/health-auto-export-mcp-server) | MCP server that reads data pushed by the paid Health Auto Export iPhone app. | Apple Watch | MIT | 73 | 2026-05 |
| [apple-health-ai-bridge](https://github.com/roian6/apple-health-ai-bridge) | Open-source iPhone app plus MCP server that syncs Apple Health to the user's own computer for any AI agent. | Apple Watch | Apache-2.0 | 41 | 2026-12 |
| [apple-health-ai-assistant](https://github.com/praveenweb/apple-health-ai-assistant) | Loads an Apple Health export into a database and lets an LLM answer questions over it. | Apple Watch | unknown | 23 | 2025-01 |
| [apple-watch-health-mcp](https://github.com/ice-star-blue/apple-watch-health-mcp) | Self-hosted bridge that serves Apple Health and Apple Watch data from a companion app to ChatGPT and MCP clients. | Apple Watch | MIT | 21 | 2026-07 |
| [applewatch-openclaw-health-adviser](https://github.com/sontjer/applewatch-openclaw-health-adviser) | OpenClaw and Hermes pipeline that scores Apple Watch data, raises alerts and pushes advice messages. | Apple Watch | MIT | 21 | 2026-08 |
| [mibly-apple-health-mcp](https://github.com/littlenew117/mibly-apple-health-mcp) | MCP server that serves Apple Health data collected by the Mibly iPhone app. | Apple Watch | MIT | 17 | 2026-12 |
| [health-export-mcp](https://github.com/PhilipAD/health-export-mcp) | MCP server for data exported by the MetricBridge iPhone app: 194 metrics and 21 tools over stdio or HTTP. | Apple Watch | MIT | 13 | 2026-12 |
| [health4ai](https://github.com/jefflitt1/health4ai) | iPhone app and MCP server that put Apple Health data in reach of AI assistants. | Apple Watch | MIT | 13 | 2026-12 |
| [loopback-training-server](https://github.com/aderaaij/loopback-training-server) | Self-hosted running-coach server: an assistant plans training from Apple Health data and sends workouts to the Watch. | Apple Watch | MIT | 12 | 2026-12 |
| [healthmirror-mcp](https://github.com/mlyxz/healthmirror-mcp) | Local MCP server for Apple Health data that the HealthMirror iPhone app syncs to a Mac; makes no network calls. | Apple Watch | MIT | 11 | 2026-06 |
| [apple-health-analysis](https://github.com/labrinyang/apple-health-analysis) | Claude Code skill that runs statistical analyses and charts on an Apple Health export. | Apple Watch | MIT | 10 | 2026-03 |
| [apple-health-mcp-server](https://github.com/vpetersson/apple-health-mcp-server) | Fast MCP server that queries an Apple Health export from a local database. | Apple Watch | MIT | 10 | 2026-12 |
| [pwa-health-auto-export](https://github.com/jenny369266-hash/pwa-health-auto-export) | Receiver that lets a web app or AI backend take data from the Health Auto Export iPhone app (Chinese README). | Apple Watch | MIT | 7 | 2026-12 |
| [vital2ai](https://github.com/agalbourdin/vital2ai) | iPhone app that exports Apple Health data as clean CSV files for pasting into ChatGPT, Gemini or Claude. | Apple Watch | MIT | 7 | 2026-02 |
| [HeartQL](https://github.com/byte/HeartQL) | Turns an Apple Health export into a SQLite database that coding agents can query. | Apple Watch | MIT | 6 | 2026-01 |
| [loopback-training-app](https://github.com/aderaaij/loopback-training-app) | iPhone and Apple Watch app for the Loopback running coach; carries plans written by an assistant to the Watch. | Apple Watch | MIT | 6 | 2026-12 |
| [Vitalink](https://github.com/RyanLisse/Vitalink) | macOS command-line tool and MCP server that reads HealthKit data on the Mac. | Apple Watch | unknown | 6 | 2026-01 |
| [apple-health-mcp](https://github.com/davidmosiah/apple-health-mcp) | Local MCP server that parses an Apple Health export for activity, sleep, heart, HRV and workouts. | Apple Watch | MIT | 5 | 2026-12 |
| [marrow-mcp](https://github.com/MarrowHealth/marrow-mcp) | Self-hosted mirror and MCP server for the Marrow app's copy of Apple Health data. | Apple Watch | MIT | 5 | 2026-12 |
| [apple-watch-skill-for-openclaw-and-claude-code](https://github.com/LainNet-42/apple-watch-skill-for-openclaw-and-claude-code) | Skill for OpenClaw and Claude Code that syncs Apple Watch health data. | Apple Watch | unknown | 4 | 2026-02 |
| [openclaw-healthsync](https://github.com/0xifis/openclaw-healthsync) | Sync between Apple HealthKit and OpenClaw agents. | Apple Watch | unknown | 4 | 2026-02 |
| [relate-hackathon-team](https://github.com/ma3u/relate-hackathon-team) | Personal health graph joining lab reports and Apple Watch data, queried by Claude over MCP. | Apple Watch | Apache-2.0 | 4 | 2026-12 |
| [apple-health-mcp](https://github.com/smarzola/apple-health-mcp) | MCP server that queries an Apple Health export. | Apple Watch | MIT | 3 | 2026-06 |
| [apple-health-mcp-server](https://github.com/hanzoai/apple-health-mcp-server) | MCP server that indexes Apple Health XML exports in Elasticsearch for natural-language queries. | Apple Watch | MIT | 3 | 2026-11 |
| [apple-health-shortcuts-mcp](https://github.com/Aimee1129/apple-health-shortcuts-mcp) | Cloudflare Worker MCP server fed by an Apple Shortcuts automation, exposing three read-only Apple Health tools. | Apple Watch | MIT | 3 | 2026-07 |
| [apple-health-skill](https://github.com/nftechie/apple-health-skill) | Apple Health skill for Claude Code and OpenClaw covering workout insights and sleep trends. | Apple Watch | unknown | 3 | 2026-02 |
| [dotworkout](https://github.com/javierferrersb/dotworkout) | MCP server that lets an assistant build custom Apple Watch workouts as .workout files, with a reverse-engineered codec. | Apple Watch | unknown | 3 | 2026-12 |
| [healthsyncy](https://github.com/idan-rubin/healthsyncy) | Self-hosted Apple Health activity sync with a read-only MCP connector, in C# and .NET. | Apple Watch | MIT | 3 | 2026-11 |
| [ActiveRings](https://github.com/MulletBoy/activerings) | Home Assistant integration for steps and exercise rings from Apple Health. | steps, activity | MIT | 2 | 2026-12 |
| [apple-health-mcp](https://github.com/daveremy/apple-health-mcp) | MCP server that reads Apple Health CSV exports made by Health Auto Export for AI assistants. |  | MIT | 2 | 2026-08 |
| [healthaccess-mcp](https://github.com/leonhardprinz/healthaccess-mcp) | Local MCP server over a folder of Apple Health JSON written by the Health Access app; sends plans back to the Watch. | Apple Watch | MIT | 2 | 2026-12 |
| [healthkit-cli](https://github.com/rakshith48/healthkit-cli) | CLI that queries a person's Apple HealthKit data from their iPhone and works as a bridge for Claude Code. |  | MIT | 2 | 2026-04 |
| [syncky-open](https://github.com/syncky/syncky-open) | Two-way Apple Health protocol, MCP server and reference agent, end-to-end encrypted. | Apple Watch | Apache-2.0 | 2 | 2026-12 |
| [vaultbeat-apple-health](https://github.com/Fino-wind/vaultbeat-apple-health) | MCP server for Claude that decrypts end-to-end-encrypted HealthKit data from the VaultBeat app on the Mac. | Apple Watch | MIT | 2 | 2026-12 |
| [VitalRings](https://github.com/MulletBoy/vitalrings) | Home Assistant integration that shows heart and fitness ring data from Apple Health. | heart-rate | MIT | 2 | 2026-12 |
| [ownchart-hk-mcp-bridge](https://github.com/nickpdawson/ownchart-hk-mcp-bridge) | Local MCP bridge that connects Claude Desktop and Claude Code to an iOS app's HealthKit MCP server. |  | MIT | 1 | 2026-05 |
| [apple-health-export-mcp](https://github.com/burakdirin/apple-health-export-mcp) | MCP server that queries an Apple Health export.zip through SQLite, with coaching prompts. | Apple Watch | MIT | 0 | 2026-06 |
| [Coach](https://github.com/LeoBrunet/Coach) | iPhone and Watch training app whose coach is Claude, reached through a custom MCP connector. | Apple Watch | unknown | 0 | 2026-10 |
| [healthfolder](https://github.com/CloudCorpRecords/healthfolder) | Reads a folder of Apple Watch workouts and vitals written by the Health Access app and writes training plans back. | Apple Watch | MIT | 0 | 2026-11 |
| [HealthMCP](https://github.com/iddogino/HealthMCP) | Free iPhone app that bridges Apple Health to AI assistants over MCP with a user-held encryption key. | Apple Watch | MIT | 0 | 2026-12 |
| [healthsql](https://github.com/declankra/healthsql) | Turns Apple Health into a local SQLite database that agents can query with SQL or over MCP. | Apple Watch | MIT | 0 | 2026-12 |
| [vitals-for-ai-server](https://github.com/mengchangfeng/vitals-for-ai-server) | Self-hostable server for the Vitals for AI iPhone app: encrypted Apple Health summaries behind a remote MCP endpoint. | Apple Watch | MIT | 0 | 2026-12 |

## COROS

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [coros-mcp](https://github.com/cygnusb/coros-mcp) | MCP server that reads COROS sleep, HRV, daily metrics and activities and manages workouts through the unofficial COROS API. | COROS watches, COROS | MIT | 127 | 2026-11 |
| [COROS-MCP](https://github.com/coroslab/COROS-MCP) | COROS's official MCP server and agent skills, hosted by COROS for its users' training and health data. | COROS watches, COROS | unknown | 94 | 2026-11 |
| [ai-running-coach](https://github.com/xiaolouJB/ai-running-coach) | AI running coach that combines COROS data with Daniels' training formula (Chinese README). | COROS watches | MIT | 32 | 2026-11 |
| [coros-workout-mcp](https://github.com/rowlando/coros-workout-mcp) | MCP server for creating COROS strength workouts through the Training Hub API. | COROS watches | MIT | 29 | 2026-10 |
| [corus-mcp](https://github.com/Dhivakarkd/corus-mcp) | MCP server that gives Claude Desktop and Gemini CLI access to COROS watch data. | COROS watches | unknown | 7 | 2026-01 |
| [coros-running-agent](https://github.com/Noah-wang/coros-running-agent) | Self-hosted COROS running-coach agent with Discord, web and MCP front ends, RAG and long-term memory. | COROS watches | MIT | 6 | 2026-09 |
| [coros-ai-coach](https://github.com/Ericyuanxiang/coros-ai-coach) | MCP server for COROS sleep, HRV, training analysis and plan creation, using the user's login (Chinese README). | COROS watches | MIT | 4 | 2026-05 |
| [pi-coros-running-agent](https://github.com/Noah-wang/pi-coros-running-agent) | Package that connects the Pi agent to a self-hosted COROS running-coach backend. | COROS watches | MIT | 3 | 2026-09 |
| [coros-additional-mcp](https://github.com/Likenttt/coros-additional-mcp) | Unofficial MCP server that uploads FIT and TCX files to COROS Training Hub, which the official MCP cannot do. | COROS watches | MIT | 2 | 2026-09 |
| [coros-running-analysis](https://github.com/njzyshare/coros-running-analysis) | Skill that analyses COROS runs and sleep through the COROS MCP plus the Training Hub web pages (Chinese README). | COROS watches | unknown | 2 | 2026-07 |
| [run-coach](https://github.com/Z3ZEL/run-coach) | AI coach built on the COROS MCP. | COROS watches | unknown | 2 | 2026-11 |
| [running-coach-skill](https://github.com/liumy-qd/running-coach-skill) | Codex skill for COROS running coaching, readiness, HRV and marathon plans. | COROS watches | MIT | 2 | 2026-12 |
| [STRIDE-A-Running-Agent](https://github.com/Azure-aoi/STRIDE-A-Running-Agent) | Local-first running analytics and coaching agent that imports CSV, GPX, TCX or COROS data. | COROS watches | MIT | 2 | 2026-11 |
| [Alfred](https://github.com/Brubbish/Alfred) | Desktop health-rhythm assistant (Tauri) with reminders, COROS data and a scheduled agent for recovery advice. | COROS watches | Apache-2.0 | 1 | 2026-09 |
| [coros-coach](https://github.com/ricvath/coros-coach) | OpenClaw layer for COROS that reads training data, HRV and VO2max for coaching nudges. | COROS watches | unknown | 1 | 2026-04 |
| [coros-mcp](https://github.com/coolexer/coros-mcp) | MCP server that exposes COROS data as tools for Claude. | COROS watches | unknown | 1 | 2026-02 |
| [runlog-ai](https://github.com/Toeplitz/runlog-ai) | Parses COROS FIT, TCX and CSV exports into AI-ready JSON for training analysis. | COROS watches | MIT | 1 | 2026-01 |
| [splitlog](https://github.com/simon-hv/splitlog) | Unofficial command-line tool and MCP server for COROS Training Hub activities and health metrics. | COROS watches | MIT | 1 | 2026-05 |
| [sports-log](https://github.com/zhaojingqian/sports-log) | Logs sports to COROS through the COROS MCP. | COROS watches | unknown | 1 | 2026-08 |
| [ai-coach-agent](https://github.com/ananhushuai-maker/ai-coach-agent) | LangGraph running-coach agent over COROS data with sports-science RAG. | COROS watches | unknown | 0 | 2026-05 |
| [coros-ai-coach](https://github.com/stanghong/coros-ai-coach) | Next.js starter that keeps COROS data as the source and asks the OpenAI API for structured coaching. | COROS watches | MIT | 0 | 2026-08 |
| [coros-coach](https://github.com/magicJoeyL/coros-coach) | Running-coach skill built on the COROS MCP: sleep and load reviews, VDOT paces, weather adjustment (Chinese README). | COROS watches | unknown | 0 | 2026-11 |
| [coros-codex-mcp-bridge](https://github.com/lagrangee/coros-codex-mcp-bridge) | Read-only stdio bridge between the official COROS MCP gateway and Codex. | COROS watches | MIT | 0 | 2026-08 |
| [coros-connect](https://github.com/nqhd3v/coros-connect) | Client that queries COROS health data the way an MCP client would. | COROS watches | unknown | 0 | 2026-11 |
| [coros-langgraph](https://github.com/farhanzainal/coros-langgraph) | LangGraph agent framework that fetches and analyses COROS training data. | COROS watches | unknown | 0 | 2026-07 |
| [coros-mcp](https://github.com/DeclanNelson178/coros-mcp) | Research-stage MCP server for writing structured COROS workouts. | COROS watches | MIT | 0 | 2026-09 |
| [coros-mcp](https://github.com/benniblau/coros-mcp) | COROS Training Hub MCP server and REST API that caches data in SQLite. | COROS watches | unknown | 0 | 2026-08 |
| [coros-mcp](https://github.com/glutamatt/coros-mcp) | MCP server for COROS Training Hub with support for its regional API endpoints. | COROS watches | unknown | 0 | 2026-02 |
| [coros-mcp-go](https://github.com/ytasak/coros-mcp-go) | COROS Training Hub MCP server written in Go. | COROS watches | unknown | 0 | 2026-03 |
| [coros-mcp-shim](https://github.com/bneil/coros-mcp-shim) | FastAPI shim that fixes capability negotiation between newer MCP clients and the COROS MCP's Java SDK. | COROS watches | MIT | 0 | 2026-09 |
| [coros-run-plan-mcp](https://github.com/jgretz/coros-run-plan-mcp) | MCP server that creates, schedules and deletes COROS run and bike workouts from Claude. | COROS watches | unknown | 0 | 2026-06 |
| [coros-sports-data](https://github.com/uxgnod/coros-sports-data) | Codex plugin for COROS sports data with training-readiness analysis. | COROS watches | MIT | 0 | 2026-05 |
| [coros-training-mcp](https://github.com/dholliday3/coros-training-mcp) | MCP server that creates, edits and schedules COROS running workouts and reads sleep, HRV and load. | COROS watches | MIT | 0 | 2026-08 |
| [coros-vault-mcp](https://github.com/morefree24-svg/coros-vault-mcp) | MCP server that keeps a private local vault of COROS running data. | COROS watches | unknown | 0 | 2026-09 |
| [coros-workout-mcp](https://github.com/wtcollote/coros-workout-mcp) | Unofficial COROS workout MCP; its README now points users to the official COROS MCP. | COROS watches | MIT | 0 | 2026-10 |
| [coros-workout-mcp-rs](https://github.com/luis-prates/coros-workout-mcp-rs) | Rust port of rowlando/coros-workout-mcp for creating COROS workouts. | COROS watches | MIT | 0 | 2026-08 |
| [coros_mcp](https://github.com/ashvinrajasiri/coros_mcp) | Personal COROS MCP server that creates and schedules strength workouts. | COROS watches | unknown | 0 | 2026-07 |
| [CorosWidgets](https://github.com/coderang-gk/CorosWidgets) | Android widgets and AI run coach for COROS data. | COROS watches | unknown | 0 | 2026-10 |
| [dsh-coros](https://github.com/xsnnnnnn/dsh-coros) | DeepSeek Harness plugin that bridges the official COROS MCP with on-device OAuth login. | COROS watches | MIT | 0 | 2026-12 |
| [dsh-coros-gui](https://github.com/ppxinashin/dsh-coros-gui) | Browser OAuth login that brings COROS MCP tools into DeepSeek Harness conversations. | COROS watches | MIT | 0 | 2026-10 |
| [dsh-coros-mcp](https://github.com/red-tassel-zhang/dsh-coros-mcp) | Proxy that fixes a JSON-schema error so the official COROS MCP works in DeepSeek Harness (Chinese README). | COROS watches | MIT | 0 | 2026-10 |
| [local-coros-mcp](https://github.com/zhaojingqian/local-coros-mcp) | Workspace for analysing COROS data that reads through the official MCP and keeps analysis on the user's server. | COROS watches | unknown | 0 | 2026-06 |
| [recover-radar](https://github.com/AnpingWhale/recover-radar) | Native macOS sleep and recovery radar with widgets, fed by the COROS MCP. | COROS watches | MIT | 0 | 2026-10 |

## Withings

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [withings-mcp](https://github.com/akutishevsky/withings-mcp) | MCP server for Withings health data. | Withings scales, Withings watches, Withings | MIT | 49 | 2026-09 |
| [homebridge-withings-air-quality](https://github.com/dhayab/homebridge-withings-air-quality) (archived) | Homebridge plugin that shows air-quality data from a Withings WS-50 body analyser as HomeKit sensors. | Withings WS-50 | MIT | 17 | 2021-06 |
| [withings-mcp](https://github.com/davidmosiah/withings-mcp) | Unofficial local-first Withings MCP server for health, sleep and activity. | Withings scales, Withings watches, Withings | MIT | 6 | 2026-12 |
| [withings-agent-sync](https://github.com/yaeloss/withings-agent-sync) | Python command-line tool that syncs Withings metrics to local JSON for agents. | Withings scales, Withings watches | MIT | 2 | 2026-10 |
| [withings-mcp](https://github.com/gchallen/withings-mcp) | MCP client for Withings scale weight and body composition. | Withings scales, Withings watches | unknown | 2 | 2025-09 |
| [homebridge-withings-environment-data](https://github.com/LuudJacobs/homebridge-withings-environment-data) | Homebridge plugin that shows CO2 and room-temperature readings from a Withings WS-50 scale as HomeKit sensors. | Withings WS-50 | MIT | 1 | 2026-12 |
| [n8n-nodes-withings](https://github.com/schimmmi/n8n-nodes-withings) | n8n node for the Withings API with built-in OAuth2 sign-in, for a person's Withings health data. | Withings | MIT | 1 | 2026-11 |
| [withings-mcp](https://github.com/partymola/withings-mcp) | Withings MCP server with OAuth, a local cache and trend analysis. | Withings scales, Withings watches | GPL-3.0 | 1 | 2026-12 |
| [withings-mcp](https://github.com/stefanocaronia/withings-mcp) | Local MCP server that gives Claude read access to Withings measurements, activity and sleep. | Withings scales, Withings watches | MIT | 1 | 2026-09 |
| [withings-mcp-server](https://github.com/Schimmilab/withings-mcp-server) | MCP server for the Withings Health API. | Withings scales, Withings watches | MIT | 1 | 2026-11 |
| [kcal](https://github.com/aktersnurra/kcal) | Authenticated MCP nutrition ledger for meals and weigh-ins with Withings weight sync, in OCaml. | Withings scales, Withings watches | MIT | 0 | 2026-12 |
| [mcp-server-withings](https://github.com/borgels/mcp-server-withings) | Withings MCP server with per-user OAuth. | Withings scales, Withings watches | unknown | 0 | 2026-12 |
| [mcp-withings](https://github.com/owenobyrne/mcp-withings) | MCP server wrapping the Withings Health API. | Withings scales, Withings watches | unknown | 0 | 2026-07 |
| [mcp_withings](https://github.com/IcaroBichir/mcp_withings) | Withings MCP server for body composition, activity, workouts and sleep. | Withings scales, Withings watches | unknown | 0 | 2026-11 |
| [personal-health-data-mcp](https://github.com/emilniclashofseth/personal-health-data-mcp) (archived) | Community MCP plugin for read-only access to Withings data through the user's own developer app. | Withings scales, Withings watches | unknown | 0 | 2026-10 |
| [wellspring-mcp](https://github.com/jomargon/wellspring-mcp) | MCP server for health services, starting with Withings. | Withings scales, Withings watches | Apache-2.0 | 0 | 2026-10 |
| [withings](https://github.com/withingscli/withings) | Agent-first command-line tool and MCP server for the Withings API. | Withings scales, Withings watches | Apache-2.0 | 0 | 2026-12 |
| [withings-mcp](https://github.com/M1Z8N/withings-mcp) | MCP server for a Withings scale. | Withings scales, Withings watches | MIT | 0 | 2026-07 |
| [withings-mcp](https://github.com/Npab19/withings-mcp) | Withings MCP server with OAuth 2.0. | Withings scales, Withings watches | MIT | 0 | 2026-03 |
| [withings-mcp](https://github.com/YpsilonTM/withings-mcp) | Withings MCP server for scale and watch data including intraday vitals. | Withings scales, Withings watches | MIT | 0 | 2026-10 |
| [withings-mcp](https://github.com/bigshanu/withings-mcp) | MCP server that connects Claude to Withings data. | Withings scales, Withings watches | unknown | 0 | 2026-06 |
| [withings-mcp](https://github.com/brianokelly1/withings-mcp) | Local MCP server exposing Withings scale data to Claude. | Withings scales, Withings watches | unknown | 0 | 2026-08 |
| [withings-mcp](https://github.com/bromanko/withings-mcp) | Personal Withings MCP server. | Withings scales, Withings watches | unknown | 0 | 2026-04 |
| [withings-mcp](https://github.com/insalata-fresca/withings-mcp) | Read-only Withings body-composition MCP server over streamable HTTP. | Withings scales, Withings watches | MIT | 0 | 2026-09 |
| [withings-mcp](https://github.com/jamesdelevoryas/withings-mcp) | Withings MCP server for scale, sleep, activity and heart data. | Withings scales, Withings watches | unknown | 0 | 2026-10 |
| [withings-mcp](https://github.com/jlricon/withings-mcp) | MCP server for Withings weight data. | Withings scales, Withings watches | unknown | 0 | 2026-02 |
| [withings-mcp](https://github.com/jlxq0/withings-mcp) | Rust MCP server for Withings body metrics on the official API. | Withings scales, Withings watches | MIT | 0 | 2026-10 |
| [withings-mcp](https://github.com/madebydia/withings-mcp) | Read-only MCP server for Withings weight and body-composition history. | Withings scales, Withings watches | MIT | 0 | 2026-07 |
| [withings-mcp](https://github.com/mrstevefay/withings-mcp) | MCP server for Withings weight, blood pressure, activity and workouts. | Withings scales, Withings watches | unknown | 0 | 2026-10 |
| [withings-mcp](https://github.com/thomascoverstone/withings-mcp) | Withings MCP server as local Python or a Cloudflare Worker, read-only. | Withings scales, Withings watches | MIT | 0 | 2026-11 |
| [withings-mcp-server](https://github.com/mattia-bugossi/withings-mcp-server) | Withings MCP server with OAuth2. | Withings scales, Withings watches | unknown | 0 | 2026-05 |
| [withings-sync](https://github.com/rgryta/withings-sync) | Read-only MCP server and ingester over a local Withings measurement archive. | Withings scales, Withings watches | unknown | 0 | 2026-12 |
| [Withings MCP](https://mcp.withings.com/mcp) | MCP endpoint on Withings' own domain that signs users in through their Withings account; undocumented. | Withings | proprietary, registration |  |  |

## Zepp, Amazfit and Xiaomi

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [mi_fitness_data_bridge](https://github.com/shkyyy18/mi_fitness_data_bridge) | Unofficial Mi Fitness export to SQLite, CSV and JSON with a local MCP server. | Amazfit watches, Xiaomi Smart Band, Xiaomi | unknown | 91 | 2026-12 |
| [mi-fitness-mcp-cn](https://github.com/HUAYUE1024/mi-fitness-mcp-cn) | Local Mi Fitness hub with MCP, REST and a dashboard, signed in by QR code (Chinese README). | Amazfit watches, Xiaomi Smart Band, Xiaomi | MIT | 45 | 2026-12 |
| [mi-fitness-mcp-cn](https://github.com/binglua/mi-fitness-mcp-cn) | Mi Fitness MCP server adapted for China-region accounts, with sleep and workout sync (Chinese README). | Amazfit watches, Xiaomi Smart Band | MIT | 21 | 2026-11 |
| [miband-mcp](https://github.com/kirisawa-subaru/miband-mcp) | Mi Band MCP server that reads the band through Gadgetbridge, with USB sync and guided setup (Chinese README). | Mi Band, Amazfit watches, Xiaomi Smart Band | AGPL-3.0 | 21 | 2026-09 |
| [zepp-life-mcp](https://github.com/kubulashvili/zepp-life-mcp) | MCP server for Zepp Life data. | Amazfit watches, Xiaomi Smart Band | MIT | 17 | 2026-08 |
| [zepp-mcp](https://github.com/DhavalBhimani44/zepp-mcp) | MCP server for Zepp and Amazfit workouts, sleep stages and heart rate. | Amazfit watches, Xiaomi Smart Band | MIT | 11 | 2026-10 |
| [mi-fitness-mcp](https://github.com/kubulashvili/mi-fitness-mcp) | MCP server for Mi Fitness data. | Amazfit watches, Xiaomi Smart Band | MIT | 8 | 2026-08 |
| [zepp-health-skill](https://github.com/n0Pnyk/zepp-health-skill) | LLM health-analysis skill for Zepp and Amazfit wearables. | Amazfit watches, Xiaomi Smart Band, Amazfit | MIT | 8 | 2026-10 |
| [amazfit-mcp](https://github.com/MatheuslFavaretto/amazfit-mcp) | MCP server that turns Claude into a training analyst over Amazfit data. | Amazfit watches, Xiaomi Smart Band | MIT | 2 | 2026-07 |
| [mi-fitness-mcp-enhance](https://github.com/ai-dachui/mi-fitness-mcp-enhance) | Enhanced Mi Fitness MCP server for China-region accounts (Chinese README). | Amazfit watches, Xiaomi Smart Band | MIT | 2 | 2026-11 |
| [zepp-mcp](https://github.com/drfittri/zepp-mcp) | MCP server for Zepp and Amazfit workouts, steps, sleep, heart rate and GPS tracks. | Amazfit watches, Xiaomi Smart Band | unknown | 2 | 2026-11 |
| [hypr-watch](https://github.com/cravenceiling/hypr-watch) | Android companion that replaces Mi Fitness for the Redmi Watch 5 Active, talking to the watch over Bluetooth, with a local MCP. | Amazfit watches, Xiaomi Smart Band, Redmi Watch 5 Active | MIT | 1 | 2026-11 |
| [mi-fitness-companion](https://github.com/Lianne0106/mi-fitness-companion) | Xiaomi watch data to an AI agent that chats on WeChat. | Amazfit watches, Xiaomi Smart Band | unknown | 1 | 2026-07 |
| [mi-fitness-health](https://github.com/This-weiyuqing/mi-fitness-health) | Local Mi Fitness sync and charts with MCP and REST (Chinese README). | Amazfit watches, Xiaomi Smart Band | MIT | 1 | 2026-10 |
| [mi-health-mcp](https://github.com/lyizhuo/mi-health-mcp) | Local-first Xiaomi health hub for agents with REST, MCP and scheduled sync. | Amazfit watches, Xiaomi Smart Band | MIT | 1 | 2026-11 |
| [mi-sleep-sync](https://github.com/zelton02/mi-sleep-sync) | Self-hosted Mi Fitness sleep sync with stages and optional Hermes integration. | Amazfit watches, Xiaomi Smart Band | GPL-3.0 | 1 | 2026-09 |
| [muse-xiaomi-health-bridge](https://github.com/ZXEB/muse-xiaomi-health-bridge) | Read-only Mi Fitness bridge for an agent, over MCP and REST. | Amazfit watches, Xiaomi Smart Band | unknown | 1 | 2026-11 |
| [running-portal](https://github.com/hram/running-portal) | Local portal for Mi Fitness running data with an AI coach through the Claude Code CLI. | Amazfit watches, Xiaomi Smart Band | MIT | 1 | 2026-09 |
| [zepplife-mcp](https://github.com/joserconde/zepplife-mcp) | FastMCP server for Zepp Life (Mi Fit) account data (Spanish README). | Amazfit watches, Xiaomi Smart Band | unknown | 1 | 2026-07 |
| [Amazfit-lens-mcp](https://github.com/Akshit-Gupta-2005/Amazfit-lens-mcp) | Local MCP engine for Amazfit data with caching around phone sync delays. | Amazfit watches, Xiaomi Smart Band | unknown | 0 | 2026-11 |
| [amazfit-mcp](https://github.com/fjuliofontes/amazfit-mcp) | MCP server for Zepp and Amazfit data that can also manage workout templates. | Amazfit watches, Xiaomi Smart Band | MIT | 0 | 2026-12 |
| [mi-fitness-mcp](https://github.com/kaarlyz/mi-fitness-mcp) | Offline-first SQLite MCP server for Xiaomi Mi Fitness band and watch data. | Amazfit watches, Xiaomi Smart Band | MIT | 0 | 2026-12 |
| [mi-health-mcp](https://github.com/MarceloJesse/mi-health-mcp) | Hardened fork of lyizhuo/mi-health-mcp for Mi Fitness data. | Amazfit watches, Xiaomi Smart Band | MIT | 0 | 2026-12 |
| [mi-health-mcp](https://github.com/Tyleraltight/mi-health-mcp) | Personal Mi Fitness MCP server on Cloudflare Workers with daily reports. | Amazfit watches, Xiaomi Smart Band | GPL-3.0 | 0 | 2026-12 |
| [zepp-cloud-mcp](https://github.com/aryarfani/zepp-cloud-mcp) | Self-hosted MCP server for Amazfit and Zepp health, sleep, recovery and workouts with a dashboard. | Amazfit watches, Xiaomi Smart Band | AGPL-3.0 | 0 | 2026-10 |
| [zepp-gateway](https://github.com/forumi0721/zepp-gateway) | Single client that wraps several Zepp MCP servers behind one token. | Amazfit watches, Xiaomi Smart Band | unknown | 0 | 2026-12 |
| [zepp-health-agent](https://github.com/vamostibor03/zepp-health-agent) | Pulls Amazfit data into SQLite and sends a daily LLM report to Telegram. | Amazfit watches, Xiaomi Smart Band | MIT | 0 | 2026-09 |
| [zepp-mcp](https://github.com/Adisudirta/zepp-mcp) | MCP server for Zepp and Amazfit health data, built with Hono. | Amazfit watches, Xiaomi Smart Band | unknown | 0 | 2026-08 |
| [zepp-mcp](https://github.com/frankherchet/zepp-mcp) | Self-hosted FastMCP server for Zepp and Amazfit data over the reverse-engineered API. | Amazfit watches, Xiaomi Smart Band | MIT | 0 | 2026-09 |
| [zepp-mcp](https://github.com/imastarboy97/zepp-mcp) | Free Zepp MCP server for asking Claude about stress, heart rate and sleep. | Amazfit watches, Xiaomi Smart Band | unknown | 0 | 2026-06 |
| [zepp-mcp](https://github.com/kyosuke25/zepp-mcp) | Personal read-only Zepp MCP server for Cloudflare Workers. | Amazfit watches, Xiaomi Smart Band | MIT | 0 | 2026-11 |
| [zepp-mcp-go](https://github.com/kondratjev/zepp-mcp-go) | Read-only Zepp MCP server in Go for activity, sleep, HRV, readiness, stress and workouts. | Amazfit watches, Xiaomi Smart Band | MIT | 0 | 2026-12 |
| [zepp-sleep-llm-analysis](https://github.com/paulgarghe23/zepp-sleep-llm-analysis) (archived) | ETL pipeline for Zepp sleep data that emails weekly LLM summaries. | Amazfit watches, Xiaomi Smart Band | unknown | 0 | 2025-12 |

## Oura

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [MCP-oura](https://github.com/YuzeHao2023/MCP-oura) | MCP server for the Oura API. | Oura Ring, Oura | MIT | 116 | 2026-05 |
| [OuraClaw](https://github.com/rickybloomfield/OuraClaw) | Oura plugin and skill for OpenClaw covering sleep, readiness, activity and stress. | Oura Ring, Oura | MIT | 56 | 2026-04 |
| [oura-mcp](https://github.com/elizabethtrykin/oura-mcp) | MCP server for Oura Ring data. | Oura Ring, Oura | unknown | 52 | 2025-03 |
| [oura-ring-mcp](https://github.com/mitchhankins01/oura-ring-mcp) | Oura MCP server with analysis tools. | Oura Ring, Oura | unknown | 39 | 2026-02 |
| [oura-mcp-server](https://github.com/tomekkorbak/oura-mcp-server) | MCP server for the Oura API. | Oura Ring, Oura | MIT | 38 | 2025-02 |
| [oura-mcp-server](https://github.com/rajvirtual/oura-mcp-server) | Oura Ring MCP server. | Oura Ring, Oura | unknown | 15 | 2025-05 |
| [oura-mcp-server](https://github.com/madebydia/oura-mcp-server) (archived) | Oura MCP server for poke.com and other agents. | Oura Ring, Oura | MIT | 9 | 2026-07 |
| [oura-cli](https://github.com/drakulavich/oura-cli) | Local Oura command-line tool with JSON output for people and agents. | Oura Ring, Oura | MIT | 8 | 2026-12 |
| [oura-analytics-skill](https://github.com/kesslerio/oura-analytics-skill) | Agent skill that reads Oura sleep, readiness and HRV and raises alerts. | Oura | Apache-2.0 | 6 | 2026-07 |
| [oura-mcp](https://github.com/davidmosiah/oura-mcp) | Local-first MCP server for Oura readiness, sleep and HRV. | Oura Ring, Oura | MIT | 6 | 2026-12 |
| [oura-mcp](https://github.com/daveremy/oura-mcp) | Oura command-line tool, MCP server and Claude Code skill. | Oura Ring | MIT | 5 | 2026-08 |
| [oura-ring-mcp-server](https://github.com/nwthomas/oura-ring-mcp-server) | Oura API MCP server. | Oura Ring | GPL-3.0 | 4 | 2026-12 |
| [open-oura](https://github.com/stanica/open-oura) | Clean-room Claude skill for rebuilding Oura Gen3 sleep tracking from the ring over Bluetooth, with no app or cloud. | Oura Ring | MIT | 3 | 2026-06 |
| [oura-mcp-server](https://github.com/trenerok/oura-mcp-server) | MCP server for Oura API v2: sleep, activity, readiness, heart rate and stress. | Oura Ring | MIT | 3 | 2026-02 |
| [oura-mcp](https://github.com/Rajskij/oura-mcp) | Remote MCP server for asking about Oura data in ChatGPT or Claude. | Oura Ring | MIT | 2 | 2026-11 |
| [Sleep Climate](https://github.com/papptronix/ha-sleep-climate) | Home Assistant integration that adjusts bed heater and cooler programs using Oura sleep data. | Oura | MIT | 2 | 2026-12 |
| [oura](https://github.com/ouracli/oura) | Agent-first command-line tool and MCP server for Oura API v2 that can run on Oura's sandbox. | Oura Ring | Apache-2.0 | 1 | 2026-12 |
| [oura-mcp](https://github.com/YasuakiOmokawa/oura-mcp) | MCP server for Oura API v2. | Oura Ring | MIT | 1 | 2026-08 |
| [oura-mcp-server](https://github.com/Schimmilab/oura-mcp-server) | MCP server for Oura data with analysis and recovery tools. | Oura | MIT | 1 | 2026-11 |
| [oura-ring-mcp](https://github.com/royreznik/oura-ring-mcp) | Read-only Oura MCP server. | Oura Ring | unknown | 1 | 2026-11 |
| [oura-ring-mcp-server](https://github.com/jordanburke/oura-ring-mcp-server) (archived) | Oura MCP server, now moved into sapientsai/mcp-servers. | Oura Ring | MIT | 1 | 2026-11 |
| [mcpforoura](https://github.com/Smirnov-Labs/mcpforoura) | Hosted multi-tenant Oura MCP server on Cloudflare Workers. | Oura Ring, Oura | MIT | 0 | 2026-10 |
| [oura-mcp](https://github.com/proscar87/oura-mcp) | Oura v2 API as an MCP server that paginates, fixes date ranges and flags missing data. | Oura Ring | MIT | 0 | 2026-11 |
| [oura-mcp-for-claude](https://github.com/Jerebearz/oura-mcp-for-claude) | Private Oura connector for Claude, including mobile, on Cloudflare Workers. | Oura Ring | MIT | 0 | 2026-12 |
| [oura-ring-python-mcp](https://github.com/osjayaprakash/oura-ring-python-mcp) | Python MCP server for Oura data with OAuth2. | Oura Ring | MIT | 0 | 2026-09 |
| [oura_mcp](https://github.com/AntVsl/oura_mcp) | MCP server for Oura sleep, readiness, HRV and resting heart rate. | Oura Ring | MIT | 0 | 2026-12 |
| [Oura MCP by usefulapi](https://usefulapi.io/oura) | Read sleep, readiness, activity, stress, heart rate and workouts from the Oura Ring. | Oura | unknown |  |  |

## Strava

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [strava-mcp](https://github.com/r-huijts/strava-mcp) | The most widely used Strava MCP server. | heart-rate, activity, gps | MIT | 511 | 2026-12 |
| [strava-mcp](https://github.com/kw510/strava-mcp) | Strava MCP server with OAuth on Cloudflare Workers. | heart-rate, activity, gps | MIT | 26 | 2025-04 |
| [strava-mcp-server](https://github.com/tomekkorbak/strava-mcp-server) | MCP server for the Strava API. | heart-rate, activity, gps | MIT | 25 | 2025-06 |
| [mcp-strava](https://github.com/MariyaFilippova/mcp-strava) | MCP server linking the Strava API and Claude Desktop. | heart-rate, activity, gps | unknown | 22 | 2026-07 |
| [strava-mcp](https://github.com/gabeperez/strava-mcp) | Personal Strava MCP server with a dashboard and per-user MCP URLs. | heart-rate, activity, gps | MIT | 19 | 2026-12 |
| [chathletique-mcp](https://github.com/colinfrisch/chathletique-mcp) | Strava coaching MCP server that won a Mistral hackathon. | heart-rate, activity, gps | unknown | 16 | 2025-09 |
| [mcpacer](https://github.com/wernerpe/mcpacer) | AI running coach that connects Claude to Strava. | heart-rate, activity, gps | MIT | 12 | 2026-10 |
| [strava-mcp-vault](https://github.com/pete-builds/strava-mcp-vault) | Strava MCP server with SQLite caching, token refresh and rate-limit handling. | heart-rate, activity, gps | MIT | 11 | 2026-12 |
| [strava-mcp](https://github.com/eddmann/strava-mcp) | MCP server for Strava activities, segments, routes and training analysis. | heart-rate, activity, gps | MIT | 9 | 2026-05 |
| [coach](https://github.com/t-ded/coach) | Personal AI coaching app kept current through the Strava API. | heart-rate, activity, gps | MIT | 6 | 2026-07 |
| [strava-mcp-server](https://github.com/ctvidic/strava-mcp-server) | MCP server for the Strava API. | heart-rate, activity, gps | MIT | 6 | 2025-03 |
| [strava-mcp](https://github.com/lyledean1/strava-mcp) | Strava MCP server with local caching. | heart-rate, activity, gps | GPL-3.0 | 5 | 2025-12 |
| [stravachat](https://github.com/mountcrow/stravachat) | MCP integration for Strava. | heart-rate, activity, gps | unknown | 5 | 2026-02 |
| [strava-mcp](https://github.com/yorrickjansen/strava-mcp) | MCP server for Strava. | heart-rate, activity, gps | MIT | 4 | 2025-03 |
| [mcp-strava](https://github.com/adrienlupo/mcp-strava) | Minimal Strava MCP server with seven tools. | heart-rate, activity, gps | MIT | 3 | 2026-03 |
| [oh-my-personal-best](https://github.com/seungwee-choi/oh-my-personal-best) | Claude Code plugin that reads years of Strava training and builds a safety-checked marathon plan. | heart-rate, activity, gps | MIT | 3 | 2026-12 |
| [strava-mcp](https://github.com/JonoCX/strava-mcp) | Strava MCP for Claude Desktop. | heart-rate, activity, gps | Apache-2.0 | 3 | 2025-04 |
| [strava-mcp](https://github.com/davidmosiah/strava-mcp) | MCP server for Strava activities, segments and history. | Strava | MIT | 3 | 2026-12 |
| [strava-mcp](https://github.com/mike-keefe/strava-mcp) | Remote Strava MCP server on Cloudflare Workers. | heart-rate, activity, gps | MIT | 3 | 2026-04 |
| [strava-mcp](https://github.com/ArjanLig/strava-mcp) | Strava MCP server with load analysis and weekly plans. | heart-rate, activity, gps | MIT | 1 | 2026-03 |
| [strava-mcp](https://github.com/cotlet-connect/strava-mcp) | Strava MCP server that needs no Strava API key. | heart-rate, activity, gps | unknown | 0 | 2026-11 |
| [strava-mcp](https://github.com/ljcl/strava-mcp) | Strava MCP server with documentation site and CI. | heart-rate, activity, gps | MIT | 0 | 2026-12 |
| [strava-mcp-bridge](https://github.com/millerchou/strava-mcp-bridge) | Lets Codex and OpenCode use Strava's official MCP without a developer app, keeping tokens in the macOS keychain. | heart-rate, activity, gps | MIT | 0 | 2026-07 |
| [HAPI Strava MCP Server](https://run.mcp.com.ai) | Strava MCP tools for AI: athletes, activities, segments, clubs, routes. Powered by HAPI MCP server. | Strava | unknown |  |  |
| [Strava MCP Connector](https://support.strava.com/hc/en-us/articles/15401531-strava-mcp-connector) | Strava's own hosted MCP connector that lets Claude and Gemini read a subscriber's activities and training stats. | heart-rate, activity, gps | proprietary, paid |  |  |
| [Strava MCP Server and API by Cotlet](https://cotlet.dev/integrations/strava-api-mcp-server) | Strava running cycling activity tracking MCP server: list activities, update activity gear. | Strava | unknown |  |  |

## WHOOP

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [whoop-mcp](https://github.com/shashankswe2020-ux/whoop-mcp) | Read-only WHOOP MCP server for recovery, sleep, HRV, strain and workouts in Claude, Codex and Copilot. | WHOOP | MIT | 188 | 2026-12 |
| [totem](https://github.com/thebriangao/totem) | Self-run WHOOP MCP server for Claude, ChatGPT and other apps, set up with one command. | WHOOP | unknown | 147 | 2026-11 |
| [whooper-2.0](https://github.com/EazyLee30/whooper-2.0) | WHOOP coaching plugin for ChatGPT and Codex. | WHOOP | unknown | 108 | 2026-12 |
| [whoopskill](https://github.com/koala73/whoopskill) | Command-line tool for WHOOP's REST API meant to be taught to agents as a skill. | WHOOP | unknown | 48 | 2026-01 |
| [whoop-mcp-server](https://github.com/ctvidic/whoop-mcp-server) | Python MCP server for the WHOOP API. | WHOOP | unknown | 30 | 2025-03 |
| [whoop-mcp-server](https://github.com/RomanEvstigneev/whoop-mcp-server) | MCP server that connects WHOOP data to Claude Desktop. | WHOOP | MIT | 28 | 2025-07 |
| [whoop-mcp-server](https://github.com/yuridivonis/whoop-mcp-server) | Self-hosted WHOOP MCP server for Claude, ChatGPT and other apps. | WHOOP | MIT | 22 | 2026-12 |
| [whoop-mcp-server-claude](https://github.com/nissand/whoop-mcp-server-claude) | WHOOP MCP server for Claude Desktop with OAuth and 18 API endpoints. | WHOOP | MIT | 16 | 2025-08 |
| [whoop-mcp](https://github.com/davidmosiah/whoop-mcp) | Local-first MCP server for WHOOP recovery, HRV and sleep. | WHOOP | MIT | 15 | 2026-11 |
| [whoop-mcp](https://github.com/JedPattersonn/whoop-mcp) | MCP server for WHOOP biometric data. | WHOOP | MIT | 13 | 2025-10 |
| [whoop-mcp-poke](https://github.com/kabirrgrover/whoop-mcp-poke) | Connects WHOOP data to the Poke assistant over MCP. | WHOOP | MIT | 5 | 2025-11 |
| [whoop-my-ai](https://github.com/ericporres/whoop-my-ai) | WHOOP MCP server with a health-gate pattern that makes an AI aware of the user's capacity. | WHOOP | MIT | 4 | 2026-06 |
| [omi-whoop-app](https://github.com/BasedHardware/omi-whoop-app) | Omi app integration that answers questions about WHOOP recovery, strain and sleep in Omi chat. | WHOOP | unknown | 3 | 2026-01 |
| [whoop-mcp](https://github.com/nchemb/whoop-mcp) | WHOOP MCP server with an OAuth relay so no WHOOP app registration is needed, and a SQLite cache. | WHOOP | MIT | 3 | 2026-09 |
| [whoop-mcp-server](https://github.com/rajdeepmondaldotcom/whoop-mcp-server) | MCP server for questions about WHOOP data. | WHOOP | MIT | 2 | 2026-06 |
| [@jorgecastilla/whoop-mcp](https://github.com/jorgedcb/whoop) | MCP server for the WHOOP API covering recovery, sleep, strain, workouts and profile. | WHOOP | MIT | 1 | 2026-09 |
| [mcp-server-whoop](https://github.com/Yadheedhya06/mcp-server-whoop) | Local read-only WHOOP MCP server with OAuth. | WHOOP | MIT | 1 | 2026-10 |
| [whoop-mcp](https://github.com/oryanomer1/whoop-mcp) | Read-only WHOOP MCP server for recovery, sleep, strain, workouts and trends. | WHOOP | MIT | 1 | 2026-11 |
| [whoop-mcp](https://github.com/AshwanthramKL/whoop-mcp) | Read-only WHOOP v2 MCP server with a SQLite cache and CSV, JSONL and Parquet exports. | WHOOP | MIT | 0 | 2026-07 |
| [whoop-mcp](https://github.com/cunicopia-dev/whoop-mcp) | WHOOP MCP server that syncs recovery, sleep and workouts to Postgres. | WHOOP | MIT | 0 | 2026-09 |
| [whoop-mcp](https://github.com/mcp-dir/whoop-mcp) | Read-only WHOOP MCP server on the official v2 API. | WHOOP | MIT | 0 | 2026-08 |
| [whoop-mcp](https://github.com/souravpn/whoop-mcp) | MCP server that gives Claude WHOOP recovery, sleep, strain and workouts. | WHOOP | unknown | 0 | 2026-05 |
| [WHOOP MCP by usefulapi](https://usefulapi.io/whoop) | Read WHOOP recovery, sleep, cycles, workouts and body measurements. | WHOOP | unknown |  |  |
| [WHOOP MCP Server and API by Cotlet](https://cotlet.dev/integrations/whoop-api-mcp-server) | WHOOP fitness and recovery tracking MCP server: get day summary, list recoveries, list sleeps. | WHOOP | unknown |  |  |
| [WHOOP — MissingMCP](https://missingmcp.com/whoop) | WHOOP recovery, strain, sleep and workouts in Claude via official WHOOP OAuth. Free, open source. | WHOOP | unknown |  |  |
| [whoop-mcp](https://crates.io/crates/whoop-mcp) | Read-only MCP server giving AI assistants WHOOP recovery, sleep, HRV, strain and workout data. | WHOOP | MIT |  |  |

## Fitbit and Google Health

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [google-health-mcp](https://github.com/davidmosiah/google-health-mcp) | Local MCP server for the Google Health API v4 covering Fitbit trackers and Pixel Watch. | Fitbit, Pixel Watch | MIT | 91 | 2026-12 |
| [mcp-fitbit](https://github.com/TheDigitalNinja/mcp-fitbit) | MCP server that gives assistants Fitbit activity, sleep and heart data. | Fitbit, Pixel Watch | MIT | 34 | 2025-05 |
| [google-health-fitbit-mcp](https://github.com/BerkKilicoglu/google-health-fitbit-mcp) | Read-only MCP server for Fitbit and Pixel Watch data through the Google Health API, keeping tokens on the user's machine. | Fitbit, Pixel Watch | MIT | 20 | 2026-08 |
| [resiyhome-health-sync](https://github.com/ResiyHome/resiyhome-health-sync) | Read-only Home Assistant integration for Google Health data. |  | MIT | 19 | 2026-08 |
| [FitbitHRtoWS](https://github.com/200Tigersbloxed/FitbitHRtoWS) (quiet) | Forwards Fitbit heart-rate data to a WebSocket. | Fitbit | unknown | 12 | 2022-04 |
| [fitbit-mcp](https://github.com/NitayRabi/fitbit-mcp) | Unofficial Fitbit MCP server. | Fitbit, Pixel Watch | MIT | 10 | 2025-08 |
| [LLM_FitBit](https://github.com/Ildaron/LLM_FitBit) | Early project to feed Fitbit data to large language models. | Fitbit, Pixel Watch | unknown | 8 | 2026-03 |
| [fitbit-air-coach](https://github.com/V4ikartana/fitbit-air-coach) | Unofficial toolkit that syncs Fitbit Air data from the Google Health API v4 into SQLite and coaches through Claude over MCP. | Fitbit, Pixel Watch, Fitbit Air | Apache-2.0 | 6 | 2026-10 |
| [google-health-connector](https://github.com/bestony/google-health-connector) | MCP server that lets AI agents use a user's Google Health data. |  | unknown | 6 | 2026-11 |
| [fitbit-google-health-mcp](https://github.com/deslabpro-max/fitbit-google-health-mcp) | Personal MCP connector for Google Health (Fitbit) data, self-hosted on Cloudflare, for Claude, ChatGPT and Gemini. | Fitbit, Pixel Watch | MIT | 5 | 2026-09 |
| [fitbit-mcp](https://github.com/davidmosiah/fitbit-mcp) | MCP server for Fitbit activity, heart rate, sleep and body data. | Fitbit, Pixel Watch | MIT | 5 | 2026-11 |
| [fitbit-googlehealth-mcp](https://github.com/tachibanayu24/fitbit-googlehealth-mcp) | Fitbit MCP server with photo-driven food logging for Claude mobile, prepared for the Google Health API move. | Fitbit, Pixel Watch | MIT | 4 | 2026-05 |
| [fettle](https://github.com/Deekshith-Dade/fettle) | Local Google Health API sync with a readiness engine and an AI coach for Fitbit and Pixel data. | Fitbit, Pixel Watch | MIT | 3 | 2026-08 |
| [fitbit-analytics-skill](https://github.com/kesslerio/fitbit-analytics-skill) | Agent skill pulling Fitbit sleep, activity and heart rate into reports. | Fitbit | Apache-2.0 | 3 | 2026-12 |
| [google-health-broker](https://github.com/zhanjinfeng/google-health-broker) | Self-hosted multi-user OAuth broker for the Google Health API with a read-only agent API. | Fitbit, Pixel Watch | MIT | 3 | 2026-08 |
| [google-health-hermes-agent-mcp](https://github.com/leo-pe2/google-health-hermes-agent-mcp) | Self-hosted Google Health daily digest with encrypted OAuth storage, baselines, Hermes, Discord and read-only MCP tools. | Fitbit, Pixel Watch | MIT | 3 | 2026-06 |
| [google-health-mcp](https://github.com/gorban-dev/google-health-mcp) | Google Health API MCP server that logs meals from photos and reads sleep and activity. | Fitbit, Pixel Watch | MIT | 3 | 2026-07 |
| [fitbit-mcp](https://github.com/partymola/fitbit-mcp) (archived) | Retired Fitbit Web API MCP server; its author points to partymola/google-health-mcp. | Fitbit, Pixel Watch | GPL-3.0 | 2 | 2026-08 |
| [google-health-mcp](https://github.com/akshaygoyal/google-health-mcp) | Google Health API MCP server for self-hosting on Cloudflare Workers. | Fitbit, Pixel Watch | MIT | 1 | 2026-06 |
| [google-health-mcp](https://github.com/partymola/google-health-mcp) | Google Health API MCP server with heart rate, SpO2, HRV, ECG and rhythm notifications plus a SQLite cache. | Fitbit, Pixel Watch | GPL-3.0 | 1 | 2026-12 |
| [google-health-mcp](https://github.com/stasnowaczyk/google-health-mcp) | Self-hosted read-only MCP server for Fitbit and Google Health data, running on Cloudflare's free tier. | Fitbit, Pixel Watch | MIT | 1 | 2026-12 |
| [mcp-google-health](https://github.com/amitray007/mcp-google-health) | MCP server for the Google Health API covering Fitbit and Pixel Watch data types, exercise TCX export and paired devices. | Fitbit, Pixel Watch | MIT | 1 | 2026-11 |
| [wakehook](https://github.com/robbeverhelst/wakehook) | Self-hosted webhook that reads a person's sleep data and fires a signed event when they wake up. | Fitbit | MIT | 1 | 2026-12 |
| [Fitbit MCP by usefulapi](https://usefulapi.io/fitbit) | Read Fitbit profile, activity, sleep, heart rate and device data. | Fitbit | unknown |  |  |
| [Google Health Developer MCP](https://developers.google.com/health/mcp) | Google's MCP server that lets coding assistants search the Google Health API docs; it reads no user health data. |  | docs-only |  |  |

## AI pendants and glasses

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [visionclaude](https://github.com/mrdulasolutions/visionclaude) | Local MCP server that streams the camera and microphone of Meta Ray-Ban glasses or an iPhone into a Claude session. | Meta Ray-Ban | MIT | 289 | 2026-05 |
| [beemcp](https://github.com/OkGoDoIt/beemcp) | Unofficial MCP server that lets an assistant search conversations, facts and to-dos captured by a Bee wrist lifelogger. | Bee | MIT | 51 | 2025-03 |
| [claude-code-g2](https://github.com/sam-siavoshian/claude-code-g2) | Runs Claude Code from Even Realities G2 glasses with voice input and the glasses' display as the screen. | Even Realities G2 | MIT | 43 | 2026-11 |
| [mcp-limitless](https://github.com/199-mcp/mcp-limitless) | MCP server over the Limitless pendant API that adds natural date queries, meeting detection and daily summaries of lifelogs. | Limitless Pendant | MIT | 24 | 2025-07 |
| [mcp-limitless-server](https://github.com/boyleryan/mcp-limitless-server) | MCP server that lets an AI tool list and search Limitless pendant lifelogs through the Limitless API. | Limitless Pendant | unknown | 22 | 2025-03 |
| [locus-tether](https://github.com/thecloudcowboy/locus-tether) | Self-hosted replacement for the Omi pendant's cloud: a phone app records over Bluetooth and an MCP server serves transcripts. | Omi | MIT | 17 | 2026-09 |
| [limitless-ai-mcp-server](https://github.com/ericbuess/limitless-ai-mcp-server) | MCP server that gives AI assistants search and retrieval over Limitless pendant recordings. | Limitless Pendant | MIT | 14 | 2025-06 |
| [limitless-mcp-server](https://github.com/manueltarouca/limitless-mcp-server) | MCP server, client and interactive shell for the Limitless lifelog API. | Limitless Pendant | MIT | 14 | 2025-03 |
| [mcp-limitless](https://github.com/maplehilllabs/mcp-limitless) | MCP server for searching and analysing Limitless pendant lifelogs from Claude, run locally or remotely. | Limitless Pendant | MIT | 9 | 2026-02 |
| [looki-mcp](https://github.com/niclydon/looki-mcp) | MCP server for the Looki wearable camera's moments, photos and journal. | Looki | MIT | 5 | 2026-12 |
| [men-g2-ble-gateway](https://github.com/gpsnmeajp/men-g2-ble-gateway) | Python gateway that talks to Even Realities G2 glasses over Bluetooth and exposes them over HTTP, WebSocket and MCP. | Even Realities G2 | MIT | 5 | 2026-06 |
| [omi-mcp](https://github.com/fourcolors/omi-mcp) | MCP server for the Omi pendant API that reads conversations and memories and can create new ones. | Omi | unknown | 4 | 2025-04 |
| [tillys-omi-mcp](https://github.com/tilly-gdf/tillys-omi-mcp) | Stdio MCP server for the Omi platform with 38 tools covering memories, conversations and device settings. | Omi | MIT | 3 | 2026-02 |
| [limitless-mcp-remote](https://github.com/jakerains/limitless-mcp-remote) | Remote MCP server for the Limitless lifelog API, deployable to Cloudflare Workers. | Limitless Pendant | MIT | 2 | 2025-07 |
| [Omi-MCP](https://github.com/Ritesh2351235/Omi-MCP) | MCP server that exposes one user's Omi memories to an assistant. | Omi | unknown | 2 | 2025-04 |
| [beecloud](https://github.com/TheAIMogul/beecloud) | Archives a Bee wearable's data into the user's own Cloudflare account and serves it to agents over MCP. | Bee | MIT | 1 | 2026-11 |
| [limitless-mcp-server](https://github.com/h3ro-dev/limitless-mcp-server) | MCP server that connects assistants to Limitless lifelogs. | Limitless Pendant | MIT | 1 | 2025-06 |
| [bee-ai-auth-mcp](https://github.com/klappy/bee-ai-auth-mcp) | OAuth-protected, self-hostable MCP server that serves a Bee pendant's conversations to MCP clients. | Bee | MIT | 0 | 2026-12 |
| [bee-memory-mcp](https://github.com/MSAbhishek22/bee-memory-mcp) | MCP server that makes Bee wearable memories queryable by any MCP client; companion to the BeeBridge app. | Bee | MIT | 0 | 2026-11 |
| [lifelog-mcp-servers](https://github.com/atakedemo/lifelog-mcp-servers) | Set of MCP servers for lifelogs, starting with the Limitless pendant (Japanese README). | Limitless Pendant | MIT | 0 | 2025-10 |
| [nura-ambient](https://github.com/eddieg73/nura-ambient) | Self-hosted replacement for the Omi cloud pipeline: an Omi-compatible API over SQLite with a memory backend for agents. | Omi | Apache-2.0 | 0 | 2026-10 |
| [omi-mcp](https://github.com/Rahulsharma0810/omi-mcp) | MCP server with extra Omi tools for building memories and conversations from transcript segments. | Omi | unknown | 0 | 2026-05 |

## Health Connect

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [xiaomi-health-connect-bridge](https://github.com/OhiyoX/xiaomi-health-connect-bridge) | Bridge that writes Xiaomi Mi Fitness cloud data into Android Health Connect, with an MCP API. | Xiaomi Mi Band, Amazfit | MIT | 6 | 2026-12 |
| [HealthConnectClaude](https://github.com/lorenzomp7/HealthConnectClaude) | MCP connector that lets Claude read Android Health Connect data synced to Cloudflare Workers (Italian README). | heart-rate, sleep, steps, activity, weight | unknown | 5 | 2026-11 |
| [readme-health-mcp](https://github.com/camellia041002/readme-health-mcp) | Self-hosted read-only bridge that lets MCP clients query Health Connect and app-usage data (Chinese README). | heart-rate, sleep, steps, activity, weight | unknown | 4 | 2026-12 |
| [health-conect-mcp](https://github.com/jellybrewer/health-conect-mcp) | Personal MCP server that ingests Health Connect data from an Android companion app. | heart-rate, sleep, steps, activity, weight | MIT | 2 | 2026-08 |
| [openclaw-healthconnect-bridge](https://github.com/DavideGarbi/openclaw-healthconnect-bridge) | Android app that syncs Health Connect data to OpenClaw over HTTP. | heart-rate, sleep, steps, activity, weight | unknown | 2 | 2026-09 |
| [GymRap-AI-Coach](https://github.com/onurerguden/GymRap-AI-Coach) | AI strength coach with an OAuth-protected MCP server, training analytics and a Health Connect bridge. | heart-rate, sleep, steps, activity, weight | MIT | 1 | 2026-10 |
| [health-ai-bridge-open-source](https://github.com/Chucheny/health-ai-bridge-open-source) | Personal Health Connect bridge with self-hosted storage and a read-only MCP. | heart-rate, sleep, steps, activity, weight | MIT | 1 | 2026-11 |
| [health-connect-mcp](https://github.com/Genetrix16/health-connect-mcp) | Connects Health Connect steps, calories, sleep and heart rate to Claude. | heart-rate, sleep, steps, activity, weight | MIT | 1 | 2026-05 |
| [health-connect-mcp](https://github.com/weissmike/health-connect-mcp) | Read-only MCP server for Health Connect data on Cloudflare Workers with OAuth for claude.ai connectors. | heart-rate, sleep, steps, activity, weight | MIT | 1 | 2026-11 |
| [healthquery](https://github.com/PaysanCorrezien/healthquery) | Self-hosted lossless Health Connect sync with a dashboard and read-only remote MCP. | heart-rate, sleep, steps, activity, weight | MIT | 1 | 2026-08 |
| [ai-health-mcp-relay](https://github.com/imatefx/ai-health-mcp-relay) | Android app plus self-hostable relay that let MCP clients query Health Connect live. | heart-rate, sleep, steps, activity, weight | AGPL-3.0 | 0 | 2026-12 |
| [hcsync-android](https://github.com/shaharfrish6/hcsync-android) | Android client that sends Health Connect data to the user's backend as REST, webhooks or MCP. | heart-rate, sleep, steps, activity, weight | unknown | 0 | 2026-11 |
| [health-connect-bridge](https://github.com/jl6663208-hash/health-connect-bridge) | Health Connect bridge with a Cloudflare Worker remote MCP. | heart-rate, sleep, steps, activity, weight | unknown | 0 | 2026-06 |
| [health-connect-mcp](https://github.com/Dreaming-Codes/health-connect-mcp) | Lets an MCP client read and act on an Android phone through a Cloudflare Worker, including Health Connect. | heart-rate, sleep, steps, activity, weight | Apache-2.0 | 0 | 2026-11 |
| [health-connect-mcp](https://github.com/pricejoshua/health-connect-mcp) | Free self-hosted MCP server that syncs Health Connect into SQLite. | heart-rate, sleep, steps, activity, weight | unknown | 0 | 2026-08 |
| [health-connect-mcp](https://github.com/silentdany/health-connect-mcp) | Local-first Health Connect to MCP bridge for chat bots. | heart-rate, sleep, steps, activity, weight | unknown | 0 | 2026-09 |
| [health-connect-mcp](https://github.com/zhravan/health-connect-mcp) | Read-only MCP server that lets ChatGPT query Health Connect data. | heart-rate, sleep, steps, activity, weight | unknown | 0 | 2026-11 |
| [improved-google-fit-mcp](https://github.com/neuleo/improved-google-fit-mcp) | Google Fit MCP server with automatic token refresh. | heart-rate, sleep, steps, activity, weight | unknown | 0 | 2026-04 |
| [mcp-takeout-googlefit](https://github.com/tskxz/mcp-takeout-googlefit) | MCP server that parses a Google Fit Takeout export. | heart-rate, sleep, steps, activity, weight | unknown | 0 | 2026-08 |
| [openclaw-health-fitness](https://github.com/br4vesirrobin/openclaw-health-fitness) | OpenClaw health and fitness agent with metric tracking and Health Connect import. | heart-rate, sleep, steps, activity, weight | MIT | 0 | 2026-06 |
| [private-fitness-mcp](https://github.com/DavidVillero/private-fitness-mcp) | Self-hosted fitness store fed from Health Connect, with dashboards and MCP tools. | heart-rate, sleep, steps, activity, weight | unknown | 0 | 2026-12 |

## Scales and blood pressure

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [eufy-sync](https://github.com/sturimcode/eufy-sync) | CLI that syncs Eufy smart-scale body composition to Garmin Connect and current weight to Strava and Zwift. | Eufy smart scale | MIT | 15 | 2026-12 |
| [multi_user_scale_router](https://github.com/ronnnnnnnnnnnnn/multi_user_scale_router) | Home Assistant integration that assigns shared smart-scale readings to each household member. | weight | MIT | 12 | 2026-10 |
| [renpho-mcp-server](https://github.com/StartupBros-com/renpho-mcp-server) | MCP server that reads Renpho smart-scale body composition. | Renpho scales | MIT | 10 | 2026-12 |
| [bodycomposition-webapi](https://github.com/lswiderski/bodycomposition-webapi) (quiet) | Web API importing Garmin Connect body-composition data. | Garmin | Apache-2.0 | 8 | 2023-10 |
| [tuya_scale](https://github.com/Korkuttum/tuya_scale) | Home Assistant integration for Tuya smart scales. | Tuya smart scale | MIT | 5 | 2025-07 |
| [withings-aria-importer](https://github.com/triplepoint/withings-aria-importer) (quiet) | Procedure that moves Fitbit body-scale data into the Withings Health Mate app. | Fitbit body scale, Withings | MIT | 5 | 2024-10 |
| [mcp-feelfit](https://github.com/tecnologicachile/mcp-feelfit) | MCP server for FeelFit smart-scale body composition with several accounts. | FeelFit scales | unknown | 2 | 2026-03 |
| [renpho-health-mcp](https://github.com/aniruddh-jammoria/renpho-health-mcp) | Syncs Renpho scale data to local files and exposes it over MCP. | Renpho scales | MIT | 2 | 2026-07 |
| [ha-fitage](https://github.com/lampje25/ha-fitage) | Home Assistant integration for FITAGE smart scales with body-composition sensors and history. | FITAGE | MIT | 1 | 2026-11 |
| [Luma](https://github.com/d3mocide/Luma) | Self-hosted assistant for long-term weight and nutrition management from scales and wearables. | weight | GPL-3.0 | 1 | 2026-12 |
| [bp-health-coach](https://github.com/Redders75/bp-health-coach) | AI blood pressure coaching that works with several language models. | blood-pressure | unknown | 0 | 2026-01 |
| [bptool](https://github.com/mclarkson/bptool) | MCP server for recording and reading blood pressure entries. | blood-pressure | unknown | 0 | 2026-01 |
| [eufylife-scale-mcp](https://github.com/osjayaprakash/eufylife-scale-mcp) | MCP server for EufyLife scale weight and body composition. | eufy scales | MIT | 0 | 2026-09 |
| [mybodycheck-mcp](https://github.com/tkelkermans/mybodycheck-mcp) | MCP server for MyBodyCheck and Terraillon scales through the Fitdays cloud. | Terraillon scales | MIT | 0 | 2026-05 |
| [omron-connect-mcp](https://github.com/aircon-chen/omron-connect-mcp) | MCP server for OMRON connect blood pressure and weight data. | OMRON monitors | GPL-2.0 | 0 | 2026-09 |
| [omron-mcp](https://github.com/risan/omron-mcp) | OMRON blood pressure MCP server for the Claude apps, with a Rust client for OMRON connect. | OMRON monitors | MIT | 0 | 2026-10 |
| [picooc-mcp-go](https://github.com/kondratjev/picooc-mcp-go) | Read-only Picooc MCP server in Go for weight, body composition and blood pressure. | Picooc scales | MIT | 0 | 2026-12 |
| [renpho-mcp](https://github.com/jegork/renpho-mcp) | Read-only MCP server for Renpho scale measurements. | Renpho scales | MIT | 0 | 2026-09 |
| [renpho-mcp-server](https://github.com/ifthenelse/renpho-mcp-server) | Read-only MCP server for Renpho scale and tape data, wrapping an unofficial SDK. | Renpho scales | unknown | 0 | 2026-12 |

## intervals.icu

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [intervals-mcp-server](https://github.com/mvilanova/intervals-mcp-server) | The most widely used intervals.icu MCP server, for Claude and ChatGPT. | heart-rate, hrv, activity | GPL-3.0 | 402 | 2026-08 |
| [intervals-icu-mcp](https://github.com/hhopke/intervals-icu-mcp) (archived) | Retired community intervals.icu MCP server; its author points users to the official connector. | heart-rate, hrv, activity | MIT | 126 | 2026-11 |
| [enduragent](https://github.com/yerzhansa/enduragent) | Self-hosted AI cycling coach on intervals.icu with Telegram and desktop front ends. | heart-rate, hrv, activity | MIT | 54 | 2026-12 |
| [intervalsicugptcoach-public](https://github.com/revo2wheels/intervalsicugptcoach-public) | Deterministic endurance coaching engine over Intervals.icu data, exposed to AI assistants through MCP. | Intervals.icu | MIT | 53 | 2026-12 |
| [icuvisor](https://github.com/ricardocabral/icuvisor) | Open-source intervals.icu MCP server, local or over HTTPS. | heart-rate, hrv, activity | MIT | 44 | 2026-12 |
| [intervals-icu-mcp](https://github.com/eddmann/intervals-icu-mcp) | MCP server for intervals.icu training, wellness and workout planning. | heart-rate, hrv, activity | MIT | 41 | 2025-11 |
| [intervals-icu-sync](https://github.com/rbrands/intervals-icu-sync) | Connects GenAI tools to intervals.icu with an MCP server, scripts and Friel-based coaching prompts. | heart-rate, hrv, activity | MIT | 27 | 2026-11 |
| [Intervals-ICU-MCP](https://github.com/notvincent/Intervals-ICU-MCP) | MCP server for intervals.icu. | heart-rate, hrv, activity | unknown | 10 | 2025-10 |
| [intervals-icu-mcp](https://github.com/mrgeorgegray/intervals-icu-mcp) | MCP server for intervals.icu activities, events and wellness. | heart-rate, hrv, activity | GPL-3.0 | 7 | 2025-07 |
| [long-run-hybrid-coach](https://github.com/atomchung/long-run-hybrid-coach) | Hosted MCP server and skill that keeps a 28-day running and strength plan in step with intervals.icu. | heart-rate, hrv, activity | MIT | 7 | 2026-12 |
| [intervals-icu-mcp](https://github.com/willtheodore/intervals-icu-mcp) | MCP server for talking to intervals.icu training data. | heart-rate, hrv, activity | MIT | 6 | 2026-05 |
| [igpsport_to_intervals_icu](https://github.com/Liki4/igpsport_to_intervals_icu) | Exports FIT files from an iGPSPORT bike computer to intervals.icu, keeping pedal data Strava drops. | iGPSPORT | unknown | 4 | 2026-09 |
| [Intervals-MCP-Server-with-STRYD](https://github.com/methylone/Intervals-MCP-Server-with-STRYD) | Local intervals.icu MCP server with server-side fitness math and a Stryd power extension. | heart-rate, hrv, activity | AGPL-3.0 | 4 | 2026-12 |
| [intervals-mcp-server](https://github.com/scorphus/intervals-mcp-server) | MCP server connecting Claude to the intervals.icu API. | heart-rate, hrv, activity | GPL-3.0 | 3 | 2026-11 |
| [intervals.icu-mcp](https://github.com/fm4tt0s/intervals.icu-mcp) | Lightweight intervals.icu MCP server. | heart-rate, hrv, activity | unknown | 3 | 2026-07 |
| [rusty-intervals-mcp](https://github.com/like-a-freedom/rusty-intervals-mcp) | Fast intervals.icu MCP server in Rust. | heart-rate, hrv, activity | unknown | 3 | 2026-12 |
| [intervals-mcp](https://github.com/ljcl/intervals-mcp) | Remote MCP server for intervals.icu run data. | heart-rate, hrv, activity | MIT | 0 | 2026-12 |
| [Intervals.icu Connector](https://www.intervals.icu/connector) | Intervals.icu's own hosted connector that gives Claude, ChatGPT, Gemini and Grok access to the user's training data. | heart-rate, hrv, activity | proprietary, paid |  |  |

## TrainingPeaks

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [trainingpeaks-mcp](https://github.com/JamsusMaximus/trainingpeaks-mcp) | TrainingPeaks MCP server that needs no API approval and works with any account. | activity | MIT | 212 | 2026-10 |
| [trainingpeaks-mcp-server](https://github.com/nagelflorian/trainingpeaks-mcp-server) | MCP server that analyses TrainingPeaks load and creates and schedules workouts. | activity | unknown | 3 | 2026-03 |
| [trainingpeaks-mcp](https://github.com/robertgregorywest/trainingpeaks-mcp) | Programmatic access to TrainingPeaks data with an MCP server. | activity | MIT | 1 | 2026-08 |
| [innodigym-mcp](https://github.com/tkelkermans/innodigym-mcp) | Unofficial MCP server for Innodigym X1 Pro strength-machine workouts with TrainingPeaks sync. | Innodigym X1 Pro | unknown | 0 | 2026-12 |
| [tp-mcp-server](https://github.com/banananovej-chuan/tp-mcp-server) | Analytics-focused TrainingPeaks MCP server for load and performance insights. | activity | unknown | 0 | 2026-02 |
| [training-peaks-mcp](https://github.com/jonathaneemmett/training-peaks-mcp) | TrainingPeaks MCP server that reads workouts and fitness and creates, updates and deletes planned workouts. | activity | unknown | 0 | 2026-08 |
| [trainingpeaks-mcp](https://github.com/Caocaoha/trainingpeaks-mcp) | TrainingPeaks MCP server with 65 tools for workouts, fitness tracking and team reports. | activity | MIT | 0 | 2026-05 |
| [trainingpeaks-mcp](https://github.com/cmhpedro/trainingpeaks-mcp) | Read-only TrainingPeaks MCP server for Claude, Grok and others (Portuguese README). | activity | MIT | 0 | 2026-11 |
| [Trainingpeaks-MCP](https://github.com/lsantome/Trainingpeaks-MCP) | TrainingPeaks MCP server for querying workouts and building structured sessions. | activity | MIT | 0 | 2026-07 |
| [trainingpeaks-mcp](https://github.com/sqerison/trainingpeaks-mcp) | TrainingPeaks MCP server with username and password sign-in for workouts, calendar, zones and gear. | activity | MIT | 0 | 2026-12 |
| [trainingpeaks-mcp-server](https://github.com/paschmann/trainingpeaks-mcp-server) | MCP server that lets Claude fetch TrainingPeaks data. | activity | GPL-3.0 | 0 | 2025-07 |
| [trainingpeaks_mcp](https://github.com/tildecomunicacion/trainingpeaks_mcp) | Connects TrainingPeaks to Claude (Spanish README). | activity | MIT | 0 | 2026-06 |
| [trainingpeaks_mcp_modal](https://github.com/AndreCNF/trainingpeaks_mcp_modal) | TrainingPeaks MCP server hosted on Modal. | activity | MIT | 0 | 2026-05 |

## Huawei

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [huawei-health-mcp](https://github.com/SabaTech-dev/huawei-health-mcp) | MCP server for Huawei Health Kit that connects Huawei Watch data to agents. | Huawei watches, Huawei bands | MIT | 50 | 2026-12 |
| [huawei-training-camp-mcp-connector](https://github.com/yinxu-xiong/huawei-training-camp-mcp-connector) | MCP server on Huawei Training Camp APIs for Huawei Health training data. | Huawei watches, Huawei bands | MIT | 21 | 2026-12 |
| [huawei-health-processor-skill](https://github.com/fredthegreenhand/huawei-health-processor-skill) | OpenClaw skill that pulls and analyses Huawei Health data through Health Kit (Chinese README). | Huawei watches, Huawei bands | MIT | 15 | 2026-03 |
| [huawei-health-panel](https://github.com/CCCche/huawei-health-panel) | Offline Android panel for Huawei Health data with a built-in read-only local MCP server (Chinese README). | Huawei watches, Huawei bands | MIT | 10 | 2026-12 |
| [huawei-band-bridge](https://github.com/miitang16-dot/huawei-band-bridge) | Android app that lets AI read a Huawei band directly over Bluetooth, with no Huawei account or cloud; MCP runs on the phone. | Huawei Band, Huawei watches, Huawei bands | AGPL-3.0 | 9 | 2026-11 |
| [sport-health-mcp](https://github.com/LiPeee1/sport-health-mcp) | Local MCP server for Huawei Health activity analysis. | Huawei watches, Huawei bands | MIT | 9 | 2026-08 |
| [huawei-mcp-connector](https://github.com/quango2304/huawei-mcp-connector) | Read-only MCP server for Huawei Health data. | Huawei watches, Huawei bands | MIT | 2 | 2026-10 |
| [huaweihealth-mcp](https://github.com/alexeykomissarov/huaweihealth-mcp) | Read-only MCP server for Huawei Health scale, activity, sleep, heart-rate and workout data. | Huawei watches, Huawei bands | MIT | 2 | 2026-10 |
| [huawei-health-cloud-mcp](https://github.com/qingqimeng1-max/huawei-health-cloud-mcp) | Reads Huawei Health through the app's own cloud endpoints with an OAuth code rather than Health Kit (Chinese README). | Huawei watches, Huawei bands | unknown | 0 | 2026-10 |
| [huawei-health-mcp](https://github.com/Fairy2943/huawei-health-mcp) | Huawei Health Kit MCP server for Huawei Watch data. | Huawei watches, Huawei bands | MIT | 0 | 2026-11 |
| [huawei-health-mcp](https://github.com/gggggrad/huawei-health-mcp) | Local MCP server that fetches the user's own Huawei Health data for chat assistants (Chinese README). | Huawei watches, Huawei bands | unknown | 0 | 2026-12 |

## Polar

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [polar-mcp](https://github.com/davidmosiah/polar-mcp) | Local-first MCP server for the Polar AccessLink API v4. | Polar watches, Polar | MIT | 7 | 2026-12 |
| [polar-mcp-server](https://github.com/NelsonNew/polar-mcp-server) | MCP server for the Polar AccessLink API v3. | Polar watches | unknown | 6 | 2026-07 |
| [polar_mcp](https://github.com/chanezgr/polar_mcp) | MCP server for Polar Flow data. | Polar watches | GPL-3.0 | 3 | 2026-07 |
| [PolarMCP](https://github.com/mbentham/PolarMCP) | MCP server for Polar data through AccessLink. | Polar watches | MIT | 3 | 2026-02 |
| [feelheart-mcp](https://github.com/zakaikai/feelheart-mcp) | Bridge that streams live heart rate from a Polar H9 or H10 into AI assistants over MCP (Chinese README). | Polar watches, Polar H10, Polar H9 | MIT | 0 | 2026-05 |
| [flowexa](https://github.com/gyptazy/flowexa) (quiet) | Unofficial Alexa skill that reads recent training from Polar Flow. | Polar watches | unknown | 0 | 2017-11 |
| [H10_ECG_Blackbox](https://github.com/JaapvanEkris/H10_ECG_Blackbox) | Automatic recorder for Polar H10 ECG that preprocesses it and serves it over MCP. | Polar watches, Polar H10 | MIT | 0 | 2026-08 |
| [polar-accesslink](https://github.com/Kymylyy/polar-accesslink) | Shared Polar AccessLink core with MCP and command-line adapters. | Polar watches | MIT | 0 | 2026-07 |
| [polar-flow-mcp](https://github.com/lmgarret/polar-flow-mcp) | Unofficial Polar Flow MCP server that reads and writes the training diary. | Polar watches | MIT | 0 | 2026-12 |
| [polar-mcp](https://github.com/kayaman/polar-mcp) | MCP server that lets Claude read Polar workouts, sleep, HRV and activity. | Polar watches | MIT | 0 | 2026-12 |
| [polar-sync](https://github.com/kookohone/polar-sync) | Small app that sends Polar Flow data to ChatGPT. | Polar watches | unknown | 0 | 2025-10 |

## EEG and lab instruments

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [lab-instrument-mcps](https://github.com/K-Dense-AI/lab-instrument-mcps) | MCP servers for lab instruments, including live recording from Bluetooth heart-rate straps and OpenBCI and Muse EEG via BrainFlow. | Muse, OpenBCI | Apache-2.0 | 37 | 2026-09 |
| [bci-mcp](https://github.com/enkhbold470/bci-mcp) | MCP server that streams focus, calm and attention estimates from consumer EEG headsets into Claude. | eeg | MIT | 23 | 2026-12 |
| [MNE-MCP](https://github.com/Exekiel179/MNE-MCP) | MCP server for EEG, MEG and fNIRS analysis with MNE-Python: 32 tools and two skills with a persistent session. | eeg | MIT | 14 | 2026-11 |
| [eeg-mcp](https://github.com/AImplifier/eeg-mcp) | MCP server that streams, replays, records and visualises EEG in real time and can send stimulus markers. | eeg | BSD-3-Clause | 4 | 2026-10 |
| [eeglab_MCP](https://github.com/abwoo/eeglab_MCP) | Local-first EEGLAB MCP server and skill package for EEG research analysis. | eeg | unknown | 4 | 2026-12 |
| [eeg-mcp](https://github.com/emeelkaa/eeg-mcp) | MCP server that lets Claude analyse EEG recordings: band power, anomaly detection and spectrograms. | eeg | MIT | 2 | 2026-12 |
| [openbci-mcp](https://github.com/sandraschi/openbci-mcp) | OpenBCI EEG MCP server built on BrainFlow, with a web app. | OpenBCI | MIT | 2 | 2026-12 |
| [eeglab-mcp](https://github.com/weichuguang/eeglab-mcp) | MCP server for reproducible EEGLAB and MATLAB EEG analysis. | eeg | MIT | 1 | 2026-11 |
| [resona](https://github.com/S-KSM/resona) | Local pipeline that streams a Muse EEG headband over Bluetooth into brain-state estimates served over MCP. | Muse | unknown | 1 | 2026-05 |
| [ne-mcp-eeg](https://github.com/Neuroelectrics-Barcelona-SLU/ne-mcp-eeg) | Neuroelectrics' MCP server for analysing EEG in its own file formats. | eeg | Apache-2.0 | 0 | 2026-12 |

## Samsung Health

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [samsung-health-mcp](https://github.com/davidmosiah/samsung-health-mcp) | Local MCP server for Samsung Health CSV and ZIP exports. | Galaxy Watch | MIT | 23 | 2026-12 |
| [Biometrics](https://github.com/amarisaster/Biometrics) | Pipes Samsung Health data through Google Fit into a Cloudflare Worker MCP for AI companions. | Galaxy Watch | Apache-2.0 | 7 | 2026-12 |
| [samsung-re-health](https://github.com/charlesbel/samsung-re-health) | Reverse-engineered Samsung Health SDK, JSON command-line tool and MCP server. | Galaxy Watch | MIT | 5 | 2026-10 |
| [samsung-health-companion](https://github.com/himeshsahoo/samsung-health-companion) | Android companion app and MCP server that export Samsung Health vitals for AI questions. | Galaxy Watch | MIT | 1 | 2026-11 |
| [galaxy-watch-mcp](https://github.com/VIRUXE/galaxy-watch-mcp) | MCP server that reads and controls a Galaxy Watch over Wi-Fi with ADB debugging. | Galaxy Watch, Wear OS watches | MIT | 0 | 2026-11 |
| [health-relay](https://github.com/nnishad/health-relay) | Self-hosted bridge that exposes Samsung Health data through REST and MCP. | Galaxy Watch | unknown | 0 | 2026-08 |
| [health_tracker](https://github.com/andreadelorenzis/health_tracker) | Self-hosted Galaxy Watch dashboard for runs, sleep, gym and meals with an AI coach. | Galaxy Watch | AGPL-3.0 | 0 | 2026-12 |
| [HealthBridge](https://github.com/MaximilianDeLesion/HealthBridge) | Moves Samsung Health data from Android to a PC for Claude Desktop over home Wi-Fi. | Galaxy Watch | MIT | 0 | 2026-12 |
| [samsung-health-agent-skill](https://github.com/jonghoonj-eng/samsung-health-agent-skill) | Samsung Health to Mac pipeline for a daily briefing by an AI agent. | Galaxy Watch | MIT | 0 | 2026-07 |
| [samsung-health-ai](https://github.com/santiago-bucheli/samsung-health-ai) | Biometric dashboard and agent over Samsung Health data with literature RAG and MCP (Spanish README). | Galaxy Watch | unknown | 0 | 2026-12 |

## CPAP

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [pap-analytics-mcp](https://github.com/drew2323/pap-analytics-mcp) | Device-agnostic MCP server for CPAP, APAP and ASV therapy analytics from SD-card data. | CPAP | MIT | 3 | 2026-11 |
| [cpap-prisma-app](https://github.com/SanwebGit/cpap-prisma-app) | OpenClaw skill that pulls Löwenstein CPAP therapy data from the PrismaAPP backend and writes daily Obsidian notes. | Löwenstein prisma | unknown | 1 | 2026-04 |
| [oscar-mcp](https://github.com/Barbaroso/oscar-mcp) | Read-only MCP server that lets an assistant analyse the user's own CPAP data from OSCAR. | respiration, sleep | GPL-3.0 | 1 | 2026-07 |
| [airway](https://github.com/bojanrajkovic/airway) | Self-hosted CPAP tool for ResMed AirSense 10 SD cards: trends, a query explorer and an MCP server. | ResMed AirSense | MIT | 0 | 2026-12 |
| [myair-mcp](https://github.com/jrolstad/myair-mcp) | Read-only local MCP server for ResMed myAir CPAP data. | ResMed AirSense | MIT | 0 | 2026-12 |
| [oscar-mcp](https://github.com/mikemcg87/oscar-mcp) | MCP server that gives assistants read-only access to CPAP therapy data stored by OSCAR. | respiration, sleep | MIT | 0 | 2026-11 |
| [ResMed-Data-MCP](https://github.com/sfls1397/ResMed-Data-MCP) | Archives raw ResMed AirSense data from the SD card over a FlashAir Wi-Fi card into SQLite and serves it over MCP. | ResMed AirSense | MIT | 0 | 2026-12 |
| [sleephq-mcp](https://github.com/garett09/sleephq-mcp) | Spring AI MCP server over the SleepHQ API for CPAP therapy analysis in Goose, Claude Desktop and other clients. | respiration, sleep | unknown | 0 | 2026-06 |
| [somnipap](https://github.com/chuckiefan/somnipap) | Local-first hub that loads a ResMed AirSense 11 SD card into SQLite and serves it over MCP (Chinese README). | ResMed AirSense | Apache-2.0 | 0 | 2026-12 |

## Suunto

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [suunto-mcp](https://github.com/googlarz/suunto-mcp) | MCP server that connects Suunto watch data to Claude and other assistants. | Suunto watches, Suunto | MIT | 43 | 2026-12 |
| [suuntool](https://github.com/tajchert/suuntool) | Unofficial command-line tool and MCP server for the Suunto cloud that reads and writes the user's own data. | Suunto watches | MIT | 35 | 2026-08 |
| [suunto-mcp](https://github.com/Mrc527/suunto-mcp) | MCP server that lets Claude, ChatGPT, Codex and other apps read Suunto data. | Suunto watches | MIT | 2 | 2026-12 |
| [mcpSuunto](https://github.com/Low8/mcpSuunto) | Personal Suunto MCP server for all of the author's activities (French README). | Suunto watches | unknown | 1 | 2026-10 |
| [suunto-analytics](https://github.com/inigoortin/suunto-analytics) | Local Suunto analytics: syncs through suuntool into SQLite with a read-only MCP and a dashboard. | Suunto watches | MIT | 1 | 2026-10 |
| [suunto-mcp](https://github.com/adepssimius/suunto-mcp) | MCP server for writing and managing SuuntoPlus Guides workouts. | Suunto watches | unknown | 0 | 2026-08 |
| [suunto-mcp](https://github.com/tonivinci/suunto-mcp) | Personal MCP server for analysing Suunto workouts with Claude. | Suunto watches | unknown | 0 | 2026-11 |
| [MCP for Suunto](https://suunto.mcp.visin.ch) | Independent, not by Suunto: read your Suunto workouts, sleep and recovery, and add routes. | Suunto | unknown |  |  |
| [Suunto MCP](https://mcp.suunto.com/mcpguide) | Suunto's own hosted, read-only MCP connector for workout, sleep, recovery and route data. | Suunto watches | proprietary, registration |  |  |

## Ultrahuman

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Ultrahuman-MCP](https://github.com/Monasterolo21/Ultrahuman-MCP) | MCP server that reads Ultrahuman Ring data through the Ultrahuman API for questions in an LLM. | Ultrahuman Ring | MIT | 20 | 2025-06 |
| [HealthCopilot](https://github.com/light-saber/HealthCopilot) | Local health dashboard for Ultrahuman Ring data with AI insights. | Ultrahuman Ring | unknown | 0 | 2025-12 |
| [Ultrahuman-MCP](https://github.com/Duzafizzl/Ultrahuman-MCP) | MCP server connecting ring biometrics to stateful AI agents. | Ultrahuman Ring | unknown | 0 | 2026-03 |
| [ultrahuman-mcp](https://github.com/agustinsacco/ultrahuman-mcp) | Compact read-only MCP server for the Ultrahuman Partner API that saves calls and context. | Ultrahuman Ring | MIT | 0 | 2026-09 |
| [ultrahuman-mcp](https://github.com/ameeetgaikwad/ultrahuman-mcp) | MCP server for chatting about Ultrahuman Ring data, easy to host on Railway. | Ultrahuman Ring | MIT | 0 | 2026-11 |
| [ultrahuman-mcp](https://github.com/jisham318/ultrahuman-mcp) (archived) | Unofficial MCP server for the Ultrahuman Daily API. | Ultrahuman Ring | MIT | 0 | 2026-04 |
| [ultrahuman-mcp](https://github.com/ltksolutions/ultrahuman-mcp) | Multi-user Ultrahuman MCP server on Vercel (Slovak README). | Ultrahuman Ring | unknown | 0 | 2026-04 |
| [ultrahuman-mcp](https://github.com/shreeramexpo-lab/ultrahuman-mcp) | Read-only Ultrahuman Ring to Claude connector using a Partner API token (Hinglish README). | Ultrahuman Ring | unknown | 0 | 2026-10 |
| [ultrahuman_mcp](https://github.com/crixalis17/ultrahuman_mcp) | MCP server exposing Ultrahuman Ring data. | Ultrahuman Ring | unknown | 0 | 2026-02 |

## Eight Sleep

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [eight-plus](https://github.com/nexon3223/eight-plus) | Home Assistant integration for the Eight Sleep Pod with guided setup, sleep reports and an app card. | Eight Sleep Pod | MIT | 19 | 2026-11 |
| [8sleep-mcp](https://github.com/guglielmofonda/8sleep-mcp) | Eight Sleep Pod MCP server with a Hermes agent integration that can change temperature and power. | Eight Sleep Pod | unknown | 10 | 2026-04 |
| [eight-sleep-mcp](https://github.com/davidmosiah/eight-sleep-mcp) | Unofficial Eight Sleep MCP server with sleep trends, temperature programme and alarms behind an explicit write gate. | Eight Sleep Pod | MIT | 6 | 2026-11 |
| [mcp-eightsleep](https://github.com/StefanOOEOrg/mcp-eightsleep) | Read-only MCP server that turns one night of Eight Sleep data into ready-made text: scores, stages, HRV and temperatures. | Eight Sleep Pod | MIT | 3 | 2026-11 |
| [eight-sleep-reliable-skill](https://github.com/w2478328197-arch/eight-sleep-reliable-skill) | Guarded Eight Sleep skill and command-line tool with setup notes for MCP tools. | Eight Sleep Pod | MIT | 1 | 2026-07 |
| [eight-sleep-mcp](https://github.com/atfinke/eight-sleep-mcp) | Unofficial Eight Sleep MCP server reverse-engineered from the mobile app's traffic. | Eight Sleep Pod | MIT | 0 | 2026-10 |
| [eightctl-skill](https://github.com/slandau3/eightctl-skill) | Eight Sleep agent skill that controls the Smart Alarm. | Eight Sleep Pod | MIT | 0 | 2026-08 |
| [eightsleep-claw-plugin](https://github.com/zjorichardson/eightsleep-claw-plugin) | OpenClaw plugin for managing an Eight Sleep system. | Eight Sleep Pod | MIT | 0 | 2026-02 |

## Hevy

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [hevy-mcp](https://github.com/chrisdoc/hevy-mcp) | MCP server that manages Hevy workouts, routines, folders and exercise templates. | activity | MIT | 560 | 2026-12 |
| [hevy-mcp-server](https://github.com/tomtorggler/hevy-mcp-server) | Remote MCP server for the Hevy API on Cloudflare. | activity | unknown | 34 | 2026-11 |
| [hevy-mcp-rust](https://github.com/Brandon168/hevy-mcp-rust) | Rust MCP server and command-line tool for Hevy. | activity | MIT | 3 | 2026-10 |
| [hevy-mcp-server](https://github.com/VReippainen/hevy-mcp-server) | TypeScript MCP server that feeds Hevy workout data to language models. | activity | MIT | 3 | 2026-02 |
| [hevy-mcp-server](https://github.com/madebydia/hevy-mcp-server) (archived) | MCP server for the Hevy workout API. | activity | unknown | 3 | 2026-07 |
| [hevy-mcp](https://github.com/almostjacked/hevy-mcp) | Unofficial Hevy MCP server that creates routines and analyses training. | activity | MIT | 0 | 2026-11 |
| [hevy-mcp](https://github.com/diecoscai/hevy-mcp) | MCP server for Hevy workouts, routines, exercises and body measurements. | activity | MIT | 0 | 2026-12 |
| [hevy-mcp](https://github.com/gCuadros/hevy-mcp) | Hevy coaching MCP server that fetches workouts and routines live. | activity | MIT | 0 | 2026-10 |

## Other devices

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [NRCToStrava](https://github.com/opierre/NRCToStrava) (quiet) | Exports Nike Run Club runs to Strava. | Nike Run Club | unknown | 15 | 2020-05 |
| [aitoy_client](https://github.com/FunnySaltyFish/aitoy_client) | Remote MCP and Bluetooth controller for adult toys and heart-rate wearables; reads standard BLE heart-rate straps live. | heart-rate | unknown | 11 | 2026-11 |
| [akari-pulse](https://github.com/yoruuuchan/akari-pulse) | Research notes and working code for getting health data off a vivo WATCH GT into a self-hosted backend and MCP. | vivo WATCH GT | AGPL-3.0 | 10 | 2026-11 |
| [Karoo-KSafe](https://github.com/lockevod/Karoo-KSafe) | Karoo cycling-computer extension that sends crash, heart-rate and check-in alerts, with FIT export to Strava. | Karoo, Strava, Intervals.icu | unknown | 10 | 2026-12 |
| [mcp-fitbod](https://github.com/Muno459/mcp-fitbod) | MCP server that reads Fitbod training history and body composition for an AI assistant, built by reverse-engineering its API. | Fitbod | MIT | 4 | 2026-08 |
| [WristEyes](https://github.com/iachimciucprojects-netizen/WristEyes) | MCP server for Wear OS watches that reads heart rate, buzzes the wrist and speaks. | Wear OS watches | MIT | 3 | 2026-12 |
| [ha-braun-ble](https://github.com/cedhuf/ha-braun-ble) | Home Assistant integration for Braun ThermoScan thermometers and blood pressure monitors over BLE. | Braun ThermoScan | MIT | 2 | 2026-11 |

## Nutrition

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [cronometer-api-mcp](https://github.com/rwestergren/cronometer-api-mcp) | MCP server for Cronometer that reads and edits the food diary through the mobile API. | energy | MIT | 82 | 2026-12 |
| [myfitnesspal-mcp](https://github.com/Mason-Levyy/myfitnesspal-mcp) | MCP server that logs meals and searches foods in MyFitnessPal. | energy | MIT | 44 | 2026-12 |
| [macrofactor](https://github.com/sjawhar/macrofactor) (archived) | Command-line tool, MCP server and web app for the MacroFactor tracker. | energy | unknown | 26 | 2026-05 |
| [myfitness-mcp](https://github.com/delize/myfitness-mcp) | Streamable-HTTP MyFitnessPal MCP server. | energy | MIT | 4 | 2026-11 |
| [cronometer-mcp](https://github.com/ekelly95/cronometer-mcp) | MCP server for the full Cronometer diary that treats missing nutrients as unknown rather than zero. | energy | MIT | 0 | 2026-10 |

## Peloton

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [peloton-mcp](https://github.com/rlasker3/peloton-mcp) | Local MCP server that lets Claude browse Peloton classes and manage the class stack. | Peloton Bike, Peloton Tread | unknown | 3 | 2026-03 |
| [mcp-peloton](https://github.com/markswendsen-code/mcp-peloton) | MCP server that lets agents manage Peloton workouts. | Peloton Bike, Peloton Tread | unknown | 0 | 2026-06 |
| [mymcps-peloton](https://github.com/mattia-bugossi/mymcps-peloton) | Peloton MCP server on AWS Lambda with OAuth 2.1. | Peloton Bike, Peloton Tread | unknown | 0 | 2026-05 |
| [peloton-token-extension](https://github.com/jray83/peloton-token-extension) | Chrome extension that captures a Peloton token into the macOS keychain for a Peloton MCP server. | Peloton Bike, Peloton Tread | unknown | 0 | 2026-07 |
| [Peloton MCP](https://mcp.onepeloton.com/mcp) | MCP server on Peloton's own domain; answers an initialize request as peloton-mcp. | Peloton | proprietary, registration |  |  |

## Gadgetbridge

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [VitaBridge](https://github.com/Loo1015/VitaBridge) | Android companion for wearables and smart scales, based on Gadgetbridge, with a remote MCP server. | heart-rate, sleep, steps, gps, weight | AGPL-3.0 | 6 | 2026-12 |
| [health-ai](https://github.com/christinetyip/health-ai) | Dashboard that joins a Xiaomi Smart Band, read through Gadgetbridge and Syncthing, to AI coaching over MCP. | Xiaomi Smart Band | unknown | 2 | 2026-03 |
| [watch-companion](https://github.com/small2cats/watch-companion) | Rootless Xiaomi wearable vault and AI health coach app built around Gadgetbridge and Health Connect. | heart-rate, sleep, steps | GPL-3.0 | 0 | 2026-12 |

## Runalyze

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [runalyze-mcp-server](https://github.com/floriankimmel/runalyze-mcp-server) | MCP server for a Runalyze account. | heart-rate, activity, gps | unknown | 9 | 2026-01 |
| [runalyze-mcp](https://github.com/philosowaffle/runalyze-mcp) | .NET MCP server for the Runalyze Personal API. | heart-rate, activity, gps | AGPL-3.0 | 2 | 2025-07 |
| [mcp-server](https://github.com/Runalyze/mcp-server) | Runalyze's official hosted MCP server for training history, load and health data. | heart-rate, activity, gps | MIT, paid | 0 | 2026-08 |

## Wahoo

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [wahoo-systm-mcp](https://github.com/joaodrp/wahoo-systm-mcp) | MCP server for Wahoo SYSTM training data that schedules workouts. | Wahoo | MIT | 3 | 2026-03 |
| [wahoo-mcp](https://github.com/ClemensHar/wahoo-mcp) | Wahoo MCP server for the Wahoo cloud API that can create plans and workouts. | Wahoo | GPL-3.0 | 0 | 2026-07 |
| [wahoo-mcp](https://github.com/joaodrp/wahoo-mcp) | Wahoo MCP server that can create plans. | Wahoo | GPL-3.0 | 0 | 2025-12 |

## Health apps

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Bevel MCP](https://mcp.bevel.health/mcp) | MCP endpoint on the Bevel health app's own domain with a read scope for the user's data. |  | proprietary, registration |  |  |
| [Welltory MCP](https://mcp.welltory.com/mcp) | MCP endpoint on the Welltory app's own domain with a read scope for health data. |  | proprietary, registration |  |  |

## Health record

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [health-skill](https://github.com/googlarz/health-skill) | Claude skill that connects labs, training, sleep and family health records. |  | MIT | 18 | 2026-09 |
| [cairn](https://github.com/zilet/cairn) | Self-hosted wellness app combining labs, training, food and Garmin sleep data with MCP. | Garmin | MIT | 13 | 2026-12 |

## Training apps

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Fitbod MCP](https://mcp.fitbod.me/mcp) | MCP server on the Fitbod training app's own domain; answers an initialize request as fitbod-mcp-server. | activity | proprietary, registration |  |  |
| [Hevy MCP](https://mcp.hevy.com/mcp) | MCP endpoint on the Hevy strength-training app's own domain; signs users in through hevy.com. | activity | proprietary, registration |  |  |

## Biostrap / Sensor Bio

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [sensr-mcp-server](https://github.com/Biostrap/sensr-mcp-server) | Vendor MCP server over the Sensr (formerly Biostrap) API: biometrics, sleep, activity, scores and requests for raw PPG and motion exports. | Biostrap | MIT, credentialed | 0 | 2026-02 |

## iGPSport

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [igpsport-mcp](https://github.com/dengxuhui/igpsport-mcp) | Local MCP server for iGPSport cycling data with power metrics computed on the server. | iGPSport bike computers | MIT | 8 | 2026-06 |

## Training

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [running-coach](https://github.com/tomasstankovic/running-coach) | Claude plugin for running coaching using HRV check-ins and Strava data. | Strava | MIT | 12 | 2026-11 |

## Wellness

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [delx-wellness-hermes](https://github.com/davidmosiah/delx-wellness-hermes) | Hermes agent setup with wellness skills and MCP connectors for wearables. |  | MIT | 22 | 2026-12 |

## Zepp / Amazfit

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Zepp MCP](https://mcp.zepp.com/mcp) | MCP endpoint on Zepp's own domain with read and write scopes for profile, health, workout and device data; undocumented. | Amazfit, Zepp | proprietary, registration |  |  |

## Zwift

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [zwift-mcp](https://github.com/benniblau/zwift-mcp) | Zwift and ZwiftPower history in SQLite, exposed over MCP and REST. | activity | unknown | 1 | 2026-08 |
