"""Модуль сторонней зависимости (имитация отправки данных).

Реализует абстрактный интерфейс отправки результата и конкретную
реализацию, имитирующую передачу данных на email-сервер.
"""

from abc import ABC, abstractmethod


class NotifierInterface(ABC):
    """Абстрактный интерфейс сторонней зависимости."""

    @abstractmethod
    def send(self, message):
        """Отправляет строку-результат стороннему сервису."""


class EmailNotifier(NotifierInterface):
    """Имитация отправки результата на email-сервер."""

    def send(self, message):
        # Имитация передачи данных стороннему процессу.
        print(f"[EMAIL] {message}")
