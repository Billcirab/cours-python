# Exercice corrigé 6 · L'année bissextile
# En une seule condition

an = int(input("Année ? "))
if an % 400 == 0 or (an % 4 == 0 and an % 100 != 0):
    print("Bissextile")
else:
    print("Normale")
