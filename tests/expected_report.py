"""expected_report.py - computes the same report in Python, to check the Bash version."""
import re
import sys
from collections import Counter

LINE = re.compile(r'^([0-9.]+) .* "[A-Z]+ ([^ ]+) HTTP/[0-9.]+" ([0-9]{3}) ')
rows = []
with open(sys.argv[1], encoding="utf-8") as fh:
    raw = fh.readlines()
for line in raw:
    m = LINE.match(line)
    if m:
        rows.append(m.groups())
print(f"requests: {len(rows)}")
print("-- status codes")
for code, n in sorted(Counter(r[2] for r in rows).items(), key=lambda kv: int(kv[0])):
    print(code, n)
print("-- top 5 client IPs")
for ip, n in sorted(Counter(r[0] for r in rows).items(), key=lambda kv: (-kv[1], kv[0]))[:5]:
    print(n, ip)
print("-- top 3 paths returning 404")
for p, n in sorted(Counter(r[1] for r in rows if r[2] == "404").items(), key=lambda kv: (-kv[1], kv[0]))[:3]:
    print(n, p)
print("-- 5xx rate")
print(f"{100 * sum(r[2].startswith('5') for r in rows) / len(rows):.1f}%")
print(f"-- skipped malformed lines: {len(raw) - len(rows)}")
