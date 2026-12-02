
import unittest
from unittest.mock import mock_open, patch

from lab4 import calculate_sent_bytes


class TestCalculateSentBytes(unittest.TestCase):

    def test_single_log_record(self):
        log_data = (
            '192.168.1.1 - - [07/May/2017:00:16:22 +0300] '
            '"GET / HTTP/1.0" 200 23712 "-" "Mozilla/5.0"\n'
        )

        with patch("builtins.open", mock_open(read_data=log_data)):
            result = calculate_sent_bytes("test.log")

        self.assertEqual(result, 23712)

    def test_multiple_log_records(self):
        log_data = (
            '192.168.1.1 - - [07/May/2017:00:16:22 +0300] '
            '"GET / HTTP/1.0" 200 100 "-" "Mozilla/5.0"\n'
            '192.168.1.2 - - [07/May/2017:00:17:22 +0300] '
            '"GET /page HTTP/1.0" 200 250 "-" "Mozilla/5.0"\n'
        )

        with patch("builtins.open", mock_open(read_data=log_data)):
            result = calculate_sent_bytes("test.log")

        self.assertEqual(result, 350)

    def test_zero_bytes(self):
        log_data = (
            '192.168.1.1 - - [07/May/2017:00:16:22 +0300] '
            '"GET / HTTP/1.0" 200 0 "-" "Mozilla/5.0"\n'
        )

        with patch("builtins.open", mock_open(read_data=log_data)):
            result = calculate_sent_bytes("test.log")

        self.assertEqual(result, 0)


if __name__ == "__main__":
    unittest.main()
