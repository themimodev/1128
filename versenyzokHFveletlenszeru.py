import random

mindenkiPontja=[-1]


i = 0
while i < 4:
    mindenkiPontja.append(random.randint(1, 100))
    i += 1

versenyzok=[]
print(f"Versenyzők száma: {len(versenyzok)}")

versenyzok.append("Péter")
print(f"A bíró: {(versenyzok[0])}")

i=0
while i<4:
    jatekos=input("Játékos neve: ")
    versenyzok.append(jatekos)
    i+=1

print(f"Versenyzők száma: {len(versenyzok)}")

i=1
while i<len(mindenkiPontja):
    jatekos = versenyzok[i]
    pont = mindenkiPontja[i]
    print(f"{jatekos} pontja {pont}")
    i=i+1
print()

