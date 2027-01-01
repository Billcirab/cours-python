# Mini-projet 1 · La caisse du restaurant
# Version 3 : partager l'addition, au centime près

plats = int(input("Combien de plats ? "))
prix_plat = float(input("Prix d'un plat ? "))
boissons = int(input("Combien de boissons ? "))
prix_boisson = float(input("Prix d'une boisson ? "))
sous_total = plats * prix_plat + boissons * prix_boisson
service = sous_total * 10 / 100
total = sous_total + service
print("-" * 24)
print(f"Sous-total : {sous_total:.2f} €")
print(f"Service    : {service:.2f} €")
print(f"TOTAL      : {total:.2f} €")
print("-" * 24)
personnes = int(input("Combien de personnes ? "))
centimes = round(total * 100)
part = centimes // personnes / 100
reste = centimes % personnes
print(f"Chacun paie {part:.2f} €")
print(f"Il manque {reste} centimes")
