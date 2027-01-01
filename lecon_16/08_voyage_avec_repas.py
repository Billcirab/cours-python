# Leçon 16 · Tester ses fonctions
# Le voyage de la leçon 15, avec les repas

def cout_essence(distance):
    litres = distance * 7 / 100
    return litres * 2

def cout_hotel(personnes, nuits):
    chambres = (personnes + 1) // 2
    return chambres * nuits * 60

def cout_repas(personnes, nuits):
    jours = nuits + 1
    return personnes * jours * 3 * 8

def cout_total(distance, personnes, nuits):
    essence = cout_essence(distance)
    hotel = cout_hotel(personnes, nuits)
    repas = cout_repas(personnes, nuits)
    return essence + hotel + repas

distance = int(input("Distance (km) ? "))
personnes = int(input("Personnes ? "))
nuits = int(input("Nuits ? "))
total = cout_total(distance, personnes, nuits)
print(f"Total : {total:.2f} €")
print(f"Par personne : {total / personnes:.2f} €")
