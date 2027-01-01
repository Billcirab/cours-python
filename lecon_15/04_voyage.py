# Leçon 15 · Découper un problème
# Le programme de la leçon : on assemble

def cout_essence(distance):
    litres = distance * 7 / 100
    return litres * 2

def cout_hotel(personnes, nuits):
    chambres = (personnes + 1) // 2
    return chambres * nuits * 60

def cout_total(distance, personnes, nuits):
    essence = cout_essence(distance)
    hotel = cout_hotel(personnes, nuits)
    return essence + hotel

distance = int(input("Distance (km) ? "))
personnes = int(input("Personnes ? "))
nuits = int(input("Nuits ? "))
total = cout_total(distance, personnes, nuits)
print(f"Total : {total:.2f} €")
print(f"Par personne : {total / personnes:.2f} €")
