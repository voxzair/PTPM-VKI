# Simple Calculator — автоматизированное UI-тестирование (Page Object Model)

Проект демонстрирует паттерн **Page Object Model** для автоматизированного
тестирования веб-приложения
[Simple Calculator](https://www.globalsqa.com/angularJs-protractor/SimpleCalculator/)
с помощью **Selenium WebDriver** и встроенного модуля **unittest**.

## Структура

    calculator_tests/
    ├── pages/
    │   ├── __init__.py
    │   └── calculator_page.py   # Page Object калькулятора (локаторы + действия)
    ├── tests/
    │   ├── __init__.py
    │   ├── base_test.py         # setUp/tearDown: запуск и закрытие браузера
    │   └── test_calculator.py   # тестовые сценарии (unittest)
    ├── requirements.txt
    └── README.md

## Как устроен код

- pages/calculator_page.py — класс CalculatorPage. Все локаторы объявлены
  как приватные кортежи (By.*, selector), а взаимодействие с элементами
  вынесено в читаемые методы: enter_first_number(), enter_second_number(),
  select_operation(), increment_first(), get_result_value() и т.д.
  Тесты НИКОГДА не вызывают driver.find_element напрямую.
- tests/base_test.py — базовый класс BaseCalculatorTest. В setUp()
  создаётся headless-Firefox и открывается страница, в tearDown() сессия
  закрывается — каждый тест независим.
- tests/test_calculator.py — три группы сценариев: арифметические операции,
  граничные значения (деление на ноль, отрицательные числа, дроби, большие
  числа) и кнопки инкремента/декремента.

## Запуск

    python -m venv venv && source venv/bin/activate
    pip install -r requirements.txt
    python -m unittest discover -s tests -v

Требуется установленный Firefox (или другой браузер и соответствующий драйвер;
Selenium Manager скачает драйвер автоматически).
