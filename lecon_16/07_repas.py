# Leçon 16 · Tester ses fonctions
# Tester le prix des repas

def cout_repas(personnes, nuits):
    jours = nuits + 1
    return personnes * jours * 3 * 8

assert cout_repas(1, 0) == 24
assert cout_repas(3, 2) == 216
print("Tout est bon !")
