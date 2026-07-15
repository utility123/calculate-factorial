import unittest

from factorial import check_input_range


class TestCheckInputRange(unittest.TestCase):
    def test_number_in_range(self):
        is_valid, msg = check_input_range(5, (1, 10))
        self.assertTrue(is_valid)
        self.assertEqual(msg, "Число должно быть в диапазоне 1 - 10")

