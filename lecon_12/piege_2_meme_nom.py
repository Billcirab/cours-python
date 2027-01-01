# Leçon 12 · Les boucles imbriquées
# Deux boucles, le même nom de variable

for i in range(3):
    for i in range(2):
        print("intérieur", i)
    print("extérieur", i)
