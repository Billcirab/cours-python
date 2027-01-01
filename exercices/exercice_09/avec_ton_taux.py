# Exercice corrigé 9 · Doubler son argent
# Choisis le taux

taux = float(input("Taux en % ? "))
argent = 100
annees = 0
while argent < 200:
    argent = argent * (1 + taux / 100)
    annees += 1
print("Années :", annees)
