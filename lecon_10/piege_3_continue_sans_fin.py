# Leçon 10 · break et continue
# continue saute aussi le changement
# Ce programme ne s'arrête jamais, c'est fait exprès : appuie sur Ctrl + C pour l'arrêter, puis corrige-le.

nombre = 1
while nombre <= 5:
    if nombre == 3:
        continue
    print(nombre)
    nombre = nombre + 1
