# Leçon 10 · break et continue
# break avant print : le tiroir 3 ne s'affiche plus

for tiroir in range(1, 11):
    if tiroir == 3:
        break
    print(tiroir)
print("Clés trouvées.")
