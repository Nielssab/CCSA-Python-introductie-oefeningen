def zien(personen):
    hoofd=[]
    teller=0

    for persoon in personen:
        voorstaand=personen[:teller]
        rood=0
        for persoon1 in voorstaand:
            if persoon1=="R":
                rood+=1
        if rood%2==0:
            hoofd.append("B")
        else:
            hoofd.append("R")
        teller+=1

    return tuple(hoofd)





def zeggen(kleurinhoofd):
    zeg=[]
    hoofd=list(kleurinhoofd)
    hoofd.reverse()

    for persoon1 in hoofd:
        zeg.append(persoon1)
        if persoon1=="R":
            for i in range(len(hoofd)):
                hoofd[i] = "B" if hoofd[i] == "R" else "R"

    zeg.reverse()
    return tuple(zeg)

        
print(zien(('R', 'B', 'R', 'R', 'B')))
print(zeggen(('B', 'R', 'B', 'B', 'R', 'B', 'B', 'R', 'R', 'B')))

    