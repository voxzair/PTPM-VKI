from abc import ABC, abstractmethod


class NotifierInterface(ABC):
    

    @abstractmethod
    def send(self, message):
        


class EmailNotifier(NotifierInterface):
    
    def send(self, message):
        print(f"[EMAIL] {message}")
