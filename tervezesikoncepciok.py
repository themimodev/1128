def X_X_X_():

    szam=0
    while szam <=2:
        print("X_", end="")
        szam+=1

    print("\nCiklus vége")

def pont8Minta():

    szam=0
    while szam <=8:
        print("X_", end="")
        szam+=1

    print("\nCiklus vége")

def kevesebbAzTobb():

    szam=0
    while szam <=5:
        if szam % 2==0:
            print("X", end="")
        else:
            print("_", end="")
        szam+=1

    print("\nCiklus vége")

def aszimetrikus():

    szam=0
    while szam <=6:
        if szam % 2==0:
            print("X", end="")
        else:
            print("_", end="")
        szam+=1

    print("\nCiklus vége")

def vegenO():

    szam=0
    while szam <=8:
        if szam <6:
            if szam % 2 == 0:
                print("X", end="")
            else:
                print("_", end="")
        else:
            print("O", end="")
        szam+=1

    print("\nCiklus vége")

def nincsBenneCiklusValtozo():
    s=""
    while len(s)<6:
        s += "X_"
        # s+="X_"[len(s)%2]
    print(s)


X_X_X_()
pont8Minta()
kevesebbAzTobb()
aszimetrikus()
vegenO()
nincsBenneCiklusValtozo()