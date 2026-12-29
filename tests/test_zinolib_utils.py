import hashlib
import unittest

from zinolib.utils import generate_authtoken, windows_codepage_cp1252


class WindowsCodepageCP1252Test(unittest.TestCase):

    def test_non_ascii_bytes(self):
        for value in range(0x80, 0x100):
            with self.subTest(value=value):
                data = bytes([value])
                error = UnicodeDecodeError("utf-8", data, 0, 1, "invalid byte")
                expected = data.decode("cp1252", errors="replace")
                self.assertEqual(windows_codepage_cp1252(error), (expected, 1))

    def test_only_decodes_the_invalid_span(self):
        data = b"before\xe2\x82after"
        error = UnicodeDecodeError("utf-8", data, 6, 8, "invalid continuation byte")
        self.assertEqual(windows_codepage_cp1252(error), ("\u00e2\u201a", 8))

    def test_reraises_encoding_errors(self):
        error = UnicodeEncodeError("ascii", "\u20ac", 0, 1, "not ASCII")
        with self.assertRaises(UnicodeEncodeError) as caught:
            windows_codepage_cp1252(error)
        self.assertIs(caught.exception, error)


class GenerateAuthtokenTest(unittest.TestCase):

    def test_generate_authtoken(self):
        challenge = "ababp"
        password = "fillifjonka"
        expected = "84f9c302c392488f3f04f69f4c87994e10511892"
        result = generate_authtoken(challenge, password)
        self.assertEqual(expected, result)
