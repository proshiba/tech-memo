import pathlib
import sys
import unittest

REPO_ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "daily-news" / "scripts"))

from ioc_url_validation import is_supported_url_scheme


class TestIocUrlValidation(unittest.TestCase):
    def test_supported_url_schemes(self):
        for scheme in ("http", "https", "ftp", "ws", "wss"):
            with self.subTest(scheme=scheme):
                self.assertTrue(is_supported_url_scheme(scheme))

    def test_scheme_check_is_case_insensitive(self):
        self.assertTrue(is_supported_url_scheme("WS"))
        self.assertTrue(is_supported_url_scheme("WSS"))

    def test_rejects_unsupported_url_schemes(self):
        for scheme in ("file", "javascript", ""):
            with self.subTest(scheme=scheme):
                self.assertFalse(is_supported_url_scheme(scheme))


if __name__ == "__main__":
    unittest.main()
