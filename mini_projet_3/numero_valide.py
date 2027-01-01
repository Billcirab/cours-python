# Mini-projet 3 · Ce numéro de carte est-il valide ?
# Le programme complet. N'utilise jamais un vrai numéro de carte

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

def est_valide(numero):
    return somme_luhn(numero) % 10 == 0

numero = input("Numéro ? ")
if est_valide(numero):
    print("Numéro valide")
else:
    print("Numéro faux")
