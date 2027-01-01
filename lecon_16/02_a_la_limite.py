# Leçon 16 · Tester ses fonctions
# Le test à la limite montre l'erreur

def resultat(moyenne):
    if moyenne > 10:
        return "Reçu"
    else:
        return "Refusé"

print(resultat(15))
print(resultat(4))
print(resultat(10))
