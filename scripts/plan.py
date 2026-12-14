"""Offline date planning and deterministic sampling. No network or observed data."""
import csv
import hashlib
import json
import sys
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONFIG = json.loads((ROOT / "config/pilot.json").read_text(encoding="utf-8"))


def calendar_rows(config=CONFIG):
    start, end = (date.fromisoformat(config[key]) for key in ("start", "end"))
    radius = timedelta(days=config["publication_radius_days"])
    buffer = timedelta(days=max(config["sensitivity_days"] + [radius.days])
                       + config["index_buffer_days"])
    for offset in range((end - start).days + 1):
        day = start + timedelta(days=offset)
        yield {"event_date": day.isoformat(),
               "phase": "calibration" if day.isoformat() in config["calibration_dates"] else "holdout",
               "publish_from": (day - radius).isoformat(), "publish_to": (day + radius).isoformat(),
               "index_from": (day - buffer).isoformat(), "index_to": (day + buffer).isoformat()}


def anniversary_fields(day, birth, death, kind):
    """Exact Gregorian dates only. Unresolved calendars require separate review."""
    if birth > death or day <= death:
        raise ValueError("Invalid chronology or subject not yet deceased")
    origin = {"birth": birth, "death": death}[kind]
    if (day.month, day.day) != (origin.month, origin.day):
        raise ValueError("Not an exact anniversary")
    years = day.year - origin.year
    age = day.year - death.year - int((day.month, day.day) < (death.month, death.day))
    return years, age


def milestone(years):
    if years < 1:
        raise ValueError("An anniversary requires positive years")
    return next((str(n) for n in (100, 50, 10, 5) if years % n == 0), "other")


def sample_ids(keys, stratum, size, seed=CONFIG["seed"]):
    """Simple deterministic hash ranking, one stratum at a time."""
    def rank(key):
        return hashlib.sha256(f"{seed}|{stratum}|{key}".encode("utf-8")).hexdigest(), key
    return sorted(set(keys), key=rank)[:size]


if __name__ == "__main__":
    rows = list(calendar_rows())
    writer = csv.DictWriter(sys.stdout, fieldnames=list(rows[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
