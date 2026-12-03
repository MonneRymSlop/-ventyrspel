#IMPORTS:
import Title_modul
import time
import random
#________________________________________________________________________________________________________________________________________

#Startmeny
while True:
    svar = input("Starta spel?" )
    if svar == "ja":
        Title_modul.print_title()
        break
    elif svar == "nej":
        print("jahopp")
        quit()
    else:
        print("Svara 'ja' eller 'nej'.")

#Välj Användarnamn
Användarnamn = input("\nVälj ett användarnamn: ")
#________________________________________________________________________________________________________________________________________

#Välja startspö
fiskespön ={
    "Bengans Superspö": {"grepp":4, "hållbarhet":8, "kastvikt":30,},
    "Kristers Gamla Fossil": {"grepp":3, "hållbarhet":10, "kastvikt":30,},  
    "Svanfångaren":{"grepp":5, "hållbarhet":9, "kastvikt":25,}
}

print("\n========== VÄLJ FISKESPÖ ==========\n")

for spö, info in fiskespön.items():
    print(f"{spö}")
    print(f"  Grepp:       {info['grepp']}")
    print(f"  Hållbarhet:  {info['hållbarhet']}")
    print(f"  Kastvikt:    {info['kastvikt']}")
    print("-----------------------------------")


while True:
    Val = input("\nvilket fiskespö vill du ha? ----->  ")
    if Val in fiskespön:
        print(f"Du valde ----> {Val}")
        break
    else:
        print("\nEtt sånt spö har vi tyvärr inte, testa igen kompis. Skriv exakt namn på spöet du vill ha!")

#________________________________________________________________________________________________________________________________________
#skapa inventory
inventory = []

#Pengar 
pengar = 0

#Hinken
hink_kapacitet = 5

#nivå
nivå = 1

#priser för nivå
nivå_priser = {
    2: 100,
    3: 250,
    4: 500,
    5: 1000
}

#Hinkpris (uppgradera)
hink_pris = 100
#________________________________________________________________________________________________________________________________________

#Huvudet :)

print(f"\n========== NIVÅ {nivå} ==========")

while True:

    fiskeval = Title_modul.vad_vill_du_göra()

    #fiska
    if fiskeval == "1":

        if len(inventory) >= hink_kapacitet:
            print("\nDin hink är full")
            print("Besök affären för att sälja dina fiskar eller uppgradera hinken")

        else:
            fångad_fisk = Title_modul.fånga(nivå)
           
            if fångad_fisk.namn == "Mäster Hajen":

                print("\nDU HAR FÅNGAT MÄSTER HAJEN")
                print("Gissa rätt tal mellan 1 och 10 för att vinna FISHMANS")
                print("Du har fyra försök")

                hemligt_tal = random.randint(1, 10)

                for försök in range(4):

                    gissning = int(input("\nGissa tal: "))

                    if gissning == hemligt_tal:
                        print("\nGRATTIS! DU HAR VUNNIT FISHMANS!")
                        break
                    else:
                        print("Fel! Försök igen.")

                else:
                    print("\nDu misslyckades! Fortsätt fiska.")

                if gissning == hemligt_tal:
                    break          

            while True:
                spara = input("Vill du behålla din fångst")

                if spara == "ja":
                    inventory.append(fångad_fisk)
                    print("\nDu sparar fisken")
                    break

                elif spara == "nej":
                    print("\nFångsten återvänder till vattnet")
                    break

                else:
                    print("Svara ja eller nej")

    #Inventory
    elif fiskeval == "2":

        print(f"\n========= {Användarnamn} =========")

        for fisk in inventory:
            print(f"{fisk.namn} - {fisk.värde} kr")

        totalt_värde = sum(fisk.värde for fisk in inventory)

        print(f"\n========= {Användarnamn} =========")
        print(f"Fiskar: {len(inventory)}/{hink_kapacitet}")
        print(f"Totalt Värde: {totalt_värde} kr")
        print(f"Dina pengar: {pengar} kr")
        print(f"\n========= {Användarnamn} =========")


    #affär
    elif fiskeval == "3":

        while True:

            print("\n========== BENGANS AFFÄR ==========")
            print(f"Dina pengar: {pengar} kr")
            print("-----------------------------------")
            print("1. Köp nästa nivå")
            print("2. Uppgradera hinken")
            print("3. Sälj dina fiskar")
            print("4. Tillbaka")
            print("===================================")

            äffärsval = input("Vad vill du göra? ")

            #alternativ 1
            if äffärsval == "1":

                if nivå == 5:
                    print("\nDu är på sista nivån Fånga MästerHajen")

                else:
                    pris = nivå_priser[nivå + 1]

                    print("\n======= KÖP NÄSTA NIVÅ =======")
                    print(f"Nuvarande nivå: {nivå}")
                    print(f"Nästa nivå: {nivå + 1}")
                    print(f"Pris: {pris} kr")
                    print("==============================")

                    köp = input("Vill du köpa nästa nivå? (ja/nej)")

                    if köp == "ja":

                        if pengar >= pris:
                            pengar -= pris
                            nivå += 1

                            print(f"\n========== NIVÅ {nivå} ==========")
                            print(f"Du har låst upp nivå {nivå}!")

                        else:
                            print("\nDu har inte tillräckligt med pengar.")

                    elif köp == "nej":
                        print("\nDu avbryter köpet.")

                    else:
                        print("\nDu måste svara ja eller nej.")

            elif äffärsval == "2":

                print("\n======= UPPGRADERA HINK =======")
                print(f"Nuvarande kapacitet: {hink_kapacitet} fiskar")
                print("Ny kapacitet:", hink_kapacitet + 5 , "fiskar")
                print(f"Pris: {hink_pris} kr")
                print("===============================")

                köp = input("Vill du uppgradera hinken? (ja/nej)")

                if köp == "ja":

                    if pengar >= hink_pris:
                        pengar -= hink_pris
                        hink_kapacitet += 5
                        hink_pris += 100

                        print("\nDu har uppgraderat din hink!")
                        print(f"Ny kapacitet: {hink_kapacitet} fiskar")

                    else:
                        print("\nDu har inte tillräckligt med pengar.")

                elif köp == "nej":
                    print("\nDu avbryter köpet.")

                else:
                    print("\nDu måste svara ja eller nej.")

            elif äffärsval == "3":

                print("\n======= SÄLJ FISKAR =======")

                if len(inventory) == 0:
                    print("Du har inga fiskar att sälja.")

                else:
                    försäljningsvärde = sum(fisk.värde for fisk in inventory)

                    print(f"Antal fiskar: {len(inventory)}")
                    print(f"Du får: {försäljningsvärde} kr")

                    sälja = input("Vill du sälja alla dina fiskar? (ja/nej) ").lower().strip()

                    if sälja == "ja":

                        pengar += försäljningsvärde
                        inventory.clear()

                        print("\nDu har sålt dina fiskar!")
                        print(f"Du har nu {pengar} kr.")

                    elif sälja == "nej":
                        print("\nDu behåller dina fiskar.")

                    else:
                        print("\nDu måste svara ja eller nej.")

                print("===========================")

            elif äffärsval == "4":
                print("\nDu lämnar affären.")
                break

            else:
                print("\nVälj 1, 2, 3 eller 4.")

    else:
        print("\nDet där kan du inte göra.")
        print("Svara 1, 2 eller 3.")
#________________________________________________________________________________________________________________________________________

