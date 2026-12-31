"""Test 1, task B1. Offline: every opener here is fake."""
import io
import unittest
import urllib.error
import urllib.request

from status_of import status_of


class Resp(io.BytesIO):
    status = 200


def ok(url, timeout=None):
    return Resp(b"hello")


def http_404(url, timeout=None):
    raise urllib.error.HTTPError(url, 404, "Not Found", {}, None)


def refused(url, timeout=None):
    raise urllib.error.URLError(ConnectionRefusedError(111, "Connection refused"))


class TestStatusOf(unittest.TestCase):
    def test_200(self):
        self.assertEqual(status_of("http://lab/", opener=ok), 200)

    def test_404_keeps_code(self):
        self.assertEqual(status_of("http://lab/missing", opener=http_404), 404)

    def test_network_failure_is_none(self):
        self.assertIsNone(status_of("http://lab/", opener=refused))

def status_of(url, opener=urllib.request.urlopen, timeout=5):
    """Return the HTTP status code, or None if the server could not be reached."""
    try:
        with opener(url, timeout=timeout) as resp:
            return resp.status
    except urllib.error.HTTPError as err:   # 4xx/5xx: a real answer, keep the code
        return err.code
    except urllib.error.URLError:           # refused, DNS failure, timeout
        return None

if __name__ == "__main__":
    unittest.main()
