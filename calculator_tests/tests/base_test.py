"""Базовый класс UI-тестов: инициализация и завершение работы браузера."""

import unittest

from selenium import webdriver
from selenium.webdriver.firefox.options import Options

from pages.calculator_page import CalculatorPage


class BaseCalculatorTest(unittest.TestCase):
    """Общая инфраструктура для тестов калькулятора.

    Каждый тест независим: в setUp() поднимается новый экземпляр браузера,
    в tearDown() сессия закрывается.
    """

    def setUp(self) -> None:
        options = Options()
        options.add_argument("--headless")
        self.driver = webdriver.Firefox(options=options)
        self.driver.implicitly_wait(5)
        self.page = CalculatorPage(self.driver)
        self.page.open()

    def tearDown(self) -> None:
        self.driver.quit()
