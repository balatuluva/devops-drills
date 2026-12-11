"""Tests for http_check.py. Run: python3 -m unittest -v (no internet needed)."""
import http.server
import io
import os
import tempfile
import threading
import unittest
import urllib.error

from http_check import check_url, main, read_urls


class FakeResponse:
    """Stands in for the object urlopen returns."""
    def __init__(self, status):
        self.status = status
    def __enter__(self):
        return self
    def __exit__(self, *exc):
        return False


def opener_returning(status):
    return lambda url, timeout: FakeResponse(status)


def opener_raising(exc):
    def _open(url, timeout):
        raise exc
    return _open


class TestReadUrls(unittest.TestCase):
    def test_read_urls_skips_blank_and_comment_lines(self):
        with tempfile.NamedTemporaryFile("w", delete=False) as fh:
            fh.write("# comment\nhttp://a.example\n\n  http://b.example  \n")
        try:
            self.assertEqual(read_urls(fh.name), ["http://a.example", "http://b.example"])
        finally:
            os.remove(fh.name)


class TestCheckUrl(unittest.TestCase):
    def test_check_url_returns_url_status_seconds(self):
        url, status, secs = check_url("http://a.example", opener=opener_returning(200))
        self.assertEqual((url, status), ("http://a.example", 200))
        self.assertIsInstance(secs, float)

    def test_check_url_http_error_gives_its_code(self):
        err = urllib.error.HTTPError("http://a.example", 404, "Not Found", {}, io.BytesIO())
        self.assertEqual(check_url("http://a.example", opener=opener_raising(err))[1], 404)

    def test_check_url_network_error_gives_none(self):
        err = urllib.error.URLError("no route")
        self.assertIsNone(check_url("http://a.example", opener=opener_raising(err))[1])


class TestMain(unittest.TestCase):
    def _urlfile(self, *urls):
        fh = tempfile.NamedTemporaryFile("w", delete=False)
        fh.write("\n".join(urls) + "\n")
        fh.close()
        self.addCleanup(os.remove, fh.name)
        return fh.name

    def test_main_no_args_returns_2(self):
        self.assertEqual(main(["http_check.py"]), 2)

    def test_main_missing_file_returns_1(self):
        self.assertEqual(main(["http_check.py", "/no/such/urls.txt"]), 1)

    def test_main_all_ok_returns_0(self):
        path = self._urlfile("http://a.example", "http://b.example")
        self.assertEqual(main(["http_check.py", path], opener=opener_returning(200)), 0)

    def test_main_any_failure_returns_1(self):
        path = self._urlfile("http://a.example")
        self.assertEqual(main(["http_check.py", path], opener=opener_returning(500)), 1)


class TestAgainstLocalServer(unittest.TestCase):
    def test_check_url_against_local_server(self):
        server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), http.server.SimpleHTTPRequestHandler)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)
        port = server.server_address[1]
        self.assertEqual(check_url(f"http://127.0.0.1:{port}/no-such-page")[1], 404)


if __name__ == "__main__":
    unittest.main()
