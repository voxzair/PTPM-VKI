"""Модуль взаимодействия с пользователем.

Реализует абстрактный интерфейс получения данных (через abc)
и конкретную консольную реализацию.
"""

from abc import ABC, abstractmethod
import getpass


class UserInputInterface(ABC):
    """Абстрактный интерфейс взаимодействия с пользователем."""

    @abstractmethod
    def get_input(self):
        """Возвращает кортеж (логин, пароль, подтверждение)."""


class ConsoleUserInput(UserInputInterface):
    """Получение данных через консоль (input / getpass)."""

    def get_input(self):
        login = input("Введите логин: ")
        password = getpass.getpass("Введите пароль: ")
        confirmation = getpass.getpass("Подтвердите пароль: ")
        return login, password, confirmation
