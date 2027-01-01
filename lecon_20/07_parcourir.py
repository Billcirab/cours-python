# Leçon 20 · Les dictionnaires
# Les clés, puis les clés et les valeurs

stock = {"pain": 12, "lait": 5, "riz": 30}
for article in stock:
    print(article)

for article, quantite in stock.items():
    print(article, quantite)
