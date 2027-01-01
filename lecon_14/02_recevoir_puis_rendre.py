# Leçon 14 · Les variables locales
# Recevoir une valeur, puis la rendre

def ajouter_points(score, points):
    return score + points

score = 3
score = ajouter_points(score, 10)
print(score)
