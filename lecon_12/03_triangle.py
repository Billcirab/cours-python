# Leçon 12 · Les boucles imbriquées
# Un triangle d'étoiles

for ligne in range(1, 6):
    for colonne in range(ligne):
        print("*", end="")
    print()
