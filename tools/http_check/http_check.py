#!/usr/bin/env python3
"""http_check.py - check a list of URLs and report status code and time taken.

URL file: one URL per line. Blank lines and lines starting with # are ignored.
"""
import sys
import time
import urllib.error
import urllib.request


def read_urls(path: str) -> list[str]:
    """Return the URLs in the file, stripped, skipping blanks and # comments."""
    urls: list[str] = []
    with open(path, "r", encoding="utf-8") as fh:
        for line in fh:
            cleaned = line.strip()
            if not cleaned or cleaned.startswith("#"):
                continue
            urls.append(cleaned)
    return urls


def check_url(
    url: str, timeout: float = 5.0, opener=urllib.request.urlopen
) -> tuple[str, int | None, float]:
    """Fetch url once and return (url, status, seconds)."""
    start = time.perf_counter()
    status: int | None = None
    try:
        with opener(url, timeout=timeout) as resp:
            status = getattr(resp, "status", None)
            if status is None and hasattr(resp, "getcode"):
                status = resp.getcode()
    except urllib.error.HTTPError as exc:
        status = exc.code
    except (urllib.error.URLError, OSError):
        status = None
    elapsed = round(time.perf_counter() - start, 3)
    return (url, status, elapsed)


def main(argv: list[str], opener=urllib.request.urlopen) -> int:
    """Print 'STATUS  SECONDS  URL' per URL (FAIL instead of STATUS when None)."""
    if len(argv) < 2:
        return 2

    try:
        urls = read_urls(argv[1])
    except OSError as exc:
        print(f"Error reading URL file '{argv[1]}': {exc}", file=sys.stderr)
        return 1

    all_ok = True
    for url in urls:
        _, status, seconds = check_url(url, opener=opener)
        label = "FAIL" if status is None else str(status)
        print(f"{label}  {seconds}  {url}")
        if status is None or not (200 <= status <= 399):
            all_ok = False

    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
