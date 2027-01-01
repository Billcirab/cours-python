# Leçon 7 · Les conditions : if, elif, else
# Le programme de la leçon : le prix du billet

age = int(input("Ton âge ? "))
if age < 12:
    prix = 5
elif age >= 65:
    prix = 7
else:
    prix = 10
print(f"Prix du billet : {prix} €")
