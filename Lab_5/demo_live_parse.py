"""Живой пример: парсинг реального треда Hacker News и сохранение в БД.

Запуск (требуется доступ к сети):

    python demo_live_parse.py

Скрипт скачивает реальную страницу треда HN, извлекает комментарии
(id, автор, текст) и сохраняет их в SQLite-базу через DatabaseRepository.
База создаётся заново при каждом запуске, поэтому повторный запуск
не падает на дублирующихся id.
"""

import os

from src.database import DatabaseRepository
from src.hackernews import HackerNewsParser

THREAD_URL = "https://news.ycombinator.com/item?id=50983207"
DB_PATH = "comments_live.db"


def main():
    # Свежая база на каждый запуск — иначе повторный запуск упадёт на
    # уникальном id из-за уже сохранённых ранее записей.
    if os.path.exists(DB_PATH):
        os.remove(DB_PATH)

    parser = HackerNewsParser()
    print(f"Скачиваем тред: {THREAD_URL}")
    comments = parser.parse_page(THREAD_URL)
    print(f"Найдено комментариев: {len(comments)}")

    repo = DatabaseRepository(DB_PATH)
    try:
        saved = parser.save_to_db(comments, repo)
        print(f"Сохранено записей в БД: {saved}")
        print()
        print("Первые 5 комментариев:")
        for item in comments[:5]:
            message = item["message"].strip()
            if len(message) > 80:
                message = message[:80] + "..."
            print(f"  [{item['id']}] {item['name']}: {message}")
    finally:
        repo.close()


if __name__ == "__main__":
    main()
