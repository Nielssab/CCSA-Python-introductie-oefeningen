def dubbel(getallen):
    aantallen={}
    for getal in getallen:
        if getal in aantallen:
            return getal
        else:
            aantallen[getal]=1
    return None

#print(dubbel([1, 2, 3, 4, 5, 6, 100, -234, 15, 0, -20000, 15]))


def dubbels(getallen):
    aantallen={}
    enkel=set()
    dubbel=set()
    for getal in getallen:
        if getal in aantallen:
            aantallen[getal]+=1
        else:
            aantallen[getal]=1

    for key, value in aantallen.items():
        if value>=2:
            dubbel.add(key)
        elif value==1:
            enkel.add(key)
    return enkel,dubbel


print(dubbels([1, 3, 5, 7, 2, 4, 6]))