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

# indexek        0  1  2  3   4
mindenkiPontja=[-1, 5, 7, 9, 11]
pont=mindenkiPontja[1]

i=1
while i<len(mindenkiPontja):
    jatekos=versenyzok[i]
    print(f"{jatekos} pontja {pont}")
    i=i+1
print()



