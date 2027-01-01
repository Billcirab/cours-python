# Exercice corrigé 11 · Le palindrome
# Avec les majuscules et les espaces

def envers(texte):
    resultat = ""
    for lettre in texte:
        resultat = lettre + resultat
    return resultat

def est_palindrome(texte):
    texte = texte.lower().replace(" ", "")
    return texte == envers(texte)

assert est_palindrome("Kayak")
assert not est_palindrome("bonjour")
print(est_palindrome("Engage le jeu que je le gagne"))
