# Exercice corrigé 4 · Retourner un nombre
# 528 devient 825

nombre = 528
unites = nombre % 10
dizaines = nombre // 10 % 10
centaines = nombre // 100
inverse = unites * 100 + dizaines * 10 + centaines
print(inverse)
