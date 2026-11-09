"""Модуль валидации данных регистрации (класс вычислений из ЛР1).

Содержит класс RegistrationValidator с единственным методом validate(),
который проверяет логин, пароль и подтверждение пароля.
"""

import re

BLACKLIST = {
    "admin",
    "administrator",
    "root",
    "user",
    "test",
}


def _check_login(login):
    """Проверяет логин. Возвращает текст ошибки или None."""
    if not isinstance(login, str):
        return "Логин должен быть строкой"

    login = login.strip()

    if not login:
        return "Логин не может быть пустым"

    if login.lower() in BLACKLIST:
        return "Логин находится в черном списке"

    if login.startswith("+"):
        if not re.fullmatch(r"\+\d-\d{3}-\d{3}-\d{4}", login):
            return "Неверный формат телефона"
        return None

    if "@" in login:
        email_name = login.split("@", 1)[0].lower()
        if email_name in BLACKLIST:
            return "Логин находится в черном списке"
        if not re.fullmatch(
            r"[A-Za-z0-9._%+-]+@"
            r"(?:[A-Za-z0-9](?:[A-Za-z0-9-]*[A-Za-z0-9])?\.)+"
            r"[A-Za-z0-9](?:[A-Za-z0-9-]*[A-Za-z0-9])?",
            login,
        ):
            return "Неверный формат email"
        return None

    if not re.fullmatch(r"[A-Za-z0-9_]{5,}", login):
        return (
            "Логин должен содержать минимум 5 символов "
            "и только латинские буквы, цифры и _"
        )

    return None


def _check_password(password):
    """Проверяет пароль. Возвращает текст ошибки или None."""
    if not isinstance(password, str):
        return "Пароль должен быть строкой"

    if len(password) < 7:
        return "Пароль должен содержать минимум 7 символов"

    allowed_pattern = (
        r"[А-Яа-яЁё0-9!@#$%^&*()_\-+=\[\]{};:,.<>/?\\|\x60~]+"
    )

    if not re.fullmatch(allowed_pattern, password):
        return (
            "Пароль может содержать только кириллицу, "
            "цифры и специальные символы"
        )

    if not re.search(r"[А-ЯЁ]", password):
        return "В пароле должна быть заглавная буква"

    if not re.search(r"[а-яё]", password):
        return "В пароле должна быть строчная буква"

    if not re.search(r"\d", password):
        return "В пароле должна быть цифра"

    if not re.search(
        r"[!@#$%^&*()_\-+=\[\]{};:,.<>/?\\|\x60~]",
        password,
    ):
        return "В пароле должен быть специальный символ"

    return None


class RegistrationValidator:
    """Класс валидации регистрации: один метод validate()."""

    def validate(self, login, password, confirmation):
        """Проверяет данные регистрации.

        Возвращает кортеж (результат: bool, сообщение: str).
        """
        if isinstance(login, str):
            login = login.strip()

        error = _check_login(login)
        if error:
            return False, error

        error = _check_password(password)
        if error:
            return False, error

        if not isinstance(confirmation, str):
            return False, "Подтверждение пароля должно быть строкой"

        if password != confirmation:
            return False, "Пароль и подтверждение не совпадают"

        return True, ""
