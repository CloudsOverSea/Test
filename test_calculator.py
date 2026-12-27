"""Unit tests for calculator.py; run with python -m unittest -v."""

import unittest

from calculator import calculate


class CalculatorTests(unittest.TestCase):
    def test_addition(self):
        self.assertEqual(calculate(2, "+", 3), 5)

    def test_subtraction(self):
        self.assertEqual(calculate(2, "-", 3), -1)

    def test_multiplication(self):
        self.assertEqual(calculate(2, "*", 3), 6)

    def test_division(self):
        self.assertEqual(calculate(8, "/", 2), 4)

    def test_fractional_values(self):
        self.assertAlmostEqual(calculate(0.1, "+", 0.2), 0.3)

    def test_division_by_zero(self):
        with self.assertRaisesRegex(ValueError, "Division by zero"):
            calculate(1, "/", 0)

    def test_unsupported_operator(self):
        with self.assertRaisesRegex(ValueError, "Unsupported operator"):
            calculate(1, "%", 2)


if __name__ == "__main__":
    unittest.main()
