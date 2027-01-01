# Exercice corrigé 11 · Le palindrome
# Retourner un texte

def envers(texte):
    resultat = ""
    for lettre in texte:
        resultat = lettre + resultat
    return resultat

print(envers("bonjour"))
