# Leçon 20 · Les dictionnaires
# La même chose, avec get

votes = ["Awa", "Léo", "Awa", "Inès", "Awa", "Léo"]
compte = {}
for nom in votes:
    compte[nom] = compte.get(nom, 0) + 1
print(compte)
