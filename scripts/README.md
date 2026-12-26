
## svc_check.sh

Checks whether one or more `systemd` units are currently active, with optional quiet mode and timestamped file logging.

### Usage
```bash
scripts/svc_check.sh [-l LOGFILE] [-q] [-h] UNIT...
```

### Exit Codes
* `0`: All specified units are active.
* `1`: At least one specified unit is not active.
* `2`: Usage error (invalid flag, missing flag argument, or no units provided).

### Testing
Run the automated test suite with:
```bash
./tests/test_svc_check.sh
```
*Note: The test suite uses `tests/fake_systemctl.sh` via the `SYSTEMCTL` environment variable so tests can run offline without real units.*
