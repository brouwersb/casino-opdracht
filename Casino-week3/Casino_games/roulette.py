def show_roulette_options():
    print()
    print("1. Rood")
    print("2. Zwart")
    print("3. Even")
    print("4. Oneven")
    print("0. Stop")


def winning(choice, color, odd_even):
    if choice == 1 and color == "rood":
        return True
    elif choice == 2 and color == "zwart":
        return True
    elif choice == 3 and odd_even == "even":
        return True
    elif choice == 4 and odd_even == "oneven":
        return True
    else:
        return False


def ask_for_bet(balance):
    while True:
        bet = float(input("Hoeveel wilt u inzetten? € "))
        if bet <= 0:
            print("Uw inzet moet hoger zijn dan €0.")
        elif bet > balance:
            print(f"U heeft onvoldoende saldo. Uw saldo is € {balance:.2f}")
        else:
            return bet


def play_roulette(balance):
    round_number = 1
    print()
    print("Casino de Gouden Driehoek - roulette")
    print("-" * 40)
    while True:
        print(f"Huidig saldo: € {balance:.2f}")
        show_roulette_options()
        choice = int(input("Kies uw gok (0 om te stoppen): "))
        if choice == 0:
            return balance
        if choice < 0 or choice > 4:
            print("Ongeldige invoer, probeer het opnieuw")
            continue

        bet = ask_for_bet(balance)
        balance = balance - bet

        # Roulette spel
        spin = (round_number * 7) % 37
        round_number = round_number + 1

        # Kleur bepalen
        if spin <= 18:
            if spin % 2 == 0:
                color = "zwart"
            else:
                color = "rood"
        else:
            if spin % 2 == 0:
                color = "rood"
            else:
                color = "zwart"

        if spin % 2 == 0:
            odd_even = "even"
        else:
            odd_even = "oneven"
        print(f"De bal is gevallen op {color} ({spin}), dat is {odd_even}.")

        # Winst of verlies?
        win = winning(choice, color, odd_even)
        if win:
            balance = balance + bet * 2
            print(f"Gefeliciteerd u heeft €{bet:.2f} gewonnen")
        else:
            print(f"Helaas u verliest €{bet:.2f}")
        print(f"Uw nieuw saldo = € {balance:.2f}")

        if balance <= 0:
            print("Uw saldo is op.")
            return balance
