"""Модуль контроллера бизнес-логики.

Объединяет валидацию, базу данных, пользовательский ввод и стороннюю
зависимость в единый сквозной сценарий регистрации.
"""


class Controller:
    """Класс-контроллер, реализующий бизнес-логику сценария."""

    def __init__(self, validator, database, user_input, notifier):
        self._validator = validator
        self._database = database
        self._user_input = user_input
        self._notifier = notifier

    def run(self):
        """Выполняет сквозной сценарий и возвращает (результат, сообщение)."""
        login, password, confirmation = self._user_input.get_input()

        existing = self._database.get(login, password, confirmation)
        if existing is None:
            result, message = self._validator.validate(
                login, password, confirmation
            )
            self._database.add(login, password, confirmation, result, message)
        else:
            result, message = existing

        status = "успешна" if result else "отклонена"
        self._notifier.send(f"Регистрация {status}. Сообщение: {message or '—'}")

        return result, message
