# Exercice corrigé 6 · L'année bissextile
# La règle des quatre ans : fausse pour 1900

an = int(input("Année ? "))
if an % 4 == 0:
    print("Bissextile")
else:
    print("Normale")
