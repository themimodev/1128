versenyzok=[]
print(f"Versenyzők száma: {len(versenyzok)}")

versenyzok.append("Péter")
print(f"A bíró: {(versenyzok[0])}")
print(f"Versenyzők száma: {len(versenyzok)}")

i=0
while i<4:
    jatekos=input("Játékos neve: ")
    versenyzok.append(jatekos)
    i+=1

i=0
while i<len(versenyzok):
    print(versenyzok[i])
    i=i+1
print()

#indexek         0   1  2   3
jatekosokPontjai=[5, 7, 9, 11] #a 4 játékos pontjai
jatekos=versenyzok[1]
pont=jatekosokPontjai[0]

# indexek        0  1  2  3   4
mindenkiPontja=[-1, 5, 7, 9, 11] #bíró "pontja" is itt van
jatekos=versenyzok[1]
pont=jatekosokPontjai[1]

i=0
while i<len(jatekosokPontjai):
    jatekos=versenyzok[i+1]
    pont=jatekosokPontjai[i]
    print(f"{jatekos} pontja {pont}")
    i=i+1
print()

