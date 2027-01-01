# Exercice corrigé 14 · Trouve les 3 erreurs
# Le programme corrigé

def compter(mot, lettre):
    total = 0
    for x in mot.lower():
        if x == lettre:
            total += 1
    return total

assert compter("ananas", "a") == 3
assert compter("Awa", "a") == 2
print("Tout est bon !")
