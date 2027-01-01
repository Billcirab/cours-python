# Exercice corrigé 8 · Le nombre premier
# Beaucoup moins d'essais

nombre = int(input("Nombre ? "))
d = 2
while d * d <= nombre and nombre % d != 0:
    d += 1
if nombre > 1 and d * d > nombre:
    print("Premier")
else:
    print("Pas premier")
print("Essais :", d - 1)
