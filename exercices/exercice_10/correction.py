# Exercice corrigé 10 · Dessiner un damier
# Le damier

for ligne in range(8):
    for colonne in range(8):
        if (ligne + colonne) % 2 == 0:
            print("██", end="")
        else:
            print("  ", end="")
    print()
