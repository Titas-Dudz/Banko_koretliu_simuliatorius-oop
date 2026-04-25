from Banko_korteliu_simuliatorius import Bank, CardFactory


if __name__ == "__main__":
    my_bank = Bank("AstraBank")

    jonas_card = CardFactory.create_card("debit", "LT123", "Jonas", 100.0)
    lukas_card = CardFactory.create_card("credit", "LT456", "Lukas", 50.0)
    marija_card = CardFactory.create_card("credit", "LT789", "Marija", 200.0)

    my_bank.add_card(jonas_card)
    my_bank.add_card(lukas_card)
    my_bank.add_card(marija_card)

    print(f"Pradinis Jono balansas: {jonas_card.get_balance()}€")
    jonas_card.withdraw(30)
    print(f"Jono balansas po nuėmimo: {jonas_card.get_balance()}€")

    print(f"Pradinis Marijos balansas: {marija_card.get_balance()}€")
    marija_card.deposit(50)
    print(f"Marijos balansas po indėlio: {marija_card.get_balance()}€")

    my_bank.save_to_csv("banko_duomenys.csv")

    print("\nDuomenys sėkmingai išsaugoti!")