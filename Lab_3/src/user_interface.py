from abc import ABC, abstractmethod
import getpass


class UserInputInterface(ABC):
   

    @abstractmethod
    def get_input(self):
        


class ConsoleUserInput(UserInputInterface):
   

    def get_input(self):
        login = input("Введите логин: ")
        password = getpass.getpass("Введите пароль: ")
        confirmation = getpass.getpass("Подтвердите пароль: ")
        return login, password, confirmation
