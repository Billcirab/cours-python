# Leçon 16 · Tester ses fonctions
# Deux tests, deux bonnes réponses... et pourtant

def resultat(moyenne):
    if moyenne > 10:
        return "Reçu"
    else:
        return "Refusé"

print(resultat(15))
print(resultat(4))
