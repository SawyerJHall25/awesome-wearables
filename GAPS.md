# Gaps in the open wearables ecosystem

What a builder looks for and cannot find in the open, as of the scan on 2026-12-10.

Each gap names its evidence: which part of the index shows it, or which searches came back empty.
An empty search is not proof that nothing exists. If you know of something that closes a gap,
[open a pull request](CONTRIBUTING.md) and the gap comes off this page.

## The short version

The open ecosystem is wide and disconnected. There are hundreds of ways to pull a vendor's
computed numbers out of its cloud, and very few ways to get the signal a device actually
measures. The validated open algorithms were built for research accelerometers and sleep-lab
recordings, and almost none has been run on data from a device a person owns. Open device clients,
open aggregation platforms, open algorithms and open models each exist, but rarely connect to each
other.

Glucose is the counter-example. Nightscout is one shared store that every sensor's uploader writes
into, and followers, reports and dosing algorithms all read from it. Nothing like it exists for
heart rate, sleep or activity.

## 1. Raw signal is closed on almost every mainstream device

- Of the 622 devices Gadgetbridge supports, 2 give sample-level data (ECG on two Withings
  ScanWatch rows). The rest give what the vendor's firmware computed: heart rate per minute, steps,
  sleep stages. See [devices.md](devices.md).
- Raw optical (PPG) data from a mainstream watch has no open route. Apple offers it only to
  approved studies through SensorKit, Samsung only to partner apps through its Health Sensor SDK,
  and Garmin only through its paid Health SDK. Fitbit, Zepp and Wear OS Health Services expose
  heart rate only.
- The devices whose raw signal is openly reachable form a short list: Polar straps and optical
  sensors (official SDK), Movesense, Bangle.js and PineTime on open firmware, Colmi rings on stock
  firmware, and WHOOP and Oura through reverse-engineered Bluetooth clients.
- No open raw-signal dataset exists for Fitbit, Garmin, Withings, Oura or WHOOP devices. Samsung
  Galaxy Watch is the only consumer device with open raw PPG data, recorded through research apps.
  Searches for ring data (Oura, Ultrahuman, RingConn, Galaxy Ring, Circular) on Hugging Face,
  Zenodo, Dryad and Figshare found summaries only, or nothing.

**What could be built:** a public table of which devices yield which raw signal by which route
(this index's [devices.md](devices.md) is a first version), and a donated raw-data set from devices
people own, recorded with the open clients that already exist.

## 2. Validated algorithms and consumer devices have never met

- For 15 measures a consumer wearable reports, the [algorithms layer](layers/algorithms.md) holds
  a validated open implementation for most. Nearly all were validated on research accelerometers
  (Axivity, GENEActiv, ActiGraph) or on signals taken from sleep-lab recordings.
- On a consumer device, open code with a published validation exists for two things: sleep staging
  on Apple Watch (Walch 2019) and resting-heart-rate illness detection on Fitbit.
- The reverse-engineered WHOOP and Oura clients each ship their own recovery, strain and sleep
  scores. Eight such score engines are indexed. None is validated against anything, and none uses
  the validated research code.
- No credible open implementation was found for skin-temperature deviation, cycle phase or
  ovulation from wearable temperature, or readiness and recovery. No open calorie estimate is
  validated against doubly-labelled water, and no wrist fall detector has clinical validation.
- SpO2 and atrial fibrillation from PPG have open algorithms but no consumer data to run on,
  because devices do not export raw red and infrared PPG.

**What could be built:** adapters that feed raw data from the open device clients into the
validated research pipelines (GGIR, asleep, stepcount, SleepECG), with the results compared
against the vendor's own numbers.

## 3. No signal-level benchmark for consumer wearables

- OpenMHC benchmarks models on daily and minute-level Apple Health data. The other benchmarks in
  the [benchmarks layer](layers/benchmarks.md) use clinical, lab or research-device recordings.
- No benchmark was found that scores sleep, heart rate or activity methods on raw signal from
  consumer devices against a reference.
- Open datasets with a true reference are missing for several measures: skin temperature against
  core temperature in free living (none), SpO2 from a consumer wearable against arterial blood gas
  (none), cuffless blood pressure in free living (one, Aurora-BP), cycle phase against a hormone
  assay (one, mcPHASES, using urine strips).

## 4. Foundation models cannot run on a person's own data

- No downloadable model was found that is trained on Oura, WHOOP, Garmin, Fitbit or Samsung data.
  The only weights trained on consumer devices are OpenMHC's re-implementations of two published
  architectures, trained on Apple Watch data; the tool for loading a new person's Apple Health
  export into them is listed as planned.
- The companies with the most consumer data publish papers, not weights. The
  [models notes](layers/models.md) list sixteen announced models with no released weights,
  including Google's LSM family and Apple's wearable models.
- No pretrained model with weights was found for skin temperature, SpO2, ring signals, wearable
  respiration, beat-to-beat intervals, menstrual cycle or in-ear sensing. Glucose has no official
  weights, only community reconstructions.
- Weights licences are often non-commercial even where the code is MIT or Apache.

## 5. Open clients and open platforms do not connect

- The open aggregation platforms (Open Wearables, open-health-sync, Open mHealth Shimmer,
  Metriport) take data from vendor clouds and phone health stores. None accepts data from
  Gadgetbridge or another open device client.
- The only links are seven small single-purpose scripts that read Gadgetbridge's database export.
  Gadgetbridge itself has no API another program can call.
- Of the 643 open AI connectors the first scan found, 20 work from a direct device client or a store one fills. None of
  those covers Garmin, WHOOP, Fitbit, COROS, Suunto or Withings.

**What could be built:** the wearable equivalent of Nightscout: a small self-hosted store with a
community schema that open device clients upload into, and that algorithms, dashboards and AI
connectors read from.

## 6. No shared format for raw wearable signal

- EDF, WFDB and XDF are each used by several projects, but in research settings. The
  wearable-specific formats found (tsdf, Unisens, ndx-wearables, RADAR's Avro schemas) each belong
  to one group.
- Every open device client stores raw PPG and motion its own way. A converter project (Devicely)
  exists because of this.
- The open standards are stalling. Open mHealth's reference server stopped in 2021 and only the
  schemas continue, as IEEE 1752. Of the FHIR guides for wearable data, only the Personal Health
  Device guide is active. The Bluetooth Generic Health Sensor service has example implementations
  only. See the [standards layer](layers/standards.md).

## 7. Open health hardware stops at dev boards and watches

- Open watches are plentiful. Complete, buildable open designs were not found for a chest strap, a
  blood-pressure cuff, a body-composition scale, a cycle thermometer or an in-ear sensor.
- One complete open PPG ring was found (SenseRing), and it is unvalidated. The closest open
  screenless band (OpenHAK) uses a radio module that is no longer made.
- Published validation against a reference device was found for four open designs: Bangle.js 2
  heart rate, EmotiBit, OpenBCI Cyton and one glucose reader. None was found for PineTime,
  HealthyPi, the open patches or any hobby watch.
- Several optical sensor chips used in commercial devices have no open driver (Goodix GH3x2x, ams
  AS7058, TI AFE4410 and AFE4900, Si117x), so a band built on them cannot be fully open.
- Many hardware repositories carry no licence at all, which means they cannot legally be reused.

## 8. The open routes that exist are fragile

- 99 of Gadgetbridge's 622 devices need a key fetched once through the vendor's cloud login. The
  tools that fetch it break whenever the vendor changes its sign-in.
- Unofficial cloud clients break the same way. Garth, the Python client most Garmin tools were
  built on, was declared deprecated by its author in 2026 after Garmin changed its sign-in flow.
- Vendors retire the official routes too. Google's developer site says the legacy Fitbit Web API
  was turned off on 2026-10-30, and Fitbit watches stopped installing third-party apps and clock
  faces on 2026-11-28. Fitbit rows in this index that depend on either are legacy.
- Most reverse-engineered Bluetooth clients have one maintainer and depend on undocumented
  behaviour that a firmware update can change.
- Apple, Samsung, Google and Fitbit, Polar watches and Suunto have no open direct client at all.
  No open client of any kind was found for Ultrahuman, Circular, Biostrap or the cycle wearables.

**What could be built:** shared protocol documentation that outlives any one client, and a status
check that tests each route regularly and marks it working or broken in this index.

## 9. Connector sprawl with no shared interface

- The scan counted 782 repositories on GitHub that describe themselves as a Garmin MCP server, 237
  for Strava, 190 for WHOOP and 122 for Oura. Each defines its own tool names and data shapes.
- Only five vendors publish their own connector. No tool schema for wearable data has been adopted
  across projects.
- Nightscout's API plays that role for glucose: one connector covers every sensor any uploader
  supports.

## 10. Measures with almost nothing open

Blood pressure, skin temperature, SpO2, cycle and fertility sensing, and body composition are thin
in every layer at once: few devices expose them, few datasets hold them with a reference, and
little or no open code interprets them. Gadgetbridge reads skin temperature on 10 devices, blood
pressure on 9 and ECG on 2, even where the hardware measures more.

## What the scan could not see

- Chinese hobby hardware on OSHWLab, which disallows automated reading.
- Code hosted only on Codeberg, GitLab or sourcehut. Their search APIs are disallowed or
  rate-limited, so those forges were covered only in part.
- Code that lives only on PyPI or MATLAB File Exchange with no repository.
- OWEAR's algorithm and dataset list, which now sits behind a sign-in.
- Kaggle, which needs a sign-in to search.
- Several MCP registries (PulseMCP, Smithery, mcp.so), which refused automated requests.
