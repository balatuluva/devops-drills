"""bank_holidays.py - next UK bank holiday from GOV.UK-format JSON.
Stub: each function raises NotImplementedError until you write it.
Exit codes: 0 ok, 1 could not get or read the data, 2 bad arguments.
"""
import argparse
import json
import sys
import urllib.error
import urllib.request
from datetime import date

URL = "https://www.gov.uk/bank-holidays.json"


class FetchError(Exception):
    """Raised when the data cannot be downloaded or parsed."""


# ---- Part 1 (Thu 24 Dec) ----
def load_events(data, division="england-and-wales"):
    """Return [(date_str, title), ...] for one division, sorted by date.
    Raise ValueError if the division is not in data."""
    if division not in data:
        raise ValueError(f"unknown division: {division}")
    events = [(ev["date"], ev["title"]) for ev in data[division]["events"]]
    return sorted(events)


def next_holiday(events, today):
    """Return the first (date_str, title) on or after today (a date), or None."""
    for day_str, title in events:
        if date.fromisoformat(day_str) >= today:
            return (day_str, title)
    return None


# ---- Part 2a (Mon 28 Dec) ----
def fetch_json(url=URL, timeout=10.0, opener=urllib.request.urlopen):
    """Download and parse JSON. Raise FetchError on HTTPError, URLError or bad JSON."""
    raise NotImplementedError("Part 2a")


# ---- Part 2b (Wed 30 Dec) ----
def holidays_in_year(events, year):
    """Return the events whose date is in the given year."""
    raise NotImplementedError("Part 2b")


def build_parser():
    raise NotImplementedError("Part 2b")


def main(argv=None, opener=urllib.request.urlopen):
    raise NotImplementedError("Part 2b")


if __name__ == "__main__":
    sys.exit(main())
