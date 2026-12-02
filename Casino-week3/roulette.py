# We starten hier het Roulette spel.
round_number = 1
print("""Welkom bij de Gouden Driehoek Roulette!""")
while True:
    print()
    print("1. Rood")
    print("2. Zwart")
    print("3. Even")
    print("4. Oneven")
    print("0. Stop")
    choice = int(input("""Kies uw gok (0 om te stoppen): """))
    if choice == 0:
        break
    if choice < 0 or choice > 4:
        print("Ongeldige invoer, probeer het opnieuw")
        continue
    bet = float(input("hoeveel wilt u inzetten? € "))
    if bet <= 0:
        print("Uw inzet moet hoger zijn dan €0.")
        continue
    if bet > saldo:
        print(f"U heeft onvoldoende saldo om verder te spelen. Uw saldo is € {saldo:.2f}")
        continue
    # Inzet van saldo afhalen
    saldo = saldo - bet
    # Roulette spel
    spin = (round_number * 7) % 37
    round_number = round_number + 1

    # Kleur bepalen
    if spin <= 18:
        if spin % 2 == 0:
            color = "zwart"
        else:
            color = "rood"

    if spin > 18:
        if spin % 2== 0:
            color = "rood"
        else:
            color = "zwart"
    if spin % 2 == 0:
        odd_even = "even"
    else:
        odd_even = "oneven"
    print(f"De bal is gevallen op {color} ({spin}), dat is {odd_even}.")
    # Winst of verlies?
    win = False
    if choice == 1 and color == "rood":
        win = True
    elif choice == 2 and color == "zwart":
        won = True
    elif choice == 3 and odd_even == "even":
        won = True
    elif choice == 4 and odd_even == "oneven":
        won = True

    if win:
        saldo = saldo + bet * 2
        print(f"Gefeliciteerd u heeft €{bet:.2f} gewonnen")
    else :
        print(f"Helaas u verliest €{bet:.2f} ")
    print(f"Uw nieuw saldo = € {saldo:.2f}")
    if saldo <= 0:
        print("Uw saldo is op.")
        break
print()
print(f"Einde spel. Uw eindsaldo is € {saldo:.2f}")