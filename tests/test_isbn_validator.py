import unittest

from isbn_validator import normalize, validate


class IsbnTests(unittest.TestCase):
    def test_valid_isbn10(self):
        result = validate("0-306-40615-2")
        self.assertTrue(result["valid"])
        self.assertEqual(result["type"], "ISBN-10")

    def test_isbn10_x_check_digit(self):
        self.assertTrue(validate("0-8044-2957-X")["valid"])

    def test_lowercase_x(self):
        self.assertTrue(validate("080442957-x")["valid"])

    def test_invalid_isbn10_checksum(self):
        self.assertEqual(validate("0306406153")["reason"], "ISBN-10 check digit mismatch")

    def test_valid_isbn13_978(self):
        self.assertTrue(validate("978-0-306-40615-7")["valid"])

    def test_valid_isbn13_979(self):
        self.assertTrue(validate("9791090636071")["valid"])

    def test_invalid_isbn13_checksum(self):
        self.assertFalse(validate("9780306406158")["valid"])

    def test_non_isbn13_prefix(self):
        self.assertIn("start with 978 or 979", validate("1234567890128")["reason"])

    def test_invalid_characters(self):
        self.assertIn("nine digits", validate("03064061A2")["reason"])

    def test_unsupported_length(self):
        self.assertEqual(validate("123")["reason"], "unsupported length")

    def test_normalization(self):
        self.assertEqual(normalize(" 978 0-306-40615-7 "), "9780306406157")


if __name__ == "__main__":
    unittest.main()
