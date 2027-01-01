# Exercice corrigé 13 · Simplifier une fraction
# La fraction simplifiée

def pgcd(a, b):
    while b != 0:
        reste = a % b
        a = b
        b = reste
    return a

def simplifier(haut, bas):
    d = pgcd(haut, bas)
    print(f"{haut}/{bas} = {haut // d}/{bas // d}")

simplifier(84, 126)
simplifier(1920, 1080)
