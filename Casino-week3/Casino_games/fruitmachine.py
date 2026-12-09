
def ask_for_bet(balance):
    while True:
        bet = float(input("Hoeveel wilt u inzetten? € "))
        if bet <= 0:
            print("Uw inzet moet hoger zijn dan €0.")
        elif bet > balance:
            print(f"U heeft onvoldoende saldo. Uw saldo is € {balance:.2f}")
        else:
            return bet


def determine_rolls(round_number):
    option = round_number % 5
    if option == 1:
        return "kers", "citroen", "ster"
    elif option == 2:
        return "kers", "kers", "kers"
    elif option == 3:
        return "ster", "ster", "citroen"
    elif option == 4:
        return "citroen", "kers", "ster"
    else:
        return "ster", "ster", "ster"


def determine_payout(roll1, roll2, roll3, bet):
    if roll1 == roll2 and roll2 == roll3:
        return bet * 3
    elif roll1 == roll2 or roll1 == roll3 or roll2 == roll3:
        return bet
    else:
        return 0


def play_fruitmachine(balance):
    round_number = 1
    while True:
        print()
        print("Casino de Gouden Driehoek - fruitmachine")
        print("-" * 40)
        print(f"Huidig saldo: € {balance:.2f}")
        answer = input("Druk op enter om te spelen of typ stop om terug te gaan: ")
        if answer == "stop":
            return balance

        bet = ask_for_bet(balance)
        balance = balance - bet

        roll1, roll2, roll3 = determine_rolls(round_number)
        print(f"Rollen: {roll1} | {roll2} | {roll3}")

        payout = determine_payout(roll1, roll2, roll3, bet)
        if payout > bet:
            balance = balance + payout
            print(f"Drie op een rij! U wint € {payout - bet:.2f}")
        elif payout == bet:
            balance = balance + payout
            print("Twee dezelfde. U krijgt uw inzet terug.")
        else:
            print(f"Geen match. U verliest € {bet:.2f}")
        print(f"Nieuw saldo: € {balance:.2f}")
        round_number = round_number + 1

        if balance <= 0:
            print("Uw saldo is op.")
            return balance
