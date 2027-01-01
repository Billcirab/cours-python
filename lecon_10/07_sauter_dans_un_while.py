# Leçon 10 · break et continue
# continue dans un while : on change le nombre avant

nombre = 1
while nombre <= 5:
    if nombre == 3:
        nombre = nombre + 1
        continue
    print(nombre)
    nombre = nombre + 1
