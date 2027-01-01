# Leçon 18 · Les listes, suite
# Pourquoi le 5 est-il encore là ?

notes = [4, 5, 12, 15]
for note in notes:
    if note < 10:
        notes.remove(note)
print(notes)
