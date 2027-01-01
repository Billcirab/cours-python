# Exercice corrigé 10 · Dessiner un damier
# Huit lignes : des rayures, pas un damier

for ligne in range(8):
    for colonne in range(8):
        if colonne % 2 == 0:
            print("██", end="")
        else:
            print("  ", end="")
    print()
