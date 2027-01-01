# Leçon 17 · Les listes
# Remplir une liste au clavier. Écris fin pour terminer

courses = []
article = input("Article ? ")
while article != "fin":
    courses.append(article)
    article = input("Article ? ")
print(courses)
