# Mini-projet 3 · Ce numéro de carte est-il valide ?
# Morceau 2 : la somme, et son test

def double_reduit(chiffre):
    double = chiffre * 2
    if double > 9:
        double -= 9
    return double

def somme_luhn(numero):
    somme = 0
    for position in range(1, len(numero) + 1):
        chiffre = int(numero[-position])
        if position % 2 == 0:
            chiffre = double_reduit(chiffre)
        somme += chiffre
    return somme

assert somme_luhn("52047313") == 20
print("Tout est bon !")
