"""Модуль работы с базой данных SQLite (репозиторий комментариев).

Хранит комментарии форума: id, имя автора и текст сообщения.
"""

import sqlite3

MAX_NAME_LENGTH = 256
MAX_MESSAGE_LENGTH = 8096


class DatabaseRepository:
    """Репозиторий для добавления, получения, обновления и удаления комментариев."""

    def __init__(self, db_path="comments.db"):
        self._connection = sqlite3.connect(db_path)
        self._connection.row_factory = sqlite3.Row
        self._create_table()

    def _create_table(self):
        cursor = self._connection.cursor()
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS comments (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                message TEXT NOT NULL
            )
            """
        )
        self._connection.commit()

    def get_by_id(self, comment_id):
        """Возвращает запись по id в виде словаря или None, если записи нет."""
        cursor = self._connection.cursor()
        cursor.execute(
            "SELECT id, name, message FROM comments WHERE id = ?",
            (comment_id,),
        )
        row = cursor.fetchone()
        if row is None:
            return None
        return {"id": row["id"], "name": row["name"], "message": row["message"]}

    def get_by_name(self, username):
        """Возвращает список записей пользователя с заданным именем."""
        cursor = self._connection.cursor()
        cursor.execute(
            "SELECT id, name, message FROM comments WHERE name = ?",
            (username,),
        )
        return [
            {"id": row["id"], "name": row["name"], "message": row["message"]}
            for row in cursor.fetchall()
        ]

    def add(self, comment_id, username, message):
        """Добавляет запись, валидируя типы и длины. Возвращает True при успехе."""
        self._validate_add(comment_id, username, message)
        cursor = self._connection.cursor()
        cursor.execute(
            "INSERT INTO comments (id, name, message) VALUES (?, ?, ?)",
            (comment_id, username, message),
        )
        self._connection.commit()
        return True

    def update(self, comment_id, new_message):
        """Обновляет текст сообщения по id. Возвращает True, если запись найдена."""
        self._validate_message(new_message)
        cursor = self._connection.cursor()
        cursor.execute(
            "UPDATE comments SET message = ? WHERE id = ?",
            (new_message, comment_id),
        )
        self._connection.commit()
        return cursor.rowcount > 0

    def delete(self, comment_id):
        """Удаляет запись по id. Возвращает True, если запись была удалена."""
        cursor = self._connection.cursor()
        cursor.execute("DELETE FROM comments WHERE id = ?", (comment_id,))
        self._connection.commit()
        return cursor.rowcount > 0

    def close(self):
        """Закрывает соединение с базой данных."""
        self._connection.close()

    # --- Валидация ---

    def _validate_add(self, comment_id, username, message):
        if isinstance(comment_id, bool) or not isinstance(comment_id, int):
            raise TypeError("comment_id должен быть целым числом")
        if not isinstance(username, str):
            raise TypeError("username должен быть строкой")
        if not isinstance(message, str):
            raise TypeError("message должен быть строкой")
        if len(username) > MAX_NAME_LENGTH:
            raise ValueError("name длиннее " + str(MAX_NAME_LENGTH) + " символов")
        if len(message) > MAX_MESSAGE_LENGTH:
            raise ValueError("message длиннее " + str(MAX_MESSAGE_LENGTH) + " символов")

    def _validate_message(self, message):
        if not isinstance(message, str):
            raise TypeError("message должен быть строкой")
        if len(message) > MAX_MESSAGE_LENGTH:
            raise ValueError("message длиннее " + str(MAX_MESSAGE_LENGTH) + " символов")
