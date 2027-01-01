# Leçon 6 · Vrai ou faux
# Le programme de la leçon : le tarif réduit

age = int(input("Ton âge ? "))
enfant = age < 12
senior = age >= 65
print(f"Tarif réduit : {enfant or senior}")
