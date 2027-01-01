# Mini-projet 2 · Il devine ton nombre
# Version 1 : l'ordinateur choisit, tu devines

import random
secret = random.randint(1, 100)
essais = 0
nombre = 0
while nombre != secret:
    nombre = int(input("Ton nombre ? "))
    essais += 1
    if nombre < secret:
        print("C'est plus grand.")
    elif nombre > secret:
        print("C'est plus petit.")
print(f"Trouvé en {essais} essais !")
