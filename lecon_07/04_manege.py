# Leçon 7 · Les conditions : if, elif, else
# Une condition dans une condition

billet = True
taille = 130
if billet:
    if taille >= 140:
        print("Tu peux monter.")
    else:
        print("Il faut mesurer 140 cm.")
else:
    print("Achète d'abord un billet.")
