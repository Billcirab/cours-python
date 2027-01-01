# Exercice corrigé 10 · Dessiner un damier
# D'abord une seule ligne

for colonne in range(8):
    if colonne % 2 == 0:
        print("██", end="")
    else:
        print("  ", end="")
