import unittest
from Banko_korteliu_simuliatorius import CardFactory


class TestBankSystem(unittest.TestCase):

    def test_debit_withdraw_limit(self):
        card = CardFactory.create_card("debit", "123", "Test", 100)
        self.assertFalse(card.withdraw(150))

    def test_credit_withdraw_limit(self):
        card = CardFactory.create_card("credit", "456", "Test", 50)
        self.assertTrue(card.withdraw(200))


if __name__ == "__main__":
    unittest.main()