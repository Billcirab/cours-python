# Leçon 13 · Les fonctions
# Le programme de la leçon : un prix après remise

def prix_reduit(prix, remise):
    baisse = prix * remise / 100
    return prix - baisse

total = prix_reduit(80, 25) + prix_reduit(50, 10)
print(total, "€")
