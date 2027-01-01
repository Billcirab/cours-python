# Leçon 16 · Tester ses fonctions
# 0.1 + 0.2 ne fait pas exactement 0.3
# Ce programme contient une erreur, c'est fait exprès : lance-le, lis le message, puis corrige-le.

total = 0.1 + 0.2
print(total)
assert total == 0.3
