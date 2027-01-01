# Leçon 20 · Les dictionnaires
# Compter des votes

votes = ["Awa", "Léo", "Awa", "Inès", "Awa", "Léo"]
compte = {}
for nom in votes:
    if nom in compte:
        compte[nom] = compte[nom] + 1
    else:
        compte[nom] = 1
print(compte)
