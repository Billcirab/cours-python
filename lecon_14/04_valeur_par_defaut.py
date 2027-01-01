# Leçon 14 · Les variables locales
# Une valeur par défaut

def prix_reduit(prix, remise=10):
    return prix - prix * remise / 100

print(prix_reduit(80), "€")
print(prix_reduit(80, 25), "€")
