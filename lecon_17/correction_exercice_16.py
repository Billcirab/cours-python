# Leçon 17 · Les listes
# La correction de l'exercice 16

def tarif(age):
    if age < 12:
        return 5
    elif age >= 65:
        return 7
    else:
        return 10

assert tarif(11) == 5
assert tarif(12) == 10
assert tarif(64) == 10
assert tarif(65) == 7
print("Tout est bon.")
