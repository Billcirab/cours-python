# Leçon 11 · Compteur, somme et maximum
# Le maximum de trois nombres négatifs : 0 ?

maxi = 0
for jour in range(3):
    degres = int(input("Température ? "))
    if degres > maxi:
        maxi = degres
print(f"Maximum : {maxi}")
