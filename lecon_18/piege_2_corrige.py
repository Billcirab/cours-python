# Leçon 18 · Les listes, suite
# On construit une nouvelle liste

notes = [4, 5, 12, 15]
bonnes = []
for note in notes:
    if note >= 10:
        bonnes.append(note)
print(bonnes)
