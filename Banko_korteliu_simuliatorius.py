import csv
from abc import ABC, abstractmethod


class BaseCard(ABC):
    def __init__(self, card_number, holder, balance=0.0):
        self.card_number = card_number
        self.holder = holder
        self._balance = balance

    @abstractmethod
    def withdraw(self, amount):
        pass

    def get_balance(self):
        return self._balance

    def deposit(self, amount):
        if amount > 0:
            self._balance += amount
            return True
        return False


class DebitCard(BaseCard):
    def withdraw(self, amount):
        if 0 < amount <= self._balance:
            self._balance -= amount
            return True
        return False


class CreditCard(BaseCard):
    def __init__(self, card_number, holder, balance=0.0, limit=500.0):
        super().__init__(card_number, holder, balance)
        self.limit = limit

    def withdraw(self, amount):
        if 0 < amount <= (self._balance + self.limit):
            self._balance -= amount
            return True
        return False


class CardFactory:
    @staticmethod
    def create_card(card_type, card_number, holder, balance=0.0):
        if card_type.lower() == "debit":
            return DebitCard(card_number, holder, balance)
        elif card_type.lower() == "credit":
            return CreditCard(card_number, holder, balance)
        raise ValueError("Nežinomas kortelės tipas")


class Bank:
    def __init__(self, name):
        self.name = name
        self.cards = []

    def add_card(self, card):
        self.cards.append(card)

    def save_to_csv(self, filename):
        with open(filename, mode='w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerow(["Kortelės numeris", "Savininkas", "Balansas"])
            for card in self.cards:
                writer.writerow([
                    card.card_number,
                    card.holder,
                    f"{card.get_balance():.2f}"
                ])