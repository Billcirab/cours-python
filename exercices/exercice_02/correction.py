# Exercice corrigé 2 · Rendre la monnaie
# Le moins de billets possible pour rendre 87 €

reste = 87
print("Billets de 50 € :", reste // 50)
reste = reste % 50
print("Billets de 20 € :", reste // 20)
reste = reste % 20
print("Billets de 10 € :", reste // 10)
reste = reste % 10
print("Billets de 5 € :", reste // 5)
reste = reste % 5
print("Pièces de 1 € :", reste)
