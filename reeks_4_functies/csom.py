def csom (getal):
    while len(str(getal))>1:
        woord=str(getal)
        getal=0
        for cijfer in woord:
            getal+=int(cijfer)

    return getal

getal=int(input())
print(csom(getal))
