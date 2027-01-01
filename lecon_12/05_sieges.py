# Leçon 12 · Les boucles imbriquées
# break n'arrête que la boucle du dedans

for rang in range(1, 4):
    for siege in range(1, 5):
        if siege == 3:
            break
        print(f"Rang {rang}, siège {siege}")
