# Leçon 11 · Compteur, somme et maximum
# Le total des dépenses

total = 0
for jour in range(4):
    depense = int(input("Dépense ? "))
    total += depense
print(f"Total : {total} €")
