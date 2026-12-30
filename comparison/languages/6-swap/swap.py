from typing import Protocol


class Mail(Protocol):
    def send(self, text: str) -> str: ...


class RealMail:
    def send(self, text: str) -> str:
        return "mailed " + text


class FakeMail:
    def send(self, text: str) -> str:
        return "sent " + text


class Shop:
    def __init__(self, mail: Mail):
        self.mail = mail

    def place(self, item: str) -> str:
        return self.mail.send(item)


print(Shop(RealMail()).place("apple"))
print(Shop(FakeMail()).place("apple"))
