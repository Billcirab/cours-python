# Mini-projet 3 · Ce numéro de carte est-il valide ?
# Morceau 1 : le double réduit, et ses tests

def double_reduit(chiffre):
    double = chiffre * 2
    if double > 9:
        double -= 9
    return double

assert double_reduit(1) == 2
assert double_reduit(7) == 5
assert double_reduit(4) == 8
assert double_reduit(5) == 1
print("Tout est bon !")
