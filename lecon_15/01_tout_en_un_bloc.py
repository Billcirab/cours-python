# Leçon 15 · Découper un problème
# Le même calcul sans fonctions : difficile à relire

distance = int(input("Distance (km) ? "))
personnes = int(input("Personnes ? "))
nuits = int(input("Nuits ? "))
t = distance*7/100*2 + (personnes+1)//2*nuits*60
print(f"Total : {t:.2f} €")
print(f"Par personne : {t / personnes:.2f} €")
