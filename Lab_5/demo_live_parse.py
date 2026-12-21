"""Живой пример: парсинг реального треда Hacker News и сохранение в БД.

Запуск (требуется доступ к сети):

    python demo_live_parse.py

Скрипт скачивает реальную страницу треда HN, извлекает комментарии
(id, автор, текст) и сохраняет их в SQLite-базу через DatabaseRepository.
"""

from src.database import DatabaseRepository
from src.hackernews import HackerNewsParser

THREAD_URL = "https://news.ycombinator.com/item?id=50983207"


def main():
    parser = HackerNewsParser()
    print(f"Скачиваем тред: {THREAD_URL}")
    comments = parser.parse_page(THREAD_URL)
    print(f"Найдено комментариев: {len(comments)}")

    repo = DatabaseRepository("comments_live.db")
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
