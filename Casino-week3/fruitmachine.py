def ask_for_bet(balance):
    while True:
        bet = float(input("Hoeveel wilt u inzetten? € "))
        if bet <= 0:
            print("Uw inzet moet hoger zijn dan €0.")
        elif bet > balance:
            print(f"U heeft onvoldoende saldo. Uw saldo is € {balance:.2f}")
        else:
            return bet