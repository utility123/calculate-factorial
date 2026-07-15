import unittest

from factorial import check_input_range, ask_for_number, check_number_conditions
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
    @patch('builtins.print')
    def test_invalid_and_valid_input(self, mock_input, mock_print):
        result = ask_for_number("Введите число: ", None)
        self.assertEqual(result, 5)

class TestCheckNumberConditions(unittest.TestCase):
    @patch('builtins.print')
    def test_all_conditions_pass(self, mock_print):
        conditions = [
            lambda n: (True, "Condition 1 passed"),
            lambda n: (True, "Condition 2 passed")
        ]
        result = check_number_conditions(5, conditions)
        self.assertTrue(result)

    @patch('builtins.print')
    def test_one_condition_fail(self, mock_print):
        conditions = [
            lambda n: (True, "Condition 1 passed"),
            lambda n: (False, "Condition 2 passed")
        ]
        result = check_number_conditions(5, conditions)
        self.assertFalse(result)

