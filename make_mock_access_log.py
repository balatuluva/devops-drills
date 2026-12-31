"""make_mock_access_log.py - writes a seeded mock web access log (no real data).
IPs come from the RFC 5737 documentation ranges, so they are never real hosts."""
import random
import sys

random.seed(27)
IPS = [f"192.0.2.{n}" for n in (10, 11, 12)] + [f"198.51.100.{n}" for n in (5, 6)] + ["203.0.113.9"]
PATHS = ["/", "/login", "/api/items", "/api/items/7", "/health", "/static/app.js", "/old-page"]
STATUS = [200] * 14 + [301, 304, 404, 404, 500, 503]

out = sys.argv[1] if len(sys.argv) > 1 else "access.log"
with open(out, "w", encoding="utf-8") as fh:
    for i in range(400):
        ip, path, st = random.choice(IPS), random.choice(PATHS), random.choice(STATUS)
        if path == "/old-page":
            st = 404
        size = 0 if st in (304,) else random.randint(200, 5000)
        minute, sec = divmod(i * 7, 60)
        fh.write(f'{ip} - - [27/Dec/2026:04:{minute % 60:02d}:{sec:02d} +0000] '
                 f'"GET {path} HTTP/1.1" {st} {size} "-" "mock-agent/1.0"\n')
    fh.write("garbage line that is not a log entry\n")
print(f"wrote 401 lines to {out}")
