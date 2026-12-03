from fruitmachine import fruitmachine
from roulette import roulette

current_year = 2026
min_age = 18
ticket_price = 10.00
obliged_drink = 4.50
gamble_tax = 2.00
fixed_costs = ticket_price + obliged_drink + gamble_tax
saldo = play_budget - fixed_costs

def calculate_age(birthdate):
    birth_day, birth_month, birth_year = birthdate.split("-")
    current_year = 2026
    age = current_year - int(birth_year)
    return age

def check_age(birthdate):
    min_age = 18
    age = calculate_age(birthdate)
    if age < min_age:
        print("Je mag geen gebruik maken van deze applicatie.")
        exit(1)
    return birthdate

def salutation(name, gender)
    if gender in[m, man, male]
        return f"meneer{name}"
    elif gender in [v, vrouw, female]
        return f"vrouw{lastname}"
    else:
        return name

def show_welcome_message(startbudget, balance, salutation):
    fixed_costs = startbudget - balance
    print()
    print("Casino de Gouden Driehoek")
    print("-" * 40)
    print(f"Welkom {salutation}")
    print(f"Startbudget     € {startbudget:.2f}")
    print(f"Vaste kosten    € {fixed_costs:.2f}")
    print(f"Saldo           € {balance:.2f}")
    # naast de vaste kosten moet de klant minimaal 10 euro hebben om te kunnen spelen.
    if balance >= 10:
        print("U heeft nog genoeg budget voor toegang tot het casino.")
    else:
        print("U heeft niet genoeg budget voor toegang tot het casino.")

def show_main_menu():
    print()
    print("Casino de Gouden Driehoek - hoofdmenu")
    print("-" * 40)
    print("1. Spellen")
    print("2. Saldo")
    print("3. Account")
    print("0. Stop")


def show_games_menu():
    print()
    print("Casino de Gouden Driehoek - spellen")
    print("-" * 40)
    print("1. Fruitmachine")
    print("2. Roulette")
    print("0. Terug")


def show_balance(balance):
    print()
    print("Casino de Gouden Driehoek - saldo")
    print("-" * 40)
    print(f"Huidig saldo: € {balance:.2f}")


def show_account(name, birthdate, salutation):
    print()
    print("Casino de Gouden Driehoek - account")
    print("-" * 40)
    print(f"Naam:          {name}")
    print(f"Aanspreekvorm: {salutation}")
    print(f"Geboortedatum: {birthdate}")
    print(f"Leeftijd:      {calculate_age(birthdate)}")


def main():
    print("""Welkom bij Casino de Gouden Driehoek!

Aangezien dit uw eerste avond is wil ik u vragen om uw persoonsgegevens met ons te delen.
Zou u zo vriendelijk willen zijn om de volgende vragen te beantwoorden?
Alvast hartelijk dank.""")
    print()
    firstname = input("Voornaam : ").strip().capitalize()
    lastname = input("Achternaam : ").strip().capitalize()
    birthdate = check_age(input("Geboortedatum (dd-mm-yyyy) : ").strip())
    gender = input("Geslacht (man/vrouw) : ").strip().lower()
    startbudget = float(input("Startbudget in Euro's (€): ").strip())

    # vaste kosten casino
    ticket_price = 10.00
    obliged_drink = 4.50
    gamble_tax = 2.00
    fixed_costs = ticket_price + obliged_drink + gamble_tax

    salutation = determine_salutation(lastname, gender)
    balance = startbudget - fixed_costs
    show_welcome_message(startbudget, balance, salutation)

    while True:
        show_main_menu()
        choice = input("Kies een optie: ")
        if choice == "1":
            while True:
                show_games_menu()
                game = input("Kies een spel: ")
                if game == "1":
                    balance = play_fruitmachine(balance)
                elif game == "2":
                    balance = play_roulette(balance)
                elif game == "0":
                    break
                else:
                    print("Ongeldige keuze, probeer het opnieuw.")
        elif choice == "2":
            show_balance(balance)
        elif choice == "3":
            show_account(f"{firstname} {lastname}", birthdate, salutation)
        elif choice == "0":
            break
        else:
            print("Ongeldige keuze, probeer het opnieuw.")

    print()
    print(f"Eindsaldo: € {balance:.2f}")


main()
