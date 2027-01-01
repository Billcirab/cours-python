# Leçon 10 · break et continue
# La porte s'ouvre en silence : la ligne après break ne sert à rien

while True:
    reponse = input("Code ? ")
    if reponse == "2027":
        break
        print("Porte ouverte.")
    print("Code faux.")
