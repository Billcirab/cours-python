# Leçon 19 · Les tuples
# La correction de l'exercice 18

invites = ["Awa", "Léo", "Awa", "Inès", "Léo"]
uniques = []
for prenom in invites:
    if prenom not in uniques:
        uniques.append(prenom)
print(uniques)
