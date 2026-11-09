"""Точка входа: демонстрация работы контроллера в консоли."""

from src.controller import Controller
from src.database import RegistrationDatabase
from src.notifier import EmailNotifier
from src.user_interface import ConsoleUserInput
from src.validator import RegistrationValidator


def main():
    db = RegistrationDatabase("registrations.db")
    controller = Controller(
        RegistrationValidator(),
        db,
        ConsoleUserInput(),
        EmailNotifier(),
    )
    result, message = controller.run()
    print("Результат:", result)
    print("Сообщение:", message)
    db.close()


if __name__ == "__main__":
    main()
