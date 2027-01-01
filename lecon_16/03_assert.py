# Leçon 16 · Tester ses fonctions
# assert vérifie à ta place
# Ce programme contient une erreur, c'est fait exprès : lance-le, lis le message, puis corrige-le.

def resultat(moyenne):
    if moyenne > 10:
        return "Reçu"
    else:
        return "Refusé"

assert resultat(15) == "Reçu"
assert resultat(4) == "Refusé"
assert resultat(10) == "Reçu"
print("Tout est bon !")
