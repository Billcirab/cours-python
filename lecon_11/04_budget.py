# Leçon 11 · Compteur, somme et maximum
# Le programme de la leçon : le total et la plus grosse dépense

total = 0
maxi = 0
for jour in range(4):
    depense = int(input("Dépense ? "))
    total += depense
    if depense > maxi:
        maxi = depense
print(f"Total : {total} €, maximum : {maxi} €")
