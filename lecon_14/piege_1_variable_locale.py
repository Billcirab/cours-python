# Leçon 14 · Les variables locales
# La variable n'existe que dans la fonction
# Ce programme contient une erreur, c'est fait exprès : lance-le, lis le message, puis corrige-le.

def total_avec_frais(prix):
    frais = 5
    return prix + frais

print(total_avec_frais(20), "€")
print(frais)
