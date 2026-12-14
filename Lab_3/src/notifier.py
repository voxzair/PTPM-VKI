from abc import ABC, abstractmethod


class NotifierInterface(ABC):
    

    @abstractmethod
    def send(self, message):
        """Отправляет сообщение."""
        raise NotImplementedError


class EmailNotifier(NotifierInterface):

    def send(self, message):
        print(f"[EMAIL] {message}")
