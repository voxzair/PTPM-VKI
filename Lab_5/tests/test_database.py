"""Тесты для DatabaseRepository (работа с базой данных SQLite)."""

import sqlite3
import unittest

from src.database import (
    MAX_MESSAGE_LENGTH,
    MAX_NAME_LENGTH,
    DatabaseRepository,
)


class DatabaseRepositoryTest(unittest.TestCase):

    def setUp(self):
        self.repo = DatabaseRepository(":memory:")

    def tearDown(self):
        self.repo.close()

    # --- add ---

    def test_add_success_returns_true(self):
        self.assertTrue(self.repo.add(1, "alice", "Hello"))

    def test_add_duplicate_id_raises_integrity_error(self):
        self.repo.add(1, "alice", "Hello")
        with self.assertRaises(sqlite3.IntegrityError):
            self.repo.add(1, "bob", "Another message")

    def test_add_rejects_non_integer_id(self):
        with self.assertRaises(TypeError):
            self.repo.add("1", "alice", "Hello")

    def test_add_rejects_bool_id(self):
        with self.assertRaises(TypeError):
            self.repo.add(True, "alice", "Hello")

    def test_add_rejects_non_string_name(self):
        with self.assertRaises(TypeError):
            self.repo.add(1, 123, "Hello")

    def test_add_rejects_non_string_message(self):
        with self.assertRaises(TypeError):
            self.repo.add(1, "alice", None)

    def test_add_rejects_name_too_long(self):
        with self.assertRaises(ValueError):
            self.repo.add(1, "a" * (MAX_NAME_LENGTH + 1), "Hello")

    def test_add_rejects_message_too_long(self):
        with self.assertRaises(ValueError):
            self.repo.add(1, "alice", "m" * (MAX_MESSAGE_LENGTH + 1))

    def test_add_allows_max_lengths(self):
        self.assertTrue(
            self.repo.add(1, "a" * MAX_NAME_LENGTH, "m" * MAX_MESSAGE_LENGTH)
        )

    # --- get_by_id ---

    def test_get_by_id_returns_record(self):
        self.repo.add(42, "alice", "Hello world")
        self.assertEqual(
            self.repo.get_by_id(42),
            {"id": 42, "name": "alice", "message": "Hello world"},
        )

    def test_get_by_id_returns_none_for_missing(self):
        self.assertIsNone(self.repo.get_by_id(999))

    # --- get_by_name ---

    def test_get_by_name_returns_all_matching(self):
        self.repo.add(1, "alice", "First")
        self.repo.add(2, "bob", "Second")
        self.repo.add(3, "alice", "Third")
        result = self.repo.get_by_name("alice")
        self.assertEqual(len(result), 2)
        self.assertEqual([item["id"] for item in result], [1, 3])

    def test_get_by_name_returns_empty_for_unknown(self):
        self.assertEqual(self.repo.get_by_name("nobody"), [])

    # --- update ---

    def test_update_changes_existing_message(self):
        self.repo.add(1, "alice", "Old message")
        self.assertTrue(self.repo.update(1, "New message"))
        self.assertEqual(self.repo.get_by_id(1)["message"], "New message")

    def test_update_nonexistent_id_returns_false(self):
        self.assertFalse(self.repo.update(999, "New message"))

    def test_update_rejects_message_too_long(self):
        self.repo.add(1, "alice", "Old")
        with self.assertRaises(ValueError):
            self.repo.update(1, "m" * (MAX_MESSAGE_LENGTH + 1))

    # --- delete ---

    def test_delete_removes_existing_record(self):
        self.repo.add(1, "alice", "Hello")
        self.assertTrue(self.repo.delete(1))
        self.assertIsNone(self.repo.get_by_id(1))

    def test_delete_nonexistent_id_returns_false(self):
        self.assertFalse(self.repo.delete(999))


if __name__ == "__main__":
    unittest.main()
