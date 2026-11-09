"""Интеграционные тесты контроллера.

Проверяют взаимодействие контроллера с валидатором и базой данных.
Пользовательский ввод и отправка на внешний сервер изолируются
тестовыми заглушками (unittest.mock.Mock).
"""

import unittest
from unittest.mock import Mock

from src.controller import Controller
from src.database import RegistrationDatabase
from src.validator import RegistrationValidator


def build_controller(db, login, password, confirmation):
    """Собирает контроллер с заглушками ввода и отправки результата."""
    user_input = Mock()
    user_input.get_input.return_value = (login, password, confirmation)
    notifier = Mock()
    controller = Controller(
        RegistrationValidator(), db, user_input, notifier
    )
    return controller, user_input, notifier


class TestControllerIntegration(unittest.TestCase):

    def setUp(self):
        self.db = RegistrationDatabase(":memory:")

    def tearDown(self):
        self.db.close()

    def test_valid_registration_is_computed_and_stored(self):
        controller, _, _ = build_controller(
            self.db, "student1", "Пароль1!", "Пароль1!"
        )
        result, message = controller.run()
        self.assertTrue(result)
        self.assertEqual(message, "")
        self.assertEqual(
            self.db.get("student1", "Пароль1!", "Пароль1!"),
            (True, ""),
        )

    def test_invalid_registration_returns_error_and_stores_it(self):
        controller, _, _ = build_controller(
            self.db, "student1", "Пароль1!", "Пароль2!"
        )
        result, message = controller.run()
        self.assertFalse(result)
        self.assertEqual(message, "Пароль и подтверждение не совпадают")
        self.assertEqual(
            self.db.get("student1", "Пароль1!", "Пароль2!"),
            (False, "Пароль и подтверждение не совпадают"),
        )

    def test_existing_record_is_returned_without_revalidation(self):
        self.db.add("student1", "Пароль1!", "Пароль1!", True, "")
        controller, _, _ = build_controller(
            self.db, "student1", "Пароль1!", "Пароль1!"
        )
        result, message = controller.run()
        self.assertTrue(result)
        self.assertEqual(message, "")

    def test_result_is_sent_to_notifier(self):
        controller, _, notifier = build_controller(
            self.db, "student1", "Пароль1!", "Пароль1!"
        )
        controller.run()
        notifier.send.assert_called_once()

    def test_cached_result_skips_validator(self):
        # Запись в БД уже существует — контроллер берёт результат из кэша,
        # не пересчитывая его валидатором.
        self.db.add("student1", "Пароль1!", "Пароль1!", False, "Из кэша")
        controller, _, _ = build_controller(
            self.db, "student1", "Пароль1!", "Пароль1!"
        )
        result, message = controller.run()
        self.assertFalse(result)
        self.assertEqual(message, "Из кэша")


if __name__ == "__main__":
    unittest.main()
