# Exercice corrigé 6 · L'année bissextile
# Les trois règles, l'une après l'autre

an = int(input("Année ? "))
if an % 400 == 0:
    print("Bissextile")
elif an % 100 == 0:
    print("Normale")
elif an % 4 == 0:
    print("Bissextile")
else:
    print("Normale")
