# Contributing

Everything you read in this list is generated from the files in `data/`. To add or fix something,
edit a data file, never `README.md`, `devices.md` or the pages in `layers/`.

## Add a project

Add one line to the file for its layer, `data/projects/<layer>.jsonl`. Each line is one JSON
object. Order does not matter; the build sorts the file.

```json
{"name": "openwhoop", "url": "https://github.com/owner/repo", "layer": "device-clients", "group": "WHOOP", "what": "Reads raw heart rate and motion from a WHOOP 4.0 strap over Bluetooth, no account needed.", "licence": "MIT", "access": "open", "kind": "code", "devices": ["WHOOP 4.0"], "signals": ["heart-rate", "accelerometer"], "evidence": "", "notes": ""}
```

Then run:

```sh
python3 scripts/build.py check && python3 scripts/build.py build
```

`check` lists anything wrong with a file name and line number. Fix those, then open a pull
request with your data line and the regenerated pages.

## Fields

Required:

- `name`: what the project calls itself.
- `url`: its home. Prefer the code repository over a website. Write it in plain form: no `www.`,
  no trailing slash, no `.git`, no `#section`, no tracking query. `check` tells you the right form.
- `layer`: the file it lives in (see the list below).
- `group`: a short sub-heading inside the layer, such as a vendor, a signal or a method. Reuse a
  spelling that is already in the file.
- `what`: one plain sentence in your own words, at most 160 characters, saying what it is and what
  it gives a builder. No star counts, dates or "actively maintained"; the build reads those from GitHub.
- `licence`: an SPDX id (`MIT`, `Apache-2.0`, `GPL-3.0`, `CERN-OHL-S-2.0`, `CC-BY-4.0`), or
  `unknown`, `proprietary`, `docs-only` or `mixed`.
- `kind`: `code`, `hardware`, `data`, `model`, `spec`, `docs`, `service`, `list` or `community`.

Optional:

- `access`: `open` (the default), `registration`, `credentialed`, `application` or `paid`.
- `devices`: devices or families it works with; leave it out or `[]` when it is not device-specific.
- `signals`: any of `heart-rate`, `hrv`, `ppg-raw`, `ecg`, `accelerometer`, `gyroscope`, `spo2`,
  `skin-temperature`, `eda`, `respiration`, `sleep`, `steps`, `activity`, `gps`, `glucose`,
  `blood-pressure`, `eeg`, `emg`, `weight`, `audio`, `cycle`, `energy`, `stress`.
- `evidence`: a link to a validation or description paper.
- `notes`: anything a maintainer should know, such as a second home or why it belongs.
- `source`: where you found it.
- `pick`: `true` puts it at the top of its layer in the README regardless of stars. Maintainers set this.

## Layers

| Layer | What goes there |
| --- | --- |
| `hardware` | Open device designs, sensor boards, reference designs, sensor drivers |
| `firmware` | Open firmware and operating systems for wearables |
| `watch-apps` | Open apps that run on a watch or its phone companion (Connect IQ, Wear OS, watchOS, Zepp OS, Pebble, Bangle.js) |
| `device-clients` | Code that talks to a device directly (Bluetooth, USB, files on the device) |
| `cloud-clients` | Code that reads a vendor's cloud, an export file or the phone's health store |
| `platforms` | Aggregation servers, personal record stores, study platforms, dashboards |
| `standards` | Schemas, file formats, profiles, validation protocols |
| `algorithms` | Signal processing and analysis code |
| `models` | Pretrained and foundation models for wearable signals |
| `datasets` | Open data, including data behind registration or credentialing (set `access`) |
| `benchmarks` | Leaderboards, challenges, shared tasks |
| `connectors` | MCP servers and other bridges between health data and AI assistants |
| `glucose` | The open continuous-glucose and insulin stack |
| `adjacent` | EEG, AI pendants and glasses, hearing, CPAP, camera-based sensing |
| `learning` | Protocol write-ups, courses, books, talks, communities |
| `indexes` | Other lists and catalogues |

## Add a device

Devices live in `data/devices.jsonl`, one device per line, each with the open routes to its data:

```json
{"vendor": "Colmi", "model": "R02", "class": "ring", "routes": [{"via": "Gadgetbridge", "url": "https://gadgetbridge.org/gadgets/...", "route": "bluetooth", "signals": ["heart-rate", "spo2", "steps", "sleep"], "raw": false, "needs": "no vendor account", "notes": ""}]}
```

- `class`: `watch`, `band`, `ring`, `strap`, `patch`, `earable`, `glasses`, `scale`, `cuff`, `cgm`,
  `headband`, `clip`, `thermometer` or `other`.
- `route`: `bluetooth`, `usb`, `cloud-api`, `file-export`, `phone-health-store`, `vendor-sdk` or
  `open-firmware`.
- `raw`: `true` only when the route gives sample-level sensor data (PPG, ECG or motion samples), not
  just the vendor's computed numbers.
- `needs`: what stands in the way, such as an auth key from the vendor app, a vendor account, a paid
  plan or root.

If the device is already listed, add your route to its `routes` instead of a second line. A device
with no known open route keeps `"routes": []` until someone finds one.
- `notes`: what the device measures, and whether its design or firmware is published under an open
  licence (start with `Open design:`).

## What belongs

Open source code, open hardware, open data, open specifications and openly readable documentation
about wearable and personal health sensing, which a builder could run, fork, read, flash, download
or implement against. That includes:

- a project with few stars when it is the only open route to a device, signal or method;
- official vendor developer documentation and SDKs, with `licence` set honestly (`proprietary`,
  `docs-only`);
- datasets behind registration or credentialing, with `access` set honestly.

What does not belong: closed products with no developer surface, forks that add nothing, course
homework and tutorial clones, dead links, repositories whose only content is a README, marketing
pages, and anything you cannot open today.

## Maintainers

- `python3 scripts/build.py refresh` reads stars, last push, archive state and licence from GitHub
  (through `gh`) and checks other links; `prune` lists rows whose repository is gone or whose link
  failed twice, and `prune --apply` moves them to `data/dropped.jsonl` and fixes renamed repositories.
- `python3 scripts/build.py stats` prints counts by layer, group, source and licence.

By contributing you agree to release your contribution under [CC0 1.0](LICENSE).
