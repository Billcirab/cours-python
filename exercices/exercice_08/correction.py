# Exercice corrigé 8 · Le nombre premier
# Compter les diviseurs

nombre = int(input("Nombre ? "))
diviseurs = 0
for d in range(1, nombre + 1):
    if nombre % d == 0:
        diviseurs += 1
if diviseurs == 2:
    print("Premier")
else:
    print("Pas premier")
