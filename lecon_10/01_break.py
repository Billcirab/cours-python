# Leçon 10 · break et continue
# Chercher ses clés : on s'arrête dès qu'on trouve

for tiroir in range(1, 11):
    print(tiroir)
    if tiroir == 3:
        break
print("Clés trouvées.")
