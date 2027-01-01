# Leçon 14 · Les variables locales
# Changer une variable qui vit dehors
# Ce programme contient une erreur, c'est fait exprès : lance-le, lis le message, puis corrige-le.

visites = 0

def ajouter():
    visites += 1

ajouter()
print(visites)
