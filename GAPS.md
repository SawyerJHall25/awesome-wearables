# Gaps in the open wearables ecosystem

What a builder looks for and cannot find in the open, as of 2026-12-10.

This page has been through two passes. The first scan wrote ten gaps. A second scan the same day
set out to disprove every claim in them, searching for the thing each one said did not exist. Most
claims had to be narrowed and a few were simply wrong; this is the corrected page. A claim marked
"searched for and not found" survived that second search. An empty search is still not proof that
nothing exists. If you know of something that closes a gap,
[open a pull request](CONTRIBUTING.md) and the gap comes off this page.

## The short version

Computed measures now move fairly freely. Vendors' numbers come out of their clouds in hundreds of
ways, several vendors offer an individual their own API key or assistant connector, and the open
device clients increasingly write what they read into the phone's own health store, where other
tools can pick it up.

Raw signal does not move. It can be reached on more devices than is commonly said, but there is
no shared format for it, no personal store that accepts it, and almost no open data recorded from
devices people own. The validated open algorithms were built for research accelerometers and
sleep-lab recordings, and very few have been run on that signal.

Glucose is the counter-example. Nightscout is one shared store that every sensor's uploader writes
into, and followers, reports and dosing algorithms all read from it. Nothing self-hosted plays
that part for heart rate, sleep or activity.

## 1. Raw optical signal is closed on most mainstream devices, and open data from them is thin

- Raw optical (PPG) signal is openly reachable on two mainstream watch families. Polar's current
  watches give it through Polar's free SDK: red, green and infrared on the Vantage V3 family, green
  on the Polar 360 and Loop. The watches only stream it live, from the screen shown before a
  workout; recording to device memory with no phone nearby works on the Verity Sense, Polar 360
  and Loop only. On Samsung Galaxy Watch, an ordinary Wear OS app can read a 25 Hz green stream
  from an undocumented vendor sensor behind the ordinary heart-rate permission, seen working on
  the Galaxy Watch7; Samsung's fuller SDK (red, infrared, ECG) works on a watch you own in
  developer mode but cannot be distributed without partner approval.
- Apple (approved studies only, through SensorKit), Fitbit, Zepp and current Pixel Watches give no
  raw optical signal. Garmin's paid Health SDK does not offer an optical waveform at all; its free
  Connect IQ platform gives beat-to-beat intervals and raw motion.
- Elsewhere, raw signal is reachable on Polar straps and optical sensors, Movesense, Bangle.js,
  PineTime, Colmi rings, any Bluetooth chest strap (beat-to-beat) and Wellue O2Ring oximeters (live
  waveform). Through reverse-engineered clients, WHOOP gives raw motion, ECG on the MG and one
  optical channel whose light source is unidentified; Oura gives beat intervals, motion and
  temperature, with optical waveform only in short opt-in bursts because the continuous stream is
  locked in firmware. Both depend on the vendor not closing the door (see gap 8).
- Gadgetbridge keeps little of this. In released versions it stores beat-to-beat intervals from
  chest straps (Polar H9 and H10, five Coospo straps, Garmin HRM 200, any generic strap), per-beat
  pulse times during sleep on Xiaomi bands, and ECG waveforms synced from Huawei watches. ECG
  viewing and export for Withings ScanWatch, Garmin and Huawei are in the unreleased development
  version. It records no device's raw optical signal, and the raw motion streams it receives from
  Garmin, Xiaomi, Amazfit and Bangle.js watches are passed to a sleep app and not kept.
- Open sample-level data from the big brands is thin and never optical: Fitbit has ECG waveforms
  (Charge 6, 66 adults), Garmin has 25 Hz accelerometer from nine people, and Withings ECG exists
  only from a patient simulator. Open raw PPG exists for Samsung Galaxy Watch, Polar's optical
  armband and Biostrap. Searched for and not found: raw PPG from Fitbit, Garmin, Withings or Apple
  Watch; anything sample-level from Oura or WHOOP; raw data from any ring on sale. The only open
  ring PPG comes from research-built rings.

**What could be built:** a public table of which devices yield which raw signal by which route
(this index's [devices.md](devices.md) is a first version), and a donated raw-data set from devices
people own, recorded with the open clients and SDKs that already exist.

## 2. Validated algorithms have rarely been run on consumer devices

- For 15 measures a consumer wearable reports, the [algorithms layer](layers/algorithms.md) holds
  a validated open implementation for most. Nearly all were validated on research accelerometers
  (Axivity, GENEActiv, ActiGraph) or on signals taken from sleep-lab recordings.
- On a consumer device, open code with a published validation exists for five measures: sleep on
  Apple Watch, resting-heart-rate illness alerts on Fitbit and Apple Watch, energy expenditure on
  a Fossil Wear OS watch, atrial fibrillation from Samsung watch PPG, and step counting in the
  Bangle.js 2 firmware. None runs on raw data from Fitbit, Garmin, Oura, WHOOP or Xiaomi, and no
  open sleep stager is validated outside Apple Watch.
- Eight recovery, strain and sleep score engines from the reverse-engineered WHOOP and Oura
  clients are indexed. None has been validated on its own device against a reference. One
  (OpenStrap's) is built from cited published methods and checks its step counter and sleep stager
  against public reference datasets; the rest use their own formulas.
- Open code now exists for skin-temperature deviation, cycle phase from wearable signals, and
  readiness, but none has a published validation. The cycle classifiers are small, scored against
  hormone labels on one Fitbit dataset, and do poorly from physiology alone.
- Open calorie estimates validated against doubly-labelled water exist only for research wrist
  accelerometers. No open wrist fall detector has been validated on real falls.
- SpO2 and atrial fibrillation from PPG have open algorithms, and a few devices give the raw red
  and infrared signal they need. What is missing is reference data: no open dataset pairs a
  consumer wearable's red and infrared signal with a reference oximeter.

**What could be built:** adapters that feed raw data from the open device clients into the
validated research pipelines (GGIR, asleep, stepcount, SleepECG), with the results compared
against the vendor's own numbers.

## 3. No standing signal-level benchmark for consumer wearables

- OpenMHC is the only standing benchmark on consumer data, and it uses daily and minute-level
  Apple Health values. Activity recognition is benchmarked on raw motion data from older Android
  Wear watches (HARENA). Single-dataset comparisons exist for heart-beat detection on Galaxy Watch
  raw PPG against ECG, and for sleep staging on Apple Watch against a sleep lab.
- Searched for and not found: a leaderboard or multi-device benchmark that scores sleep, heart
  rate, heart rate variability, SpO2 or temperature methods on raw signal from current consumer
  devices against a reference.
- Open datasets with a true reference are missing or nearly so. Skin temperature against core
  temperature in free living: none open. SpO2 from a consumer wearable against arterial blood:
  none open (one study, on request). Cuffless blood pressure in free living: one with wrist pulse
  signals (Aurora-BP), plus one small set pairing a wearable ECG with a 24-hour cuff. Cycle phase
  against hormones: one with measured hormone levels (mcPHASES), plus one small set with
  ovulation-strip days.

## 4. Foundation models can barely be run on a person's own data

- No downloadable model trained on Oura, WHOOP or Garmin data was found. Fitbit has only small
  language-model adapters trained on a 16-person public set, and Samsung only a PPG model whose
  training mixes in a little Galaxy Watch data.
- Weights trained on raw consumer-watch signal do exist: OpenMHC's (Apple Watch), Pulse-PPG
  (a Fossil Wear OS watch), and small task models for Apple Watch sleep and smartwatch activity.
- Almost nothing runs an open pretrained model on a person's own export. The exceptions are for
  Apple only: one tool classifies Apple Watch ECG recordings from the Health export, and one
  pipeline runs a general forecasting model over the export's daily numbers. OpenMHC's loader for
  an Apple Health export is still listed as planned. Nothing does this for a Fitbit, Garmin or
  Oura export.
- The companies with the most consumer data publish papers, not weights. Of the sixteen announced
  models the [models notes](layers/models.md) list, fifteen still have no released weights,
  including all of Google's and Apple's.
- No pretrained model with weights was found for skin temperature, SpO2, ring signals, wearable
  respiration or menstrual cycle. Beat-to-beat intervals have open weights (SleepECG's sleep
  stagers), and in-ear sensing has a couple of small task models.
- Weights licences are often non-commercial even where the code is MIT or Apache.

## 5. Raw signal has no path from open clients into a personal store

- Computed measures do connect. Gadgetbridge writes steps, heart rate, heart rate variability,
  SpO2, sleep, temperature, blood pressure, glucose, weight and workouts to Android's Health
  Connect. Seven open WHOOP and ring clients write to Health Connect or Apple Health too. Any
  platform with a reader for those stores (Open Wearables' phone SDKs, for one) receives them.
- Raw samples do not. Health Connect has no record for raw optical or motion samples. The only
  platforms with an upload route for raw samples are study platforms, and only for devices with
  an official SDK: RADAR-base and CARP take ECG, optical and motion samples from Polar devices
  through their own phone apps.
- No personal platform stores raw optical or motion samples, and none takes raw data from
  Gadgetbridge or the reverse-engineered WHOOP, Oura or ring clients. Open Wearables closed a
  contributed Gadgetbridge provider unmerged in October 2026, asking for an issue to be opened
  first.
- Gadgetbridge has no network API and, by design, no internet permission. Besides Health Connect
  it offers an on-device Intent API (sync and export triggers, and Bluetooth read, write and
  notify for other Android apps), a scheduled database export with a file per activity, and manual
  upload of one sport activity to two self-hosted servers. About 27 indexed scripts read the
  database export.
- Of the 643 open AI connectors the first scan found, 20 work from a direct device client or a
  store one fills. None of those covers Garmin, WHOOP, Fitbit, COROS, Suunto or Withings.

**What could be built:** the raw-signal half of what Nightscout is for glucose: a raw-sample
schema, one upload route, and uploaders for the open clients, either as a small self-hosted store
or as an ingest route contributed to an existing platform.

## 6. No shared format for raw optical and motion signal

- No shared format for raw optical or wrist-motion samples is used across wearable projects. EDF,
  WFDB and XDF are used in research settings; the wearable-specific formats found (tsdf, Unisens,
  ndx-wearables, RADAR's Avro schemas) each belong to one group. Every open device client stores
  raw samples its own way.
- Beat-to-beat intervals are the exception: the Bluetooth Heart Rate Service carries them on the
  wire and the FIT file format's `hrv` message in files, and many open projects read both.
- Standards work is active but covers computed measures only: HL7's Personal Health Device guide,
  its glucose-monitor and physical-activity guides, Germany's mandated device-data guide (2026),
  and the Open mHealth and IEEE 1752.1 schemas. The follow-on IEEE work on raw signal has
  published nothing, and no shipping device with the Bluetooth Generic Health Sensor profile was
  found. See the [standards layer](layers/standards.md).

## 7. Open health hardware is rarely validated, and three device types are missing

- Open watches are plentiful. Complete, buildable open designs were not found for a chest strap, a
  body-composition scale or a cycle thermometer. An open in-ear sensor exists (OpenEarable 2.0),
  and open cuff blood-pressure monitors exist as bench designs (mmMercury, PressSure), though none
  is wearable or validated to the clinical protocol for cuffs.
- Two complete open PPG rings were found (SenseRing and SensWear). Only SensWear reports an
  accuracy figure, from a small resting test by its own authors. Open screenless bands on current
  parts exist as designs, but none is shown built and validated.
- Published comparisons with a reference device were found for about sixteen open designs, most
  of them small tests by the designers. Among body-worn ones: Bangle.js 2 heart rate, EmotiBit,
  OpenBCI Cyton, one glucose reader, OpenEarable 2.0, the Open Movement AX3 and PineTime heart
  rate (19 bpm mean error against a chest reference before correction). None was found for
  HealthyPi, the open ECG patches, or the heart rate of any other hobby watch.
- Open drivers for the optical chips in commercial bands are thin. None was found for TI's AFE4410
  or Silicon Labs' Si117x. Those for Goodix GH3x2x, TI AFE4900 and ams AS7058 are recent, live
  outside the mainline Linux and Zephyr trees and give raw signal only; Goodix's heart-rate
  algorithm is still closed.
- About one in eight open hardware repositories in the index states no licence at all, which
  means they cannot legally be reused.

## 8. The open routes that exist are fragile

- 99 of the 622 body-worn devices this index takes from Gadgetbridge need a key that only the
  vendor's servers issue, so each needs a vendor account and one pairing in the vendor's app. The
  sign-in tools that fetch the key break when the vendor changes its sign-in (one was broken from
  late 2025 until February 2026); reading the key from the vendor app's own files does not.
- Unofficial cloud clients break the same way. Garth, the Python client most Garmin tools were
  built on, was declared deprecated by its author in 2026 after Garmin changed its sign-in flow.
  Garmin now offers a Personal API: a key any account holder can make to read their own data.
- Vendors retire official routes too. Google's developer site says the legacy Fitbit Web API was
  turned off on 2026-11-02 and now answers every request with an error. Since 2026-11-28 Fitbit
  smartwatches can no longer install or update third-party apps and clock faces. Fitbit rows in
  this index that depend on either are legacy.
- Most reverse-engineered Bluetooth clients have one maintainer (27 of 50 checked have a single
  contributor; Gadgetbridge is the exception) and depend on undocumented behaviour. A dated
  example: WHOOP 5.0 and MG firmware 50.43 (October 2026) withholds data until the band is given a
  token signed by WHOOP, which locks the open clients out of updated bands.
- No open client speaks the companion protocol of a current Apple Watch, Galaxy Watch, Pixel
  Watch, mainstream Fitbit tracker or recent Suunto. Polar watches are reachable through Polar's
  own SDK, older Suunto and Polar models through community tools, and Galaxy Watches through open
  apps installed on the watch.
- No open client of any kind was found for Circular, Ava, Tempdrop or the Natural Cycles band.
  Ultrahuman has experimental Gadgetbridge support and a personal API token; Biostrap has an API
  for organisations only.
- Protocol documentation exists but is scattered: Gadgetbridge documents about 25 device families,
  and WHOOP, Oura, Colmi, RingConn and others have stand-alone write-ups, mostly by one author and
  often without a licence.

**What could be built:** one maintained, licensed home for protocol documentation that records
each protocol by firmware version, and a status check that tests each route regularly and marks it
working or broken in this index. Nothing found does the second; the nearest is a commercial
aggregator's status page for its own paid integrations.

## 9. Connector sprawl with no shared interface

- The scan counted 782 repositories on GitHub that describe themselves as a Garmin MCP server, 237
  for Strava, 190 for WHOOP and 122 for Oura. Each defines its own tool names and data shapes.
- At least fifteen vendors and apps now run their own connector. Seven document it publicly
  (Strava, COROS, intervals.icu, Runalyze, Tredict, Aidlab, Suunto); eight more answer on their
  own domains without public documentation (Oura, Withings, Zepp, Peloton, Hevy, Fitbod, Bevel,
  Welltory). None was found for Garmin, WHOOP, Polar, Fitbit, Samsung, Apple, Ultrahuman, Eight
  Sleep or Dexcom.
- No tool schema for wearable data has been adopted across projects; the one proposed shared
  schema has no users. Nightscout's API plays that role for glucose: one connector covers every
  sensor any uploader supports.

## 10. Cycle sensing is thin everywhere; four other measures are thin in one place each

- Cycle and fertility sensing is thin in every layer: no open device route, two datasets with a
  reference, and a handful of unvalidated classifiers.
- SpO2 is exposed on many devices, but only as a computed number and with no open reference
  dataset.
- Blood pressure has many datasets and models but almost no wearable that exposes it.
- Skin temperature has data but almost no open code that interprets it.
- Body composition has many scale clients, but open equations and open hardware are nearly absent.

## What the scans could not see

- Chinese hobby hardware on OSHWLab, which disallows automated reading.
- Code hosted only on Codeberg, GitLab or sourcehut. Their search APIs are disallowed for scripts,
  so those forges were covered through project pages only.
- Code that lives only on PyPI or MATLAB File Exchange with no repository.
- OWEAR's algorithm and dataset list, which now sits behind a sign-in.
- Kaggle, Mendeley Data, Synapse and IEEE DataPort, which need a sign-in to search or download.
- Several MCP registries (PulseMCP, Smithery, mcp.so), and the tool lists of the undocumented
  vendor connectors, which need a sign-in.
- Anything that needs a device or an account: no route on this page was run on hardware, no
  weights were downloaded and run, and datasets released on application were not requested.
