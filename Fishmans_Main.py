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

print("\nDu kan uppgradera ditt fiskespö under spelets gång.")

while True:
    Val = input("vilket fiskespö vill du ha? ----->  ")
    if Val in fiskespön:
        print(f"Du valde ----> {Val}")
        break
    else:
        print("Ett sånt spö har vi tyvärr inte, testa igen kompis. Skriv exakt namn på spöet du vill ha!")

#________________________________________________________________________________________________________________________________________
print("---> NIVÅ 1 <---")
#________________________________________________________________________________________________________________________________________

#skapa inventory
inventory = []
#________________________________________________________________________________________________________________________________________

#Nivå 1 kasta        
while True:
    fiskeval = Title_modul.vad_vill_du_göra()

    if fiskeval == "1" and len(inventory) <= 4:
       
        fångad_fisk = Title_modul.fånga(1)
        spara = input("\nVill du behålla din fångst?")
        if spara == "ja":
            print("\nDu sparar fångsten.")
            inventory.append(fångad_fisk)
        elif spara == "nej":
            print("\nFångsten återvänder till havet.")
        else:
            print("\nSvara ja eller nej")

        if len(inventory) > 4:
            print("\nNu är din hink full. Du måste gå till affären för att uppgradera den eller sälja fiskar!")
            
    elif fiskeval == "2":
        print("\n========= DIN HINK =========")

        pengar = 0

        for fisk in inventory:
            print(f"{fisk.namn} - {fisk.värde} kr")
            pengar += fisk.värde

        print("----------------------------")
        print(f"Totala pengar: {pengar} kr")
        print("============================\n")

    elif fiskeval == "3":
        print(f"\nHej {Användarnamn}! Välkommen till affären.")
    
    else:
        print("\nDet där kan du inte göra.")
        print("\nSvara 1, 2 eller 3.")
#________________________________________________________________________________________________________________________________________
