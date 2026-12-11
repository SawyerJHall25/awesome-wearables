#!/usr/bin/env python3
"""Import, check, refresh, prune and render the awesome-wearables index."""
import argparse
import concurrent.futures
import datetime as dt
import json
import re
import socket
import subprocess
import sys
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
USER_AGENT = "open-wearables-index/0.1"

LAYERS = ("hardware", "firmware", "watch-apps", "device-clients", "cloud-clients", "platforms",
          "standards", "algorithms", "models", "datasets", "benchmarks", "connectors", "glucose",
          "adjacent", "learning", "indexes")
SIGNALS = ("heart-rate", "hrv", "ppg-raw", "ecg", "accelerometer", "gyroscope", "spo2",
           "skin-temperature", "eda", "respiration", "sleep", "steps", "activity", "gps", "glucose",
           "blood-pressure", "eeg", "emg", "weight", "audio", "cycle", "energy", "stress")
KINDS = ("code", "hardware", "data", "model", "spec", "docs", "service", "list", "community")
ACCESS = ("open", "registration", "credentialed", "application", "paid")
CLASSES = ("watch", "band", "ring", "strap", "patch", "earable", "glasses", "scale", "cuff", "cgm",
           "headband", "clip", "thermometer", "other")
ROUTES = ("bluetooth", "usb", "open-firmware", "vendor-sdk", "file-export", "phone-health-store",
          "cloud-api")
LICENCE_WORDS = ("unknown", "proprietary", "docs-only", "mixed")
LICENCE_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9.+-]*( (AND|OR|WITH) [A-Za-z0-9][A-Za-z0-9.+-]*)*$")
NO_LICENCE = {"", "none", "null", "noassertion", "other", "n/a"}
WHAT_MAX = 160

PROJECT_KEYS = ("name", "url", "layer", "group", "what", "licence", "access", "kind", "devices",
                "signals", "evidence", "pick", "notes", "source", "lanes")
PROJECT_REQUIRED = ("name", "url", "layer", "group", "what")
DEVICE_KEYS = ("vendor", "model", "class", "routes", "notes", "source", "lanes")
ROUTE_KEYS = ("via", "url", "route", "signals", "raw", "needs", "notes")
KIND_BY_LAYER = {"hardware": "hardware", "standards": "spec", "models": "model", "datasets": "data",
                 "benchmarks": "data", "learning": "docs", "indexes": "list"}

# A layer's home lane wins layer conflicts and wording.
HOME_LANE = {"hardware": "hardware", "firmware": "firmware", "watch-apps": "firmware",
             "device-clients": "clients", "cloud-clients": "clients", "platforms": "platforms",
             "standards": "platforms", "algorithms": "algorithms", "models": "models",
             "datasets": "datasets", "benchmarks": "models", "connectors": "connectors",
             "glucose": "connectors", "adjacent": "connectors", "learning": "connectors",
             "indexes": "triage"}
LANE_ORDER = ("hardware", "firmware", "clients", "gadgetbridge", "platforms", "algorithms", "models",
              "datasets", "connectors")
TRACKING = re.compile(r"^(utm_[a-z_]+|fbclid|gclid|msclkid|mc_cid|mc_eid|igshid|yclid|_hsenc|_hsmi"
                      r"|ref|ref_src|ref_url)$", re.I)
GITHUB_NOT_OWNERS = {"orgs", "topics", "sponsors", "marketplace", "apps", "features", "collections",
                     "settings", "search", "explore", "about", "enterprise", "login", "users",
                     "trending", "readme", "site", "pricing", "security", "customer-stories"}
BEGIN, END = "<!-- BEGIN GENERATED -->", "<!-- END GENERATED -->"


def today():
    """Return today's date as YYYY-MM-DD."""
    return dt.date.today().isoformat()


def lane_rank(lane):
    """Sort key giving the fixed lane priority: specialist lanes, unknown lanes, then triage."""
    if lane == "triage":
        return (2, 0, "")
    if lane in LANE_ORDER:
        return (0, LANE_ORDER.index(lane), "")
    return (1, 0, lane or "")


def norm_url(url, keep_fragment=False):
    """Return the stored spelling of a URL: lowercase scheme and host, no slash, .git or tracking."""
    parts = urllib.parse.urlsplit(url.strip())
    scheme = parts.scheme.lower()
    host = parts.netloc.lower().rsplit("@", 1)[-1]
    if (scheme, host.rsplit(":", 1)[-1]) in (("https", "443"), ("http", "80")):
        host = host.rsplit(":", 1)[0]
    if host == "www.github.com":
        host = "github.com"
    if host == "github.com":
        scheme = "https"
    path = parts.path.rstrip("/")
    if path.endswith(".git"):
        path = path[:-4].rstrip("/")
    query = "&".join(p for p in parts.query.split("&")
                     if p and not TRACKING.match(p.split("=", 1)[0]) and host != "github.com")
    if query and not path:
        path = "/"
    return urllib.parse.urlunsplit((scheme, host, path, query, parts.fragment if keep_fragment else ""))


def url_key(url):
    """Return the identity for de-duplication and cache keys: scheme-free, no www., GitHub case-folded."""
    parts = urllib.parse.urlsplit(norm_url(url if "://" in url else "https://" + url))
    host = parts.netloc[4:] if parts.netloc.startswith("www.") else parts.netloc
    path = parts.path.lower() if host == "github.com" else parts.path
    return host + path + ("?" + parts.query if parts.query else "")


def www_form(url):
    """Return the URL with www. added to its host, or None when it already has one."""
    parts = urllib.parse.urlsplit(url)
    if parts.netloc.startswith("www.") or parts.netloc == "github.com":
        return None
    return urllib.parse.urlunsplit((parts.scheme, "www." + parts.netloc, parts.path, parts.query, ""))


def is_repo_root(url):
    """True when a GitHub URL is the repository itself, not a path inside it."""
    return bool(github_repo(url)) and github_rest(url) == ""


def url_problem(url):
    """Return why a URL is malformed, or None."""
    if not isinstance(url, str) or not url.strip():
        return "is empty"
    if re.search(r"\s", url.strip()):
        return "contains whitespace"
    try:
        parts = urllib.parse.urlsplit(url.strip())
    except ValueError as exc:
        return f"does not parse ({exc})"
    if parts.scheme.lower() not in ("http", "https"):
        return "must start with http:// or https://"
    host = (parts.hostname or "")
    if "." not in host or host.startswith(".") or host.endswith("."):
        return "has no valid host name"
    return None


def github_repo(url):
    """Return (owner, name) when the URL points into a GitHub repository, else None."""
    parts = urllib.parse.urlsplit(norm_url(url))
    if parts.netloc != "github.com":
        return None
    segs = [s for s in parts.path.split("/") if s]
    if len(segs) < 2 or segs[0].lower() in GITHUB_NOT_OWNERS:
        return None
    if not re.fullmatch(r"[A-Za-z0-9_.-]+", segs[0]) or not re.fullmatch(r"[A-Za-z0-9_.-]+", segs[1]):
        return None
    return segs[0], segs[1]


def github_rest(url):
    """Return the part of a GitHub URL after owner/repo, such as /tree/main/docs."""
    parts = urllib.parse.urlsplit(norm_url(url))
    segs = parts.path.split("/")
    rest = "/".join(segs[3:])
    return ("/" + rest if rest else "") + ("?" + parts.query if parts.query else "")


def read_jsonl(path):
    """Yield (line number, object or None, error or None) for each non-blank line."""
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except (OSError, UnicodeDecodeError) as exc:
        yield 0, None, f"cannot read file ({exc})"
        return
    for n, line in enumerate(lines, 1):
        if not line.strip():
            continue
        try:
            yield n, json.loads(line), None
        except json.JSONDecodeError as exc:
            yield n, None, f"not valid JSON ({exc.msg} at column {exc.colno})"


class Problems:
    """Collects hard errors (row unusable) and soft ones (strict: error, lenient: warning)."""

    def __init__(self, strict):
        self.strict, self.errors, self.warnings, self.hard = strict, [], [], False

    def fatal(self, msg):
        self.errors.append(msg)
        self.hard = True

    def soft(self, msg):
        (self.errors if self.strict else self.warnings).append(msg)


def enum_of(value, allowed, strict):
    """Return value if allowed (lenient mode folds case and underscores), else None."""
    if not isinstance(value, str):
        return None
    v = value if strict else value.strip().lower().replace("_", "-").replace(" ", "-")
    return v if v in allowed else None


def text_of(obj, key, probs, required=False):
    """Return a stripped string field, flagging wrong types and missing required values."""
    value = obj.get(key)
    if value is None or value == "":
        if required:
            probs.fatal(f"missing required '{key}'")
        return ""
    if not isinstance(value, str):
        probs.fatal(f"'{key}' must be a string")
        return ""
    value = " ".join(value.split()) if not probs.strict else value
    if required and not value.strip():
        probs.fatal(f"missing required '{key}'")
    return value


def list_of(obj, key, probs):
    """Return a list-of-strings field, accepting a bare string in lenient mode."""
    value = obj.get(key)
    if value is None:
        return []
    if isinstance(value, str) and not probs.strict:
        return [value.strip()] if value.strip() else []
    if not isinstance(value, list) or not all(isinstance(v, str) and v.strip() for v in value):
        probs.soft(f"'{key}' must be a list of non-empty strings")
        return [v.strip() for v in value if isinstance(v, str) and v.strip()] if isinstance(value, list) else []
    return [v.strip() for v in value] if not probs.strict else list(value)


def signals_of(obj, probs):
    """Return the signals list in vocabulary order, dropping (lenient) or flagging unknown ones."""
    out = []
    for s in list_of(obj, "signals", probs):
        v = s if probs.strict else s.lower().replace("_", "-").replace(" ", "-")
        if v in SIGNALS:
            out.append(v)
        else:
            probs.soft(f"unknown signal {s!r}")
    return sorted(set(out), key=SIGNALS.index)


def sources_of(obj, probs):
    """Return 'source' as a list; a single string is fine in both modes."""
    value = obj.get("source")
    if isinstance(value, str):
        return [value.strip()] if value.strip() else []
    return list_of(obj, "source", probs)


def parse_project(obj, strict):
    """Validate one project row; return (row or None, errors, warnings)."""
    probs = Problems(strict)
    if not isinstance(obj, dict):
        probs.fatal("not a JSON object")
        return None, probs.errors, probs.warnings
    if strict:
        for key in obj:
            if key not in PROJECT_KEYS:
                probs.soft(f"unknown key {key!r}")
    row = {k: text_of(obj, k, probs, required=True) for k in PROJECT_REQUIRED}
    if row["url"]:
        bad = url_problem(row["url"])
        if bad:
            probs.fatal(f"url {bad}")
        elif strict and norm_url(row["url"]) != row["url"]:
            probs.soft(f"url is not in normal form; write {norm_url(row['url'])}")
        elif not strict:
            row["url"] = norm_url(row["url"])
    if row["layer"]:
        layer = enum_of(row["layer"], LAYERS, strict)
        if layer is None:
            probs.fatal(f"layer {row['layer']!r} is not one of {', '.join(LAYERS)}")
        row["layer"] = layer or row["layer"]
    if len(row["what"]) > WHAT_MAX:
        probs.soft(f"'what' is {len(row['what'])} characters (limit {WHAT_MAX})")
    notes = text_of(obj, "notes", probs)
    licence = obj.get("licence")
    if strict and licence is None:
        probs.soft("missing 'licence' (write unknown if you do not know it)")
    if licence is None or (not strict and isinstance(licence, str) and licence.strip().lower() in NO_LICENCE):
        licence = "unknown"
    elif isinstance(licence, str) and not strict:
        licence = licence.strip()
    if not isinstance(licence, str) or not (licence in LICENCE_WORDS or LICENCE_RE.match(licence)):
        if strict:
            probs.soft(f"licence {licence!r} is not an SPDX id or one of {', '.join(LICENCE_WORDS)}")
        else:
            probs.soft(f"licence {licence!r} is not an SPDX id; set to unknown and kept in notes")
            notes = "; ".join(x for x in (notes, f"licence given as {licence!r}") if x)
            licence = "unknown"
    access = obj.get("access", "open")
    access_ok = enum_of(access, ACCESS, strict) if access not in (None, "") else "open"
    if access_ok is None:
        probs.fatal(f"access {access!r} is not one of {', '.join(ACCESS)}")
    kind = obj.get("kind")
    kind_ok = enum_of(kind, KINDS, strict) if kind not in (None, "") else None
    if kind_ok is None:
        if kind not in (None, ""):
            probs.soft(f"kind {kind!r} is not one of {', '.join(KINDS)}")
        elif strict:
            probs.soft("missing 'kind'")
        kind_ok = KIND_BY_LAYER.get(row["layer"], "code")
    evidence = obj.get("evidence") or ""
    if evidence and (not isinstance(evidence, str) or url_problem(evidence)):
        probs.soft(f"evidence {evidence!r} is not a URL")
        if not strict:
            evidence = ""
    elif evidence and not strict:
        evidence = norm_url(evidence)
    elif evidence and norm_url(evidence) != evidence:
        probs.soft(f"evidence is not in normal form; write {norm_url(evidence)}")
    pick = obj.get("pick", False)
    if not isinstance(pick, bool):
        probs.soft("'pick' must be true or false")
        pick = False
    row.update(licence=licence, access=access_ok or "open", kind=kind_ok,
               devices=list_of(obj, "devices", probs), signals=signals_of(obj, probs),
               evidence=evidence, pick=pick, notes=notes, source=sources_of(obj, probs),
               lanes=list_of(obj, "lanes", probs))
    return (None if probs.hard else row), probs.errors, probs.warnings


def parse_device(obj, strict):
    """Validate one device row; return (row or None, errors, warnings)."""
    probs = Problems(strict)
    if not isinstance(obj, dict):
        probs.fatal("not a JSON object")
        return None, probs.errors, probs.warnings
    if strict:
        for key in obj:
            if key not in DEVICE_KEYS:
                probs.soft(f"unknown key {key!r}")
    row = {"vendor": text_of(obj, "vendor", probs, True), "model": text_of(obj, "model", probs, True)}
    cls = obj.get("class")
    row["class"] = enum_of(cls, CLASSES, strict) if cls not in (None, "") else None
    if row["class"] is None:
        probs.fatal(f"class {cls!r} is not one of {', '.join(CLASSES)}")
    routes = obj.get("routes")
    row["routes"] = []
    if not isinstance(routes, list):
        probs.fatal("'routes' must be a list; leave it empty when no open route is known")
        routes = []
    for i, raw in enumerate(routes, 1):
        rprobs = Problems(strict)
        route = parse_route(raw, rprobs)
        for msg in rprobs.errors + rprobs.warnings:
            probs.soft(f"route {i}: {msg}")
        if route is not None:
            row["routes"].append(route)
        elif not strict:
            probs.soft(f"route {i} left out")
    if not row["routes"] and routes:
        probs.fatal("no usable routes")
    row["source"] = sources_of(obj, probs)
    row["lanes"] = list_of(obj, "lanes", probs)
    row["notes"] = text_of(obj, "notes", probs)
    return (None if probs.hard else row), probs.errors, probs.warnings


def parse_route(raw, probs):
    """Validate one route inside a device row; return the route or None."""
    if not isinstance(raw, dict):
        probs.fatal("not a JSON object")
        return None
    if probs.strict:
        for key in raw:
            if key not in ROUTE_KEYS:
                probs.soft(f"unknown key {key!r}")
    route = {"via": text_of(raw, "via", probs, True), "url": text_of(raw, "url", probs, True)}
    if route["url"]:
        bad = url_problem(route["url"])
        if bad:
            probs.fatal(f"url {bad}")
        elif not probs.strict:
            route["url"] = norm_url(route["url"], keep_fragment=True)
        elif norm_url(route["url"], keep_fragment=True) != route["url"]:
            probs.soft(f"url is not in normal form; write {norm_url(route['url'], keep_fragment=True)}")
    kind = raw.get("route")
    route["route"] = enum_of(kind, ROUTES, probs.strict) if kind not in (None, "") else None
    if route["route"] is None:
        probs.fatal(f"route {kind!r} is not one of {', '.join(ROUTES)}")
    route["signals"] = signals_of(raw, probs)
    rawflag = raw.get("raw", False)
    if not isinstance(rawflag, bool):
        probs.soft("'raw' must be true or false")
        rawflag = str(rawflag).lower() in ("true", "yes", "1")
    route["raw"] = rawflag
    route["needs"] = text_of(raw, "needs", probs)
    route["notes"] = text_of(raw, "notes", probs)
    return None if probs.hard else route


def ordered_project(row):
    """Return the row with keys in canonical order; 'pick' only when true."""
    return {k: row[k] for k in PROJECT_KEYS if k in row and not (k == "pick" and not row[k])}


def ordered_device(row):
    """Return the device with keys and route keys in canonical order."""
    out = {k: row[k] for k in DEVICE_KEYS if k in row}
    out["routes"] = [{k: r[k] for k in ROUTE_KEYS if k in r} for r in row["routes"]]
    return out


def project_sort(row):
    """Sort key for canonical files: group, then name, then URL."""
    return (row["group"].casefold(), row["name"].casefold(), row["url"])


def device_key(row):
    """Identity of a device: vendor and model, case and spacing folded."""
    return (" ".join(row["vendor"].split()).casefold(), " ".join(row["model"].split()).casefold())


def route_key(route):
    """Identity of a route within a device: its URL identity alone."""
    return url_key(route["url"])


def route_sort(route):
    """Raw-signal routes first, then by route type in ROUTES order, then by name."""
    return (not route["raw"], ROUTES.index(route["route"]), route["via"].casefold(), route["url"])


def dumps(obj):
    """Serialise one JSONL line deterministically."""
    return json.dumps(obj, ensure_ascii=False)


def write_text(path, text):
    """Write text if it differs from what is on disk; return True when the file changed."""
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists() and path.read_text(encoding="utf-8") == text:
        return False
    path.write_text(text, encoding="utf-8")
    return True


def load_json(path, default):
    """Read a JSON file, or return the default when it does not exist."""
    if not path.exists():
        return default
    return json.loads(path.read_text(encoding="utf-8"))


def save_json(path, obj):
    """Write a JSON file with sorted keys."""
    write_text(path, json.dumps(obj, ensure_ascii=False, indent=1, sort_keys=True) + "\n")


def load_cache(path):
    """Read github.json or links.json keyed by identity; older full-URL keys convert, newest check wins."""
    out = {}
    for k, v in sorted(load_json(path, {}).items()):
        if "://" in k and path.name == "links.json":
            v = {**v, "url": v.get("url", k)}
        key = url_key(k)
        if key not in out or v.get("checked", "") >= out[key].get("checked", ""):
            out[key] = v
    return out


def rel(path):
    """Show a path relative to the working directory when it lies inside it."""
    try:
        return str(Path(path).resolve().relative_to(Path.cwd()))
    except ValueError:
        return str(path)


def load_projects(data, strict):
    """Return ([(path, line, row)], problems, unreadable lines) for every layer file."""
    rows, problems, lost = [], [], 0
    for path in sorted((data / "projects").glob("*.jsonl")):
        if path.stem not in LAYERS:
            problems.append(f"{rel(path)}: {path.stem!r} is not a layer; rename the file")
        for n, obj, err in read_jsonl(path):
            if err:
                problems.append(f"{rel(path)}:{n}: {err}")
                lost += 1
                continue
            row, errors, warnings = parse_project(obj, strict)
            if row and row["layer"] != path.stem:
                errors.append(f"layer is {row['layer']!r} but the row is in {path.name}")
            problems += [f"{rel(path)}:{n}: {e}" for e in errors]
            problems += [f"{rel(path)}:{n}: will be normalised: {w}" for w in warnings]
            if row:
                rows.append((path, n, row))
            else:
                lost += 1
    return rows, problems, lost


def load_devices(data, strict):
    """Return ([(line, row)], problems, unreadable lines) for data/devices.jsonl."""
    path, rows, problems, lost = data / "devices.jsonl", [], [], 0
    if not path.exists():
        return rows, problems, lost
    for n, obj, err in read_jsonl(path):
        row, errors, warnings = parse_device(obj, strict) if not err else (None, [err], [])
        problems += [f"{rel(path)}:{n}: {e}" for e in errors]
        problems += [f"{rel(path)}:{n}: will be normalised: {w}" for w in warnings]
        if row:
            rows.append((n, row))
        else:
            lost += 1
    return rows, problems, lost


def write_projects(data, rows):
    """Write each layer's rows to data/projects/<layer>.jsonl; return changed file names."""
    changed = []
    per_layer = {}
    for row in rows:
        per_layer.setdefault(row["layer"], []).append(row)
    for layer, items in sorted(per_layer.items()):
        text = "".join(dumps(ordered_project(r)) + "\n" for r in sorted(items, key=project_sort))
        if write_text(data / "projects" / f"{layer}.jsonl", text):
            changed.append(f"projects/{layer}.jsonl")
    for path in sorted((data / "projects").glob("*.jsonl")):
        if path.stem not in per_layer and path.stem in LAYERS:
            path.unlink()
            changed.append(f"projects/{path.name} (now empty, removed)")
    return changed


def write_devices(data, rows):
    """Write data/devices.jsonl sorted by vendor and model; return True if it changed."""
    rows = normalise_devices(list(rows))
    return write_text(data / "devices.jsonl", "".join(dumps(ordered_device(r)) + "\n" for r in rows))


def dropped_keys(data):
    """Return url_keys of everything moved to dropped.jsonl, so imports do not bring it back."""
    keys = set()
    path = data / "dropped.jsonl"
    if path.exists():
        for _, obj, _ in read_jsonl(path):
            if isinstance(obj, dict) and isinstance(obj.get("url"), str):
                keys.add(url_key(obj["url"]))
    return keys


def union(*lists):
    """Concatenate lists keeping first occurrence order, comparing case-insensitively."""
    seen, out = set(), []
    for items in lists:
        for item in items:
            if item.casefold() not in seen:
                seen.add(item.casefold())
                out.append(item)
    return out


def merge_staged(entries, say):
    """Merge rows for one URL from several lanes into one row."""
    entries = sorted(entries, key=lambda e: (lane_rank(e[0]), e[1]))
    homes = [e for e in entries if HOME_LANE.get(e[2]["layer"]) == e[0]]
    lane, _, win = (homes or entries)[0]
    layers = {e[2]["layer"] for e in entries}
    if len(layers) > 1:
        claims = ", ".join(f"{ln} says {r['layer']}" for ln, _, r in entries)
        say(f"layer conflict  {win['url']}: {claims}; kept {win['layer']} ({lane})")
    rows = [e[2] for e in entries]
    home_rows = [r for ln, _, r in entries if r["layer"] == win["layer"] and ln == HOME_LANE.get(win["layer"])]
    pool = [r["what"] for r in (home_rows or rows)]
    what = max([w for w in pool if len(w) <= WHAT_MAX] or pool, key=len)
    concrete = [r["licence"] for r in [win] + rows if r["licence"] != "unknown"]
    out = dict(win)
    out.update(
        what=what,
        licence=concrete[0] if concrete else "unknown",
        access=max((r["access"] for r in rows), key=ACCESS.index),
        devices=union(*(r["devices"] for r in rows)),
        signals=sorted({s for r in rows for s in r["signals"]}, key=SIGNALS.index),
        evidence=next((r["evidence"] for r in [win] + rows if r["evidence"]), ""),
        pick=any(r["pick"] for r in rows),
        notes="; ".join(union(*([r["notes"]] if r["notes"] else [] for r in rows))),
        source=sorted(set(s for r in rows for s in r["source"])),
        lanes=sorted(set(ln for ln, _, _ in entries), key=lane_rank),
    )
    return out


def combine(old, new):
    """Fold a staged row into an existing canonical row; return (row, fields where old was kept)."""
    out, kept = dict(old), []
    for field in ("name", "layer", "group", "what", "licence", "access", "kind", "evidence", "notes"):
        if old[field] in ("", "unknown") and new[field] not in ("", "unknown"):
            out[field] = new[field]
        elif old[field] != new[field]:
            kept.append(field)
    out["devices"] = union(old["devices"], new["devices"])
    out["signals"] = sorted(set(old["signals"]) | set(new["signals"]), key=SIGNALS.index)
    out["source"] = sorted(set(old["source"]) | set(new["source"]))
    out["lanes"] = sorted(set(old["lanes"]) | set(new["lanes"]), key=lane_rank)
    out["pick"] = old["pick"] or new["pick"]
    return out, kept


def merge_routes(old_routes, new_routes):
    """Union two route lists; routes with the same URL identity become one."""
    out, index = [], {}
    for r in list(old_routes) + list(new_routes):
        hit = index.get(route_key(r))
        if hit is None:
            out.append(dict(r))
            index[route_key(r)] = out[-1]
            continue
        hit["signals"] = sorted(set(hit["signals"]) | set(r["signals"]), key=SIGNALS.index)
        hit["raw"] = hit["raw"] or r["raw"]
        hit["route"] = min(hit["route"], r["route"], key=ROUTES.index)
        hit["needs"] = max(hit["needs"], r["needs"], key=len)
        hit["notes"] = "; ".join(union(*(n.split("; ") for n in (hit["notes"], r["notes"]) if n)))
    return sorted(out, key=route_sort)


def normalise_devices(devs):
    """Merge vendors that differ only by case, and routes that share a URL; return a sorted list."""
    counts = Counter(" ".join(d["vendor"].split()) for d in devs)
    best = {}
    for name, n in counts.items():
        rank = (n, sum(c.isupper() for c in name), name)
        best[name.casefold()] = max(best.get(name.casefold(), rank), rank)
    groups = {}
    for i, d in enumerate(devs):
        d = dict(d, vendor=best[" ".join(d["vendor"].split()).casefold()][2])
        groups.setdefault(device_key(d), []).append(("", i, d))
    merged = [merge_devices(g, print) for g in groups.values()]
    return sorted(merged, key=device_key)


def merge_devices(entries, say):
    """Merge one vendor+model from several lanes by unioning routes."""
    entries = sorted(entries, key=lambda e: (lane_rank(e[0]), e[1]))
    out = dict(entries[0][2])
    classes = {e[2]["class"] for e in entries}
    if len(classes) > 1:
        claims = ", ".join(f"{ln} says {r['class']}" for ln, _, r in entries)
        say(f"class conflict  {out['vendor']} {out['model']}: {claims}; kept {out['class']}")
    routes = []
    for _, _, r in entries:
        routes = merge_routes(routes, r["routes"])
    out["routes"] = routes
    out["notes"] = "; ".join(union(*(r["notes"].split("; ") for _, _, r in entries if r["notes"])))
    out["source"] = sorted(set(s for _, _, r in entries for s in r["source"]))
    out["lanes"] = sorted({ln for ln, _, r in entries for ln in [ln, *r["lanes"]] if ln}, key=lane_rank)
    return out


def cmd_import(args):
    """Merge every lane's staging files into canonical data files."""
    staging, data = Path(args.staging), Path(args.data)
    if not staging.is_dir():
        sys.exit(f"no staging directory at {staging}")
    existing_rows, problems, lost = load_projects(data, strict=False)
    existing_devs, dev_problems, dev_lost = load_devices(data, strict=False)
    if lost or dev_lost:
        print("data/ has rows that cannot be read; fix them first so they are not lost:")
        print("\n".join(f"  {p}" for p in problems + dev_problems))
        return 1
    for p in problems + dev_problems:
        print(f"data/    {p}")
    existing, dev_existing = {}, {}
    for path, n, row in existing_rows:
        if url_key(row["url"]) in existing:
            print(f"duplicate URL in data/: {row['url']} ({path.name}:{n}); run check and fix it first")
            return 1
        existing[url_key(row["url"])] = row
    for n, row in existing_devs:
        if device_key(row) in dev_existing:
            print(f"duplicate device in data/devices.jsonl:{n}: {row['vendor']} {row['model']}; fix it first")
            return 1
        dev_existing[device_key(row)] = row
    gone = dropped_keys(data)
    renamed = {k: v["url"] for k, v in load_cache(data / "github.json").items()
               if v.get("url") and url_key(v["url"]) != k}
    counts = {"invalid": 0, "warnings": 0, "dropped before": 0, "renamed": 0}

    def report(kind, path, n, msg):
        counts["invalid" if kind == "invalid" else "warnings"] += 1
        print(f"{kind:8} {path.parent.name}/{path.name}:{n}: {msg}")

    staged, staged_devs, lanes_seen = {}, {}, set()
    for path in sorted(staging.glob("*/projects.jsonl")):
        lane = path.parent.name
        lanes_seen.add(lane)
        for n, obj, err in read_jsonl(path):
            if err:
                report("invalid", path, n, err)
                continue
            row, errors, warnings = parse_project(obj, strict=False)
            if row is None:
                report("invalid", path, n, "; ".join(errors))
                continue
            for w in warnings:
                report("warning", path, n, w)
            row["lanes"], row["pick"] = [lane], False
            key = url_key(row["url"])
            if key in renamed:
                row["url"], key = norm_url(renamed[key]), url_key(renamed[key])
                counts["renamed"] += 1
            if key in gone:
                counts["dropped before"] += 1
                continue
            staged.setdefault(key, []).append((lane, n, row))
    for path in sorted(staging.glob("*/devices.jsonl")):
        lane = path.parent.name
        lanes_seen.add(lane)
        for n, obj, err in read_jsonl(path):
            if err:
                report("invalid", path, n, err)
                continue
            row, errors, warnings = parse_device(obj, strict=False)
            if row is None:
                report("invalid", path, n, "; ".join(errors))
                continue
            for w in warnings:
                report("warning", path, n, w)
            for r in row["routes"]:
                if url_key(r["url"]) in renamed:
                    r["url"] = renamed[url_key(r["url"])]
                    counts["renamed"] += 1
            row["routes"] = merge_routes([], [r for r in row["routes"] if url_key(r["url"]) not in gone])
            if not row["routes"]:
                counts["dropped before"] += 1
                continue
            row["lanes"] = [lane]
            staged_devs.setdefault(device_key(row), []).append((lane, n, row))

    notices = []
    merged = {k: merge_staged(v, notices.append) for k, v in sorted(staged.items())}
    result, tally, kept_notes = dict(existing), {"added": 0, "changed": 0, "unchanged": 0}, []
    for key, row in merged.items():
        if key not in existing:
            result[key] = row
            tally["added"] += 1
            continue
        new, kept = combine(existing[key], row)
        if kept:
            kept_notes.append(f"kept data/ value  {row['url']}: {', '.join(kept)}")
        tally["changed" if ordered_project(new) != ordered_project(existing[key]) else "unchanged"] += 1
        result[key] = new
    only_data = len(set(existing) - set(merged))

    dev_result, dev_tally = dict(dev_existing), {"added": 0, "changed": 0, "unchanged": 0}
    for key, entries in sorted(staged_devs.items()):
        row = merge_devices(entries, notices.append)
        if key not in dev_existing:
            dev_result[key] = row
            dev_tally["added"] += 1
            continue
        old = dev_existing[key]
        new = dict(old, routes=merge_routes(old["routes"], row["routes"]), notes=old["notes"] or row["notes"],
                   source=sorted(set(old["source"]) | set(row["source"])),
                   lanes=sorted(set(old["lanes"]) | set(row["lanes"]), key=lane_rank))
        dev_tally["changed" if ordered_device(new) != ordered_device(old) else "unchanged"] += 1
        dev_result[key] = new

    for line in notices + kept_notes:
        print(line)
    changed = write_projects(data, result.values())
    if dev_result and write_devices(data, dev_result.values()):
        changed.append("devices.jsonl")
    print(f"\nlanes read: {', '.join(sorted(lanes_seen, key=lane_rank)) or 'none'}")
    print(f"staged project rows: {sum(len(v) for v in staged.values())} -> {len(merged)} distinct URLs")
    print(f"projects: added {tally['added']}, changed {tally['changed']}, unchanged {tally['unchanged']}, "
          f"only in data/ {only_data}; total {len(result)}")
    print(f"devices: added {dev_tally['added']}, changed {dev_tally['changed']}, "
          f"unchanged {dev_tally['unchanged']}; total {len(dev_result)}")
    print(f"skipped invalid {counts['invalid']}, warnings {counts['warnings']}, "
          f"rewritten to renamed URL {counts['renamed']}, previously dropped {counts['dropped before']}")
    print(f"files written under {data}: {', '.join(changed) or 'none (already up to date)'}")
    return 0


def check_problems(data):
    """Return every schema problem under the data directory."""
    problems = []
    layers_path = data / "layers.json"
    try:
        layers = load_json(layers_path, None)
    except json.JSONDecodeError as exc:
        layers, problems = [], problems + [f"{rel(layers_path)}: not valid JSON ({exc.msg})"]
    if layers is None:
        problems.append(f"{rel(layers_path)}: missing")
    elif layers:
        ids = [x.get("id") for x in layers if isinstance(x, dict)]
        if len(ids) != len(layers) or any(not all(isinstance(x.get(k), str) and x.get(k) for k in ("id", "title", "blurb"))
                                          for x in layers):
            problems.append(f"{rel(layers_path)}: every entry needs a non-empty id, title and blurb")
        if sorted(i for i in ids if i) != sorted(LAYERS):
            problems.append(f"{rel(layers_path)}: ids must be exactly the {len(LAYERS)} layers "
                            f"(missing {sorted(set(LAYERS) - set(ids))}, extra {sorted(set(ids) - set(LAYERS))})")
    rows, more, _ = load_projects(data, strict=True)
    problems += more
    seen = {}
    for path, n, row in rows:
        key = url_key(row["url"])
        if key in seen:
            problems.append(f"{rel(path)}:{n}: duplicate URL, also at {seen[key]}")
        else:
            seen[key] = f"{path.name}:{n}"
    devs, more, _ = load_devices(data, strict=True)
    problems += more
    seen_dev = {}
    for n, row in devs:
        if device_key(row) in seen_dev:
            problems.append(f"{rel(data / 'devices.jsonl')}:{n}: duplicate device, also on line {seen_dev[device_key(row)]}")
        seen_dev.setdefault(device_key(row), n)
    for name in ("github.json", "links.json"):
        try:
            load_json(data / name, {})
        except json.JSONDecodeError as exc:
            problems.append(f"{rel(data / name)}: not valid JSON ({exc.msg})")
    return problems, len(rows), len(devs)


def cmd_check(args):
    """Validate data/ and exit non-zero with a list of problems."""
    problems, n_rows, n_devs = check_problems(Path(args.data))
    if problems:
        print(f"{len(problems)} problem(s):")
        print("\n".join(f"  {p}" for p in problems))
        return 1
    print(f"OK: {n_rows} projects, {n_devs} devices")
    return 0


GQL_FIELDS = "nameWithOwner stargazerCount pushedAt isArchived isFork licenseInfo { spdxId }"


def gh_graphql(query):
    """Run one GraphQL query through gh, backing off on rate limits; return the parsed body."""
    for attempt in range(6):
        try:
            proc = subprocess.run(["gh", "api", "graphql", "-f", f"query={query}"],
                                  capture_output=True, text=True, timeout=120)
            out, err = proc.stdout, proc.stderr
        except subprocess.TimeoutExpired:
            out, err = "", "timeout"
        except FileNotFoundError:
            sys.exit("refresh needs the GitHub CLI (gh), signed in")
        body = None
        if out.strip().startswith("{"):
            try:
                body = json.loads(out)
            except json.JSONDecodeError:
                body = None
        blob = (err + " " + json.dumps((body or {}).get("errors", []))).lower()
        limited = "rate limit" in blob or "abuse" in blob or "rate_limited" in blob
        if body is not None and body.get("data") is not None and not limited:
            return body
        wait = 60 * (attempt + 1) if limited else 5 * (attempt + 1)
        print(f"  github: {'rate limited' if limited else err.strip()[:200] or 'no data'}; retrying in {wait}s",
              flush=True)
        time.sleep(wait)
    raise RuntimeError("GitHub GraphQL kept failing; run refresh again later to resume")


def due(entry, args, recheck_failures):
    """Decide whether a cached entry should be fetched again."""
    if entry is None or args.all:
        return True
    if args.only_missing:
        return False
    if recheck_failures(entry) and entry.get("checked") != today():
        return True
    try:
        age = (dt.date.today() - dt.date.fromisoformat(entry.get("checked", "1970-01-01"))).days
    except ValueError:
        return True
    return age >= args.days


def all_urls(data):
    """Return one stored address per identity across project rows and device routes."""
    rows = load_projects(data, strict=False)[0]
    devs = load_devices(data, strict=False)[0]
    urls = [r["url"] for _, _, r in rows] + [rt["url"] for _, d in devs for rt in d["routes"]]
    first = {}
    for u in urls:
        first.setdefault(url_key(u), norm_url(u))
    return sorted(first.values())


def refresh_github(data, urls, args):
    """Fetch repository facts for GitHub URLs in batches and store them in github.json."""
    path = data / "github.json"
    cache = load_cache(path)
    todo = [u for u in urls if github_repo(u) and due(cache.get(url_key(u)), args, lambda e: "error" in e)]
    repos = {}
    for u in todo:
        owner, name = github_repo(u)
        repos.setdefault((owner.lower(), name.lower()), (owner, name, []))[2].append(u)
    items = sorted(repos.values())
    print(f"github: {len(todo)} URLs to check in {len(items)} repositories "
          f"({sum(1 for u in urls if github_repo(u)) - len(todo)} recent ones skipped)")
    stats = {"ok": 0, "missing": 0, "renamed": 0, "error": 0}
    for start in range(0, len(items), args.batch):
        chunk = items[start:start + args.batch]
        aliases = " ".join(f"r{i}: repository(owner: {json.dumps(o)}, name: {json.dumps(n)}) {{ {GQL_FIELDS} }}"
                           for i, (o, n, _) in enumerate(chunk))
        body = gh_graphql(f"query {{ {aliases} }}")
        errors = {e.get("path", [None])[0]: e.get("type", "ERROR") for e in body.get("errors") or []}
        for i, (owner, name, members) in enumerate(chunk):
            node = body["data"].get(f"r{i}")
            for u in members:
                key = url_key(u)
                if node:
                    canon = "https://github.com/" + node["nameWithOwner"] + github_rest(u)
                    moved = node["nameWithOwner"].lower() != f"{owner}/{name}".lower()
                    cache[key] = {"checked": today(), "missing": False, "repo": node["nameWithOwner"],
                                "url": canon, "renamed": moved, "stars": node["stargazerCount"],
                                "pushed": (node.get("pushedAt") or "")[:10], "archived": node["isArchived"],
                                "fork": node["isFork"],
                                "licence": (node.get("licenseInfo") or {}).get("spdxId")}
                    stats["renamed" if moved else "ok"] += 1
                elif errors.get(f"r{i}") == "NOT_FOUND":
                    cache[key] = {"checked": today(), "missing": True, "repo": f"{owner}/{name}"}
                    stats["missing"] += 1
                else:
                    cache[key] = {**cache.get(key, {}), "checked": today(), "error": errors.get(f"r{i}", "no data")}
                    stats["error"] += 1
        save_json(path, cache)
        print(f"  github: {min(start + args.batch, len(items))}/{len(items)} repositories", flush=True)
    save_json(path, cache)
    print(f"github: ok {stats['ok']}, renamed {stats['renamed']}, missing {stats['missing']}, "
          f"errors {stats['error']}")


class Pacer:
    """Keeps requests to one host at least a second apart."""

    def __init__(self):
        self.last = 0.0

    def wait(self):
        gap = time.monotonic() - self.last
        if gap < 1.0:
            time.sleep(1.0 - gap)
        self.last = time.monotonic()


def classify(code):
    """Map an HTTP status to ok, blocked, dead or error."""
    if code < 400 or code == 416:
        return "ok"
    if code in (401, 403, 429, 999):
        return "blocked"
    if code in (404, 410):
        return "dead"
    return "error"


def check_link(url, pacer):
    """Check one URL with HEAD, then a one-byte GET; return (status, code, final URL, detail)."""
    result = ("error", None, None, "")
    for method in ("HEAD", "GET"):
        headers = {"User-Agent": USER_AGENT, "Accept": "text/html,*/*;q=0.8"}  # crates.io 404s a bare */*
        if method == "GET":
            headers["Range"] = "bytes=0-0"
        pacer.wait()
        try:
            req = urllib.request.Request(url, method=method, headers=headers)
            with urllib.request.urlopen(req, timeout=15) as resp:
                return "ok", resp.status, resp.geturl(), ""
        except urllib.error.HTTPError as exc:
            result = (classify(exc.code), exc.code, None, "")
        except urllib.error.URLError as exc:
            if isinstance(exc.reason, socket.gaierror):
                return "dns", None, None, str(exc.reason)[:120]
            result = ("error", None, None, str(exc.reason)[:120])
        except Exception as exc:  # timeouts, TLS and protocol errors all count as "error"
            result = ("error", None, None, f"{type(exc).__name__}: {exc}"[:120])
    return result


def refresh_links(data, urls, args):
    """Politely check non-GitHub URLs and store results in links.json, keyed by identity."""
    path = data / "links.json"
    cache = load_cache(path)
    others = [u for u in urls if not github_repo(u)]
    todo = [u for u in others if (cache.get(url_key(u)) or {}).get("url") != u
            or (args.not_ok and cache[url_key(u)].get("status") != "ok")
            or due(cache.get(url_key(u)), args,
                   lambda e: e.get("status") in ("dead", "dns", "error") and not e.get("working"))]
    hosts = {}
    for u in todo:
        hosts.setdefault(urllib.parse.urlsplit(u).netloc, []).append(u)
    print(f"links: {len(todo)} URLs on {len(hosts)} hosts to check ({len(others) - len(todo)} recent ones skipped)")
    lock, tally = threading.Lock(), {}

    def run_host(host_urls):
        pacer, www_pacer = Pacer(), Pacer()
        for u in host_urls:
            status, code, final, detail = check_link(u, pacer)
            working = None
            if (status in ("dead", "dns") or (status == "error" and code is None)) and www_form(u):
                alt = check_link(www_form(u), www_pacer)
                if alt[0] == "ok":
                    working = www_form(u)
            with lock:
                prev = cache.get(url_key(u)) or {}
                fails = prev.get("fails", 0) if prev.get("url") == u else 0
                if working or status in ("ok", "blocked"):
                    fails = 0
                elif status in ("dead", "dns"):
                    same_day = prev.get("checked") == today() and prev.get("status") in ("dead", "dns")
                    fails = fails if same_day and prev.get("url") == u else fails + 1
                entry = {"url": u, "status": status, "code": code, "checked": today(), "fails": fails}
                if working:
                    entry["working"] = working
                if final and norm_url(final) != u:
                    entry["final"] = final
                if detail:
                    entry["detail"] = detail
                cache[url_key(u)] = entry
                tally[status] = tally.get(status, 0) + 1
                tally["www. works"] = tally.get("www. works", 0) + bool(working)
        with lock:
            save_json(path, cache)

    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
        for fut in [pool.submit(run_host, v) for _, v in sorted(hosts.items())]:
            fut.result()
    save_json(path, cache)
    print("links: " + (", ".join(f"{k} {v}" for k, v in sorted(tally.items())) or "nothing checked"))


def cmd_refresh(args):
    """Refresh GitHub facts and link statuses for every URL in the data."""
    data = Path(args.data)
    urls = all_urls(data)
    if not args.links_only:
        refresh_github(data, urls, args)
    if not args.github_only:
        refresh_links(data, urls, args)
    return 0


def verdict(url, gh, links):
    """Return ('drop', reason), ('rename', new URL, why) or None for one URL."""
    key = url_key(url)
    if github_repo(url):
        entry = gh.get(key)
        if entry and entry.get("missing"):
            return "drop", f"GitHub repository {entry.get('repo')} not found (checked {entry['checked']})"
        if entry and entry.get("url") and norm_url(entry["url"]) != norm_url(url):
            return "rename", norm_url(entry["url"]), "renamed on GitHub"
        return None
    entry = links.get(key)
    if not entry or entry.get("url") != norm_url(url):
        return None
    if entry.get("working"):
        return "rename", entry["working"], f"bare host gave {entry['status']}; www. works"
    if entry.get("status") in ("dead", "dns") and entry.get("fails", 0) >= 2:
        what = f"HTTP {entry.get('code')}" if entry.get("status") == "dead" else "DNS failure"
        return "drop", f"{what} on {entry['fails']} checks (last {entry['checked']})"
    return None


def cmd_prune(args):
    """List (or with --apply, drop) dead rows; rewrite renamed repos and hosts that need www."""
    data = Path(args.data)
    gh, links = load_cache(data / "github.json"), load_cache(data / "links.json")
    rows, problems, lost = load_projects(data, strict=False)
    devs, dev_problems, dev_lost = load_devices(data, strict=False)
    if lost or dev_lost or any("but the row is in" in p for p in problems):
        print("data/ has rows that cannot be read or sit in the wrong file; run check and fix them first")
        return 1
    stamp, dropped, keep, renames = today(), [], {}, 0
    verdicts = [(verdict(r["url"], gh, links), r) for _, _, r in rows]
    for v, row in sorted(verdicts, key=lambda x: (bool(x[0] and x[0][0] == "rename"), x[1]["layer"], project_sort(x[1]))):
        if v and v[0] == "drop":
            print(f"drop    {row['layer']:15} {row['url']}  ({v[1]})")
            dropped.append({"type": "project", "url": row["url"], "reason": v[1], "dropped": stamp,
                            "row": ordered_project(row)})
            continue
        if v and v[0] == "rename":
            print(f"rename  {row['layer']:15} {row['url']} -> {v[1]}  ({v[2]})")
            row = dict(row, url=v[1])
            renames += 1
        key = url_key(row["url"])
        if key in keep:
            row, kept = combine(keep[key], row)
            print(f"merge   {row['url']} is already listed; the renamed row fills its empty fields"
                  + (f" (its own {', '.join(kept)} not kept)" if kept else ""))
        keep[key] = row
    new_devs = []
    for _, dev in devs:
        routes = []
        for r in dev["routes"]:
            v = verdict(r["url"], gh, links)
            label = f"{dev['vendor']} {dev['model']} via {r['via']}"
            if v and v[0] == "drop":
                print(f"drop    route {label}: {r['url']}  ({v[1]})")
                dropped.append({"type": "route", "url": r["url"], "reason": v[1], "dropped": stamp,
                                "device": f"{dev['vendor']} {dev['model']}", "row": r})
                continue
            if v and v[0] == "rename":
                print(f"rename  route {label}: {r['url']} -> {v[1]}  ({v[2]})")
                fragment = urllib.parse.urlsplit(r["url"]).fragment
                r = dict(r, url=v[1] + (f"#{fragment}" if fragment else ""))
                renames += 1
            routes = merge_routes(routes, [r])
        if routes:
            new_devs.append(dict(dev, routes=routes))
        else:
            print(f"drop    device {dev['vendor']} {dev['model']} (no routes left)")
    print(f"\n{len(dropped)} to drop, {renames} to rewrite")
    if not args.apply:
        print("dry run; add --apply to move them to data/dropped.jsonl and rewrite URLs")
        return 0
    if dropped:
        path = data / "dropped.jsonl"
        known = {(url_key(o["url"]), o.get("device", "")) for _, o, _ in read_jsonl(path)
                 if isinstance(o, dict) and isinstance(o.get("url"), str)} if path.exists() else set()
        fresh = [d for d in dropped if (url_key(d["url"]), d.get("device", "")) not in known]
        with path.open("a", encoding="utf-8") as fh:
            fh.writelines(dumps(d) + "\n" for d in fresh)
    write_projects(data, keep.values())
    if devs:
        write_devices(data, new_devs)
    print("applied")
    return 0


def cell(value):
    """Make text safe inside a Markdown table cell."""
    return " ".join(str(value).split()).replace("|", "\\|")


def link(text, url):
    """Return a Markdown link whose text and target cannot break a table."""
    label = cell(text).replace("[", "\\[").replace("]", "\\]")
    target = url.replace("|", "%7C").replace(" ", "%20")
    if "(" in target or ")" in target:
        target = f"<{target}>"
    return f"[{label}]({target})"


def slugger():
    """Return a function giving GitHub-style heading anchors, unique per page."""
    seen = {}

    def slug(heading):
        base = re.sub(r"[^\w\- ]", "", heading.strip().lower()).replace(" ", "-")
        n = seen.get(base, 0)
        seen[base] = n + 1
        return base if n == 0 else f"{base}-{n}"
    return slug


def plural(n, word):
    """Return '1 group' or '3 groups'."""
    return f"{n} {word}{'' if n == 1 else 's'}"


def stars_text(n):
    """Format a star count compactly (950, 1.2k, 23k)."""
    if n < 1000:
        return str(n)
    if n < 10000:
        return f"{n / 1000:.1f}".rstrip("0").rstrip(".") + "k"
    return f"{round(n / 1000)}k"


class Facts:
    """GitHub facts for rows, resolved once per build."""

    def __init__(self, data, date):
        self.gh = load_cache(data / "github.json")
        self.quiet_before = (date - dt.timedelta(days=730)).isoformat()

    def get(self, row):
        entry = self.gh.get(url_key(row["url"])) if github_repo(row["url"]) else None
        return entry if entry and not entry.get("missing") and "stars" in entry else None

    def sort_key(self, row):
        """Repository roots by stars, then roots without facts; sub-paths and non-GitHub rows last, by name."""
        f = self.get(row)
        name = row["name"].casefold()
        if not is_repo_root(row["url"]):
            return (2, 0, name, row["url"])
        return (0, -f["stars"], name, row["url"]) if f else (1, 0, name, row["url"])

    def name_cell(self, row):
        f = self.get(row)
        flag = ""
        if f and f.get("archived"):
            flag = " (archived)"
        elif f and f.get("pushed") and f["pushed"] < self.quiet_before:
            flag = " (quiet)"
        return link(row["name"], row["url"]) + flag

    def licence_cell(self, row):
        lic = row["licence"]
        f = self.get(row)
        if lic == "unknown" and f and f.get("licence") and f["licence"] not in ("NOASSERTION", "OTHER"):
            lic = f["licence"]
        if row["access"] != "open":
            lic = row["access"] if lic == "unknown" else f"{lic}, {row['access']}"
        return cell(lic)

    def stars_cell(self, row):
        f = self.get(row) if is_repo_root(row["url"]) else None
        return stars_text(f["stars"]) if f else ""

    def push_cell(self, row):
        f = self.get(row) if is_repo_root(row["url"]) else None
        return f["pushed"][:7] if f and f.get("pushed") else ""


def works_with(row, limit=6):
    """Devices it works with, else its signals, shortened to a few names."""
    items = row["devices"] or row["signals"]
    text = ", ".join(items[:limit])
    if len(items) > limit:
        text += f" and {len(items) - limit} more"
    return cell(text)


def render_layer(layer, rows, facts):
    """Render one layers/<id>.md page."""
    groups = {}
    for r in rows:
        groups.setdefault(r["group"], []).append(r)
    order = sorted(groups, key=lambda g: (-len(groups[g]), g.casefold()))
    slug = slugger()
    slug(layer["title"])
    count = f"{plural(len(rows), 'project')} in {plural(len(groups), 'group')}. " if rows else "Nothing listed here yet. "
    out = [f"# {layer['title']}", "", layer["blurb"], "",
           f"{count}Generated from "
           f"[`data/projects/{layer['id']}.jsonl`](../data/projects/{layer['id']}.jsonl); "
           f"to add one, see [CONTRIBUTING](../CONTRIBUTING.md). [Back to the index](../README.md).", ""]
    if len(groups) > 1:
        out += [" · ".join(f"[{cell(g)}](#{slug(g)})" for g in order), ""]
    for g in order:
        out += [f"## {g}", "", "| Name | What it does | Works with | Licence | Stars | Last push |",
                "| --- | --- | --- | --- | ---: | --- |"]
        for r in sorted(groups[g], key=facts.sort_key):
            out.append(f"| {facts.name_cell(r)} | {cell(r['what'])} | {works_with(r)} | "
                       f"{facts.licence_cell(r)} | {facts.stars_cell(r)} | {facts.push_cell(r)} |")
        out.append("")
    return "\n".join(out)


def device_summary(devs):
    """Return (devices, vendors, devices with a raw route)."""
    return len(devs), len({d["vendor"].casefold() for d in devs}), sum(1 for d in devs if any(r["raw"] for r in d["routes"]))


def route_lines(routes, show):
    """One line per route, joined with <br>; an empty value keeps its line with a non-breaking space."""
    return "<br>".join(show(r) or "&nbsp;" for r in routes)


def render_devices(devs):
    """Render devices.md: one table per vendor, one line per route in each route cell."""
    devs = normalise_devices(devs)
    n, vendors, raw = device_summary(devs)
    by_vendor = {}
    for d in devs:
        by_vendor.setdefault(d["vendor"], []).append(d)
    order = sorted(by_vendor, key=lambda v: (-len(by_vendor[v]), v.casefold()))
    slug = slugger()
    slug("Devices and their open routes")
    out = ["# Devices and their open routes", "",
           f"{plural(n, 'device')} from {plural(vendors, 'vendor')}; {raw} with at least one route that gives raw signal. "
           "Raw signal means sample-level PPG, ECG or motion data, not only the vendor's computed numbers. "
           "Generated from [`data/devices.jsonl`](data/devices.jsonl); [back to the index](README.md).", ""]
    if len(order) > 1:
        out += [" · ".join(f"[{cell(v)}](#{slug(v)})" for v in order), ""]
    for v in order:
        out += [f"## {v}", "", "| Model | Class | Open route | Signals | Raw signal | What it needs |",
                "| --- | --- | --- | --- | --- | --- |"]
        for d in sorted(by_vendor[v], key=lambda d: d["model"].casefold()):
            if not d["routes"]:
                out.append(f"| {cell(d['model'])} | {d['class']} | none known | | | |")
                continue
            cells = [route_lines(d["routes"], f) for f in (
                lambda r: link(r["via"], r["url"]) + f" ({r['route']})",
                lambda r: cell(", ".join(r["signals"])),
                lambda r: "yes" if r["raw"] else "no",
                lambda r: cell(r["needs"]))]
            out.append(f"| {cell(d['model'])} | {d['class']} | " + " | ".join(cells) + " |")
        out.append("")
    return "\n".join(out)


def render_readme_block(layers, per_layer, devs, facts, date, top):
    """Render the generated part of README.md, markers included."""
    total = sum(len(v) for v in per_layer.values())
    n, vendors, raw = device_summary(devs)
    filled = sum(1 for layer in layers if per_layer.get(layer["id"]))
    out = [BEGIN, "", f"_Generated on {date}: {plural(total, 'project')} in {filled} of {len(layers)} layers, and {plural(n, 'device')}. "
           "Edit the files in `data/`, not this block, then run `python3 scripts/build.py build`._", "",
           "## Contents", "", "| Layer | What's in it | Projects |", "| --- | --- | ---: |"]
    for layer in layers:
        out.append(f"| [{cell(layer['title'])}](layers/{layer['id']}.md) | {cell(layer['blurb'])} | "
                   f"{len(per_layer.get(layer['id'], []))} |")
    out += ["", f"**Devices:** [devices.md](devices.md) maps {plural(n, 'device')} from {plural(vendors, 'vendor')} "
            f"to their open routes; {raw} with a route that gives raw signal.", ""]
    for layer in layers:
        rows = per_layer.get(layer["id"], [])
        if not rows:
            continue
        shown = [r for r in rows if r.get("pick") or not github_repo(r["url"]) or is_repo_root(r["url"])]
        best = sorted(shown, key=lambda r: (not r.get("pick"), facts.sort_key(r)))[:top]
        out += [f"## {layer['title']}", "", "| Name | What it does | Licence | Stars |", "| --- | --- | --- | ---: |"]
        out += [f"| {facts.name_cell(r)} | {cell(r['what'])} | {facts.licence_cell(r)} | {facts.stars_cell(r)} |"
                for r in best]
        out += ["", f"[See all {len(rows)} in {layer['title']}](layers/{layer['id']}.md)", ""]
    out.append(END)
    return "\n".join(out)


def cmd_build(args):
    """Generate layers/*.md, devices.md and the README's generated block."""
    data, out = Path(args.data), Path(args.out)
    date = dt.date.fromisoformat(args.date) if args.date else dt.date.today()
    problems, _, _ = check_problems(data)
    if problems:
        print(f"warning: data has {len(problems)} problem(s); run check. Rows that cannot be read are left out.")
    layers = load_json(data / "layers.json", None)
    if not layers:
        sys.exit(f"{data / 'layers.json'} is missing or empty")
    rows = load_projects(data, strict=False)[0]
    devs = [d for _, d in load_devices(data, strict=False)[0]]
    per_layer = {}
    for _, _, r in rows:
        per_layer.setdefault(r["layer"], []).append(r)
    facts = Facts(data, date)
    changed = []
    for layer in layers:
        if write_text(out / "layers" / f"{layer['id']}.md", render_layer(layer, per_layer.get(layer["id"], []), facts)):
            changed.append(f"layers/{layer['id']}.md")
    if write_text(out / "devices.md", render_devices(devs)):
        changed.append("devices.md")
    readme = out / "README.md"
    current = readme.read_text(encoding="utf-8") if readme.exists() else f"# Awesome wearables\n\n{BEGIN}\n{END}\n"
    if current.count(BEGIN) != 1 or current.count(END) != 1 or current.index(BEGIN) > current.index(END):
        print(f"{readme}: needs exactly one {BEGIN} followed by one {END}; README left untouched")
        return 1
    head, rest = current.split(BEGIN, 1)
    tail = rest.split(END, 1)[1]
    block = render_readme_block(layers, per_layer, devs, facts, date.isoformat(), args.top)
    if write_text(readme, head + block + tail):
        changed.append("README.md")
    print(f"built {len(rows)} projects in {len(per_layer)} layers and {len(devs)} devices; "
          f"changed: {', '.join(changed) or 'nothing'}")
    return 0


def show(title, counter, limit=None):
    """Print a count table, largest first."""
    print(f"\n{title}")
    items = sorted(counter.items(), key=lambda kv: (-kv[1], kv[0]))
    for k, v in items[:limit]:
        print(f"  {v:6}  {k}")
    if limit and len(items) > limit:
        print(f"  ... and {len(items) - limit} more")


def cmd_stats(args):
    """Print counts by layer, group, lane, source, licence and device vendor."""
    data = Path(args.data)
    rows = [r for _, _, r in load_projects(data, strict=False)[0]]
    devs = normalise_devices([d for _, d in load_devices(data, strict=False)[0]])
    print(f"{len(rows)} projects, {len(devs)} devices")
    show("per layer", Counter([r["layer"] for r in rows]))
    show("per group (top 20)", Counter([f"{r['layer']} / {r['group']}" for r in rows]), 20)
    show("per lane", Counter([ln for r in rows for ln in r["lanes"]] or ["(none)"]))
    show("per source", Counter([s for r in rows for s in r["source"]] or ["(none)"]))
    show("per licence", Counter([r["licence"] for r in rows]))
    show("per access", Counter([r["access"] for r in rows]))
    show("devices per vendor", Counter([d["vendor"] for d in devs]))
    raw = sum(1 for d in devs if any(r["raw"] for r in d["routes"]))
    print(f"\ndevices with at least one raw route: {raw} of {len(devs)}")
    return 0


def main(argv=None):
    """Parse arguments and run a subcommand."""
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--data", default=str(ROOT / "data"), help="data directory (default: repo data/)")
    common.add_argument("--out", default=str(ROOT), help="where README.md, devices.md and layers/ go")
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("import-staging", parents=[common], help="merge .staging lane files into data/")
    p.add_argument("--staging", default=str(ROOT / ".staging"))
    p.set_defaults(func=cmd_import)
    sub.add_parser("check", parents=[common], help="validate data/").set_defaults(func=cmd_check)
    p = sub.add_parser("refresh", parents=[common], help="fetch GitHub facts and check other links")
    p.add_argument("--only-missing", action="store_true", help="only URLs never checked")
    p.add_argument("--all", action="store_true", help="re-check everything")
    p.add_argument("--days", type=int, default=7, help="skip entries checked this many days ago or less")
    p.add_argument("--batch", type=int, default=40, help="repositories per GraphQL query")
    p.add_argument("--not-ok", action="store_true", help="also re-check links whose last status was not ok")
    p.add_argument("--github-only", action="store_true")
    p.add_argument("--links-only", action="store_true")
    p.set_defaults(func=cmd_refresh)
    p = sub.add_parser("prune", parents=[common], help="list or drop dead rows, rewrite renamed repos")
    p.add_argument("--apply", action="store_true")
    p.set_defaults(func=cmd_prune)
    p = sub.add_parser("build", parents=[common], help="generate the Markdown pages")
    p.add_argument("--date", help="generated-on date, YYYY-MM-DD (default today)")
    p.add_argument("--top", type=int, default=15, help="rows per layer in the README")
    p.set_defaults(func=cmd_build)
    sub.add_parser("stats", parents=[common], help="print counts").set_defaults(func=cmd_stats)
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
