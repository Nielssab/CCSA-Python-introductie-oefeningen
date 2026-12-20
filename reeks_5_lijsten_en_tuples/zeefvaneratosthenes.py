def zeef(bovengrens):
    getallen=[]

    for i in range(2,bovengrens+1):
        getallen.append(i)

    teller=0
    for getal in getallen:
        startgetal=getallen[teller]
        for getal in getallen:
            if getal==startgetal:
                  continue
            if getal%startgetal==0:
                        getallen.remove(getal)
        teller+=1

    return getallen

print(zeef(30))
