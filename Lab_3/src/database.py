"""Модуль работы с базой данных SQLite.

Хранит результаты регистрации: логин, пароль, подтверждение пароля,
результат авторизации и сообщение об ошибке. Запись идентифицируется
по тройке (логин, пароль, подтверждение пароля).
"""

import sqlite3


class RegistrationDatabase:
    """Класс для добавления, получения и удаления записей в БД."""

    def __init__(self, db_path="registrations.db"):
        self._connection = sqlite3.connect(db_path)
        self._create_table()

    def _create_table(self):
        cursor = self._connection.cursor()
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS registrations (
                login TEXT NOT NULL,
                password TEXT NOT NULL,
                confirmation TEXT NOT NULL,
                result INTEGER NOT NULL,
                message TEXT NOT NULL,
                PRIMARY KEY (login, password, confirmation)
            )
            """
        )
        self._connection.commit()

    def add(self, login, password, confirmation, result, message):
        """Добавляет (или обновляет) запись о регистрации."""
        cursor = self._connection.cursor()
        cursor.execute(
            "INSERT OR REPLACE INTO registrations "
            "(login, password, confirmation, result, message) "
            "VALUES (?, ?, ?, ?, ?)",
            (login, password, confirmation, int(result), message),
        )
        self._connection.commit()

    def get(self, login, password, confirmation):
        """Возвращает (результат, сообщение) или None, если записи нет."""
        cursor = self._connection.cursor()
        cursor.execute(
            "SELECT result, message FROM registrations "
            "WHERE login = ? AND password = ? AND confirmation = ?",
            (login, password, confirmation),
        )
        row = cursor.fetchone()
        if row is None:
            return None
        return bool(row[0]), row[1]

    def delete(self, login, password, confirmation):
        """Удаляет запись о регистрации."""
        cursor = self._connection.cursor()
        cursor.execute(
            "DELETE FROM registrations "
            "WHERE login = ? AND password = ? AND confirmation = ?",
            (login, password, confirmation),
        )
        self._connection.commit()

    def close(self):
        """Закрывает соединение с базой данных."""
        self._connection.close()
