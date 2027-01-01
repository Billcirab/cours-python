# Exercice corrigé 7 · FizzBuzz
# FizzBuzz n'apparaît jamais : pourquoi ?

for nombre in range(1, 16):
    if nombre % 3 == 0:
        print("Fizz")
    elif nombre % 5 == 0:
        print("Buzz")
    elif nombre % 3 == 0 and nombre % 5 == 0:
        print("FizzBuzz")
    else:
        print(nombre)
