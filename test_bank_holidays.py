"""Offline tests for bank_holidays.py. No network is used."""
import io
import json
import os
import unittest
import urllib.error
from contextlib import redirect_stderr, redirect_stdout
from datetime import date

import bank_holidays as bh

FIXTURE = os.path.join(os.path.dirname(__file__), "tests", "fixtures", "bank-holidays-sample.json")
with open(FIXTURE, encoding="utf-8") as fh:
    DATA = json.load(fh)


class FakeResponse(io.BytesIO):
    """Behaves enough like urlopen's response: read() and a with-block."""


def opener_returning(payload):
    def fake(url, timeout=None):
        return FakeResponse(payload)
    return fake


def opener_raising(exc):
    def fake(url, timeout=None):
        raise exc
    return fake


class TestPart1(unittest.TestCase):          # Thu 24 Dec
    def test_load_sorted(self):
        events = bh.load_events(DATA)
        self.assertEqual(events[0], ("2026-12-25", "Christmas Day"))
        self.assertEqual(len(events), 5)
        self.assertEqual([d for d, _ in events], sorted(d for d, _ in events))

    def test_load_other_division(self):
        self.assertEqual(len(bh.load_events(DATA, "scotland")), 2)

    def test_unknown_division(self):
        with self.assertRaises(ValueError):
            bh.load_events(DATA, "wales-only")

    def test_next_on_the_day_itself(self):
        events = bh.load_events(DATA)
        self.assertEqual(bh.next_holiday(events, date(2026, 12, 25)), ("2026-12-25", "Christmas Day"))

    def test_next_after_christmas(self):
        events = bh.load_events(DATA)
        self.assertEqual(bh.next_holiday(events, date(2026, 12, 26))[0], "2026-12-28")

    def test_none_when_past_all(self):
        self.assertIsNone(bh.next_holiday(bh.load_events(DATA), date(2030, 1, 1)))


class TestPart2a(unittest.TestCase):         # Mon 28 Dec
    def test_fetch_ok(self):
        got = bh.fetch_json(opener=opener_returning(json.dumps(DATA).encode()))
        self.assertIn("england-and-wales", got)

    def test_fetch_http_error(self):
        err = urllib.error.HTTPError(bh.URL, 503, "Service Unavailable", {}, None)
        with self.assertRaises(bh.FetchError) as ctx:
            bh.fetch_json(opener=opener_raising(err))
        self.assertIn("503", str(ctx.exception))

    def test_fetch_url_error(self):
        with self.assertRaises(bh.FetchError):
            bh.fetch_json(opener=opener_raising(urllib.error.URLError("no route")))

    def test_fetch_bad_json(self):
        with self.assertRaises(bh.FetchError):
            bh.fetch_json(opener=opener_returning(b"<html>not json</html>"))


class TestPart2b(unittest.TestCase):         # Wed 30 Dec
    def run_main(self, argv, opener=None):
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            if opener is None:
                rc = bh.main(argv)
            else:
                rc = bh.main(argv, opener=opener)
        return rc, out.getvalue(), err.getvalue()

    def test_year_filter(self):
        self.assertEqual(len(bh.holidays_in_year(bh.load_events(DATA), 2027)), 3)

    def test_main_file_next(self):
        rc, out, _ = self.run_main(["--file", FIXTURE, "--today", "2026-12-29"])
        self.assertEqual(rc, 0)
        self.assertIn("2027-01-01", out)

    def test_main_year(self):
        rc, out, _ = self.run_main(["--file", FIXTURE, "--year", "2026"])
        self.assertEqual((rc, out.count("\n")), (0, 2))

    def test_main_fetch_failure_returns_1(self):
        rc, _, err = self.run_main([], opener=opener_raising(urllib.error.URLError("down")))
        self.assertEqual(rc, 1)
        self.assertIn("error:", err)

    def test_main_bad_date_exits_2(self):
        with self.assertRaises(SystemExit) as ctx:
            self.run_main(["--today", "25-12-2026"])
        self.assertEqual(ctx.exception.code, 2)


if __name__ == "__main__":
    unittest.main()
