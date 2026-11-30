"""Юнит-тесты для класса Converter (срез знаний по юнит-тестам)."""

import unittest

from src.converter import Converter


class ConverterTest(unittest.TestCase):
    """Покрывает все диапазоны, границы и генерацию исключения."""

    # --- Диапазон [100.7; +inf) -> 1000 ---

    def test_x_above_upper_boundary_returns_1000(self):
        self.assertEqual(Converter.do(500.0), 1000)

    def test_x_equals_upper_boundary_returns_1000(self):
        self.assertEqual(Converter.do(100.7), 1000)

    def test_x_just_above_upper_boundary_returns_1000(self):
        self.assertEqual(Converter.do(100.8), 1000)

    # --- Диапазон (0; 100.7) -> int(x) ---

    def test_x_just_below_upper_boundary_returns_int_part(self):
        self.assertEqual(Converter.do(100.6), 100)

    def test_positive_fractional_number_returns_int_part(self):
        self.assertEqual(Converter.do(65.7), 65)

    def test_small_positive_number_returns_zero(self):
        self.assertEqual(Converter.do(0.5), 0)

    def test_smallest_positive_one_decimal_returns_zero(self):
        self.assertEqual(Converter.do(0.1), 0)

    # --- x == 0 -> ValueError ---

    def test_zero_raises_value_error(self):
        with self.assertRaises(ValueError):
            Converter.do(0.0)

    # --- Диапазон [-30.4; 0) -> int(x) - 5 ---

    def test_negative_just_below_zero_returns_minus_five(self):
        self.assertEqual(Converter.do(-0.1), -5)

    def test_negative_fractional_number_returns_int_minus_five(self):
        self.assertEqual(Converter.do(-1.2), -6)

    def test_negative_lower_boundary_returns_int_minus_five(self):
        self.assertEqual(Converter.do(-30.4), -35)

    def test_negative_just_above_lower_boundary_returns_int_minus_five(self):
        self.assertEqual(Converter.do(-30.3), -35)

    # --- Диапазон (-inf; -30.5] -> -2000 ---

    def test_negative_below_lower_boundary_returns_minus_2000(self):
        self.assertEqual(Converter.do(-30.5), -2000)

    def test_large_negative_number_returns_minus_2000(self):
        self.assertEqual(Converter.do(-94.5), -2000)

    def test_very_large_negative_number_returns_minus_2000(self):
        self.assertEqual(Converter.do(-1000.0), -2000)


if __name__ == "__main__":
    unittest.main()
