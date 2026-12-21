"""Модуль парсера реального форума Hacker News (news.ycombinator.com).

Реализует извлечение комментариев из тредов HN, переиспользуя общую
инфраструктуру ForumParser (загрузка по сети с заголовками, сохранение в БД).
"""

from bs4 import BeautifulSoup

from src.parser import ForumParser


class HackerNewsParser(ForumParser):
    """Парсит комментарии тредов Hacker News.

    Комментарий HN представляет собой строку HTML-таблицы:

        <tr class="athing comtr" id="<comment_id>">
            ...
            <span class="comhead"><a href="user?id=...">author</a> ...</span>
            ...
            <div class="commtext c00">текст комментария (с HTML-разметкой)</div>
    """

    def parse_html(self, html):
        """Разбирает HTML треда HN и возвращает список словарей комментариев."""
        soup = BeautifulSoup(html, "lxml")
        comments = []
        for row in soup.select("tr.athing.comtr"):
            comment_id = self._extract_id(row)
            if comment_id is None:
                continue
            comments.append(
                {
                    "id": comment_id,
                    "name": self._extract_name(row),
                    "message": self._extract_message(row),
                }
            )
        return comments

    @staticmethod
    def _extract_id(row):
        raw = row.get("id")
        if raw is None:
            return None
        try:
            return int(raw)
        except (TypeError, ValueError):
            return None

    @staticmethod
    def _extract_name(row):
        # Актуальная разметка HN: первая ссылка в span.comhead вида user?id=...
        author = row.select_one('span.comhead a[href^="user?id="]')
        if author is None:
            # Запасной вариант для старых слепков разметки.
            author = row.select_one("a.hnuser")
        if author is None:
            return ""
        return author.get_text(strip=True)

    @staticmethod
    def _extract_message(row):
        text = row.select_one(".commtext")
        if text is None:
            return ""
        return text.decode_contents()
