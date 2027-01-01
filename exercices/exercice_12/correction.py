# Exercice corrigé 12 · Un mot de passe solide
# La fonction complète et ses tests. N'écris jamais ton vrai mot de passe

def contient(texte, signes):
    for lettre in texte:
        for signe in signes:
            if lettre == signe:
                return True
    return False

def est_solide(mdp):
    if len(mdp) < 12:
        return False
    if not contient(mdp, "0123456789"):
        return False
    return contient(mdp, "ABCDEFGHIJKLMNOPQRSTUVWXYZ")

assert not est_solide("Soleil7")
assert not est_solide("soleilsoleil7")
assert est_solide("Tortue-Verte-Mange-8-Kiwis")
print("Tout est bon !")
