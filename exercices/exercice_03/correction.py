# Exercice corrigé 3 · Créer un identifiant
# Trois questions, un identifiant

prenom = input("Prénom ? ").strip()
nom = input("Nom ? ")
annee = input("Année de naissance ? ")
debut = prenom[0].lower()
fin = annee[2:]
print(debut + nom.lower() + fin)
