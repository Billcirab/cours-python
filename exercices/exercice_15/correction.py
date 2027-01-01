# Exercice corrigé 15 · Le code de César
# Chiffrer et déchiffrer un message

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

print(chiffrer("bonjour", 3))
print(chiffrer("erqmrxu", -3))
