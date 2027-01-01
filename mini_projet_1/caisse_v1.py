# Mini-projet 1 · La caisse du restaurant
# Version 1 : le sous-total

plats = int(input("Combien de plats ? "))
prix_plat = float(input("Prix d'un plat ? "))
boissons = int(input("Combien de boissons ? "))
prix_boisson = float(input("Prix d'une boisson ? "))
sous_total = plats * prix_plat + boissons * prix_boisson
print(f"Sous-total : {sous_total} €")
