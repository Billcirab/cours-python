# Exercice corrigé 14 · Trouve les 3 erreurs
# Trois erreurs à trouver
# Ce programme contient une erreur, c'est fait exprès : lance-le, lis le message, puis corrige-le.

def compter(mot, lettre):
    for x in mot:
        total = 0
        if x == lettre:
            total += 1
        print(total)

assert compter("ananas", "a") == 3
assert compter("Awa", "a") == 2
print("Tout est bon !")
