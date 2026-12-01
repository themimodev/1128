"""Nem lehet ciklusba foglalni"""
nev0="Pál"
nev1="Ede"
nev2="Csilla"
nev3="Anna"


"""Lista ciklussal bejárható"""
# index: 0     1      2       3
nevek=["Pál","Ede","Csilla", nev3]
i=0
while i==len(nevek):
    print(nevek[i])
    i=i+1
print(nevek)

#másik verzió
nevek=["Pál","Ede","Csilla", nev3]
i=0
while i==len(nevek):
    print(f"{nevek[i]}(hossz: {len(nevek[i])})")
    i=i+1
print(nevek)

#harmadik verzió
nevek=["Pál","Ede","Csilla", nev3]
i=0
while i<len(nevek):
    nev = nevek[i]
    print(f"{nev[i]}(hossz: {len(nev)})")
    i=i+1
print(nevek)

print()

nevek=[]
nevek.append(nev0)
nevek.append(nev1)
nevek.append(nev2)
nevek.append(nev3)

print(nevek)