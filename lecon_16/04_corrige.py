# Leçon 16 · Tester ses fonctions
# La fonction corrigée

def resultat(moyenne):
    if moyenne >= 10:
        return "Reçu"
    else:
        return "Refusé"

assert resultat(15) == "Reçu"
assert resultat(4) == "Refusé"
assert resultat(10) == "Reçu"
print("Tout est bon !")
