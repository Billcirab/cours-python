# Leçon 10 · break et continue
# Sauter un tour : l'élève 3 est absent

for eleve in range(1, 6):
    if eleve == 3:
        continue
    print(f"Copie pour l'élève {eleve}")
