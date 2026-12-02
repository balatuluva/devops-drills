#!/usr/bin/env python3
"""regex_toy.py - pull fields out of one mock syslog line with a regex."""
import re

LINE = "2026-12-01T04:30:15 web-01 nginx[1234]: ERROR upstream timed out"
PATTERN = r"^(\S+) \S+ ([\w-]+)\[\d+\]: (INFO|WARN|ERROR) "

m = re.search(PATTERN, LINE)
if m:
    print("groups :", m.groups())
    print("service:", m.group(2))
else:
    print("no match")

print("findall:", re.findall(r"\[(\d+)\]", LINE))
