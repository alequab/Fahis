"""Open the recordings Fahis saved, so a drive or a problem can be looked at again without a spreadsheet.

A recording is a CSV file with one row for each update. A blank cell means no new reading came in that update.
"""
import csv
import hashlib
import hmac
import json
import math
import os
import re
from datetime import datetime

import car_analysis

NAME = re.compile(r"(drive|moment)_(\d{8}_\d{6})(_\d+)?\.csv")
ABOUT_FILE = "recordings.json"
TAIL_BYTES = 16 * 1024
MAX_BYTES = 80 * 1024 * 1024


def read_time(text):
    """The time in a cell, or None. A damaged one can pass for a time with a zone, which can't be compared with the others."""
    try:
        return datetime.fromisoformat(text).replace(tzinfo=None)
    except ValueError:
        return None


def read_cell(text):
    """A number if it is one, else the text, such as "Closed loop" or "255+"."""
    try:
        number = float(text)
    except ValueError:
        return text
    return number if math.isfinite(number) else text


def car_mark(key, secret):
    """Tells one saved car's recordings from another's without giving away the VIN beside files people share."""
    return hmac.new(secret.encode(), key.encode(), hashlib.sha256).hexdigest()[:12]


def about(folder):
    """What Fahis knows about each recording besides its readings: its car, and why a moment was saved."""
    try:
        saved = json.loads((folder / ABOUT_FILE).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    return {name: details for name, details in saved.items() if isinstance(details, dict)} if isinstance(saved, dict) else {}


def remember(folder, name, **details):
    """Keep what's known about one recording, and drop what was kept about files that are gone."""
    kept = {known: known_details for known, known_details in about(folder).items() if (folder / known).is_file()}
    kept[name] = {key: value for key, value in details.items() if value not in (None, [])}
    temporary = folder / f"{ABOUT_FILE}.tmp"
    temporary.write_text(json.dumps(kept, ensure_ascii=False, indent=1), encoding="utf-8")
    os.replace(temporary, folder / ABOUT_FILE)


def span(path):
    """The first and last time in a recording, found without reading all of it. (None, None) if it has no rows."""
    when = lambda line: read_time(line.split(b",", 1)[0].strip().decode("ascii", "replace"))
    with path.open("rb") as file:
        file.readline()
        first = when(file.readline())
        file.seek(0, os.SEEK_END)
        file.seek(max(file.tell() - TAIL_BYTES, 0))
        last = next((found for found in map(when, reversed(file.read().splitlines())) if found), None)
    return (first, last) if first else (None, None)


def listing(folder, demo=False):
    """Describe the saved recordings, newest first. Demo and real ones are never listed together."""
    known, found = about(folder), []
    for path in folder.glob("*.csv") if folder.is_dir() else []:
        name, details = NAME.fullmatch(path.name), known.get(path.name, {})
        if not name or (details.get("source") == "demo") != demo:
            continue
        try:
            first, last = span(path)
            size = path.stat().st_size
        except OSError:
            continue
        started = first or datetime.strptime(name.group(2), "%Y%m%d_%H%M%S")
        found.append({"name": path.name, "kind": name.group(1), "started": started.isoformat(timespec="seconds"), "bytes": size,
                      "seconds": max((last - first).total_seconds(), 0) if first and last else 0,
                      **{key: details.get(key) for key in ("car", "reason", "source")}})
    return sorted(found, key=lambda item: (item["started"], item["name"]), reverse=True)


def find(folder, name, demo=False):
    """The path of a recording this page may open, or None."""
    if not NAME.fullmatch(str(name)) or not (folder / name).is_file():
        return None
    return folder / name if (about(folder).get(name, {}).get("source") == "demo") == demo else None


def delete(folder, name, demo=False):
    """Remove a recording. Returns whether there was one."""
    path = find(folder, name, demo)
    if path is None:
        return False
    path.unlink()
    return True


class Recording:
    """One recording, read into memory: when each row was taken, and every new reading in each column."""

    def __init__(self, path, titles):
        """`titles` says which live value each column title stands for. A column it doesn't know is still kept."""
        if path.stat().st_size > MAX_BYTES:
            raise ValueError("This recording is too large to open here. Open it in a spreadsheet instead.")
        self.started = None
        self.times = []
        self.columns = []
        self.stats = car_analysis.DriveStats()
        self.latest = {}
        with path.open(newline="", encoding="utf-8-sig", errors="replace") as file:
            rows = csv.reader(file)
            for title in next(rows, [])[1:]:
                self.columns.append({"title": title, "pid": titles.get(title), "rows": [], "values": []})
            try:
                self.read_rows(rows)
            except csv.Error:
                pass
        if not any(column["rows"] for column in self.columns):
            raise ValueError("This recording has no readings in it.")

    def read_rows(self, rows):
        read_at, seconds, before = {}, 0.0, None
        for cells in rows:
            stamp = read_time(cells[0]) if len(cells) == len(self.columns) + 1 else None
            if stamp is None:
                continue
            if before is None:
                self.started = stamp
            else:
                seconds += max((stamp - before).total_seconds(), 0)
            before = stamp
            row = len(self.times)
            self.times.append(round(seconds, 3))
            for column, text in zip(self.columns, cells[1:]):
                if text == "":
                    continue
                value = read_cell(text)
                column["rows"].append(row)
                column["values"].append(value)
                if column["pid"] is not None:
                    self.latest[column["pid"]], read_at[column["pid"]] = value, seconds
            self.stats.update(self.latest, read_at, seconds)

    @property
    def seconds(self):
        return self.times[-1]
