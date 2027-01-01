# Leçon 8 · La boucle for et range
# Le programme de la leçon : le prix des tickets

prix = int(input("Prix d'un ticket ? "))
for nombre in range(1, 11):
    print(f"{nombre} ticket(s) : {nombre * prix} €")
