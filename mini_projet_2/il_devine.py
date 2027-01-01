# Mini-projet 2 · Il devine ton nombre
# Version 2 : tu choisis, l'ordinateur devine. Réponds +, - ou oui

print("Pense à un nombre entre 1 et 1000.")
bas = 1
haut = 1000
essais = 0
while True:
    milieu = (bas + haut) // 2
    essais += 1
    reponse = input(f"C'est {milieu} ? ")
    if reponse == "+":
        bas = milieu + 1
    elif reponse == "-":
        haut = milieu - 1
    else:
        break
print(f"Trouvé en {essais} essais !")
