#!/usr/bin/env python3
"""log_errors.py - summarise a syslog-style file by level and by service.

Line format (mock data only):
    <timestamp> <host> <service>[<pid>]: <LEVEL> <message>
    LEVEL is one of INFO, WARN, ERROR. Any other line is ignored.
"""
import re
import sys
from collections import Counter
from collections.abc import Iterable

LINE_PATTERN = re.compile(
    r"^(?P<timestamp>\S+)\s+\S+\s+(?P<service>[^\s\[]+)\[\d+\]:\s+(?P<level>INFO|WARN|ERROR)\b"
)


def parse_line(line: str) -> tuple[str, str, str] | None:
    """Return (timestamp, service, level) for a valid line, else None.

    Order is (timestamp, service, level).
    """
    match = LINE_PATTERN.match(line.strip())
    if not match:
        return None
    return (match.group("timestamp"), match.group("service"), match.group("level"))


def count_levels(lines: Iterable[str]) -> dict[str, int]:
    """Count valid lines per level. Invalid lines are skipped."""
    counts = Counter()
    for line in lines:
        parsed = parse_line(line)
        if parsed:
            _, _, level = parsed
            counts[level] += 1
    return dict(counts)


def top_services(lines: Iterable[str], n: int = 5, level: str = "ERROR") -> list[tuple[str, int]]:
    """Return up to n (service, count) pairs for lines at `level`.

    Order of each pair is (service, count). Sorted by count descending,
    then service name ascending.
    """
    counts = Counter()
    for line in lines:
        parsed = parse_line(line)
        if parsed:
            _, service, line_level = parsed
            if line_level == level:
                counts[service] += 1

    sorted_services = sorted(counts.items(), key=lambda item: (-item[1], item[0]))
    return sorted_services[:n]


def main(argv: list[str]) -> int:
    """Print one 'LEVEL COUNT' line per level (sorted by level name),
    then one 'SERVICE COUNT' line per top ERROR service.

    Returns 2 if no file argument, 1 if the file cannot be opened, else 0.
    """
    if len(argv) < 2:
        return 2

    filepath = argv[1]
    try:
        with open(filepath, "r", encoding="utf-8") as fh:
            lines = fh.readlines()
    except OSError:
        return 1

    levels = count_levels(lines)
    for level in sorted(levels):
        print(f"{level} {levels[level]}")

    services = top_services(lines, n=5, level="ERROR")
    for service, count in services:
        print(f"{service} {count}")

    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
