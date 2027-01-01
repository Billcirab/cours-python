# Leçon 20 · Les dictionnaires
# La correction de l'exercice 19

def meilleur(eleves):
    champion, record = eleves[0]
    for nom, note in eleves:
        if note > record:
            champion = nom
            record = note
    return champion, record

classe = [("Awa", 14), ("Léo", 9), ("Inès", 17)]
assert meilleur(classe) == ("Inès", 17)
print("Tout est bon.")
