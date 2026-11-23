#IMPORTS:
import Title_modul
import time

svar = input("Starta spel?" )
if svar == "ja":
    Title_modul.print_title()
elif svar == "nej":
    quit()

# Nu ska man välja fiske spö typ
fiskespön ={
    "Bengans superspö": {"grepp":4, "hållbarhet":8, "kastvikt":30,},
    "kristers Gamla Fossil": {"grepp":3, "hållbarhet":10, "kastvikt":30,},  
    "Svan Fångaren":{"grepp":5, "hållbarhet":9, "kastvikt":25,}
}
print("Välj fiskespö")

for spö, info in fiskespön.items():
    print(f"{spö} Vilket har greppet {info["grepp"]} Och hållbarheten {info["hållbarhet"]} med Kastvikten {info["kastvikt"]}")

print ("-->Du kan uppgradera ditt fiskespö under spelets gång <--")

while True:
    Val = input("vilket fiskespö vill du ha ----->  ")
    if Val in fiskespön:
        print(f"Du valde ----> {Val}")
        break
    else:
        print("Ett sånt spö har vi tyvärr inte kompis tästa igen")





