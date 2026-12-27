"""UI-тесты для Simple Calculator на базе unittest + Selenium WebDriver."""

from tests.base_test import BaseCalculatorTest


class CalculatorArithmeticTest(BaseCalculatorTest):
    """Проверка основных арифметических операций."""

    def test_addition(self):
        self.page.enter_first_number(5)
        self.page.enter_second_number(3)
        self.page.select_operation("+")
        self.assertEqual(self.page.get_result_value(), "8")

    def test_subtraction(self):
        self.page.enter_first_number(10)
        self.page.enter_second_number(4)
        self.page.select_operation("-")
        self.assertEqual(self.page.get_result_value(), "6")

    def test_multiplication(self):
        self.page.enter_first_number(6)
        self.page.enter_second_number(7)
        self.page.select_operation("*")
        self.assertEqual(self.page.get_result_value(), "42")

    def test_division(self):
        self.page.enter_first_number(15)
        self.page.enter_second_number(3)
        self.page.select_operation("/")
        self.assertEqual(self.page.get_result_value(), "5")


class CalculatorBoundaryTest(BaseCalculatorTest):
    """Проверка граничных значений и особых случаев."""

    def test_division_by_zero(self):
        # 5 / 0 в JavaScript даёт Infinity, но AngularJS 1.0.7 при
        # интерполяции сериализует значение через JSON, где Infinity
        # превращается в null. Поэтому приложение отображает 'null'.
        self.page.enter_first_number(5)
        self.page.enter_second_number(0)
        self.page.select_operation("/")
        self.assertEqual(self.page.get_result_value(), "null")

    def test_negative_number(self):
        self.page.enter_first_number(-2)
        self.page.enter_second_number(3)
        self.page.select_operation("+")
        self.assertEqual(self.page.get_result_value(), "1")

    def test_negative_result(self):
        self.page.enter_first_number(2)
        self.page.enter_second_number(5)
        self.page.select_operation("-")
        self.assertEqual(self.page.get_result_value(), "-3")

    def test_decimal_operands(self):
        self.page.enter_first_number(2.5)
        self.page.enter_second_number(1.5)
        self.page.select_operation("+")
        self.assertEqual(self.page.get_result_value(), "4")

    def test_large_numbers(self):
        self.page.enter_first_number(999999)
        self.page.enter_second_number(1)
        self.page.select_operation("+")
        self.assertEqual(self.page.get_result_value(), "1000000")


class CalculatorControlsTest(BaseCalculatorTest):
    """Проверка кнопок инкремента/декремента операндов."""

    def test_increment_first(self):
        self.page.increment_first()
        self.page.increment_first()
        self.assertEqual(self.page.get_result_value(), "2")

    def test_decrement_second(self):
        self.page.decrement_second()
        self.assertEqual(self.page.get_result_value(), "-1")

    def test_default_state(self):
        self.assertEqual(self.page.get_result_value(), "0")

    def test_power_operation_is_not_available(self):
        """В Simple Calculator нет операции возведения в степень (**)."""
        self.assertNotIn("**", self.page.get_available_operations())


if __name__ == "__main__":
    import unittest
    unittest.main()
