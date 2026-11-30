"""Модуль веб-парсера для извлечения комментариев со страниц форума."""

import requests
from bs4 import BeautifulSoup

DEFAULT_HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0.0.0 Safari/537.36"
    )
}


class ForumParser:
    """Парсит комментарии (id, автор, текст) со страниц форума."""

    def __init__(self, headers=None):
        self._headers = headers or DEFAULT_HEADERS

    def parse_page(self, url):
        """Скачивает страницу и возвращает список распарсенных комментариев."""
        html = self._fetch_html(url)
        return self.parse_html(html)

    def _fetch_html(self, url):
        """Скачивает HTML-код страницы с заголовками (включая User-Agent)."""
        response = requests.get(url, headers=self._headers, timeout=10)
        response.raise_for_status()
        return response.text

    def parse_html(self, html):
        """Разбирает HTML и возвращает список словарей комментариев."""
        soup = BeautifulSoup(html, "lxml")
        comments = []
        for element in soup.select(".comment"):
            comment_id = self._extract_id(element)
            if comment_id is None:
                continue
            comments.append(
                {
                    "id": comment_id,
                    "name": self._extract_name(element),
                    "message": self._extract_message(element),
                }
            )
        return comments

    @staticmethod
    def _extract_id(element):
        raw = element.get("data-id")
        if raw is None:
            return None
        try:
            return int(raw)
        except (TypeError, ValueError):
            return None

    @staticmethod
    def _extract_name(element):
        author = element.select_one(".comment-author")
        if author is None:
            return ""
        return author.get_text(strip=True)

    @staticmethod
    def _extract_message(element):
        body = element.select_one(".comment-text")
        if body is None:
            return ""
        return body.decode_contents()

    def save_to_db(self, parsed_data, repository):
        """Сохраняет распарсенные комментарии в БД через репозиторий."""
        saved = 0
        for item in parsed_data:
            repository.add(item["id"], item["name"], item["message"])
            saved += 1
        return saved
