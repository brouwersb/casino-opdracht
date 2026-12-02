print ("""Welkom bij Casino de Gouden Driehoek! 

Aangezien dit uw eerste avond is wil ik u vragen om uw persoonsgegevens met ons te delen. 
Zou u zo vriendelijk willen zijn om de volgende vragen te beantwoorden? 
Alvast hartelijk dank.""")
print ()
start_casinobezoek_persoonsgegevens = {}
voornaam = input ("Voornaam : ").strip()
achternaam = input ("Achternaam : ").strip()
geboortedatum = (input ("Geboortedatum (dd-mm-yyyy) : ").strip())
geslacht = input ("Geslacht (man/vrouw) : ").strip().lower()
startbudget = float (input ("Startbudget in Euro's(€): ").strip())
print ()
print (f"""Overzicht persoonsgegevens
Voornaam        {voornaam.capitalize().strip()}
Achternaam      {achternaam.capitalize().strip()}
Geboortedatum   {geboortedatum.isdigit()}
Geslacht        {geslacht.capitalize().strip()}
Startbudget     {startbudget:.2f}""")
if geslacht in ["m", "M", "man", "Man"] :
    aanhef = "meneer"
elif geslacht in ["v", "V", "vrouw", "Vrouw"] :
    aanhef = "mevrouw"
#vaste kosten casino
toegangsticket = 10.00
verplicht_drankje = 4.50
gokbelasting = 2.00
vaste_kosten = toegangsticket + verplicht_drankje + gokbelasting
saldo = startbudget - vaste_kosten
print ()
print (f"""Hartelijk dank {aanhef} {achternaam.capitalize()},
Wij hebben uw gegevens in goede orde ontvangen.
Graag wil ik u wijze op de vaste kosten van uw bezoek aan onze Casino. """)
print ()
print ("Casino de Gouden Driehoek")
print ("--" * 40)
print (f"""Welkom {aanhef} {achternaam.capitalize()}
Startbudget     €{startbudget:.2f}
Vaste kosten    €{vaste_kosten:.2f}
Saldo           €{saldo:.2f}""")
#naast de vaste kosten moet de klant minimaal 10 euro hebben om te kunnen spelen.
voldoende_budget = "U heeft nog genoeg budget voor toegang tot het casino." if saldo >= 10 else "U heeft niet genoeg buduget voor toegang tot het casino"
print (f"{voldoende_budget}")

