# Leçon 9 · La boucle while
# Le bon code est toujours refusé : on compare un texte et un nombre
# Ce programme ne s'arrête jamais, c'est fait exprès : appuie sur Ctrl + C pour l'arrêter, puis corrige-le.

reponse = input("Code ? ")
while reponse != 2027:
    print("Code faux.")
    reponse = input("Code ? ")
print("Porte ouverte.")
