# Leçon 15 · Découper un problème
# Morceau 2 : l'hôtel

def cout_hotel(personnes, nuits):
    chambres = (personnes + 1) // 2
    return chambres * nuits * 60

print(cout_hotel(2, 1), "€")
print(cout_hotel(3, 2), "€")
