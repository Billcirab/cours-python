# Exercice corrigé 15 · Le code de César
# Casser le code : essayer plusieurs clés

def decaler(lettre, cle):
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    for i in range(26):
        if alphabet[i] == lettre:
            return alphabet[(i + cle) % 26]
    return lettre

def chiffrer(message, cle):
    resultat = ""
    for lettre in message:
        resultat += decaler(lettre, cle)
    return resultat

for cle in range(1, 9):
    print(cle, chiffrer("erqmrxu", -cle))
