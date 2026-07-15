import unittest

from factorial import check_input_range, ask_for_number
from unittest.mock import patch

class TestCheckInputRange(unittest.TestCase):
    def test_number_in_range(self):
        is_valid, msg = check_input_range(5, (3, 10))
        self.assertTrue(is_valid)
        self.assertEqual(msg, "Число должно быть в диапазоне 3 - 10")

    def test_number_below_range(self):
        is_valid, msg = check_input_range(1, (3, 10))
        self.assertFalse(is_valid)
        self.assertEqual(msg, "Число должно быть в диапазоне 3 - 10")

    def test_number_above_range(self):
        is_valid, msg = check_input_range(11, (3, 10))
        self.assertFalse(is_valid)
        self.assertEqual(msg, "Число должно быть в диапазоне 3 - 10")

class TestAskForNumber(unittest.TestCase):
    @patch('builtins.input', side_effect=['5'])
    def test_valid_input(self, mock_input):
        result = ask_for_number("Введите число: ", None)
        self.assertEqual(result, 5)

    @patch('builtins.input', side_effect=['-5', '5'])
    def test_invalid_and_valid_input(self, mock_input):
        result = ask_for_number("Введите число: ", None)
        self.assertEqual(result, 5)

