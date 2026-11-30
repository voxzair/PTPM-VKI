"""Тесты для ForumParser (парсинг HTML и сохранение в БД)."""

import os
import unittest
from unittest.mock import patch

from src.database import DatabaseRepository
from src.parser import ForumParser

FIXTURE_PATH = os.path.join(
    os.path.dirname(__file__), "fixtures", "forum_page.html"
)


def load_fixture():
    with open(FIXTURE_PATH, encoding="utf-8") as f:
        return f.read()


class ForumParserTest(unittest.TestCase):

    def setUp(self):
        self.parser = ForumParser()

    def test_parse_html_extracts_all_comments(self):
        parsed = self.parser.parse_html(load_fixture())
        self.assertEqual(len(parsed), 3)
        self.assertEqual([item["id"] for item in parsed], [1, 2, 3])

    def test_parse_html_extracts_author_and_text(self):
        parsed = self.parser.parse_html(load_fixture())
        first = parsed[0]
        self.assertEqual(first["name"], "alice")
        self.assertIn("первый", first["message"])

    def test_parse_html_preserves_inner_html(self):
        parsed = self.parser.parse_html(load_fixture())
        self.assertIn("<b>первый</b>", parsed[0]["message"])

    def test_parse_html_returns_empty_for_unknown_structure(self):
        html = "<html><body><p>Нет комментариев</p></body></html>"
        self.assertEqual(self.parser.parse_html(html), [])

    def test_save_to_db_stores_parsed_data(self):
        repo = DatabaseRepository(":memory:")
        try:
            parsed = self.parser.parse_html(load_fixture())
            saved = self.parser.save_to_db(parsed, repo)
            self.assertEqual(saved, 3)
            self.assertEqual(repo.get_by_id(1)["name"], "alice")
            self.assertEqual(repo.get_by_id(2)["name"], "bob")
            self.assertEqual(len(repo.get_by_name("alice")), 2)
        finally:
            repo.close()

    def test_parse_page_sends_user_agent_header(self):
        with patch("src.parser.requests.get") as mock_get:
            mock_get.return_value.status_code = 200
            mock_get.return_value.text = load_fixture()
            mock_get.return_value.raise_for_status = lambda: None

            parsed = self.parser.parse_page("http://example.com/thread")

            self.assertEqual(len(parsed), 3)
            args, kwargs = mock_get.call_args
            self.assertEqual(args[0], "http://example.com/thread")
            self.assertIn("User-Agent", kwargs["headers"])


if __name__ == "__main__":
    unittest.main()
