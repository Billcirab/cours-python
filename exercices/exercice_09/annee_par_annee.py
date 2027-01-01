# Exercice corrigé 9 · Doubler son argent
# Le détail, année par année

argent = 100
annees = 0
while argent < 200:
    argent = argent * 1.05
    annees += 1
    print(f"{annees} : {argent:.2f} €")
print("Années :", annees)
