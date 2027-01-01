# Exercice corrigé 4 · Retourner un nombre
# Le tour de magie

nombre = 742
unites = nombre % 10
dizaines = nombre // 10 % 10
centaines = nombre // 100
inverse = unites * 100 + dizaines * 10 + centaines
difference = nombre - inverse
print(nombre, "-", inverse, "=", difference)
