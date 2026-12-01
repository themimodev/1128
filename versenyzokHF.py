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
jatekosokPontjai=[5, 7, 9, 11]
jatekos=versenyzok[1]
pont=jatekosokPontjai[1]

i=0
while i<len(jatekosokPontjai):
    jatekos=versenyzok[i+1]
    pont=jatekosokPontjai[i]
    print(f"{jatekos} pontja {pont}")
    i=i+1
print()

