#!/usr/bin/env python3
"""make_mock_syslog.py - write a fake syslog-style file (no real data)."""
import random
import sys

SERVICES = ["nginx", "api", "worker", "cron", "db-proxy"]
LEVELS = ["INFO"] * 6 + ["WARN"] * 3 + ["ERROR"] * 2


def make_line(i, rng):
    ts = f"2026-12-01T04:{i // 60 % 60:02d}:{i % 60:02d}"
    host = f"web-0{rng.randint(1, 3)}"
    service = rng.choice(SERVICES)
    pid = rng.randint(100, 9999)
    level = rng.choice(LEVELS)
    return f"{ts} {host} {service}[{pid}]: {level} mock event {i}"


def main(path, count=300, seed=7):
    rng = random.Random(seed)
    with open(path, "w") as fh:
        for i in range(count):
            fh.write(make_line(i, rng) + "\n")
        fh.write("this line is junk and must be ignored\n")
    print(f"wrote {count + 1} lines to {path}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "mock_syslog.log")
