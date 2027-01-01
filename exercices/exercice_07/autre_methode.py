# Exercice corrigé 7 · FizzBuzz
# On colle les deux mots

for nombre in range(1, 16):
    texte = ""
    if nombre % 3 == 0:
        texte += "Fizz"
    if nombre % 5 == 0:
        texte += "Buzz"
    if texte == "":
        texte = nombre
    print(texte)
