


class Controller:
    

    def __init__(self, validator, database, user_input, notifier):
        self._validator = validator
        self._database = database
        self._user_input = user_input
        self._notifier = notifier

    def run(self):
       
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
