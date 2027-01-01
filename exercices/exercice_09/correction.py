# Exercice corrigé 9 · Doubler son argent
# Combien d'années pour passer de 100 € à 200 € ?

argent = 100
annees = 0
while argent < 200:
    argent = argent * 1.05
    annees += 1
print("Années :", annees)
