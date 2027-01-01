# Leçon 11 · Compteur, somme et maximum
# Partir de la première valeur

maxi = int(input("Température ? "))
for jour in range(2):
    degres = int(input("Température ? "))
    if degres > maxi:
        maxi = degres
print(f"Maximum : {maxi}")
