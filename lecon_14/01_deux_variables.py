# Leçon 14 · Les variables locales
# Le même nom, mais deux variables

def changer():
    score = 100
    print(score)

score = 3
changer()
print(score)
