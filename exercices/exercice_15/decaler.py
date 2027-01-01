# Exercice corrigé 15 · Le code de César
# Décaler une lettre, et les tests

def decaler(lettre, cle):
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    for i in range(26):
        if alphabet[i] == lettre:
            return alphabet[(i + cle) % 26]
    return lettre

assert decaler("b", 3) == "e"
assert decaler("z", 3) == "c"
assert decaler(" ", 3) == " "
print("Tout est bon !")
