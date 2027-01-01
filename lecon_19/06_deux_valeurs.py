# Leçon 19 · Les tuples
# Une fonction qui rend deux valeurs

def extremes(notes):
    return min(notes), max(notes)

basse, haute = extremes([12, 8, 17, 14])
print("La plus basse :", basse)
print("La plus haute :", haute)
