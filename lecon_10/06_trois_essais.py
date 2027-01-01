# Leçon 10 · break et continue
# Le programme de la leçon : trois essais, pas plus

for essai in range(3):
    reponse = input("Code ? ")
    if reponse == "2027":
        print("Porte ouverte.")
        break
    print("Code faux.")
if reponse != "2027":
    print("Porte bloquée.")
