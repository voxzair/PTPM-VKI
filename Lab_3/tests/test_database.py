"""Юнит-тесты класса работы с базой данных (SQLite)."""

import unittest

from src.database import RegistrationDatabase


class TestRegistrationDatabase(unittest.TestCase):

    def setUp(self):
        self.db = RegistrationDatabase(":memory:")

    def tearDown(self):
        self.db.close()

    def test_add_and_get_returns_stored_record(self):
        self.db.add("student1", "Пароль1!", "Пароль1!", True, "")
        self.assertEqual(
            self.db.get("student1", "Пароль1!", "Пароль1!"),
            (True, ""),
        )

    def test_get_returns_none_for_missing_record(self):
        self.assertIsNone(
            self.db.get("nobody", "Пароль1!", "Пароль1!")
        )

    def test_delete_removes_record(self):
        self.db.add("student1", "Пароль1!", "Пароль1!", False, "Ошибка")
        self.db.delete("student1", "Пароль1!", "Пароль1!")
        self.assertIsNone(
            self.db.get("student1", "Пароль1!", "Пароль1!")
        )


if __name__ == "__main__":
    unittest.main()
