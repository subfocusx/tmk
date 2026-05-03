"""
Тесты для модуля calculator.
"""

import unittest
from calculator import add, subtract, multiply, divide


class TestCalculator(unittest.TestCase):
    """Тесты для функций калькулятора."""

    def test_add_positive_numbers(self):
        """Тест сложения положительных чисел."""
        self.assertEqual(add(2, 3), 5)
        self.assertEqual(add(10, 20), 30)

    def test_add_negative_numbers(self):
        """Тест сложения отрицательных чисел."""
        self.assertEqual(add(-2, -3), -5)
        self.assertEqual(add(-10, -20), -30)

    def test_add_mixed_numbers(self):
        """Тест сложения чисел с разными знаками."""
        self.assertEqual(add(-2, 3), 1)
        self.assertEqual(add(2, -3), -1)

    def test_subtract_positive_numbers(self):
        """Тест вычитания положительных чисел."""
        self.assertEqual(subtract(5, 3), 2)
        self.assertEqual(subtract(10, 5), 5)

    def test_subtract_negative_result(self):
        """Тест вычитания с отрицательным результатом."""
        self.assertEqual(subtract(3, 5), -2)

    def test_multiply_positive_numbers(self):
        """Тест умножения положительных чисел."""
        self.assertEqual(multiply(4, 3), 12)
        self.assertEqual(multiply(10, 5), 50)

    def test_multiply_by_zero(self):
        """Тест умножения на ноль."""
        self.assertEqual(multiply(5, 0), 0)
        self.assertEqual(multiply(0, 5), 0)

    def test_divide_positive_numbers(self):
        """Тест деления положительных чисел."""
        self.assertEqual(divide(10, 2), 5)
        self.assertEqual(divide(20, 4), 5)

    def test_divide_by_zero(self):
        """Тест деления на ноль."""
        with self.assertRaises(ValueError):
            divide(10, 0)

    def test_divide_negative_numbers(self):
        """Тест деления отрицательных чисел."""
        self.assertEqual(divide(-10, -2), 5)
        self.assertEqual(divide(-10, 2), -5)


if __name__ == "__main__":
    unittest.main()
