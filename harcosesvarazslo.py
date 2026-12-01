
#i:     0    1    2
palya=["H", "_", "V"]
print(palya)
print()

i=0
while i<len(palya):
    print(palya[i],end="")
    i+=1
print()

"""csere"""
eredeti0=palya[0]
eredeti2=palya[2]
palya[0]=eredeti2
palya[2]=eredeti0

i=0
while i<len(palya):
    print(palya[i],end="")
    i+=1
print()

"""véletlenszerű hely"""
import random

hely=random.randint(0,3)






