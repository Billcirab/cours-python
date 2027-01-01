# Leçon 16 · Tester ses fonctions
# Exercice 16

# Un cinéma fait payer 5 € aux moins de 12 ans, 7 € à partir de 65 ans, et 10 € à tous les autres. Cette fonction contient deux erreurs (elle est à l'écran, à la fin de la vidéo). Écris des tests avec assert, jusqu'à les attraper, puis corrige-la.
# Partage tes tests et ta correction en commentaire. Réponse à la fin de la leçon 17.

def tarif(age):
    if age <= 12:
        return 5
    elif age > 65:
        return 7
    else:
        return 10
