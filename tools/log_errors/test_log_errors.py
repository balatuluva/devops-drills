"""Tests for log_errors.py. Run: python3 -m unittest -v"""
import os
import tempfile
import unittest

from log_errors import count_levels, main, parse_line, top_services

GOOD = "2026-12-01T04:30:15 web-01 nginx[1234]: ERROR upstream timed out"
LINES = [
    "2026-12-01T04:00:00 web-01 api[11]: ERROR a",
    "2026-12-01T04:00:01 web-02 api[12]: ERROR b",
    "2026-12-01T04:00:02 web-01 nginx[13]: ERROR c",
    "2026-12-01T04:00:03 web-03 cron[14]: INFO d",
    "2026-12-01T04:00:04 web-01 db-proxy[15]: WARN e",
    "junk line with no structure",
]


class TestParseLine(unittest.TestCase):
    def test_parse_line_returns_timestamp_service_level(self):
        self.assertEqual(parse_line(GOOD), ("2026-12-01T04:30:15", "nginx", "ERROR"))

    def test_parse_line_service_with_hyphen(self):
        self.assertEqual(parse_line(LINES[4])[1], "db-proxy")

    def test_parse_line_junk_returns_none(self):
        self.assertIsNone(parse_line("junk line with no structure"))

    def test_parse_line_unknown_level_returns_none(self):
        self.assertIsNone(parse_line("2026-12-01T04:00:00 web-01 api[1]: DEBUG x"))


class TestCounts(unittest.TestCase):
    def test_count_levels_ignores_junk(self):
        self.assertEqual(count_levels(LINES), {"ERROR": 3, "INFO": 1, "WARN": 1})

    def test_top_services_returns_service_then_count(self):
        self.assertEqual(top_services(LINES), [("api", 2), ("nginx", 1)])

    def test_top_services_respects_n(self):
        self.assertEqual(top_services(LINES, n=1), [("api", 2)])

    def test_top_services_other_level(self):
        self.assertEqual(top_services(LINES, level="WARN"), [("db-proxy", 1)])


class TestMain(unittest.TestCase):
    def test_main_no_args_returns_2(self):
        self.assertEqual(main(["log_errors.py"]), 2)

    def test_main_missing_file_returns_1(self):
        self.assertEqual(main(["log_errors.py", "/no/such/file.log"]), 1)

    def test_main_real_file_returns_0(self):
        with tempfile.NamedTemporaryFile("w", suffix=".log", delete=False) as fh:
            fh.write("\n".join(LINES) + "\n")
        try:
            self.assertEqual(main(["log_errors.py", fh.name]), 0)
        finally:
            os.remove(fh.name)


if __name__ == "__main__":
    unittest.main()
