import unittest

from src.registration import (
    check_login,
    check_password,
    validate_registration,
)


class TestLoginValidation(unittest.TestCase):

    def test_rejects_non_string_login(self):
        self.assertEqual(check_login(None), "Логин должен быть строкой")

    def test_rejects_empty_login(self):
        self.assertEqual(check_login("   "), "Логин не может быть пустым")

    def test_rejects_blacklisted_login_without_case_sensitivity(self):
        self.assertEqual(
            check_login("ADMIN"),
            "Логин находится в черном списке",
        )

    def test_accepts_valid_username(self):
        self.assertIsNone(check_login("student_1"))

    def test_rejects_username_shorter_than_five_characters(self):
        self.assertEqual(
            check_login("abc"),
            "Логин должен содержать минимум 5 символов "
            "и только латинские буквы, цифры и _",
        )

    def test_rejects_username_with_unsupported_characters(self):
        self.assertEqual(
            check_login("user-name"),
            "Логин должен содержать минимум 5 символов "
            "и только латинские буквы, цифры и _",
        )

    def test_accepts_phone_in_required_format(self):
        self.assertIsNone(check_login("+1-234-567-8901"))

    def test_rejects_phone_in_wrong_format(self):
        self.assertEqual(
            check_login("+12-234-567-8901"),
            "Неверный формат телефона",
        )

    def test_accepts_valid_email(self):
        self.assertIsNone(check_login("student@example.com"))

    def test_rejects_blacklisted_email_name(self):
        self.assertEqual(
            check_login("admin@example.com"),
            "Логин находится в черном списке",
        )

    def test_rejects_email_without_domain_suffix(self):
        self.assertEqual(check_login("student@example"), "Неверный формат email")

    def test_rejects_domain_label_starting_with_hyphen(self):
        self.assertEqual(
            check_login("student@-example.com"),
            "Неверный формат email",
        )


class TestPasswordValidation(unittest.TestCase):

    def test_rejects_non_string_password(self):
        self.assertEqual(check_password(None), "Пароль должен быть строкой")

    def test_rejects_password_shorter_than_seven_characters(self):
        self.assertEqual(
            check_password("Аб1!"),
            "Пароль должен содержать минимум 7 символов",
        )

    def test_rejects_password_with_latin_letters(self):
        self.assertEqual(
            check_password("Abc123!"),
            "Пароль может содержать только кириллицу, "
            "цифры и специальные символы",
        )

    def test_rejects_password_without_uppercase_cyrillic(self):
        self.assertEqual(
            check_password("абв123!"),
            "В пароле должна быть заглавная буква",
        )

    def test_rejects_password_without_lowercase_cyrillic(self):
        self.assertEqual(
            check_password("АБВ123!"),
            "В пароле должна быть строчная буква",
        )

    def test_rejects_password_without_digit(self):
        self.assertEqual(
            check_password("Абвгде!"),
            "В пароле должна быть цифра",
        )

    def test_rejects_password_without_special_character(self):
        self.assertEqual(
            check_password("Абвгде1"),
            "В пароле должен быть специальный символ",
        )

    def test_accepts_password_with_all_required_character_types(self):
        self.assertIsNone(check_password("Абв123!"))


class TestRegistrationValidation(unittest.TestCase):

    def test_rejects_non_string_password_confirmation(self):
        result, message = validate_registration(
            "student1",
            "Абв123!",
            None,
        )
        self.assertFalse(result)
        self.assertEqual(message, "Подтверждение пароля должно быть строкой")

    def test_rejects_password_confirmation_mismatch(self):
        result, message = validate_registration(
            "student1",
            "Абв123!",
            "Абв123?",
        )
        self.assertFalse(result)
        self.assertEqual(message, "Пароль и подтверждение не совпадают")

    def test_accepts_valid_registration(self):
        result, message = validate_registration(
            "student1",
            "Абв123!",
            "Абв123!",
        )
        self.assertTrue(result)
        self.assertEqual(message, "")


if __name__ == "__main__":
    unittest.main()
