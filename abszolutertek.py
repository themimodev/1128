indulok=3
megyek=-3

while indulok>=megyek:
    abszErtek=abs(indulok)
    print(f"|{indulok:>2}| = {abszErtek:>2}")
    indulok -= 1

print("\nCiklus vége.")