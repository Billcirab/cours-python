# Exercice corrigé 13 · Simplifier une fraction
# Le plus grand diviseur commun, et ses tests

def pgcd(a, b):
    while b != 0:
        reste = a % b
        a = b
        b = reste
    return a

assert pgcd(84, 126) == 42
assert pgcd(7, 5) == 1
assert pgcd(10, 10) == 10
print("Tout est bon !")
