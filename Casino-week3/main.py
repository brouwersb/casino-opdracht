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
    else return name

print("""Welkom bij Casino de Gouden Driehoek! 

Aangezien dit uw eerste avond is wil ik u vragen om uw persoonsgegevens met ons te delen. 
Zou u zo vriendelijk willen zijn om de volgende vragen te beantwoorden? 
Alvast hartelijk dank.""")
print()

firstname = input("Voornaam : ").strip()
lastname = input("Achternaam : ").strip()
birthdate = (input("Geboortedatum (dd-mm-yyyy) : ").strip())
birth_day, birth_month, birth_year = birthdate.split("-")
age = current_year - int(birth_year)
if age < min_age:
    print("Je mag geen gebruik maken van deze applicatie.")
    exit(1)
gender = input("Geslacht (man/vrouw) : ").strip().lower()
play_budget = float(input("Startbudget in Euro's(€): ").strip())
print()
print(f"""Overzicht persoonsgegevens
Voornaam        {firstname.capitalize()}
Achternaam      {lastname.capitalize()}
Geboortedatum   {birthdate.isdigit()}
Geslacht        {gender.capitalize()}
Startbudget     {play_budget:.2f}""")
if gender in ["m", "man"]:
    aanhef = "meneer"
elif gender in ["v", "vrouw"]:
    aanhef = "mevrouw"
print()
print(f"""Hartelijk dank {aanhef} {lastname.capitalize()},
Wij hebben uw gegevens in goede orde ontvangen.
Graag wil ik u wijze op de vaste kosten van uw bezoek aan onze Casino. """)
print()
print("Casino de Gouden Driehoek")
print("--" * 40)
print(f"""Welkom {aanhef} {lastname.capitalize()}
Startbudget     €{play_budget:.2f}
Vaste kosten    €{fixed_costs:.2f}
Saldo           €{saldo:.2f}""")
# naast de vaste kosten moet de klant minimaal 10 euro hebben om te kunnen spelen.
budget = "U heeft nog genoeg budget voor toegang tot het casino." if saldo >= 10 else "U heeft niet genoeg budget voor toegang tot het casino"
print(f"{budget}")
print()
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
