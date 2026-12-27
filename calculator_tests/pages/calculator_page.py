"""Page Object для приложения Simple Calculator (AngularJS).

Инкапсулирует всю логику взаимодействия с интерфейсом калькулятора:
локаторы элементов и методы работы с ними. Тесты никогда не обращаются
к драйверу напрямую — только через методы этого класса.
"""

from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CalculatorPage:
    """Page Object страницы калькулятора."""

    URL = "https://www.globalsqa.com/angularJs-protractor/SimpleCalculator/"

    # --- Локаторы (приватные) ---
    _INPUT_FIRST = (By.CSS_SELECTOR, 'input[ng-model="a"]')
    _INPUT_SECOND = (By.CSS_SELECTOR, 'input[ng-model="b"]')
    _SELECT_OPERATION = (By.CSS_SELECTOR, 'select[ng-model="operation"]')
    _RESULT = (By.CSS_SELECTOR, "b.result")

    _BTN_INC_A = (By.CSS_SELECTOR, 'button[ng-click="inca()"]')
    _BTN_DEC_A = (By.CSS_SELECTOR, 'button[ng-click="deca()"]')
    _BTN_INC_B = (By.CSS_SELECTOR, 'button[ng-click="incb()"]')
    _BTN_DEC_B = (By.CSS_SELECTOR, 'button[ng-click="decb()"]')

    def __init__(self, driver: WebDriver, timeout: int = 10) -> None:
        self._driver = driver
        self._wait = WebDriverWait(driver, timeout)

    # --- Навигация ---

    def open(self) -> None:
        """Открывает страницу калькулятора."""
        self._driver.get(self.URL)

    # --- Внутренние помощники ---

    def _visible(self, locator):
        """Ожидает появления элемента и возвращает его."""
        return self._wait.until(EC.visibility_of_element_located(locator))

    # --- Ввод данных ---

    def enter_first_number(self, value) -> None:
        """Вводит значение первого операнда."""
        field = self._visible(self._INPUT_FIRST)
        field.clear()
        field.send_keys(str(value))

    def enter_second_number(self, value) -> None:
        """Вводит значение второго операнда."""
        field = self._visible(self._INPUT_SECOND)
        field.clear()
        field.send_keys(str(value))

    def select_operation(self, operation: str) -> None:
        """Выбирает арифметическую операцию в выпадающем списке."""
        select = Select(self._visible(self._SELECT_OPERATION))
        select.select_by_value(operation)

    # --- Кнопки инкремента/декремента ---

    def increment_first(self) -> None:
        self._visible(self._BTN_INC_A).click()

    def decrement_first(self) -> None:
        self._visible(self._BTN_DEC_A).click()

    def increment_second(self) -> None:
        self._visible(self._BTN_INC_B).click()

    def decrement_second(self) -> None:
        self._visible(self._BTN_DEC_B).click()

    # --- Чтение результата ---

    def get_result_text(self) -> str:
        """Возвращает полный текст результата, например '5 + 3 = 8'.

        Ждёт, пока AngularJS скомпилирует шаблон: пока в элементе остаётся
        необработанная разметка вида {{...}}, значение ещё не готово.
        """
        def _rendered(driver):
            el = driver.find_element(*self._RESULT)
            text = el.text
            return bool(text) and "{{" not in text

        self._wait.until(_rendered)
        return self._driver.find_element(*self._RESULT).text

    def get_result_value(self) -> str:
        """Возвращает вычисленное значение (часть после '='), например '8'."""
        text = self.get_result_text()
        return text.rsplit("=", 1)[-1].strip()

    def get_available_operations(self) -> list[str]:
        """Возвращает список текстов операций в выпадающем списке."""
        select = Select(self._visible(self._SELECT_OPERATION))
        return [option.text for option in select.options]
