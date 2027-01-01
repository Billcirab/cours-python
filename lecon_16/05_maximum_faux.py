# Leçon 16 · Tester ses fonctions
# Le plus grand de trois nombres : le piège des valeurs égales
# Ce programme contient une erreur, c'est fait exprès : lance-le, lis le message, puis corrige-le.

def plus_grand(a, b, c):
    if a > b and a > c:
        return a
    elif b > a and b > c:
        return b
    else:
        return c

assert plus_grand(9, 2, 5) == 9
assert plus_grand(2, 9, 5) == 9
assert plus_grand(2, 5, 9) == 9
assert plus_grand(7, 7, 3) == 7
print("Tout est bon !")
