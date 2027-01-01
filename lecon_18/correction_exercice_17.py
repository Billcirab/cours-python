# Leçon 18 · Les listes, suite
# La correction de l'exercice 17

temperatures = [18, 21, 19, 24, 26, 22, 17]
total = 0
for temperature in temperatures:
    total = total + temperature
moyenne = total / len(temperatures)
print("Moyenne :", moyenne)
jours = 0
for temperature in temperatures:
    if temperature > moyenne:
        jours = jours + 1
print("Jours au-dessus :", jours)
