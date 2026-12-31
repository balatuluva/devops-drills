### Access Log Report (`scripts/access_report.sh`)

Summarizes a Common/Combined-style web access log using `grep`, `awk`, `sort`, `uniq`, and `sed`. Mock log, documentation-range IPs only (RFC 5737).

#### What It Reports

* Total parsed requests (`requests: <n>`)
* Status code counts, ordered lowest code first (`-- status codes`)
* Top 5 client IPs by request count, ties broken A–Z (`-- top 5 client IPs`)
* Top 3 paths returning `404`, ties broken A–Z (`-- top 3 paths returning 404`)
* 5xx error percentage to one decimal place (`-- 5xx rate`)
* Count of skipped malformed lines (`-- skipped malformed lines: <n>`)
* Timestamp of the first valid request (`-- first request time: <ts>`)

#### Usage

```bash
./scripts/access_report.sh LOGFILE

```

#### Exit Codes

| Code | Meaning |
| --- | --- |
| `0` | Report generated successfully |
| `2` | Usage error or `LOGFILE` is missing / unreadable |

#### How to Run the Tests

Generates `tests/access.log` (if missing) via `make_mock_access_log.py`, compares the Bash report against `tests/expected_report.py`, verifies exit code `2` on a missing file, and checks scripts with `shellcheck`:

```bash
./tests/test_access_report.sh
shellcheck scripts/access_report.sh tests/test_access_report.sh

```
