"""Тесты для HackerNewsParser (парсинг реального треда Hacker News).

Тесты работают офлайн: используют сохранённый слепок реального треда HN
(tests/fixtures/hackernews_thread.html), не завися от сети.
"""

import os
import unittest

from src.database import DatabaseRepository
from src.hackernews import HackerNewsParser

FIXTURE_PATH = os.path.join(
    os.path.dirname(__file__), "fixtures", "hackernews_thread.html"
)


def load_fixture():
    with open(FIXTURE_PATH, encoding="utf-8") as f:
        return f.read()


class HackerNewsParserTest(unittest.TestCase):

    def setUp(self):
        self.parser = HackerNewsParser()

    def test_parse_html_extracts_all_comments(self):
        parsed = self.parser.parse_html(load_fixture())
        self.assertEqual(len(parsed), 6)
        self.assertEqual([item["id"] for item in parsed][:2], [50984833, 50985320])

    def test_parse_html_extracts_author(self):
        parsed = self.parser.parse_html(load_fixture())
        self.assertEqual(parsed[0]["name"], "piazz")
        self.assertEqual(parsed[1]["name"], "drivebyhooting")

    def test_parse_html_preserves_inner_html(self):
        parsed = self.parser.parse_html(load_fixture())
        # текст комментариев сохраняет внутреннюю HTML-разметку
        self.assertTrue(any("<p>" in item["message"] for item in parsed))

    def test_parse_html_returns_empty_for_unknown_structure(self):
        html = "<html><body><p>Нет комментариев</p></body></html>"
        self.assertEqual(self.parser.parse_html(html), [])

    def test_save_to_db_stores_real_comments(self):
        repo = DatabaseRepository(":memory:")
        try:
            parsed = self.parser.parse_html(load_fixture())
            saved = self.parser.save_to_db(parsed, repo)
            self.assertEqual(saved, 6)
            self.assertEqual(repo.get_by_id(50984833)["name"], "piazz")
            self.assertEqual(repo.get_by_id(50985704)["name"], "NL807")
        finally:
            repo.close()


if __name__ == "__main__":
    unittest.main()
