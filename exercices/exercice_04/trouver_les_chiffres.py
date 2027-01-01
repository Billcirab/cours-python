# Exercice corrigé 4 · Retourner un nombre
# Les trois chiffres, par le calcul

nombre = 528
unites = nombre % 10
dizaines = nombre // 10 % 10
centaines = nombre // 100
print(unites, dizaines, centaines)
