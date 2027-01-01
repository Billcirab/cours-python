# Exercice corrigé 12 · Un mot de passe solide
# Chercher un signe dans un texte

def contient(texte, signes):
    for lettre in texte:
        for signe in signes:
            if lettre == signe:
                return True
    return False

print(contient("soleil7", "0123456789"))
print(contient("soleil", "0123456789"))
